/**
 * Échelle choisie par l'élève (` ```barres ` + `axe: à choisir`, chantier
 * `docs/archive/wip/reponses-a-placer-progress.md` § 24, 25)
 *
 * L'axe a 10 graduations sans nombres ; l'élève choisit ce que vaut une
 * graduation parmi 1, 2, 5, 10, puis construit toutes les barres. Juste : la
 * plus petite échelle où toutes les barres rentrent.
 */

import { describe, it, expect } from 'vitest';
import { parseStatChartContent } from '../../parser/stat-chart-parser';
import { buildStatChartScene, type BarScene } from '../../utils/stat-chart-scene';
import { generateStatChartTypst } from '../../generators/stat-chart-typst';
import {
	adaptedScale,
	barsCaseCount,
	scaleAxis,
	barSnap,
	barValueAt,
	scaleMistake,
	scaleOfAnswer,
	scaleSnap,
	scaleStepsFor
} from '../../utils/barres-placer';

// =============================================================================
// Helpers
// =============================================================================

function nodeOf(...lines: string[]) {
	return parseStatChartContent('barres', lines.join('\n'));
}

function specOf(...lines: string[]) {
	const node = nodeOf(...lines);
	if (node.spec === null) throw new Error(`erreurs inattendues : ${JSON.stringify(node.errors)}`);
	return node.spec;
}

function messagesOf(...lines: string[]) {
	const node = nodeOf(...lines);
	expect(node.spec, 'le bloc devait être en erreur').toBeNull();
	return node.errors.map((e) => e.message);
}

const VILLES = ['axes: Ville ; Élèves', 'Alphaville = 42', 'Bêtaville = 35', 'Gammaville = 18'];

// =============================================================================
// Parseur
// =============================================================================

describe('axe: à choisir — lu', () => {
	it('échelle à choisir, pas d’axe écrit', () => {
		const spec = specOf(...VILLES, 'axe: à choisir', 'placer: toutes');
		expect(spec.chooseScale).toBe(true);
		expect(spec.axis).toBeNull();
		expect(spec.toPlace).toEqual([0, 1, 2]);
	});

	it('casse et espaces indifférents', () => {
		expect(specOf(...VILLES, 'axe:  À Choisir ', 'placer: toutes').chooseScale).toBe(true);
	});

	it('axe écrit : pas d’échelle à choisir', () => {
		expect(specOf(...VILLES, 'axe: 0 à 50, de 5 en 5', 'placer: toutes').chooseScale).toBe(false);
	});
});

describe('axe: à choisir — refusé', () => {
	it('sans placer:', () => {
		expect(messagesOf(...VILLES, 'axe: à choisir').join(' ')).toMatch(
			/axe : à choisir seulement avec placer: toutes/
		);
	});

	it('quelques barres seulement : sans échelle, les barres dessinées n’ont pas de hauteur', () => {
		expect(messagesOf(...VILLES, 'axe: à choisir', 'placer: Gammaville').join(' ')).toMatch(
			/axe : à choisir seulement avec placer: toutes/
		);
	});

	it('une barre au-delà de 1000 : aucune échelle ne rentre', () => {
		const messages = messagesOf('A = 1200', 'B = 300', 'axe: à choisir', 'placer: toutes');
		expect(messages.join(' ')).toMatch(/la barre A \(1200\) dépasse 1000/);
	});

	it('une barre hors du pas de l’échelle juste : inatteignable', () => {
		const messages = messagesOf('A = 343', 'B = 520', 'axe: à choisir', 'placer: toutes');
		expect(messages.join(' ')).toMatch(
			/avec une graduation de 100, les barres vont de 10 en 10 : la barre A \(343\) est impossible à construire/
		);
	});
});

describe('axe: à choisir — grandes données (outil 36)', () => {
	const CANTINES = [
		'axes: Jour ; Repas',
		'lundi = 340',
		'mardi = 520',
		'jeudi = 760',
		'vendredi = 410'
	];

	it('données jusqu’à 1 000 : lu, échelle juste 100', () => {
		const spec = specOf(...CANTINES, 'axe: à choisir', 'placer: toutes');
		expect(spec.chooseScale).toBe(true);
		expect(adaptedScale(spec.data.map((d) => d.value))).toBe(100);
	});

	it('échelle 25 : données multiples de 5', () => {
		expect(specOf('A = 245', 'B = 130', 'axe: à choisir', 'placer: toutes').chooseScale).toBe(true);
		expect(messagesOf('A = 243', 'B = 130', 'axe: à choisir', 'placer: toutes').join(' ')).toMatch(
			/de 5 en 5/
		);
	});

	it('échelle 20 : données paires', () => {
		expect(specOf('A = 198', 'B = 130', 'axe: à choisir', 'placer: toutes').chooseScale).toBe(true);
		expect(messagesOf('A = 197', 'B = 130', 'axe: à choisir', 'placer: toutes').join(' ')).toMatch(
			/de 2 en 2/
		);
	});

	it('axe écrit avec placer: reste limité à 100', () => {
		expect(
			messagesOf('A = 340', 'B = 50', 'axe: 0 à 400, de 50 en 50', 'placer: toutes').join(' ')
		).toMatch(/axe jusqu’à 100 au plus/);
	});
});

// =============================================================================
// Scène et PDF : l'axe muet
// =============================================================================

