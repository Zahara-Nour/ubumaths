/**
 * Les valeurs nommées dans une série (registre-reference, étape C, PR C8a).
 *
 * Phase 0 validée par David le 2026-12-03 (C8-N2, C8-E1) ; Q-C8-1 (a) : dans
 * une série (`.stats`, `.ajustement`, et après `en`), tout ce qui a une valeur
 * compte — `a`, `AC`, `1/2`, `sqrt(2)`, `2a`, `f(2)`, `u(3)` ; Q-C8-6 (a) : la
 * réponse porte aussi ses grandeurs rangées (`quantities`), à côté du texte.
 */

import { describe, it, expect } from 'vitest';
import { consoleSession } from '#lib/mathAST/cli/web/__tests__/console-session.ts';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import { calculationContextOf, consoleContextOf } from '../engine';
import { resolveCommand } from '../commands';
import { createSession, runLine } from '#lib/math-terminal/session.ts';

const LISTS = { L: '1 ; 2 ; 3 ; 4', M: '2 ; 4 ; 5 ; 8' };
const SETUP = [
	'a = 2',
	'f(x) = x^2',
	'u(n) = 2n+1',
	'v(n+1) = 2v(n)+1',
	'v(0) = 3',
	'A = (0;0)',
	'C = (4;3)',
	'b = c + 1'
];
const NOT_NUMBERS =
	'Erreur: certaines valeurs ne sont pas des nombres valides (séparer par « ; » : .stats 12 ; 15 ; 9)';

function session(lists: Record<string, string> = LISTS): CalcSession {
	const atelier = new Atelier();
	for (const [name, definition] of Object.entries(lists)) {
		atelier.create({ kind: 'list', name, definition });
	}
	const made: CalcSession = { atelier, engine: new WebReplEngine(), seed: () => 1 };
	for (const step of SETUP) runInput(made, step);
	return made;
}

/** La réponse de l'Atelier : le texte, ou « REFUS: … ». */
function inAtelier(line: string, lists?: Record<string, string>): string {
	const result = runInput(session(lists), line);
	if (result.kind === 'refus') return `REFUS: ${result.message}`;
	if (result.kind !== 'commande' && result.kind !== 'calcul')
		throw new Error(`reçu ${result.kind}`);
	return result.output;
}

function registry(line: string, lists?: Record<string, string>) {
	const made = session(lists);
	return made.engine.executeTyped(resolveCommand(line), calculationContextOf(made.atelier.memory));
}

/** Le registre seul, avec le contexte de l'Atelier. */
function inRegistry(line: string, lists?: Record<string, string>): string {
	const result = registry(line, lists);
	return result.success ? result.output : `REFUS: ${result.error?.message ?? result.output}`;
}

function inTerminal(line: string): string {
	const terminal = createSession();
	for (const step of ['a = 2', 'f(x) = x^2', 'u(n) = 2n+1']) runLine(terminal, step);
	return runLine(terminal, line).text;
}

