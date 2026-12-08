/**
 * Couverture d'une séance — pastilles de points et origine de chaque point
 * ========================================================================
 *
 * Comportements validés par David (chantier `cahier-de-texte`, PR 3, 2026-12-08) :
 * - le texte fait foi : une pastille `[[point:…]]` dans la séance OU dans un
 *   travail à faire compte (`manual`), une ressource citée apporte ses points
 *   (`auto`) ; plus aucune case cochée (une ancienne ligne sans pastille part) ;
 * - chaque point dit d'où il vient (pastille, puis ressources) ;
 * - un point archivé ou disparu ne compte pas, même en pastille (L2, E1) ;
 * - pastille + ressource sur le même point : compté une fois, deux origines (L1).
 */
import { describe, it, expect } from 'vitest';
import {
	computeEntryCoverage,
	EntryNotReadableError,
	reconcileCoverage
} from '../curriculum-coverage';
import { createFakeSupabase, journalEntryPointsResponse, type Call } from './helpers/fake-supabase';

const ENTRY = 'entry-1';
const P_TANGENTE = '11111111-1111-4111-8111-111111111111';
const P_DERIVEE = '22222222-2222-4222-8222-222222222222';
const P_ARCHIVE = '33333333-3333-4333-8333-333333333333';
const P_DISPARU = '44444444-4444-4444-8444-444444444444';
const P_DEVOIR = '55555555-5555-4555-8555-555555555555';
const EXO = '66666666-6666-4666-8666-666666666666';
const SERIE = '77777777-7777-4777-8777-777777777777';
const T_SERIE = '88888888-8888-4888-8888-888888888888';

const P_AUTRE_NIVEAU = '99999999-9999-4999-8999-999999999991';
const P_AUTOMATISME = '99999999-9999-4999-8999-999999999992';

const POINTS = [
	{ id: P_TANGENTE, archived_at: null, grade: '1SPE' },
	{ id: P_DERIVEE, archived_at: null, grade: '1SPE' },
	{ id: P_DEVOIR, archived_at: null, grade: '1SPE' },
	{ id: P_ARCHIVE, archived_at: '2026-10-01T00:00:00Z', grade: '1SPE' },
	// Points de 2de : l'un hors de l'arbre de la classe, l'autre dans sa liste d'automatismes
	{ id: P_AUTRE_NIVEAU, archived_at: null, grade: '2NDE' },
	{ id: P_AUTOMATISME, archived_at: null, grade: '2NDE' }
	// P_DISPARU : absent de la base
];

function inIds(calls: Call[]): string[] {
	return (calls.find((c) => c.method === 'in')?.args[1] as string[]) ?? [];
}

function fakeFor(
	lesson: string,
	homework: string[] = [],
	existing: { point_id: string; source: string }[] = []
) {
	return createFakeSupabase((table, calls) => {
		switch (table) {
			case 'journal_entry_activities':
				return { data: [] };
			case 'class_journal_entries':
				return { data: { lesson_content: lesson, classes: { grade: '1SPE' } } };
			case 'journal_entry_homework':
				return { data: homework.map((content) => ({ content })) };
			case 'curriculum_point_automatismes':
				return { data: [{ point_id: P_AUTOMATISME }] };
			case 'exercise_curriculum_points':
				return { data: [{ exercise_id: EXO, point_id: P_DERIVEE }] };
			case 'series':
				return { data: [{ id: SERIE, items: [{ templateId: T_SERIE, quantity: 1, delay: 20 }] }] };
			case 'question_templates':
				return { data: [{ id: T_SERIE }] };
			case 'question_template_points':
				return {
					data: [
						{ template_id: T_SERIE, point_id: P_TANGENTE, curriculum_points: { grade: '1SPE' } }
					]
				};
			case 'curriculum_points':
				return { data: POINTS.filter((p) => inIds(calls).includes(p.id)) };
			case 'journal_entry_points':
				return journalEntryPointsResponse(calls, existing);
			default:
				throw new Error(`Table inattendue : ${table}`);
		}
	});
}

