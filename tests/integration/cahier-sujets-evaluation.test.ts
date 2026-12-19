/**
 * Sujets d'évaluation du cahier de texte : cachés jusqu'à la fin du cours
 * =======================================================================
 *
 * Migration : 20261209000829_cahier_sujets_evaluation.sql
 * Décisions : docs/archive/wip/cahier-de-texte-progress.md, « PR 5 — évaluation :
 * comportements validés » (David, 2026-12-08 et 2026-12-09).
 *
 * Une fiche citée dans un encadré Évaluation est un SUJET : ni lien, ni nom,
 * ni fiche avant la fin du cours de la DERNIÈRE séance (toutes classes) qui
 * la cite ainsi ; ensuite énoncé ET correction, pour le lien public comme
 * pour l'élève avec compte.
 *
 * Les lecteurs sont de vrais rôles (`anon`, élève connecté) : le client
 * service contourne tout et ne prouverait rien sur ce qui est refusé.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { createAuthenticatedClient } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';
import { assessmentMaskFor } from '#lib/server/journal-assessments.ts';
import { createJournalEntry, updateJournalEntry } from '#lib/server/journal.ts';
import { load as loadStudentEntry } from '../../src/routes/(protected)/dashboard/student/cahier-texte/[entryId]/+page.server';

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const TOKEN = 'jetonSujetsEval0123456789';

// Les fonctions de la migration ne sont pas encore dans `database.ts` quand ce
// test est écrit (preuve rouge) : appels non typés.
type Rpc = (
	fn: string,
	args: Record<string, unknown>
) => PromiseLike<{
	data: unknown;
	error: { code?: string; message: string } | null;
}>;

const service = createServiceRoleClient();

function anon(): SupabaseClient<Database> {
	return createClient<Database>(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
}

function rpc(client: SupabaseClient<Database>): Rpc {
	return client.rpc.bind(client) as unknown as Rpc;
}

/** Date ISO (AAAA-MM-JJ) décalée de `days` jours depuis aujourd'hui (UTC). */
function dayOffset(days: number): string {
	const d = new Date();
	d.setUTCDate(d.getUTCDate() + days);
	return d.toISOString().slice(0, 10);
}

async function insert<T = { id: string }>(table: string, row: Record<string, unknown>): Promise<T> {
	const { data, error } = await service
		.from(table as never)
		.insert(row as never)
		.select()
		.single();
	if (error) throw new Error(`${table} : ${error.message}`);
	return data as T;
}

const evaluation = (id: string, label: string) =>
	`> [!évaluation]\n> Contrôle sur les suites : [[worksheet:${id}|${label}]]`;

/** La page séance de l'élève, chargée comme SvelteKit le ferait, sous SA session. */
async function studentEntryPage(email: string, id: string, entryId: string) {
	const client = await createAuthenticatedClient(email);
	const result = (await loadStudentEntry({
		params: { entryId },
		locals: {
			supabase: client,
			safeGetSession: async () => ({ user: { id } }),
			user: { id }
		}
	} as never)) as { entry: { lessonContent: string | null; homework: { content: string }[] } };
	return JSON.stringify(result.entry);
}

