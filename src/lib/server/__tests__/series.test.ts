/**
 * Séries (B11, B12, B13 — verrou et suppression).
 *
 * Le verrou est tenu par la BASE (trigger, SQLSTATE UBS01) ; ce module doit
 * traduire l'erreur en français, jamais la confondre avec une panne ni la
 * prendre pour un succès. Un refus RLS rend zéro ligne : 404, pas « modifié ».
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';
import {
	copyTitle,
	createSeries,
	deleteSeries,
	duplicateSeries,
	getTeacherSeries,
	listPlacementNames,
	SERIES_IN_USE_MESSAGE,
	SERIES_LOCKED_DELETE_MESSAGE,
	SERIES_LOCKED_UPDATE_MESSAGE,
	SeriesError,
	updateSeries
} from '../series';
import { called, createFakeSupabase, type Call, type Result } from './helpers/fake-supabase';

const TEACHER = '1a2b3c4d-1111-4111-8111-111111111111';
const SERIES_ID = '2b3c4d5e-2222-4222-8222-222222222222';
const COPY_ID = '3c4d5e6f-3333-4333-8333-333333333333';
const TEMPLATE_ID = '4d5e6f70-4444-4444-8444-444444444444';
const ITEM = { templateId: TEMPLATE_ID, quantity: 4, delay: 20 };
/** Ancienne ligne (avant l'ADR 0035) : une catégorie, plus relue */
const LEGACY_ITEM = { category: { level: 3 }, quantity: 4, delay: 20 };

function seriesRow(overrides: Record<string, unknown> = {}) {
	return {
		id: SERIES_ID,
		title: 'Tables de 7',
		description: null,
		grade: '6',
		items: [ITEM],
		created_by: TEACHER,
		created_at: '2026-09-30T10:00:00Z',
		updated_at: '2026-09-30T10:00:00Z',
		...overrides
	};
}

const isInsert = (calls: Call[]) => calls.some((c) => c.method === 'insert');

beforeEach(() => {
	vi.spyOn(console, 'error').mockImplementation(() => {});
});

describe('createSeries (B11)', () => {
	it('insère la composition du panier et rend la série', async () => {
		const fake = createFakeSupabase(() => ({ data: seriesRow() }));

		const series = await createSeries(
			fake.client,
			{ title: 'Tables de 7', grade: '6', description: null, items: [ITEM] },
			TEACHER
		);

		const [insert] = fake.on('series');
		expect(
			called(insert, 'insert', {
				title: 'Tables de 7',
				grade: '6',
				description: null,
				items: [ITEM],
				notion_node_id: null,
				series_type: null,
				group_name: null,
				part_name: null,
				created_by: TEACHER
			})
		).toBe(true);
		expect(series).toMatchObject({ id: SERIES_ID, items: [ITEM] });
	});

	it('enregistre la notion et le type de série quand ils sont choisis (bilan-chapitre)', async () => {
		const NOTION = '33333333-3333-4333-8333-333333333333';
		const fake = createFakeSupabase(() => ({
			data: seriesRow({ notion_node_id: NOTION, series_type: 'methods' })
		}));
		const series = await createSeries(
			fake.client,
			{
				title: '1ère Spé · Arbres pondérés · Méthodes',
				grade: '1_SPE',
				description: null,
				items: [ITEM],
				notion_node_id: NOTION,
				series_type: 'methods'
			},
			TEACHER
		);
		const insert = fake.on('series')[0].calls.find((c) => c.method === 'insert')!;
		expect(insert.args[0]).toMatchObject({ notion_node_id: NOTION, series_type: 'methods' });
		expect(series).toMatchObject({ notion_node_id: NOTION, series_type: 'methods' });
	});

	it('enregistre le nom de groupe et la partie quand ils sont écrits (bilan-chapitre, PR 2)', async () => {
		const fake = createFakeSupabase(() => ({
			data: seriesRow({ group_name: 'Arbres pondérés', part_name: 'Probabilités' })
		}));
		const series = await createSeries(
			fake.client,
			{
				title: '1ère Spé · Arbres pondérés · Méthodes',
				grade: '1_SPE',
				description: null,
				items: [ITEM],
				group_name: 'Arbres pondérés',
				part_name: 'Probabilités'
			},
			TEACHER
		);
		const insert = fake.on('series')[0].calls.find((c) => c.method === 'insert')!;
		expect(insert.args[0]).toMatchObject({
			group_name: 'Arbres pondérés',
			part_name: 'Probabilités'
		});
		expect(series).toMatchObject({ group_name: 'Arbres pondérés', part_name: 'Probabilités' });
	});

	it('une panne à l’insertion est une erreur 500, pas un succès', async () => {
		const fake = createFakeSupabase(() => ({ error: { code: '42501', message: 'rls' } }));
		await expect(
			createSeries(
				fake.client,
				{ title: 'T', grade: '6', description: null, items: [ITEM] },
				TEACHER
			)
		).rejects.toMatchObject({ status: 500 });
	});
});

