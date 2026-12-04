/**
 * ADR 0047, étape 2 (chantier `familles-periodiques`, PR 2) : le domaine
 * fabrique plusieurs points de base sur une période commune, et des points
 * isolés à côté d'une famille, en calcul EXACT par la brique `periodic-points`.
 *
 * Phase 0 validée par David le 2026-11-29
 * (docs/wip/familles-periodiques-progress.md) : les valeurs interdites
 * s'écrivent comme le solveur écrit les solutions de « dénominateur = 0 »
 * (points isolés d'abord, puis les bases en ordre croissant, chacune la plus
 * proche de 0) ; les refus honnêtes gardés (famille à côté d'un intervalle,
 * périodes sans commune mesure, plus de 512 points, point non exact).
 *
 * Sonde : le chemin de l'Atelier (`runInput`), le rendu LaTeX affiché ; les
 * fonctions de `algebra.ts` pour V138.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput, type CalcResult } from '#lib/atelier/calcul.ts';
import { divide, multiply, number, piConstant } from '#lib/mathAST/factory.ts';
import { containsValue, excludePoints, intersect } from '../algebra';
import { tanDomain, UNIVERSAL_SET } from '../factory';
import { formatDomainCondition, formatDomainInterval } from '../format';

const REFUSAL = 'Je ne sais pas encore déterminer ce domaine.';

/** Une saisie de l'Atelier, dans une session neuve. */
function run(input: string): CalcResult {
	return runInput({ atelier: new Atelier(), engine: new WebReplEngine() }, input);
}

/** Le LaTeX d'une réponse de l'Atelier (vide pour un refus). */
function latexOf(result: CalcResult): string {
	return 'latex' in result && result.latex ? result.latex : '';
}

/** Le message d'un refus (vide pour une réponse). */
function messageOf(result: CalcResult): string {
	return 'message' in result ? result.message : '';
}

/** `D = ℝ ∖ {…, k ∈ ℤ}` tel que l'Atelier l'écrit. */
function withoutFamilies(members: string): string {
	return `D = \\mathbb{R}\\setminus\\left\\{${members},\\ k\\in\\mathbb{Z}\\right\\}`;
}

describe('Plusieurs familles, des points isolés (L117, V138)', () => {
	it('1/(sin x cos 2x) : ℝ ∖ {−π/4 + kπ ; kπ ; π/4 + kπ}', () => {
		expect(latexOf(run('.domaine \\frac{1}{\\sin(x)\\cos(2x)}'))).toBe(
			withoutFamilies('-\\frac{\\pi}{4}+k\\pi \\,;\\, k\\pi \\,;\\, \\frac{\\pi}{4}+k\\pi')
		);
	});

	it('1/((x − 1) cos x) : ℝ ∖ {1 ; π/2 + kπ}', () => {
		expect(latexOf(run('.domaine \\frac{1}{(x-1)\\cos(x)}'))).toBe(
			withoutFamilies('1 \\,;\\, \\frac{\\pi}{2}+k\\pi')
		);
	});

	it('tan x + 1/(x − 3) : ℝ ∖ {3 ; π/2 + kπ}', () => {
		expect(latexOf(run('.domaine \\tan(x)+\\frac{1}{x-3}'))).toBe(
			withoutFamilies('3 \\,;\\, \\frac{\\pi}{2}+k\\pi')
		);
	});

	it('1/(x(x − 1) cos x) : les deux points isolés, rangés', () => {
		expect(latexOf(run('.domaine \\frac{1}{x(x-1)\\cos(x)}'))).toBe(
			withoutFamilies('0 \\,;\\, 1 \\,;\\, \\frac{\\pi}{2}+k\\pi')
		);
	});
});

describe('Inchangés : un point déjà dans la famille, deux familles qui s’écrivent en une', () => {
	it.each([
		['.domaine \\frac{1}{(x-\\pi)\\sin(x)}', 'k\\pi'],
		['.domaine \\frac{1}{\\sin(x)\\cos(x)}', '\\frac{k\\pi}{2}'],
		['.domaine \\frac{1}{x\\sin(x)}', 'k\\pi'],
		// Une seule fonction, avec décalage : l'écriture de l'appelant reste
		['.domaine \\tan(x+1)', '-1+\\frac{\\pi}{2}+k\\pi'],
		['.domaine \\cot(x+1)', '-1+k\\pi']
	])('%s : ℝ privé des %s', (input, members) => {
		expect(latexOf(run(input))).toBe(withoutFamilies(members));
	});
});

