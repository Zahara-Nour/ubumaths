/**
 * `.simplifier` sur une suite : les lignes que fabrique la session ont des
 * étapes (chantier fusion-moteurs, § 3.7 du journal, comportements validés
 * par David le 2026-12-13). Avant : zéro étape, le repli répondait seul ; la
 * PR qui écrira « telle quelle » une expression sans étape en aurait fait un
 * recul. Les mêmes formes tapées directement, parenthèses écrites, aussi.
 *
 * ⚠️ La substitution de session ne pose pas de nœud de parenthèse :
 * `u_{n+1}` avec u(n) = 3n − 5 est `3·(n+1) − 5`, la somme nue dans le produit
 * (`withImpliedParentheses`, `keep-domain.ts`). Les étapes sur cet arbre sont
 * vérifiées dans `pedagogical-simplify/__tests__/etapes-suites.test.ts` :
 * l'Atelier ne les montre pas encore sur une ligne de session — ses étapes
 * relisent le texte tapé (`simplifySteps(argument)`), où `u_{n+1}` n'est pas
 * remplacé (`contextExpression` ne remplace que les rangs en chiffres). Ici,
 * la ligne de session : la réponse, celle du registre.
 */

import { describe, expect, it } from 'vitest';
import type { RenderedStep } from '#lib/mathAST/common/step-renderer-base.ts';
import { consoleSession } from '#lib/mathAST/cli/web/__tests__/console-session.ts';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { Atelier } from '../atelier.svelte';
import { resolveCommand } from '../commands';

// =============================================================================
// Décor
// =============================================================================

interface Simplified {
	readonly latex: string | undefined;
	readonly steps: readonly RenderedStep[];
}

/** `.simplifier` dans l'Atelier, après les lignes de mise en place. */
function simplifier(expression: string, setup: readonly string[] = []): Simplified {
	const session = { atelier: new Atelier(), engine: new WebReplEngine() };
	for (const s of setup) runInput(session, s);
	const result = runInput(session, `.simplifier ${expression}`);
	if (result.kind !== 'commande') throw new Error(`ligne ${result.kind}`);
	return { latex: result.latex, steps: result.steps ?? [] };
}

/** La réponse du registre, la session définie par les mêmes lignes (`suites-registre`). */
function registre(expression: string, setup: readonly string[] = []): string | undefined {
	const session = consoleSession();
	for (const s of setup) {
		const defined = session.runTyped(resolveCommand(s));
		if (!defined.success) throw new Error(`mise en place refusée : ${s}`);
	}
	return session.runTyped(resolveCommand(`.simplifier ${expression}`)).answer;
}

const rules = (steps: readonly RenderedStep[]) => steps.map((step) => step.rule);

// =============================================================================
// Tests
// =============================================================================

describe('u_{n+1}/u_n d’une suite arithmétique : le numérateur développé', () => {
	it.each([
		['u(n) = 3n - 5', '\\dfrac{3 n - 2}{3 n - 5}'],
		['u(n) = 2n + 7', '\\dfrac{2 n + 9}{2 n + 7}']
	])('%s', (definition, answer) => {
		const { latex } = simplifier('u_{n+1}/u_n', [definition]);
		expect(latex).toBe(answer);
		expect(registre('u_{n+1}/u_n', [definition])).toBe(answer);
	});

	it.each([
		['(3(n+1)-5)/(3n-5)', '\\dfrac{3 n - 2}{3 n - 5}'],
		['(2(n+1)+7)/(2n+7)', '\\dfrac{2 n + 9}{2 n + 7}']
	])('tapé : %s', (expression, answer) => {
		const { latex, steps } = simplifier(expression);
		expect(latex).toBe(answer);
		expect(rules(steps)).toContain('expand-distribute-factor');
	});
});

describe('u_{n+1} − u_n d’une suite en 1/n : le même dénominateur', () => {
	const answer = '\\dfrac{1}{n \\left( n + 1 \\right)}';

	it.each(['u(n) = 1 - 1/n', 'u(n) = 2 - 1/n'])('%s', (definition) => {
		const { latex } = simplifier('u_{n+1}-u_n', [definition]);
		expect(latex).toBe(answer);
		expect(registre('u_{n+1}-u_n', [definition])).toBe(answer);
	});

	it.each(['1-1/(n+1)-(1-1/n)', '2-1/(n+1)-(2-1/n)'])('tapé : %s', (expression) => {
		const { latex, steps } = simplifier(expression);
		expect(latex).toBe(answer);
		expect(rules(steps)[0]).toBe('expand-remove-parentheses');
		expect(rules(steps)).toContain('same-denominator-merge');
	});
});

describe('u_{n+1} − u_n d’une suite géométrique décalée : réduit, pas factorisé', () => {
	it.each([
		['u(n) = 4 - 3 \\times 0{,}8^n', '3 \\times 0{,}8^n - 3 \\times 0{,}8^{n + 1}'],
		['u(n) = 5 + 2 \\times 0{,}9^n', '2 \\times 0{,}9^{n + 1} - 2 \\times 0{,}9^n']
	])('%s', (definition, answer) => {
		const { latex } = simplifier('u_{n+1}-u_n', [definition]);
		expect(latex).toBe(answer);
		expect(registre('u_{n+1}-u_n', [definition])).toBe(answer);
	});

	it.each([
		[
			'4-3 \\times 0{,}8^{n+1}-(4-3 \\times 0{,}8^n)',
			'3 \\times 0{,}8^n - 3 \\times 0{,}8^{n + 1}'
		],
		['5+2 \\times 0{,}9^{n+1}-(5+2 \\times 0{,}9^n)', '2 \\times 0{,}9^{n + 1} - 2 \\times 0{,}9^n']
	])('tapé : %s', (expression, answer) => {
		const { latex, steps } = simplifier(expression);
		expect(latex).toBe(answer);
		expect(steps.length).toBeGreaterThan(0);
	});
});
