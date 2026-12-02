/**
 * Barres empilées (outil 114, 1re statistiques, 5-110, 5-137) : `couches: A ; B ; C`
 * puis `2021 = 600 ; 300 ; 100` donnent des barres faites de morceaux posés l'un
 * sur l'autre, chaque couche avec sa couleur ET son motif, et une légende.
 *
 * Phase 0 validée par David le 2026-12-02 (« je te suis » sur les 5 propositions) :
 * couleurs et hachures à la fois, légende sous le dessin, `valeurs: oui` écrit
 * chaque morceau mais jamais le total, au plus 4 couches, pas de `placer:`.
 */

import { describe, it, expect } from 'vitest';
import { parseStatChartContent } from '../../parser/stat-chart-parser';
import { buildStatChartScene, type BarScene } from '../../utils/stat-chart-scene';
import { generateStatChartTypst } from '../../generators/stat-chart-typst';

// =============================================================================
// Helpers
// =============================================================================

const BLOCK = [
	'titre: Dépenses de la famille (en €)',
	'couches: Loyer ; Courses ; Loisirs',
	'2021 = 600 ; 300 ; 100',
	'2022 = 620 ; 280 ; 150',
	'2023 = 650 ; 320 ; 80'
].join('\n');

function specOf(source: string) {
	const node = parseStatChartContent('barres', source);
	if (node.spec === null) throw new Error(`erreurs inattendues : ${JSON.stringify(node.errors)}`);
	return node.spec;
}

function errorOf(source: string) {
	const node = parseStatChartContent('barres', source);
	expect(node.spec, 'le bloc devait être en erreur').toBeNull();
	return node.errors[0].message;
}

const sceneOf = (source: string, locale: 'fr' | 'en' = 'fr') =>
	buildStatChartScene(specOf(source), { locale }) as BarScene;

/** Morceaux d'une barre, de bas en haut : [couche, bas, haut] */
const pieces = (scene: BarScene, label: string) =>
	scene.bars
		.filter((b) => b.label === label)
		.map((b) => [b.layer, b.base ?? 0, (b.base ?? 0) + b.value]);

// =============================================================================
// Analyse
// =============================================================================

describe('barres empilées — analyse', () => {
	it('les couches et leurs valeurs, barre par barre ; la barre vaut le total', () => {
		const spec = specOf(BLOCK);

		expect(spec.layers?.names).toEqual(['Loyer', 'Courses', 'Loisirs']);
		expect(spec.layers?.values).toEqual([
			[600, 300, 100],
			[620, 280, 150],
			[650, 320, 80]
		]);
		expect(spec.data.map((d) => [d.label, d.value])).toEqual([
			['2021', 1000],
			['2022', 1050],
			['2023', 1050]
		]);
	});

	it('`couches:` peut venir après les données', () => {
		const spec = specOf('2021 = 1 ; 2\n2022 = 3 ; 4\ncouches: A ; B');
		expect(spec.layers?.values).toEqual([
			[1, 2],
			[3, 4]
		]);
	});

	it('une couche à 0 est permise', () => {
		expect(specOf('couches: A ; B\nX = 0 ; 5\nY = 3 ; 0').layers?.values).toEqual([
			[0, 5],
			[3, 0]
		]);
	});

	it('des pourcentages qui font 100 % par barre', () => {
		const spec = specOf('couches: Prêts ; Ventes\n2021 = 30 % ; 70 %\n2022 = 25 % ; 75 %');
		expect(spec.unit).toBe('pourcentages');
		expect(spec.layers?.values).toEqual([
			[30, 70],
			[25, 75]
		]);
	});

	it('un diagramme ordinaire n’a pas de couches', () => {
		expect(specOf('Football = 12\nDanse = 7').layers ?? null).toBeNull();
	});
});

describe('barres empilées — refus', () => {
	it('autant de nombres que de couches, sinon le dire', () => {
		expect(errorOf(`${BLOCK}\n2024 = 600 ; 300`)).toBe(
			'Ligne 6 : 2024 : 3 nombres attendus (Loyer ; Courses ; Loisirs), 2 reçus'
		);
	});

	it('une seule couche : un diagramme ordinaire', () => {
		expect(errorOf('couches: Loyer\n2021 = 600')).toMatch(/au moins deux couches/);
	});

	it('au plus 4 couches', () => {
		expect(errorOf('couches: A ; B ; C ; D ; E\nX = 1 ; 1 ; 1 ; 1 ; 1')).toMatch(
			/au plus 4 couches/
		);
	});

	it('plusieurs nombres sans `couches:`', () => {
		expect(errorOf('2021 = 600 ; 300')).toMatch(/couches:/);
	});

	it('une ligne à un seul nombre parmi des couches', () => {
		expect(errorOf('couches: A ; B\nX = 1 ; 2\nY = 3')).toBe(
			'Ligne 3 : Y : 2 nombres attendus (A ; B), 1 reçu'
		);
	});

	it('effectifs et pourcentages mélangés', () => {
		expect(errorOf('couches: A ; B\nX = 10 % ; 2')).toMatch(/mélangés/);
	});

	it('des pourcentages qui ne font pas 100 % sur une barre', () => {
		expect(errorOf('couches: A ; B\nX = 30 % ; 60 %')).toMatch(/X.*90 %.*100 %/);
	});

	it('pas avec `placer:`, `données:`, `indicateurs:`, `afficher:`', () => {
		expect(errorOf('couches: A ; B\nX = 1 ; 2\naxe: 0 à 10\nplacer: X')).toMatch(/couches/);
		expect(errorOf('couches: A ; B\ndonnées: 1 ; 2 ; 2')).toMatch(/couches/);
		expect(errorOf('couches: A ; B\n1 = 1 ; 2\nindicateurs: moyenne')).toMatch(/couches/);
		expect(errorOf('couches: A ; B\nX = 1 ; 2\nafficher: fréquences')).toMatch(/couches|séries/);
	});

	it('`couches:` réservée aux barres', () => {
		const node = parseStatChartContent('circulaire', 'couches: A ; B\nX = 1');
		expect(node.spec).toBeNull();
	});
});

