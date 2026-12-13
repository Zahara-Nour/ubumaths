import { describe, expect, it } from 'vitest';
import {
	cryptoRandomInt,
	gradeGameAnswer,
	joinCode,
	missedGameQuestion,
	storedInstanceWithoutSeed,
	type GameErrors
} from '../questions';
import { JOIN_CODE_PATTERN } from '#lib/class-game/rules.ts';
import type { QuestionInstance } from '#lib/questions/types.ts';
import type { ResolvedMarkdown } from '#lib/ubumark/index.ts';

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