describe('une série lit ce qui a une valeur (C8-N2, Q-C8-1)', () => {
	it.each([
		['.stats a ; 3 ; 4', '.stats 2 ; 3 ; 4'],
		['.stats L ; a', '.stats 1 ; 2 ; 3 ; 4 ; 2'],
		['.stats 2a ; 3', '.stats 4 ; 3'],
		['.stats -a ; 3', '.stats -2 ; 3'],
		['.stats f(2) ; 3', '.stats 4 ; 3'],
		['.stats u(1) ; u(2) ; u(3)', '.stats 3 ; 5 ; 7'],
		// Le terme d'une récurrence est une valeur comme une autre
		['.stats v(1) ; 3', '.stats 7 ; 3'],
		['.stats 1/2 ; 3', '.stats 0,5 ; 3'],
		['.stats 10^3 ; 2', '.stats 1000 ; 2'],
		['.stats 50 % ; 2', '.stats 0,5 ; 2'],
		['.stats a', '.stats 2'],
		['.stats 1 ; 2 ; 3 : a ; 1 ; 4', '.stats 1 ; 2 ; 3 : 2 ; 1 ; 4'],
		// Un effectif est un nombre entier (V186) : une fraction qui en vaut un
		['.stats 1 ; a : 6/3 ; 1', '.stats 1 ; 2 : 2 ; 1'],
		['.ajustement a ; 3 ; 4 : 2 ; 4 ; 7', '.ajustement 2 ; 3 ; 4 : 2 ; 4 ; 7'],
		['.ajustement 1 ; 2 ; 3 : a ; 4 ; 7', '.ajustement 1 ; 2 ; 3 : 2 ; 4 ; 7'],
		['.ajustement L : M en x = a', '.ajustement L : M en x = 2'],
		['.ajustement L : M en x = 5a', '.ajustement L : M en x = 10'],
		['.ajustement L : M en y = f(2)', '.ajustement L : M en y = 4'],
		[
			'.ajustement 1 ; 2 ; 3 : a ; 4 ; 7 ; z = ln(y)',
			'.ajustement 1 ; 2 ; 3 : 2 ; 4 ; 7 ; z = ln(y)'
		]
	])('%s répond comme %s', (line, written) => {
		const expected = inRegistry(written);
		expect(expected).not.toMatch(/^REFUS/);

		expect(inRegistry(line)).toBe(expected);
		expect(inAtelier(line)).toBe(inAtelier(written));
	});

	it('une valeur irrationnelle entre à pleine précision', () => {
		// √2 ≈ 1,41421356 : à 4 décimales (1,4142), la moyenne de √2 et 0 serait 0,7071 pile
		expect(inRegistry('.stats sqrt(2) ; sqrt(2) ; sqrt(2)')).toContain('Moyenne ≈ 1,41');
		expect(inRegistry('.stats 1000000sqrt(2) ; 0')).toContain('Maximum ≈ 1414213,56');
		expect(inRegistry('.stats π ; 3')).toContain('Maximum ≈ 3,14');
	});

	it('une mesure de la figure vaut sa valeur, dans l’Atelier', () => {
		expect(inAtelier('.stats AC ; 3')).toBe(inAtelier('.stats 5 ; 3'));
		expect(inAtelier('.stats 2AC ; L')).toBe(inAtelier('.stats 10 ; 1 ; 2 ; 3 ; 4'));
		expect(inAtelier('.ajustement L : M en x = AC')).toBe(inAtelier('.ajustement L : M en x = 5'));
	});

	it('dans pnpm math aussi', () => {
		expect(inTerminal('.stats a ; 3 ; 4')).toBe(inTerminal('.stats 2 ; 3 ; 4'));
		expect(inTerminal('.stats f(2) ; u(1)')).toBe(inTerminal('.stats 4 ; 3'));
	});

	it('sans contexte, une expression sans lettre se lit', () => {
		const engine = new WebReplEngine();

		expect(engine.executeTyped('.stats 1/2 ; 3').output).toBe(
			engine.executeTyped('.stats 0,5 ; 3').output
		);
	});

	it('les écritures d’avant ne changent pas', () => {
		const engine = new WebReplEngine();

		expect(engine.executeTyped('.stats 1, 2, 3').output).toContain('Effectif : 3');
		expect(engine.executeTyped('.stats 1,5 ; 2').output).toContain('Moyenne = 1,75');
		expect(engine.executeTyped('.stats 1 2 3').success).toBe(false);
		expect(inRegistry('.stats L : M')).toContain('Effectif : 19');
	});
});

