/**
 * Les poignées de l'aire (chantier lois-post-bac, PR L1g ; phase 0 :
 * `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md` § 6g, validée le 2026-12-06) :
 * posées par les commandes de loi sur la première probabilité de la ligne,
 * jamais dans un bloc de fiche (Q-L1-6). Le geste : pas rond (un millième de la
 * largeur), aimanté aux entiers, une poignée ne passe pas l'autre ; l'événement
 * réécrit et sa probabilité écrite comme tapée.
 *
 * Valeurs de référence : Φ(2) − Φ(1,25) = 0,0828996 ; 2Φ(1,5) − 1 = 0,8663856 ;
 * B(10 ; 0,5) : P(2 ⩽ X ⩽ 6) = 837/1024 = 0,8173828 (écrite « ≈ 0,817 », comme tapée).
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import type { LawScene } from '#lib/ubumark/utils/stat-chart-scene.ts';
import { buildStatChartScene } from '#lib/ubumark/utils/stat-chart-scene.ts';
import { parseStatChartContent } from '#lib/ubumark/parser/stat-chart-parser.ts';
import {
	handleBars,
	handleDensity,
	handleEventText,
	handleMarks,
	handleProbability,
	inHandleEvent,
	moveHandle,
	stepHandle,
	type LawHandles
} from '#lib/ubumark/utils/law-handles.ts';

function chartOf(...lines: string[]): LawScene {
	const made: CalcSession = { atelier: new Atelier(), engine: new WebReplEngine() };
	let result = runInput(made, lines[0]);
	for (const line of lines.slice(1)) result = runInput(made, line);
	if (result.kind !== 'commande' || !('chart' in result) || result.chart === undefined) {
		throw new Error(`pas de dessin : ${JSON.stringify(result)}`);
	}
	return result.chart as LawScene;
}

function handlesOf(...lines: string[]): LawHandles {
	const handles = chartOf(...lines).handles;
	expect(handles).toBeDefined();
	return handles!;
}

describe('où sont les poignées', () => {
	it('.normale Y 0 1 P(1 ⩽ Y ⩽ 2) : deux poignées, en 1 et en 2', () => {
		const handles = handlesOf('.normale Y 0 1 P(1 ⩽ Y ⩽ 2)');
		expect(handles.head).toBe('Y ~ N(0 ; 1)');
		expect(handles.start).toEqual([1, 2]);
		expect(handleMarks(handles, handles.start).map((m) => [m.role, m.x])).toEqual([
			['low', 1],
			['high', 2]
		]);
	});

	it('nombre écrit avec un point : P(Y ⩽ 1.5)', () => {
		expect(handlesOf('.normale Y 0 1 P(Y ⩽ 1.5)').start).toEqual([1.5]);
	});

	it('sur la PREMIÈRE probabilité de la ligne (celle de l’aire)', () => {
		const handles = handlesOf('.normale Y 0 1 P(Y ⩽ 1) ; P(0 ⩽ Y ⩽ 2)');
		expect(handles.event).toEqual({ kind: 'below', op: '⩽' });
		expect(handles.start).toEqual([1]);
	});

	it('une seule poignée : P(Y ⩽ 2), P(Y > 2), P(X = 3)', () => {
		expect(handleMarks(handlesOf('.normale Y 0 1 P(Y ⩽ 2)'), [2])[0].role).toBe('high');
		expect(handleMarks(handlesOf('.normale Y 0 1 P(Y > 2)'), [2])[0].role).toBe('low');
		const point = handlesOf('.binomiale X 10 0,5 P(X = 3)');
		expect(handleMarks(point, [3])).toEqual([{ index: 0, x: 3, role: 'point', name: 'valeur' }]);
	});

	it.each([
		['.normale Y 0 1', 'aucune probabilité'],
		['.normale Y 0 1 P(Y > 1 | Y > 0)', 'conditionnelle'],
		['.normale Y 0 1 P(Y = 1)', 'aire nulle'],
		['.normale Y 0 1 P(Y ⩽ 8)', 'borne hors du dessin'],
		['.binomiale X 100 0,3 P(X ⩽ 30)', 'pas de bâtons']
	])('%s : pas de poignée (%s)', (command) => {
		expect(chartOf(command).handles).toBeUndefined();
	});

	it('un quantile : pas de poignée (l’aire est la réponse)', () => {
		expect(chartOf('.normale Y 0 1 P(Y ⩽ ?) = 0,95').handles).toBeUndefined();
	});

	it('deux lois superposées (approximation) : pas de poignée', () => {
		const chart = chartOf('.binomiale X 30 0,4 P(X ⩽ 12)', '.approcher X par N');
		expect(chart.handles).toBeUndefined();
	});

	it('un bloc de fiche : jamais de poignée (Q-L1-6)', () => {
		const node = parseStatChartContent(
			'loi',
			'Y ~ N(0 ; 1)\ndiagramme: oui\nprobabilités: P(1 ⩽ Y ⩽ 2)'
		);
		const scene = buildStatChartScene(node.spec!, { locale: 'fr' }) as LawScene;
		expect(scene.densityChart?.area).not.toBeNull();
		expect(scene.handles).toBeUndefined();
	});
});

describe('le geste, loi à densité', () => {
	const handles = handlesOf('.normale Y 0 1 P(1 ⩽ Y ⩽ 2)');
	const [low, high] = handleMarks(handles, handles.start);

	it('pas d’un centième pour N(0 ; 1) : 1,96 s’atteint', () => {
		expect(handles.stops).toMatchObject({ kind: 'grid', step: 0.01 });
		expect(moveHandle(handles, [1, 2], high, 1.9612)).toEqual([1, 1.96]);
	});

	it('glisser la borne gauche jusqu’à 1,25 : l’événement et sa probabilité', () => {
		const values = moveHandle(handles, [1, 2], low, 1.2501);
		expect(values).toEqual([1.25, 2]);
		expect(handleEventText(handles, values)).toBe('P(1,25 ⩽ Y ⩽ 2)');
		expect(handleProbability(handles, values)).toBe('P(1,25 ⩽ Y ⩽ 2) ≈ 0,083');
	});

	it('aimantée à l’entier quand on passe près', () => {
		expect(moveHandle(handles, [1, 2], low, 0.98)[0]).toBe(1);
		expect(moveHandle(handles, [1, 2], low, 0.7)[0]).toBe(0.7);
	});

	it('une poignée ne passe pas l’autre ; elle s’arrête au bord', () => {
		expect(moveHandle(handles, [1, 2], low, 3)).toEqual([2, 2]);
		expect(moveHandle(handles, [1, 2], high, 0)).toEqual([1, 1]);
		const stops = handles.stops as { min: number; max: number };
		expect(moveHandle(handles, [1, 2], low, -50)[0]).toBe(stops.min);
	});

	it('nombres négatifs écrits comme tapés', () => {
		expect(handleEventText(handles, [-1.5, 2])).toBe('P(-1,5 ⩽ Y ⩽ 2)');
		expect(handleProbability(handles, [-1.5, 2])).toMatch(/^P\(−1,5 ⩽ Y ⩽ 2\) ≈ 0,91/);
	});

	it('au clavier : un pas, dix pas, jusqu’à l’autre poignée', () => {
		expect(stepHandle(handles, [1, 2], low, 'next')).toEqual([1.01, 2]);
		expect(stepHandle(handles, [1, 2], low, 'next-page')).toEqual([1.1, 2]);
		expect(stepHandle(handles, [1, 2], low, 'last')).toEqual([2, 2]);
		expect(stepHandle(handles, [1, 2], high, 'previous')).toEqual([1, 1.99]);
	});

	it('au clavier, depuis une borne hors du pas : le premier pas dans le sens voulu', () => {
		const odd = handlesOf('.normale Y 0 1 P(Y ⩽ 1,955)');
		const [mark] = handleMarks(odd, odd.start);
		expect(stepHandle(odd, [1.955], mark, 'next')).toEqual([1.96]);
		expect(stepHandle(odd, [1.955], mark, 'previous')).toEqual([1.95]);
	});

	it('l’aire suit les poignées', () => {
		const chart = chartOf('.normale Y 0 1 P(1 ⩽ Y ⩽ 2)').densityChart!;
		const area = handleDensity(chart, handles, [1.25, 2]).area!;
		expect(area[0]).toEqual({ x: 1.25, y: 0 });
		expect(area.at(-1)).toEqual({ x: 2, y: 0 });
	});
});

describe('valeur absolue : deux poignées en miroir', () => {
	const handles = handlesOf('.normale Y 0 1 P(|Y| ⩽ 1,96)');

	it('glisser une poignée, l’autre suit', () => {
		const [left, right] = handleMarks(handles, handles.start);
		expect([left.x, right.x]).toEqual([-1.96, 1.96]);
		const values = moveHandle(handles, handles.start, right, 1.5);
		expect(handleMarks(handles, values).map((m) => m.x)).toEqual([-1.5, 1.5]);
		expect(handleEventText(handles, values)).toBe('P(|Y| ⩽ 1,5)');
		expect(handleProbability(handles, values)).toBe('P(|Y| ⩽ 1,5) ≈ 0,866');
		expect(moveHandle(handles, handles.start, left, -1)).toEqual([1]);
	});

	it('au clavier : Début / Fin vers le centre ou vers le bord, selon la poignée', () => {
		const [left, right] = handleMarks(handles, handles.start);
		expect(stepHandle(handles, handles.start, right, 'first')).toEqual([0]);
		expect(stepHandle(handles, handles.start, left, 'last')).toEqual([0]);
		const edge = stepHandle(handles, handles.start, right, 'last')[0];
		expect(stepHandle(handles, handles.start, left, 'first')).toEqual([edge]);
		expect(edge).toBeGreaterThan(1.96);
	});

	it('centre écrit gardé : P(|Y − 2| ⩽ 1)', () => {
		const shifted = handlesOf('.normale Y 2 1 P(|Y - 2| ⩽ 1)');
		const [, right] = handleMarks(shifted, shifted.start);
		expect(right.x).toBe(3);
		const values = moveHandle(shifted, shifted.start, right, 3.5);
		expect(handleEventText(shifted, values)).toBe('P(|Y - 2| ⩽ 1,5)');
		expect(handleProbability(shifted, values)).toBe('P(|Y − 2| ⩽ 1,5) ≈ 0,866');
	});

	it('P(|Y| > a) : les deux queues coloriées', () => {
		const tails = handlesOf('.normale Y 0 1 P(|Y| > 1)');
		const chart = chartOf('.normale Y 0 1 P(|Y| > 1)').densityChart!;
		const area = handleDensity(chart, tails, [1.5]).area!;
		expect(area.filter((p) => p.y === 0).map((p) => p.x)).toEqual([
			chart.xMin,
			-1.5,
			1.5,
			chart.xMax
		]);
	});
});

describe('loi discrète : d’un bâton à l’autre', () => {
	const handles = handlesOf('.binomiale X 10 0,5 P(2 ⩽ X ⩽ 5)');
	const [, high] = handleMarks(handles, handles.start);

	it('la poignée saute au bâton le plus proche ; probabilité comme tapée', () => {
		const values = moveHandle(handles, [2, 5], high, 6.4);
		expect(values).toEqual([2, 6]);
		expect(handleProbability(handles, values)).toBe(
			chartOf('.binomiale X 10 0,5 P(2 ⩽ X ⩽ 6)').indicators.at(-1)
		);
	});

	it('les bâtons comptés en couleur, les autres en gris', () => {
		const bars = handleBars(chartOf('.binomiale X 10 0,5').chart!, handles, [2, 6]).bars;
		expect(bars.filter((b) => b.highlighted).map((b) => b.label)).toEqual([
			'2',
			'3',
			'4',
			'5',
			'6'
		]);
	});

	it('signes gardés : P(2 < X ⩽ 5) compte 3, 4, 5', () => {
		const strict = handlesOf('.binomiale X 10 0,5 P(2 < X ⩽ 5)');
		expect(inHandleEvent(strict, [2, 5], 2)).toBe(false);
		expect(inHandleEvent(strict, [2, 5], 3)).toBe(true);
		expect(handleEventText(strict, [3, 5])).toBe('P(3 < X ⩽ 5)');
	});

	it('au clavier : bâton suivant, Début, Fin', () => {
		expect(stepHandle(handles, [2, 5], high, 'next')).toEqual([2, 6]);
		expect(stepHandle(handles, [2, 5], high, 'last')).toEqual([2, 10]);
		const [low] = handleMarks(handles, [2, 5]);
		expect(stepHandle(handles, [2, 5], low, 'first')).toEqual([0, 5]);
	});

	it('loi géométrique : la borne au-delà des bâtons dessinés n’a pas de poignée', () => {
		const geo = handlesOf('.géométrique G 0,2 P(2 ⩽ G ⩽ 40)');
		expect(geo.movable).toEqual([true, false]);
		expect(handleMarks(geo, geo.start).map((m) => m.role)).toEqual(['low']);
	});
});
