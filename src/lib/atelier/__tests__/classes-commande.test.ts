/**
 * `.classes` — regrouper une liste en classes (chantier lois-post-bac, PR L3b ;
 * phase 0 du lot 3 § 3, Q-L3-1 (a)). Le comptage est testé dans
 * `statistics/__tests__/grouping.test.ts` ; ici, la lecture de la ligne, le
 * texte de la réponse et le dessin.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import { commandCatalog } from '../commands';
import { CalcDesk } from '../desk.svelte';
import { actionsFor } from '../actions';
import {
	classesLine,
	defaultStart,
	fromUnits,
	histogramSettings,
	listHistogram,
	startRange
} from '../classes-command';

// =============================================================================
// Helpers
// =============================================================================

/** 12 notes de 1 à 19 */
const NOTES = '1 ; 4 ; 5 ; 7 ; 8 ; 10 ; 11 ; 12 ; 12 ; 15 ; 18 ; 19';

function session(): CalcSession {
	const atelier = new Atelier();
	atelier.create({ kind: 'list', name: 'L', definition: NOTES });
	atelier.create({ kind: 'list', name: 'C', definition: 'fille ; garçon ; fille' });
	atelier.create({ kind: 'list', name: 'G', definition: '0 ; 1000' });
	return { atelier, engine: new WebReplEngine() };
}

function run(input: string) {
	return runInput(session(), input);
}

/** La réponse d'une ligne réussie */
function answer(input: string): string {
	const result = run(input);
	if (result.kind !== 'commande') throw new Error(`refus : ${JSON.stringify(result)}`);
	return result.output ?? '';
}

/** Le message d'une ligne refusée */
function refusal(input: string): string {
	const result = run(input);
	expect(result.kind, JSON.stringify(result)).toBe('refus');
	return result.kind === 'refus' ? result.message : '';
}

// =============================================================================
// Cas nominal
// =============================================================================

describe('la commande se découvre', () => {
	it('« classes » au catalogue, avec son exemple', () => {
		const entry = commandCatalog(new WebReplEngine()).find((c) => c.french === 'classes');
		expect(entry?.example).toBe('.classes L pas 5');
		expect(entry?.section).toBe('statistiques');
	});
});

describe('un pas : classes de même largeur', () => {
	it('`.classes L pas 5` : le tableau, de 0 à 20, puis l’histogramme', () => {
		const result = run('.classes L pas 5');
		expect(result.kind).toBe('commande');
		if (result.kind !== 'commande') return;
		expect(result.output).toBe(
			[
				'L regroupée en 4 classes de largeur 5, de 0 à 20 (12 valeurs)',
				'[0 ; 5[ : effectif 2 ; fréquence 0,167',
				'[5 ; 10[ : effectif 3 ; fréquence 0,25',
				'[10 ; 15[ : effectif 4 ; fréquence 0,333',
				'[15 ; 20[ : effectif 3 ; fréquence 0,25'
			].join('\n')
		);
		expect(result.chart?.kind).toBe('histogramme');
	});

	it('`de 0,5` : un début écrit, décimal', () => {
		expect(answer('.classes L pas 5 de 0,5').split('\n')[0]).toBe(
			'L regroupée en 4 classes de largeur 5, de 0,5 à 20,5 (12 valeurs)'
		);
	});

	it('`.classes L` : les classes de départ de la carte (largeur 2)', () => {
		expect(answer('.classes L').split('\n')[0]).toBe(
			'L regroupée en 10 classes de largeur 2, de 0 à 20 (12 valeurs)'
		);
	});
});

