/**
 * Grand Prix de Phynances — effacement nocturne des courses (PR 4)
 * ================================================================
 *
 * `purge_grand_prix_races()` (ADR 0052 point 4, décisions B et D du journal
 * `course-chevaux`), appelée chaque nuit par `run_cleanup_all()` (pg_cron
 * `cleanup-all`, 2 h UTC) :
 *   - course FINIE depuis plus de 2 h → effacée, avec ses écuries, ses cavaliers
 *     et ses questions (réussite par question comprise) ;
 *   - course JAMAIS FINIE (salle d'attente ou en cours) créée depuis plus de 4 h
 *     → effacée ;
 *   - toutes les autres → gardées ;
 *   - les traces des réponses (`skill_attempts` au lieu `grand_prix`) restent ;
 *   - ni un élève ni un prof ne peut lancer l'effacement ;
 *   - si l'effacement échoue, la tâche de nuit est notée « failed » (visible dans
 *     l'historique des tâches), et ses autres étapes s'exécutent quand même.
 *
 * @vitest-environment node
 */
import { readFileSync } from 'node:fs';
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { createAuthenticatedClient } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';
import type { QuestionInstance } from '#lib/questions/types.ts';
import {
	answerQuestion,
	joinRace,
	launchRace,
	startRace,
	stopRace,
	type RaceActors
} from '#lib/server/grand-prix/race.ts';
import type { RaceAnnouncer } from '#lib/server/grand-prix/announce.ts';
import { getPostgresClient } from '../helpers/database/postgres-client';

// ============================================================================
// TYPES
// ============================================================================

type Client = SupabaseClient<Database>;
type Person = { id: string; client: Client; role: 'teacher' | 'student' };
type RaceStatus = 'lobby' | 'running' | 'finished';

// ============================================================================
// CONSTANTS
// ============================================================================

const service = createServiceRoleClient();
const FILL_ID = '0a11f0e0-0000-4000-8000-00000000f702';
const HOUR = 3_600_000;

// ============================================================================
// HELPERS
// ============================================================================

const announce: RaceAnnouncer = async () => {};

function actors(who: Person): RaceActors {
	return { userClient: who.client, service, userId: who.id, role: who.role, announce };
}

async function person(role: 'teacher' | 'student'): Promise<Person> {
	const profile = await TestData.profile().withRole(role).create();
	return { id: profile.id, client: await createAuthenticatedClient(profile.email), role };
}

function hoursAgo(hours: number): string {
	return new Date(Date.now() - hours * HOUR).toISOString();
}

async function rightValues(raceId: string, position: number): Promise<string[]> {
	const { data } = await service
		.from('grand_prix_questions')
		.select('instance')
		.eq('race_id', raceId)
		.eq('position', position)
		.single();
	const instance = data?.instance as unknown as QuestionInstance;
	return (instance.blanks ?? []).map((b) => b.expectedAnswer);
}

/** Vieillit une course : création, départ et arrivée reculés du même écart */
async function age(raceId: string, createdHoursAgo: number, finishedHoursAgo: number | null) {
	const { data, error } = await service
		.from('grand_prix_races')
		.update({
			created_at: hoursAgo(createdHoursAgo),
			started_at: hoursAgo(createdHoursAgo - 0.1),
			finished_at: finishedHoursAgo === null ? null : hoursAgo(finishedHoursAgo)
		})
		.eq('id', raceId)
		.select('id');
	expect(error, 'décor : vieillir la course').toBeNull();
	expect(data).toHaveLength(1);
}

/** Course posée directement en base, à l'âge voulu (une classe par course ouverte) */
async function insertRace(
	teacherId: string,
	code: string,
	status: RaceStatus,
	createdHoursAgo: number,
	finishedHoursAgo: number | null = null
): Promise<string> {
	const classId = (await TestData.class().withName(`Classe effacement ${code}`).create()).id;
	const { data, error } = await service
		.from('grand_prix_races')
		.insert({
			teacher_id: teacherId,
			class_id: classId,
			title: `Course ${code}`,
			join_code: code,
			team_count: 2,
			strides_per_rider: 3,
			question_count: 10,
			status,
			created_at: hoursAgo(createdHoursAgo),
			started_at: status === 'lobby' ? null : hoursAgo(createdHoursAgo - 0.1),
			finished_at: finishedHoursAgo === null ? null : hoursAgo(finishedHoursAgo)
		})
		.select('id')
		.single();
	expect(error, `décor : course ${code}`).toBeNull();
	return (data as { id: string }).id;
}

