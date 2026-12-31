/**
 * Tests de preuve du registre des écarts (docs/ecarts/registre.md), domaine mathAST.
 *
 * Chaque test affirme le comportement ATTENDU d'un écart encore ouvert : il est
 * rouge tant que l'écart est vrai. Le nom de chaque `describe` porte l'identifiant
 * de l'écart, que le registre retient par `› V35`.
 *
 * Sonde : le chemin de l'Atelier (`runInput`), sauf quand l'écart porte sur une
 * fonction du moteur (`tidy`, `solve`, `solveInequality`, `normalize`, `intersect`,
 * `union`, le parseur).
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput, type CalcResult } from '#lib/conduite/line.ts';
import { toLatex } from '#lib/mathAST/index.ts';
import { parseLatex } from '#lib/mathAST/parser/index.ts';
import { areEquivalent } from '#lib/mathAST/equivalence.ts';
import { normalize } from '#lib/mathAST/normal/normalize.ts';
import { containsValue, excludePoints, intersect, union } from '#lib/mathAST/domain/algebra.ts';
import { cotDomain, tanDomain, UNIVERSAL_SET } from '#lib/mathAST/domain/factory.ts';
import { number, piConstant } from '#lib/mathAST/factory.ts';
import { solve } from '#lib/mathAST/solve/solve.ts';
import { solveInequality } from '#lib/mathAST/solve/inequality/index.ts';
import { isRelation } from '#lib/mathAST/guards.ts';
import type { RelationNode } from '#lib/mathAST/types.ts';

/** Une saisie de l'Atelier, dans une session neuve. */
function run(input: string): CalcResult {
	return runInput({ atelier: new Atelier(), engine: new WebReplEngine() }, input);
}

/** Le LaTeX d'une réponse de l'Atelier (vide pour un refus). */
function latexOf(result: CalcResult): string {
	return 'latex' in result && result.latex ? result.latex : '';
}

/** Une relation lue par le parseur (`|x|=x+1`). */
function relation(latex: string): RelationNode {
	const node = parseLatex(latex);
	if (!isRelation(node)) throw new Error(`pas une relation : ${latex}`);
	return node;
}

/** Le texte d'une réponse : la sortie d'une commande, ou le message d'un refus. */
function textOf(result: CalcResult): string {
	if ('output' in result && result.output) return result.output;
	return 'message' in result ? result.message : '';
}

/** Le bouton proposé sous la réponse (« Simplifier pour x ≠ 0 »), s'il y en a un. */
function buttonOf(result: CalcResult) {
	return 'alternative' in result ? result.alternative : undefined;
}

/** Le LaTeX du bouton (vide sans bouton). */
function buttonLatexOf(result: CalcResult): string {
	return buttonOf(result)?.latex ?? '';
}

describe('V40 — valeur absolue hors périmètre : pas de « aucune solution » faux', () => {
	// Aujourd'hui `solve` refuse par `no-solution` + `error`, pour des équations qui
	// ont des solutions (−1/2 ; ±2). Aucune erreur n'est avalée : un test qui lève reste rouge.
	for (const input of ['|x|=x+1', '|x^2-1|=3']) {
		it(`solve(${input}) ne rend pas no-solution`, () => {
			expect(solve(relation(input)).status).not.toBe('no-solution');
		});
	}

	it('solveInequality(|x|>x) ne rend pas un partial vide', () => {
		const result = solveInequality(relation('|x|>x'));

		expect(`${result.status}/${result.solution.kind}`).not.toBe('partial/empty');
	});
});

describe('V48 — 2x³/x < 2 : une étape annonce la valeur interdite 0', () => {
	it('a des étapes, dont une parle de la valeur interdite', () => {
		const result = run('.résoudre \\frac{2x^3}{x}<2');
		const steps = 'steps' in result && result.steps ? result.steps : [];

		expect(steps.length).toBeGreaterThan(0);
		expect(JSON.stringify(steps)).toMatch(/interdite|\\\\neq?\b|≠/);
	});
});

// =============================================================================
// Écarts du tri du 2026-11-24 (docs/wip/ecarts-tri/mathast-a.md et mathast-b.md)
// =============================================================================

