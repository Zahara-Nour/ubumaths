/**
 * « sur » et fonctions par morceaux (registre-reference, étape C, PR C6a).
 *
 * Le registre fait lui-même, d'après le contexte de calcul, ce que l'Atelier
 * faisait à la main : le refus d'une image hors de l'ensemble d'une fonction,
 * l'étude sur cet ensemble (`.résoudre`, `.variations`), les refus de
 * `.intégrer`, `.évaluer`, `.limite`, la phrase de `.domaine f`, les refus et la
 * résolution des fonctions par morceaux. Tranché par David le 2026-12-02 :
 * `.évaluer g en x=3` d'une fonction par morceaux répond 9 (Q-C6-1) ; `.domaine
 * f(x+1)` tient compte de l'ensemble choisi (Q-C6-2) ; `f(x) = x^2 si x > 0` est
 * refusé d'une phrase (Q-C6-3).
 */

import { describe, it, expect } from 'vitest';
import { readFileSync } from 'node:fs';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import { calculationContextOf } from '../engine';
import { resolveCommand } from '../commands';

function atelier(setup: readonly string[] = []): CalcSession {
	const s: CalcSession = { atelier: new Atelier(), engine: new WebReplEngine() };
	for (const step of setup) runInput(s, step);
	return s;
}

/** La réponse de l'Atelier : le texte d'un calcul ou d'une commande, ou « REFUS: … ». */
function inAtelier(setup: readonly string[], line: string): string {
	const result = runInput(atelier(setup), line);
	if (result.kind === 'refus') return `REFUS: ${result.message}`;
	if (result.kind !== 'commande' && result.kind !== 'calcul')
		throw new Error(`reçu ${result.kind}`);
	return result.output;
}

/** Le registre seul, avec le contexte de l'Atelier : aucun remplacement de `calcul.ts`. */
function inRegistry(setup: readonly string[], line: string): string {
	const s = atelier(setup);
	const result = s.engine.executeTyped(
		resolveCommand(line),
		calculationContextOf(s.atelier.memory)
	);
	return result.success ? result.output : `REFUS: ${result.error?.message ?? result.output}`;
}

/** La réponse brute du registre (`answer`, en LaTeX), avec le contexte de l'Atelier. */
function registryAnswer(setup: readonly string[], line: string): string {
	const s = atelier(setup);
	const result = s.engine.executeTyped(
		resolveCommand(line),
		calculationContextOf(s.atelier.memory)
	);
	return result.success
		? (result.answer ?? result.output)
		: `REFUS: ${result.error?.message ?? result.output}`;
}

const SUR: readonly string[] = [
	'a = 2',
	'f(x) = x^2 sur [0;+∞[',
	'h(x) = 1/x sur ]0;+∞[',
	'p(x) = 2x+3'
];
const INHERITED: readonly string[] = ['f(x) = sqrt(x) sur [1;+∞[', 'k(x) = f(x-2) + 1'];
const PARAMETER: readonly string[] = ['a = 2', 'f(x) = x^2 sur [a;+∞[', 'g(t) = t^2 sur [0;5]'];
const OUTSIDE = (written: string, name = 'f', set = '[0 ; +∞[') =>
	`REFUS: ${written} n'est pas dans l'ensemble de définition de ${name}, ${set}.`;

describe('C6-N1 — les images dans l’ensemble, Atelier et registre avec contexte', () => {
	it.each([
		['f(2)', '4'],
		['f(0)', '0'],
		['f(a)', '4'],
		['f(2) + 1', '5'],
		['h(1/2)', '2'],
		['f(p(1))', '25'],
		["f'(2)", '4'],
		['f(2) = 4', 'true']
	])('%s → %s', (line, answer) => {
		expect(inAtelier(SUR, line)).toBe(answer);
		expect(inRegistry(SUR, line)).toBe(answer);
	});
});

