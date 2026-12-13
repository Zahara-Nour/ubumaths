/**
 * Erreurs des élèves lues dans les traces (chantier `erreurs-expressions`, lot 1) :
 * cases fausses d'une trace de série rejouée, d'une réponse de contrôle, regroupement
 * par modèle. Données fictives.
 */
import { describe, expect, it } from 'vitest';
import {
	groupByTemplate,
	hasLetter,
	isInsideRepository,
	wrongBlanksOfControl,
	wrongBlanksOfTrace,
	type ControlAnswerRow,
	type TraceRow,
	type WrongBlank
} from '../erreurs-des-traces';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import { toQuestionTemplate, type QuestionTemplateRow } from '#lib/types/question-template.ts';

const TEMPLATE = '4d5e6f70-4444-4444-8444-444444444441';
const UPDATED_AT = '2026-11-12T08:00:00Z';
const SEED = 42;

/** Modèle minimal que `generateInstance` sait tirer */
function template(
	blanks: Array<Record<string, unknown>>,
	statement = 'Calcule ${{a}} + 1$\n\n$?$'
): QuestionTemplate {
	return toQuestionTemplate({
		id: TEMPLATE,
		title: 'Ajouter 1',
		description: null,
		classification_node_id: null,
		level: 1,
		status: 'published',
		grades: ['6'],
		delay: null,
		variations: [
			{
				statement,
				variables: [{ name: 'a', expression: '2..9' }],
				blanks,
				correction: { steps: ['x'] }
			}
		],
		shared: null,
		options: null,
		default_display_options: null,
		test_specs: null,
		exercise_instruction: null,
		created_at: '2026-11-01T08:00:00Z',
		updated_at: UPDATED_AT,
		created_by: null,
		type: 'fill_in_blanks',
		precision: null
	} as unknown as QuestionTemplateRow) as QuestionTemplate;
}

const NUMBER = template([{ expectedAnswer: '{{eval:a+1}}' }]);
const EXPRESSION = template([{ expectedAnswer: '{{a}}x+1' }], 'Réduis ${{a}}x + 1$\n\n$?$');
const TWO_BLANKS = template(
	[{ expectedAnswer: '{{eval:a+1}}' }, { expectedAnswer: '{{eval:a+2}}' }],
	'Calcule ${{a}}+1$ puis ${{a}}+2$\n\n$?$ et $?$'
);

/** Valeur de `a` au tirage de la graine */
function expectedOf(model: QuestionTemplate, index = 0): string {
	const result = generateInstance(model, SEED);
	if (!result.success || !result.instance) throw new Error('tirage en échec');
	const blank = result.instance.blanks?.[index];
	return blank?.expectedAnswerLatex ?? blank?.expectedAnswer ?? '';
}

function trace(overrides: Partial<TraceRow> = {}): TraceRow {
	return {
		template_id: TEMPLATE,
		success: false,
		seed: SEED,
		answer_parts: ['0'],
		part_verdicts: [false],
		created_at: '2026-12-03T10:00:00Z',
		answered_as_choice: false,
		...overrides
	};
}

describe('hasLetter', () => {
	it('lettre hors commandes LaTeX et texte', () => {
		expect(hasLetter('3x+1')).toBe(true);
		expect(hasLetter('\\frac{3}{4}')).toBe(false);
		expect(hasLetter('3\\text{ cm}')).toBe(false);
	});
});

describe('isInsideRepository', () => {
	it('chemin dans le dépôt (relatif compris) : refusé ; ailleurs : accepté', () => {
		expect(isInsideRepository('/depot/sortie.json', '/depot')).toBe(true);
		expect(isInsideRepository('/depot/data/sortie.json', '/depot')).toBe(true);
		expect(isInsideRepository('/depot/../ailleurs/sortie.json', '/depot')).toBe(false);
		expect(isInsideRepository('/depot-voisin/sortie.json', '/depot')).toBe(false);
		expect(isInsideRepository('/tmp/sortie.json', '/depot')).toBe(false);
	});
});

