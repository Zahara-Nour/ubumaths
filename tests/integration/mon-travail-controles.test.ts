/**
 * « Mon travail » : le contrôle cité par un travail à faire (base locale)
 * ======================================================================
 *
 * Modules : src/lib/server/journal-homework-assessments.ts, journal-add-assessment.ts,
 * student-inbox.ts (source `assessment` et ligne du cahier), journal-homework-worksheets.ts
 * (compte du prof).
 * Décision : docs/adr/0053-mon-travail-le-cahier-de-texte-donne-le-travail-de-la-classe.md
 * Comportements validés : docs/wip/mon-travail-progress.md, PR 6 (Q28 à Q33).
 *
 * Aucun accès nouveau (question d'accès tranchée par David, 2026-12-13) : tout passe par les
 * clients CONNECTÉS (RLS). Le décor est posé par `pg` (superutilisateur), les vérifications
 * d'écriture aussi : un refus RLS rendrait zéro ligne sans erreur.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll, beforeEach, vi } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import type { Client } from 'pg';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import { assignEvaluation } from '#lib/server/evaluations.ts';
import { getStudentWorkInbox } from '#lib/server/student-inbox.ts';
import {
	giveAssessmentToClass,
	readClassAssessmentStates,
	readStudentHomeworkAssessments
} from '#lib/server/journal-homework-assessments.ts';
import { countAutoDoneStudents } from '#lib/server/journal-homework-worksheets.ts';
import {
	addAssessmentToJournal,
	readAddAssessmentForm
} from '#lib/server/journal-add-assessment.ts';
import type { Database } from '#lib/types/database.ts';
import type { WorkItem } from '#lib/types/student-inbox.ts';

// ============================================================================
// CONSTANTS
// ============================================================================

// Panne provoquée de l'assignation (raccourci) : exception imprévue, après l'écriture de la ligne
const panne = vi.hoisted(() => ({ active: false }));
vi.mock('#lib/server/journal-homework-assessments.ts', async (importOriginal) => {
	const original =
		await importOriginal<typeof import('#lib/server/journal-homework-assessments.ts')>();
	return {
		...original,
		giveAssessmentToClass: (...args: Parameters<typeof original.giveAssessmentToClass>) =>
			panne.active
				? Promise.reject(new Error('panne provoquée'))
				: original.giveAssessmentToClass(...args)
	};
});

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const CLIENT_OPTIONS = { auth: { persistSession: false, autoRefreshToken: false } };

const RUN = `itest-controles-cites-${Date.now().toString(36)}`;
const ITEMS = [{ category: 'entiers/1', quantity: 2, delay: 20 }];

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let profId: string;
let prof: SupabaseClient<Database>;
let autreProfId: string;
let leaId: string;
let lea: SupabaseClient<Database>;
let hugoId: string;
let zoeId: string;
let zoe: SupabaseClient<Database>;

/** Classe de Léa et Hugo, sans emploi du temps */
let classeId: string;
/** Classe de Zoé : destinataire de rien */
let autreClasseId: string;
let classeInactiveId: string;
let today: string;

// ============================================================================
// FUNCTIONS
// ============================================================================

async function sql<T = Record<string, unknown>>(
	query: string,
	params: unknown[] = []
): Promise<T[]> {
	return (await pg.query(query, params)).rows as T[];
}

async function un<T = Record<string, unknown>>(query: string, params: unknown[] = []): Promise<T> {
	const rows = await sql<T>(query, params);
	expect(rows).toHaveLength(1);
	return rows[0];
}

