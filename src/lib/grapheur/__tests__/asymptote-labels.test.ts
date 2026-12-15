/**
 * Placement des étiquettes d'asymptotes.
 *
 * Extrait du composant pour être testable : le défaut qui a motivé ce fichier
 * — aucune étiquette visible dans le viewport par défaut — était invisible
 * depuis les tests, et je ne l'avais pas vu en vérifiant à la main parce que
 * j'avais choisi mes propres cadrages.
 */

import { describe, it, expect } from 'vitest';
import { LABEL_LIMIT, placeAsymptoteLabels, plainTextOf } from '../asymptote-labels';
import { labelBoxCenterY, labelBoxHeight, labelBoxSpan } from '../label-box';
import type { FunctionAnalysis } from '../types';
import { DEFAULT_VIEWPORT, createTransformer } from '#lib/geometry-core/viewport/index.ts';

const SIZE = { width: 600, height: 600 };
const transformer = createTransformer(DEFAULT_VIEWPORT, SIZE.width, SIZE.height);

function analysisOf(partial: Partial<FunctionAnalysis>): FunctionAnalysis {
	return {
		functionId: 'f',
		roots: [],
		extrema: [],
		verticalAsymptotes: [],
		horizontalAsymptotes: [],
		obliqueAsymptotes: [],
		polynomialAsymptotes: [],
		...partial
	};
}

describe('placeAsymptoteLabels', () => {
	it('place une étiquette pour chaque asymptote courbe du viewport par défaut', () => {
		// Les cinq cas que les tests de détection figent. Avec un ancrage fixe
		// aux deux tiers de la branche, TOUS tombaient hors cadre.
		// Seules les asymptotes qui TRAVERSENT le cadre méritent une étiquette :
		// y = x² + 20x + 400 vaut au minimum 300, elle est hors champ et ne doit
		// rien afficher — c'est testé plus bas.
		const courbes = [
			[0, 0, 1], // y = x²
			[2, 3, 1] // y = x² + 3x + 2
		];

		for (const coefficients of courbes) {
			const labels = placeAsymptoteLabels(
				analysisOf({
					polynomialAsymptotes: [{ coefficients, functionId: 'f', direction: 'both' }]
				}),
				transformer,
				SIZE
			);
			expect(labels.length, `y = [${coefficients}]`).toBe(1);
			expect(labels[0].y).toBeGreaterThanOrEqual(0);
			expect(labels[0].y).toBeLessThanOrEqual(SIZE.height);
		}
	});

	it('place une étiquette pour une oblique raide', () => {
		for (const [m, b] of [
			[1, 5],
			[5, 0]
		]) {
			const labels = placeAsymptoteLabels(
				analysisOf({ obliqueAsymptotes: [{ m, b, functionId: 'f', direction: 'both' }] }),
				transformer,
				SIZE
			);
			expect(labels.length, `y = ${m}x + ${b}`).toBe(1);
		}
	});

	it('ne superpose pas les étiquettes de pôles voisins', () => {
		// tan(x) a un pôle tous les π. Une ordonnée d'ancrage constante les
		// empilait en escalier dans le coin, loin de leurs pôles.
		const labels = placeAsymptoteLabels(
			analysisOf({
				verticalAsymptotes: [-7.85, -4.71, -1.57, 1.57, 4.71, 7.85].map((x) => ({
					x,
					functionId: 'f',
					behavior: 'both' as const
				}))
			}),
			transformer,
			SIZE,
			{ limit: Infinity }
		);

		expect(labels.length).toBe(6);

		// Les pôles éloignés ne s'empilent plus : seuls ceux qui se recouvrent
		// vraiment (94 px d'écart pour des boîtes de 120) se décalent. Avant, la
		// bande ignorait l'abscisse et les six descendaient en escalier depuis
		// le coin, quelle que soit leur distance.
		const rows = labels.map((label) => Math.round(label.y / 22));
		expect(new Set(rows).size).toBeLessThanOrEqual(3);
		expect(Math.max(...rows) - Math.min(...rows)).toBeLessThan(5);
	});

	// E6 (2026-11-23) : tan(x) sur [−10 ; 10], cadre de 912 px — la boîte de
	// `x = 5π/2`, retournée à gauche près du bord, recouvrait `x = 3π/2`
	it('ne superpose pas les boîtes AFFICHÉES, bascule à gauche comprise', () => {
		const size = { width: 912, height: 564 };
		const wide = createTransformer(
			{ xMin: -10, xMax: 10, yMin: -10, yMax: 10 },
			size.width,
			size.height
		);
		const poles = [-5, -3, -1, 1, 3, 5].map((k) => (k * Math.PI) / 2);
		const labels = placeAsymptoteLabels(
			analysisOf({
				verticalAsymptotes: poles.map((x) => ({ x, functionId: 'f', behavior: 'both' as const }))
			}),
			wide,
			size,
			{ limit: Infinity }
		);
		expect(labels.length).toBe(6);
		const boxes = labels.map((label) => {
			const span = labelBoxSpan(label.x, label.text, size.width);
			const height = labelBoxHeight(label.latex);
			const center = labelBoxCenterY(label.y, height, size.height);
			return { ...span, top: center - height / 2, bottom: center + height / 2 };
		});
		for (const [i, a] of boxes.entries()) {
			for (const b of boxes.slice(i + 1)) {
				const overlapX = a.left < b.right && b.left < a.right;
				const overlapY = a.top < b.bottom && b.top < a.bottom;
				expect(overlapX && overlapY).toBe(false);
			}
		}
	});

	it('sépare les étiquettes de deux fonctions qui partagent une asymptote', () => {
		// 1/x et 2/x ont toutes deux y = 0 : les boîtes se posaient l'une sur
		// l'autre, chaque analyse repartant d'un placement vierge.
		const shared = (id: string): FunctionAnalysis =>
			analysisOf({
				functionId: id,
				horizontalAsymptotes: [{ y: 0, functionId: id, direction: 'both' }]
			});

		const labels = placeAsymptoteLabels([shared('f'), shared('g')], transformer, SIZE);
		expect(labels.length).toBe(2);
		expect(labels[0].y).not.toBe(labels[1].y);
	});
});

