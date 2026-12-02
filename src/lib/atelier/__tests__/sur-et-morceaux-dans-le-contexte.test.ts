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
import { runInput, type CalcSession } from '../calcul';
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

describe('garde — ce qui est sorti de calcul.ts', () => {
	const source = readFileSync(new URL('../calcul.ts', import.meta.url), 'utf8');
	it.each([
		'outsideIntervalRefusal',
		'citedIntervalDomain',
		'valueOutsideRefusal',
		'segmentOutsideRefusal',
		'chosenDomainAnswer',
		'composedMessage'
	])('%s', (name) => {
		expect(source).not.toContain(name);
	});
});