describe('Règle d’écriture commune : la valeur sans π de la famille est la base (ADR 0047 amendé)', () => {
	it.each([
		['\\tan(x+1)+\\cot(x+1)', '-1+\\frac{k\\pi}{2}'],
		['\\tan(1-x)+\\cot(1-x)', '1+\\frac{k\\pi}{2}'],
		['\\tan(2x+1)+\\cot(2x+1)', '-\\frac{1}{2}+\\frac{k\\pi}{4}'],
		['\\tan(1-2x)+\\cot(1-2x)', '\\frac{1}{2}+\\frac{k\\pi}{4}'],
		['\\tan(3x+1)+\\cot(3x+1)', '-\\frac{1}{3}+\\frac{k\\pi}{6}'],
		['\\tan(\\frac{x}{2}+1)+\\cot(\\frac{x}{2}+1)', '-2+k\\pi']
	])('.domaine %s : ℝ privé des %s', (expression, members) => {
		expect(latexOf(run(`.domaine ${expression}`))).toBe(withoutFamilies(members));
	});

	// Les autres bases de part et d'autre de la base sans π : la réponse sans
	// décalage (−π/4 ; 0 ; π/4), décalée
	it.each([
		[
			'\\frac{1}{\\sin(x+3)\\cos(2x+6)}',
			'-3-\\frac{\\pi}{4}+k\\pi \\,;\\, -3+k\\pi \\,;\\, \\frac{\\pi}{4}-3+k\\pi'
		],
		[
			'\\frac{1}{\\sin(x-1)\\cos(2x-2)}',
			'1-\\frac{\\pi}{4}+k\\pi \\,;\\, 1+k\\pi \\,;\\, 1+\\frac{\\pi}{4}+k\\pi'
		]
	])('.domaine %s : ℝ privé des %s', (expression, members) => {
		expect(latexOf(run(`.domaine ${expression}`))).toBe(withoutFamilies(members));
	});

	it('une seule fonction garde son écriture : tan(x + 2) → −2 + π/2 + kπ', () => {
		expect(latexOf(run('.domaine \\tan(x+2)'))).toBe(withoutFamilies('-2+\\frac{\\pi}{2}+k\\pi'));
	});
});

describe('Défaut d’affichage « + − » (journal, PR 2)', () => {
	it('tan(1 − x) : 1 − π/2 + kπ, pas 1 + −π/2', () => {
		expect(latexOf(run('.domaine \\tan(1-x)'))).toBe(withoutFamilies('1-\\frac{\\pi}{2}+k\\pi'));
	});

	it('tan(1 − 2x) : 1/2 − π/4 + kπ/2', () => {
		expect(latexOf(run('.domaine \\tan(1-2x)'))).toBe(
			withoutFamilies('\\frac{1}{2}-\\frac{\\pi}{4}+\\frac{k\\pi}{2}')
		);
	});
});

describe('Refus honnêtes gardés', () => {
	it.each([
		// Une famille à côté d'un intervalle : hors chantier
		['\\tan(x)+\\sqrt{x}'],
		// Périodes sans commune mesure
		['\\frac{1}{\\sin(x)\\sin(\\pi x)}'],
		// Plus de 512 points sur la période commune
		['\\frac{1}{\\sin(x)\\sin(\\frac{x}{1000}+1)}'],
		// Un point qui ne s'écrit pas c + qπ : pas de comparaison approchée
		['\\frac{1}{(x-\\sqrt{2})\\cos(x)}']
	])('.domaine %s : refus', (expression) => {
		expect(messageOf(run(`.domaine ${expression}`))).toBe(REFUSAL);
	});
});