describe('V80 — factoriser ln(xy) − ln(xy) : le bouton va jusqu’à 0', () => {
	it('le bouton rend 0', () => {
		const latex = buttonLatexOf(run('.factoriser \\ln(xy)-\\ln(xy)'));

		// Aujourd'hui `ln x + ln y − (ln x + ln y), pour x > 0 et y > 0`.
		expect(latex.startsWith('0')).toBe(true);
	});

	it('le bouton n’écrit pas deux fois la même étape', () => {
		const steps = buttonOf(run('.factoriser \\ln(xy)-\\ln(xy)'))?.steps ?? [];
		const lines = steps.map((step) => step.expressionLatex);

		expect(lines.length).toBeGreaterThan(0);
		expect(new Set(lines).size).toBe(lines.length);
	});
});

describe('V81 — simplifier ln x + ln y − ln(xy) : le bouton va jusqu’à 0', () => {
	it('le bouton « pour xy > 0 » rend 0', () => {
		const latex = buttonLatexOf(run('.simplifier \\ln x+\\ln y-\\ln(xy)'));

		expect(latex.startsWith('0')).toBe(true);
	});
});

describe('V82 — simplifier ln(2x) − ln(2x) ne s’arrête pas sur ln x − ln x', () => {
	it('la ligne rend 0, ou garde l’écriture tapée', () => {
		const latex = latexOf(run('.simplifier \\ln(2x)-\\ln(2x)'));

		// Aujourd'hui `\ln( x ) - \ln( x )` : un calcul commencé, pas fini.
		expect(['0', '\\ln\\left( 2 x \\right) - \\ln\\left( 2 x \\right)']).toContain(latex);
	});
});

describe('L62 — simplifier ln((x+y)z) propose un bouton', () => {
	it('a un bouton vers ln(x + y) + ln z', () => {
		const latex = buttonLatexOf(run('.simplifier \\ln((x+y)z)'));

		expect(latex).toContain('\\ln\\left( x + y \\right)');
		expect(latex).toContain('\\ln\\left( z \\right)');
	});
});

describe('V84 — simplifier ln(6x) − ln(2x) va jusqu’à ln 3', () => {
	it('rend ln 3, sur la ligne ou par le bouton', () => {
		const result = run('.simplifier \\ln(6x)-\\ln(2x)');

		// Aujourd'hui `ln 6 + ln x − (ln x + ln 2)`, sans bouton.
		expect(`${latexOf(result)} | ${buttonLatexOf(result)}`).toContain('\\ln\\left( 3 \\right)');
	});
});

describe('L63 — le bouton de e^{ln(x²)} a des étapes', () => {
	it('le bouton « pour x ≠ 0 » rend x² avec au moins une étape', () => {
		const button = buttonOf(run('.simplifier e^{\\ln(x^2)}'));

		expect(button?.latex.startsWith('x^2')).toBe(true);
		expect(button?.steps?.length ?? 0).toBeGreaterThan(0);
	});
});

describe('L65 — simplifier ln(xy) − ln y propose ln x', () => {
	it('a un bouton qui rend ln x', () => {
		const latex = buttonLatexOf(run('.simplifier \\ln(xy)-\\ln y'));

		expect(latex.startsWith('\\ln\\left( x \\right)')).toBe(true);
	});
});

describe('V86 — simplifier exp(10000000 ln 2) répond vite et court', () => {
	// Avant : une douzaine de secondes (V86), puis plus d'une heure (V369). Environ 0,9 s
	// depuis, presque tout dans l'écriture de l'entier par le moteur : la limite laisse de
	// la marge à une machine chargée (tâche de nuit), elle garde du gel.
	it('répond sans figer, par une écriture courte', () => {
		const start = performance.now();
		const latex = latexOf(run('.simplifier \\exp(10000000\\ln 2)'));
		const elapsed = performance.now() - start;

		expect(latex).not.toBe('');
		expect(latex.length).toBeLessThan(100);
		expect(elapsed).toBeLessThan(5000);
	}, 60_000);
});

describe('L68 — 2^{1/3} et ∛2 sont reconnus égaux', () => {
	it('leur différence se simplifie en 0', () => {
		expect(latexOf(run('.simplifier 2^{1/3}-\\sqrt[3]{2}'))).toBe('0');
	});
});

