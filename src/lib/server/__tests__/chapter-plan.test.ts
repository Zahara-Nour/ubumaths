/**
 * Le plan du chapitre vu par l'élève
 *
 * Deux règles portées par ce module valent un test, parce qu'elles ne se
 * voient pas à l'écran quand elles sont fausses :
 *
 * - une section SANS contenu ne doit pas être rendue — sinon le titre d'une
 *   section (« Contrôle vendredi ») fuite alors que son contenu attend sa
 *   publication ;
 * - les questions de quiz d'une section forment UN quiz, pas cinq blocs.
 */
import { describe, it, expect } from 'vitest';
import {
	buildChapterPlan,
	UNASSIGNED_SECTION_ID,
	type BuildPlanInput,
	type StudentWorksheet
} from '../chapter-plan';

/**
 * Une fiche réduite aux deux champs dont le RANGEMENT dépend.
 *
 * `buildChapterPlan` ne fait que transporter l'objet jusqu'au composant : le
 * reste du type (titre, classe, échéance) ne joue aucun rôle ici, et le fixer
 * en entier rendrait ces cas illisibles pour rien.
 */
function fiche(worksheetId: string, assignmentId: string): StudentWorksheet {
	return { worksheet_id: worksheetId, assignment_id: assignmentId } as StudentWorksheet;
}

function section(id: string, title: string, displayOrder: number) {
	return {
		id,
		chapterId: 'chap',
		sourceId: null,
		hidden: false,
		title,
		displayOrder,
		createdAt: '2026-09-14T00:00:00Z',
		updatedAt: '2026-09-14T00:00:00Z'
	};
}

function document(id: string, sectionId: string | null, sectionOrder: number) {
	return {
		id,
		chapterId: 'chap',
		title: `Document ${id}`,
		description: null,
		sourceType: 'google_drive' as const,
		storagePath: null,
		fileName: null,
		mimeType: null,
		fileSize: null,
		googleFileId: null,
		googleDriveUrl: 'https://example.invalid/doc',
		thumbnailUrl: null,
		displayOrder: 0,
		sectionId,
		sectionOrder,
		createdAt: '2026-09-14T00:00:00Z',
		updatedAt: '2026-09-14T00:00:00Z',
		publishedAt: '2026-09-14T00:00:00Z',
		sourceId: null,
		hidden: false
	};
}

function entree(partiel: Partial<BuildPlanInput> = {}): BuildPlanInput {
	return {
		sections: [],
		documents: [],
		exercises: [],
		checklistItems: [],
		worksheets: [],
		exerciseTitles: {},
		worksheetPlacements: {},
		...partiel
	};
}

