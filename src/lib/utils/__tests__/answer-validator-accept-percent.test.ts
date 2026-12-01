/**
 * Option de case « accepter le pourcentage » (`acceptPercent`)
 * =============================================================
 *
 * Un pourcentage est une écriture d'une proportion (décision de David du 2026-11-30,
 * chantier automatismes-lycee-proportions) : attendu `\frac{1}{8}` ou `0{,}125`, l'élève
 * peut répondre `12{,}5\,\%` (pourcentage d'un nombre décimal, de MÊME valeur). Sans
 * l'option, le contrôle de forme compare les écritures et le refuse (`bad_form`).
 * Un calcul non effectué (`10\%+2{,}5\%`) reste refusé ; une valeur différente reste fausse.
 */

import { describe, it, expect } from 'vitest';
import { validateAnswer } from '../answer-validator';
import { FORGOTTEN_PERCENT_SIGN } from '#lib/questions/feedback.ts';
import type { InstanceBlank, QuestionInstance } from '#lib/questions/types.ts';
import type { ResolvedMarkdown } from '#lib/ubumark/index.ts';

// ============================================================================
// HELPERS
// ============================================================================

function createInstance(
	blanks: InstanceBlank[],
	options?: QuestionInstance['options']
): QuestionInstance {
	return {
		templateId: 'test-accept-percent',
		statement: 'Donne la proportion' as ResolvedMarkdown,
		blanks,
		grades: ['2'],
		level: 1,
		generatedAt: new Date().toISOString(),
		...(options && { options })
	};
}

function blank(
	expectedAnswer: string,
	acceptPercent?: boolean,
	extra: Partial<InstanceBlank> = {}
): InstanceBlank {
	return {
		expectedAnswer,
		type: 'math',
		...(acceptPercent !== undefined && { acceptPercent }),
		...extra
	};
}

function check(
	answer: string,
	expected: string,
	acceptPercent?: boolean,
	extra: Partial<InstanceBlank> = {},
	options?: QuestionInstance['options']
) {
	return validateAnswer(
		[answer],
		createInstance([blank(expected, acceptPercent, extra)], options),
		[answer]
	);
}

// ============================================================================
// NOMINAL
// ============================================================================

describe('acceptPercent — cas nominal', () => {
	it.each(['12{,}5\\%', '12.5\\%', '12{,}5\\,\\%', '12{,}5 \\%'])(
		'%s juste pour \\frac{1}{8}',
		(answer) => {
			const verdict = check(answer, '\\frac{1}{8}', true);
			expect(verdict.isCorrect).toBe(true);
			expect(verdict.status ?? 'correct').toBe('correct');
		}
	);

	it('20\\% juste pour 0{,}2 (attendu décimal)', () => {
		const verdict = check('20\\%', '0{,}2', true);
		expect(verdict.isCorrect).toBe(true);
		expect(verdict.status ?? 'correct').toBe('correct');
	});

	it('pourcentage entier pour une fraction : 25\\% pour \\dfrac{1}{4}', () => {
		const verdict = check('25\\%', '\\dfrac{1}{4}', true);
		expect(verdict.isCorrect).toBe(true);
		expect(verdict.status ?? 'correct').toBe('correct');
	});

	it('avec acceptDecimal : fraction, décimal et pourcentage tous justes', () => {
		for (const answer of ['\\frac{1}{8}', '0{,}125', '12{,}5\\%']) {
			const verdict = check(answer, '\\frac{1}{8}', true, { acceptDecimal: true });
			expect(verdict.isCorrect).toBe(true);
			expect(verdict.status ?? 'correct').toBe('correct');
		}
	});

	it('fractions irréductibles strictes : le pourcentage reste juste', () => {
		const verdict = check(
			'12{,}5\\%',
			'\\frac{1}{8}',
			true,
			{},
			{
				constraints: { reducedFractions: 'strict' }
			}
		);
		expect(verdict.isCorrect).toBe(true);
		expect(verdict.status ?? 'correct').toBe('correct');
	});
});

// ============================================================================
// LIMITES
// ============================================================================