describe('L71 — le moteur résout ax² − 1 = 0 pour a > 0, pas a ⩾ 0', () => {
	it('chaque solution porte la condition a > 0', () => {
		const result = solve(relation('ax^2-1=0'), { variable: 'x' });
		const conditions = result.solutions.map((solution) =>
			solution.condition ? toLatex(solution.condition) : ''
		);

		// Aujourd'hui `a \geqslant 0` : a = 0 divise par zéro.
		expect(conditions.length).toBe(2);
		for (const condition of conditions) expect(condition).toBe('a > 0');
	});
});

describe('V93 — x² − 4α = 0 : la condition est réduite', () => {
	it('dit « si α ⩾ 0 », comme pour x² − 4a = 0', () => {
		const latex = latexOf(run('.résoudre x^2-4\\alpha=0'));

		// Aujourd'hui « si 16α ⩾ 0 ».
		expect(latex).toContain('\\text{si } \\alpha \\geqslant 0');
		expect(latex).not.toContain('16');
	});
});

describe('V94 — x² + a = 0 : ±√(−a)', () => {
	it('écrit √(−a), pas √(−4a)/2', () => {
		const latex = latexOf(run('.résoudre x^2+a=0'));

		expect(latex).toContain('\\sqrt{-a}');
		expect(latex).not.toContain('-4 a');
	});
});

describe('V95 — x³ + a²x = 0 : S = {0}', () => {
	it('rend la seule solution 0, sans condition « 0 ⩽ a ⩽ 0 »', () => {
		// x(x² + a²) = 0 : pour a ≠ 0 seul 0 convient, et pour a = 0 aussi.
		expect(latexOf(run('.résoudre x^3+a^2x=0'))).toBe('S = \\left\\{ 0 \\right\\}');
	});
});

describe('V96 — x² − ab = 0 : les coefficients ne s’appellent pas a et b', () => {
	it('le texte n’écrit pas « a = 1 » quand a est le paramètre', () => {
		const text = textOf(run('.résoudre x^2-ab=0'));

		// Aujourd'hui « On identifie les coefficients: a = 1, b = 0, c = -ab ».
		expect(text).toContain('S = ');
		expect(text).not.toContain('a = 1');
	});
});

describe('V102 — factoriser (x² − 1)/(1 − x) voit les facteurs opposés', () => {
	it('avec x ≠ 1, rend −(x + 1) ou −x − 1', () => {
		const latex = latexOf(run('.factoriser \\frac{x^2-1}{1-x} avec x \\neq 1'));

		// Aujourd'hui `(x − 1)(x + 1)/(1 − x)`, « x ≠ 1 ne change rien ici ».
		expect(['-x - 1', '-\\left( x + 1 \\right)']).toContain(latex);
	});
});

describe('L75 — domaines de 1/(ln(x²) − 1) et de 1/(log x − 1)', () => {
	// Aujourd'hui : « Je ne sais pas encore déterminer ce domaine. »
	it('1/(log x − 1) : ]0 ; +∞[ privé de 10', () => {
		const latex = latexOf(run('.domaine \\frac{1}{\\log(x)-1}'));

		expect(latex).toContain(']0 ; +\\infty[');
		expect(latex).toContain('10');
	});

	it('1/(ln(x²) − 1) n’est plus refusé', () => {
		const result = run('.domaine \\frac{1}{\\ln(x^2)-1}');

		// ℝ privé de 0, de −√e et de √e.
		expect(result.kind).toBe('commande');
		expect(latexOf(result)).toContain('\\setminus');
		expect(latexOf(result)).toContain('\\exponentialE');
	});
});

describe('L77 — limites de Terminale encore refusées', () => {
	// Aujourd'hui : « Je ne sais pas calculer cette limite. » pour les quatre.
	for (const [input, expected] of [
		['.limite x^{-1}\\sin x en 0', '= 1'],
		['.limite x^3e^{-x^2+x} en +inf', '= 0'],
		['.limite x^2e^{-\\sqrt{x}} en +inf', '= 0'],
		['.limite x^{\\frac{4}{2}} en -inf', '= +\\infty']
	] as const) {
		it(`${input} rend « ${expected} »`, () => {
			expect(latexOf(run(input)).endsWith(expected)).toBe(true);
		});
	}
});

