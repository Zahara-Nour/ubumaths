/**
 * Cent intervalles de confiance (chantier lois-post-bac, PR L2h ; phase 0 :
 * `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot2.md` § 6) : `.confiance p = 0,3 ; n 50 ;
 * 100 fois` et `.confiance X ; n 50 ; 100 fois`.
 *
 * Le hasard est à graine : les tests fixent la graine de la session, et
 * vérifient chaque intervalle par sa formule plutôt que des nombres figés.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import { lawDrawOf } from '../law-draw';
import {
	drawMeanIntervals,
	drawProportionIntervals
} from '#lib/statistics/confidence-simulation.ts';
import { createRandomSource } from '#lib/utils/random.ts';
import type { ConfidenceIntervalsScene } from '#lib/ubumark/utils/stat-chart-scene.ts';

// =============================================================================
// Helpers
// =============================================================================

function session(seed = 42): CalcSession {
	return { atelier: new Atelier(), engine: new WebReplEngine(), seed: () => seed };
}

/** La ligne réussie : son texte et sa scène */
function drawn(
	input: string,
	before: readonly string[] = [],
	seed = 42
): { text: string; scene: ConfidenceIntervalsScene } {
	const s = session(seed);
	for (const line of before) runInput(s, line);
	const result = runInput(s, input);
	if (result.kind !== 'commande') throw new Error(`refus : ${JSON.stringify(result)}`);
	const chart = result.chart;
	if (chart?.kind !== 'intervalles') throw new Error('pas de dessin des intervalles');
	return { text: result.output ?? '', scene: chart };
}

function refusal(input: string, before: readonly string[] = []): string {
	const s = session();
	for (const line of before) runInput(s, line);
	const result = runInput(s, input);
	expect(result.kind, JSON.stringify(result)).toBe('refus');
	return result.kind === 'refus' ? result.message : '';
}

/** Moyenne de `count` tirages d'une loi retenue */
function sampleMean(head: string, count = 20_000): { mean: number; expected: number } {
	const law = lawDrawOf('X', head);
	if (typeof law === 'string') throw new Error(law);
	const random = createRandomSource(7);
	let sum = 0;
	for (let i = 0; i < count; i++) sum += law.draw(random);
	return { mean: sum / count, expected: law.mean };
}

// =============================================================================
// Le calcul
// =============================================================================

describe('les intervalles tirés', () => {
	it('chaque intervalle de proportion est f ± z √(f(1 − f)/n), ramené dans [0 ; 1]', () => {
		const result = drawProportionIntervals(0.3, 50, 100, 0.95, createRandomSource(1));
		expect(result.intervals).toHaveLength(100);
		expect(result.critical).toBeCloseTo(1.959964, 5);
		for (const interval of result.intervals) {
			const f = interval.estimate;
			// f est un nombre de réussites sur 50
			expect(Math.abs(f * 50 - Math.round(f * 50))).toBeLessThan(1e-9);
			const margin = 1.959964 * Math.sqrt((f * (1 - f)) / 50);
			expect(interval.low).toBeCloseTo(Math.max(0, f - margin), 5);
			expect(interval.high).toBeCloseTo(Math.min(1, f + margin), 5);
			expect(interval.contains).toBe(interval.low <= 0.3 && 0.3 <= interval.high);
		}
		expect(result.hits).toBe(result.intervals.filter((i) => i.contains).length);
	});

	it('environ 95 % des intervalles contiennent p, sur 1 000 tirages', () => {
		const result = drawProportionIntervals(0.3, 200, 1000, 0.95, createRandomSource(3));
		expect(result.hits).toBeGreaterThan(920);
		expect(result.hits).toBeLessThan(975);
	});

	it('même graine, mêmes intervalles', () => {
		const a = drawProportionIntervals(0.4, 60, 20, 0.9, createRandomSource(5));
		const b = drawProportionIntervals(0.4, 60, 20, 0.9, createRandomSource(5));
		expect(a).toEqual(b);
	});

	it('moyenne : x̄ ± t s/√n, t quantile de T(n − 1), environ 95 % de réussite', () => {
		const law = lawDrawOf('X', 'X ~ N(10 ; 4)');
		if (typeof law === 'string') throw new Error(law);
		const result = drawMeanIntervals(law.draw, 10, 20, 1000, 0.95, createRandomSource(9));
		expect(result.df).toBe(19);
		expect(result.critical).toBeCloseTo(2.093024, 5);
		for (const interval of result.intervals) {
			expect(interval.estimate).toBeCloseTo((interval.low + interval.high) / 2, 9);
		}
		expect(result.hits).toBeGreaterThan(920);
		expect(result.hits).toBeLessThan(975);
	});

	it('une loi qui tombe toujours sur la même valeur : des intervalles réduits à un point', () => {
		const result = drawMeanIntervals(() => 4, 4, 10, 10, 0.95, createRandomSource(1));
		for (const interval of result.intervals) {
			expect(interval.low).toBe(4);
			expect(interval.high).toBe(4);
			expect(interval.contains).toBe(true);
		}
	});

	it('nombre d’intervalles hors de [10 ; 1000] : RangeError', () => {
		expect(() => drawProportionIntervals(0.3, 50, 9, 0.95, createRandomSource(1))).toThrow(
			RangeError
		);
		expect(() => drawProportionIntervals(0.3, 50, 1001, 0.95, createRandomSource(1))).toThrow(
			RangeError
		);
	});
});

