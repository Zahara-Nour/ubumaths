/**
 * Valeurs et fonctions sur une ligne de calcul (registre-reference, étape C, PR C3).
 *
 * Le registre remplace lui-même, à partir du contexte de calcul, ce que l'Atelier
 * remplaçait à la main avant de l'appeler : `f'(2)`, l'appel d'une fonction à
 * paramètre (`f(2)` → `2a`), et — tranché par David le 2026-12-02 — l'appel à
 * lettre libre (`f(x+1)` → `(x+1)^2`), la valeur ou la suite en attente d'une
 * valeur (`a + 1` → `b + 2`). L'Atelier et `pnpm math` répondent pareil.
 */

import { describe, it, expect } from 'vitest';
import { readFileSync } from 'node:fs';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput, type CalcResult } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import { calculationContextOf } from '../engine';
import { createSession, runLine } from '#lib/math-terminal/session.ts';

function atelier(setup: readonly string[] = []): CalcSession {
	const s: CalcSession = { atelier: new Atelier(), engine: new WebReplEngine() };
	for (const line of setup) runInput(s, line);
	return s;
}

/** La réponse de l'Atelier : le LaTeX d'un calcul, ou « REFUS: … ». */
function inAtelier(setup: readonly string[], line: string): string {
	const result: CalcResult = runInput(atelier(setup), line);
	if (result.kind === 'refus') return `REFUS: ${result.message}`;
	if (result.kind !== 'calcul') throw new Error(`reçu ${result.kind}`);
	return result.latex ?? result.output;
}

/** La réponse de `pnpm math`. */
function inTerminal(setup: readonly string[], line: string): string {
	const t = createSession();
	for (const l of setup) runLine(t, l);
	return runLine(t, line).text;
}

/** Le registre seul, avec le contexte de l'Atelier : aucun remplacement de `calcul.ts`. */
function inRegistry(setup: readonly string[], line: string): string {
	const s = atelier(setup);
	const result = s.engine.executeTyped(line, calculationContextOf(s.atelier.memory));
	return result.success ? (result.answer ?? result.output) : `ÉCHEC: ${result.output}`;
}

const DEPENDS_ON_A = "Le résultat dépend de a : donne-lui une valeur (a = 2) pour l'étudier.";
const DEPENDS_ON_B = "Le résultat dépend de b : donne-lui une valeur (b = 2) pour l'étudier.";

describe('C3-N1 — objets prêts : inchangé, partout', () => {
	const setup = ['a = 2', 'f(x) = x^2', 'g(x) = 2x+1'];
	it.each([
		['f(2)', '4'],
		['a+1', '3'],
		['f(a)', '4'],
		['g(f(2))', '9'],
		['f(2)a', '8']
	])('%s → %s', (line, expected) => {
		expect(inAtelier(setup, line)).toBe(expected);
		expect(inTerminal(setup, line)).toBe(expected);
		expect(inRegistry(setup, line)).toBe(expected);
	});

	it('f(1/3) → 1/9, f(2) = 4 → vrai', () => {
		expect(inAtelier(setup, 'f(1/3)')).toBe('\\dfrac{1}{9}');
		expect(inTerminal(setup, 'f(1/3)')).toBe('1/9');
		expect(inAtelier(setup, 'f(2) = 4')).toContain('vrai');
		expect(inTerminal(setup, 'f(2) = 4')).toBe('true');
	});
});

describe('C3-N2 — dérivées : le registre les lit dans le contexte', () => {
	const setup = ['a = 2', 'f(x) = x^2', 'g(t) = t^2 + 1'];
	it.each([
		["f'(2)", '4'],
		["f'(a)", '4'],
		["f''(2)", '2'],
		["g'(2)", '4'],
		["f'(2)+1", '5']
	])('%s → %s', (line, expected) => {
		expect(inAtelier(setup, line)).toBe(expected);
		expect(inTerminal(setup, line)).toBe(expected);
		expect(inRegistry(setup, line)).toBe(expected);
	});

	it("f' et f'(x) → 2x", () => {
		expect(inAtelier(setup, "f'")).toBe('2 x');
		expect(inAtelier(setup, "f'(x)")).toBe('2 x');
		expect(inTerminal(setup, "f'")).toContain('2x');
		expect(inTerminal(setup, "f'(x)")).toContain('2x');
		expect(inRegistry(setup, "f'(x)")).toBe('2 x');
	});

	it("l'apostrophe typographique se lit de même", () => {
		expect(inAtelier(setup, 'f’(2)')).toBe('4');
	});

	it("f'(x) d'une fonction qui cite une valeur posée : la valeur, pas la lettre", () => {
		expect(inAtelier(['a = 2', 'f(x) = a x^2'], "f'(x)")).toBe('4 x');
		expect(inAtelier(['a = 2', 'f(x) = a x^2'], "f'(3)")).toBe('12');
	});
});

