/**
 * `.poisson`, `.student`, `.khideux` dans l'Atelier et dans `pnpm math`
 * (chantier lois-post-bac, PR L1b ; phase 0 : `docs/wip/lois-post-bac-phase0-lot1.md`
 * § 1, Q-L1-1) : la commande écrit le bloc ```loi, la loi est retenue, `P(X ⩽ 4)`
 * et `E(X)` tapés seuls la relisent ; les refus du bloc, sans « Ligne N : ».
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import { commandCatalog } from '../commands';
import { createSession, runLine } from '#lib/math-terminal/session.ts';
import type { LawScene } from '#lib/ubumark/utils/stat-chart-scene.ts';

function session(): CalcSession {
	return { atelier: new Atelier(), engine: new WebReplEngine() };
}

/** La dernière réponse : le texte, ou « REFUS: … », et le dessin */
function atelier(...lines: string[]) {
	const made = session();
	let result = runInput(made, lines[0]);
	for (const line of lines.slice(1)) result = runInput(made, line);
	if (result.kind === 'refus') return { text: `REFUS: ${result.message}`, chart: undefined };
	if (result.kind !== 'commande' && result.kind !== 'calcul')
		throw new Error(`reçu ${result.kind}`);
	return {
		text: result.output,
		chart: 'chart' in result ? (result.chart as LawScene | undefined) : undefined
	};
}

function terminal(...lines: string[]): string {
	const made = createSession();
	let text = '';
	for (const line of lines) text = runLine(made, line).text;
	return text;
}

describe('les trois commandes dans l’Atelier', () => {
	it('.poisson X 3 : la phrase, les bâtons, E, V, σ', () => {
		const { text, chart } = atelier('.poisson X 3');
		expect(text).toBe('X suit P(3)');
		expect(chart?.indicators).toEqual(['E(X) = 3', 'V(X) = 3', 'σ(X) ≈ 1,73']);
		expect(chart?.chart?.bars).toHaveLength(11);
	});

	it('.poisson avec ses probabilités et jusqu’à', () => {
		const { chart } = atelier('.poisson X 3 P(X = 2) ; jusqu’à 15');
		expect(chart?.indicators.at(-1)).toBe('P(X = 2) ≈ 0,224');
		expect(chart?.values).toHaveLength(17);
	});

	it('.student T 10 : la courbe, V = 5/4', () => {
		const { text, chart } = atelier('.student T 10 P(T ⩽ 2,228)');
		expect(text).toBe('T suit T(10)');
		expect(chart?.indicators).toEqual([
			'E(T) = 0',
			'V(T) = 5/4 = 1,25',
			'σ(T) ≈ 1,12',
			'P(T ⩽ 2,228) ≈ 0,975'
		]);
		expect(chart?.densityChart).toBeDefined();
	});

	it('.khideux K 4 : la courbe, E = 4, V = 8', () => {
		const { text, chart } = atelier('.khideux K 4');
		expect(text).toBe('K suit χ²(4)');
		expect(chart?.indicators).toEqual(['E(K) = 4', 'V(K) = 8', 'σ(K) ≈ 2,83']);
	});

	it('la loi retenue : P(…) et E(…) tapés seuls la relisent', () => {
		expect(atelier('.poisson X 3', 'P(X ⩽ 4)').text).toBe('P(X ⩽ 4) ≈ 0,815');
		expect(atelier('.student T 1', 'E(T)').text).toBe('E(T) n’existe pas pour ν ⩽ 1');
		expect(atelier('.khideux K 4', 'P(K > 100)').text).toBe('P(K > 100) ≈ 9,8 × 10⁻²¹');
		expect(atelier('.normale Y 0 1', 'P(Y ⩽ 8)').text).toBe(
			'P(Y ⩽ 8) ≈ 1 (l’événement contraire a une probabilité ≈ 6,2 × 10⁻¹⁶)'
		);
	});

	it('ν non entier accepté ; un paramètre valué compte', () => {
		expect(atelier('.student T 12,4 P(T > 2)').chart?.indicators.at(-1)).toBe('P(T > 2) ≈ 0,034');
		expect(atelier('m = 10', '.student T m').text).toBe('T suit T(10)');
	});

	it('la binomiale jusqu’à n = 1 000 000', () => {
		const { text, chart } = atelier('.binomiale X 2000 0,5 P(X ⩽ 1000)');
		expect(text).toBe('X suit B(2000 ; 0,5)');
		expect(chart?.indicators.at(-1)).toBe('P(X ⩽ 1000) ≈ 0,509');
		expect(atelier('.binomiale X 1000001 0,5').text).toBe('REFUS: B(n ; p) : n au plus 1 000 000');
	});

	it('refus : paramètre, option inconnue, lettre prise', () => {
		expect(atelier('.poisson X -2').text).toBe('REFUS: P(λ) : λ est un nombre strictement positif');
		expect(atelier('.student T 0').text).toBe('REFUS: T(ν) : ν est un nombre strictement positif');
		expect(atelier('.khideux K 2000000').text).toBe('REFUS: χ²(ν) : ν au plus 1 000 000');
		expect(atelier('.student T 10 jusqu’à 5').text).toMatch(/^REFUS: « jusqu’à 5 » : écrire/);
		expect(atelier('.poisson x 3').text).toBe(
			'REFUS: La variable s’écrit en majuscule : .poisson X 3'
		);
		expect(atelier('L = 1 ; 2', '.poisson L 3').text).toMatch(/^REFUS: L est déjà/);
	});

	it('`X suit P(3)` recopié : la commande à taper', () => {
		expect(atelier('X suit P(3)').text).toBe(
			'REFUS: « X suit P(3) » est ce que répond la console : pour définir la loi, tape .poisson X 3'
		);
	});

	it('le catalogue : rubrique probabilités, noms français', () => {
		const names = commandCatalog(new WebReplEngine())
			.filter((command) => command.section === 'probabilites')
			.map((command) => command.french);
		expect(names).toEqual(expect.arrayContaining(['poisson', 'student', 'khideux']));
	});
});

describe('dans pnpm math', () => {
	it('la phrase et les lignes du dessin', () => {
		expect(terminal('.khideux K 4 P(K ⩽ 9,488)')).toBe(
			'K suit χ²(4)\nE(K) = 4\nV(K) = 8\nσ(K) ≈ 2,83\nP(K ⩽ 9,488) ≈ 0,950'
		);
		expect(terminal('.poisson X 3', 'P(X > 30)')).toBe('P(X > 30) ≈ 4,1 × 10⁻²¹');
	});
});