describe('C6-E1 — une image hors de l’ensemble, sur une ligne de calcul', () => {
	it.each([
		['f(-1)', OUTSIDE('-1')],
		['f(-a)', OUTSIDE('-a')],
		['f(-1) + f(2)', OUTSIDE('-1')],
		['p(f(-1))', OUTSIDE('-1')],
		['f(-1) = 1', OUTSIDE('-1')],
		['f(-1) > 0', OUTSIDE('-1')],
		["f'(-1)", OUTSIDE('-1', 'f′')],
		['h(0)', OUTSIDE('0', 'h', ']0 ; +∞[')],
		['f(-2,5)', OUTSIDE('-2,5')]
	])('%s', (line, refusal) => {
		expect(inAtelier(SUR, line)).toBe(refusal);
		expect(inRegistry(SUR, line)).toBe(refusal);
	});
	it('un ensemble hérité, une borne qui suit une valeur, une autre lettre', () => {
		expect(inRegistry(INHERITED, 'k(2)')).toBe(OUTSIDE('2', 'k', '[3 ; +∞['));
		expect(inAtelier(INHERITED, 'k(2)')).toBe(OUTSIDE('2', 'k', '[3 ; +∞['));
		expect(inRegistry(INHERITED, 'k(3)')).toBe('2');
		expect(inRegistry(PARAMETER, 'f(1)')).toBe(OUTSIDE('1', 'f', '[2 ; +∞['));
		expect(inRegistry(PARAMETER, 'f(3)')).toBe('9');
		expect(inRegistry(PARAMETER, 'g(6)')).toBe(OUTSIDE('6', 'g', '[0 ; 5]'));
	});
	it('f_3 : f(3), jugé dans l’ensemble de f', () => {
		const set = ['f(x) = x^2 sur [0;2]'];
		expect(inAtelier(set, 'f_3')).toBe(OUTSIDE('3', 'f', '[0 ; 2]'));
		expect(inRegistry(set, 'f_3')).toBe(OUTSIDE('3', 'f', '[0 ; 2]'));
		expect(inRegistry(set, 'f_1')).toBe('1');
	});
	it('C6-L2 — la borne suit la valeur', () => {
		const s = atelier(PARAMETER);
		expect(runInput(s, 'f(1)').kind).toBe('refus');
		runInput(s, 'a = 0');
		const after = s.engine.executeTyped('f(1)', calculationContextOf(s.atelier.memory));
		expect(after.output).toBe('1');
	});
});

describe('C6-N2 — les commandes étudient sur l’ensemble', () => {
	it.each([
		['.résoudre f(x) = 4', 'S = \\left\\{ 2 \\right\\}'],
		['.résoudre f(x) = p(x)', 'S = \\left\\{ 3 \\right\\}'],
		['.résoudre h(x) = 2', 'S = \\left\\{ \\dfrac{1}{2} \\right\\}']
	])('%s → %s', (line, answer) => {
		expect(registryAnswer(SUR, line)).toBe(answer);
	});
	it.each([
		['.résoudre f(x) > 1', 'S = ]1 ; +∞['],
		['.résoudre h(x) < 1', 'S = ]1 ; +∞['],
		['.résoudre f(x) = 4 dans [-5;1]', 'Pas de solution dans cet intervalle'],
		['.résoudre f(x) < 0', 'Pas de solution dans cet intervalle']
	])('%s → %s, partout', (line, answer) => {
		expect(inAtelier(SUR, line)).toBe(answer);
		expect(inRegistry(SUR, line)).toBe(answer);
	});
	it('.résoudre … dans un intervalle hors de l’ensemble', () => {
		const refusal =
			"REFUS: Aucun nombre de [-5;-1] n'est dans l'ensemble de définition de f, [0 ; +∞[.";
		expect(inAtelier(SUR, '.résoudre f(x) = 4 dans [-5;-1]')).toBe(refusal);
		expect(inRegistry(SUR, '.résoudre f(x) = 4 dans [-5;-1]')).toBe(refusal);
	});
	it('.variations sur l’ensemble, croisé avec « dans »', () => {
		expect(inRegistry(SUR, '.variations f')).toContain('Domaine : [0 ; +∞[');
		expect(inRegistry(SUR, '.variations f')).toBe(inAtelier(SUR, '.variations f'));
		expect(inRegistry(SUR, '.variations f dans [-2;2]')).toContain('Domaine : [0 ; 2]');
		expect(inRegistry(SUR, '.variations h')).toContain('Domaine : ]0 ; +∞[');
		expect(inRegistry(SUR, '.variations f(x) + h(x)')).toContain('Domaine : ]0 ; +∞[');
	});
	it('un ensemble hérité, une borne qui suit une valeur, la lettre t', () => {
		expect(inRegistry(INHERITED, '.variations k')).toContain('Domaine : [3 ; +∞[');
		expect(registryAnswer(INHERITED, '.résoudre k(x) = 3')).toBe('S = \\left\\{ 6 \\right\\}');
		expect(registryAnswer(INHERITED, '.résoudre f(2x) = 2')).toBe('S = \\left\\{ 2 \\right\\}');
		expect(inRegistry(PARAMETER, '.résoudre f(x) = 1')).toBe(
			inAtelier(PARAMETER, '.résoudre f(x) = 1')
		);
		expect(inRegistry(PARAMETER, '.variations g')).toContain('Domaine : [0 ; 5]');
		expect(registryAnswer(PARAMETER, '.résoudre g(t) = 4')).toBe('S = \\left\\{ 2 \\right\\}');
	});
});