describe('L117 — domaine : deux familles de valeurs interdites, ou une famille et un point', () => {
	const REFERENCE = latexOf(run('.domaine \\frac{1}{\\sin(x)}'));

	it('témoin : 1/sin x rend ℝ privé des kπ', () => {
		expect(REFERENCE).toBe('D = \\mathbb{R}\\setminus\\left\\{k\\pi,\\ k\\in\\mathbb{Z}\\right\\}');
	});

	// Aujourd'hui : « Je ne sais pas encore déterminer ce domaine. » pour les trois.
	it('1/(sin x cos 2x) : ℝ privé des kπ et des π/4 + kπ/2', () => {
		const latex = latexOf(run('.domaine \\frac{1}{\\sin(x)\\cos(2x)}'));

		expect(latex).toContain('\\setminus');
		expect(latex).toContain('\\frac{\\pi}{4}');
		// Les kπ, cherchés hors du kπ/2 de la seconde famille.
		expect(latex.replaceAll('\\frac{k\\pi}{2}', '')).toContain('k\\pi');
	});

	it('1/((x − 1) cos x) : ℝ privé de 1 et des π/2 + kπ', () => {
		const latex = latexOf(run('.domaine \\frac{1}{(x-1)\\cos(x)}'));

		expect(latex).toContain('\\setminus');
		expect(latex).toContain('\\frac{\\pi}{2}');
		// Le point 1, écrit seul entre deux séparateurs de l'ensemble.
		expect(latex).toMatch(/[{;,]\s*1\s*[;,}\\]/);
	});

	it('1/((x − π) sin x) : π est déjà un kπ, même réponse que 1/sin x', () => {
		expect(latexOf(run('.domaine \\frac{1}{(x-\\pi)\\sin(x)}'))).toBe(REFERENCE);
	});
});

describe('L118 — limite en 0 de x ln x + kx : l’énoncé de la réponse dit 0⁺', () => {
	it('témoin : x ln x en 0 s’écrit x → 0⁺', () => {
		expect(latexOf(run('.limite x\\ln x en 0'))).toContain('x\\to 0^+');
	});

	// Aujourd'hui `\lim\limits_{x\to 0} \left(x \ln(x) + k x\right) = 0`.
	it('x ln x + kx en 0 s’écrit x → 0⁺', () => {
		const latex = latexOf(run('.limite x\\ln x+kx en 0'));

		expect(latex).toContain('x\\to 0^+');
		expect(latex.endsWith('= 0')).toBe(true);
	});
});

describe('L119 — intersect et union de deux familles périodiques', () => {
	// ℝ privé des kπ, et ℝ privé des π/2 + kπ.
	const withoutKPi = cotDomain();
	const withoutHalfPi = tanDomain();

	it('témoin : ℝ ∖ {kπ} coupé avec ℝ reste privé de 0 et garde π/2', () => {
		const domain = intersect(withoutKPi, UNIVERSAL_SET);

		expect(containsValue(domain, 0)).toBe(false);
		expect(containsValue(domain, Math.PI / 2)).toBe(true);
	});

	// Aujourd'hui : la première famille seule, π/2 est encore dans l'intersection.
	it('l’intersection est privée des deux familles', () => {
		const domain = intersect(withoutKPi, withoutHalfPi);

		expect(containsValue(domain, 0)).toBe(false);
		expect(containsValue(domain, Math.PI / 2)).toBe(false);
		expect(containsValue(domain, 1)).toBe(true);
	});

	it('témoin : ℝ ∖ {kπ} réuni avec lui-même reste privé de 0', () => {
		expect(containsValue(union(withoutKPi, withoutKPi), 0)).toBe(false);
	});

	// Aujourd'hui : la première famille seule, 0 manque à la réunion (qui est ℝ).
	it('la réunion de deux familles sans valeur commune est ℝ', () => {
		const domain = union(withoutKPi, withoutHalfPi);

		expect(containsValue(domain, 0)).toBe(true);
		expect(containsValue(domain, Math.PI / 2)).toBe(true);
	});
});

describe('L120 — normalize ne découpe pas √(4ab) en 2 √a √b', () => {
	// √a √b n'existe pas pour a = b = −1, alors que √(ab) vaut 1.
	it('témoin : √(ab) reste une seule racine', () => {
		expect(normalize(parseLatex('\\sqrt{ab}')).hash).toBe('*(V(a),V(b))^1/2');
	});

	// Aujourd'hui `2*V(a)^1/2*V(b)^1/2`.
	it('√(4ab) garde ab sous une seule racine', () => {
		const hash = normalize(parseLatex('\\sqrt{4ab}')).hash;

		// Que le 4 sorte de la racine ou non : ni √a ni √b seuls.
		expect(hash).not.toContain('V(a)^1/2');
		expect(hash).not.toContain('V(b)^1/2');
	});
});

