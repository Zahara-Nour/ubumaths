/**
 * `.réciproque` : l'Atelier et le registre rendent la même chose (chantier
 * `registre-reference`, Q1, D1 et R6) — même réponse, même texte, même refus.
 *
 * La réponse dit la formule ET ses deux ensembles, départ → arrivée (Q-R1,
 * David, 2026-11-30) ; pas de `f⁻¹` quand la fonction n'a pas été nommée, et
 * `f⁻¹(x) = …` quand elle l'a été. Les deux appellent le même calcul
 * (`cli/core/reciprocal-answer.ts`). Lignes : la sonde de la phase 0.
 */

import { describe, expect, it } from 'vitest';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { Atelier } from '../atelier.svelte';
import { runInput } from '../calcul';
import { resolveCommand } from '../commands';
import { reciprocalOf } from '../names';

const LINES: readonly string[] = [
	'.réciproque 2x+3',
	'.réciproque x^3',
	'.réciproque x^2',
	'.réciproque x^2 sur [0;+∞[',
	'.réciproque x^2 sur ]-∞;0]',
	'.réciproque x^2 sur [0;2]',
	'.réciproque x^2 sur [-1;2]',
	'.réciproque e^x',
	'.réciproque ln(x)',
	'.réciproque 1/x',
	'.réciproque sqrt(x)',
	'.réciproque sqrt(x+2)',
	'.réciproque (2x+1)/(x-3)',
	'.réciproque (x+1)/(x-1)',
	'.réciproque x^2+2x+1 sur [-1;+∞[',
	'.réciproque x^2-4x+1 sur [2;+∞[',
	'.réciproque e^(2x)+1',
	'.réciproque ln(x-1)',
	'.réciproque sin(x)',
	'.réciproque sin(x) sur [-π/2;π/2]',
	'.réciproque cos(x) sur [0;π]',
	'.réciproque tan(x) sur ]-π/2;π/2[',
	'.réciproque x^3+x',
	'.réciproque 5',
	'.réciproque x',
	'.réciproque -x',
	'.réciproque abs(x)',
	'.réciproque 1/x^2',
	'.réciproque 1/x^2 sur ]0;+∞[',
	'.réciproque 10^x',
	'.réciproque x^(1/3)',
	'.réciproque 0.5x+1',
	'.réciproque t^2 sur [0;+∞[',
	'.réciproque 3t-1',
	'.réciproque a*x+b',
	'.réciproque a*t+b',
	'.réciproque',
	'.réciproque sur [0;1]',
	'.réciproque sur',
	'.réciproque x^2 sur',
	'.réciproque x^2 sur [0',
	'.réciproque x^2 sur [2;0]',
	'.réciproque x^2 sur [1;1]',
	'.réciproque (x+1',
	'.réciproque x=2',
	'.réciproque x<2',
	'.réciproque y=2x+3',
	'.réciproque x^2 pour x >= 0',
	'.réciproque sqrt(x) sur [-1;1]',
	'.réciproque ln(x) sur [-1;1]',
	'.réciproque 1/x sur [-1;1]',
	'.réciproque x^2+1 sur ℝ',
	'.réciproque x^3 sur R'
];

interface Rendered {
	readonly refus?: string;
	/** La formule et ses ensembles, en LaTeX */
	readonly reponse?: string;
	/** Le texte de la ligne */
	readonly texte?: string;
}

