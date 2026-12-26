/**
 * Le diagramme en mosaïque d'un tableau croisé (chantier lois-post-bac, PR L2f ;
 * phase 0 du lot 2 § 5) : une colonne par modalité de M, de largeur
 * proportionnelle à son effectif, découpée en hauteur selon les fréquences
 * conditionnelles de L.
 */
import { describe, expect, it } from 'vitest';
import {
	buildMosaicScene as build,
	type MosaicInput,
	type MosaicScene
} from '../../utils/mosaic-scene';
import { fitBarScene } from '../../utils/stat-chart-fit';

// =============================================================================
// Constantes
// =============================================================================

/** H/F (lignes) × A/B (colonnes) : A compte 40 individus, B 60 */
const TWO_BY_TWO: MosaicInput = {
	rowsName: 'S',
	columnsName: 'R',
	rowLabels: ['H', 'F'],
	columnLabels: ['A', 'B'],
	cells: [
		[10, 30],
		[30, 30]
	]
};

// =============================================================================
// Fonctions
// =============================================================================

/** La mosaïque d'un tableau qui compte des individus */
function buildMosaicScene(input: MosaicInput): MosaicScene {
	const scene = build(input);
	if (scene === null) throw new Error('pas de mosaïque');
	return scene;
}

function widthOf(bar: { left: number; right: number }): number {
	return bar.right - bar.left;
}