describe('L121 — refus à lever : une seule famille kπ/2, limite à droite avec une lettre', () => {
	it('témoin : 1/(sin x cos x) rend ℝ privé des kπ/2', () => {
		expect(latexOf(run('.domaine \\frac{1}{\\sin(x)\\cos(x)}'))).toContain('\\frac{k\\pi}{2}');
	});

	// Aujourd'hui : « Je ne sais pas encore déterminer ce domaine. » pour les deux.
	for (const input of [
		'.domaine \\frac{1}{\\sin(x)}+\\frac{1}{\\cos(x)}',
		'.domaine \\frac{\\tan(x)}{\\sin(x)}'
	]) {
		it(`${input} rend ℝ privé des kπ/2`, () => {
			expect(latexOf(run(input))).toContain('\\frac{k\\pi}{2}');
		});
	}

	it('témoin : ln(x + k) en 0⁺ rend ln k, pour k > 0', () => {
		expect(latexOf(run('.limite \\ln(x+k) en 0+'))).toContain('\\text{pour }k > 0');
	});

	// Aujourd'hui : « Je ne sais pas calculer cette limite : elle peut dépendre du signe de k. »
	// x/(kx + x²) = 1/(k + x) : 1/k pour tout k ≠ 0 ; « k > 0 » (constat du registre)
	// serait juste aussi, en plus étroit.
	it('x/(kx + x²) en 0⁺ rend 1/k, avec sa condition sur k', () => {
		const latex = latexOf(run('.limite \\frac{x}{kx+x^2} en 0+'));

		expect(latex).toContain('= \\dfrac{1}{k}');
		expect(latex).toMatch(/\\text\{pour \}k (>|\\neq) 0/);
	});
});

describe('V125 — limite à paramètre : k/k simplifié en 1', () => {
	it('témoin : 1/(x² + k) en 0 rend 1/k, pour k ≠ 0', () => {
		const latex = latexOf(run('.limite \\frac{1}{x^2+k} en 0'));

		expect(latex).toContain('= \\dfrac{1}{k}');
		expect(latex).toContain('\\text{pour }k \\neq 0');
	});

	// Aujourd'hui `… = \dfrac{k}{k}\text{,}\quad\text{pour }k \neq 0`.
	it('(x + k)/(x² + k) en 0 rend 1, pour k ≠ 0', () => {
		const latex = latexOf(run('.limite \\frac{x+k}{x^2+k} en 0'));

		expect(latex).toContain('= 1');
		expect(latex).not.toContain('\\dfrac{k}{k}');
		// La condition reste : pour k = 0 l'expression est 1/x, sans limite en 0.
		expect(latex).toContain('\\text{pour }k \\neq 0');
	});
});

describe('V138 — intersect perd le point exclu à côté d’une famille périodique', () => {
	// ℝ privé des π/2 + kπ (tan x), et ℝ privé de 3 (1/(x − 3)).
	const withoutHalfPi = tanDomain();
	const withoutThree = excludePoints(UNIVERSAL_SET, [number('3')]);

	it('témoin : .domaine tan x + 1/(x − 3) rend 3 et π/2 + kπ', () => {
		expect(latexOf(run('.domaine \\tan(x)+\\frac{1}{x-3}'))).toBe(
			'D = \\mathbb{R}\\setminus\\left\\{3 \\,;\\, \\frac{\\pi}{2}+k\\pi,\\ k\\in\\mathbb{Z}\\right\\}'
		);
	});

	it('témoin : ℝ ∖ {kπ} coupé avec ℝ ∖ {π} reste ℝ ∖ {kπ}', () => {
		const domain = intersect(cotDomain(), excludePoints(UNIVERSAL_SET, [piConstant()]));

		expect(containsValue(domain, Math.PI)).toBe(false);
		expect(containsValue(domain, 1)).toBe(true);
	});

	// Aujourd'hui : la famille seule, 3 est encore dans l'intersection.
	it('l’intersection est privée de 3 et des π/2 + kπ', () => {
		const domain = intersect(withoutHalfPi, withoutThree);

		expect(containsValue(domain, Math.PI / 2)).toBe(false);
		expect(containsValue(domain, 3)).toBe(false);
		expect(containsValue(domain, 1)).toBe(true);
	});
});