describe('V138 — algèbre des domaines avec une famille et des points', () => {
	it('intersect(tan, ℝ ∖ {3}) exclut 3 et les π/2 + kπ', () => {
		const domain = intersect(tanDomain(), excludePoints(UNIVERSAL_SET, [number('3')]));

		expect(domain.kind).toBe('periodic_exclusion');
		expect(containsValue(domain, 3)).toBe(false);
		expect(containsValue(domain, Math.PI / 2)).toBe(false);
		expect(containsValue(domain, 1)).toBe(true);
	});

	it('excludePoints sur un domaine périodique ajoute le point isolé', () => {
		const domain = excludePoints(tanDomain(), [number('3')]);

		expect(domain.kind === 'periodic_exclusion' && domain.isolatedPoints).toEqual([number('3')]);
		expect(containsValue(domain, 3)).toBe(false);
	});

	it('excludePoints : un point déjà dans la famille ne se redit pas', () => {
		const threeHalvesPi = divide(
			multiply(number('3'), piConstant(), 'implicit'),
			number('2'),
			'inline'
		);
		const domain = excludePoints(tanDomain(), [threeHalvesPi]);

		expect(domain).toEqual(tanDomain());
	});

	it('format texte : les points isolés d’abord, dans le même ensemble', () => {
		const domain = excludePoints(tanDomain(), [number('3')]);

		expect(formatDomainInterval(domain)).toBe('ℝ \\ {3 ; π/2 + k·π : k ∈ ℤ}');
		expect(formatDomainCondition(domain, 'x')).toBe('x ≠ 3, x ≠ π/2 + k·π, k ∈ ℤ');
	});
});

/**
 * Les lecteurs du domaine qui ne savent lire qu'une famille
 * (`singlePeriodicFamily`) : sur la nouvelle forme, ils refusent ou répondent
 * juste, jamais une réponse fausse (sondés par l'Atelier ; il n'y a pas de
 * commande `.signe` : le signe passe par `.variations` et `.résoudre … > 0`).
 */
describe('Lecteurs sur plusieurs familles ou des points isolés', () => {
	const VARIATIONS_REFUSAL =
		'Je ne sais pas encore étudier les variations de cette fonction : ses valeurs interdites ne se réduisent pas à une seule famille périodique.';

	it.each([
		['\\frac{1}{(x-1)\\cos(x)}'],
		['\\frac{1}{\\sin(x)\\cos(2x)}'],
		['\\tan(x)+\\frac{1}{x-3}']
	])('.variations %s : refus en français, pas « Je n’ai pas su lire »', (expression) => {
		expect(messageOf(run(`.variations ${expression}`))).toBe(VARIATIONS_REFUSAL);
	});

	it('.limite 1/((x − 1) cos x) en 1 : la réponse juste reste', () => {
		expect(latexOf(run('.limite \\frac{1}{(x-1)\\cos(x)} en 1'))).toBe(
			'\\text{Pas de limite en } 1 \\text{ : à gauche } -\\infty \\text{, à droite } +\\infty'
		);
	});

	it.each([
		[
			'.réciproque \\frac{1}{(x-1)\\cos(x)}',
			'Je ne sais pas calculer la réciproque de cette fonction algébriquement.'
		],
		[
			'.réciproque \\frac{1}{\\sin(x)\\cos(2x)}',
			'Je ne sais pas calculer la réciproque de cette fonction algébriquement.'
		],
		['.résoudre \\frac{1}{(x-1)\\cos(x)}>0', 'Je ne sais pas encore résoudre cette inéquation.'],
		['.résoudre \\frac{1}{\\sin(x)\\cos(2x)}>0', 'Je ne sais pas encore résoudre cette inéquation.']
	])('%s : refus', (input, message) => {
		expect(messageOf(run(input))).toBe(message);
	});

	// PR C10b-3 (Q-C10b3-3 (a)) : sans primitive connue, le repli numérique cherche
	// — et dit la vraie raison du refus, le pôle en 1
	it('.intégrer 1/((x − 1) cos x) de 0 à 1 : refus (diverge en 1)', () => {
		expect(messageOf(run('.intégrer \\frac{1}{(x-1)\\cos(x)} de 0 à 1'))).toBe(
			"L'intégrale diverge ou n'est pas définie sur [0 ; 1] : la fonction diverge en x = 1"
		);
	});

	it('une valeur interdite approchée à côté d’une famille : refus, jamais seize décimales', () => {
		// ln|x³ − 2| seul rend ℝ ∖ {α} avec α ≈ 1,26 ; à côté de tan x, refus gardé
		expect(run('.domaine \\ln(|x^3-2|)+\\tan(x)').kind).toBe('refus');
	});
});