describe('des bornes écrites : classes inégales', () => {
	it('la densité s’ajoute, le dessin est en carreaux', () => {
		const result = run('.classes L : 0 ; 5 ; 10 ; 20');
		if (result.kind !== 'commande') throw new Error(JSON.stringify(result));
		expect(result.output).toBe(
			[
				'L regroupée en 3 classes de largeurs différentes, de 0 à 20 (12 valeurs)',
				'[0 ; 5[ : effectif 2 ; fréquence 0,167 ; densité 0,4',
				'[5 ; 10[ : effectif 3 ; fréquence 0,25 ; densité 0,6',
				'[10 ; 20[ : effectif 7 ; fréquence 0,583 ; densité 0,7'
			].join('\n')
		);
		expect(result.chart?.kind === 'histogramme' && result.chart.mode).toBe('carreaux');
	});
});

// =============================================================================
// Limites
// =============================================================================

describe('les limites', () => {
	it('le maximum sur la dernière borne : classe fermée', () => {
		const lines = answer('.classes L : 1 ; 10 ; 19').split('\n');
		expect(lines[2]).toBe('[10 ; 19] : effectif 7 ; fréquence 0,583');
	});

	it('50 classes : le tableau et le dessin, au-delà des 20 du bloc', () => {
		const result = run('.classes G pas 20');
		if (result.kind !== 'commande') throw new Error(JSON.stringify(result));
		expect(result.output?.split('\n')[0]).toBe(
			'G regroupée en 50 classes de largeur 20, de 0 à 1000 (2 valeurs)'
		);
		expect(result.chart?.kind === 'histogramme' && result.chart.rects).toHaveLength(50);
	});

	it('plus de 50 classes : « prends un pas plus grand »', () => {
		expect(refusal('.classes G pas 10')).toBe(
			'Cela ferait 100 classes : prends un pas plus grand (50 classes au plus).'
		);
	});

	it('plus de 20 classes de largeurs différentes : le tableau, sans dessin', () => {
		const bounds = Array.from({ length: 22 }, (_, i) => i * i).join(' ; ');
		const result = run(`.classes G : -1 ; ${bounds} ; 1000`);
		if (result.kind !== 'commande') throw new Error(JSON.stringify(result));
		expect(result.chart).toBeUndefined();
		expect(result.output?.split('\n').at(-1)).toBe(
			'Histogramme impossible : au plus 20 classes de largeurs différentes.'
		);
	});
});

// =============================================================================
// Erreurs
// =============================================================================

describe('les refus', () => {
	it('une liste de mots', () => {
		expect(refusal('.classes C pas 1')).toBe(
			'C contient des mots : regrouper en classes demande des nombres.'
		);
	});

	it('une étendue infinie : refus, sans boucle sans fin (revue)', () => {
		const huge = session();
		huge.atelier.create({ kind: 'list', name: 'H', definition: '-1e308 ; 1e308' });
		const result = runInput(huge, '.classes H');
		expect(result.kind).toBe('refus');
	});

	it('pas nul ou négatif', () => {
		expect(refusal('.classes L pas 0')).toBe(
			'Le pas doit être un nombre strictement positif (reçu : 0).'
		);
		expect(refusal('.classes L pas -2')).toContain('(reçu : -2)');
	});

	it('bornes non croissantes', () => {
		expect(refusal('.classes L : 0 ; 10 ; 5')).toBe(
			'Les bornes doivent aller en croissant : 10 puis 5.'
		);
	});

	it('valeurs hors des bornes écrites', () => {
		expect(refusal('.classes L : 5 ; 10 ; 15')).toBe(
			'4 valeurs sont hors des classes : 1, 4, 18, 19.'
		);
	});

	it('pas une liste ; écriture illisible', () => {
		expect(refusal('.classes Z pas 5')).toBe('« Z » n’est pas une liste de l’atelier.');
		expect(refusal('.classes L largeur 5')).toMatch(/^Écris la commande ainsi : \.classes L pas 5/);
		expect(refusal('.classes L pas 5 depuis 0')).toMatch(/^Écris la commande ainsi/);
		expect(refusal('.classes L : 0 ; a')).toMatch(/^Écris la commande ainsi/);
	});
});

// =============================================================================
// Sans écran (`pnpm math`) : le même texte
// =============================================================================