describe('ce qui n’a pas de valeur est refusé (C8-E1)', () => {
	it.each([
		['.stats z ; 3', 'z'],
		['.stats 1 ; 2 : z ; 3', 'z'],
		['.stats b ; 3', 'b'],
		['.ajustement z ; 2 ; 3 : 2 ; 4 ; 7', 'z'],
		['.ajustement L : M en x = z', 'z']
	])('%s : « %s » n’a pas de valeur', (line, name) => {
		const sentence = `« ${name} » n’a pas de valeur.`;

		expect(inRegistry(line)).toBe(`REFUS: ${sentence}`);
		expect(inAtelier(line)).toBe(`REFUS: ${sentence}`);
	});

	it.each(['.stats rouge ; vert', '.stats 2z ; 3', '.stats 1/0 ; 3', '.stats ln(-1) ; 3'])(
		'%s : le refus d’avant',
		(line) => {
			expect(registry(line).success).toBe(false);
			expect(registry(line).output).toBe(NOT_NUMBERS);
		}
	);

	it('une liste de mots garde son refus', () => {
		const words = { L: 'fille ; garçon ; fille', N: '12 ; 15 ; 9' };

		expect(registry('.stats L', words).output).toBe(NOT_NUMBERS);
		expect(registry('.stats L : N', words).output).toBe(NOT_NUMBERS);
	});

	it('une liste prise dans un calcul reste refusée (Q-C7-2)', () => {
		expect(inRegistry('.stats 2L')).toBe('REFUS: Dans .stats, écris L seule : .stats L');
	});

	it('une ligne qui définit n’est pas une valeur', () => {
		expect(registry('.stats a = 2 ; 3').success).toBe(false);
	});

	it('une commande glissée dans une série ne touche pas au moteur (revue)', () => {
		const { runTyped } = consoleSession('a = 2');

		expect(runTyped('.stats .supprimer a ; 1').success).toBe(false);
		expect(runTyped('.stats .decimal ; 1').success).toBe(false);
		expect(runTyped('a').output).toBe('2');
		expect(runTyped('1/3').output).toBe('1/3');
	});

	it('une valeur très petite, très grande ou avec une unité (revue)', () => {
		const made = session();
		for (const step of ['h = 10^(-9)', 'g = 10^25', 'k = 3[cm]']) runInput(made, step);
		const answer = (line: string) =>
			made.engine.executeTyped(line, calculationContextOf(made.atelier.memory));

		expect(answer('.stats h ; 0').output).toContain('Effectif : 2');
		expect(answer('.stats g ; 1').output).toBe(NOT_NUMBERS);
		expect(answer('.stats k ; 1').output).toBe(NOT_NUMBERS);
		expect(answer('.stats −a ; 1').output).toBe(answer('.stats -2 ; 1').output);
	});

	it('lire une série ne change pas la dernière expression', () => {
		const made = session();
		const context = () => consoleContextOf(made.atelier.memory);
		const quantity = made.engine.executeTyped('3[km]', context());
		expect(quantity.lastAnswer?.quantity).toBeDefined();
		// La dernière réponse est rangée par la mémoire (PR C9a)
		if (quantity.lastAnswer !== undefined) made.atelier.memory.setLastAnswer(quantity.lastAnswer);

		expect(made.engine.executeTyped('.stats a ; 3', context()).lastAnswer).toBeUndefined();
		expect(made.engine.executeTyped('.convert m', context()).success).toBe(true);
	});
});

describe('les phrases du registre sont celles de l’Atelier', () => {
	it('des abscisses toutes égales', () => {
		expect(registry('.ajustement 1 ; 1 ; 1 : 2 ; 4 ; 7').error?.message).toBe(
			'les valeurs X sont toutes identiques (regression impossible)'
		);
	});
});

describe('la réponse rangée, à côté du texte (Q-C8-6)', () => {
	it('.stats rend chaque indicateur', () => {
		const result = registry('.stats 1 ; 2 ; 3 : 2 ; 1 ; 4');

		expect(result.quantities?.map((quantity) => quantity.id)).toEqual([
			'count',
			'mean',
			'median',
			'q1',
			'q3',
			'iqr',
			'd1',
			'd9',
			'min',
			'max',
			'range',
			'variance',
			'deviation'
		]);
		const mean = result.quantities?.find((quantity) => quantity.id === 'mean');
		expect(mean).toEqual({
			id: 'mean',
			label: 'Moyenne',
			value: 16 / 7,
			text: '2,29',
			exact: false,
			// Sa valeur pleine (PR C8a bis, demande de la calculatrice pour K11a)
			fraction: '16/7'
		});
		expect(result.quantities?.find((quantity) => quantity.id === 'median')).toEqual({
			id: 'median',
			label: 'Médiane',
			value: 3,
			text: '3',
			exact: true,
			fraction: '3'
		});
		// Le texte, lui, n'a pas changé
		expect(result.output).toContain('Moyenne ≈ 2,29');
	});

	it('.ajustement rend la droite, le point moyen et r', () => {
		const result = registry('.ajustement 1 ; 2 ; 3 : 2 ; 4 ; 7');
		const byId = new Map(result.quantities?.map((quantity) => [quantity.id, quantity]));

		expect([...byId.keys()]).toEqual(['slope', 'intercept', 'meanX', 'meanY', 'correlation']);
		expect(byId.get('slope')).toEqual({
			id: 'slope',
			label: 'Coefficient directeur a',
			value: 2.5,
			text: '2,5',
			exact: true,
			fraction: '5/2'
		});
		expect(byId.get('intercept')).toMatchObject({ text: '−0,667', exact: false, fraction: '-2/3' });
		expect(byId.get('meanY')).toMatchObject({ text: '4,333', exact: false, fraction: '13/3' });
		expect(byId.get('correlation')?.value).toBeCloseTo(0.9934, 3);
	});

	it('avec un changement de variable, en décimaux', () => {
		const result = registry('.ajustement 1 ; 2 ; 3 : 2 ; 4 ; 7 ; z = ln(y)');
		const slope = result.quantities?.find((quantity) => quantity.id === 'slope');

		expect(slope).toMatchObject({ text: '0,626', exact: false });
		expect(slope?.fraction).toBeUndefined();
	});

	it('un refus n’en porte pas', () => {
		expect(registry('.stats').quantities).toBeUndefined();
	});
});

