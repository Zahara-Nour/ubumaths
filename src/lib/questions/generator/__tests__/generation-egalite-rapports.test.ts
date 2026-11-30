/**
 * Case « égalité de rapports de longueurs » (outil 68, lot `egalite-rapports`) :
 * l'élève écrit l'égalité de Thalès, juste à l'ordre des lettres d'un segment, à
 * l'ordre des rapports et à l'inversion de TOUS les rapports près. Exemple d'élève :
 * « M ∈ [AB], N ∈ [AC], (MN) // (BC) : écris l'égalité de Thalès ».
 */

import { describe, it, expect } from 'vitest';
import { generateInstance } from '../instance-generator';
import type { QuestionTemplate, TemplateBlank } from '../../types';
import type { CapitalPairs } from '#lib/mathAST/parser/types.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';
import { validateAnswer } from '#lib/utils/answer-validator.ts';
import { RATIO_EQUALITY_FEEDBACK } from '#lib/questions/ratio-equality.ts';

// ============================================================================
// HELPERS
// ============================================================================

const TROIS_RAPPORTS = '\\frac{AM}{AB}=\\frac{AN}{AC}=\\frac{MN}{BC}';

function makeTemplate(
	blanks: TemplateBlank[],
	capitalPairs: CapitalPairs = 'length',
	statement = 'Écris l’égalité de Thalès : $?$'
): QuestionTemplate {
	return {
		id: 'test-egalite-rapports',
		title: 'Égalité de rapports',
		status: 'draft',
		grades: ['3'],
		level: 1,
		shared: { capitalPairs },
		variations: [{ statement: templateMarkdown(statement), blanks }]
	};
}

function instanceOf(template: QuestionTemplate) {
	const result = generateInstance(template, 42);
	if (!result.success) throw new Error(result.errors.join(' ; '));
	return result.instance;
}

function verdict(template: QuestionTemplate, answers: string[]) {
	return validateAnswer(answers, instanceOf(template), answers);
}

const thales = makeTemplate([{ expectedAnswer: TROIS_RAPPORTS }]);
const deuxRapports = makeTemplate([{ expectedAnswer: '\\frac{AM}{AB}=\\frac{AN}{AC}' }]);

// ============================================================================
// NOMINAL
// ============================================================================

describe('égalité de rapports — cas nominal', () => {
	it.each([
		['l’attendue', TROIS_RAPPORTS],
		['les lettres d’un segment dans l’autre ordre', '\\frac{MA}{BA}=\\frac{AN}{CA}=\\frac{NM}{BC}'],
		['les rapports dans un autre ordre', '\\frac{AN}{AC}=\\frac{MN}{BC}=\\frac{AM}{AB}'],
		['tous les rapports inversés', '\\frac{AB}{AM}=\\frac{AC}{AN}=\\frac{BC}{MN}'],
		['inversés et mélangés', '\\frac{CB}{NM}=\\frac{AB}{MA}=\\frac{AC}{AN}'],
		['écrite avec \\dfrac', '\\dfrac{AM}{AB}=\\dfrac{AN}{AC}=\\dfrac{MN}{BC}'],
		['écrite avec ÷', 'AM\\div AB=AN\\div AC=MN\\div BC']
	])('%s : juste', (_label, answer) => {
		expect(verdict(thales, [answer]).isCorrect).toBe(true);
	});

	it('papillon (points primés) : juste à l’inversion près', () => {
		const papillon = makeTemplate([
			{ expectedAnswer: "\\frac{OA'}{OA}=\\frac{OB'}{OB}=\\frac{A'B'}{AB}" }
		]);
		const answer = "\\frac{OA}{A'O}=\\frac{OB}{OB'}=\\frac{AB}{B'A'}";
		expect(verdict(papillon, [answer]).isCorrect).toBe(true);
	});

	it('le modèle n’attend que deux rapports : deux suffisent', () => {
		expect(verdict(deuxRapports, ['\\frac{AC}{AN}=\\frac{AB}{AM}']).isCorrect).toBe(true);
	});
});

// ============================================================================
// LIMITES ET ERREURS
// ============================================================================