describe('tirer la loi retenue d’une variable', () => {
	it.each([
		['binomiale', 'X ~ B(20 ; 0,3)'],
		['Poisson', 'X ~ P(4)'],
		['géométrique', 'X ~ G(0,25)'],
		['uniforme', 'X ~ U(1 ; 6)'],
		['uniforme à densité', 'X ~ U([2 ; 5])'],
		['exponentielle', 'X ~ E(0,5)'],
		['normale', 'X ~ N(10 ; 4)']
	])('loi %s : la moyenne des tirages approche E(X)', (_name, head) => {
		const { mean, expected } = sampleMean(head);
		expect(Math.abs(mean - expected)).toBeLessThan(0.05 * Math.max(1, Math.abs(expected)));
	});

	it('une loi en tableau : E(X) exact, tirages dans les valeurs', () => {
		const s = session();
		runInput(s, '.loi X 1 ; 2 ; 3 : 0,2 ; 0,5 ; 0,3');
		const law = lawDrawOf('X', s.atelier.lawOf('X') ?? '');
		if (typeof law === 'string') throw new Error(law);
		expect(law.mean).toBeCloseTo(2.1, 12);
		const random = createRandomSource(2);
		for (let i = 0; i < 200; i++) expect([1, 2, 3]).toContain(law.draw(random));
	});

	it('Student et khi-deux ne se tirent pas : refus qui dit les lois possibles', () => {
		expect(lawDrawOf('T', 'T ~ T(10)')).toMatch(/ne se tire pas encore ici/);
		expect(lawDrawOf('K', 'K ~ χ²(3)')).toMatch(/ne se tire pas encore ici/);
	});
});

// =============================================================================
// La commande
// =============================================================================

describe('.confiance p = 0,3 ; n 50 ; 100 fois', () => {
	it('le texte, la phrase et le dessin disent les mêmes nombres', () => {
		const { text, scene } = drawn('.confiance p = 0,3 ; n 50 ; 95 % ; 100 fois');
		const lines = text.split('\n');
		expect(lines[0]).toBe(
			'100 intervalles de confiance de p au niveau 95 %, chacun d’un échantillon de taille 50 (graine 42)'
		);
		expect(lines[1]).toBe(
			'Chaque intervalle : f ± 1,96 × √(f(1 − f)/n), f la fréquence de son échantillon.'
		);
		const hits = scene.intervals.filter((i) => i.contains).length;
		expect(lines[2]).toBe(
			`${hits} intervalles sur 100 contiennent p = 0,3 (on en attend 95 % en moyenne).`
		);
		expect(scene.reading).toBe(lines[2]);
		expect(scene.intervals).toHaveLength(100);
		expect(scene.truth).toEqual({ value: 0.3, label: 'p = 0,3' });
		expect(scene.dense).toBe(false);
		expect(scene.xMin).toBeGreaterThanOrEqual(0);
		expect(scene.xMax).toBeLessThanOrEqual(1);
		expect(scene.redrawLine).toBe('.confiance p = 0,3 ; n 50 ; 95 % ; 100 fois');
	});

	it('la description dit les intervalles en rouge, par leur numéro', () => {
		const { scene } = drawn('.confiance p = 0,3 ; n 50 ; 100 fois');
		const misses = scene.intervals.flatMap((i, k) => (i.contains ? [] : [k + 1]));
		expect(misses.length).toBeGreaterThan(0);
		expect(scene.description).toContain(misses.join(', '));
	});

	it('même graine, même tirage ; autre graine, autre tirage', () => {
		const a = drawn('.confiance p = 0,3 ; n 50 ; 100 fois', [], 7);
		const b = drawn('.confiance p = 0,3 ; n 50 ; 100 fois', [], 7);
		const c = drawn('.confiance p = 0,3 ; n 50 ; 100 fois', [], 8);
		expect(a.scene.intervals).toEqual(b.scene.intervals);
		expect(c.scene.intervals).not.toEqual(a.scene.intervals);
	});

	it('100 intervalles sans « fois » ; p en pourcentage ; niveau 90 %', () => {
		const { text, scene } = drawn('.confiance p = 30 % ; n = 80 ; niveau 90 %');
		expect(scene.intervals).toHaveLength(100);
		expect(scene.truth.label).toBe('p = 0,3');
		expect(text).toContain('au niveau 90 %');
		expect(text).toContain('× √(f(1 − f)/n)');
		expect(scene.reading).toMatch(/on en attend 90 % en moyenne/);
	});

	it('au-delà de 200 intervalles : traits fins sans espace', () => {
		expect(drawn('.confiance p = 0,3 ; n 50 ; 300 fois').scene.dense).toBe(true);
		expect(drawn('.confiance p = 0,3 ; n 50 ; 200 fois').scene.dense).toBe(false);
	});

	it('1000 intervalles, la limite haute ; 10, la basse', () => {
		expect(drawn('.confiance p = 0,3 ; n 50 ; 1000 fois').scene.intervals).toHaveLength(1000);
		expect(drawn('.confiance p = 0,3 ; n 50 ; 10 fois').scene.intervals).toHaveLength(10);
	});
});

