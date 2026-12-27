/**
 * Aperçu d'un modèle de chapitre « comme un élève »
 *
 * La construction est pure : le contenu non retiré du modèle et ce que la
 * lecture des titres a rendu entrent, le plan et le bloc « Je vérifie que j'ai
 * compris » sortent. Ce que l'élève ne verrait pas n'y figure pas.
 */

import { practiceReturn } from '#lib/navigation/return-links.ts';
import { describe, it, expect } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { TemplateContent } from '#lib/types/chapter-templates.ts';
import {
	buildTemplatePreview,
	loadTemplatePreview,
	type TemplatePreviewInput
} from '../template-preview';

const MODELE = '11111111-1111-4111-8111-111111111111';
const SECTION_A = '22222222-2222-4222-8222-222222222222';
const SECTION_B = '33333333-3333-4333-8333-333333333333';
const FICHE = '44444444-4444-4444-8444-444444444444';
const EXERCICE = '55555555-5555-4555-8555-555555555555';
const SERIE = '66666666-6666-4666-8666-666666666666';
const NOTION = '77777777-7777-4777-8777-777777777777';
const BLOCS = '88888888-8888-4888-8888-888888888888';
const BLOCS_ARCHIVE = '99999999-9999-4999-8999-999999999999';

/** Objectif sans groupe ni modèle, et ce que l'aperçu en montre : une case à cocher. */
const SANS_MODELE = { groupName: null, practiceTemplateIds: [], testTemplateIds: [] };
const A_COCHER = {
	groupName: null,
	isCompleted: false,
	study: { practiceHref: null, testHref: null, mastery: null }
};

const VIDE: TemplatePreviewInput['content'] = {
	sections: [],
	documents: [],
	checklistItems: [],
	exercises: [],
	worksheets: [],
	series: [],
	blockly: []
};

function entree(content: Partial<TemplatePreviewInput['content']> = {}): TemplatePreviewInput {
	return {
		templateId: MODELE,
		content: { ...VIDE, ...content },
		worksheets: new Map([
			[
				FICHE,
				{ title: 'Fiche de calculs', status: 'published', type: 'worksheet', exerciseCount: 4 }
			]
		]),
		exercises: new Map([[EXERCICE, { title: 'Limites en un point' }]]),
		series: new Map([
			[
				SERIE,
				{
					title: 'Cours : continuité',
					items: [{ templateId: MODELE, quantity: 3, delay: 20 }],
					seriesType: 'course',
					notionNodeId: NOTION,
					groupName: null,
					partName: null
				}
			]
		]),
		blockly: new Map([
			[BLOCS, { title: 'Le carré', archived: false }],
			[BLOCS_ARCHIVE, { title: 'Ancien', archived: true }]
		]),
		notions: new Map([[NOTION, { id: NOTION, name: 'Continuité', part: null }]]),
		usableTemplates: { published: new Set([MODELE]), testable: new Set([MODELE]) }
	};
}

const section = (id: string, title: string, displayOrder: number) => ({
	id,
	title,
	displayOrder
});