// =============================================================================
// Scène
// =============================================================================

describe('barres empilées — scène', () => {
	it('chaque barre faite de ses morceaux, posés l’un sur l’autre de bas en haut', () => {
		const scene = sceneOf(BLOCK);

		expect(pieces(scene, '2023')).toEqual([
			[0, 0, 650],
			[1, 650, 970],
			[2, 970, 1050]
		]);
		// Les morceaux d'une barre ont la même largeur, au centre de la bande
		const [a, b] = scene.bars.filter((bar) => bar.label === '2021');
		expect([a.left, a.right]).toEqual([b.left, b.right]);
		expect(scene.labels.map((l) => l.text)).toEqual(['2021', '2022', '2023']);
	});

	it('l’axe monte jusqu’au total le plus haut', () => {
		expect(sceneOf(BLOCK).yMax).toBeGreaterThanOrEqual(1050);
	});

	it('une couche à 0 : pas de morceau, la légende la garde', () => {
		const scene = sceneOf('couches: A ; B\nX = 0 ; 5\nY = 3 ; 2');
		expect(pieces(scene, 'X')).toEqual([[1, 0, 5]]);
		expect(scene.layers?.map((l) => l.name)).toEqual(['A', 'B']);
	});

	it('chaque couche a sa couleur et son motif, tous différents', () => {
		const layers = sceneOf(BLOCK).layers!;
		expect(new Set(layers.map((l) => l.color)).size).toBe(3);
		expect(new Set(layers.map((l) => l.motif)).size).toBe(3);
		expect(layers[0]).toMatchObject({ color: 'bleu', motif: 'plein' });
	});

	it('`couleur:` donne la couleur de la première couche', () => {
		const layers = sceneOf(`${BLOCK}\ncouleur: vert`).layers!;
		expect(layers[0].color).toBe('vert');
		expect(new Set(layers.map((l) => l.color)).size).toBe(3);
	});

	it('`valeurs: oui` : la valeur de chaque morceau, jamais le total', () => {
		const scene = sceneOf(`${BLOCK}\nvaleurs: oui`);
		expect(scene.bars.filter((b) => b.label === '2023').map((b) => b.valueLabel)).toEqual([
			'650',
			'320',
			'80'
		]);
		expect(scene.bars.map((b) => b.valueLabel)).not.toContain('1 050');
	});

	it('la description accessible lit chaque couche, barre par barre', () => {
		expect(sceneOf(BLOCK).description).toContain('2023 — Loyer 650, Courses 320, Loisirs 80');
	});

	it('un diagramme ordinaire n’a ni couches ni morceaux', () => {
		const scene = sceneOf('Football = 12\nDanse = 7');
		expect(scene.layers ?? null).toBeNull();
		expect(scene.bars.every((b) => b.base === undefined && b.layer === undefined)).toBe(true);
	});
});

// =============================================================================
// PDF
// =============================================================================

describe('barres empilées — PDF', () => {
	it('un rectangle par morceau, du bas au haut de la couche', () => {
		const typst = generateStatChartTypst(parseStatChartContent('barres', BLOCK));
		// 3 barres × 3 couches
		expect(typst.match(/\/\/ couche/g)).toHaveLength(9);
	});

	it('les motifs des couches et une légende avec chaque nom', () => {
		const typst = generateStatChartTypst(parseStatChartContent('barres', BLOCK));
		expect(typst).toContain('tiling');
		expect(typst).toContain('// légende des couches');
		for (const name of ['Loyer', 'Courses', 'Loisirs']) expect(typst).toContain(name);
	});
});

// =============================================================================
// Revue de la PR
// =============================================================================

describe('barres empilées — revue', () => {
	it('des pourcentages décimaux qui font 100 % tiennent sous `axe: 0 à 100`', () => {
		// 2,2 + 85,9 + 11,9 fait 100,00000000000001 en flottant
		const spec = specOf(
			'axe: 0 à 100, de 10 en 10\ncouches: A ; B ; C\nX = 2,2 % ; 85,9 % ; 11,9 %'
		);
		expect(spec.data[0].value).toBe(100);
	});

	it('un morceau trop mince n’écrit pas sa valeur (elle chevaucherait la voisine)', () => {
		const scene = sceneOf('couches: A ; B ; C\nX = 1000 ; 1 ; 1\nvaleurs: oui');
		expect(scene.bars.map((b) => b.valueLabel)).toEqual(['1000', '', '']);
	});

	it('PDF : la légende dans le même bloc insécable que le dessin', () => {
		const typst = generateStatChartTypst(parseStatChartContent('barres', BLOCK));
		const block = typst.slice(typst.indexOf('#block(breakable: false'));
		expect(block).toContain('// légende des couches');
		expect(block.trimEnd().endsWith(']')).toBe(true);
	});
});