describe('C3-N3 — fonction à paramètre : la lettre reste', () => {
	const setup = ['f(x) = a x', 'h(x) = a/x', 'g(x) = x^2'];
	it.each([
		['f(2)', '2 a', '2a'],
		['f(2)+1', '2 a + 1', '2a+1'],
		["f'(2)", 'a', 'a'],
		['g(f(2))', '4 a^2', '4a^2'],
		['f(g(2))', '4 a', '4a'],
		['f(2) - 2a', '0', '0'],
		['f', 'a x', 'ax'],
		['f(x)', 'a x', 'ax'],
		['f(f(x))', 'a^2 x', 'a^2x']
	])('%s → %s', (line, latex, text) => {
		expect(inAtelier(setup, line)).toBe(latex);
		expect(inRegistry(setup, line)).toBe(latex);
		expect(inTerminal(setup, line).replace(/\s*\(variables: .*\)$/, '')).toBe(text);
	});

	it('h(2) → a/2', () => {
		expect(inAtelier(setup, 'h(2)')).toBe('\\dfrac{a}{2}');
		expect(inRegistry(setup, 'h(2)')).toBe('\\dfrac{a}{2}');
	});
});

describe('C3-N4 — V165 : une fonction qui cite une valeur posée', () => {
	it('f(3) → 6 partout', () => {
		const setup = ['a = 2', 'f(x) = a x'];
		expect(inAtelier(setup, 'f(3)')).toBe('6');
		expect(inTerminal(setup, 'f(3)')).toBe('6');
		expect(inRegistry(setup, 'f(3)')).toBe('6');
	});
});

describe('C3-N5 — f tapée seule : sa formule', () => {
	it('x^2, dans l’Atelier comme dans pnpm math', () => {
		expect(inAtelier(['f(x) = x^2'], 'f')).toBe('x^2');
		expect(inTerminal(['f(x) = x^2'], 'f')).toMatch(/^x\^2/);
		expect(inTerminal(['f(x) = x^2'], 'f')).not.toContain('Fonction');
	});
});

describe('C3-L1, L2 — division par zéro, deux paramètres', () => {
	it('h(0) avec h(x) = a/x → Division par zéro, partout', () => {
		const setup = ['h(x) = a/x'];
		expect(inAtelier(setup, 'h(0)')).toBe('Erreur de calcul : Division par zéro');
		expect(inTerminal(setup, 'h(0)')).toBe('Erreur de calcul : Division par zéro');
	});

	it('f(x) = a x + b, a = 2 : f(3) → b + 6', () => {
		const setup = ['f(x) = a x + b', 'a = 2'];
		expect(inAtelier(setup, 'f(3)')).toBe('b + 6');
		expect(inRegistry(setup, 'f(3)')).toBe('b + 6');
	});
});

describe('Q-C3-1 — un appel à lettre libre répond la formule', () => {
	const setup = ['f(x) = x^2', 'g(x) = f(x) + 1', 'u(n) = 2n+1'];
	it.each([
		['f(x)', 'x^2'],
		['f(x+1)', '\\left( x + 1 \\right)^2'],
		['f(2x)', '4 x^2'],
		['f(t)', 't^2'],
		['g(x)', 'x^2 + 1'],
		['f(2) + x', '4 + x'],
		['f(x) - x^2', '0'],
		['u(n)', '2 n + 1'],
		["f'(x) + f(x)", '2 x + x^2']
	])('%s → %s', (line, expected) => {
		expect(inAtelier(setup, line)).toBe(expected);
		expect(inRegistry(setup, line)).toBe(expected);
	});

	it('pnpm math de même', () => {
		expect(inTerminal(setup, 'f(x+1)')).toMatch(/^\(x\+1\)\^2/);
		expect(inTerminal(setup, 'f(x)')).toMatch(/^x\^2/);
	});

	it('une comparaison à lettre libre montre la formule', () => {
		expect(inAtelier(setup, 'f(x) > 4')).toBe('x^2 > 4');
	});
});