describe('C6-E1 — les commandes refusent hors de l’ensemble', () => {
	it.each([
		['.intégrer f de -1 à 1', OUTSIDE('-1')],
		['.évaluer f en x=-1', OUTSIDE('-1')],
		['.évaluer f(x)+1 en x=-1', OUTSIDE('-1')]
	])('%s', (line, refusal) => {
		expect(inAtelier(SUR, line)).toBe(refusal);
		expect(inRegistry(SUR, line)).toBe(refusal);
	});
	it('dans l’ensemble, la commande répond', () => {
		expect(inRegistry(SUR, '.intégrer f de 0 à 1')).toBe(inAtelier(SUR, '.intégrer f de 0 à 1'));
		expect(inRegistry(SUR, '.évaluer f en x=2')).toContain('4');
		expect(inRegistry(PARAMETER, '.évaluer g en t=6')).toBe(OUTSIDE('6', 'g', '[0 ; 5]'));
		expect(inRegistry(PARAMETER, '.intégrer g de 0 à 6')).toBe(OUTSIDE('6', 'g', '[0 ; 5]'));
	});
	it('C6-L3 — une composée qui n’est pas affine : le refus des composées', () => {
		const set = ['f(x) = sqrt(x) sur [1;+∞['];
		const refusal = inAtelier(set, '.résoudre f(x^2) = 2');
		expect(refusal).toContain('que pour une expression de la forme ax + b');
		expect(inRegistry(set, '.résoudre f(x^2) = 2')).toBe(refusal);
		expect(inRegistry(set, '.variations f(x^2)')).toBe(inAtelier(set, '.variations f(x^2)'));
	});
});

describe('C6-E1, C6-L1 — .limite et l’ensemble', () => {
	it.each([
		[
			'.limite f en -inf',
			"REFUS: f n'est pas définie au voisinage de -inf : son ensemble de définition est [0 ; +∞[."
		],
		['.limite f en -3', OUTSIDE('-3')],
		[
			'.limite h en 0 à gauche',
			"REFUS: h n'est pas définie à gauche de 0 : son ensemble de définition est ]0 ; +∞[."
		],
		['.limite f(x) + 1 en -3', OUTSIDE('-3')]
	])('%s', (line, refusal) => {
		expect(inAtelier(SUR, line)).toBe(refusal);
		expect(inRegistry(SUR, line)).toBe(refusal);
	});
	it('un bord se prend du côté intérieur', () => {
		expect(inAtelier(SUR, '.limite h en 0')).toBe('lim x→0+ h(x) = +∞');
		expect(inRegistry(SUR, '.limite h en 0')).toContain('= +∞');
		expect(inRegistry(SUR, '.limite h en 0')).toContain('0+');
		expect(inRegistry(SUR, '.limite f en 0')).toContain('= 0');
		expect(inRegistry(SUR, '.limite f en +inf')).toContain('= +∞');
		expect(inRegistry(SUR, '.limite p en -inf')).toContain('= -∞');
	});
});