describe('buildChapterPlan', () => {
	it('rend les sections dans l’ordre du professeur', () => {
		const plan = buildChapterPlan(
			entree({
				sections: [section('b', 'Le cours', 2), section('a', 'Préparation', 1)],
				documents: [document('d1', 'a', 0), document('d2', 'b', 0)]
			})
		);

		expect(plan.map((s) => s.title)).toEqual(['Préparation', 'Le cours']);
	});

	/**
	 * LA règle de confidentialité du module. « Bilan » affiché vide en tête de
	 * chapitre annonce un contenu qui n'existe pas ; pire, un titre comme
	 * « Contrôle vendredi » est visible dès que le chapitre l'est, alors que
	 * son contenu attend `published_at`.
	 */
	it('ne rend PAS une section sans contenu', () => {
		const plan = buildChapterPlan(
			entree({
				sections: [section('a', 'Préparation', 1), section('vide', 'Bilan', 2)],
				documents: [document('d1', 'a', 0)]
			})
		);

		expect(plan.map((s) => s.title)).toEqual(['Préparation']);
	});

	it('mélange les types dans une section, dans l’ordre de rangement', () => {
		const plan = buildChapterPlan(
			entree({
				sections: [section('a', 'Le cours', 1)],
				documents: [document('d1', 'a', 1)],
				exercises: [
					{
						id: 'lien-ex',
						chapterId: 'chap',
						exerciseId: 'ex1',
						displayOrder: 0,
						sectionId: 'a',
						sectionOrder: 0,
						createdAt: '2026-09-14T00:00:00Z',
						publishedAt: '2026-09-14T00:00:00Z',
						sourceId: null,
						hidden: false
					}
				],
				exerciseTitles: { ex1: { title: 'Discriminant' } }
			})
		);

		expect(plan[0].items.map((i) => i.kind)).toEqual(['exercise', 'document']);
	});

	it('range un exercice Blocs dans sa section, à sa place (mon-travail PR 5)', () => {
		const plan = buildChapterPlan(
			entree({
				sections: [section('a', 'Les exercices', 1)],
				documents: [document('d1', 'a', 0)],
				blockly: [
					{
						exerciseId: 'bl1',
						title: 'Le carré',
						href: '/blocs/exercices/bl1',
						solved: true,
						sectionId: 'a',
						sectionOrder: 1
					}
				]
			})
		);

		expect(plan[0].items.map((i) => i.kind)).toEqual(['document', 'blockly']);
		expect(plan[0].items[1]).toMatchObject({ kind: 'blockly', blockly: { solved: true } });
	});

	it('range les fiches d’après leur placement', () => {
		const plan = buildChapterPlan(
			entree({
				sections: [section('a', 'Les exercices', 1)],
				worksheets: [fiche('w1', 'aff1')],
				worksheetPlacements: { w1: { sectionId: 'a', sectionOrder: 0 } }
			})
		);

		expect(plan[0].items).toEqual([{ kind: 'worksheet', worksheet: fiche('w1', 'aff1') }]);
	});

	// Une fiche distribuée mais jamais rangée ne doit pas disparaître : elle
	// tombe en « Non classé ».
	it('met une fiche sans placement en « Non classé »', () => {
		const plan = buildChapterPlan(
			entree({
				sections: [section('a', 'Le cours', 1)],
				worksheets: [fiche('w1', 'aff1')]
			})
		);

		expect(plan).toHaveLength(1);
		expect(plan[0].id).toBe(UNASSIGNED_SECTION_ID);
		expect(plan[0].title).toBeNull();
	});

	it('« Non classé » vient en dernier et n’a pas de titre', () => {
		const plan = buildChapterPlan(
			entree({
				sections: [section('a', 'Préparation', 1)],
				documents: [document('d1', 'a', 0), document('d2', null, 0)]
			})
		);

		expect(plan.map((s) => s.title)).toEqual(['Préparation', null]);
	});

	// Même raison que pour le quiz : `ChecklistSection` est conçu pour une
	// liste avec ses statistiques, pas pour une ligne isolée.
	it('regroupe les objectifs d’une section en UNE liste', () => {
		const objectif = (id: string, sectionOrder: number) => ({
			id,
			chapterId: 'chap',
			content: `Objectif ${id}`,
			description: null,
			groupName: null,
			practiceTemplateIds: [],
			testTemplateIds: [],
			displayOrder: 0,
			sectionId: 'a',
			sectionOrder,
			createdAt: '2026-09-14T00:00:00Z',
			updatedAt: '2026-09-14T00:00:00Z',
			publishedAt: '2026-09-14T00:00:00Z',
			sourceId: null,
			hidden: false,
			isCompleted: false,
			completedAt: null
		});

		const plan = buildChapterPlan(
			entree({
				sections: [section('a', 'Préparation', 1)],
				checklistItems: [objectif('o2', 1), objectif('o1', 0)]
			})
		);

		const items = plan[0].items;
		expect(items).toHaveLength(1);
		expect(items[0].kind).toBe('checklist');
		expect(items[0].kind === 'checklist' && items[0].items.map((i) => i.id)).toEqual(['o1', 'o2']);
	});

	it('rend un plan vide quand rien n’est publié', () => {
		expect(buildChapterPlan(entree({ sections: [section('a', 'Préparation', 1)] }))).toEqual([]);
	});
});

describe('buildChapterPlan — séries de chapitre', () => {
	function serie(id: string, sectionId: string | null, sectionOrder: number) {
		return {
			id,
			chapterId: 'chap',
			seriesId: `serie-${id}`,
			form: 'flash' as const,
			displayOrder: 0,
			sectionId,
			sectionOrder,
			createdAt: '2026-10-02T00:00:00Z',
			publishedAt: '2026-10-02T00:00:00Z',
			sourceId: null,
			hidden: false,
			title: `Série ${id}`,
			questionCount: 3,
			launchHref: '/automaths/test?mode=flash',
			seriesType: null,
			notion: null,
			notionPart: null,
			groupName: null,
			partName: null,
			templateIds: []
		};
	}

	it('range la série dans sa section, à son rang parmi les autres types', () => {
		const plan = buildChapterPlan(
			entree({
				sections: [section('s1', 'Méthodes', 1)],
				documents: [document('d1', 's1', 0), document('d2', 's1', 2)],
				series: [serie('c1', 's1', 1)]
			})
		);

		expect(plan).toHaveLength(1);
		expect(plan[0].items.map((i) => i.kind)).toEqual(['document', 'series', 'document']);
		const item = plan[0].items[1];
		expect(item.kind === 'series' && item.series.id).toBe('c1');
	});

	it('une série non rangée tombe en « Non classé »', () => {
		const plan = buildChapterPlan(entree({ series: [serie('c1', null, 0)] }));
		expect(plan).toEqual([
			{
				id: UNASSIGNED_SECTION_ID,
				title: null,
				items: [{ kind: 'series', series: serie('c1', null, 0) }]
			}
		]);
	});

	it('sans série (champ absent), le plan est inchangé', () => {
		const plan = buildChapterPlan(entree({ sections: [section('s1', 'Méthodes', 1)] }));
		expect(plan).toEqual([]);
	});
});
