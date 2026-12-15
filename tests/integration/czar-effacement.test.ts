/**
 * Bataille contre le Czar — effacement nocturne des batailles (PR 5 du chantier `boss`)
 * ====================================================================================
 *
 * `purge_czar_battles()` (ADR 0056 point 11, phase 0 de la PR 5 validée par David
 * le 2026-12-13, docs/wip/boss-progress.md), appelée chaque nuit par
 * `run_cleanup_all()` (pg_cron `cleanup-all`, 2 h UTC), mêmes délais que le Grand Prix :
 *   - bataille FINIE depuis plus de 2 h → effacée, avec ses combattants, ses
 *     questions (réussite par question comprise) et ses signalements ;
 *   - bataille JAMAIS FINIE (attente ou en cours) créée depuis plus de 4 h → effacée ;
 *   - toutes les autres → gardées ;
 *   - les traces des réponses (`skill_attempts` au lieu `czar`) restent ;
 *   - ni un élève, ni un prof, ni un visiteur (anon) ne peut lancer l'effacement ;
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
	answerBattleQuestion,
	flagBattleQuestion,
	joinBattle,
	launchBattle,
	startBattle,
	stopBattle,
	type CzarActors
} from '#lib/server/czar/battle.ts';
import type { CzarAnnouncer } from '#lib/server/czar/announce.ts';
import { getPostgresClient } from '../helpers/database/postgres-client';

// ============================================================================
// TYPES
// ============================================================================

type Client = SupabaseClient<Database>;
type Person = { id: string; client: Client; role: 'teacher' | 'student' };
type BattleStatus = 'lobby' | 'running' | 'finished';

// ============================================================================
// CONSTANTS
// ============================================================================

const service = createServiceRoleClient();
const FILL_ID = '0a11f0e0-0000-4000-8000-00000000c205';
const HOUR = 3_600_000;

// ============================================================================
// HELPERS
// ============================================================================

const announce: CzarAnnouncer = async () => {};

function actors(who: Person): CzarActors {
	return { userClient: who.client, service, userId: who.id, role: who.role, announce };
}

async function person(role: 'teacher' | 'student'): Promise<Person> {
	const profile = await TestData.profile().withRole(role).create();
	return { id: profile.id, client: await createAuthenticatedClient(profile.email), role };
}

function hoursAgo(hours: number): string {
	return new Date(Date.now() - hours * HOUR).toISOString();
}

async function rightValues(battleId: string, position: number): Promise<string[]> {
	const { data } = await service
		.from('czar_questions')
		.select('instance')
		.eq('battle_id', battleId)
		.eq('position', position)
		.single();
	const instance = data?.instance as unknown as QuestionInstance;
	return (instance.blanks ?? []).map((b) => b.expectedAnswer);
}

/** Vieillit une bataille finie : création, départ, fin du sablier et fin reculés */
async function age(battleId: string, createdHoursAgo: number, finishedHoursAgo: number) {
	const { data, error } = await service
		.from('czar_battles')
		.update({
			created_at: hoursAgo(createdHoursAgo),
			started_at: hoursAgo(createdHoursAgo - 0.1),
			ends_at: hoursAgo(finishedHoursAgo - 0.05),
			finished_at: hoursAgo(finishedHoursAgo)
		})
		.eq('id', battleId)
		.select('id');
	expect(error, 'décor : vieillir la bataille').toBeNull();
	expect(data).toHaveLength(1);
}

/** Bataille posée directement en base, à l'âge voulu (une classe par bataille ouverte) */
async function insertBattle(
	teacherId: string,
	code: string,
	status: BattleStatus,
	createdHoursAgo: number,
	finishedHoursAgo: number | null = null
): Promise<string> {
	const classId = (await TestData.class().withName(`Classe effacement ${code}`).create()).id;
	const started = status !== 'lobby';
	const { data, error } = await service
		.from('czar_battles')
		.insert({
			teacher_id: teacherId,
			class_id: classId,
			title: `Bataille ${code}`,
			join_code: code,
			hits_per_student: 3,
			duration_seconds: 300,
			question_count: 10,
			status,
			max_hp: started ? 30 : null,
			hp: started ? 12 : null,
			outcome: status === 'finished' ? 'defeat' : null,
			created_at: hoursAgo(createdHoursAgo),
			started_at: started ? hoursAgo(createdHoursAgo - 0.1) : null,
			ends_at: started ? hoursAgo(createdHoursAgo - 0.2) : null,
			finished_at: finishedHoursAgo === null ? null : hoursAgo(finishedHoursAgo)
		})
		.select('id')
		.single();
	expect(error, `décor : bataille ${code}`).toBeNull();
	return (data as { id: string }).id;
}

