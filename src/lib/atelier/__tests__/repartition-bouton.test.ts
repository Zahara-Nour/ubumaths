/**
 * Le bouton « Répartition » de l'Atelier (chantier lois-post-bac, PR L1f-b ;
 * phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md` § 6f) : chaque commande
 * d'une loi qui se dessine porte F, repliée (`cdfHidden`) — sauf `.uniforme` et
 * `.exponentielle`, qui la montraient déjà. Les lignes écrites ne changent pas.
 * Pas de F quand elle ne se dessine pas (B(100 ; 0,3), loi donnée par un tableau).
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import type { LawScene } from '#lib/ubumark/utils/stat-chart-scene.ts';

function chartOf(...lines: string[]): LawScene {
	const made: CalcSession = { atelier: new Atelier(), engine: new WebReplEngine() };
	let result = runInput(made, lines[0]);
	for (const line of lines.slice(1)) result = runInput(made, line);
	if (result.kind !== 'commande' || !('chart' in result) || result.chart === undefined) {
		throw new Error(`pas de dessin : ${JSON.stringify(result)}`);
	}
	return result.chart as LawScene;
}

describe('F repliée, montrée par le bouton', () => {
	it.each([
		['.normale Y 0 1'],
		['.binomiale X 10 0,5'],
		['.uniforme D 1 6'],
		['.géométrique G 0,2'],
		['.poisson N 3'],
		['.student T 10'],
		['.khideux K 4']
	])('%s : F calculée, repliée, avec son curseur', (command) => {
		const chart = chartOf(command);
		expect(chart.cdfChart).toBeDefined();
		expect(chart.cdfChart!.cursor).toBeDefined();
		expect(chart.cdfHidden).toBe(true);
	});

	it.each([['.uniforme U [0 ; 3]'], ['.exponentielle T 0,5']])(
		'%s : F montrée d’emblée, comme avant',
		(command) => {
			const chart = chartOf(command);
			expect(chart.cdfChart).toBeDefined();
			expect(chart.cdfHidden).toBeUndefined();
		}
	);

	it('les lignes ne changent pas : .normale Y 0 1 P(Y ⩽ 1,2)', () => {
		const chart = chartOf('.normale Y 0 1 P(Y ⩽ 1,2)');
		expect(chart.indicators).toEqual(['E(Y) = 0', 'V(Y) = 1', 'σ(Y) = 1', 'P(Y ⩽ 1,2) ≈ 0,885']);
	});

	it('somme de deux dés : F repliée aussi', () => {
		const chart = chartOf('.uniforme X 1 6', '.uniforme Y 1 6', 'S = X + Y');
		expect(chart.cdfChart?.steps).toHaveLength(12);
		expect(chart.cdfHidden).toBe(true);
	});
});

describe('pas de F', () => {
	it('B(100 ; 0,3) : ni bâtons ni escalier', () => {
		const chart = chartOf('.binomiale X 100 0,3');
		expect(chart.cdfChart).toBeUndefined();
		expect(chart.cdfHidden).toBeUndefined();
	});
});