function registre(line: string, setup: readonly string[] = []): Rendered {
	const engine = new WebReplEngine();
	for (const s of setup) engine.execute(resolveCommand(s));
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

function atelier(line: string, setup: readonly string[] = []): Rendered {
	const result = atelierLine(line, setup);
	if (result.kind === 'refus') return { refus: result.message };
	if (result.kind !== 'commande') throw new Error(`ligne ${result.kind}`);
	return { ...(result.latex !== undefined && { reponse: result.latex }), texte: result.output };
}

describe('.réciproque : l’Atelier rend ce que rend le registre', () => {
	for (const line of LINES) {
		it(line, () => {
			expect(atelier(line)).toEqual(registre(line));
		});
	}
});

describe('.réciproque : la forme de la réponse (phase 0 du 2026-11-30)', () => {
	it('dit toujours les deux ensembles, départ → arrivée (Q-R1)', () => {
		expect(registre('.réciproque 2x+3')).toEqual({
			reponse: '\\dfrac{x - 3}{2}\\text{,}\\quad \\mathbb{R} \\to \\mathbb{R}',
			texte: '(x-3)/2, ℝ → ℝ'
		});
		// Une fonction et sa réciproque n'ont pas le même domaine : ℝ∖{3}, puis ℝ∖{2}
		expect(registre('.réciproque (2x+1)/(x-3)')).toEqual({
			reponse:
				'\\dfrac{3 x + 1}{x - 2}\\text{,}\\quad \\mathbb{R} \\setminus \\left\\{ 2 \\right\\} \\to \\mathbb{R} \\setminus \\left\\{ 3 \\right\\}',
			texte: '(3x+1)/(x-2), ℝ \\ {2} → ℝ \\ {3}'
		});
		// `x²` seul ferait croire à ℝ
		expect(registre('.réciproque sqrt(x)')).toEqual({
			reponse: 'x^2\\text{,}\\quad [0 ; +\\infty[ \\to [0 ; +\\infty[',
			texte: 'x^2, [0 ; +∞[ → [0 ; +∞['
		});
		expect(registre('.réciproque x^2 sur [0;2]').texte).toBe('sqrt(x), [0 ; 4] → [0 ; 2]');
	});

	it('sans nom donné, ni f ni f⁻¹ : réponse, texte, étapes et refus', () => {
		for (const line of LINES) {
			const rendu = JSON.stringify([registre(line), atelierLine(line)]);
			expect(rendu, line).not.toMatch(/f\^\{-1\}|f⁻¹|\bf\(|\bf n'est|de f\b|\bf est\b/);
		}
		const steps = atelierLine('.réciproque 2x+3');
		expect(steps.kind === 'commande' && steps.steps?.map((s) => s.expressionLatex)).toEqual([
			'y = 2 x + 3 \\iff x = \\dfrac{y - 3}{2}',
			'\\dfrac{x - 3}{2}',
			'\\mathbb{R} \\to \\mathbb{R}'
		]);
	});

	it('le refus « pas bijective » propose la commande telle qu’elle se tape', () => {
		const message =
			"Cette fonction n'est pas bijective sur ℝ : -1 et 1 ont la même image, 1 : 1 aurait deux antécédents, et la réciproque ne saurait pas lequel choisir. Mais elle est bijective sur chacun de ces intervalles, avec une réciproque différente : sur ]-∞ ; 0] : $-\\sqrt{x}$ ; sur [0 ; +∞[ : $\\sqrt{x}$. Choisis un intervalle, par exemple .réciproque x^2 sur [0 ; +∞[.";
		expect(registre('.réciproque x^2')).toEqual({ refus: message });
		// La commande proposée répond
		expect(registre('.réciproque x^2 sur [0 ; +∞[').texte).toBe('sqrt(x), [0 ; +∞[ → [0 ; +∞[');
		// L'Atelier compose les formules du message
		const line = atelierLine('.réciproque x^2');
		expect(line).toMatchObject({ kind: 'refus', message, formulas: true });
		expect(registre('.réciproque sin(x)')).toEqual({
			refus:
				"Cette fonction n'est pas bijective sur ℝ : 0 et π ont la même image, 0 : 0 aurait plusieurs antécédents. Elle l'est sur une infinité d'intervalles, par exemple [−π/2 ; π/2]. Sa réciproque y est la fonction arcsin, que Chiphre ne sait pas encore calculer."
		});
		expect(registre('.réciproque x^3+x')).toEqual({
			refus: 'Je ne sais pas calculer la réciproque de cette fonction algébriquement.'
		});
	});

	it('une fonction nommée garde son nom : f⁻¹(x) = …, départ → arrivée', () => {
		const attendu = {
			reponse:
				'f^{-1}\\left( x \\right) = \\dfrac{x - 3}{2}\\text{,}\\quad \\mathbb{R} \\to \\mathbb{R}',
			texte: 'f⁻¹(x) = (x-3)/2, ℝ → ℝ'
		};
		expect(registre('.réciproque f', ['.def f(x) = 2x+3'])).toEqual(attendu);
		expect(registre('.réciproque f(x)', ['.def f(x) = 2x+3'])).toEqual(attendu);
		expect(atelier('.réciproque f', ['f(x) = 2x+3'])).toEqual(attendu);
		expect(atelier('.réciproque f(x)', ['f(x) = 2x+3'])).toEqual(attendu);
		expect(registre('.réciproque g', ['.def g(t) = t^2']).refus).toMatch(
			/^g n'est pas bijective sur ℝ : g\(-1\) = g\(1\) = 1.*\.réciproque g sur \[0 ; \+∞\[\.$/
		);
		expect(registre('.réciproque g sur [0;+∞[', ['.def g(t) = t^2'])).toEqual({
			reponse:
				'g^{-1}\\left( t \\right) = \\sqrt{t}\\text{,}\\quad [0 ; +\\infty[ \\to [0 ; +\\infty[',
			texte: 'g⁻¹(t) = sqrt(t), [0 ; +∞[ → [0 ; +∞['
		});
		expect(atelier('.réciproque f sur [0;+∞[', ['f(x) = x^2'])).toEqual({
			reponse:
				'f^{-1}\\left( x \\right) = \\sqrt{x}\\text{,}\\quad [0 ; +\\infty[ \\to [0 ; +\\infty[',
			texte: 'f⁻¹(x) = sqrt(x), [0 ; +∞[ → [0 ; +∞['
		});
	});

	it('une fonction citée dans une expression n’est pas « nommée »', () => {
		const attendu = {
			reponse: '\\dfrac{x}{2} - 2\\text{,}\\quad \\mathbb{R} \\to \\mathbb{R}',
			texte: 'x/2-2, ℝ → ℝ'
		};
		expect(registre('.réciproque f(x)+1', ['.def f(x) = 2x+3'])).toEqual(attendu);
		expect(atelier('.réciproque f(x)+1', ['f(x) = 2x+3'])).toEqual(attendu);
	});

	it('garde la lettre tapée, texte compris (Q-R2)', () => {
		expect(registre('.réciproque 3t-1')).toEqual({
			reponse: '\\dfrac{t + 1}{3}\\text{,}\\quad \\mathbb{R} \\to \\mathbb{R}',
			texte: '(t+1)/3, ℝ → ℝ'
		});
		expect(atelier('.réciproque 3t-1').texte).toBe('(t+1)/3, ℝ → ℝ');
	});

	it('refuse une équation et une inéquation (Q-R3)', () => {
		expect(registre('.réciproque x=2')).toEqual({
			refus: "On cherche la réciproque d'une fonction, pas d'une équation."
		});
		expect(registre('.réciproque x<2')).toEqual({
			refus: "On cherche la réciproque d'une fonction, pas d'une inéquation."
		});
	});

	it('« sur » sans intervalle : le dit, au lieu de lire s·u·r (R7)', () => {
		expect(registre('.réciproque x^2 sur')).toEqual({
			refus: "Il manque l'intervalle après « sur » : .réciproque x^2 sur [0;+∞[, par exemple."
		});
		expect(atelier('.réciproque x^2 sur')).toEqual(registre('.réciproque x^2 sur'));
	});

	it('la virgule décimale de l’Atelier vaut le point du registre', () => {
		expect(atelier('.réciproque 0,5x+1')).toEqual(registre('.réciproque 0.5x+1'));
	});

	it('les étapes de l’Atelier finissent sur la réponse du registre (R5)', () => {
		for (const [line, setup] of [
			['.réciproque sqrt(x+2)', []],
			['.réciproque x^2 sur ]-∞;0]', []],
			['.réciproque f', ['f(x) = 2x+3']]
		] as const) {
			const result = atelierLine(line, setup);
			if (result.kind !== 'commande' || result.steps === undefined) throw new Error(line);
			const [formula, sets] = (result.latex ?? '').split('\\text{,}\\quad ');
			const [, renamed, written] = result.steps.map((s) => s.expressionLatex);
			expect(renamed, line).toBe(formula);
			expect(written?.replace(/^f\^\{-1\} : /, ''), line).toBe(sets);
		}
	});
});

describe('.réciproque : ce que le registre lit de sa session', () => {
	it('les valeurs et les fonctions de la session valent leur définition', () => {
		expect(registre('.réciproque a*x+1', ['a := 2']).texte).toBe('(x-1)/2, ℝ → ℝ');
		// La variable n'est pas une valeur : `x := 3` ne fait pas de 2x+3 une constante
		expect(registre('.réciproque 2x+3', ['x := 3']).texte).toBe('(x-3)/2, ℝ → ℝ');
		expect(registre('.réciproque 2t+3', ['t := 3']).texte).toBe('(t-3)/2, ℝ → ℝ');
		expect(registre('.réciproque a*t+1', ['a := 2']).texte).toBe('(t-1)/2, ℝ → ℝ');
		expect(registre('.réciproque f', ['a := 2', '.def f(x) = a*x+1']).texte).toBe(
			'f⁻¹(x) = (x-1)/2, ℝ → ℝ'
		);
		expect(registre('.réciproque f', ['.def f(x) = a*x+1'])).toEqual({
			refus: "Le résultat dépend de a : donne-lui une valeur (a = 2) pour l'étudier."
		});
	});

	it('refuse une fonction de la session à plusieurs variables (Q-R7)', () => {
		const setup = ['.def f(x,y) = x+y'];
		const refus =
			"f a deux variables : une réciproque se cherche pour une fonction d'une seule variable.";
		expect(registre('.réciproque f', setup)).toEqual({ refus });
		expect(registre('.réciproque f(x)', setup)).toEqual({ refus });
		expect(registre('.réciproque f sur [0;1]', setup)).toEqual({ refus });
		expect(registre('.réciproque g', ['.def g(a,b,c) = a+b+c']).refus).toBe(
			"g a 3 variables : une réciproque se cherche pour une fonction d'une seule variable."
		);
		// Une seule variable laissée libre : une expression comme une autre
		expect(registre('.réciproque f(x,2)', setup).texte).toBe('x-2, ℝ → ℝ');
	});

	it('ne range aucune réciproque : `inv` n’est pas touchée (Q-R5)', () => {
		const engine = new WebReplEngine();
		engine.execute(resolveCommand('.def f(x) = 2x+3'));
		engine.execute(resolveCommand('.réciproque f'));
		expect(engine.execute('.inv f').output).toContain('not defined');
	});
});

describe('.réciproque : ce qui reste à l’Atelier, et les différences gardées', () => {
	it('la carte f⁻¹, les curseurs et f⁻¹ citée restent à l’Atelier', () => {
		const session = { atelier: new Atelier(), engine: new WebReplEngine() };
		runInput(session, 'a = 2');
		runInput(session, 'f(x) = a*x+1');
		const line = runInput(session, '.réciproque f');
		expect(line).toMatchObject({
			kind: 'commande',
			output: 'f⁻¹(x) = (x-1)/a, ℝ → ℝ',
			latex:
				'f^{-1}\\left( x \\right) = \\dfrac{x - 1}{a}\\text{,}\\quad \\mathbb{R} \\to \\mathbb{R}',
			note: 'Étapes faites avec a = 2 ; la carte f⁻¹ suit les curseurs.'
		});
		expect(session.atelier.objects.some((o) => reciprocalOf(o.name) === 'f')).toBe(true);
		expect(runInput(session, 'f^-1(5)')).toMatchObject({ kind: 'calcul', output: '2' });
		expect(runInput(session, '.réciproque f^-1')).toEqual({
			kind: 'refus',
			message: "La réciproque de f⁻¹, c'est f."
		});
		expect(runInput(session, '.réciproque g')).toEqual({
			kind: 'refus',
			message: "« g » n'existe pas dans l'atelier."
		});
	});

	it('`ln x` et une fonction inconnue : même refus, deux écritures (règle V59)', () => {
		expect(registre('.réciproque ln x')).toEqual({ refus: 'Écris ln(x) avec des parenthèses.' });
		expect(atelier('.réciproque ln x')).toEqual({
			refus: '« ln x » : écris ln(x) avec des parenthèses.'
		});
		expect(registre('.réciproque foo(x)').refus).toMatch(/^Fonction inconnue : foo\./);
		// Depuis la PR C6b, l'Atelier rend le refus du registre, comme pour `.dériver foo(x)`
		expect(atelier('.réciproque foo(x)').refus).toMatch(/^Fonction inconnue : foo\./);
	});
});