describe('scène d’une échelle à choisir', () => {
	it('10 graduations sans nombres', () => {
		const spec = specOf(...VILLES, 'axe: à choisir', 'placer: toutes');
		const scene = buildStatChartScene(spec) as BarScene;
		expect(scene.ticks).toHaveLength(11);
		expect(scene.ticks.every((t) => t.label === '')).toBe(true);
	});

	it('échelle choisie : l’axe se numérote', () => {
		const spec = specOf(...VILLES, 'axe: à choisir', 'placer: toutes');
		const scene = buildStatChartScene({ ...spec, axis: scaleAxis(5) }) as BarScene;
		expect(scene.yMax).toBe(50);
		expect(scene.ticks.map((t) => t.label).slice(0, 3)).toEqual(['0', '5', '10']);
	});

	it('PDF : axe muet, aucune barre, la ligne de l’échelle à écrire', () => {
		const typst = generateStatChartTypst(nodeOf(...VILLES, 'axe: à choisir', 'placer: toutes'));
		expect(typst.match(/\/\/ barre\n/g)).toBeNull();
		expect(typst).not.toContain('[50]');
		expect(typst).toContain('Une graduation vaut');
	});
});

// =============================================================================
// Calcul pur
// =============================================================================

describe('échelle — calcul pur', () => {
	it('les choix selon les données : 1, 2, 5, 10 jusqu’à 100, puis 10, 20, 25, 50, 100', () => {
		expect([...scaleStepsFor([42, 100])]).toEqual([1, 2, 5, 10]);
		expect([...scaleStepsFor([42, 101])]).toEqual([10, 20, 25, 50, 100]);
		expect([...scaleStepsFor([])]).toEqual([1, 2, 5, 10]);
		expect(scaleAxis(2)).toEqual({ max: 20, step: 2 });
		expect(scaleAxis(25)).toEqual({ max: 250, step: 25 });
	});

	it('scaleSnap : le pas des barres selon l’échelle', () => {
		expect([1, 2, 5, 10, 20, 25, 50, 100].map(scaleSnap)).toEqual([1, 1, 1, 1, 2, 5, 5, 10]);
	});

	it('barSnap : le plus fin du pas choisi et du pas juste', () => {
		// Juste 50 (pas 5) ; l'élève choisit 100 (pas 10) : 345 reste atteignable
		expect(barSnap([345, 120], 100)).toBe(5);
		expect(barSnap([345, 120], 50)).toBe(5);
		expect(barSnap([760, 340], 100)).toBe(10);
		// Trop petite : son propre pas, plus fin
		expect(barSnap([760, 340], 20)).toBe(2);
		expect(barSnap([42, 35], 5)).toBe(1);
	});

	it('barValueAt : aimant au pas', () => {
		expect(barValueAt({ max: 1000, step: 100 }, 0.343, 10)).toBe(340);
		expect(barValueAt({ max: 1000, step: 100 }, 0.346, 10)).toBe(350);
		expect(barValueAt({ max: 250, step: 25 }, 0.5, 5)).toBe(125);
		expect(barValueAt({ max: 20, step: 2 }, 0.35)).toBe(7);
	});

	it('scaleOfAnswer : seulement les choix proposés pour ces données', () => {
		expect(scaleOfAnswer('100', [760, 340])).toBe(100);
		expect(scaleOfAnswer('25', [42])).toBeNull();
		expect(scaleOfAnswer('1', [760])).toBeNull();
		expect(scaleOfAnswer('5', [42])).toBe(5);
		expect(scaleOfAnswer('', [42])).toBeNull();
	});

	it('adaptedScale : la plus petite où tout rentre', () => {
		expect(adaptedScale([42, 35, 18])).toBe(5);
		expect(adaptedScale([10, 3])).toBe(1);
		expect(adaptedScale([11])).toBe(2);
		expect(adaptedScale([50])).toBe(5);
		expect(adaptedScale([51])).toBe(10);
		expect(adaptedScale([100])).toBe(10);
		expect(adaptedScale([101])).toBe(20);
		expect(adaptedScale([200])).toBe(20);
		expect(adaptedScale([245])).toBe(25);
		expect(adaptedScale([251])).toBe(50);
		expect(adaptedScale([500])).toBe(50);
		expect(adaptedScale([760])).toBe(100);
		expect(adaptedScale([1000])).toBe(100);
		expect(adaptedScale([1001])).toBeNull();
	});

	it('scaleMistake : pas choisie, trop petite, trop grande, juste', () => {
		const data = [
			{ label: 'Alphaville', value: 42 },
			{ label: 'Bêtaville', value: 35 }
		];
		expect(scaleMistake(data, null)).toBe('Tu n’as pas choisi l’échelle.');
		expect(scaleMistake(data, 2)).toBe(
			'Avec 2 par graduation, la barre Alphaville (42) ne rentre pas.'
		);
		expect(scaleMistake(data, 10)).toBe(
			'Avec 10 par graduation, ton diagramme rentre, mais avec 5 il serait plus grand et plus lisible.'
		);
		expect(scaleMistake(data, 5)).toBeNull();
	});

	it('scaleMistake : grandes données', () => {
		const data = [
			{ label: 'lundi', value: 180 },
			{ label: 'jeudi', value: 760 }
		];
		expect(scaleMistake(data, 20)).toBe(
			'Avec 20 par graduation, la barre jeudi (760) ne rentre pas.'
		);
		expect(scaleMistake(data, 100)).toBeNull();
		expect(scaleMistake([{ label: 'A', value: 250 }], 50)).toBe(
			'Avec 50 par graduation, ton diagramme rentre, mais avec 25 il serait plus grand et plus lisible.'
		);
	});

	it('barsCaseCount : une case échelle en plus', () => {
		expect(barsCaseCount(specOf(...VILLES, 'axe: à choisir', 'placer: toutes'))).toBe(4);
		expect(barsCaseCount(specOf(...VILLES, 'axe: 0 à 50, de 5 en 5', 'placer: toutes'))).toBe(3);
	});
});