describe('C6-N3 — .domaine', () => {
	it('la phrase de l’ensemble choisi, hérité', () => {
		const chosen =
			'f est définie sur [0 ; +∞[ (ensemble choisi) ; sans ce choix, elle le serait sur ℝ.';
		expect(inAtelier(SUR, '.domaine f')).toBe(chosen);
		expect(inRegistry(SUR, '.domaine f')).toBe(chosen);
		const inherited =
			'k est définie sur [3 ; +∞[ (ensemble hérité : x−2 doit être dans [1 ; +∞[) ; sans cet héritage, elle le serait sur [2 ; +∞[.';
		expect(inAtelier(INHERITED, '.domaine k')).toBe(inherited);
		expect(inRegistry(INHERITED, '.domaine k')).toBe(inherited);
	});
	it('Q-C6-2 — une expression qui cite f : son ensemble choisi compte', () => {
		const set = ['f(x) = x^2 sur [0;+∞[', 'h(x) = 1/x sur ]0;+∞['];
		expect(inAtelier(set, '.domaine f(x+1)')).toBe('D = [-1 ; +∞[');
		expect(inAtelier(set, '.domaine f(x) + h(x)')).toBe('D = ]0 ; +∞[');
		expect(inAtelier(set, '.domaine 2f(x)')).toBe('D = [0 ; +∞[');
		expect(registryAnswer(set, '.domaine f(x+1)')).toBe('D = [-1 ; +\\infty[');
	});
});

const PIECES: readonly string[] = [
	'a = 2',
	'g(x) = x pour x < 2 ; x^2 sinon',
	'p(x) = 2x+3',
	'q(x) = 1 pour x < 0 ; 2 pour x > 1'
];
const NOT_STUDIED = (what: string, name = 'g') =>
	`REFUS: ${name} est définie par morceaux : ${what} ne l'étudie pas encore. Calcule ses images, par exemple ${name}(3), ou son ensemble avec .domaine ${name}.`;

describe('C6-N1 — les images d’une fonction par morceaux', () => {
	it.each([
		['g(1)', '1'],
		['g(3)', '9'],
		['g(2)', '4'],
		['g(a)', '4'],
		['g(1) + g(3)', '10'],
		['g(p(1))', '25'],
		['q(-1)', '1'],
		['g(3) > 5', 'true']
	])('%s → %s', (line, answer) => {
		expect(inAtelier(PIECES, line)).toBe(answer);
		expect(inRegistry(PIECES, line)).toBe(answer);
	});
	it('dans un trou entre deux morceaux : le refus de l’ensemble', () => {
		const refusal = OUTSIDE('1/2', 'q', ']−∞ ; 0[ ∪ ]1 ; +∞[');
		expect(inAtelier(PIECES, 'q(1/2)')).toBe(refusal);
		expect(inRegistry(PIECES, 'q(1/2)')).toBe(refusal);
	});
	it('Q-C6-1 — .évaluer g en x=3 répond l’image, comme g(3)', () => {
		expect(inAtelier(PIECES, '.évaluer g en x=3')).toBe('g(3) = 9');
		expect(inAtelier(PIECES, '.évaluer g en x=1')).toBe('g(1) = 1');
		expect(inRegistry(PIECES, '.évaluer g en x=3')).toContain('9');
		expect(inRegistry(PIECES, '.évaluer g(x)+1 en x=3')).toContain('10');
		expect(inAtelier(PIECES, '.évaluer q en x=1/2')).toBe(
			OUTSIDE('1/2', 'q', ']−∞ ; 0[ ∪ ]1 ; +∞[')
		);
	});
});

