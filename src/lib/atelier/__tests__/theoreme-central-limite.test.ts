/**
 * Théorème central limite (chantier lois-post-bac, PR L3g ; phase 0 :
 * `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot3.md` § 7, Q-L3-7 (a)).
 *
 * - `.échantillons X 1000 30` : 1000 échantillons de taille 30 de la LOI RETENUE
 *   de X (celles que tire L2h), à côté de l'écriture par deux listes ;
 * - sous l'histogramme, la courbe N(μ ; σ²/n) (histogramme d'aire 1) et un
 *   curseur n de 1 à 100 : les échantillons se retirent à la même graine.
 *
 * Le hasard est à graine : les tests fixent la graine de la session, et
 * comparent le dessin du curseur à celui de la ligne tapée.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import { lawDrawOf } from '../law-draw';
import { sampleMeansAt, sampleMeansLine, sampleMeansScene, sampleSizeRange } from '../sample-means';
import type { HistogramScene, SampleMeansData } from '#lib/ubumark/utils/stat-chart-scene.ts';

// =============================================================================
// Helpers
// =============================================================================

function session(seed = 42): CalcSession {
	return { atelier: new Atelier(), engine: new WebReplEngine(), seed: () => seed };
}

/** La ligne réussie : son texte et son histogramme */
function drawn(
	input: string,
	before: readonly string[] = [],
	seed = 42
): { lines: string[]; scene: HistogramScene } {
	const s = session(seed);
	for (const line of before) runInput(s, line);
	const result = runInput(s, input);
	if (result.kind !== 'commande') throw new Error(`refus : ${JSON.stringify(result)}`);
	const chart = result.chart;
	if (chart?.kind !== 'histogramme') throw new Error('pas d’histogramme');
	return { lines: (result.output ?? '').split('\n'), scene: chart };
}

function refusal(input: string, before: readonly string[] = []): string {
	const s = session();
	for (const line of before) runInput(s, line);
	const result = runInput(s, input);
	expect(result.kind, JSON.stringify(result)).toBe('refus');
	return result.kind === 'refus' ? result.message : '';
}

/** Les données du curseur, posées par la ligne */
function samplesOf(scene: HistogramScene) {
	if (scene.samples === undefined) throw new Error('pas de données du curseur');
	return scene.samples;
}

/** Le dessin du curseur à n, réussi */
function redrawn(
	data: SampleMeansData,
	n: number,
	curve: boolean
): { scene: HistogramScene; caption: string } {
	const result = sampleMeansScene(data, n, curve);
	if (!result.ok) throw new Error(result.message);
	return result;
}

/** Le nombre annoncé dans la troisième ligne du texte */
function announced(line: string): number {
	return Number(line.split(' ')[0].replace(/\s/g, ''));
}

const DIE = ['L = 1 ; 2 ; 3 ; 4 ; 5 ; 6', 'M = 1/6 ; 1/6 ; 1/6 ; 1/6 ; 1/6 ; 1/6'];

// =============================================================================
// La variance des lois qu'on tire
// =============================================================================

describe('lawDrawOf — V(X) de chaque loi tirée', () => {
	it.each([
		['binomiale', 'X ~ B(20 ; 0,3)', 4.2],
		['Poisson', 'X ~ P(4)', 4],
		['géométrique', 'X ~ G(0,25)', 12],
		['uniforme', 'X ~ U(1 ; 6)', 35 / 12],
		['uniforme à densité', 'X ~ U([2 ; 5])', 0.75],
		['exponentielle', 'X ~ E(0,5)', 4],
		['normale', 'X ~ N(10 ; 4)', 4]
	])('loi %s', (_name, head, variance) => {
		const law = lawDrawOf('X', head);
		if (typeof law === 'string') throw new Error(law);
		expect(law.variance).toBeCloseTo(variance, 10);
	});

	it('loi en tableau : V = E(X²) − E(X)²', () => {
		const s = session();
		runInput(s, '.loi X 1 ; 2 ; 3 : 0,2 ; 0,5 ; 0,3');
		const law = lawDrawOf('X', s.atelier.lawOf('X') ?? '');
		if (typeof law === 'string') throw new Error(law);
		expect(law.variance).toBeCloseTo(0.49, 12);
	});
});

// =============================================================================
// `.échantillons X N n`
// =============================================================================