describe('Q-C3-2 — valeur ou suite en attente d’une valeur : la lettre attendue', () => {
	it.each([
		[['a = b + 1'], 'a', 'b + 1', 'b+1'],
		[['a = b + 1'], 'a + 1', 'b + 2', 'b+2'],
		[['a = b + 1'], '2a', '2 \\left( b + 1 \\right)', '2(b+1)'],
		[['a = b + 1', 'c = a + 2'], 'c', 'b + 3', 'b+3'],
		[['a = b + 1', 'c = a + 2', 'g(x) = c x'], 'g(2)', '2 \\left( b + 3 \\right)', '2(b+3)'],
		[['u(n) = a n'], 'u(3)', '3 a', '3a'],
		[['u(n) = a n'], 'u(3) + 1', '3 a + 1', '3a+1']
	])('%j : %s → %s', (setup, line, expected, written) => {
		expect(inAtelier(setup, line)).toBe(expected);
		expect(inRegistry(setup, line)).toBe(expected);
		// La VALEUR rendue par pnpm math, pas seulement l'absence de « En attente » (revue)
		expect(inTerminal(setup, line).split('  (variables')[0]).toBe(written);
	});

	it('égalité ou comparaison : « Le résultat dépend de … », partout', () => {
		expect(inAtelier(['a = b + 1'], 'a + 1 = 3')).toBe(`REFUS: ${DEPENDS_ON_B}`);
		expect(inAtelier(['a = b + 1'], 'a > 3')).toBe(`REFUS: ${DEPENDS_ON_B}`);
		expect(inTerminal(['a = b + 1'], 'a + 1 = 3')).toBe(DEPENDS_ON_B);
		expect(inAtelier(['u(n) = a n'], 'u(3) = 6')).toBe(`REFUS: ${DEPENDS_ON_A}`);
		expect(inTerminal(['u(n) = a n'], 'u(3) = 6')).toBe(DEPENDS_ON_A);
	});
});

describe('C3-E1, E2 — refus', () => {
	it('f(2) = 4, f(2) > 1 avec f à paramètre : dépend de a, partout', () => {
		const setup = ['f(x) = a x'];
		for (const line of ['f(2) = 4', 'f(2) > 1', "f'(2) = 4"]) {
			expect(inAtelier(setup, line)).toBe(`REFUS: ${DEPENDS_ON_A}`);
			expect(inTerminal(setup, line)).toBe(DEPENDS_ON_A);
			expect(inRegistry(setup, line)).toBe(`ÉCHEC: ${DEPENDS_ON_A}`);
		}
	});

	it("h'(2) sans h : la phrase de l'Atelier, partout", () => {
		const message = "« h » n'existe pas : sa dérivée non plus.";
		expect(inAtelier([], "h'(2)")).toBe(`REFUS: ${message}`);
		expect(inTerminal([], "h'(2)")).toBe(message);
	});
});

describe('revue de la sonde — ce que le remplacement ne doit pas casser', () => {
	it("f'(x) d'une fonction rationnelle : la dérivée, sans note « on peut écrire »", () => {
		const s = atelier(['f(x) = 1/(x-2)']);
		const result = runInput(s, "f'(x)");
		expect(result).toMatchObject({
			kind: 'calcul',
			latex: '-\\dfrac{1}{\\left( x - 2 \\right)^2}'
		});
		expect('note' in result ? result.note : undefined).toBeUndefined();
	});

	it('f(2) + x quand f(2) n’existe pas : Division par zéro', () => {
		expect(inAtelier(['f(x) = 1/(x-2)'], 'f(2) + x')).toBe('Erreur de calcul : Division par zéro');
	});

	it('f(2)! à paramètre : la factorielle de la valeur', () => {
		expect(inAtelier(['f(x) = a x + 1'], 'f(2)!')).toBe('\\left( 2 a + 1 \\right)!');
	});

	it("la dérivée de |x| : un refus en français, plus d'exception", () => {
		expect(inAtelier(['f(x) = |x|'], "f'")).toBe('REFUS: La dérivée de « f » ne se calcule pas.');
		// V204 (David, 2026-12-07) : en un point, |x| = x ou −x près de lui ; en 0, la raison
		expect(inAtelier(['f(x) = 3|x|'], "f'(-2)")).toBe('-3');
		expect(inAtelier(['f(x) = |x|'], "f'(0)")).toBe(
			"REFUS: La valeur absolue n'est pas dérivable en 0 : |u| y vaut u d'un côté, −u de l'autre."
		);
	});

	it("u'(2) d'une suite : un refus (répondait 0)", () => {
		const message = "« u » est une suite : elle n'a pas de dérivée.";
		expect(inAtelier(['u(n) = 2n+1'], "u'(2)")).toBe(`REFUS: ${message}`);
		expect(inTerminal(['u(n) = 2n+1'], "u'(2)")).toBe(message);
	});

	it("g = f' : g'(x) est la dérivée seconde (répondait 0)", () => {
		expect(inAtelier(['f(x) = x^3', "g = f'"], "g'(x)")).toBe('6 x');
		expect(inAtelier(['f(x) = x^3', "g = f'"], 'g(x)')).toBe('3 x^2');
	});

	it('une fonction par morceaux prête : ses appels restent écrits (PR C6)', () => {
		const setup = ['f(x) = x pour x < 2 ; x^2 pour x >= 2'];
		expect(inAtelier(setup, 'f(x)')).toBe('f\\left( x \\right)');
		expect(inAtelier(setup, 'f(3)')).toBe('9');
	});

	it('une récurrence et un point ne sont pas touchés', () => {
		expect(inAtelier(['u(n+1) = 2u(n)', 'u(0) = 3'], 'u(3)')).toBe('24');
		expect(inAtelier(['A = (1;2)', 'B = (4;6)', 'g(x) = x^2'], 'g(x) + AB')).toBe('x^2 + 5');
	});
});