describe('les prévisions de .ajustement, rangées (V188)', () => {
	it('une prévision de y pour un x, exacte en affine, avec interpolation ou extrapolation', () => {
		const result = registry('.ajustement 1 ; 2 ; 3 : 2 ; 4 ; 7 ; x = 8 ; x = 2');

		expect(result.predictions).toEqual([
			{
				axis: 'x',
				given: '8',
				interpolation: false,
				sentence: 'Pour x = 8 : y ≈ 19,333 (extrapolation)',
				result: {
					id: 'predictedY',
					label: 'y pour x = 8',
					value: 58 / 3,
					text: '19,333',
					exact: false,
					fraction: '58/3'
				}
			},
			{
				axis: 'x',
				given: '2',
				interpolation: true,
				sentence: 'Pour x = 2 : y ≈ 4,333 (interpolation)',
				result: {
					id: 'predictedY',
					label: 'y pour x = 2',
					value: 13 / 3,
					text: '4,333',
					exact: false,
					fraction: '13/3'
				}
			}
		]);
		// Le texte, lui, n'a pas changé
		expect(result.output).toContain('Pour x = 8 : y ≈ 19,333 (extrapolation)');
	});

	it('une prévision de x pour un y, écrite comme tapée (virgule)', () => {
		const result = registry('.ajustement 1 ; 2 ; 3 : 2 ; 4 ; 6 ; y = 5.5');
		const [only] = result.predictions ?? [];

		expect(only).toMatchObject({ axis: 'y', given: '5,5', interpolation: true });
		expect(only.result).toEqual({
			id: 'predictedX',
			label: 'x pour y = 5,5',
			value: 2.75,
			text: '2,75',
			exact: true,
			fraction: '11/4'
		});
	});

	it('pente nulle : la phrase seule, sans valeur', () => {
		const result = registry('.ajustement 1 ; 2 ; 3 : 5 ; 5 ; 5 ; y = 5 ; y = 7');

		expect(result.predictions).toEqual([
			{
				axis: 'y',
				given: '5',
				interpolation: null,
				sentence: 'Pour y = 5 : tout x convient (pente nulle)',
				result: null
			},
			{
				axis: 'y',
				given: '7',
				interpolation: null,
				sentence: expect.stringContaining('Pour y = 7 :'),
				result: null
			}
		]);
	});

	it('sans prévision demandée : pas de champ', () => {
		expect(registry('.ajustement 1 ; 2 ; 3 : 2 ; 4 ; 7').predictions).toBeUndefined();
	});

	it('avec un changement de variable : prévision en décimaux, sur la relation retrouvée', () => {
		const result = registry('.ajustement 1 ; 2 ; 3 : 2 ; 4 ; 7 ; z = ln(y) ; x = 4');
		const [only] = result.predictions ?? [];

		expect(only).toMatchObject({ axis: 'x', given: '4', interpolation: false });
		expect(only.result).toMatchObject({ id: 'predictedY', label: 'y pour x = 4', exact: false });
		expect(only.result?.fraction).toBeUndefined();
		expect(only.sentence).toBe(
			result.output
				.split('\n')
				.find((line) => line.includes('Pour x = 4'))
				?.trim()
		);
	});

	it('avec un changement de variable, les noms disent la droite en z ou en t', () => {
		const inZ = registry('.ajustement 1 ; 2 ; 3 : 2 ; 4 ; 7 ; z = ln(y)');
		expect(inZ.quantities?.map((quantity) => quantity.label)).toEqual([
			'Coefficient directeur a de z = ax + b',
			'Ordonnée à l’origine b de z = ax + b',
			'Abscisse du point moyen G du nuage (x ; z)',
			'Ordonnée du point moyen G du nuage (x ; z)',
			'Coefficient de corrélation r du nuage (x ; z)'
		]);

		const inT = registry('.ajustement 1 ; 2 ; 3 : 2 ; 4 ; 7 ; t = ln(x)');
		expect(inT.quantities?.[0].label).toBe('Coefficient directeur a de y = at + b');
		expect(inT.quantities?.[2].label).toBe('Abscisse du point moyen G du nuage (t ; y)');
	});
});