describe('asymptote hors du cadre', () => {
	it("n'étiquette pas ce qui ne se voit pas", () => {
		// y = x² + 20x + 400 a pour minimum 300 : invisible dans le viewport
		// par défaut. Une étiquette y serait un libellé sans trait.
		const labels = placeAsymptoteLabels(
			analysisOf({
				polynomialAsymptotes: [{ coefficients: [400, 20, 1], functionId: 'f', direction: 'both' }]
			}),
			transformer,
			SIZE
		);
		expect(labels).toEqual([]);
	});
});

describe('plainTextOf', () => {
	it('mesure la boîte sur ce qui est AFFICHÉ, pas sur le LaTeX', () => {
		// `GraphLabel` déduit la largeur du fond de `text.length * 7` alors qu'il
		// rend `latex` : 31 caractères de LaTeX donnaient 217 px de rectangle
		// sombre derrière une formule de 70.
		expect(plainTextOf('y = \\dfrac{1}{2} x + \\dfrac{1}{2}')).toBe('y = 1/2 x + 1/2');
		expect(plainTextOf('y = x^{2} + 3x + 2')).toBe('y = x^2 + 3x + 2');
		// Les limites symboliques écrivent e et π en macros : une lettre affichée.
		expect(plainTextOf('y = \\exponentialE')).toBe('y = e');
		expect(plainTextOf('y = \\frac{\\pi}{2}')).toBe('y = π/2');
		expect(plainTextOf('y = 0')).toBe('y = 0');
	});

	it('donne aux étiquettes exactes un texte plus court que leur LaTeX', () => {
		const analysis = analysisOf({
			obliqueAsymptotes: [
				{
					m: 0.5,
					b: 0.5,
					functionId: 'f',
					direction: 'both',
					exactLatex: 'y = \\dfrac{1}{2} x + \\dfrac{1}{2}'
				}
			]
		});

		const [label] = placeAsymptoteLabels(analysis, transformer, SIZE);
		expect(label.latex).toContain('dfrac');
		expect(label.text).not.toContain('\\');
		expect(label.text.length).toBeLessThan(label.latex.length);
	});
});

describe('couleur des étiquettes', () => {
	it('rattache chaque étiquette à sa courbe', () => {
		// Deux fonctions, deux couleurs : sans l'identifiant, le composant ne
		// peut pas savoir à laquelle emprunter la sienne.
		const labels = placeAsymptoteLabels(
			[
				analysisOf({
					functionId: 'f',
					horizontalAsymptotes: [{ y: 2, functionId: 'f', direction: 'both' }]
				}),
				analysisOf({
					functionId: 'g',
					verticalAsymptotes: [{ x: 3, functionId: 'g', behavior: 'both' }]
				})
			],
			transformer,
			SIZE
		);

		expect(labels.length).toBe(2);
		expect(labels.map((l) => l.functionId).sort()).toEqual(['f', 'g']);
	});
});

/**
 * Écart du lot 9 de verifs-auto (2026-10-26) : `1/(ln(x) − 1)` posait « x=2.718 »
 * (point décimal, et `e` non reconnu, alors que l'horizontale écrit « y = e »).
 */