describe('C6-E2 — une fonction par morceaux ne s’étudie pas encore', () => {
	it.each([
		["g'(1)", NOT_STUDIED('la dérivée')],
		["g'(x)", NOT_STUDIED('la dérivée')],
		['.variations g', NOT_STUDIED('.variations')],
		['.dériver g', NOT_STUDIED('.dériver')],
		['.intégrer g de 0 à 3', NOT_STUDIED('.intégrer')],
		['.résoudre g(x) = 4 dans [0;1]', NOT_STUDIED('.résoudre')],
		['.résoudre g(2x) = 4', NOT_STUDIED('.résoudre')],
		[".résoudre g'(x) = 1", NOT_STUDIED('.résoudre')]
	])('%s', (line, refusal) => {
		expect(inAtelier(PIECES, line)).toBe(refusal);
		expect(inRegistry(PIECES, line)).toBe(refusal);
	});
	it.each([
		['.limite g en 2', '.limite'],
		['.simplifier g(x)', '.simplifier'],
		['.développer g(x+1)', '.développer'],
		['.factoriser g(x)', '.factoriser'],
		['.réciproque g', '.réciproque'],
		['.latex g(x)', '.latex']
	])('%s : le mot de l’Atelier', (line, word) => {
		expect(inAtelier(PIECES, line)).toBe(NOT_STUDIED(word));
		expect(inRegistry(PIECES, line)).toContain("ne l'étudie pas encore");
	});
	it('une fonction qui cite une fonction par morceaux, deux fonctions par morceaux', () => {
		const set = [...PIECES, 'k(x) = g(x) + 1'];
		const refusal = inAtelier(set, '.variations k');
		expect(refusal).toContain('k cite une fonction définie par morceaux');
		expect(inRegistry(set, '.variations k')).toBe(refusal);
		const two = inAtelier(PIECES, '.résoudre g(x) = q(x)');
		expect(two).toContain('g et q sont définies par morceaux');
		expect(inRegistry(PIECES, '.résoudre g(x) = q(x)')).toBe(two);
	});
	it('en attente d’une valeur : ce qu’elle attend', () => {
		const set = ['g(x) = x pour x < k ; x^2 sinon'];
		const refusal = "REFUS: g attend k : définis cette valeur d'abord (par exemple k = 2).";
		expect(inAtelier(set, 'g(1)')).toBe(refusal);
		expect(inRegistry(set, 'g(1)')).toBe(refusal);
	});
});

describe('C6-N3 — .domaine d’une fonction par morceaux', () => {
	it.each([
		['.domaine g', 'g est définie sur ℝ (réunion des conditions de ses morceaux).'],
		[
			'.domaine q',
			'q est définie sur ]−∞ ; 0[ ∪ ]1 ; +∞[ (réunion des conditions de ses morceaux).'
		]
	])('%s', (line, answer) => {
		expect(inAtelier(PIECES, line)).toBe(answer);
		expect(inRegistry(PIECES, line)).toBe(answer);
	});
});