async function exists(table: 'grand_prix_races', id: string): Promise<boolean> {
	const { count } = await service
		.from(table)
		.select('*', { count: 'exact', head: true })
		.eq('id', id);
	return count === 1;
}

async function countByRace(
	table: 'grand_prix_teams' | 'grand_prix_riders' | 'grand_prix_questions',
	raceId: string
): Promise<number> {
	const { count, error } = await service
		.from(table)
		.select('*', { count: 'exact', head: true })
		.eq('race_id', raceId);
	expect(error).toBeNull();
	return count ?? -1;
}

// ============================================================================
// TESTS
// ============================================================================

describe('Grand Prix : effacement nocturne', { timeout: 180_000 }, () => {
	let prof: Person;
	let a: Person;
	let b: Person;
	let classId: string;
	let seriesId: string;
	/** Vraie course jouée puis finie il y a 3 h */
	let playedRace: string;

	beforeAll(async () => {
		await cleanupAllTestData();
		prof = await person('teacher');
		a = await person('student');
		b = await person('student');

		classId = (await TestData.class().withName('Classe Grand Prix effacement').create()).id;
		const membres = await service
			.from('class_members')
			.insert([a, b].map((e) => ({ class_id: classId, student_id: e.id, status: 'active' })));
		expect(membres.error, 'décor : membres').toBeNull();

		const fill = JSON.parse(
			readFileSync('tests/fixtures/relecture/entiers/142.json', 'utf-8')
		).template;
		await service.from('question_templates').delete().eq('id', FILL_ID);
		const modele = await service.from('question_templates').insert({
			id: FILL_ID,
			type: 'fill_in_blanks',
			title: 'Moitié ZZ Grand Prix effacement',
			level: 1,
			grades: ['6'],
			status: 'published',
			variations: fill.variations
		});
		expect(modele.error, 'décor : modèle').toBeNull();

		const serie = await service
			.from('series')
			.insert({
				title: 'Grand Prix ZZ effacement',
				grade: '6',
				items: [{ templateId: FILL_ID, quantity: 3, delay: 20 }],
				created_by: prof.id
			})
			.select('id')
			.single();
		expect(serie.error, 'décor : série').toBeNull();
		seriesId = (serie.data as { id: string }).id;

		// Une vraie course : lancée, rejointe, une réponse de chaque, arrêtée
		const lance = await launchRace(actors(prof), {
			seriesId,
			classId,
			format: 'teams',
			teamCount: 2,
			length: 'short'
		});
		playedRace = lance.raceId;
		await joinRace(actors(a), lance.joinCode);
		await joinRace(actors(b), lance.joinCode);
		await startRace(actors(prof), playedRace);
		for (const who of [a, b]) {
			const r = await answerQuestion(actors(who), playedRace, {
				position: 0,
				values: await rightValues(playedRace, 0)
			});
			expect(r.outcome, 'décor : réponse enregistrée').toBe('recorded');
		}
		await stopRace(actors(prof), playedRace);
		await age(playedRace, 4, 3);
	}, 180_000);

	afterAll(async () => {
		if (prof) await service.from('grand_prix_races').delete().eq('teacher_id', prof.id);
		await service.from('skill_attempts').delete().eq('template_id', FILL_ID);
		await cleanupAllTestData();
		await service.from('question_templates').delete().eq('id', FILL_ID);
	});

	it('ni un élève ni un prof ne peut lancer l’effacement', async () => {
		for (const who of [a, prof]) {
			const { error } = await who.client.rpc('purge_grand_prix_races');
			expect(error?.code, `${who.role} refusé`).toBe('42501');
		}
		const { error } = await a.client.rpc('run_cleanup_all');
		expect(error?.code).toBe('42501');
		expect(await exists('grand_prix_races', playedRace)).toBe(true);
	});

	it('efface les courses finies depuis plus de 2 h et les jamais finies créées depuis plus de 4 h', async () => {
		const finishedRecently = await insertRace(prof.id, 'ZEFA', 'finished', 1.5, 1);
		const runningOld = await insertRace(prof.id, 'ZEFB', 'running', 5);
		const lobbyOld = await insertRace(prof.id, 'ZEFC', 'lobby', 5);
		const lobbyRecent = await insertRace(prof.id, 'ZEFD', 'lobby', 3);
		const runningRecent = await insertRace(prof.id, 'ZEFE', 'running', 3.5);

		expect(await countByRace('grand_prix_teams', playedRace)).toBe(2);
		expect(await countByRace('grand_prix_riders', playedRace)).toBe(2);
		expect(await countByRace('grand_prix_questions', playedRace)).toBeGreaterThan(0);

		const { data: deleted, error } = await service.rpc('purge_grand_prix_races');
		expect(error).toBeNull();
		expect(deleted).toBeGreaterThanOrEqual(3);

		expect(await exists('grand_prix_races', playedRace), 'finie il y a 3 h').toBe(false);
		expect(await exists('grand_prix_races', runningOld), 'en cours, créée il y a 5 h').toBe(false);
		expect(await exists('grand_prix_races', lobbyOld), 'en attente, créée il y a 5 h').toBe(false);
		expect(await exists('grand_prix_races', finishedRecently), 'finie il y a 1 h').toBe(true);
		expect(await exists('grand_prix_races', lobbyRecent), 'en attente, créée il y a 3 h').toBe(
			true
		);
		expect(await exists('grand_prix_races', runningRecent), 'en cours, créée il y a 3 h 30').toBe(
			true
		);

		// Écuries, cavaliers et questions partent avec la course
		expect(await countByRace('grand_prix_teams', playedRace)).toBe(0);
		expect(await countByRace('grand_prix_riders', playedRace)).toBe(0);
		expect(await countByRace('grand_prix_questions', playedRace)).toBe(0);

		// Les traces des réponses restent
		const { count: traces } = await service
			.from('skill_attempts')
			.select('*', { count: 'exact', head: true })
			.in('student_id', [a.id, b.id])
			.eq('place', 'grand_prix');
		expect(traces).toBe(2);
	});

	it('la tâche de nuit cleanup-all passe par l’effacement du Grand Prix', async () => {
		const finishedOld = await insertRace(prof.id, 'ZEFF', 'finished', 6, 5);
		// Runs déjà là : le nôtre est le seul nouveau (pas de comparaison d'horloges)
		const { data: anciens } = await service
			.from('background_job_runs')
			.select('id')
			.eq('job_name', 'cleanup_all');
		const dejaLa = new Set((anciens ?? []).map((r) => r.id));

		const { error } = await service.rpc('run_cleanup_all');
		expect(error).toBeNull();
		expect(await exists('grand_prix_races', finishedOld)).toBe(false);

		const { data: runs } = await service
			.from('background_job_runs')
			.select('id, status, metadata')
			.eq('job_name', 'cleanup_all');
		const nouveaux = (runs ?? []).filter((r) => !dejaLa.has(r.id));
		expect(nouveaux).toHaveLength(1);
		const run = nouveaux[0];
		expect(run?.status).toBe('success');
		expect(run?.metadata).toMatchObject({ grand_prix_success: true });
		expect(
			(run?.metadata as { grand_prix_races_deleted?: number }).grand_prix_races_deleted
		).toBeGreaterThanOrEqual(1);
	});

	it('effacement en échec : tâche de nuit « failed », les autres étapes tournent', async () => {
		const blocked = await insertRace(prof.id, 'ZEFG', 'finished', 6, 5);
		const pg = await getPostgresClient();
		// Tout se passe dans une transaction annulée : la table qui bloque, le run, ses effets
		await pg.query('begin');
		try {
			// Une référence NO ACTION vers la course fait échouer son effacement
			await pg.query(
				'create table public.zz_blocage_grand_prix (race_id uuid references public.grand_prix_races(id))'
			);
			await pg.query('insert into public.zz_blocage_grand_prix values ($1)', [blocked]);
			await pg.query(
				"insert into public.rate_limits (key, count, expires_at) values ('zz-effacement-alerte', 1, now() - interval '1 hour')"
			);

			await pg.query('select public.run_cleanup_all()');

			// started_at = now() de la transaction : c'est notre run
			const { rows } = await pg.query<{
				status: string;
				error_message: string | null;
				metadata: Record<string, unknown>;
			}>(
				"select status, error_message, metadata from public.background_job_runs where job_name = 'cleanup_all' and started_at = now()"
			);
			expect(rows).toHaveLength(1);
			expect(rows[0].status).toBe('failed');
			expect(rows[0].error_message).toMatch(/^Grand Prix cleanup failed: .*foreign key/i);
			expect(rows[0].metadata).toMatchObject({
				grand_prix_success: false,
				rate_limits_success: true
			});

			// La course est toujours là ; l'étape des limites de débit a tourné
			const course = await pg.query('select 1 from public.grand_prix_races where id = $1', [
				blocked
			]);
			expect(course.rowCount).toBe(1);
			const limite = await pg.query(
				"select 1 from public.rate_limits where key = 'zz-effacement-alerte'"
			);
			expect(limite.rowCount).toBe(0);
		} finally {
			await pg.query('rollback');
		}
	});
});