async function connecte(email: string): Promise<SupabaseClient<Database>> {
	const client = createClient<Database>(SUPABASE_URL, ANON_KEY, CLIENT_OPTIONS);
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

function isoPlus(days: number): string {
	return new Date(Date.parse(`${today}T00:00:00Z`) + days * 86_400_000).toISOString().slice(0, 10);
}

/** Série + contrôle posés par pg ; `echeance` : dans 5 jours (échéance du contrôle) */
async function nouveauControle(
	options: {
		statut?: 'draft' | 'published' | 'archived';
		auteur?: string;
		sansEcheance?: boolean;
	} = {}
): Promise<string> {
	const auteur = options.auteur ?? profId;
	const serie = await un<{ id: string }>(
		`insert into public.series (title, grade, items, created_by)
		 values ($1, '6', $2, $3) returning id`,
		[`Contrôle ${RUN}`, JSON.stringify(ITEMS), auteur]
	);
	return (
		await un<{ id: string }>(
			`insert into public.evaluations (series_id, form, status, created_by, deadline)
			 values ($1, 'interactive', $2, $3,
			         case when $4 then null else now() + interval '5 days' end) returning id`,
			[serie.id, options.statut ?? 'published', auteur, options.sansEcheance ?? false]
		)
	).id;
}

async function donner(
	controleId: string,
	cible: { classe?: string; eleve?: string }
): Promise<string> {
	return (
		await un<{ id: string }>(
			`insert into public.evaluation_assignments (evaluation_id, class_id, student_id, assigned_by)
			 values ($1, $2, $3, $4) returning id`,
			[controleId, cible.classe ?? null, cible.eleve ?? null, profId]
		)
	).id;
}

/** Une tentative de l'élève ; `terminee: false` : commencée, pas envoyée */
async function tentative(controleId: string, eleveId: string, terminee: boolean): Promise<void> {
	await sql(
		`insert into public.test_sessions (user_id, mode, items, total_questions, evaluation_id, completed_at)
		 values ($1, 'interactive', $2, 2, $3, case when $4 then now() else null end)`,
		[eleveId, JSON.stringify(ITEMS), controleId, terminee]
	);
}

function cite(controleId: string, texte = ''): string {
	return `${texte}[[assessment:${controleId}|Contrôle ${RUN}]]`;
}

/** Une ligne du cahier, séance d'hier non publiée, échéance dans 3 jours */
async function ligne(content: string): Promise<{ id: string; entryDate: string }> {
	const entry = await un<{ id: string; entry_date: string }>(
		`insert into public.class_journal_entries (class_id, entry_date, lesson_content, is_published)
		 values ($1, current_date - 1, 'Brouillon', false)
		 returning id, to_char(entry_date, 'YYYY-MM-DD') as entry_date`,
		[classeId]
	);
	const hw = await un<{ id: string }>(
		`insert into public.journal_entry_homework (entry_id, content, due_date, display_order)
		 values ($1, $2, current_date + 3, 0) returning id`,
		[entry.id, content]
	);
	return { id: hw.id, entryDate: entry.entry_date };
}

/** Toutes les cartes de « Mon travail » de l'élève */
async function cartes(client: SupabaseClient<Database>, eleveId: string): Promise<WorkItem[]> {
	const inbox = await getStudentWorkInbox(client as never, eleveId);
	return [
		...inbox.late,
		...inbox.thisWeek,
		...inbox.later,
		...inbox.noDeadline,
		...inbox.doneRecently
	];
}

async function carteDe(homeworkId: string): Promise<WorkItem | undefined> {
	return (await cartes(lea, leaId)).find((c) => c.source === 'homework' && c.itemId === homeworkId);
}

async function assignationsDe(controleId: string): Promise<{ class_id: string | null }[]> {
	return sql('select class_id from public.evaluation_assignments where evaluation_id = $1', [
		controleId
	]);
}

const acteur = () => ({ id: profId, isAdmin: false });

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	pg = await getPostgresClient();
	today = (await un<{ d: string }>(`select to_char(current_date, 'YYYY-MM-DD') as d`)).d;

	const p = await TestData.profile().withRole('teacher').create();
	// Mono-professeur : « l'autre professeur » est l'admin, propriétaire d'un contrôle que le prof ne lit pas
	const p2 = await TestData.profile().withRole('admin').create();
	const l = await TestData.profile().withRole('student').create();
	const h = await TestData.profile().withRole('student').create();
	const z = await TestData.profile().withRole('student').create();
	profId = p.id;
	autreProfId = p2.id;
	leaId = l.id;
	hugoId = h.id;
	zoeId = z.id;

	classeId = ((await TestData.class().create()) as { id: string }).id;
	autreClasseId = ((await TestData.class().create()) as { id: string }).id;
	classeInactiveId = ((await TestData.class().create()) as { id: string }).id;
	await sql('update public.classes set is_active = false where id = $1', [classeInactiveId]);
	await sql(
		`insert into public.class_members (class_id, student_id, joined_at)
		 values ($1, $2, now() - interval '30 days'), ($1, $3, now() - interval '30 days'),
		        ($4, $5, now() - interval '30 days')`,
		[classeId, leaId, hugoId, autreClasseId, zoeId]
	);
	prof = await connecte(p.email);
	lea = await connecte(l.email);
	zoe = await connecte(z.email);
});