describe('C6-N4 — .résoudre, morceau par morceau', () => {
	it.each([
		['.résoudre g(x) = 4', 'S = {2}', 'S = \\left\\{ 2 \\right\\}'],
		['.résoudre g(x) = 1', 'S = {1}', 'S = \\left\\{ 1 \\right\\}'],
		['.résoudre g(x) = p(x)', 'S = {-3 ; 3}', 'S = \\left\\{ -3 \\,;\\, 3 \\right\\}'],
		['.résoudre g(x) + 1 = 5', 'S = {2}', 'S = \\left\\{ 2 \\right\\}'],
		['.résoudre 2g(x) = 8', 'S = {2}', 'S = \\left\\{ 2 \\right\\}'],
		['.résoudre g(x) = -5', 'S = {-5}', 'S = \\left\\{ -5 \\right\\}'],
		['.résoudre g(x) > 1', 'S = ]1 ; +∞[', 'S = ]1 ; +\\infty['],
		['.résoudre g(x) ≥ 1', 'S = [1 ; +∞[', 'S = [1 ; +\\infty['],
		['.résoudre q(x) = 2', 'S = ]1 ; +∞[', 'S = ]1 ; +\\infty['],
		['.résoudre q(x) = 3', 'S = ∅', 'S = \\emptyset']
	])('%s → %s', (line, text, latex) => {
		expect(inRegistry(PIECES, line)).toBe(text);
		expect(registryAnswer(PIECES, line)).toBe(latex);
		const result = runInput(atelier(PIECES), line);
		if (result.kind !== 'commande') throw new Error(`reçu ${result.kind}`);
		expect(result.output).toBe(text);
		expect(result.latex).toBe(latex);
		expect(result.steps?.length).toBeGreaterThan(1);
	});
	it('la lettre de la fonction', () => {
		const set = ['h(t) = t pour t < 0 ; t^2 sinon'];
		expect(inRegistry(set, '.résoudre h(t) = 4')).toBe('S = {2}');
		expect(inAtelier(set, '.résoudre h(t) = 4')).toBe('S = {2}');
	});
});

describe('C6-N7, C6-E4 — une ligne qui définit', () => {
	it.each([
		['f(x) = x^2 sur [0;+∞[', 'x^2', '[0;+∞['],
		['f(x) = x^2 pour x > 0', 'x^2', 'x > 0'],
		['f(x) = x^2 sur R', 'x^2', undefined],
		['f(t) = t^2 sur [0;5]', 'x^2', '[0;5]']
	])('%s', (line, definition, interval) => {
		const s = atelier();
		expect(runInput(s, line).kind).toBe('definition');
		const object = s.atelier.get('f');
		expect(object?.definition).toBe(definition);
		expect(object?.kind === 'function' ? object.interval : 'pas une fonction').toBe(interval);
	});
	it('retaper sans « sur » retire l’ensemble', () => {
		const s = atelier(['f(x) = x^2 sur [0;+∞[']);
		runInput(s, 'f(x) = x^3');
		const object = s.atelier.get('f');
		expect(object?.kind === 'function' ? object.interval : 'pas une fonction').toBeUndefined();
	});
	it.each([
		['a = 2 sur [0;1]', 'REFUS: Seule une fonction se définit sur un intervalle.'],
		['u(n) = n sur [0;5]', 'REFUS: Seule une fonction se définit sur un intervalle.'],
		['u(n+1) = 2u(n) sur [0;5]', 'REFUS: Seule une fonction se définit sur un intervalle.'],
		['f(x) = x^2 sur [1;0]', "REFUS: L'intervalle est vide."],
		['f(x) = 1/x sur [0;1]', "REFUS: 1/x n'est pas défini sur tout [0 ; 1] (pas en 0)."],
		[
			'g(x) = x pour x < 2 ; x^2 pour x > 1',
			'REFUS: Les conditions se chevauchent sur ]1 ; 2[ : chaque nombre doit appartenir à un seul morceau.'
		],
		[
			'u(n) = n pour n < 2 ; n^2 sinon',
			'REFUS: Une suite ne s’écrit pas encore par morceaux : seule une fonction.'
		]
	])('%s', (line, refusal) => {
		const result = runInput(atelier(), line);
		expect(result.kind === 'refus' ? `REFUS: ${result.message}` : result.kind).toBe(refusal);
	});
	it('b = f(-1) : hors de l’ensemble, rien n’est créé', () => {
		const s = atelier(['f(x) = x^2 sur [0;+∞[']);
		const result = runInput(s, 'b = f(-1)');
		expect(result.kind === 'refus' ? `REFUS: ${result.message}` : result.kind).toBe(OUTSIDE('-1'));
		expect(s.atelier.get('b')).toBeUndefined();
	});
	it('Q-C6-3 — « si » au lieu de « pour » : un refus d’une phrase', () => {
		const s = atelier();
		const result = runInput(s, 'f(x) = x^2 si x > 0');
		expect(result.kind === 'refus' ? result.message : result.kind).toBe(
			'Écris « pour » : f(x) = x^2 pour x > 0.'
		);
		expect(s.atelier.get('f')).toBeUndefined();
		const typed = runInput(atelier(), 'g(t) = 2t si t ≥ 1');
		expect(typed.kind === 'refus' ? typed.message : typed.kind).toBe(
			'Écris « pour » : g(t) = t^2 pour t > 0.'
		);
	});
});