const pastille = (id: string, label = 'Point') => `[[point:${id}|${label}]]`;

function upserted(fake: ReturnType<typeof fakeFor>) {
	const call = fake
		.on('journal_entry_points')
		.flatMap((q) => q.calls)
		.find((c) => c.method === 'upsert');
	return ((call?.args[0] ?? []) as { point_id: string; source: string }[])
		.map((r) => `${r.point_id}:${r.source}`)
		.sort();
}

function deleted(fake: ReturnType<typeof fakeFor>): string[] {
	const query = fake
		.on('journal_entry_points')
		.find((q) => q.calls.some((c) => c.method === 'delete'));
	return query ? inIds(query.calls) : [];
}

describe('computeEntryCoverage — origines', () => {
	it('une pastille du texte apporte son point, origine « pastille »', async () => {
		const fake = fakeFor(`Tangente ${pastille(P_TANGENTE)}.`);
		const { origins } = await computeEntryCoverage(fake.client as never, ENTRY);
		expect([...origins.entries()]).toEqual([[P_TANGENTE, [{ kind: 'pastille' }]]]);
	});

	it('une pastille dans un travail à faire compte aussi', async () => {
		const fake = fakeFor('Cours.', [`Revoir ${pastille(P_DEVOIR)}`]);
		const { origins } = await computeEntryCoverage(fake.client as never, ENTRY);
		expect([...origins.keys()]).toEqual([P_DEVOIR]);
	});

	it('pastille + série citée sur le même point : un point, deux origines (pastille d’abord)', async () => {
		const fake = fakeFor(`${pastille(P_TANGENTE)} puis [[series:${SERIE}|Tangentes]]`);
		const { origins } = await computeEntryCoverage(fake.client as never, ENTRY);
		expect(origins.get(P_TANGENTE)).toEqual([
			{ kind: 'pastille' },
			{ kind: 'reference', label: 'Tangentes' }
		]);
	});

	it('un exercice cité apporte ses points, avec le libellé de la référence', async () => {
		const fake = fakeFor(`[[exercise:${EXO}|Exercice 5]]`);
		const { origins } = await computeEntryCoverage(fake.client as never, ENTRY);
		expect(origins.get(P_DERIVEE)).toEqual([{ kind: 'reference', label: 'Exercice 5' }]);
	});

	it('une pastille de point archivé ou disparu ne compte pas', async () => {
		const fake = fakeFor(`${pastille(P_ARCHIVE)} ${pastille(P_DISPARU)} ${pastille(P_TANGENTE)}`);
		const { origins } = await computeEntryCoverage(fake.client as never, ENTRY);
		expect([...origins.keys()]).toEqual([P_TANGENTE]);
	});

	it('une pastille d’un point hors du programme de la classe ne compte pas, sauf automatisme (revue F10)', async () => {
		const fake = fakeFor(`${pastille(P_AUTRE_NIVEAU)} ${pastille(P_AUTOMATISME)}`);
		const { origins } = await computeEntryCoverage(fake.client as never, ENTRY);
		expect([...origins.keys()]).toEqual([P_AUTOMATISME]);
	});

	it('séance illisible (RLS : zéro ligne) : lève, ne rend pas une couverture vide (revue F3)', async () => {
		const fake = createFakeSupabase((table) => {
			if (table === 'class_journal_entries') return { data: null };
			return { data: [] };
		});
		await expect(computeEntryCoverage(fake.client as never, ENTRY)).rejects.toBeInstanceOf(
			EntryNotReadableError
		);
	});

	it('une pastille citée deux fois compte une fois', async () => {
		const fake = fakeFor(`${pastille(P_TANGENTE)} et ${pastille(P_TANGENTE, 'autre libellé')}`);
		const { origins } = await computeEntryCoverage(fake.client as never, ENTRY);
		expect(origins.get(P_TANGENTE)).toEqual([{ kind: 'pastille' }]);
	});
});