afterAll(async () => {
	await sql('delete from public.class_journal_entries where class_id = any($1::uuid[])', [
		[classeId, autreClasseId, classeInactiveId]
	]);
	await sql('delete from public.test_sessions where user_id = any($1::uuid[])', [
		[leaId, hugoId, zoeId]
	]);
	await sql('delete from public.evaluation_assignments where assigned_by = any($1::uuid[])', [
		[profId, autreProfId]
	]);
	await sql('delete from public.evaluations where created_by = any($1::uuid[])', [
		[profId, autreProfId]
	]);
	await sql('delete from public.series where created_by = any($1::uuid[])', [
		[profId, autreProfId]
	]);
	await cleanupAllTestData();
	await pg.end();
});

beforeEach(async () => {
	await sql('delete from public.class_journal_entries where class_id = any($1::uuid[])', [
		[classeId, autreClasseId, classeInactiveId]
	]);
});

// ============================================================================
// TESTS — « Mon travail » de l'élève
// ============================================================================

describe('« Mon travail » de l’élève', () => {
	it('Q28 et Q29 : contrôle donné à la classe, ligne qui ne fait que citer : une seule carte, celle du contrôle', async () => {
		const controle = await nouveauControle();
		const assignation = await donner(controle, { classe: classeId });
		const { id } = await ligne(cite(controle));

		const toutes = await cartes(lea, leaId);
		// La carte du contrôle reste dans « Mon travail » (échéance du contrôle)
		const carteControle = toutes.find((c) => c.source === 'assessment' && c.itemId === controle);
		expect(carteControle).toMatchObject({
			assignmentId: assignation,
			href: `/automaths/test?assignment=${assignation}`
		});
		// … et la ligne du cahier n'a pas de carte à part
		expect(toutes.find((c) => c.source === 'homework' && c.itemId === id)).toBeUndefined();
	});

	it('PR 7 (b) : contrôle donné SANS date limite : la ligne qui ne fait que le citer garde sa carte, sa date et le lien', async () => {
		const controle = await nouveauControle({ sansEcheance: true });
		const assignation = await donner(controle, { classe: classeId });
		const { id } = await ligne(cite(controle));

		expect(await carteDe(id)).toMatchObject({
			status: 'todo',
			homeworkAutomatic: true,
			citedAssessments: {
				notGiven: false,
				links: { [controle]: `/automaths/test?assignment=${assignation}` }
			}
		});
	});

	it('Q29 : ligne mixte (texte en plus) : sa carte reste, cochable, avec l’avancement', async () => {
		const controle = await nouveauControle();
		await donner(controle, { classe: classeId });
		const { id } = await ligne(cite(controle, 'Réviser les fiches avant : '));

		expect(await carteDe(id)).toMatchObject({
			status: 'todo',
			homeworkAutomatic: false,
			citedAssessments: { automatic: false, notGiven: false, done: 0, total: 1 }
		});
	});

	it('Q29 : la ligne qui cite un contrôle ET une fiche garde sa carte', async () => {
		const controle = await nouveauControle();
		await donner(controle, { classe: classeId });
		const fiche = '11111111-1111-4111-8111-111111111111';
		const { id } = await ligne(`${cite(controle)} [[worksheet:${fiche}|Fiche]]`);

		expect(await carteDe(id)).toBeDefined();
	});

	it('Q31 : contrôle pas encore donné : la ligne a sa carte, sans lien, « pas encore donné »', async () => {
		const controle = await nouveauControle();
		const { id } = await ligne(cite(controle));

		expect(await carteDe(id)).toMatchObject({
			status: 'todo',
			homeworkAutomatic: true,
			citedAssessments: { notGiven: true, links: { [controle]: null } }
		});
	});

	it('donné à une AUTRE classe : l’élève n’en voit rien (RLS), pas donné', async () => {
		const controle = await nouveauControle();
		await donner(controle, { classe: autreClasseId });
		const { id } = await ligne(cite(controle));

		expect(await carteDe(id)).toMatchObject({
			citedAssessments: { notGiven: true, links: { [controle]: null } }
		});
	});

	it('brouillon : même posé à la classe, jamais lisible : pas donné', async () => {
		const controle = await nouveauControle({ statut: 'draft' });
		await donner(controle, { classe: classeId });
		const { id } = await ligne(cite(controle));

		expect(await carteDe(id)).toMatchObject({ citedAssessments: { notGiven: true } });
	});

	it('un élève d’une autre classe qui lirait la ligne : pas donné, aucun lien', async () => {
		const controle = await nouveauControle();
		await donner(controle, { classe: classeId });

		const lu = await readStudentHomeworkAssessments(zoe as never, zoeId, [
			{ homeworkId: 'hw-x', classId: classeId, content: cite(controle) }
		]);
		expect(lu.get('hw-x')).toMatchObject({ notGiven: true, links: { [controle]: null } });
	});

	it('archivé et donné : lien conservé, et la ligne garde sa carte (le contrôle n’a plus la sienne)', async () => {
		const controle = await nouveauControle({ statut: 'archived' });
		const assignation = await donner(controle, { classe: classeId });
		const { id } = await ligne(cite(controle));

		expect(await carteDe(id)).toMatchObject({
			citedAssessments: {
				notGiven: false,
				links: { [controle]: `/automaths/test?assignment=${assignation}` }
			}
		});
	});

	it('Q30 : tentative terminée : « faite », lien vers les résultats ; tentative en cours : le lien reprend', async () => {
		const controle = await nouveauControle({ statut: 'archived' });
		const assignation = await donner(controle, { eleve: leaId });
		const { id } = await ligne(cite(controle));
		await tentative(controle, leaId, true);

		const faite = await carteDe(id);
		expect(faite).toMatchObject({
			status: 'done',
			citedAssessments: {
				done: 1,
				links: { [controle]: `/dashboard/student/assessments/${assignation}/results` }
			}
		});
		expect(faite?.doneAt).not.toBeNull();

		await tentative(controle, leaId, false);
		expect((await carteDe(id))?.citedAssessments?.links[controle]).toBe(
			`/automaths/test?assignment=${assignation}`
		);
	});
});

