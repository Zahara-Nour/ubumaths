/**
 * Couverture d'une séance — cartes partagées entre deux référentiels.
 *
 * Une carte peut être rattachée à un point de Terminale spécialité (`T_SPE`)
 * ET à un point de maths complémentaires (`T_COMP`). La séance d'une classe de
 * T_SPE ne doit couvrir que le point T_SPE : sinon le point de l'autre
 * programme entre dans la couverture de la classe, et `coveredCount` du cahier
 * de texte est gonflé.
 *
 * Un tag dont le point est illisible (absent de la jointure) ne compte jamais.
 */
import { describe, it, expect } from 'vitest';
import { evaluationCurriculumPoints, reconcileCoverage } from '../curriculum-coverage';
import { createFakeSupabase, type Call, journalEntryPointsResponse } from './helpers/fake-supabase';

const ENTRY = 'entry-1';
const EVALUATION = '55555555-5555-4555-8555-555555555555';
const T_PARTAGEE = '66666666-6666-4666-8666-666666666661';
const T_SEULE = '66666666-6666-4666-8666-666666666662';

/** Tag d'un point lisible, avec son programme. */
function tag(templateId: string, pointId: string, grade: string) {
	return {
		template_id: templateId,
		point_id: pointId,
		curriculum_points: { grade }
	};
}

/** Tag d'un point illisible : la jointure ne rend rien. */
function hiddenTag(templateId: string, pointId: string) {
	return { template_id: templateId, point_id: pointId, curriculum_points: null };
}

/**
 * `t-partagee` : un point T_SPE et un point T_COMP (le cas visé).
 * `t-seule` : un seul point, de T_COMP (non-régression).
 * Chacune porte en plus un point illisible, que la couverture ne doit jamais retenir.
 */
const TAGS = [
	tag(T_PARTAGEE, 'p-spe', 'T_SPE'),
	tag(T_PARTAGEE, 'p-comp', 'T_COMP'),
	tag(T_SEULE, 'p-comp-seul', 'T_COMP'),
	hiddenTag(T_PARTAGEE, 'p-masque-partagee'),
	hiddenTag(T_SEULE, 'p-masque-seule')
];

function tagsFor(calls: Call[]) {
	const ids = calls.find((c) => c.method === 'in')?.args[1] as string[];
	return { data: TAGS.filter((t) => ids.includes(t.template_id)) };
}

/** Réconciliation d'une séance citant les deux cartes. */
async function reconcile(classGrade: string | null) {
	const fake = createFakeSupabase((table, calls) => {
		switch (table) {
			case 'class_journal_entries':
				return {
					data: {
						lesson_content: `[[question:${T_PARTAGEE}|Partagée]] [[question:${T_SEULE}|Seule]]`,
						classes: { grade: classGrade }
					}
				};
			case 'journal_entry_homework':
			case 'curriculum_point_automatismes':
				return { data: [] };
			case 'question_template_points':
				return tagsFor(calls);
			case 'curriculum_points': {
				const ids = calls.find((c) => c.method === 'in')?.args[1] as string[];
				return { data: ids.map((id) => ({ id, archived_at: null })) };
			}
			case 'journal_entry_points':
				return journalEntryPointsResponse(calls);
			default:
				throw new Error(`Table inattendue : ${table}`);
		}
	});

	await reconcileCoverage(fake.client as never, ENTRY);
	return fake;
}

/** Points que la réconciliation insère pour une séance citant les deux cartes. */
async function reconciledPoints(classGrade: string | null): Promise<string[]> {
	const fake = await reconcile(classGrade);
	const upsert = fake
		.on('journal_entry_points')
		.flatMap((q) => q.calls)
		.find((c) => c.method === 'upsert');
	const rows = (upsert?.args[0] ?? []) as { point_id: string }[];
	return rows.map((r) => r.point_id).sort();
}

// Comparaisons INTÉGRALES : chaque carte porte aussi un point illisible (TAGS), que la
// couverture écarte. Sans ce filtre, « sans niveau » gagnerait les points illisibles.
describe('reconcileCoverage — niveau de la classe', () => {
	it('classe de T_SPE : la carte partagée ne couvre que son point T_SPE', async () => {
		expect(await reconciledPoints('T_SPE')).toEqual(['p-comp-seul', 'p-spe']);
	});

	it('classe de T_COMP : seulement le point T_COMP de la carte partagée', async () => {
		expect(await reconciledPoints('T_COMP')).toEqual(['p-comp', 'p-comp-seul']);
	});

	it('classe sans niveau : tous les points lisibles', async () => {
		expect(await reconciledPoints(null)).toEqual(['p-comp', 'p-comp-seul', 'p-spe']);
	});
});