describe('revue Opus de C3 — durée, termes indicés, nom de fonction dans un calcul', () => {
	it('f(2^{30000000}) + x avec f(x) = 1/x : pas de calcul qui fige (répondait en 18 s)', () => {
		const s = atelier(['f(x) = 1/x']);
		const context = calculationContextOf(s.atelier.memory);
		const start = performance.now();
		s.engine.executeTyped('f(2^{30000000}) + x', context);
		expect(performance.now() - start).toBeLessThan(2000);
	});

	it('h(2^{30000000}) avec h(x) = a/x en attente : pas de calcul qui fige', () => {
		const s = atelier(['h(x) = a/x']);
		const context = calculationContextOf(s.atelier.memory);
		const start = performance.now();
		s.engine.executeTyped('h(2^{30000000}) + 1', context);
		expect(performance.now() - start).toBeLessThan(2000);
	});

	it('u_3 d’une suite en attente : la lettre attendue, comme u(3)', () => {
		const setup = ['u(n) = a n'];
		expect(inRegistry(setup, 'u_3')).toBe('3 a');
		expect(inTerminal(setup, 'u_3')).toBe(inTerminal(setup, 'u(3)'));
		expect(inTerminal(setup, 'u_3')).toMatch(/^3a\b/);
		expect(inTerminal(setup, '2u_3')).toBe(inTerminal(setup, '2u(3)'));
		expect(inAtelier(setup, 'u_3')).toBe('3 a');
	});

	it('u_3 + 1 = 4 d’une suite en attente : dépend de a (répondait false)', () => {
		const setup = ['u(n) = a n'];
		expect(inTerminal(setup, 'u_3 + 1 = 4')).toBe(DEPENDS_ON_A);
		expect(inRegistry(setup, 'u_3 + 1 = 4')).toBe(`ÉCHEC: ${DEPENDS_ON_A}`);
		expect(inAtelier(setup, 'u_3 + 1 = 4')).toBe(`REFUS: ${DEPENDS_ON_A}`);
	});

	it('u_3 + x d’une suite prête : le terme, comme u(3) + x (Q-C3-1)', () => {
		const setup = ['u(n) = 2n+1', 'f(x) = x^2'];
		expect(inRegistry(setup, 'u_3 + x')).toBe('7 + x');
		expect(inRegistry(setup, 'u_3 + x')).toBe(inRegistry(setup, 'u(3) + x'));
		expect(inTerminal(setup, 'u_3 + x')).toBe(inTerminal(setup, 'u(3) + x'));
		expect(inTerminal(setup, 'f(u_3) + x')).toBe(inTerminal(setup, 'f(u(3)) + x'));
		expect(inTerminal(setup, 'f(u_3) + x')).toContain('49');
	});

	it('u_3 quand un objet u_3 existe (alors u ne peut pas être une suite) : pas un terme', () => {
		expect(inRegistry(['u_3 = 10'], 'u_3 + x')).toBe('u_3 + x');
		expect(inRegistry(['u_3 = 10'], 'u_3 + 1')).toBe('11');
	});

	it('2f, f + 1 avec f en attente : pnpm math répond comme l’Atelier (PR C4)', () => {
		const setup = ['f(x) = a x'];
		// L'Atelier lit ici f comme une lettre (`2 f`) ; `pnpm math` n'a plus de refus à lui
		expect(inTerminal(setup, '2f')).toMatch(/^2f/);
		expect(inAtelier(setup, '2f')).toBe('2 f');
		expect(inTerminal(setup, 'f + 1')).toMatch(/^f\+1/);
		// … et ce qui répond déjà continue de répondre
		expect(inTerminal(setup, 'f')).not.toContain('En attente');
		expect(inTerminal(setup, "f'(2)")).toMatch(/^a\b/);
		expect(inTerminal(setup, 'f(2)')).toMatch(/^2a\b/);
	});
});

describe('garde — le remplacement ne vit plus dans calcul.ts', () => {
	const source = readFileSync(new URL('../../conduite/line.ts', import.meta.url), 'utf8');
	it('plus de parameterizedLine', () => {
		expect(source).not.toMatch(/parameterizedLine/);
	});
	it("plus d'expandInput sur la ligne de calcul", () => {
		expect(source).not.toMatch(/expandInput\(session\.atelier\.memory, line\.text\)/);
		expect(source.match(/expandInput\(/g)?.length ?? 0).toBeLessThanOrEqual(1);
	});
});