describe('reconcileCoverage — le texte fait foi', () => {
	it('pastille → manual, ressource seule → auto', async () => {
		const fake = fakeFor(`${pastille(P_TANGENTE)} [[exercise:${EXO}|Exercice 5]]`);
		await reconcileCoverage(fake.client as never, ENTRY);
		expect(upserted(fake)).toEqual([`${P_DERIVEE}:auto`, `${P_TANGENTE}:manual`].sort());
	});

	it('pastille ajoutée sur un point déjà auto : la ligne passe en manual', async () => {
		const fake = fakeFor(
			`${pastille(P_DERIVEE)} [[exercise:${EXO}|Exercice 5]]`,
			[],
			[{ point_id: P_DERIVEE, source: 'auto' }]
		);
		await reconcileCoverage(fake.client as never, ENTRY);
		expect(upserted(fake)).toEqual([`${P_DERIVEE}:manual`]);
	});

	it('pastille retirée, ressource restée : la ligne repasse en auto', async () => {
		const fake = fakeFor(
			`[[exercise:${EXO}|Exercice 5]]`,
			[],
			[{ point_id: P_DERIVEE, source: 'manual' }]
		);
		await reconcileCoverage(fake.client as never, ENTRY);
		expect(upserted(fake)).toEqual([`${P_DERIVEE}:auto`]);
		expect(deleted(fake)).toEqual([]);
	});

	it('une ancienne case cochée sans pastille est retirée (L5)', async () => {
		const fake = fakeFor('Cours sans pastille.', [], [{ point_id: P_TANGENTE, source: 'manual' }]);
		await reconcileCoverage(fake.client as never, ENTRY);
		expect(deleted(fake)).toEqual([P_TANGENTE]);
	});

	it('rien ne change → aucune écriture', async () => {
		const fake = fakeFor(pastille(P_TANGENTE), [], [{ point_id: P_TANGENTE, source: 'manual' }]);
		await reconcileCoverage(fake.client as never, ENTRY);
		expect(upserted(fake)).toEqual([]);
		expect(deleted(fake)).toEqual([]);
	});

	it('une suppression refusée en silence (RLS) lève', async () => {
		const fake = createFakeSupabase((table, calls) => {
			if (table === 'journal_entry_points') {
				if (calls.some((c) => c.method === 'delete')) return { data: [] };
				return { data: [{ point_id: P_TANGENTE, source: 'manual' }] };
			}
			if (table === 'class_journal_entries') {
				return { data: { lesson_content: 'vide', classes: { grade: '1SPE' } } };
			}
			return { data: [] };
		});
		await expect(reconcileCoverage(fake.client as never, ENTRY)).rejects.toThrow(/non supprimées/);
	});

	it('séance illisible : aucune ligne effacée (revue F3)', async () => {
		const fake = createFakeSupabase((table, calls) => {
			if (table === 'class_journal_entries') return { data: null };
			if (table === 'journal_entry_points') {
				return journalEntryPointsResponse(calls, [{ point_id: P_TANGENTE, source: 'manual' }]);
			}
			return { data: [] };
		});
		await expect(reconcileCoverage(fake.client as never, ENTRY)).rejects.toBeInstanceOf(
			EntryNotReadableError
		);
		expect(deleted(fake)).toEqual([]);
	});

	it('ligne déjà supprimée par une réconciliation concurrente : pas d’erreur (revue F5)', async () => {
		let deleteDone = false;
		const fake = createFakeSupabase((table, calls) => {
			if (table === 'journal_entry_points') {
				// La suppression ne rend rien (l'autre requête est passée avant) ;
				// la relecture qui suit trouve la ligne bien partie.
				if (calls.some((c) => c.method === 'delete')) {
					deleteDone = true;
					return { data: [] };
				}
				if (deleteDone) return { data: [] };
				return { data: [{ point_id: P_TANGENTE, source: 'manual' }] };
			}
			if (table === 'class_journal_entries') {
				return { data: { lesson_content: 'vide', classes: { grade: '1SPE' } } };
			}
			return { data: [] };
		});
		await expect(reconcileCoverage(fake.client as never, ENTRY)).resolves.toEqual({
			numerosIntrouvables: []
		});
	});
});