describe('buildTemplatePreview', () => {
	it('un modèle sans rien est vide, sans message de panne', () => {
		const preview = buildTemplatePreview(entree());
		expect(preview.plan).toEqual([]);
		expect(preview.checkBlock).toEqual([]);
		expect(preview.empty).toBe(true);
		expect(preview.unavailable).toEqual([]);
	});

	it('range les ressources par section, « Non classé » en fin, sans titre', () => {
		const preview = buildTemplatePreview(
			entree({
				sections: [section(SECTION_B, 'Exercices', 2), section(SECTION_A, 'Le cours', 1)],
				exercises: [
					{ id: 'e1', exerciseId: EXERCICE, sectionId: SECTION_B, sectionOrder: 0 },
					{ id: 'e2', exerciseId: EXERCICE, sectionId: null, sectionOrder: 0 }
				],
				documents: [
					{
						id: 'd1',
						title: 'Polycopié',
						description: null,
						sourceType: 'upload',
						storagePath: 'templates/x/poly.pdf',
						mimeType: 'application/pdf',
						googleDriveUrl: null,
						sectionId: SECTION_A,
						sectionOrder: 0
					}
				]
			})
		);
		expect(preview.plan.map((s) => [s.id, s.title])).toEqual([
			[SECTION_A, 'Le cours'],
			[SECTION_B, 'Exercices'],
			['non-classe', null]
		]);
		expect(preview.empty).toBe(false);
	});

	it('une section sans ressource n’est pas rendue', () => {
		const preview = buildTemplatePreview(
			entree({
				sections: [section(SECTION_A, 'Vide', 1)],
				checklistItems: [
					{
						id: 'c1',
						content: 'Savoir calculer',
						description: null,
						displayOrder: 0,
						...SANS_MODELE,
						sectionId: null,
						sectionOrder: 0
					}
				]
			})
		);
		expect(preview.plan.map((s) => s.id)).toEqual(['non-classe']);
	});

	it('les objectifs d’une section forment une seule liste', () => {
		const preview = buildTemplatePreview(
			entree({
				checklistItems: [
					{
						id: 'c1',
						content: 'A',
						description: null,
						displayOrder: 0,
						...SANS_MODELE,
						sectionId: null,
						sectionOrder: 1
					},
					{
						id: 'c2',
						content: 'B',
						description: 'précision',
						displayOrder: 0,
						...SANS_MODELE,
						sectionId: null,
						sectionOrder: 2
					}
				]
			})
		);
		const items = preview.plan[0].items;
		expect(items).toHaveLength(1);
		expect(items[0]).toEqual({
			kind: 'checklist',
			items: [
				{ id: 'c1', content: 'A', description: null, displayOrder: 0, ...A_COCHER },
				{ id: 'c2', content: 'B', description: 'précision', displayOrder: 0, ...A_COCHER }
			]
		});
	});

	it('un objectif avec modèles : l’état d’un élève qui commence, retour à l’aperçu, brouillon écarté', () => {
		const input = entree({
			checklistItems: [
				{
					id: 'c1',
					content: 'Factoriser',
					description: null,
					displayOrder: 0,
					groupName: 'Formes',
					practiceTemplateIds: [SERIE],
					testTemplateIds: [MODELE, SERIE],
					sectionId: null,
					sectionOrder: 0
				}
			]
		});
		const objectif = (preview: ReturnType<typeof buildTemplatePreview>) => {
			const [item] = preview.plan[0].items;
			if (item.kind !== 'checklist') throw new Error('objectif attendu');
			return item.items[0];
		};
		const lu = objectif(buildTemplatePreview(input));
		expect(lu.groupName).toBe('Formes');
		expect(lu.study.mastery).toEqual({ mastered: 0, total: 1, started: false });
		// Seul modèle « m'entraîner » en brouillon : pas de bouton
		expect(lu.study.practiceHref).toBeNull();
		expect(lu.study.testHref).toContain('aide=non');
		expect(lu.study.testHref).toContain(`depuis=apercu-modele&modele=${MODELE}`);
		expect(lu.study.testHref).not.toContain(SERIE);

		input.usableTemplates = null;
		expect(objectif(buildTemplatePreview(input)).study.mastery).toBe('unavailable');
	});

	it('un exercice et une fiche mènent à leur page de l’aperçu, jamais à la page de modification', () => {
		const preview = buildTemplatePreview(
			entree({
				exercises: [{ id: 'e1', exerciseId: EXERCICE, sectionId: null, sectionOrder: 0 }],
				worksheets: [{ id: 'w1', worksheetId: FICHE, sectionId: null, sectionOrder: 1 }]
			})
		);
		const apercu = `/dashboard/teacher/contenu/templates/${MODELE}/apercu`;
		expect(preview.plan[0].items).toEqual([
			{ kind: 'exercise', title: 'Limites en un point', href: `${apercu}/exercice/${EXERCICE}` },
			{
				kind: 'worksheet',
				href: `${apercu}/fiche/${FICHE}`,
				worksheet: {
					assignment_id: FICHE,
					worksheet_id: FICHE,
					title: 'Fiche de calculs',
					type: 'worksheet',
					class_id: null,
					class_name: null,
					available_from: null,
					closes_at: null,
					show_corrections: false,
					exercise_count: 4
				}
			}
		]);
	});

	it('une fiche publiée sans version prête n’apparaît pas', () => {
		const input = entree({
			worksheets: [{ id: 'w1', worksheetId: FICHE, sectionId: null, sectionOrder: 0 }]
		});
		input.worksheets = new Map([
			[FICHE, { title: 'Fiche', status: 'published', type: 'worksheet', exerciseCount: null }]
		]);
		expect(buildTemplatePreview(input).plan).toEqual([]);
	});

	it('les objectifs gardent leur ordre d’affichage et partent non cochés', () => {
		const preview = buildTemplatePreview(
			entree({
				checklistItems: [
					{
						id: 'c1',
						content: 'Objectif',
						description: null,
						displayOrder: 3,
						...SANS_MODELE,
						sectionId: null,
						sectionOrder: 0
					}
				]
			})
		);
		expect(preview.plan[0].items).toEqual([
			{
				kind: 'checklist',
				items: [
					{
						id: 'c1',
						content: 'Objectif',
						description: null,
						displayOrder: 3,
						...A_COCHER
					}
				]
			}
		]);
	});

	it('une fiche en brouillon n’apparaît pas (un élève ne la verrait pas)', () => {
		const input = entree({
			worksheets: [{ id: 'w1', worksheetId: FICHE, sectionId: null, sectionOrder: 0 }]
		});
		input.worksheets = new Map([
			[FICHE, { title: 'Brouillon', status: 'draft', type: 'worksheet', exerciseCount: 1 }]
		]);
		expect(buildTemplatePreview(input).plan).toEqual([]);
	});

	it('un document déposé s’ouvre par /api/documents, un Drive par son adresse https', () => {
		const base = {
			description: null,
			mimeType: null,
			sectionId: null,
			sectionOrder: 0
		};
		const preview = buildTemplatePreview(
			entree({
				documents: [
					{
						...base,
						id: 'd1',
						title: 'Fichier',
						sourceType: 'upload',
						storagePath: 'templates/x/a.pdf',
						googleDriveUrl: null
					},
					{
						...base,
						id: 'd2',
						title: 'Drive',
						sourceType: 'google_drive',
						storagePath: null,
						googleDriveUrl: 'https://drive.google.com/file/d/x'
					},
					{
						...base,
						id: 'd3',
						title: 'Piégé',
						sourceType: 'google_drive',
						storagePath: null,
						googleDriveUrl: 'javascript:alert(1)'
					}
				]
			})
		);
		const docs = preview.plan[0].items.flatMap((i) => (i.kind === 'document' ? [i.document] : []));
		expect(docs.map((d) => [d.view, d.download])).toEqual([
			['/api/documents/d1', '/api/documents/d1?download'],
			['https://drive.google.com/file/d/x', null],
			[null, null]
		]);
	});

	it('une série typée va dans le bloc « Je vérifie… », une série libre reste dans sa section', () => {
		const libre = '88888888-8888-4888-8888-888888888888';
		const input = entree({
			series: [
				{ id: 's1', seriesId: SERIE, form: 'flash', sectionId: null, sectionOrder: 0 },
				{ id: 's2', seriesId: libre, form: 'typing', sectionId: null, sectionOrder: 1 }
			]
		});
		input.series?.set(libre, {
			title: 'Entraînement',
			items: [{ templateId: MODELE, quantity: 2, delay: 20 }],
			seriesType: null,
			notionNodeId: null,
			groupName: null,
			partName: null
		});
		const preview = buildTemplatePreview(input);
		expect(preview.checkBlock).toHaveLength(1);
		expect(preview.plan[0].items).toHaveLength(1);
		const [item] = preview.plan[0].items;
		expect(item.kind).toBe('series');
		if (item.kind === 'series') {
			expect(item.series.title).toBe('Entraînement');
			expect(item.series.questionCount).toBe(2);
			// Comme chez l'élève : la série se LANCE, dans la forme choisie, puis revient à l'aperçu
			const url = new URL(item.series.launchHref ?? '', 'http://x');
			expect(url.pathname).toBe('/automaths/test');
			expect(url.searchParams.get('mode')).toBe('typing');
			expect(url.searchParams.get('modeles')).toContain(MODELE);
			expect(practiceReturn(url.searchParams)).toEqual({
				href: `/dashboard/teacher/contenu/templates/${MODELE}/apercu`,
				label: 'Retour à l’aperçu'
			});
		}
		// La carte montre un élève qui n'a rien fait
		expect(preview.checkMastery.s2).toEqual({ mastered: 0, total: 1, started: false });
	});

	it('une série illisible ne se lance pas', () => {
		const input = entree({
			series: [{ id: 's1', seriesId: SERIE, form: 'flash', sectionId: null, sectionOrder: 0 }]
		});
		const source = input.series?.get(SERIE);
		if (source) source.items = null;
		const preview = buildTemplatePreview(input);
		expect(preview.checkBlock[0].groups[0].series[0].launchHref).toBeNull();
		expect(preview.checkMastery.s1.total).toBe(0);
	});

	it('une partie illisible ne tait pas le reste : elle est nommée', () => {
		const input = entree({
			exercises: [{ id: 'e1', exerciseId: EXERCICE, sectionId: null, sectionOrder: 0 }],
			worksheets: [{ id: 'w1', worksheetId: FICHE, sectionId: null, sectionOrder: 1 }],
			checklistItems: [
				{
					id: 'c1',
					content: 'Objectif',
					description: null,
					displayOrder: 0,
					...SANS_MODELE,
					sectionId: null,
					sectionOrder: 2
				}
			]
		});
		input.worksheets = null;
		const preview = buildTemplatePreview(input);
		expect(preview.unavailable).toEqual(['fiches']);
		expect(preview.empty).toBe(false);
		expect(preview.plan[0].items.map((i) => i.kind)).toEqual(['exercise', 'checklist']);
	});
});