describe('evaluationCurriculumPoints — niveau de la classe', () => {
	function evaluationFake() {
		return createFakeSupabase((table, calls) => {
			if (table === 'evaluations') {
				return {
					data: [
						{
							id: EVALUATION,
							series: {
								items: [
									{ templateId: T_PARTAGEE, quantity: 1, delay: 20 },
									{ templateId: T_SEULE, quantity: 1, delay: 20 }
								]
							}
						}
					]
				};
			}
			if (table === 'question_templates') {
				const range = calls.find((c) => c.method === 'range')?.args as [number, number];
				return {
					data: range[0] === 0 ? [{ id: T_PARTAGEE }, { id: T_SEULE }] : []
				};
			}
			return tagsFor(calls);
		});
	}

	it('niveau donné : les points de l’autre programme sont écartés', async () => {
		const points = await evaluationCurriculumPoints(
			evaluationFake().client as never,
			[EVALUATION],
			'T_SPE'
		);
		expect(points.sort()).toEqual(['p-comp-seul', 'p-spe']);
	});

	it('sans niveau : tous les points, comme avant', async () => {
		const points = await evaluationCurriculumPoints(evaluationFake().client as never, [EVALUATION]);
		expect(points.sort()).toEqual(['p-comp', 'p-comp-seul', 'p-spe']);
	});
});

/**
 * Exercices (ADR 0058, PR 7) : un exercice porte les points de chaque programme qui le couvre en
 * entier. Même règle que les cartes : la séance d'une classe ne compte que ceux de son niveau.
 */
describe('reconcileCoverage — points d’un exercice et niveau de la classe', () => {
	const EXO = '77777777-7777-4777-8777-777777777771';
	const EXO_AUTRE = '77777777-7777-4777-8777-777777777772';

	const exerciseTag = (exercise_id: string, point_id: string, grade: string | null) => ({
		exercise_id,
		point_id,
		curriculum_points: grade ? { grade } : null
	});

	async function pointsOfClass(classGrade: string | null, automatismes: string[] = []) {
		const fake = createFakeSupabase((table, calls) => {
			switch (table) {
				case 'class_journal_entries':
					return {
						data: {
							lesson_content: `[[exercise:${EXO}|Partagé]] [[exercise:${EXO_AUTRE}|Autre]]`,
							classes: { grade: classGrade }
						}
					};
				case 'journal_entry_homework':
					return { data: [] };
				case 'curriculum_point_automatismes':
					return { data: automatismes.map((point_id) => ({ point_id })) };
				case 'exercise_curriculum_points':
					return {
						data: [
							exerciseTag(EXO, 'p-spe', 'T_SPE'),
							exerciseTag(EXO, 'p-comp', 'T_COMP'),
							exerciseTag(EXO, 'p-masque', null),
							exerciseTag(EXO_AUTRE, 'p-2de', '2')
						]
					};
				case 'curriculum_points': {
					const ids = calls.find((c) => c.method === 'in')?.args[1] as string[];
					return { data: ids.map((id) => ({ id, archived_at: null })) };
				}
				case 'journal_entry_points':
					return journalEntryPointsResponse(calls);
				default:
					throw new Error(`Table inattendue : ${table}`);
			}
		});
		await reconcileCoverage(fake.client as never, ENTRY);
		const upsert = fake
			.on('journal_entry_points')
			.flatMap((q) => q.calls)
			.find((c) => c.method === 'upsert');
		return ((upsert?.args[0] ?? []) as { point_id: string }[]).map((r) => r.point_id).sort();
	}

	it('classe de Tle comp : son point seulement, et l’exercice d’un autre niveau garde le sien', async () => {
		expect(await pointsOfClass('T_COMP')).toEqual(['p-2de', 'p-comp']);
	});

	it('classe de Tle spé : pas le point de Tle comp', async () => {
		expect(await pointsOfClass('T_SPE')).toEqual(['p-2de', 'p-spe']);
	});

	it('un point de la liste d’automatismes de la classe est gardé, même d’un autre niveau', async () => {
		expect(await pointsOfClass('T_SPE', ['p-comp'])).toEqual(['p-2de', 'p-comp', 'p-spe']);
	});

	it('classe sans niveau : tous les points lisibles', async () => {
		expect(await pointsOfClass(null)).toEqual(['p-2de', 'p-comp', 'p-spe']);
	});
});