describe('buildMosaicScene', () => {
	it('des colonnes de largeur proportionnelle à leur effectif', () => {
		const { chart } = buildMosaicScene(TWO_BY_TWO);
		const a = chart.bars.filter((bar) => bar.label === 'A (40)');
		const b = chart.bars.filter((bar) => bar.label === 'B (60)');
		expect(a).toHaveLength(2);
		expect(b).toHaveLength(2);
		expect(widthOf(a[0]) / widthOf(b[0])).toBeCloseTo(40 / 60, 10);
		// Les deux colonnes ne se touchent pas, et restent dans le cadre
		expect(a[0].right).toBeLessThan(b[0].left);
		expect(a[0].left).toBeGreaterThanOrEqual(0);
		expect(b[0].right).toBeLessThanOrEqual(chart.labels.length);
	});

	it('chaque colonne découpée selon les fréquences conditionnelles de L, en %', () => {
		const { chart } = buildMosaicScene(TWO_BY_TWO);
		const tiles = chart.bars.map((bar) => ({
			label: bar.label,
			layer: bar.layer,
			base: bar.base ?? 0,
			value: bar.value,
			text: bar.valueLabel
		}));
		expect(tiles).toEqual([
			{ label: 'A (40)', layer: 0, base: 0, value: 25, text: '25 %' },
			{ label: 'A (40)', layer: 1, base: 25, value: 75, text: '75 %' },
			{ label: 'B (60)', layer: 0, base: 0, value: 50, text: '50 %' },
			{ label: 'B (60)', layer: 1, base: 50, value: 50, text: '50 %' }
		]);
		expect(chart.yMax).toBe(100);
		expect(chart.ticks.map((tick) => tick.label)).toEqual(['0 %', '25 %', '50 %', '75 %', '100 %']);
		expect(chart.showValues).toBe(true);
	});

	it('les modalités de L en légende, une teinte et un motif chacune', () => {
		const { chart } = buildMosaicScene(TWO_BY_TWO);
		expect(chart.layers).toEqual([
			{ name: 'H', color: 'bleu', motif: 'plein' },
			{ name: 'F', color: 'orange', motif: 'obliques' }
		]);
		expect(chart.axisTitles).toEqual({ x: 'R', y: 'Fréquences de S (%)' });
	});

	it('les noms des colonnes au milieu de leur colonne', () => {
		const { chart } = buildMosaicScene(TWO_BY_TWO);
		const [a, b] = chart.labels;
		expect(a.text).toBe('A (40)');
		expect(a.center).toBeCloseTo((chart.bars[0].left + chart.bars[0].right) / 2, 10);
		expect(b.center).toBeCloseTo((chart.bars[2].left + chart.bars[2].right) / 2, 10);
	});

	it('la lecture, et une description pour le lecteur d’écran', () => {
		const scene = buildMosaicScene(TWO_BY_TWO);
		expect(scene.reading).toBe(
			'Si S et R étaient indépendantes, les découpes seraient à la même hauteur dans toutes les colonnes.'
		);
		expect(scene.chart.accessibleTitle).toBe('Diagramme en mosaïque');
		expect(scene.chart.description).toBe(
			'Diagramme en mosaïque de S selon R : A, 40 individus — H 25 %, F 75 % ; B, 60 individus — H 50 %, F 50 %.'
		);
		expect(scene.absent).toBeNull();
	});

	it('une case vide : pas de morceau, les autres empilés dessus', () => {
		const { chart } = buildMosaicScene({
			...TWO_BY_TWO,
			rowLabels: ['H', 'F', 'X'],
			cells: [
				[10, 0],
				[30, 30],
				[0, 30]
			]
		});
		const b = chart.bars.filter((bar) => bar.label === 'B (60)');
		expect(b.map((bar) => [bar.layer, bar.base ?? 0, bar.value])).toEqual([
			[1, 0, 50],
			[2, 50, 50]
		]);
	});

	it('un morceau trop mince n’écrit pas sa fréquence', () => {
		const { chart } = buildMosaicScene({
			...TWO_BY_TWO,
			cells: [
				[1, 30],
				[99, 30]
			]
		});
		const thin = chart.bars.find((bar) => bar.label === 'A (100)' && bar.layer === 0);
		expect(thin?.value).toBe(1);
		expect(thin?.valueLabel).toBe('');
	});

	it('une colonne sans individu : absente, nommée sous le dessin', () => {
		const scene = buildMosaicScene({
			...TWO_BY_TWO,
			columnLabels: ['A', 'C', 'B'],
			cells: [
				[10, 0, 30],
				[30, 0, 30]
			]
		});
		expect(scene.chart.labels.map((label) => label.text)).toEqual(['A (40)', 'B (60)']);
		expect(scene.absent).toBe('Sans individu, absente du dessin : C.');
	});

	it('20 modalités de L : vingt couches toutes distinctes (teinte, motif)', () => {
		const rowLabels = Array.from({ length: 20 }, (_, i) => `m${i + 1}`);
		const { chart } = buildMosaicScene({
			rowsName: 'L',
			columnsName: 'M',
			rowLabels,
			columnLabels: ['a', 'b'],
			cells: rowLabels.map(() => [1, 2])
		});
		const pairs = new Set(chart.layers?.map((layer) => `${layer.color}/${layer.motif}`));
		expect(pairs.size).toBe(20);
	});

	it('beaucoup de colonnes : les noms inclinés', () => {
		const columnLabels = Array.from({ length: 8 }, (_, i) => `c${i + 1}`);
		const { chart } = buildMosaicScene({
			rowsName: 'L',
			columnsName: 'M',
			rowLabels: ['x', 'y'],
			columnLabels,
			cells: [columnLabels.map(() => 1), columnLabels.map(() => 2)]
		});
		expect(chart.rotateLabels).toBe(true);
		expect(buildMosaicScene(TWO_BY_TWO).chart.rotateLabels).toBe(false);
	});

	it('aucun individu : pas de mosaïque', () => {
		expect(
			build({
				...TWO_BY_TWO,
				cells: [
					[0, 0],
					[0, 0]
				]
			})
		).toBeNull();
	});

	it('une première colonne étroite : son nom incliné reste dans le dessin', () => {
		const columnLabels = [
			'modalité très rare',
			...Array.from({ length: 7 }, (_, i) => `modalité ${i + 1}`)
		];
		const { chart } = buildMosaicScene({
			rowsName: 'L',
			columnsName: 'M',
			rowLabels: ['x', 'y'],
			columnLabels,
			cells: [
				columnLabels.map((_, j) => (j === 0 ? 1 : 10)),
				columnLabels.map((_, j) => (j === 0 ? 1 : 10))
			]
		});
		expect(chart.rotateLabels).toBe(true);
		const fit = fitBarScene(chart, undefined);
		const center = fit.padLeft + (chart.labels[0].center / chart.labels.length) * fit.plotWidth;
		// Le nom part du milieu de la colonne vers la gauche, à 45° (7,1 px par caractère au plus)
		expect(center - chart.labels[0].text.length * 7.1 * Math.SQRT1_2).toBeGreaterThanOrEqual(0);
	});
});