describe('sujets d’évaluation du cahier de texte', () => {
	let teacherId: string;
	let schoolId: string;
	let classA: string; // emploi du temps : lundi 8 h-9 h et 14 h-15 h
	let classB: string; // école avec horaires, sans emploi du temps
	let classC: string; // sans école
	let sujet: string;
	let ordinaire: string;
	let futureEntryId: string;
	let pastEntryId: string;
	let student: { id: string; email: string };
	let outsider: { id: string; email: string };

	beforeAll(async () => {
		await cleanupAllTestData();
		await service.from('class_journal_share_tokens').delete().eq('token', TOKEN);

		const teacher = await TestData.profile().withRole('teacher').create();
		teacherId = teacher.id;

		schoolId = (
			await insert('schools', {
				name: 'École des sujets',
				city: 'Testville',
				country: 'FR',
				timezone: 'Europe/Paris',
				timetable: {
					periods: [
						{ number: 1, name: null, start_time: '08:00:00', end_time: '08:55:00' },
						{ number: 9, name: null, start_time: '16:35:00', end_time: '17:30:00' }
					]
				}
			})
		).id;

		classA = (await TestData.class().withName('Classe A').create()).id;
		classB = (await TestData.class().withName('Classe B').create()).id;
		classC = (await TestData.class().withName('Classe C').create()).id;
		for (const id of [classA, classB]) {
			const { error } = await service.from('classes').update({ school_id: schoolId }).eq('id', id);
			if (error) throw new Error(`école : ${error.message}`);
		}
		// Lundi (1) : deux cours, le dernier finit à 15 h.
		await insert('class_schedules', {
			class_id: classA,
			day_of_week: 1,
			start_time: '08:00:00',
			end_time: '09:00:00'
		});
		await insert('class_schedules', {
			class_id: classA,
			day_of_week: 1,
			start_time: '14:00:00',
			end_time: '15:00:00'
		});

		for (const titre of ['Sujet A', 'Fiche ordinaire']) {
			const { data, error } = await service
				.from('worksheets')
				.insert({ title: titre, type: 'worksheet', status: 'published', created_by: teacherId })
				.select('id')
				.single();
			if (error) throw new Error(`fiche : ${error.message}`);
			if (titre === 'Sujet A') sujet = data.id;
			else ordinaire = data.id;
		}

		// Classe A, il y a 3 jours : l'évaluation est passée pour elle.
		const past = await insert('class_journal_entries', {
			class_id: classA,
			entry_date: dayOffset(-3),
			is_published: true,
			lesson_content: `${evaluation(sujet, 'Sujet A')}\n\nExercices : [[worksheet:${ordinaire}|Fiche ordinaire]]`,
			assessment_worksheet_ids: [sujet]
		});
		pastEntryId = past.id;
		await insert('journal_entry_homework', {
			entry_id: past.id,
			content: `Revoir [[worksheet:${sujet}|Sujet A]] et [[worksheet:${ordinaire}|Fiche ordinaire]]`,
			due_date: null,
			display_order: 0
		});

		// Classe B, dans 2 jours, en brouillon : elle garde le sujet caché.
		futureEntryId = (
			await insert('class_journal_entries', {
				class_id: classB,
				entry_date: dayOffset(2),
				is_published: false,
				lesson_content: evaluation(sujet, 'Sujet A'),
				assessment_worksheet_ids: [sujet]
			})
		).id;

		await insert('class_journal_share_tokens', {
			class_id: classA,
			token: TOKEN,
			created_by: teacherId,
			is_active: true
		});

		const s = await TestData.profile().withRole('student').create();
		student = { id: s.id, email: s.email };
		await insert('class_members', { class_id: classA, student_id: s.id, status: 'active' });
		const o = await TestData.profile().withRole('student').create();
		outsider = { id: o.id, email: o.email };
	});

	afterAll(async () => {
		await service.from('class_journal_share_tokens').delete().eq('token', TOKEN);
		await service.from('worksheets').delete().in('id', [sujet, ordinaire]);
		await cleanupAllTestData();
	});

	// --------------------------------------------------------------------------
	// Heure de fin d'une séance
	// --------------------------------------------------------------------------

	describe('fin du cours', () => {
		async function endAt(classId: string, date: string): Promise<string> {
			const { data, error } = await rpc(service)('journal_session_end_at', {
				p_class_id: classId,
				p_date: date
			});
			expect(error).toBeNull();
			return new Date(data as string).toISOString();
		}

		it('deux cours le même jour : la fin du dernier (lundi 15 h, Paris)', async () => {
			// 2026-12-14 est un lundi ; Paris = UTC+1 en hiver.
			expect(await endAt(classA, '2026-12-14')).toBe('2026-12-14T14:00:00.000Z');
		});

		it('séance un jour sans cours : fin de la dernière heure de l’école', async () => {
			expect(await endAt(classA, '2026-12-15')).toBe('2026-12-15T16:30:00.000Z');
		});

		it('classe sans emploi du temps : fin de la dernière heure de l’école', async () => {
			expect(await endAt(classB, '2026-12-14')).toBe('2026-12-14T16:30:00.000Z');
		});

		it('classe sans école : le lendemain à 0 h', async () => {
			expect(await endAt(classC, '2026-12-14')).toBe('2026-12-14T23:00:00.000Z');
		});

		it('fonction interne : refusée à un élève', async () => {
			const client = await createAuthenticatedClient(student.email);
			const { error } = await rpc(client)('journal_session_end_at', {
				p_class_id: classA,
				p_date: '2026-12-14'
			});
			expect(error).not.toBeNull();
		});
	});

	// --------------------------------------------------------------------------
	// Sujet encore caché (séance de la classe B à venir)
	// --------------------------------------------------------------------------

	describe('avant la dernière évaluation', () => {
		it('heure d’ouverture = fin de la séance à venir de la classe B', async () => {
			const { data, error } = await rpc(service)('assessment_release_at', {
				p_worksheet_id: sujet
			});
			expect(error).toBeNull();
			expect(new Date(data as string).getTime()).toBeGreaterThan(Date.now());
		});

		it('fiche ordinaire : aucune heure d’ouverture', async () => {
			const { data } = await rpc(service)('assessment_release_at', {
				p_worksheet_id: ordinaire
			});
			expect(data).toBeNull();
		});

		it('lien public : le sujet ne s’ouvre pas, la fiche ordinaire oui, sans correction', async () => {
			const lecteur = anon();
			const { data: cache } = await rpc(lecteur)('get_worksheet_by_share_token', {
				p_token: TOKEN,
				p_worksheet_id: sujet
			});
			expect(cache).toBeNull();

			const { data: fiche } = await rpc(lecteur)('get_worksheet_by_share_token', {
				p_token: TOKEN,
				p_worksheet_id: ordinaire
			});
			expect((fiche as { id: string; correction_visible: boolean }).id).toBe(ordinaire);
			expect((fiche as { correction_visible: boolean }).correction_visible).toBe(false);
		});

		it('lien public : ni lien ni nom du sujet dans le texte et le travail à faire', async () => {
			const { data, error } = await rpc(anon())('get_class_journal_by_share_token', {
				p_token: TOKEN
			});
			expect(error).toBeNull();
			const json = JSON.stringify(data);
			expect(json).not.toContain(sujet);
			expect(json).not.toContain('Sujet A');
			// Le reste est intact.
			expect(json).toContain('Contrôle sur les suites');
			expect(json).toContain(`[[worksheet:${ordinaire}|Fiche ordinaire]]`);
		});

		it('élève de la classe : sujet caché, signalé par hidden_assessment_worksheets', async () => {
			const client = await createAuthenticatedClient(student.email);
			const { data: fiche, error } = await rpc(client)('get_assessment_worksheet_for_student', {
				p_worksheet_id: sujet
			});
			expect(error).toBeNull();
			expect(fiche).toBeNull();

			const { data: hidden } = await rpc(client)('hidden_assessment_worksheets', {
				p_ids: [sujet, ordinaire]
			});
			expect(hidden).toEqual([sujet]);
		});

		it('page séance de l’élève : ni lien ni nom du sujet, texte et travail compris', async () => {
			const page = await studentEntryPage(student.email, student.id, pastEntryId);
			expect(page).not.toContain(sujet);
			expect(page).not.toContain('Sujet A');
			expect(page).toContain('Contrôle sur les suites');
			expect(page).toContain(`[[worksheet:${ordinaire}|Fiche ordinaire]]`);
		});

		it('élève d’une autre classe : hidden_assessment_worksheets ne dit rien du sujet', async () => {
			const client = await createAuthenticatedClient(outsider.email);
			const { data, error } = await rpc(client)('hidden_assessment_worksheets', {
				p_ids: [sujet]
			});
			expect(error).toBeNull();
			expect(data).toEqual([]);
		});

		it('visiteur sans compte : hidden_assessment_worksheets refusée', async () => {
			const { error } = await rpc(anon())('hidden_assessment_worksheets', { p_ids: [sujet] });
			expect(error).not.toBeNull();
		});

		it('pages de l’élève : le masque retire le sujet, garde la fiche ordinaire', async () => {
			const client = await createAuthenticatedClient(student.email);
			const content = `${evaluation(sujet, 'Sujet A')}\n\n[[worksheet:${ordinaire}|Fiche ordinaire]]`;
			const hide = await assessmentMaskFor(client, [content]);
			const masked = hide(content);
			expect(masked).not.toContain(sujet);
			expect(masked).not.toContain('Sujet A');
			expect(masked).toContain(`[[worksheet:${ordinaire}|Fiche ordinaire]]`);
		});
	});

	describe('enregistrement par le professeur', () => {
		it('création puis modification : les sujets suivent le texte', async () => {
			const prof = (await createAuthenticatedClient(
				(await service.from('profiles').select('email').eq('id', teacherId).single()).data!
					.email as string
			)) as unknown as SupabaseClient<Database>;

			const { data: created, error } = await createJournalEntry(prof, teacherId, {
				classId: classC,
				entryDate: dayOffset(40),
				isPublished: false,
				lessonContent: `${evaluation(ordinaire, 'Fiche ordinaire')}\n\nVoir [[worksheet:${sujet}|hors encadré]]`
			});
			expect(error).toBeNull();
			const read = async () =>
				(
					await service
						.from('class_journal_entries')
						.select('assessment_worksheet_ids')
						.eq('id', created!.id)
						.single()
				).data?.assessment_worksheet_ids;
			expect(await read()).toEqual([ordinaire]);

			const { error: updateError } = await updateJournalEntry(prof, created!.id, teacherId, {
				lessonContent: 'Plus de sujet.'
			});
			expect(updateError).toBeNull();
			expect(await read()).toEqual([]);

			await service.from('class_journal_entries').delete().eq('id', created!.id);
		});
	});

	// --------------------------------------------------------------------------
	// Sujet ouvert (séance de la classe B retirée)
	// --------------------------------------------------------------------------

	describe('après la dernière évaluation', () => {
		beforeAll(async () => {
			const { data, error } = await service
				.from('class_journal_entries')
				.delete()
				.eq('id', futureEntryId)
				.select('id');
			if (error || data?.length !== 1) throw new Error('séance à venir non retirée');
		});

		it('lien public : sujet ouvert, avec la correction', async () => {
			const { data } = await rpc(anon())('get_worksheet_by_share_token', {
				p_token: TOKEN,
				p_worksheet_id: sujet
			});
			expect((data as { id: string }).id).toBe(sujet);
			expect((data as { correction_visible: boolean }).correction_visible).toBe(true);
		});

		it('lien public : le sujet réapparaît dans le texte', async () => {
			const { data } = await rpc(anon())('get_class_journal_by_share_token', { p_token: TOKEN });
			expect(JSON.stringify(data)).toContain(`[[worksheet:${sujet}|Sujet A]]`);
		});

		it('page séance de l’élève : le sujet réapparaît', async () => {
			const page = await studentEntryPage(student.email, student.id, pastEntryId);
			expect(page).toContain(`[[worksheet:${sujet}|Sujet A]]`);
		});

		it('élève de la classe : sujet ouvert, avec la correction', async () => {
			const client = await createAuthenticatedClient(student.email);
			const { data, error } = await rpc(client)('get_assessment_worksheet_for_student', {
				p_worksheet_id: sujet
			});
			expect(error).toBeNull();
			expect((data as { id: string }).id).toBe(sujet);
			expect((data as { correction_visible: boolean }).correction_visible).toBe(true);
		});

		it('élève d’une autre classe : rien', async () => {
			const client = await createAuthenticatedClient(outsider.email);
			const { data } = await rpc(client)('get_assessment_worksheet_for_student', {
				p_worksheet_id: sujet
			});
			expect(data).toBeNull();
		});

		it('élève de la classe : une fiche ordinaire n’est pas un sujet (rien)', async () => {
			const client = await createAuthenticatedClient(student.email);
			const { data } = await rpc(client)('get_assessment_worksheet_for_student', {
				p_worksheet_id: ordinaire
			});
			expect(data).toBeNull();
		});

		it('visiteur sans compte : get_assessment_worksheet_for_student refusée', async () => {
			const { error } = await rpc(anon())('get_assessment_worksheet_for_student', {
				p_worksheet_id: sujet
			});
			expect(error).not.toBeNull();
		});

		it('une séance ajoutée plus tard re-cache le sujet', async () => {
			const { data: entry, error } = await service
				.from('class_journal_entries')
				.insert({
					class_id: classC,
					entry_date: dayOffset(5),
					is_published: false,
					lesson_content: evaluation(sujet, 'Sujet A'),
					assessment_worksheet_ids: [sujet]
				} as never)
				.select('id')
				.single();
			if (error) throw new Error(error.message);

			const { data } = await rpc(anon())('get_worksheet_by_share_token', {
				p_token: TOKEN,
				p_worksheet_id: sujet
			});
			expect(data).toBeNull();

			await service
				.from('class_journal_entries')
				.delete()
				.eq('id', (entry as { id: string }).id);
		});
	});

	it('une séance a 50 sujets au plus', async () => {
		const ids = Array.from({ length: 51 }, () => crypto.randomUUID());
		const { error } = await service.from('class_journal_entries').insert({
			class_id: classC,
			entry_date: dayOffset(30),
			assessment_worksheet_ids: ids
		} as never);
		expect(error?.code).toBe('23514');
	});
});