describe('acceptPercent — cas limites', () => {
	it.each([
		['125\\%', '\\frac{1}{8}'],
		['1{,}25\\%', '\\frac{1}{8}'],
		['12\\%', '\\frac{1}{8}'],
		['33\\%', '\\dfrac{1}{3}']
	])('valeur différente : %s faux pour %s', (answer, expected) => {
		expect(check(answer, expected, true).isCorrect).toBe(false);
	});

	it('pourcentage arrondi d’un nombre sans écriture décimale finie : faux', () => {
		expect(check('33{,}3\\%', '\\dfrac{1}{3}', true).isCorrect).toBe(false);
	});

	it('calcul non effectué : 10\\%+2{,}5\\% reste refusé', () => {
		const verdict = check('10\\%+2{,}5\\%', '\\frac{1}{8}', true);
		expect(verdict.isCorrect).toBe(false);
		expect(verdict).toEqual(check('10\\%+2{,}5\\%', '\\frac{1}{8}'));
	});

	it('fraction suivie de % : même verdict qu’avant', () => {
		expect(check('\\frac{25}{2}\\%', '\\frac{1}{8}', true)).toEqual(
			check('\\frac{25}{2}\\%', '\\frac{1}{8}')
		);
	});

	it('zéro inutile : 12{,}50\\% vaut ½ point, comme 0{,}1250 en décimal', () => {
		const verdict = check('12{,}50\\%', '\\frac{1}{8}', true);
		expect(verdict.isCorrect).toBe(true);
		expect(verdict.status).toBe('unoptimal_form');
	});

	it.each(['12{,}5\\%\\,', '12{,}5%', '12{,}5\\,\\% '])(
		'%s (espace après, % non échappé) : juste pour \\frac{1}{8}',
		(answer) => {
			const verdict = check(answer, '\\frac{1}{8}', true);
			expect(verdict.isCorrect).toBe(true);
			expect(verdict.status ?? 'correct').toBe('correct');
		}
	);

	it('précision demandée : même verdict en case seule et en ordre libre', () => {
		const precision: InstanceBlank['precision'] = { type: 'decimal', digits: 3 };
		const single = check('12{,}5\\%', '0{,}125', true, { precision });
		const answers = ['12{,}5\\%', '75\\%'];
		const free = validateAnswer(
			answers,
			createInstance(
				[blank('0{,}125', true, { precision }), blank('0{,}75', true, { precision })],
				{ orderIndependent: true }
			),
			answers
		);
		expect(single.status).toBe('bad_form');
		expect(free.status).toBe('bad_form');
	});

	it('attendu en pourcentage : rien ne change', () => {
		expect(check('20\\%', '20\\%', true)).toEqual(check('20\\%', '20\\%'));
		expect(check('0{,}2', '20\\%', true)).toEqual(check('0{,}2', '20\\%'));
	});
});

// ============================================================================
// SANS L'OPTION — comportement actuel
// ============================================================================

describe('acceptPercent absent ou faux — rien ne change', () => {
	it.each([
		['12{,}5\\%', '\\frac{1}{8}', undefined],
		['12{,}5\\%', '\\frac{1}{8}', false],
		['20\\%', '0{,}2', undefined]
	] as const)('%s pour %s → bad_form', (answer, expected, flag) => {
		expect(check(answer, expected, flag)).toMatchObject({ isCorrect: false, status: 'bad_form' });
	});
});

// ============================================================================
// PLUSIEURS CASES
// ============================================================================

describe('acceptPercent — plusieurs cases', () => {
	const blanks = [blank('\\frac{1}{8}', true), blank('\\frac{3}{4}', true)];

	it('ordre imposé : deux pourcentages justes', () => {
		const answers = ['12{,}5\\%', '75\\%'];
		const verdict = validateAnswer(answers, createInstance(blanks), answers);
		expect(verdict.isCorrect).toBe(true);
		expect(verdict.status ?? 'correct').toBe('correct');
	});

	it('ordre imposé : seule la case avec l’option accepte le pourcentage', () => {
		const mixed = [blank('\\frac{1}{8}', true), blank('\\frac{3}{4}')];
		const answers = ['12{,}5\\%', '75\\%'];
		expect(validateAnswer(answers, createInstance(mixed), answers)).toMatchObject({
			isCorrect: false,
			status: 'bad_form'
		});
	});

	it('ordre libre : pourcentages dans l’autre ordre, justes', () => {
		const answers = ['75\\%', '12{,}5\\%'];
		const verdict = validateAnswer(
			answers,
			createInstance(blanks, { orderIndependent: true }),
			answers
		);
		expect(verdict.isCorrect).toBe(true);
		expect(verdict.status ?? 'correct').toBe('correct');
	});
});