describe('V143 — résoudre : un point isolé à côté d’une famille périodique', () => {
	it('témoin : cos x = 0 rend les π/2 + kπ', () => {
		expect(latexOf(run('.résoudre \\cos(x)=0'))).toBe(
			'S = \\left\\{ \\dfrac{\\pi}{2} + k\\pi ,\\; k \\in \\mathbb{Z} \\right\\}'
		);
	});

	// Aujourd'hui : S = {π/2 + kπ, k ∈ ℤ}, la solution x = 1 manque.
	it('(x − 1) cos x = 0 rend 1 et les π/2 + kπ', () => {
		expect(latexOf(run('.résoudre (x-1)\\cos(x)=0'))).toBe(
			'S = \\left\\{ 1 \\,;\\, \\dfrac{\\pi}{2} + k\\pi ,\\; k \\in \\mathbb{Z} \\right\\}'
		);
	});
});

describe('V144 — résoudre : une famille périodique moins les valeurs interdites', () => {
	it('témoin : sin 2x = 0 rend les kπ/2', () => {
		expect(latexOf(run('.résoudre \\sin(2x)=0'))).toContain('k \\in \\mathbb{Z}');
	});

	// Aujourd'hui : S = {π/2}, une seule solution pour une infinité.
	it('sin 2x / sin x = 0 rend les π/2 + kπ', () => {
		expect(latexOf(run('.résoudre \\frac{\\sin(2x)}{\\sin(x)}=0'))).toBe(
			'S = \\left\\{ \\dfrac{\\pi}{2} + k\\pi ,\\; k \\in \\mathbb{Z} \\right\\}'
		);
	});
});

describe('L76 — limite exacte par choix écrit, pas par lacune de l’évaluateur flottant', () => {
	// Écart latent : la valeur exacte tenait à ce que `evaluateNumeric` ne lit
	// pas π. Verte avant comme après le bon correctif (quotient exact écrit dans
	// L'Hôpital) ; rouge si l'évaluateur apprend π sans lui (« Je ne sais pas » :
	// 0.3183098862 approché). Preuve du mécanisme, évaluateur qui lit π et e :
	// src/lib/mathAST/limits/__tests__/l76-exact-sans-evaluateur.test.ts.
	for (const [input, expected] of [
		['.limite \\frac{x+1}{\\pi x} en +inf', '= \\dfrac{1}{\\pi}'],
		['.limite \\frac{x+1}{e x} en +inf', '= \\dfrac{1}{\\exponentialE}']
	] as const) {
		it(`${input} rend « ${expected} »`, () => {
			expect(latexOf(run(input)).endsWith(expected)).toBe(true);
		});
	}
});

/** Plusieurs saisies de l'Atelier à la suite, dans une même session ; la réponse de la dernière. */
function runAll(...inputs: string[]): CalcResult {
	const session = { atelier: new Atelier(), engine: new WebReplEngine() };
	let result: CalcResult | undefined;
	for (const input of inputs) result = runInput(session, input);
	if (result === undefined) throw new Error('aucune saisie');
	return result;
}

describe('V187 — lois : E(X), V(X), σ(X) lisent la loi retenue', () => {
	// Aujourd'hui : « EX », « VX », « Xσ » (des produits de lettres).
	it('E(X), V(X), σ(X) après .binomiale X 10 0,3', () => {
		expect(textOf(runAll('.binomiale X 10 0,3', 'E(X)'))).toBe('E(X) = 3');
		expect(textOf(runAll('.binomiale X 10 0,3', 'V(X)'))).toBe('V(X) = 2,1');
		expect(textOf(runAll('.binomiale X 10 0,3', 'σ(X)'))).toBe('σ(X) ≈ 1,45');
	});

	it('E(X) sans loi pour X : refus qui dit comment en définir une', () => {
		const result = run('E(X)');
		expect(result.kind).toBe('refus');
		expect(textOf(result)).toContain('X n’a pas de loi');
	});

	it('témoin : la fonction E de l’élève gagne', () => {
		expect(textOf(runAll('E(x) = 2x', '.binomiale X 10 0,3', 'E(X)'))).toBe('2X');
	});

	// Aujourd'hui : « L suit B(10 ; 0,3) », la liste L sert de variable aléatoire.
	it('.binomiale L 10 0,3 quand L est une liste : refus', () => {
		const result = runAll('L = 1;2;3', '.binomiale L 10 0,3');
		expect(result.kind).toBe('refus');
		expect(textOf(result)).toContain('L est déjà une liste');
	});

	it('témoin : retaper une loi sur X la remplace', () => {
		expect(textOf(runAll('.binomiale X 10 0,3', '.binomiale X 20 0,5', 'E(X)'))).toBe('E(X) = 10');
	});
});