describe('duplicateSeries (B12)', () => {
	it('crée « Copie de <titre> », nouvelle ligne, même composition', async () => {
		const fake = createFakeSupabase((_table, calls) =>
			isInsert(calls)
				? { data: seriesRow({ id: COPY_ID, title: 'Copie de Tables de 7' }) }
				: { data: seriesRow() }
		);

		const copy = await duplicateSeries(fake.client, SERIES_ID, TEACHER);

		const insert = fake.on('series').find((q) => isInsert(q.calls))!;
		const payload = insert.calls.find((c) => c.method === 'insert')!.args[0] as Record<
			string,
			unknown
		>;
		expect(payload).toMatchObject({
			title: 'Copie de Tables de 7',
			items: [ITEM],
			created_by: TEACHER
		});
		// Nouvelle ligne : jamais rattachée à une évaluation, donc jamais verrouillée
		expect(payload).not.toHaveProperty('id');
		expect(copy.id).toBe(COPY_ID);
	});

	it('duplique même une série verrouillée (une lecture seule suffit)', async () => {
		// La série d'origine est verrouillée : toute écriture sur ELLE lèverait UBS01
		const fake = createFakeSupabase((_table, calls) => {
			if (calls.some((c) => c.method === 'update' || c.method === 'delete')) {
				return { error: { code: 'UBS01', message: 'verrouillée' } };
			}
			return isInsert(calls)
				? { data: seriesRow({ id: COPY_ID, title: 'Copie de Tables de 7' }) }
				: { data: seriesRow() };
		});

		await expect(duplicateSeries(fake.client, SERIES_ID, TEACHER)).resolves.toMatchObject({
			id: COPY_ID
		});
		expect(fake.queries.every((q) => !q.calls.some((c) => c.method === 'update'))).toBe(true);
	});

	it('série introuvable : 404', async () => {
		const fake = createFakeSupabase(() => ({ data: null }));
		await expect(duplicateSeries(fake.client, SERIES_ID, TEACHER)).rejects.toMatchObject({
			status: 404
		});
	});

	it('titre de copie tronqué à 200 caractères', () => {
		expect(copyTitle('x'.repeat(200))).toHaveLength(200);
		expect(copyTitle('x'.repeat(200)).startsWith('Copie de ')).toBe(true);
	});
});

describe('updateSeries (B13 — verrou)', () => {
	it('série verrouillée (UBS01) : 409 et message français clair', async () => {
		const fake = createFakeSupabase(() => ({
			error: { code: 'UBS01', message: 'Série verrouillée' }
		}));

		const promise = updateSeries(fake.client, SERIES_ID, { title: 'Nouveau', description: null });
		await expect(promise).rejects.toBeInstanceOf(SeriesError);
		await expect(promise).rejects.toMatchObject({
			status: 409,
			message: 'Cette série a déjà été commencée par un élève : duplique-la pour la modifier'
		});
		expect(SERIES_LOCKED_UPDATE_MESSAGE).toContain('duplique-la');
	});

	it('refus RLS silencieux (0 ligne) : 404, pas « enregistré »', async () => {
		const fake = createFakeSupabase(() => ({ data: [] }));
		await expect(
			updateSeries(fake.client, SERIES_ID, { title: 'Nouveau', description: null })
		).rejects.toMatchObject({ status: 404 });
	});

	it('demande les lignes modifiées (.select) pour détecter le refus', async () => {
		const fake = createFakeSupabase(() => ({ data: [seriesRow({ title: 'Nouveau' })] }));
		const updated = await updateSeries(fake.client, SERIES_ID, {
			title: 'Nouveau',
			description: null
		});
		expect(updated.title).toBe('Nouveau');
		expect(fake.on('series')[0].calls.map((c) => c.method)).toEqual(['update', 'eq', 'select']);
	});

	it('autre panne : 500', async () => {
		const fake = createFakeSupabase(() => ({ error: { code: '08006', message: 'réseau' } }));
		await expect(
			updateSeries(fake.client, SERIES_ID, { title: 'Nouveau', description: null })
		).rejects.toMatchObject({ status: 500 });
	});
});

describe('updateSeries — description', () => {
	it('n’écrit pas la description quand le champ n’est pas fourni', async () => {
		const fake = createFakeSupabase(() => ({ data: [seriesRow({ title: 'Nouveau' })] }));
		// Champ absent de la requête : le schéma Zod le rend `undefined`.
		await updateSeries(fake.client, SERIES_ID, { title: 'Nouveau', description: undefined });
		const update = fake.on('series')[0].calls.find((c) => c.method === 'update')!;
		expect(update.args[0]).toEqual({ title: 'Nouveau' });
	});
});