describe('.échantillons X 1000 30 — la loi retenue de X', () => {
	it('le texte : en-tête, μ, σ, 2σ/√n, et la phrase gardée', () => {
		const { lines } = drawn('.échantillons X 1000 30', ['.exponentielle X 0,5']);
		expect(lines[0]).toBe('1000 échantillons de 30 tirages de X (graine 42)');
		expect(lines[1]).toBe('μ = E(X) = 2 ; σ ≈ 2 ; 2σ/√n ≈ 0,73');
		expect(lines[2]).toMatch(
			/^\d+ échantillons sur 1000 \(\d+ %\) ont une moyenne à moins de 0,73 de μ$/
		);
	});

	it('μ qui n’est pas décimal : « μ = E(X) ≈ … »', () => {
		const { lines } = drawn('.échantillons X 200 10', ['.loi X 1 ; 2 : 1/3 ; 2/3']);
		expect(lines[1]).toMatch(/^μ = E\(X\) ≈ 1,667 ; σ ≈ 0,471 ; 2σ\/√n ≈ 0,298$/);
	});

	it('le dessin porte de quoi retirer les échantillons', () => {
		const { scene } = drawn('.échantillons X 1000 30', ['.exponentielle X 0,5']);
		const data = samplesOf(scene);
		expect(data.sampleCount).toBe(1000);
		expect(data.sampleSize).toBe(30);
		expect(data.seed).toBe(42);
		expect(data.source).toEqual({ kind: 'loi', variable: 'X', head: expect.any(String) });
	});

	it('le curseur au n tapé redonne le dessin et le nombre de la ligne', () => {
		const { lines, scene } = drawn('.échantillons X 1000 30', ['.exponentielle X 0,5']);
		const data = samplesOf(scene);
		const outcome = sampleMeansAt(data, 30);
		if (!outcome.ok) throw new Error(outcome.message);
		expect(outcome.value.within).toBe(announced(lines[2]));
		expect(redrawn(data, 30, false).scene.rects).toEqual(scene.rects);
	});

	it('même graine, même n : mêmes échantillons ; un autre n : un autre dessin', () => {
		const { scene } = drawn('.échantillons X 1000 30', ['.exponentielle X 0,5']);
		const data = samplesOf(scene);
		const a = sampleMeansAt(data, 5);
		const b = sampleMeansAt(data, 5);
		const c = sampleMeansAt(data, 6);
		if (!a.ok || !b.ok || !c.ok) throw new Error('tirage refusé');
		expect(b.value.means).toEqual(a.value.means);
		expect(c.value.means).not.toEqual(a.value.means);
	});

	// Q-L3-7 : une exponentielle à n = 1, très dissymétrique, prend la forme d'une cloche
	it('exponentielle : dissymétrique à n = 1, presque symétrique à n = 100', () => {
		const { scene } = drawn('.échantillons X 1000 30', ['.exponentielle X 0,5']);
		const data = samplesOf(scene);
		const belowMu = (n: number) => {
			const outcome = sampleMeansAt(data, n);
			if (!outcome.ok) throw new Error(outcome.message);
			return outcome.value.means.filter((m) => m < 2).length / 1000;
		};
		// P(X < μ) = 1 − e⁻¹ ≈ 0,632 pour une exponentielle
		expect(belowMu(1)).toBeGreaterThan(0.58);
		expect(Math.abs(belowMu(100) - 0.5)).toBeLessThan(0.06);
	});

	it('toutes les lois que tire L2h', () => {
		for (const law of [
			'.binomiale X 20 0,3',
			'.poisson X 4',
			'.géométrique X 0,25',
			'.uniforme X 1 6',
			'.uniforme X [2 ; 5]',
			'.normale X 10 4',
			'.loi X 1 ; 2 ; 3 : 0,2 ; 0,5 ; 0,3'
		]) {
			const { lines } = drawn('.échantillons X 100 10', [law]);
			expect(lines[0], law).toBe('100 échantillons de 10 tirages de X (graine 42)');
		}
	});
});

describe('.échantillons — refus de la loi retenue', () => {
	it('une variable sans loi : dire comment l’écrire', () => {
		expect(refusal('.échantillons Y 1000 30')).toBe(
			'Y n’a pas de loi : écris d’abord sa loi (par exemple .exponentielle Y 0,5), puis .échantillons Y 1000 30.'
		);
	});

	it('khi-deux : refusé comme en L2h', () => {
		expect(refusal('.échantillons K 1000 30', ['.khideux K 4'])).toMatch(
			/ne se tire pas encore ici/
		);
	});

	it('N et n bornés comme les deux listes', () => {
		expect(refusal('.échantillons X 1001 30', ['.exponentielle X 0,5'])).toBe(
			'N doit être un entier entre 1 et 1000'
		);
		expect(refusal('.échantillons X 1000 0', ['.exponentielle X 0,5'])).toBe(
			'n doit être un entier entre 1 et 1000'
		);
	});

	it('deux listes et un seul nombre : l’usage, qui dit les deux écritures', () => {
		expect(refusal('.échantillons L M 10', DIE)).toBe(
			'Écris la commande ainsi : .échantillons L M 50 100 (valeurs, probabilités, nombre d’échantillons, taille), ou .échantillons X 1000 30 pour la loi retenue de X.'
		);
	});
});