describe('revue de la PR C6a', () => {
	it('une fonction par morceaux réécrite dans une autre lettre : le contexte suit', () => {
		const s = atelier(['g(t) = t pour t < 2 ; t^2 sinon', 'g(x) = x pour x < 2 ; x^2 sinon']);
		const result = runInput(s, '.évaluer g en x=3');
		expect(result.kind === 'commande' ? result.output : result.kind).toBe('g(3) = 9');
	});
	it('.évaluer : une fonction qui cite des morceaux, une fonction en attente', () => {
		const citing = ['g(x) = x pour x < 2 ; x^2 sinon', 'k(x) = g(x)+1'];
		const refusal =
			"REFUS: k cite une fonction définie par morceaux : .évaluer ne l'étudie pas encore. Calcule ses images, par exemple k(3).";
		expect(inAtelier(citing, '.évaluer k en x=3')).toBe(refusal);
		expect(inRegistry(citing, '.évaluer k en x=3')).toBe(refusal);
		const waiting = ['g(x) = x pour x < k ; x^2 sinon'];
		const awaited = "REFUS: g attend k : définis cette valeur d'abord (par exemple k = 2).";
		expect(inAtelier(waiting, '.évaluer g en x=1')).toBe(awaited);
		expect(inAtelier(waiting, '.évaluer g(x) en x=1')).toBe(awaited);
		expect(inRegistry(waiting, '.évaluer g en x=1')).toBe(awaited);
	});
	it('un point suivi de « sur » : refusé, rien n’est créé', () => {
		for (const line of ['A = (1;2) sur [0;1]', 'A = (1;2) pour x > 0']) {
			const s = atelier();
			const result = runInput(s, line);
			expect(result.kind === 'refus' ? result.message : result.kind).toBe(
				'Seule une fonction se définit sur un intervalle.'
			);
			expect(s.atelier.get('A')).toBeUndefined();
		}
	});
	it('π dans le refus s’écrit π', () => {
		const set = ['f(x) = x^2 sur [0;2]'];
		expect(inAtelier(set, 'f(π)')).toBe(OUTSIDE('π', 'f', '[0 ; 2]'));
		expect(inAtelier(set, 'f(π)')).not.toContain('pi');
	});
	it('une grandeur en argument : le refus de l’unité, pas celui de l’ensemble', () => {
		const set = ['f(x) = x^2 sur [0;2]', 'd = 3 km'];
		expect(inAtelier(set, 'f(d)')).not.toContain("n'est pas dans l'ensemble");
	});
	it('« si » : seulement dans une fonction ; s·i reste un produit dans une valeur', () => {
		const s = atelier(['s = 2', 'i = 3']);
		expect(runInput(s, 'b = si > 4').kind).not.toBe('refus');
		const sequence = runInput(atelier(), 'u(n) = n si n > 0');
		expect(sequence.kind === 'refus' ? sequence.message : '').not.toContain('Écris « pour »');
	});
});

describe('garde — ce qui est sorti de calcul.ts', () => {
	const source = readFileSync(new URL('../../conduite/line.ts', import.meta.url), 'utf8');
	it.each([
		'outsideIntervalRefusal',
		'citedIntervalDomain',
		'valueOutsideRefusal',
		'segmentOutsideRefusal',
		'chosenDomainAnswer',
		'composedMessage',
		'piecewise-refusals',
		'piecewiseCommandRefusal',
		'pendingPiecewiseRefusal',
		'piecewiseCitedIn'
	])('%s', (name) => {
		expect(source).not.toContain(name);
	});
});