describe('.confiance X ; n 50 ; 100 fois', () => {
	it('μ = E(X), intervalles de Student', () => {
		const { text, scene } = drawn('.confiance X ; n 50 ; 100 fois', ['.binomiale X 20 0,3']);
		const lines = text.split('\n');
		expect(lines[0]).toBe(
			'100 intervalles de confiance de μ au niveau 95 %, chacun d’un échantillon de taille 50 de X (graine 42)'
		);
		expect(lines[1]).toBe('μ = E(X) = 6');
		expect(lines[2]).toBe('Chaque intervalle : x̄ ± t × s/√n, t ≈ 2,01, quantile de T(49).');
		expect(scene.truth).toEqual({ value: 6, label: 'μ = 6' });
		expect(scene.axisTitle).toBe('Valeur de μ');
	});

	it('une loi normale accepte de petits échantillons', () => {
		const { scene } = drawn('.confiance Y ; n 10', ['.normale Y 10 2']);
		expect(scene.intervals).toHaveLength(100);
	});

	it('μ approché : écrit « ≈ »', () => {
		const { scene } = drawn('.confiance X ; n 40 ; 20 fois', ['.geometrique X 0,3']);
		expect(scene.truth.label).toBe('μ ≈ 3,333');
	});
});

describe('les refus', () => {
	it('n absent', () => {
		expect(refusal('.confiance p = 0,3 ; 100 fois')).toMatch(
			/Il manque la taille des échantillons/
		);
	});

	it('n trop petit pour la formule : les conditions dites', () => {
		const message = refusal('.confiance p = 0,1 ; n 40 ; 100 fois');
		expect(message).toMatch(/trop petits pour la formule/);
		expect(message).toContain('n × p = 4 < 5');
		expect(refusal('.confiance p = 0,5 ; n 20')).toContain('n = 20 < 30');
	});

	it('p absent, ou hors de [0 ; 1]', () => {
		expect(refusal('.confiance p ; n 50 ; 100 fois')).toMatch(/écris la vraie valeur de p/);
		expect(refusal('.confiance p = 1,5 ; n 50')).toMatch(/entre 0 et 1/);
	});

	it('trop ou trop peu d’intervalles, échantillons trop grands', () => {
		expect(refusal('.confiance p = 0,3 ; n 50 ; 5 fois')).toMatch(/de 10 à 1000 intervalles/);
		expect(refusal('.confiance p = 0,3 ; n 50 ; 2000 fois')).toMatch(/trop pour les dessiner/);
		expect(refusal('.confiance p = 0,3 ; n 5000')).toMatch(/1000 au plus/);
	});

	it('une partie illisible', () => {
		expect(refusal('.confiance p = 0,3 ; n 50 ; 58 sur 100')).toMatch(/Écris la commande ainsi/);
	});

	it('moyenne : μ = … sans loi, variable sans loi, loi qu’on ne tire pas', () => {
		expect(refusal('.confiance μ = 3 ; n 50 ; 100 fois')).toMatch(/écris la loi des tirages/);
		expect(refusal('.confiance μ ; n 50 ; 100 fois')).toMatch(/écris la loi des tirages/);
		expect(refusal('.confiance p ; n 50')).toMatch(/écris la vraie valeur de p/);
		expect(refusal('.confiance X ; n 50')).toMatch(/X n’a pas de loi/);
		expect(refusal('.confiance T ; n 50', ['.student T 10'])).toMatch(/ne se tire pas encore ici/);
	});

	it('moyenne, loi non normale et n < 30 : refus qui dit pourquoi', () => {
		expect(refusal('.confiance X ; n 10', ['.binomiale X 20 0,3'])).toMatch(
			/ne suit pas une loi normale/
		);
	});
});