describe('updateSeries — notion et type (bilan-chapitre)', () => {
	it('une notion inconnue (clé étrangère) est une 400, pas une panne', async () => {
		const fake = createFakeSupabase(() => ({ error: { code: '23503', message: 'fk' } }));
		await expect(
			updateSeries(fake.client, SERIES_ID, {
				description: undefined,
				notion_node_id: '44444444-4444-4444-8444-444444444444'
			})
		).rejects.toMatchObject({ status: 400 });
		await expect(
			createSeries(
				fake.client,
				{
					title: 'T',
					grade: '6',
					description: null,
					items: [ITEM],
					notion_node_id: '44444444-4444-4444-8444-444444444444'
				},
				TEACHER
			)
		).rejects.toMatchObject({ status: 400 });
	});

	it('écrit la notion et le type seuls, et les efface avec null', async () => {
		const fake = createFakeSupabase(() => ({ data: [seriesRow()] }));
		await updateSeries(fake.client, SERIES_ID, {
			description: undefined,
			notion_node_id: null,
			series_type: 'course'
		});
		const update = fake.on('series')[0].calls.find((c) => c.method === 'update')!;
		expect(update.args[0]).toEqual({ notion_node_id: null, series_type: 'course' });
	});

	it('un type inconnu relu en base devient null', async () => {
		const fake = createFakeSupabase(() => ({ data: [seriesRow({ series_type: 'inconnu' })] }));
		const updated = await updateSeries(fake.client, SERIES_ID, {
			description: undefined,
			series_type: 'course'
		});
		expect(updated.series_type).toBeNull();
	});
});

describe('deleteSeries (Q31)', () => {
	it('le message d’une série utilisée propose une action qui existe (dupliquer)', () => {
		expect(SERIES_IN_USE_MESSAGE).toBe(
			'Cette série est utilisée par un contrôle : elle ne peut pas être supprimée. Duplique-la pour en faire une autre.'
		);
	});

	it('série utilisée par une évaluation (23503) : 409 et message clair', async () => {
		const fake = createFakeSupabase(() => ({
			error: { code: '23503', message: 'violates foreign key constraint' }
		}));
		await expect(deleteSeries(fake.client, SERIES_ID)).rejects.toMatchObject({
			status: 409,
			message: SERIES_IN_USE_MESSAGE
		});
	});

	it('série verrouillée (UBS01) : 409, message de verrou', async () => {
		const fake = createFakeSupabase(() => ({ error: { code: 'UBS01', message: 'verrouillée' } }));
		await expect(deleteSeries(fake.client, SERIES_ID)).rejects.toMatchObject({
			status: 409,
			message: SERIES_LOCKED_DELETE_MESSAGE
		});
	});

	it('0 ligne supprimée : 404', async () => {
		const fake = createFakeSupabase(() => ({ data: [] }));
		await expect(deleteSeries(fake.client, SERIES_ID)).rejects.toMatchObject({ status: 404 });
	});

	it('suppression effective : aucune erreur', async () => {
		const fake = createFakeSupabase(() => ({ data: [{ id: SERIES_ID }] }));
		await expect(deleteSeries(fake.client, SERIES_ID)).resolves.toBeUndefined();
	});
});