describe('égalité de rapports — erreurs, avec leur message', () => {
	it.each([
		[
			'sens mêlés',
			'\\frac{AB}{AM}=\\frac{AN}{AC}=\\frac{MN}{BC}',
			RATIO_EQUALITY_FEEDBACK.mixedDirections
		],
		[
			'un rapport manquant (Q1)',
			'\\frac{AM}{AB}=\\frac{AN}{AC}',
			RATIO_EQUALITY_FEEDBACK.missingOne
		],
		[
			'un rapport écrit deux fois',
			'\\frac{AM}{AB}=\\frac{MA}{AB}=\\frac{MN}{BC}',
			RATIO_EQUALITY_FEEDBACK.missingOne
		],
		[
			'deux rapports manquants',
			'\\frac{AM}{AB}=\\frac{MA}{BA}',
			RATIO_EQUALITY_FEEDBACK.missingMany
		],
		[
			'mauvais segments',
			'\\frac{AM}{MB}=\\frac{AN}{NC}=\\frac{MN}{BC}',
			RATIO_EQUALITY_FEEDBACK.wrongSegments
		],
		[
			'rapports d’un même triangle (Q2)',
			'\\frac{AM}{AN}=\\frac{AB}{AC}',
			RATIO_EQUALITY_FEEDBACK.notRatios
		],
		['produit en croix (Q2)', 'AM\\times AC=AN\\times AB', RATIO_EQUALITY_FEEDBACK.notRatios],
		[
			'un rapport en trop, écrit deux fois',
			'\\frac{AM}{AB}=\\frac{AN}{AC}=\\frac{MN}{BC}=\\frac{MA}{AB}',
			RATIO_EQUALITY_FEEDBACK.duplicate
		],
		[
			'une inégalité dans la chaîne',
			'\\frac{AM}{AB}\\le\\frac{AN}{AC}=\\frac{MN}{BC}',
			RATIO_EQUALITY_FEEDBACK.notEquality
		],
		['un rapport seul', '\\frac{AM}{AB}', RATIO_EQUALITY_FEEDBACK.notEquality],
		['un nombre', '3', RATIO_EQUALITY_FEEDBACK.notEquality]
	])('%s : faux, avec son message', (_label, answer, feedback) => {
		const result = verdict(thales, [answer]);
		expect(result.isCorrect).toBe(false);
		expect(result.feedback).toBe(feedback);
	});

	it('case vide : faux', () => {
		expect(verdict(thales, ['']).isCorrect).toBe(false);
	});
});

// ============================================================================
// PORTÉE : seulement les égalités de rapports de longueurs
// ============================================================================

describe('égalité de rapports — portée', () => {
	it('modèle en mode produit : comparaison d’avant (rapports inversés faux)', () => {
		const produit = makeTemplate([{ expectedAnswer: TROIS_RAPPORTS }], 'product');
		const answer = '\\frac{AB}{AM}=\\frac{AC}{AN}=\\frac{BC}{MN}';
		expect(verdict(produit, [answer]).isCorrect).toBe(false);
	});

	it('une longueur ordinaire reste jugée en valeur', () => {
		const longueur = makeTemplate([{ expectedAnswer: '4' }], 'length', 'AB = $?$');
		expect(verdict(longueur, ['4']).isCorrect).toBe(true);
		expect(verdict(longueur, ['5']).isCorrect).toBe(false);
	});

	it('cases sans ordre (orderIndependent) : chaque égalité jugée par le juge', () => {
		const deuxCases = makeTemplate(
			[
				{ expectedAnswer: '\\frac{AM}{AB}=\\frac{AN}{AC}' },
				{ expectedAnswer: '\\frac{EF}{EG}=\\frac{EH}{EK}' }
			],
			'length',
			'Écris les deux égalités : $?$ et $?$'
		);
		const instance = instanceOf(deuxCases);
		instance.options = { ...instance.options, orderIndependent: true };
		const answers = ['\\frac{EG}{EF}=\\frac{EK}{EH}', '\\frac{AN}{AC}=\\frac{AM}{AB}'];
		expect(validateAnswer(answers, instance, answers).isCorrect).toBe(true);
	});
});