describe('wrongBlanksOfTrace', () => {
	it('trace ratée : la case fausse, avec l’attendu rejoué de la graine et le mois', () => {
		const expected = expectedOf(NUMBER);
		const rows = wrongBlanksOfTrace(trace({ answer_parts: ['0'] }), NUMBER);
		expect(rows).toEqual([
			{
				templateId: TEMPLATE,
				source: 'série',
				month: '2026-12',
				statement: expect.stringContaining('Calcule'),
				blank: 1,
				expected,
				answer: '0',
				expression: false,
				kind: null
			}
		]);
	});

	it('type déjà deviné : le nom lu par le prof', () => {
		const expected = Number(expectedOf(NUMBER));
		const [row] = wrongBlanksOfTrace(trace({ answer_parts: [String(-expected)] }), NUMBER) ?? [];
		expect(row?.kind).toBe('Erreur de signe');
	});

	it('attendu avec une lettre : case en expression', () => {
		const [row] = wrongBlanksOfTrace(trace({ answer_parts: ['x+1'] }), EXPRESSION) ?? [];
		expect(row).toMatchObject({ expression: true, answer: 'x+1' });
		expect(row?.expected).toContain('x');
	});

	it('deux cases : seule la case fausse', () => {
		const rows = wrongBlanksOfTrace(
			trace({ answer_parts: [expectedOf(TWO_BLANKS), '0'], part_verdicts: [true, false] }),
			TWO_BLANKS
		);
		expect(rows).toHaveLength(1);
		expect(rows?.[0]).toMatchObject({ blank: 2, answer: '0', expected: expectedOf(TWO_BLANKS, 1) });
	});

	it('une seule case sans verdict stocké : fausse d’après la trace', () => {
		const rows = wrongBlanksOfTrace(trace({ part_verdicts: null }), NUMBER);
		expect(rows).toHaveLength(1);
	});

	it('plusieurs cases sans verdict stocké : illisible', () => {
		expect(
			wrongBlanksOfTrace(trace({ answer_parts: ['0', '0'], part_verdicts: null }), TWO_BLANKS)
		).toBeNull();
	});

	it('trace réussie, rien de tapé ou case vide : aucune case', () => {
		expect(wrongBlanksOfTrace(trace({ success: true, part_verdicts: [true] }), NUMBER)).toEqual([]);
		expect(wrongBlanksOfTrace(trace({ answer_parts: null }), NUMBER)).toEqual([]);
		expect(wrongBlanksOfTrace(trace({ answer_parts: ['  '] }), NUMBER)).toEqual([]);
	});

	it('trace sans graine, en QCM, ou antérieure à la modification du modèle : illisible', () => {
		expect(wrongBlanksOfTrace(trace({ seed: null }), NUMBER)).toBeNull();
		expect(wrongBlanksOfTrace(trace({ answered_as_choice: true }), NUMBER)).toBeNull();
		expect(wrongBlanksOfTrace(trace({ created_at: '2026-11-11T08:00:00Z' }), NUMBER)).toBeNull();
	});

	it('dates écrites par la base (`+00:00`, microsecondes) : comparées en instants', () => {
		// Modèle modifié à 08:00:00Z ; `+` se range avant `Z` et `.` en ordre de chaînes
		expect(
			wrongBlanksOfTrace(trace({ created_at: '2026-11-12T08:00:00.5+00:00' }), NUMBER)
		).toHaveLength(1);
		expect(
			wrongBlanksOfTrace(trace({ created_at: '2026-11-12T08:00:00+00:00' }), NUMBER)
		).toBeNull();
		expect(
			wrongBlanksOfTrace(trace({ created_at: '2026-11-12T09:30:00+02:00' }), NUMBER)
		).toBeNull();
	});

	it('la sortie ne porte aucun identifiant d’élève', () => {
		const row = { ...trace(), student_id: 'u-ada', id: 't-1' } as TraceRow;
		expect(JSON.stringify(wrongBlanksOfTrace(row, NUMBER))).not.toMatch(/u-ada|t-1/);
	});
});

describe('wrongBlanksOfControl', () => {
	function control(values: string[], model = NUMBER, status = 'incorrect'): ControlAnswerRow {
		const result = generateInstance(model, SEED);
		return {
			template_id: TEMPLATE,
			question_instance: { ...result.instance, attemptPosition: 3 },
			user_answer: { value: values },
			status,
			is_correct: false,
			created_at: '2026-12-05T09:00:00Z'
		};
	}

	it('réponse fausse : verdict recalculé depuis l’énoncé figé', () => {
		const rows = wrongBlanksOfControl(control(['0']));
		expect(rows).toEqual([
			expect.objectContaining({
				templateId: TEMPLATE,
				source: 'contrôle',
				month: '2026-12',
				blank: 1,
				expected: expectedOf(NUMBER),
				answer: '0'
			})
		]);
	});

	it('deux cases : seule la case fausse', () => {
		const rows = wrongBlanksOfControl(control([expectedOf(TWO_BLANKS), '0'], TWO_BLANKS));
		expect(rows?.map((row) => row.blank)).toEqual([2]);
	});

	it('réponse juste ou sans réponse : aucune case', () => {
		expect(wrongBlanksOfControl(control([expectedOf(NUMBER)], NUMBER, 'correct'))).toEqual([]);
		expect(wrongBlanksOfControl({ ...control(['0']), user_answer: null })).toEqual([]);
	});

	it('ancienne réponse sans statut : fausse d’après `is_correct`', () => {
		expect(wrongBlanksOfControl({ ...control(['0']), status: null })).toHaveLength(1);
		expect(wrongBlanksOfControl({ ...control(['0']), status: null, is_correct: true })).toEqual([]);
	});

	it('énoncé figé illisible : illisible', () => {
		expect(wrongBlanksOfControl({ ...control(['0']), question_instance: 'x' })).toBeNull();
	});
});

describe('groupByTemplate', () => {
	const base: WrongBlank = {
		templateId: TEMPLATE,
		source: 'série',
		month: '2026-12',
		statement: 'Réduis',
		blank: 1,
		expected: '3x+1',
		answer: '4x',
		expression: true,
		kind: null
	};
	const OTHER = '4d5e6f70-4444-4444-8444-444444444442';
	const infos = new Map([
		[TEMPLATE, { title: 'Réduire', grades: ['5'] }],
		[OTHER, { title: 'Autre', grades: ['4'] }]
	]);

	it('même erreur comptée une fois, avec son nombre ; modèles du plus d’erreurs au moins', () => {
		const groups = groupByTemplate(
			[{ ...base, templateId: OTHER }, base, { ...base }, { ...base, answer: '3x' }],
			infos
		);
		expect(groups.map((g) => [g.title, g.total])).toEqual([
			['Réduire', 3],
			['Autre', 1]
		]);
		expect(groups[0].errors.map((e) => [e.answer, e.count])).toEqual([
			['4x', 2],
			['3x', 1]
		]);
		expect(groups[0]).toMatchObject({ id: TEMPLATE.slice(0, 8), grades: ['5'] });
	});

	it('expressions seulement', () => {
		const groups = groupByTemplate([base, { ...base, expression: false }], infos, {
			expressionsOnly: true
		});
		expect(groups[0].total).toBe(1);
	});
});