// ============================================================================
// TESTS — prof
// ============================================================================

describe('Prof : compte et état dans l’éditeur', () => {
	it('« 1 / 2 » : seuls les élèves qui ont terminé une tentative sont comptés (le prof lit leurs séances)', async () => {
		const controle = await nouveauControle();
		await donner(controle, { classe: classeId });
		const { id, entryDate } = await ligne(cite(controle));
		await tentative(controle, hugoId, true);
		// Léa a commencé sans envoyer : pas faite
		await tentative(controle, leaId, false);

		const compte = await countAutoDoneStudents(prof as never, { classId: classeId, entryDate }, [
			{ id, content: cite(controle), dueDate: isoPlus(3) }
		]);
		expect(compte).toEqual({ [id]: 1 });
	});

	it('donné, pas encore donné, archivé, brouillon, d’un autre prof (illisible)', async () => {
		const donne = await nouveauControle();
		await donner(donne, { classe: classeId });
		const pasDonne = await nouveauControle();
		const archive = await nouveauControle({ statut: 'archived' });
		const brouillon = await nouveauControle({ statut: 'draft' });
		const dUnAutre = await nouveauControle({ auteur: autreProfId });

		const etats = await readClassAssessmentStates(prof as never, classeId, [
			donne,
			pasDonne,
			archive,
			brouillon,
			dUnAutre
		]);
		expect(etats).toEqual({
			[donne]: 'given',
			[pasDonne]: 'not_given',
			[archive]: 'archived',
			[brouillon]: 'draft',
			[dUnAutre]: 'unknown'
		});
	});

	it('« Le donner à la classe » : une assignation, idempotente, que l’élève voit aussitôt', async () => {
		const controle = await nouveauControle();

		expect(await giveAssessmentToClass(prof as never, acteur(), classeId, controle)).toMatchObject({
			ok: true,
			created: true
		});
		expect(await giveAssessmentToClass(prof as never, acteur(), classeId, controle)).toMatchObject({
			ok: true,
			created: false
		});
		expect(await assignationsDe(controle)).toEqual([{ class_id: classeId }]);

		const { id } = await ligne(cite(controle));
		expect(await carteDe(id)).toBeUndefined();
		expect(
			(await cartes(lea, leaId)).find((c) => c.source === 'assessment' && c.itemId === controle)
		).toBeDefined();
	});

	it('refusé, rien d’écrit : brouillon, archivé, d’un autre prof, classe inactive', async () => {
		const brouillon = await nouveauControle({ statut: 'draft' });
		const archive = await nouveauControle({ statut: 'archived' });
		const dUnAutre = await nouveauControle({ auteur: autreProfId });
		const normal = await nouveauControle();

		expect(await giveAssessmentToClass(prof as never, acteur(), classeId, brouillon)).toMatchObject(
			{ ok: false, status: 400 }
		);
		expect(await giveAssessmentToClass(prof as never, acteur(), classeId, archive)).toMatchObject({
			ok: false,
			status: 409
		});
		// Le contrôle d'un autre prof est invisible sous la RLS : 404 (jamais assigné)
		const autre = await giveAssessmentToClass(prof as never, acteur(), classeId, dUnAutre);
		expect(autre.ok).toBe(false);
		expect([403, 404]).toContain(autre.ok ? 0 : autre.status);
		expect(
			await giveAssessmentToClass(prof as never, acteur(), classeInactiveId, normal)
		).toMatchObject({ ok: false, status: 404 });
		for (const id of [brouillon, archive, dUnAutre, normal]) {
			expect(await assignationsDe(id)).toEqual([]);
		}
	});
});

