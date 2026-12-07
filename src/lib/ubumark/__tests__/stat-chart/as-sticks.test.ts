/**
 * `asSticks` (V241) : le diagramme en bâtons de la calculatrice. Un bâton fin,
 * jamais sous 3 px ; deux séries ou des barres empilées restent des barres.
 */

import { describe, expect, it } from 'vitest';
import { parseStatChartContent } from '#lib/ubumark/parser/stat-chart-parser.ts';
import {
	asSticks,
	buildStatChartScene,
	type BarScene
} from '#lib/ubumark/utils/stat-chart-scene.ts';

function barsOf(count: number, plotWidth = 320): BarScene {
	const lines = Array.from({ length: count }, (_, i) => `${i + 1} = ${(i % 5) + 1}`);
	const node = parseStatChartContent('barres', lines.join('\n'));
	if (node.spec === null) throw new Error('bloc refusé');
	const scene = buildStatChartScene(node.spec, { locale: 'fr', plotWidth });
	if (scene.kind !== 'barres') throw new Error('pas des barres');
	return scene;
}

const widthPx = (scene: BarScene) => {
	const bar = scene.bars[0];
	return ((bar.right - bar.left) * scene.pixelSize.width) / scene.labels.length;
};

describe('asSticks', () => {
	it('trois valeurs : des bâtons fins, au centre de leur catégorie', () => {
		const bars = barsOf(3);
		const sticks = asSticks(bars);
		const center = (bar: { left: number; right: number }) => (bar.left + bar.right) / 2;
		expect(sticks.bars.map(center)).toEqual(bars.bars.map(center));
		expect(sticks.bars[0].right - sticks.bars[0].left).toBeCloseTo(0.08, 10);
	});

	it('trente valeurs sur 200 px : un bâton garde au moins 3 px', () => {
		expect(widthPx(asSticks(barsOf(30, 200)))).toBeGreaterThanOrEqual(3 - 1e-9);
	});

	it('deux séries ou des couches : les barres restent', () => {
		const bars = barsOf(3);
		const twoSeries: BarScene = { ...bars, legend: ['A', 'B'] };
		expect(asSticks(twoSeries)).toBe(twoSeries);
		const stacked: BarScene = { ...bars, layers: [] };
		expect(asSticks(stacked)).toBe(stacked);
	});
});
