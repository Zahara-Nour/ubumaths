/**
 * Le diagramme en points d'une liste de nombres (chantier lois-post-bac, L3c ;
 * phase 0 du lot 3 § 4, Q-L3-4 (a)) : un point par individu, empilé au-dessus
 * de sa valeur ; moyenne et médiane marquées sous l'axe.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { CalcDesk } from '../desk.svelte';
import { actionsFor } from '../actions';
import { DOT_PLOT_LIMITS, dotPlotOf, listDotPlot } from '../dot-plot';

function atelierWith(definitions: Record<string, string>): Atelier {
	const atelier = new Atelier();
	for (const [name, definition] of Object.entries(definitions)) {
		atelier.create({ kind: 'list', name, definition });
	}
	return atelier;
}

function labels(atelier: Atelier, name: string) {
	return actionsFor(atelier.get(name)!, atelier).map((a) => a.label);
}

describe('les points', () => {
	it('un point par individu, empilés au-dessus de leur valeur', () => {
		const plot = dotPlotOf('L', [12, 15, 9, 15, 20, 15, 9]);
		if (!plot.ok) throw new Error(plot.message);

		expect(plot.columns).toEqual([
			{ value: 9, count: 2 },
			{ value: 12, count: 1 },
			{ value: 15, count: 3 },
			{ value: 20, count: 1 }
		]);
		expect(plot.count).toBe(7);
		expect(plot.mean).toBeCloseTo(95 / 7);
		expect(plot.median).toBe(15);
	});

	it('l’axe gradué couvre toutes les valeurs, à un pas rond', () => {
		const plot = dotPlotOf('L', [12, 15, 9, 15, 20, 15, 9]);
		if (!plot.ok) throw new Error(plot.message);

		expect(plot.axis.min).toBeLessThanOrEqual(9);
		expect(plot.axis.max).toBeGreaterThanOrEqual(20);
		const steps = plot.ticks.slice(1).map((t, i) => t.value - plot.ticks[i].value);
		expect(new Set(steps.map((s) => s.toFixed(9))).size).toBe(1);
		expect([1, 2, 5]).toContain(steps[0]);
		expect(plot.ticks[0].value).toBe(plot.axis.min);
		expect(plot.ticks.at(-1)?.value).toBe(plot.axis.max);
	});

	it('des décimales proches restent à leur valeur exacte, pas regroupées', () => {
		const plot = dotPlotOf('L', [12.1, 12.15, 12.1]);
		if (!plot.ok) throw new Error(plot.message);

		expect(plot.columns).toEqual([
			{ value: 12.1, count: 2 },
			{ value: 12.15, count: 1 }
		]);
		// Graduations sans bruit flottant, écrites à la française
		expect(plot.ticks.every((t) => !/\d{6}/.test(t.label))).toBe(true);
		expect(plot.ticks.some((t) => t.label.includes(','))).toBe(true);
	});

	it('une seule valeur : un axe autour d’elle', () => {
		const plot = dotPlotOf('L', [7, 7, 7]);
		if (!plot.ok) throw new Error(plot.message);

		expect(plot.columns).toEqual([{ value: 7, count: 3 }]);
		expect(plot.axis.min).toBeLessThan(7);
		expect(plot.axis.max).toBeGreaterThan(7);
	});

	it('des valeurs négatives', () => {
		const plot = dotPlotOf('T', [-3, -1, 0, 2]);
		if (!plot.ok) throw new Error(plot.message);

		expect(plot.axis.min).toBeLessThanOrEqual(-3);
		expect(plot.ticks.find((t) => t.value === -2)?.label).toBe('−2');
	});
});

describe('les limites (Q-L3-4 (a))', () => {
	it('100 individus et 40 valeurs distinctes : dessiné', () => {
		const values = Array.from({ length: 100 }, (_, i) => i % 40);
		expect(DOT_PLOT_LIMITS).toEqual({ individuals: 100, distinctValues: 40 });
		expect(dotPlotOf('L', values).ok).toBe(true);
	});

	it('plus de 100 individus : refus, l’histogramme proposé', () => {
		const plot = dotPlotOf(
			'L',
			Array.from({ length: 300 }, (_, i) => i % 20)
		);

		expect(plot).toEqual({
			ok: false,
			message:
				'Trop d’individus pour un diagramme en points (100 au plus) : 300 ici. Prends l’histogramme.',
			histogram: true
		});
	});

	it('plus de 40 valeurs distinctes : refus, l’histogramme proposé', () => {
		const plot = dotPlotOf(
			'L',
			Array.from({ length: 41 }, (_, i) => i)
		);

		expect(plot).toEqual({
			ok: false,
			message:
				'Trop de valeurs distinctes pour un diagramme en points (40 au plus) : 41 ici. Prends l’histogramme.',
			histogram: true
		});
	});

	it('des colonnes qui se recouvriraient : refus, l’histogramme proposé (revue)', () => {
		expect(dotPlotOf('L', [1, 1.001, 100])).toEqual({
			ok: false,
			message:
				'Des valeurs trop proches pour un diagramme en points : 1 et 1,001. Prends l’histogramme.',
			histogram: true
		});
	});

	it('des valeurs à plus de 12 chiffres : refus, sans axe illisible (revue)', () => {
		const plot = dotPlotOf('L', [123456789012345, 123456789012346]);
		expect(plot.ok).toBe(false);
	});

	it('une liste vide', () => {
		expect(dotPlotOf('L', [])).toEqual({
			ok: false,
			message: '« L » n’a pas encore de valeurs.',
			histogram: false
		});
	});
});

describe('depuis l’atelier', () => {
	it('la liste de l’atelier', () => {
		const atelier = atelierWith({ L: '3 ; 1 ; 3' });
		const plot = listDotPlot(atelier, 'L');
		if (!plot.ok) throw new Error(plot.message);

		expect(plot.columns).toEqual([
			{ value: 1, count: 1 },
			{ value: 3, count: 2 }
		]);
	});

	it('une liste de mots : pas de diagramme en points', () => {
		const atelier = atelierWith({ C: 'a ; b' });
		const plot = listDotPlot(atelier, 'C');

		expect(plot.ok).toBe(false);
		expect(!plot.ok && plot.histogram).toBe(false);
	});

	it('un objet qui n’est pas une liste', () => {
		const atelier = new Atelier();
		expect(listDotPlot(atelier, 'L')).toEqual({
			ok: false,
			message: '« L » n’est pas une liste.',
			histogram: false
		});
	});
});

describe('l’action « Diagramme en points » de la carte', () => {
	it('après « Histogramme », sur une liste de nombres seulement', () => {
		const atelier = atelierWith({ L: '1 ; 2 ; 2', C: 'a ; b' });
		const shown = labels(atelier, 'L');

		expect(shown.indexOf('Diagramme en points')).toBe(shown.indexOf('Histogramme') + 1);
		expect(labels(atelier, 'C')).not.toContain('Diagramme en points');
	});

	it('affiche le diagramme sous la liste, puis le retire ; sans ligne d’historique', () => {
		const atelier = atelierWith({ L: '1 ; 2 ; 2' });
		const desk = new CalcDesk(atelier);

		desk.runFromPanel('dotplot', 'L');
		expect(atelier.chartOf('L')).toEqual({ partner: null, kind: 'points' });
		expect(labels(atelier, 'L')).toContain('Retirer le diagramme en points');
		expect(labels(atelier, 'L')).toContain('Histogramme');
		expect(desk.entries).toHaveLength(0);

		desk.runFromPanel('dotplot', 'L');
		expect(atelier.chartOf('L')).toBeUndefined();
	});

	it('« Histogramme » le remplace', () => {
		const atelier = atelierWith({ L: '1 ; 2 ; 2' });
		const desk = new CalcDesk(atelier);

		desk.runFromPanel('dotplot', 'L');
		desk.runFromPanel('histogram', 'L');
		expect(atelier.chartOf('L')).toEqual({ partner: null, kind: 'histogramme' });
	});

	it('une liste devenue qualitative n’a plus de diagramme en points', () => {
		const atelier = atelierWith({ L: '1 ; 2 ; 2' });
		atelier.toggleChart('L', null, 'points');
		atelier.update('L', 'a ; b');

		expect(atelier.chartOf('L')).toBeUndefined();
	});
});