// ============================================================================
// TESTS — « Ajouter au cahier de texte » depuis le contrôle (Q32)
// ============================================================================

describe('Raccourci « Ajouter au cahier de texte »', () => {
	const entree = (controleId: string, surcharge: Record<string, unknown> = {}) => ({
		classId: classeId,
		assessmentId: controleId,
		entryDate: today,
		dueDate: isoPlus(3),
		extraText: '',
		giveToClass: true,
		...surcharge
	});

	it('séance créée, ligne qui ne fait que citer, contrôle donné à la classe', async () => {
		const controle = await nouveauControle();

		const form = await readAddAssessmentForm(prof as never, {
			classId: classeId,
			assessmentId: controle,
			today
		});
		expect(form).toMatchObject({ entryDate: today, given: false, alreadyCited: [] });

		const result = await addAssessmentToJournal(prof as never, acteur(), entree(controle));
		expect(result).toMatchObject({ ok: true, entryDate: today, given: true });

		const lignes = await sql<{ content: string }>(
			`select h.content from public.journal_entry_homework h
			 join public.class_journal_entries e on e.id = h.entry_id
			 where e.class_id = $1`,
			[classeId]
		);
		expect(lignes).toEqual([{ content: `[[assessment:${controle}|Contrôle ${RUN}]]` }]);
		expect(await assignationsDe(controle)).toEqual([{ class_id: classeId }]);

		const again = await readAddAssessmentForm(prof as never, {
			classId: classeId,
			assessmentId: controle,
			today
		});
		expect(again).toMatchObject({ given: true, alreadyCited: [{ dueDate: isoPlus(3) }] });
	});

	it('brouillon : refusé, ni séance ni ligne ni assignation', async () => {
		const controle = await nouveauControle({ statut: 'draft' });
		const result = await addAssessmentToJournal(
			prof as never,
			acteur(),
			entree(controle, { giveToClass: false })
		);
		expect(result).toMatchObject({ ok: false, status: 400 });
		expect(
			await sql('select id from public.class_journal_entries where class_id = $1', [classeId])
		).toEqual([]);
		expect(await assignationsDe(controle)).toEqual([]);
	});

	it('archivé à donner : refusé (409), ni séance ni ligne ni assignation', async () => {
		const controle = await nouveauControle({ statut: 'archived' });
		const result = await addAssessmentToJournal(prof as never, acteur(), entree(controle));
		expect(result).toMatchObject({ ok: false, status: 409 });
		expect(
			await sql('select id from public.class_journal_entries where class_id = $1', [classeId])
		).toEqual([]);
		expect(await assignationsDe(controle)).toEqual([]);
	});

	it('assignation en exception, séance créée : séance effacée, rien de donné', async () => {
		const controle = await nouveauControle();
		panne.active = true;
		try {
			const result = await addAssessmentToJournal(prof as never, acteur(), entree(controle));
			expect(result).toMatchObject({ ok: false, status: 500 });
		} finally {
			panne.active = false;
		}
		expect(
			await sql('select id from public.class_journal_entries where class_id = $1', [classeId])
		).toEqual([]);
		expect(await assignationsDe(controle)).toEqual([]);
	});

	it('assignation en exception, séance existante : sa liste d’avant est remise, séance gardée', async () => {
		const controle = await nouveauControle();
		const seance = await un<{ id: string }>(
			`insert into public.class_journal_entries (class_id, entry_date)
			 values ($1, $2) returning id`,
			[classeId, today]
		);
		await sql(
			`insert into public.journal_entry_homework (entry_id, content, display_order)
			 values ($1, 'Relire le cours', 0)`,
			[seance.id]
		);
		panne.active = true;
		try {
			const result = await addAssessmentToJournal(prof as never, acteur(), entree(controle));
			expect(result).toMatchObject({ ok: false, status: 500 });
		} finally {
			panne.active = false;
		}
		expect(
			await sql('select id from public.class_journal_entries where class_id = $1', [classeId])
		).toEqual([{ id: seance.id }]);
		expect(
			await sql('select content from public.journal_entry_homework where entry_id = $1', [
				seance.id
			])
		).toEqual([{ content: 'Relire le cours' }]);
		expect(await assignationsDe(controle)).toEqual([]);
	});

	it('contrôle d’un autre professeur : refusé, ni séance ni ligne', async () => {
		const controle = await nouveauControle({ auteur: autreProfId });
		const result = await addAssessmentToJournal(prof as never, acteur(), entree(controle));
		expect(result.ok).toBe(false);
		expect([403, 404]).toContain(result.ok ? 0 : result.status);
		expect(
			await sql('select id from public.class_journal_entries where class_id = $1', [classeId])
		).toEqual([]);
	});
});