// =============================================================================
// Deux listes : le même curseur
// =============================================================================

describe('.échantillons L M N n — le curseur aussi', () => {
	it('le dessin porte les deux listes, et redonne la ligne au n tapé', () => {
		const { lines, scene } = drawn('.échantillons L M 50 100', DIE);
		const data = samplesOf(scene);
		expect(data.source).toEqual({
			kind: 'listes',
			values: [1, 2, 3, 4, 5, 6],
			probabilities: [1 / 6, 1 / 6, 1 / 6, 1 / 6, 1 / 6, 1 / 6]
		});
		const outcome = sampleMeansAt(data, 100);
		if (!outcome.ok) throw new Error(outcome.message);
		expect(outcome.value.within).toBe(announced(lines[2]));
		expect(redrawn(data, 100, false).scene.rects).toEqual(scene.rects);
	});
});

// =============================================================================
// La courbe, le curseur, « Écrire »
// =============================================================================

describe('la courbe N(μ ; σ²/n)', () => {
	it('histogramme d’aire 1, axe « Densité », courbe de hauteur 1/(σ/√n·√(2π))', () => {
		const { scene } = drawn('.échantillons X 1000 30', ['.exponentielle X 0,5']);
		const { scene: curved } = redrawn(samplesOf(scene), 30, true);
		const area = curved.rects.reduce((sum, r) => sum + r.height * (r.upper - r.lower), 0);
		expect(area).toBeCloseTo(1, 9);
		expect(curved.axisTitles.y).toBe('Densité');
		const curve = curved.densityCurve;
		if (curve === undefined) throw new Error('pas de courbe');
		const peak = Math.max(...curve.points.map((p) => p.y));
		const expected = 1 / ((2 / Math.sqrt(30)) * Math.sqrt(2 * Math.PI));
		expect(peak).toBeCloseTo(expected, 2);
		expect(curved.yMax).toBeGreaterThanOrEqual(peak);
		// La courbe reste dans le cadre
		for (const p of curve.points) {
			expect(p.x).toBeGreaterThanOrEqual(curved.xMin);
			expect(p.x).toBeLessThanOrEqual(curved.xMax);
		}
	});

	it('sans la courbe : les effectifs, comme la ligne', () => {
		const { scene } = drawn('.échantillons X 1000 30', ['.exponentielle X 0,5']);
		const { scene: plain } = redrawn(samplesOf(scene), 30, false);
		expect(plain.densityCurve).toBeUndefined();
		expect(plain.axisTitles.y).toBe('Effectif');
	});

	it('la phrase sous le curseur suit n', () => {
		const { scene } = drawn('.échantillons X 1000 30', ['.exponentielle X 0,5']);
		const data = samplesOf(scene);
		const outcome = sampleMeansAt(data, 4);
		if (!outcome.ok) throw new Error(outcome.message);
		const { caption } = redrawn(data, 4, false);
		expect(caption).toMatch(
			new RegExp(
				`^n = 4 : ${outcome.value.within} échantillons sur 1000 \\(\\d+ %\\) ont une moyenne à moins de 2 de μ$`
			)
		);
	});

	it('loi constante (σ = 0) : pas de courbe à proposer', () => {
		const { scene } = drawn('.échantillons X 10 5', ['.loi X 3 : 1']);
		expect(samplesOf(scene).curve).toBe(false);
	});
});

describe('le curseur n et « Écrire »', () => {
	it('de 1 à 100 ; jusqu’au n tapé s’il est plus grand', () => {
		const small = samplesOf(drawn('.échantillons X 100 30', ['.exponentielle X 0,5']).scene);
		const large = samplesOf(drawn('.échantillons X 100 400', ['.exponentielle X 0,5']).scene);
		expect(sampleSizeRange(small)).toEqual({ min: 1, max: 100 });
		expect(sampleSizeRange(large)).toEqual({ min: 1, max: 400 });
	});

	it('« Écrire » : la même commande au n du curseur', () => {
		const law = samplesOf(drawn('.échantillons X 1000 30', ['.exponentielle X 0,5']).scene);
		const lists = samplesOf(drawn('.échantillons L M 50 100', DIE).scene);
		expect(sampleMeansLine(law, 7)).toBe('.échantillons X 1000 7');
		expect(sampleMeansLine(lists, 7)).toBe('.échantillons L M 50 7');
	});
});