// ============================================================================
// SYMBOLE % OUBLIÉ (accord de David du 2026-12-01)
// ============================================================================

/**
 * `12,5` pour `\frac{1}{8}` : l'élève a écrit le pourcentage sans son symbole. La réponse
 * reste fausse, mais il lit pourquoi, comme quand l'attendu est déjà un pourcentage.
 */
describe('acceptPercent — symbole % oublié', () => {
	it.each([
		['12{,}5', '\\frac{1}{8}'],
		['12.5', '\\frac{1}{8}'],
		['20', '0{,}2'],
		['25', '\\dfrac{1}{4}'],
		['100', '1']
	])('%s pour %s : faux, avec le rappel du %', (answer, expected) => {
		expect(check(answer, expected, true)).toMatchObject({
			isCorrect: false,
			feedback: FORGOTTEN_PERCENT_SIGN
		});
	});

	it('sans l’option : faux, sans le rappel du %', () => {
		const verdict = check('12{,}5', '\\frac{1}{8}');
		expect(verdict.isCorrect).toBe(false);
		expect(verdict.feedback).not.toBe(FORGOTTEN_PERCENT_SIGN);
	});

	it.each([
		['13', '\\frac{1}{8}'],
		['1{,}25', '\\frac{1}{8}'],
		['10+2{,}5', '\\frac{1}{8}'],
		['\\frac{25}{2}', '\\frac{1}{8}']
	])('%s pour %s : faux, sans le rappel du %', (answer, expected) => {
		const verdict = check(answer, expected, true);
		expect(verdict.isCorrect).toBe(false);
		expect(verdict.feedback).not.toBe(FORGOTTEN_PERCENT_SIGN);
	});

	it('ordre libre : le rappel vaut aussi pour une réponse non appariée', () => {
		const blanks = [blank('\\frac{1}{8}', true), blank('\\frac{3}{4}', true)];
		const answers = ['12{,}5\\%', '75'];
		expect(
			validateAnswer(answers, createInstance(blanks, { orderIndependent: true }), answers)
		).toMatchObject({ isCorrect: false, feedback: FORGOTTEN_PERCENT_SIGN });
	});

	it('ordre libre : deux réponses sans le symbole, le rappel', () => {
		const blanks = [blank('\\frac{1}{8}', true), blank('\\frac{3}{4}', true)];
		const answers = ['12{,}5', '75'];
		expect(
			validateAnswer(answers, createInstance(blanks, { orderIndependent: true }), answers)
		).toMatchObject({ isCorrect: false, feedback: FORGOTTEN_PERCENT_SIGN });
	});

	it('attendu négatif : -12{,}5 pour -\\frac{1}{8}, le rappel', () => {
		expect(check('-12{,}5', '-\\frac{1}{8}', true)).toMatchObject({
			isCorrect: false,
			feedback: FORGOTTEN_PERCENT_SIGN
		});
	});

	// Suivie de %, la réponse n'y serait pas juste non plus : le rappel tromperait
	it.each<[string, Partial<InstanceBlank>, string, string]>([
		['précision', { precision: { type: 'decimal', digits: 2 } }, '0{,}1234', '12{,}34'],
		['forme imposée', { requiredForm: 'fraction' }, '\\frac{1}{8}', '12{,}5']
	])('%s : pas de rappel', (_, extra, expected, answer) => {
		expect(check(`${answer}\\%`, expected, true, extra).isCorrect).toBe(false);
		const verdict = check(answer, expected, true, extra);
		expect(verdict.isCorrect).toBe(false);
		expect(verdict.feedback).not.toBe(FORGOTTEN_PERCENT_SIGN);
	});
});
