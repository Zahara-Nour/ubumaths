import { describe, expect, it } from 'vitest';
import {
	cryptoRandomInt,
	drawGameQuestions,
	gradeGameAnswer,
	joinCode,
	missedGameQuestion,
	storedInstanceWithoutSeed,
	type GameErrors
} from '../questions';
import { JOIN_CODE_PATTERN } from '#lib/class-game/rules.ts';
import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
import { templateMarkdown, type ResolvedMarkdown } from '#lib/ubumark/index.ts';
import type { SeriesItem } from '#lib/validation/series.ts';

class ErreurDeJeu extends Error {
	constructor(
		public status: number,
		message: string
	) {
		super(message);
	}
}

const ERREURS: GameErrors = {
	logLabel: '[test]',
	fail(status, message) {
		throw new ErreurDeJeu(status, message);
	},
	unavailable() {
		throw new ErreurDeJeu(500, 'indisponible');
	}
};

/** Question à une case : 2 + 3 = 5 (graine gardée en base) */
const QUESTION = {
	templateId: 'modele-test',
	seed: 42,
	statement: '2 + 3 = $\\placeholder[0]{}$' as ResolvedMarkdown,
	blanks: [{ expectedAnswer: '5', expectedAnswerLatex: '5', type: 'math' }],
	grades: ['6'],
	level: 1,
	generatedAt: ''
} as QuestionInstance;

describe('code d’accès et hasard', () => {
	it('tire un code de 4 signes sans ambiguïté', () => {
		for (let i = 0; i < 50; i++) expect(joinCode(cryptoRandomInt)).toMatch(JOIN_CODE_PATTERN);
	});

	it('reste dans [0, max]', () => {
		for (let i = 0; i < 200; i++) {
			const n = cryptoRandomInt(3);
			expect(n).toBeGreaterThanOrEqual(0);
			expect(n).toBeLessThanOrEqual(3);
		}
	});
});

describe('instance gardée en base', () => {
	it('retire la graine', () => {
		const instance = storedInstanceWithoutSeed({ ...QUESTION });
		expect(instance).not.toBeNull();
		expect(instance).not.toHaveProperty('seed');
		expect(instance?.blanks).toEqual(QUESTION.blanks);
	});

	it('refuse ce qui n’a pas la forme d’une instance', () => {
		expect(storedInstanceWithoutSeed(null)).toBeNull();
		expect(storedInstanceWithoutSeed([1, 2])).toBeNull();
		expect(storedInstanceWithoutSeed('texte')).toBeNull();
	});
});

describe('correction par le serveur', () => {
	it('juste : aucune correction à montrer', () => {
		const { answer, verdict } = gradeGameAnswer(QUESTION, ['5'], ERREURS);
		expect(verdict.isCorrect).toBe(true);
		expect(missedGameQuestion(3, QUESTION, answer, verdict)).toBeNull();
	});

	it('faux : la correction de la question, à son rang', () => {
		const { answer, verdict } = gradeGameAnswer(QUESTION, ['6'], ERREURS);
		expect(verdict.isCorrect).toBe(false);
		const missed = missedGameQuestion(3, QUESTION, answer, verdict);
		expect(missed?.position).toBe(3);
		expect(missed?.answer).toEqual({ values: ['6'] });
	});

	it('sans réponse : faux', () => {
		const { answer, verdict } = gradeGameAnswer(QUESTION, undefined, ERREURS);
		expect(answer).toBeNull();
		expect(verdict.isCorrect).toBe(false);
	});
});

// ============================================================================
// Tirage d'une partie : chaque tour de la série est mélangé
// ============================================================================

/** Modèle à beaucoup de questions possibles (identifiant UUID, comme en base) */
function modele(id: string, lettre: string): QuestionTemplate {
	return {
		id,
		title: lettre,
		status: 'published',
		grades: ['6'],
		level: 1,
		variations: [
			{
				statement: templateMarkdown(`${lettre} : ${'${{a}}'} + 1 = ?$`),
				variables: [{ name: 'a', expression: '{{random:1..900}}' }],
				blanks: [{ expectedAnswer: '0' }]
			}
		]
	} as QuestionTemplate;
}

const A = modele('00000000-0000-4000-8000-00000000000a', 'A');
const B = modele('00000000-0000-4000-8000-00000000000b', 'B');
const C = modele('00000000-0000-4000-8000-00000000000c', 'C');
const NOMS = new Map([
	[A.id, 'A'],
	[B.id, 'B'],
	[C.id, 'C']
]);

function ligne(template: QuestionTemplate, quantity = 1): SeriesItem {
	return { templateId: template.id, quantity, delay: 0 };
}

/** Lettres des modèles de la partie tirée, dans l’ordre */
function tours(items: SeriesItem[], bornes: { min: number; max: number; maxRounds: number }) {
	const tirage = drawGameQuestions(items, [A, B, C], cryptoRandomInt, {
		...bornes,
		logLabel: '[test]'
	});
	return tirage.map((question) => NOMS.get(question.templateId));
}

describe('tirage d’une partie', () => {
	const SERIE = [ligne(A), ligne(B), ligne(C)];

	it('chaque tour contient chaque ligne de la série, une fois', () => {
		for (let essai = 0; essai < 20; essai++) {
			const lettres = tours(SERIE, { min: 9, max: 9, maxRounds: 3 });
			expect(lettres).toHaveLength(9);
			for (let tour = 0; tour < 3; tour++) {
				expect(lettres.slice(tour * 3, tour * 3 + 3).sort()).toEqual(['A', 'B', 'C']);
			}
		}
	});

	it('l’ordre des modèles change d’un tour à l’autre, d’une partie à l’autre', () => {
		const ordres = new Set<string>();
		for (let essai = 0; essai < 40; essai++) {
			const lettres = tours(SERIE, { min: 9, max: 9, maxRounds: 3 });
			for (let tour = 0; tour < 3; tour++)
				ordres.add(lettres.slice(tour * 3, tour * 3 + 3).join(''));
		}
		// 120 tours tirés : les 6 ordres possibles apparaissent (sinon : ordre de la série figé)
		expect(ordres.size).toBe(6);
	});

	it('une ligne à plusieurs questions garde sa quantité dans chaque tour', () => {
		for (let essai = 0; essai < 20; essai++) {
			const lettres = tours([ligne(A, 2), ligne(B)], { min: 6, max: 6, maxRounds: 2 });
			for (let tour = 0; tour < 2; tour++) {
				expect(lettres.slice(tour * 3, tour * 3 + 3).sort()).toEqual(['A', 'A', 'B']);
			}
		}
	});

	it('plafond atteint en cours de tour : les tours complets restent entiers', () => {
		const lettres = tours(SERIE, { min: 9, max: 7, maxRounds: 3 });
		expect(lettres).toHaveLength(7);
		expect(lettres.slice(0, 3).sort()).toEqual(['A', 'B', 'C']);
		expect(lettres.slice(3, 6).sort()).toEqual(['A', 'B', 'C']);
	});
});