describe('V191 — lois : plusieurs probabilités tapées seules', () => {
	// Aujourd'hui : « Nombre « 3 » écrit après un facteur ».
	it('P(X ⩽ 3) ; P(X ⩽ 4) après .binomiale X 10 0,3 répond les deux', () => {
		expect(textOf(runAll('.binomiale X 10 0,3', 'P(X ⩽ 3) ; P(X ⩽ 4)'))).toBe(
			'P(X ⩽ 3) ≈ 0,650\nP(X ⩽ 4) ≈ 0,850'
		);
	});

	it('une probabilité et l’espérance sur la même ligne', () => {
		expect(textOf(runAll('.binomiale X 10 0,3', 'P(X ⩽ 3) ; E(X)'))).toBe(
			'P(X ⩽ 3) ≈ 0,650\nE(X) = 3'
		);
	});
});

describe('V202 — lois : X = 5 après une loi sur X', () => {
	// Aujourd'hui : accepté ; X répond 5 et P(X ⩽ 3) lit encore la loi.
	it('X = 5 après .binomiale X 10 0,3 : refus', () => {
		const result = runAll('.binomiale X 10 0,3', 'X = 5');
		expect(result.kind).toBe('refus');
		expect(textOf(result)).toBe(
			'X est déjà une variable aléatoire (X suit B(10 ; 0,3)) : choisis une autre lettre'
		);
	});

	it('témoin : la loi reste', () => {
		expect(textOf(runAll('.binomiale X 10 0,3', 'X = 5', 'P(X ⩽ 3)'))).toBe('P(X ⩽ 3) ≈ 0,650');
	});
});

describe('V223 — une racine proche d’un bord du domaine n’est pas oubliée', () => {
	// Aujourd'hui : le balayage saute le pas [0 ; 0,1], où ln n'est pas défini en 0.
	it('ln(x)=x-3 dans [-10;10] : les deux solutions', () => {
		expect(textOf(run('.résoudre ln(x)=x-3 dans [-10;10]'))).toBe('S ≈ {0,0525 ; 4,5052}');
	});

	it('ln(x)=x-10 dans [-10;10] : la solution collée au bord', () => {
		expect(textOf(run('.résoudre ln(x)=x-10 dans [-10;10]'))).not.toMatch(/aucune solution/);
	});

	it('témoin : ln(x)=x+5 n’a pas de solution', () => {
		expect(textOf(run('.résoudre ln(x)=x+5 dans [-10;10]'))).toMatch(/aucune solution/);
	});
});

describe('V325 — .taylor : coefficients exacts', () => {
	// Aujourd'hui : 2,718281828 + 2,718281828(x−1) + 1,359140914(x−1)² + …
	it.each([
		['.taylor e^x ordre 3 en 1', 'e+e(x-1)+{e/2}(x-1)^2+{e/6}(x-1)^3'],
		['.taylor ln(x) ordre 2 en 2', 'ln(2)+{1/2}(x-2)-{1/8}(x-2)^2'],
		['.taylor e^(x+1) ordre 2 en 0', 'e+ex+{e/2}x^2']
	])('%s', (input, expected) => {
		expect(textOf(run(input))).toContain(expected);
	});

	// Choix A de David (2026-12-26) : exact même quand c'est long
	it('tan(x) en 1 : exact, pas de décimale', () => {
		const text = textOf(run('.taylor tan(x) ordre 6 en 1'));
		expect(text).toContain('tan(1)');
		expect(text).not.toMatch(/\d,\d/);
	});

	it('témoin : en 0, les fractions restent', () => {
		expect(textOf(run('.taylor sin(x) ordre 5 en 0'))).toContain('x-{1/6}x^3+{1/120}x^5');
	});
});

