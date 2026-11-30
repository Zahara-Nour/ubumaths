/**
 * Travail libre : placement de la roue et du nuage (chantier `travail-libre`, PR 2)
 */
import { describe, expect, it } from 'vitest';
import { MAX_FLAT_LABELS, packBubbles, wheelSlices, wrapLabel } from '../layout.ts';

describe('wheelSlices', () => {
	it('une part par branche, la première en haut', () => {
		const slices = wheelSlices(8, 360, 60, 170);
		expect(slices).toHaveLength(8);
		// Première part : étiquette au-dessus du centre, à droite de l'axe
		expect(slices[0].labelY).toBeLessThan(180);
		expect(slices[0].labelX).toBeGreaterThan(180);
	});

	it('étiquettes à plat jusqu’à 8 branches, le long du rayon au-delà, jamais à l’envers', () => {
		expect(wheelSlices(MAX_FLAT_LABELS, 360, 60, 170).every((s) => s.labelRotation === 0)).toBe(
			true
		);
		const radial = wheelSlices(13, 360, 60, 170);
		expect(radial.some((s) => s.labelRotation !== 0)).toBe(true);
		expect(radial.every((s) => s.labelRotation > -90 && s.labelRotation <= 90)).toBe(true);
	});

	it('une seule branche : un anneau entier', () => {
		const [slice] = wheelSlices(1, 360, 60, 170);
		expect(slice.path).toMatch(/Z$/);
		expect(slice.labelRotation).toBe(0);
	});
});

describe('wrapLabel', () => {
	it('coupe aux espaces, sans dépasser la ligne', () => {
		expect(wrapLabel('Entiers : priorités opératoires', 12)).toEqual([
			'Entiers :',
			'priorités',
			'opératoires'
		]);
		expect(wrapLabel('Aires', 12)).toEqual(['Aires']);
	});
});

describe('packBubbles', () => {
	const W = 360;
	const H = 440;

	function sansChevauchement(bubbles: { x: number; y: number; r: number }[]) {
		for (const [i, a] of bubbles.entries()) {
			expect(a.x - a.r).toBeGreaterThanOrEqual(0);
			expect(a.x + a.r).toBeLessThanOrEqual(W);
			expect(a.y - a.r).toBeGreaterThanOrEqual(0);
			expect(a.y + a.r).toBeLessThanOrEqual(H);
			for (const b of bubbles.slice(i + 1)) {
				expect(Math.hypot(a.x - b.x, a.y - b.y)).toBeGreaterThanOrEqual(a.r + b.r);
			}
		}
	}

	it('8 notions de poids très différents : dans le cadre, sans chevauchement', () => {
		const poids = [40, 21, 20, 13, 10, 6, 3, 2];
		const bubbles = packBubbles(poids, (p) => p, W, H, 44);
		expect(bubbles).toHaveLength(8);
		sansChevauchement(bubbles);
		// La plus lourde est la plus grosse ; la plus légère garde le rayon minimal
		expect(bubbles[0].item).toBe(40);
		expect(bubbles[0].r).toBeGreaterThan(bubbles[7].r);
		expect(bubbles[7].r).toBeGreaterThanOrEqual(44);
	});

	it('une seule notion : au centre', () => {
		const [bubble] = packBubbles([5], (p) => p, W, H, 44);
		expect(bubble.x).toBe(W / 2);
		expect(bubble.y).toBe(H / 2);
	});

	it('aucune notion : rien', () => {
		expect(packBubbles([], () => 1, W, H, 44)).toEqual([]);
	});

	it('rang donné : les premiers au centre, avant les plus gros (vu en classe en tête)', () => {
		const items = [
			{ id: 'gros', poids: 40, rang: 1 },
			{ id: 'vu', poids: 2, rang: 0 },
			{ id: 'moyen', poids: 10, rang: 1 }
		];
		const bubbles = packBubbles(
			items,
			(i) => i.poids,
			W,
			H,
			44,
			(i) => i.rang
		);
		expect(bubbles.map((b) => b.item.id)).toEqual(['vu', 'gros', 'moyen']);
		expect(bubbles[0].x).toBeCloseTo(W / 2);
		expect(bubbles[0].y).toBeCloseTo(H / 2);
		// Les tailles restent celles des poids
		expect(bubbles[1].r).toBeGreaterThan(bubbles[0].r);
		sansChevauchement(bubbles);
	});
});

describe('wheelSlices : pastille', () => {
	it('près du bord extérieur, au milieu de la part', () => {
		const [first] = wheelSlices(4, 360, 60, 170);
		const distance = Math.hypot(first.dotX - 180, first.dotY - 180);
		expect(distance).toBeGreaterThan(150);
		expect(distance).toBeLessThan(170);
		expect(first.dotX).toBeGreaterThan(180);
		expect(first.dotY).toBeLessThan(180);
	});
});