// ============================================================================
// TESTS — un contrôle ne se donne qu'une fois à une classe, et qu'une fois à un élève (PR 7 (a))
// ============================================================================

describe('Unicité des assignations d’un contrôle', () => {
	async function codeDErreur(requete: () => Promise<unknown>): Promise<string | undefined> {
		try {
			await requete();
			return undefined;
		} catch (e) {
			return (e as { code?: string }).code;
		}
	}

	it('même classe deux fois : refusé (23505) ; une autre classe, ou un autre contrôle : accepté', async () => {
		const controle = await nouveauControle();
		const autre = await nouveauControle();
		await donner(controle, { classe: classeId });

		expect(await codeDErreur(() => donner(controle, { classe: classeId }))).toBe('23505');
		expect(await codeDErreur(() => donner(controle, { classe: autreClasseId }))).toBeUndefined();
		expect(await codeDErreur(() => donner(autre, { classe: classeId }))).toBeUndefined();
	});

	it('même élève nommé deux fois : refusé (23505) ; nommé ET par sa classe : accepté', async () => {
		const controle = await nouveauControle();
		await donner(controle, { eleve: leaId });

		expect(await codeDErreur(() => donner(controle, { eleve: leaId }))).toBe('23505');
		expect(await codeDErreur(() => donner(controle, { classe: classeId }))).toBeUndefined();
	});

	it('« Le donner à la classe » déjà fait par la base : le prof lit « déjà donné », une seule assignation', async () => {
		const controle = await nouveauControle();
		await donner(controle, { classe: classeId });
		await expect(
			assignEvaluation(prof as never, controle, { class_ids: [classeId] }, acteur())
		).rejects.toMatchObject({ status: 409 });
		expect(await assignationsDe(controle)).toEqual([{ class_id: classeId }]);
	});
});