describe('V328 — « d en m » convertit une grandeur définie', () => {
	// Aujourd'hui : « edmn », un produit de lettres
	it('d = 5 km puis d en m : comme 5 km en m', () => {
		expect(latexOf(runAll('d = 5 km', 'd en m'))).toBe(latexOf(run('5 km en m')));
	});

	it('v = 36 km/h puis v en m/s : comme 36 km/h en m/s', () => {
		expect(latexOf(runAll('v = 36 km/h', 'v en m/s'))).toBe(latexOf(run('36 km/h en m/s')));
	});

	it('a = 3, ou a non définie : un refus qui le dit', () => {
		for (const result of [runAll('a = 3', 'a en m'), run('a en m')]) {
			expect(result.kind).toBe('refus');
			expect(textOf(result)).toContain("n'est pas une grandeur");
		}
	});
});

describe('V397 — valeur absolue irrationnelle en exposant', () => {
	// Aujourd'hui : e^{-1430969097075427/543656365691809}, un flottant donné pour exact
	it.each([
		['.eval e^(-|1/e-3|)', '.eval e^(1/e-3)'],
		['.eval e^(|sqrt(2)-2|)', '.eval e^(2-sqrt(2))'],
		['.eval e^(|3-1/e|)', '.eval e^(3-1/e)']
	])('%s = %s', (input, same) => {
		expect(textOf(run(input))).toBe(textOf(run(same)));
		expect(textOf(run(input))).not.toMatch(/\d{5}/);
	});

	it('témoin : |1/2-3| en exposant reste une fraction', () => {
		expect(textOf(run('.eval e^(-|1/2-3|)'))).toBe(textOf(run('.eval e^(-5/2)')));
	});
});

describe('V398 — .domain : une valeur interdite entre deux morceaux', () => {
	// Aujourd'hui : il manque 0, alors que |0−1|−1 = 0
	it.each([
		['.domain 1/(|x^2-1|-1)', 'D = ]-∞ ; -√2[ ∪ ]-√2 ; √2[ ∪ ]√2 ; +∞[ \\ {0}'],
		['.domain 1/(|x^2-4|-4)', 'D = ]-∞ ; -2*√2[ ∪ ]-2*√2 ; 2*√2[ ∪ ]2*√2 ; +∞[ \\ {0}']
	])('%s', (input, expected) => {
		expect(textOf(run(input))).toContain(expected);
	});

	it('témoin : 1/(|x|-1) garde 0', () => {
		expect(textOf(run('.domain 1/(|x|-1)'))).not.toMatch(/[^\d]0/);
	});
});

describe('V399 — la dérivée garde ln(x²), défini pour x < 0', () => {
	// Aujourd'hui : 2ln(x)+2, qui n'existe pas pour x < 0
	it.each([
		['.dériver x ln(x^2)', 'ln(x^2)+2'],
		['.dériver (x^2)^x', '(x^2)^x(ln(x^2)+2)'],
		['.dériver (x^4)^x', 'ln(x^4)+4'],
		['.dériver ((x-1)^2)^x', 'ln((x-1)^2)']
	])('%s', (input, expected) => {
		expect(textOf(run(input))).toContain(expected);
	});

	it('.variations (x^2)^x : f′ avec ln(x²)', () => {
		expect(textOf(run('.variations (x^2)^x'))).toContain('ln(x^2)');
	});

	it('témoin : ln(x³) s’écrit toujours 3 ln(x)', () => {
		expect(textOf(run('.dériver x ln(x^3)'))).toContain('3ln(x)+3');
	});
});

describe('V447 — un facteur numérique sort du logarithme', () => {
	// Aujourd'hui : la réponse juste 2ln(e+3) − 2ln 4 est jugée fausse
	it.each([
		['2\\ln\\left(\\frac{e+3}{4}\\right)', '2\\ln(e+3)-2\\ln(4)'],
		['\\ln(2e)', '1+\\ln 2'],
		['\\ln(\\sqrt{2})', '\\frac{1}{2}\\ln 2']
	])('%s = %s', (a, b) => {
		expect(areEquivalent(parseLatex(a), parseLatex(b))).toBe(true);
	});

	it('témoin : ln(x+2) n’est pas ln x + ln 2', () => {
		expect(areEquivalent(parseLatex('\\ln(x+2)'), parseLatex('\\ln x+\\ln 2'))).toBe(false);
	});
});