describe('buildTemplatePreview — exercices Blocs (revue R2)', () => {
	it('un exercice Blocs se montre, lien vers sa page avec retour à l’aperçu ; archivé, non', () => {
		const preview = buildTemplatePreview(
			entree({
				blockly: [
					{ id: 'b1', blocklyExerciseId: BLOCS, sectionId: null, sectionOrder: 0 },
					{ id: 'b2', blocklyExerciseId: BLOCS_ARCHIVE, sectionId: null, sectionOrder: 1 }
				]
			})
		);
		expect(preview.plan).toHaveLength(1);
		expect(preview.plan[0].items).toEqual([
			{
				kind: 'blockly',
				title: 'Le carré',
				href: `/blocs/exercices/${BLOCS}?depuis=apercu-modele&modele=${MODELE}`
			}
		]);
	});

	it('exercices Blocs illisibles : la partie est signalée', () => {
		const input = entree({
			blockly: [{ id: 'b1', blocklyExerciseId: BLOCS, sectionId: null, sectionOrder: 0 }]
		});
		input.blockly = null;
		const preview = buildTemplatePreview(input);
		expect(preview.unavailable).toEqual(['exercices Blocs']);
		expect(preview.empty).toBe(false);
	});
});

describe('loadTemplatePreview', () => {
	/** Un client dont certaines tables répondent par une erreur. */
	function client(enPanne: string[]) {
		const lignes: Record<string, unknown[]> = {
			exercises: [{ id: EXERCICE, title: 'Limites en un point' }],
			worksheets: [
				{ id: FICHE, title: 'Fiche de calculs', status: 'published', type: 'worksheet' }
			],
			worksheet_versions: [{ id: 'v1' }],
			worksheet_tracks: [{ id: 'principale' }],
			// Trois lignes dans la version, dont une réservée à une autre déclinaison
			worksheet_exercises: [{ id: 'l1' }, { id: 'l2' }, { id: 'l3' }],
			series: [],
			blockly_exercises: [{ id: BLOCS, title: 'Le carré', archived_at: null }]
		};
		const from = (table: string) => {
			const reponse = () =>
				enPanne.includes(table)
					? { data: null, error: { message: 'panne' } }
					: { data: lignes[table] ?? [], error: null };
			// Chaque filtre se renvoie lui-même ; la requête se résout à l'attente
			const requete = {
				select: () => requete,
				in: () => requete,
				eq: () => requete,
				order: () => requete,
				limit: () => requete,
				maybeSingle: () => {
					const { data, error } = reponse();
					return Promise.resolve({ data: data?.[0] ?? null, error });
				},
				// oxlint-disable-next-line unicorn/no-thenable
				then: (resolve: (value: unknown) => unknown) => Promise.resolve(reponse()).then(resolve)
			};
			return requete;
		};
		const rpc = (_name: string, args: { p_version_id: string; p_track_id: string }) =>
			Promise.resolve(
				enPanne.includes('numéros')
					? { data: null, error: { message: 'panne' } }
					: {
							data:
								args.p_version_id === 'v1' && args.p_track_id === 'principale'
									? [
											{ worksheet_exercise_id: 'l1', label: '1' },
											{ worksheet_exercise_id: 'l3', label: '2' }
										]
									: [],
							error: null
						}
			);
		return { from, rpc } as unknown as SupabaseClient<Database>;
	}

	const contenu = {
		sections: [],
		documents: [],
		checklistItems: [
			{
				id: 'c1',
				content: 'Objectif',
				description: null,
				...SANS_MODELE,
				sectionId: null,
				sectionOrder: 0
			}
		],
		exercises: [{ id: 'e1', exerciseId: EXERCICE, sectionId: null, sectionOrder: 1 }],
		worksheets: [{ id: 'w1', worksheetId: FICHE, sectionId: null, sectionOrder: 2 }],
		series: [{ id: 's1', seriesId: SERIE, form: 'flash', sectionId: null, sectionOrder: 3 }],
		blockly: [{ id: 'b1', blocklyExerciseId: BLOCS, sectionId: null, sectionOrder: 4 }]
	} as unknown as TemplateContent;

	it('les séries illisibles : la partie est signalée, le reste s’affiche', async () => {
		const preview = await loadTemplatePreview(MODELE, contenu, client(['series']));
		expect(preview.unavailable).toEqual(['séries']);
		expect(preview.plan[0].items.map((i) => i.kind)).toEqual([
			'checklist',
			'exercise',
			'worksheet',
			'blockly'
		]);
	});

	it('les exercices illisibles : idem', async () => {
		const preview = await loadTemplatePreview(MODELE, contenu, client(['exercises']));
		expect(preview.unavailable).toEqual(['exercices']);
		expect(preview.plan[0].items.map((i) => i.kind)).toEqual([
			'checklist',
			'worksheet',
			'series',
			'blockly'
		]);
	});

	it('tout lisible : rien n’est signalé, la carte compte les exercices de la déclinaison principale', async () => {
		const preview = await loadTemplatePreview(MODELE, contenu, client([]));
		expect(preview.unavailable).toEqual([]);
		const [carte] = preview.plan[0].items.flatMap((i) => (i.kind === 'worksheet' ? [i] : []));
		expect(carte.worksheet.exercise_count).toBe(2);
	});

	it.each(['worksheet_versions', 'worksheet_tracks', 'numéros'])(
		'comptage impossible (%s) : les fiches sont signalées',
		async (panne) => {
			const preview = await loadTemplatePreview(MODELE, contenu, client([panne]));
			expect(preview.unavailable).toEqual(['fiches']);
		}
	);

	it('exercices Blocs illisibles : idem', async () => {
		const preview = await loadTemplatePreview(MODELE, contenu, client(['blockly_exercises']));
		expect(preview.unavailable).toEqual(['exercices Blocs']);
	});
});
