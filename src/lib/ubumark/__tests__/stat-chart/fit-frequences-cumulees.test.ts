/**
 * Polygone des fréquences cumulées à la largeur disponible (écart V288)
 * =====================================================================
 *
 * Choix A de David (2026-12-19) : sur un petit téléphone, le polygone ne défile
 * plus de côté (dernière graduation cachée). Il est redessiné à la largeur
 * disponible, texte à sa taille ; la dernière étiquette tient dans la marge
 * droite ; des étiquettes trop serrées sont écrites une sur deux (ou plus).
 */

import { describe, it, expect } from 'vitest';
import { parseStatChartContent } from '../../parser/stat-chart-parser';
import { buildStatChartScene, type CumulativeScene } from '../../utils/stat-chart-scene';
import { CLASS_SVG_MIN_WIDTH, fitClassFrame } from '../../utils/stat-chart-fit';

const PAD_LEFT = 44;

function polygon(source: string): CumulativeScene {
	const node = parseStatChartContent('frequences-cumulees', source);
	if (node.spec === null) throw new Error(`erreurs inattendues : ${JSON.stringify(node.errors)}`);
	return buildStatChartScene(node.spec) as CumulativeScene;
}

/** Le cas relevé (7a56029d) : cinq classes de 20 minutes, de 0 à 100 */
const APPELS = polygon(
	[
		'axes: Durée (min) ; Fréquence cumulée',
		'[0 ; 20[ = 30',
		'[20 ; 40[ = 20',
		'[40 ; 60[ = 20',
		'[60 ; 80[ = 20',
		'[80 ; 100[ = 10'
	].join('\n')
);

/** Deux étiquettes écrites voisines ne se touchent pas (7 px par caractère) */
function expectApart(
	shown: CumulativeScene['xTicks'],
	scene: CumulativeScene,
	plotWidth: number
): void {
	const span = scene.xMax - scene.xMin;
	for (let i = 1; i < shown.length; i++) {
		const px = ((shown[i].value - shown[i - 1].value) / span) * plotWidth;
		const half = ((shown[i].label.length + shown[i - 1].label.length) * 7) / 2;
		expect(px).toBeGreaterThanOrEqual(half);
	}
}

describe('fitClassFrame : largeur du dessin', () => {
	it('largeur pas encore mesurée (rendu serveur) : le dessin de `taille:`', () => {
		const fit = fitClassFrame(APPELS.pixelSize.width, PAD_LEFT, APPELS.xTicks, undefined);
		expect(fit.plotWidth).toBe(APPELS.pixelSize.width);
		expect(fit.viewWidth).toBe(PAD_LEFT + APPELS.pixelSize.width + fit.padRight);
	});

	it('place suffisante : le dessin de `taille:`, jamais élargi', () => {
		const fit = fitClassFrame(APPELS.pixelSize.width, PAD_LEFT, APPELS.xTicks, 2000);
		expect(fit.plotWidth).toBe(APPELS.pixelSize.width);
	});

	it('petit téléphone (260 px de place) : le dessin fait 260 px, il ne défile pas', () => {
		const fit = fitClassFrame(APPELS.pixelSize.width, PAD_LEFT, APPELS.xTicks, 260.4);
		expect(fit.viewWidth).toBe(260);
		expect(fit.plotWidth).toBe(260 - PAD_LEFT - fit.padRight);
	});

	it(`sous ${CLASS_SVG_MIN_WIDTH} px : ${CLASS_SVG_MIN_WIDTH} px, le dessin défile`, () => {
		const fit = fitClassFrame(APPELS.pixelSize.width, PAD_LEFT, APPELS.xTicks, 120);
		expect(fit.viewWidth).toBe(CLASS_SVG_MIN_WIDTH);
	});
});

describe('fitClassFrame : la dernière graduation tient dans le cadre', () => {
	it('« 100 » centré sur le bord droit du cadre : la marge droite en contient la moitié', () => {
		const fit = fitClassFrame(APPELS.pixelSize.width, PAD_LEFT, APPELS.xTicks, 260);
		// 3 chiffres de 7 px : 10,5 px de chaque côté du bord
		expect(fit.padRight).toBeGreaterThanOrEqual(11);
	});

	it('« 2 500 » au bout de l’axe : marge droite élargie', () => {
		const long = polygon(['[1500 ; 2000[ = 40', '[2000 ; 2500[ = 60'].join('\n'));
		const last = long.xTicks.at(-1)!.label;
		const fit = fitClassFrame(long.pixelSize.width, PAD_LEFT, long.xTicks, 260);
		expect(fit.padRight).toBeGreaterThanOrEqual((last.length * 7) / 2);
	});
});

describe('fitClassFrame : étiquettes des graduations', () => {
	it('place suffisante : toutes écrites', () => {
		const fit = fitClassFrame(APPELS.pixelSize.width, PAD_LEFT, APPELS.xTicks, 260);
		expect(fit.labelled.every(Boolean)).toBe(true);
	});

	it('beaucoup de bornes serrées : une sur deux ou plus, sans qu’elles se touchent', () => {
		const rows = Array.from(
			{ length: 12 },
			(_, i) => `[${1000 + 100 * i} ; ${1100 + 100 * i}[ = 5`
		).join('\n');
		const serre = polygon(rows);
		const fit = fitClassFrame(serre.pixelSize.width, PAD_LEFT, serre.xTicks, 260);
		const shown = serre.xTicks.flatMap((t, i) => (fit.labelled[i] ? [t] : []));
		expect(shown.length).toBeLessThan(serre.xTicks.length);
		expectApart(shown, serre, fit.plotWidth);
	});

	it('11 classes, une étiquette sur deux : la dernière borne est quand même écrite', () => {
		const rows = Array.from(
			{ length: 11 },
			(_, i) => `[${1000 + 100 * i} ; ${1100 + 100 * i}[ = 5`
		).join('\n');
		const serre = polygon(rows);
		const fit = fitClassFrame(serre.pixelSize.width, PAD_LEFT, serre.xTicks, 260);
		expect(fit.labelled.at(-1)).toBe(true);
		expect(fit.labelled[0]).toBe(true);
		const shown = serre.xTicks.flatMap((t, i) => (fit.labelled[i] ? [t] : []));
		expectApart(shown, serre, fit.plotWidth);
	});
});