describe('abscisse d’une asymptote verticale : constante reconnue, virgule décimale', () => {
	function verticalLabel(x: number) {
		const [label] = placeAsymptoteLabels(
			analysisOf({ verticalAsymptotes: [{ x, functionId: 'f', behavior: 'both' }] }),
			transformer,
			SIZE
		);
		return { latex: label.latex, text: label.text };
	}

	it('l’écriture exacte du registre l’emporte (C10b-4) : x = √2', () => {
		const [label] = placeAsymptoteLabels(
			analysisOf({
				verticalAsymptotes: [
					{ x: Math.SQRT2, functionId: 'f', behavior: 'both', exactLatex: 'x = \\sqrt{2}' }
				]
			}),
			transformer,
			SIZE
		);
		expect({ latex: label.latex, text: label.text }).toEqual({
			latex: 'x = \\sqrt{2}',
			text: 'x = √2'
		});
	});

	it('x = e', () => {
		expect(verticalLabel(Math.E)).toEqual({ latex: 'x = e', text: 'x = e' });
	});

	it('les pôles de tan : x = π/2, x = −3π/2', () => {
		expect(verticalLabel(Math.PI / 2)).toEqual({ latex: 'x = \\frac{\\pi}{2}', text: 'x = π/2' });
		expect(verticalLabel((-3 * Math.PI) / 2).latex).toBe('x = -\\frac{3\\pi}{2}');
		expect(verticalLabel(Math.PI).latex).toBe('x = \\pi');
	});

	it('un entier reste entier, un décimal prend la virgule', () => {
		expect(verticalLabel(3)).toEqual({ latex: 'x = 3', text: 'x = 3' });
		expect(verticalLabel(2.5)).toEqual({ latex: 'x = 2{,}5', text: 'x = 2,5' });
		expect(verticalLabel(-1.23456).text).toBe('x = -1,235');
	});

	it('une horizontale numérique prend la virgule aussi', () => {
		const [label] = placeAsymptoteLabels(
			analysisOf({ horizontalAsymptotes: [{ y: 0.5, functionId: 'f', direction: 'both' }] }),
			transformer,
			SIZE
		);
		expect(label.latex).toBe('y = 0{,}5');
		expect(label.text).toBe('y = 0,5');
	});
});

// V178 (2026-12-02, tranché par David) : tan x sur [−10 ; 10] posait six
// étiquettes qui couvraient la courbe. Au-delà de trois dans la fenêtre, les
// pointillés restent seuls ; l'étiquette de l'asymptote survolée apparaît.
describe('plafond des étiquettes (V178)', () => {
	const poles = [-7.85, -4.71, -1.57, 1.57, 4.71, 7.85];
	const tan = analysisOf({
		verticalAsymptotes: poles.map((x) => ({ x, functionId: 'f', behavior: 'both' as const }))
	});

	it('pose les étiquettes tant qu’il y en a trois au plus', () => {
		expect(LABEL_LIMIT).toBe(3);
		const three = analysisOf({
			verticalAsymptotes: poles
				.slice(0, 3)
				.map((x) => ({ x, functionId: 'f', behavior: 'both' as const }))
		});
		expect(placeAsymptoteLabels(three, transformer, SIZE)).toHaveLength(3);
	});

	it('n’en pose aucune au repos au-delà de trois', () => {
		expect(placeAsymptoteLabels(tan, transformer, SIZE)).toHaveLength(0);
	});

	it('compte les asymptotes de TOUTES les courbes', () => {
		const pair = (id: string, xs: number[]): FunctionAnalysis =>
			analysisOf({
				functionId: id,
				verticalAsymptotes: xs.map((x) => ({ x, functionId: id, behavior: 'both' as const }))
			});
		const labels = placeAsymptoteLabels(
			[pair('f', [-5, 5]), pair('g', [-2, 2])],
			transformer,
			SIZE
		);
		expect(labels).toHaveLength(0);
	});

	it('ne compte pas ce qui est hors du cadre', () => {
		const wide = analysisOf({
			verticalAsymptotes: [-50, 50, -1, 0.5, 2].map((x) => ({
				x,
				functionId: 'f',
				behavior: 'both' as const
			}))
		});
		expect(placeAsymptoteLabels(wide, transformer, SIZE)).toHaveLength(3);
	});

	it('montre l’étiquette de l’asymptote survolée, et elle seule', () => {
		const svgX = transformer.mathToSvg(1.57, 0).x;
		const labels = placeAsymptoteLabels(tan, transformer, SIZE, {
			cursor: { x: svgX + 4, y: 300 }
		});
		expect(labels).toHaveLength(1);
		expect(labels[0].latex).toBe('x = 1{,}57');
	});

	it('ne montre rien quand le pointeur est loin de toute asymptote', () => {
		const middle = (transformer.mathToSvg(-1.57, 0).x + transformer.mathToSvg(1.57, 0).x) / 2;
		const labels = placeAsymptoteLabels(tan, transformer, SIZE, {
			cursor: { x: middle, y: 300 }
		});
		expect(labels).toHaveLength(0);
	});

	it('repère aussi une horizontale survolée', () => {
		const many = analysisOf({
			verticalAsymptotes: poles.map((x) => ({ x, functionId: 'f', behavior: 'both' as const })),
			horizontalAsymptotes: [{ y: 3, functionId: 'f', direction: 'both' }]
		});
		const middle = (transformer.mathToSvg(-1.57, 0).x + transformer.mathToSvg(1.57, 0).x) / 2;
		const labels = placeAsymptoteLabels(many, transformer, SIZE, {
			cursor: { x: middle, y: transformer.mathToSvg(0, 3).y - 3 }
		});
		expect(labels).toHaveLength(1);
		expect(labels[0].latex).toBe('y = 3');
	});
});
