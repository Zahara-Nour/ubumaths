/**
 * `.limite` : l'Atelier et le registre rendent la même chose (chantier
 * `registre-reference`, Q1, D1 et R6) — même valeur, même phrase quand il
 * n'y a pas de limite ou qu'on ne sait pas, même refus.
 *
 * Le registre rend la VALEUR seule (Q-L1, David, 2026-11-30) ; l'Atelier
 * écrit la formule autour (`\lim … = 2`), et le texte des deux lignes dit la
 * formule. Les deux appellent le même calcul (`cli/core/limit-answer.ts`).
 * Lignes : la sonde de la phase 0, au point décimal (règle R-point).
 */

import { describe, expect, it } from 'vitest';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { Atelier } from '../atelier.svelte';
import { runInput } from '../calcul';
import { resolveCommand } from '../commands';

const LINES: readonly string[] = [
	'.limite (x^2-1)/(x-1) en 1',
	'.limite (x^2-1)/(x-1) en x=1',
	'.limite sin(x)/x en 0',
	'.limite 1/x en 0',
	'.limite 1/x en 0+',
	'.limite 1/x en 0-',
	'.limite 1/x en 0^+',
	'.limite 1/x en 0 à droite',
	'.limite 1/x en 0 a gauche',
	'.limite 1/x en +∞',
	'.limite 1/x en +inf',
	'.limite 1/x en -inf',
	'.limite 1/x en inf',
	'.limite 1/x^2 en 0',
	'.limite e^x en -∞',
	'.limite e^x/x en +∞',
	'.limite ln(x) en 0',
	'.limite ln(x) en 0+',
	'.limite ln(x)/x en +∞',
	'.limite x*ln(x) en 0',
	'.limite (1+1/x)^x en +∞',
	'.limite (2x^2+1)/(x^2-3) en +∞',
	'.limite (3x+1)/(x-2) en 2',
	'.limite (3x+1)/(x-2) en 2+',
	'.limite sqrt(x) en 0',
	'.limite sqrt(x) en -1',
	'.limite sqrt(x) en 0-',
	'.limite sin(x) en +∞',
	'.limite sin(1/x) en 0',
	'.limite x^2+1 en 3',
	'.limite x^2-x en +∞',
	'.limite sqrt(x+1)-sqrt(x) en +∞',
	'.limite (e^x-1)/x en 0',
	'.limite (1-cos(x))/x^2 en 0',
	'.limite (x+1)/(x^2-1) en -1',
	'.limite tan(x) en \\pi/2',
	'.limite tan(x) en π/2-',
	'.limite tan(x) en pi/2',
	'.limite 1/(x-1/2) en 1/2+',
	'.limite t^2+1 en t=2',
	'.limite 1/t en 0+',
	'.limite a*x en 0',
	'.limite e^(a*x) en +∞',
	'.limite x^2+k*x en 0+',
	'.limite sin(k*x)/x en 0',
	'.limite x/(k*x+1) en +∞',
	'.limite 1/(x^2+k) en 0',
	'.limite tan(x+k) en 0',
	'.limite a*t en 2',
	'.limite 0.5x+1 en 2',
	'.limite 1/x en 0.5',
	'.limite 5 en 2',
	'.limite abs(x)/x en 0',
	'.limite x^x en 0+',
	'.limite',
	'.limite 1/x',
	'.limite 1/x en',
	'.limite en 0',
	'.limite 1/x en a',
	'.limite 1/x en +∞ à droite',
	'.limite 1/x en ∞+',
	'.limite foo(x) en 0',
	'.limite 1/x en y=0',
	'.limite x=2 en 0',
	'.limite x<2 en 0',
	'.limite (x+1 en 0'
];

/** La virgule décimale de l'Atelier, remise au point du registre */
function withPoint(text: string | undefined): string | undefined {
	return text?.replace(/(\d)\{,\}(\d)/g, '$1.$2').replace(/(\d),(\d)/g, '$1.$2');
}

/** Ce qu'une ligne rend, dit de la même façon pour les deux outils */
interface Rendered {
	readonly refus?: string;
	/** La valeur, en LaTeX (avec sa condition « pour k ≠ 0 ») */
	readonly reponse?: string;
	/** Le texte de la ligne : la formule, ou la phrase */
	readonly texte?: string;
}

function registre(line: string, engine = new WebReplEngine()): Rendered {
	const result = engine.execute(resolveCommand(line));
	if (!result.success) return { refus: result.error?.message ?? result.output };
	return {
		...(result.answer !== undefined && { reponse: result.answer }),
		texte: result.output
	};
}

function atelierLine(line: string, setup: readonly string[] = []) {
	const session = { atelier: new Atelier(), engine: new WebReplEngine() };
	for (const s of setup) runInput(session, s);
	return runInput(session, line);
}

function atelier(line: string): Rendered {
	const result = atelierLine(line);
	if (result.kind === 'refus') return { refus: withPoint(result.message) };
	if (result.kind !== 'commande') throw new Error(`ligne ${result.kind}`);
	const formula = result.latex?.startsWith('\\lim\\limits_') === true ? result.latex : undefined;
	return {
		...(formula !== undefined && {
			reponse: withPoint(formula.slice(formula.indexOf(' = ') + 3))
		}),
		texte: withPoint(result.output)
	};
}