describe('getTeacherSeries (C17)', () => {
	it('verrou = une séance est rattachée à une évaluation de la série', async () => {
		const OTHER = '4d5e6f70-4444-4444-8444-444444444444';
		const EVAL_A = '5e6f7081-5555-4555-8555-555555555555';
		const EVAL_B = '6f708192-6666-4666-8666-666666666666';
		const responses: Record<string, Result> = {
			series: { data: [seriesRow(), seriesRow({ id: OTHER, title: 'Autre' })] },
			evaluations: {
				data: [
					{ id: EVAL_A, series_id: SERIES_ID },
					{ id: EVAL_B, series_id: OTHER }
				]
			},
			test_sessions: { data: [{ evaluation_id: EVAL_A }] }
		};
		const fake = createFakeSupabase((table) => responses[table]);

		const list = await getTeacherSeries(fake.client, TEACHER);

		expect(list.map((s) => [s.id, s.locked, s.evaluations_count])).toEqual([
			[SERIES_ID, true, 1],
			[OTHER, false, 1]
		]);
		// Séances cherchées par evaluation_id
		expect(called(fake.on('test_sessions')[0], 'in', 'evaluation_id', [EVAL_A, EVAL_B])).toBe(true);
	});

	// E106 : 464 séries d'un coup dans l'adresse → « URI too long », « Mes séries » en 500.
	describe('des centaines de séries : identifiants envoyés par lots (E106)', () => {
		const uuid = (prefix: string, i: number) =>
			`${prefix}${String(i).padStart(7, '0')}-0000-4000-8000-000000000000`;
		const SERIES_COUNT = 250;
		const seriesIds = Array.from({ length: SERIES_COUNT }, (_, i) => uuid('a', i));
		// Une évaluation par série ; la dernière série a une séance (verrou)
		const evaluationOf = (seriesId: string) => uuid('e', seriesIds.indexOf(seriesId));
		const inList = (calls: Call[]) =>
			(calls.find((c) => c.method === 'in')?.args[1] as string[] | undefined) ?? [];

		function fakeWithManySeries(failingEvaluationsBatch = -1) {
			let evaluationsBatch = 0;
			return createFakeSupabase((table, calls) => {
				if (table === 'series') {
					return { data: seriesIds.map((id) => seriesRow({ id, title: id })) };
				}
				if (table === 'evaluations') {
					if (evaluationsBatch++ === failingEvaluationsBatch) {
						return { error: { message: 'URI too long\n' } };
					}
					return {
						data: inList(calls).map((series_id) => ({ id: evaluationOf(series_id), series_id }))
					};
				}
				if (table === 'test_sessions') {
					const last = evaluationOf(seriesIds[SERIES_COUNT - 1]);
					return { data: inList(calls).includes(last) ? [{ evaluation_id: last }] : [] };
				}
				return { data: [] };
			});
		}

		it('évaluations et séances lues par lots de 100 au plus, toutes les séries comptées', async () => {
			const fake = fakeWithManySeries();

			const list = await getTeacherSeries(fake.client, TEACHER);

			expect(list).toHaveLength(SERIES_COUNT);
			expect(list.every((s) => s.evaluations_count === 1)).toBe(true);
			expect(list.filter((s) => s.locked).map((s) => s.id)).toEqual([seriesIds[SERIES_COUNT - 1]]);
			for (const table of ['evaluations', 'test_sessions']) {
				const batches = fake.on(table).map((q) => inList(q.calls));
				expect(batches.length, table).toBe(3);
				expect(Math.max(...batches.map((b) => b.length)), table).toBeLessThanOrEqual(100);
				expect(batches.flat(), table).toHaveLength(SERIES_COUNT);
			}
		});

		it('un lot d’évaluations en échec : erreur, jamais un compte partiel', async () => {
			const fake = fakeWithManySeries(1);
			await expect(getTeacherSeries(fake.client, TEACHER)).rejects.toThrow(SeriesError);
		});
	});

	it('une série d’ancienne forme (catégories) n’est plus relue : liste vide, pas de plantage', async () => {
		const fake = createFakeSupabase((table) =>
			table === 'series' ? { data: [seriesRow({ items: [LEGACY_ITEM] })] } : { data: [] }
		);
		const [series] = await getTeacherSeries(fake.client, TEACHER);
		expect(series.items).toEqual([]);
	});

	it('composition illisible en base : liste vide, pas de plantage', async () => {
		const fake = createFakeSupabase((table) =>
			table === 'series' ? { data: [seriesRow({ items: { oups: true } })] } : { data: [] }
		);
		const [series] = await getTeacherSeries(fake.client, TEACHER);
		expect(series.items).toEqual([]);
	});
});

describe('listPlacementNames (bilan-chapitre, PR 2)', () => {
	it('noms du professeur sans doublon à la casse ou aux espaces près, triés', async () => {
		const fake = createFakeSupabase(() => ({
			data: [
				{ group_name: 'Arbres pondérés', part_name: 'Probabilités conditionnelles' },
				{ group_name: ' arbres  pondérés', part_name: null },
				{ group_name: 'Espérance', part_name: 'Variables aléatoires' },
				{ group_name: null, part_name: 'probabilités conditionnelles' }
			]
		}));
		const names = await listPlacementNames(fake.client, TEACHER);
		expect(names).toEqual({
			groupNames: ['Arbres pondérés', 'Espérance'],
			partNames: ['Probabilités conditionnelles', 'Variables aléatoires']
		});
		const [query] = fake.on('series');
		expect(called(query, 'eq', 'created_by', TEACHER)).toBe(true);
	});

	it('illisibles : listes vides, sans faire tomber la page', async () => {
		const fake = createFakeSupabase(() => ({ error: { code: '42501', message: 'rls' } }));
		expect(await listPlacementNames(fake.client, TEACHER)).toEqual({
			groupNames: [],
			partNames: []
		});
	});
});