async function exists(id: string): Promise<boolean> {
	const { count } = await service
		.from('czar_battles')
		.select('*', { count: 'exact', head: true })
		.eq('id', id);
	return count === 1;
}

async function countByBattle(
	table: 'czar_fighters' | 'czar_questions' | 'czar_flags',
	battleId: string
): Promise<number> {
	const { count, error } = await service
		.from(table)
		.select('*', { count: 'exact', head: true })
		.eq('battle_id', battleId);
	expect(error).toBeNull();
	return count ?? -1;
}

// ============================================================================
// TESTS
// ============================================================================

describe('Bataille contre le Czar : effacement nocturne', { timeout: 180_000 }, () => {
	let prof: Person;
	let a: Person;
	let b: Person;
	let classId: string;
	let seriesId: string;
	/** Vraie bataille jouée, une question signalée, arrêtée, finie il y a 3 h */
	let playedBattle: string;

	beforeAll(async () => {
		await cleanupAllTestData();
		prof = await person('teacher');
		a = await person('student');
		b = await person('student');

		classId = (await TestData.class().withName('Classe Czar effacement').create()).id;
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
			title: 'Moitié ZZ Czar effacement',
			level: 1,
			grades: ['6'],
			status: 'published',
			variations: fill.variations
		});
		expect(modele.error, 'décor : modèle').toBeNull();

		const serie = await service
			.from('series')
			.insert({
				title: 'Czar ZZ effacement',
				grade: '6',
				items: [{ templateId: FILL_ID, quantity: 3, delay: 20 }],
				created_by: prof.id
			})
			.select('id')
			.single();
		expect(serie.error, 'décor : série').toBeNull();
		seriesId = (serie.data as { id: string }).id;

		// Une vraie bataille : lancée, rejointe, une réponse de chaque, un signalement, arrêtée
		const lance = await launchBattle(actors(prof), {
			seriesId,
			classId,
			length: 'short',
			minutes: 5
		});
		playedBattle = lance.battleId;
		await joinBattle(actors(a), lance.joinCode);
		await joinBattle(actors(b), lance.joinCode);
		await startBattle(actors(prof), playedBattle);
		for (const who of [a, b]) {
			const r = await answerBattleQuestion(actors(who), playedBattle, {
				position: 0,
				values: await rightValues(playedBattle, 0)
			});
			expect(r.outcome, 'décor : réponse enregistrée').toBe('recorded');
		}
		const signale = await flagBattleQuestion(actors(a), playedBattle, 1);
		expect(signale.skipped, 'décor : question signalée').toBe(true);
		await stopBattle(actors(prof), playedBattle);
		await age(playedBattle, 4, 3);
	}, 180_000);

	afterAll(async () => {
		if (prof) {
			await service.from('czar_battles').delete().eq('teacher_id', prof.id);
			await service.from('bug_reports').delete().eq('user_id', prof.id);
		}
		await service.from('skill_attempts').delete().eq('template_id', FILL_ID);
		await cleanupAllTestData();
		await service.from('question_templates').delete().eq('id', FILL_ID);
	});

	it('ni un élève, ni un prof, ni un visiteur ne peut lancer l’effacement', async () => {
		for (const who of [a, prof]) {
			const { error } = await who.client.rpc('purge_czar_battles');
			expect(error?.code, `${who.role} refusé`).toBe('42501');
		}
		// Ni un visiteur non connecté (rôle anon), essayé dans une transaction annulée
		const pg = await getPostgresClient();
		await pg.query('begin');
		try {
			await pg.query('set local role anon');
			await expect(pg.query('select public.purge_czar_battles()')).rejects.toMatchObject({
				code: '42501'
			});
		} finally {
			await pg.query('rollback');
		}
		expect(await exists(playedBattle)).toBe(true);
	});

	it('efface les batailles finies depuis plus de 2 h et les jamais finies créées depuis plus de 4 h', async () => {
		const finishedRecently = await insertBattle(prof.id, 'ZCFA', 'finished', 1.5, 1);
		const runningOld = await insertBattle(prof.id, 'ZCFB', 'running', 5);
		const lobbyOld = await insertBattle(prof.id, 'ZCFC', 'lobby', 5);
		const lobbyRecent = await insertBattle(prof.id, 'ZCFD', 'lobby', 3);
		const runningRecent = await insertBattle(prof.id, 'ZCFE', 'running', 3.5);

		expect(await countByBattle('czar_fighters', playedBattle)).toBe(2);
		expect(await countByBattle('czar_questions', playedBattle)).toBeGreaterThan(0);
		expect(await countByBattle('czar_flags', playedBattle)).toBe(1);

		const { data: deleted, error } = await service.rpc('purge_czar_battles');
		expect(error).toBeNull();
		expect(deleted).toBeGreaterThanOrEqual(3);

		expect(await exists(playedBattle), 'finie il y a 3 h').toBe(false);
		expect(await exists(runningOld), 'en cours, créée il y a 5 h').toBe(false);
		expect(await exists(lobbyOld), 'en attente, créée il y a 5 h').toBe(false);
		expect(await exists(finishedRecently), 'finie il y a 1 h').toBe(true);
		expect(await exists(lobbyRecent), 'en attente, créée il y a 3 h').toBe(true);
		expect(await exists(runningRecent), 'en cours, créée il y a 3 h 30').toBe(true);

		// Combattants, questions et signalements partent avec la bataille
		expect(await countByBattle('czar_fighters', playedBattle)).toBe(0);
		expect(await countByBattle('czar_questions', playedBattle)).toBe(0);
		expect(await countByBattle('czar_flags', playedBattle)).toBe(0);

		// Les traces des réponses restent
		const { count: traces } = await service
			.from('skill_attempts')
			.select('*', { count: 'exact', head: true })
			.in('student_id', [a.id, b.id])
			.eq('place', 'czar');
		expect(traces).toBe(2);
	});

	it('la tâche de nuit cleanup-all passe par l’effacement des batailles', async () => {
		const finishedOld = await insertBattle(prof.id, 'ZCFF', 'finished', 6, 5);
		// Runs déjà là : le nôtre est le seul nouveau (pas de comparaison d'horloges)
		const { data: anciens } = await service
			.from('background_job_runs')
			.select('id')
			.eq('job_name', 'cleanup_all');
		const dejaLa = new Set((anciens ?? []).map((r) => r.id));

		const { error } = await service.rpc('run_cleanup_all');
		expect(error).toBeNull();
		expect(await exists(finishedOld)).toBe(false);

		const { data: runs } = await service
			.from('background_job_runs')
			.select('id, status, metadata')
			.eq('job_name', 'cleanup_all');
		const nouveaux = (runs ?? []).filter((r) => !dejaLa.has(r.id));
		expect(nouveaux).toHaveLength(1);
		const run = nouveaux[0];
		expect(run?.status).toBe('success');
		expect(run?.metadata).toMatchObject({ czar_success: true, grand_prix_success: true });
		expect(
			(run?.metadata as { czar_battles_deleted?: number } | undefined)?.czar_battles_deleted
		).toBeGreaterThanOrEqual(1);
	});

	it('effacement en échec : tâche de nuit « failed », les autres étapes tournent', async () => {
		const blocked = await insertBattle(prof.id, 'ZCFG', 'finished', 6, 5);
		const pg = await getPostgresClient();
		// Tout se passe dans une transaction annulée : la table qui bloque, le run, ses effets
		await pg.query('begin');
		try {
			// Une référence NO ACTION vers la bataille fait échouer son effacement
			await pg.query(
				'create table public.zz_blocage_czar (battle_id uuid references public.czar_battles(id))'
			);
			await pg.query('insert into public.zz_blocage_czar values ($1)', [blocked]);
			await pg.query(
				"insert into public.rate_limits (key, count, expires_at) values ('zz-effacement-czar', 1, now() - interval '1 hour')"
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
			expect(rows[0].error_message).toMatch(/^Czar cleanup failed: .*foreign key/i);
			expect(rows[0].metadata).toMatchObject({
				czar_success: false,
				grand_prix_success: true,
				rate_limits_success: true
			});

			// La bataille est toujours là ; l'étape des limites de débit a tourné
			const bataille = await pg.query('select 1 from public.czar_battles where id = $1', [blocked]);
			expect(bataille.rowCount).toBe(1);
			const limite = await pg.query(
				"select 1 from public.rate_limits where key = 'zz-effacement-czar'"
			);
			expect(limite.rowCount).toBe(0);
		} finally {
			await pg.query('rollback');
		}
	});
});