describe('.limite : l’Atelier rend ce que rend le registre', () => {
	for (const line of LINES) {
		it(line || '(vide)', () => {
			expect(atelier(line)).toEqual(registre(line));
		});
	}

	it('le registre rend la valeur seule, et le texte dit la formule (Q-L1)', () => {
		expect(registre('.limite (x^2-1)/(x-1) en 1')).toEqual({
			reponse: '2',
			texte: 'lim x→1 (x^2-1)/(x-1) = 2'
		});
		expect(registre('.limite 1/x en 0+')).toEqual({
			reponse: '+\\infty',
			texte: 'lim x→0+ 1/x = +∞'
		});
		// Le côté que l'expression impose se lit dans le texte (ln x en 0 : x → 0⁺)
		expect(registre('.limite ln(x) en 0')).toEqual({
			reponse: '-\\infty',
			texte: 'lim x→0+ ln(x) = -∞'
		});
	});

	it('une phrase à la place de la réponse n’est pas un refus (L3)', () => {
		expect(registre('.limite 1/x en 0')).toEqual({
			texte: 'Pas de limite en 0 : à gauche -∞, à droite +∞.'
		});
		expect(registre('.limite e^(a*x) en +∞')).toEqual({
			texte: 'Je ne sais pas calculer cette limite : elle peut dépendre du signe de a.'
		});
	});

	it('la condition sur un paramètre suit la valeur (L4)', () => {
		expect(registre('.limite 1/(x^2+k) en 0')).toEqual({
			reponse: '\\dfrac{1}{k}\\text{,}\\quad\\text{pour }k \\neq 0',
			texte: 'lim x→0 1/(x^2+k) = 1/k, pour k ≠ 0'
		});
	});

	it('une équation ou une inéquation est refusée (Q-L2)', () => {
		expect(registre('.limite x=2 en 0')).toEqual({
			refus: 'On cherche la limite d’une expression, pas d’une équation.'
		});
		expect(registre('.limite x<2 en 0')).toEqual({
			refus: 'On cherche la limite d’une expression, pas d’une inéquation.'
		});
	});

	it('`ln x` sans parenthèses : refusé des deux côtés, l’Atelier cite la saisie (V59)', () => {
		// Le refus de l'Atelier devance celui des commandes du registre, partout
		// (`bareFunctionRefusal` contre `bareFunctionMessage`, `variable-argument.ts`)
		expect(registre('.limite ln x en 0')).toEqual({ refus: 'Écris ln(x) avec des parenthèses.' });
		expect(atelier('.limite ln x en 0')).toEqual({
			refus: '« ln x » : écris ln(x) avec des parenthèses.'
		});
	});

	it('le texte de la condition s’écrit sans « :/ » (L7)', () => {
		const result = atelierLine('.limite tan(x+k) en 0');
		expect(result).toMatchObject({
			kind: 'commande',
			output: 'lim x→0 tan(x+k) = tan(k), pour k ≠ π/2+nπ, n ∈ ℤ'
		});
	});

	it('les étapes de l’Atelier finissent sur la réponse du registre (R5)', () => {
		for (const line of [
			'.limite (x^2-1)/(x-1) en 1',
			'.limite (2x^2+1)/(x^2-3) en +∞',
			'.limite 1/x en 0+',
			'.limite ln(x)/x en +∞'
		]) {
			const result = atelierLine(line);
			if (result.kind !== 'commande' || result.steps === undefined) throw new Error(line);
			const last = result.steps[result.steps.length - 1];
			expect(last.expressionLatex, line).toContain(`= ${registre(line).reponse}`);
		}
	});
});

describe('ce qui reste à l’Atelier', () => {
	it('une fonction citée garde son nom dans la formule', () => {
		expect(atelierLine('.limite f en 0+', ['f(x) = 1/x'])).toMatchObject({
			kind: 'commande',
			output: 'lim x→0+ f(x) = +∞',
			latex: '\\lim\\limits_{x\\to 0^+} f(x) = +\\infty'
		});
	});

	it('une suite ne se cherche qu’en +∞', () => {
		expect(atelierLine('.limite u en +∞', ['u(n) = 1/n'])).toMatchObject({
			kind: 'commande',
			output: 'lim n→+∞ u_n = 0'
		});
		expect(atelierLine('.limite u en 3', ['u(n) = 1/n'])).toMatchObject({ kind: 'refus' });
	});

	it('l’ensemble choisi impose le côté', () => {
		expect(atelierLine('.limite f en 0', ['f(x) = x^2 sur [0;+∞['])).toMatchObject({
			kind: 'commande',
			output: 'lim x→0+ f(x) = 0'
		});
	});

	it('une valeur de l’Atelier se lit après « en »', () => {
		expect(atelierLine('.limite 1/x en a', ['a = 2'])).toMatchObject({
			kind: 'commande',
			output: 'lim x→2 1/x = 1/2'
		});
	});
});

describe('le registre seul', () => {
	it('une fonction de la session est lue, pas supposée continue (revue)', () => {
		const engine = new WebReplEngine();
		engine.execute('.def h(x) = 1/x');
		expect(registre('.limite h(x) en 0', engine)).toEqual({
			texte: 'Pas de limite en 0 : à gauche -∞, à droite +∞.'
		});
		expect(registre('.limite h(x) en +∞', engine).reponse).toBe('0');
	});

	it('une valeur de la session est lue', () => {
		const engine = new WebReplEngine();
		engine.execute('a := 2');
		expect(registre('.limite a*x en 1', engine).reponse).toBe('2');
	});

	it('une phrase rend l’expression lue, pas la ligne entière', () => {
		const result = new WebReplEngine().execute(resolveCommand('.limite 1/x en 0'));
		expect(result.ast).toMatchObject({ type: 'division' });
	});

	it('une commande tapée seule est refusée, même après une expression', () => {
		const engine = new WebReplEngine();
		engine.execute('1/x');
		expect(registre('.limite', engine)).toEqual({
			refus: 'Il manque l’expression : .limite 1/x en 0, par exemple.'
		});
	});
});