describe('sans écran', () => {
	it('le même tableau', () => {
		const screenless = session();
		Object.defineProperty(screenless.atelier, 'screen', { value: undefined });
		const result = runInput(screenless, '.classes L pas 5');
		expect(result.kind).toBe('commande');
		if (result.kind === 'commande') expect(result.output).toBe(answer('.classes L pas 5'));
	});
});

// =============================================================================
// L'histogramme réglable de la carte
// =============================================================================

describe('les curseurs de la carte', () => {
	const values = [151, 152, 155, 163, 170, 177, 182, 188];

	it('largeur de départ 5, unité 1 ; début au multiple de 5', () => {
		const settings = histogramSettings(values);
		expect(settings).toMatchObject({ unit: 1, width: 5, widthMin: 1, widthMax: 37 });
		expect(defaultStart(settings, 5)).toBe(150);
		// Début entre 147 et 151 : jamais au-dessus du minimum, ni une largeur entière en dessous
		expect(startRange(settings, 5)).toEqual({ low: 147, high: 151 });
	});

	it('une largeur de départ 0,1 : unité 0,01', () => {
		const settings = histogramSettings([0.12, 0.5, 0.87]);
		expect(settings.unit).toBe(0.01);
		expect(fromUnits(settings, settings.width)).toBe(0.1);
		expect(fromUnits(settings, defaultStart(settings, settings.width))).toBe(0.1);
	});

	it('le dessin suit la largeur et le début', () => {
		const atelier = new Atelier();
		atelier.create({ kind: 'list', name: 'T', definition: values.join(' ; ') });
		const drawn = listHistogram(atelier, 'T', 10, 148);
		// 148, 158, 168, 178, 188 : 188 tombe sur la dernière borne
		expect(drawn.ok && drawn.classCount).toBe(4);
	});

	it('« Écrire » : la ligne qui redonne ces classes, comme tapée', () => {
		expect(classesLine('T', 2.5, -10)).toBe('.classes T pas 2,5 de -10');
		expect(answer('.classes L pas 2,5 de -10').split('\n')[0]).toBe(
			'L regroupée en 12 classes de largeur 2,5, de −10 à 20 (12 valeurs)'
		);
	});
});

describe('l’action « Histogramme » de la carte', () => {
	function labels(atelier: Atelier, name: string) {
		return actionsFor(atelier.get(name)!, atelier).map((a) => a.label);
	}

	it('à côté de « Diagramme en bâtons », sur une liste de nombres seulement', () => {
		const { atelier } = session();
		const shown = labels(atelier, 'L');
		expect(shown.indexOf('Histogramme')).toBe(shown.indexOf('Diagramme en bâtons') + 1);
		expect(labels(atelier, 'C')).not.toContain('Histogramme');
	});

	it('affiche l’histogramme sous la liste, puis le retire ; sans ligne d’historique', () => {
		const { atelier } = session();
		const desk = new CalcDesk(atelier);
		desk.runFromPanel('histogram', 'L');
		expect(atelier.chartOf('L')).toEqual({ partner: null, kind: 'histogramme' });
		expect(labels(atelier, 'L')).toContain('Retirer l’histogramme');
		expect(desk.entries).toHaveLength(0);
		desk.runFromPanel('histogram', 'L');
		expect(atelier.chartOf('L')).toBeUndefined();
	});

	it('« Diagramme en bâtons » le remplace', () => {
		const { atelier } = session();
		const desk = new CalcDesk(atelier);
		desk.runFromPanel('histogram', 'L');
		desk.runFromPanel('chart', 'L');
		expect(atelier.chartOf('L')).toEqual({ partner: null });
	});

	it('une liste devenue qualitative n’a plus d’histogramme', () => {
		const { atelier } = session();
		atelier.toggleChart('L', null, 'histogramme');
		atelier.update('L', 'a ; b');
		expect(atelier.chartOf('L')).toBeUndefined();
	});
});
