import { describe, expect, it } from 'vitest';

import { figureProperties, type Point } from './figure-geometry.ts';
import {
	drawFigureGrid,
	FIGURE_CARDS,
	FIGURE_QUESTIONS,
	figureLabel,
	figurePropertiesOf,
	figureQuestionFact,
	figureQuestionKey,
	figureSignature,
	type FigureQuestion
} from './figures.ts';
import { GRID_SIZE } from './pack-id.ts';
import { answerQuestion, questionFact, questionKey, questionText } from './questions.ts';

// Générateur pseudo-aléatoire déterministe (mulberry32) pour les tests
function seeded(seed: number): () => number {
	let a = seed;
	return () => {
		a = (a + 0x6d2b79f5) | 0;
		let t = Math.imul(a ^ (a >>> 15), 1 | a);
		t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
		return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
	};
}

function cardNamed(name: string): number {
	const card = FIGURE_CARDS.findIndex((f) => f.name === name);
	if (card < 0) throw new Error(`pas de ${name}`);
	return card;
}

/** Les segments [a b] et [c d] se coupent-ils (hors extrémités communes) ? */
function crosses(a: Point, b: Point, c: Point, d: Point): boolean {
	const side = (p: Point, q: Point, r: Point) =>
		Math.sign((q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0]));
	return side(a, b, c) * side(a, b, d) < 0 && side(c, d, a) * side(c, d, b) < 0;
}

const RECTANGLE: FigureQuestion = { kind: 'fig_rectangle' };
const RHOMBUS: FigureQuestion = { kind: 'fig_rhombus' };

describe('le calcul des propriétés', () => {
	it('carré : 4 axes, rectangle ET losange', () => {
		const p = figureProperties([
			[0, 0],
			[4, 0],
			[4, 4],
			[0, 4]
		]);
		expect(p).toEqual({
			sides: 4,
			rightAngles: 4,
			rightAngle: true,
			allSidesEqual: true,
			twoSidesEqual: true,
			parallelSides: true,
			axes: 4,
			rectangle: true,
			rhombus: true
		});
	});

	it('compte les axes des figures connues', () => {
		const axes = (points: Point[]) => figureProperties(points).axes;
		expect(
			axes([
				[0, 0],
				[6, 0],
				[6, 2],
				[0, 2]
			])
		).toBe(2); // rectangle
		expect(
			axes([
				[0, 2],
				[3, 0],
				[6, 2],
				[3, 4]
			])
		).toBe(2); // losange
		expect(
			axes([
				[0, 0],
				[7, 0],
				[9, 4],
				[2, 4]
			])
		).toBe(0); // parallélogramme
		expect(
			axes([
				[0, 0],
				[10, 0],
				[7, 4],
				[3, 4]
			])
		).toBe(1); // trapèze isocèle
		expect(
			axes([
				[0, 0],
				[8, 0],
				[4, 7]
			])
		).toBe(1); // triangle isocèle
		expect(
			axes([
				[0, 0],
				[8, 0],
				[3, 5]
			])
		).toBe(0); // triangle quelconque
		expect(
			axes([
				[0, 0],
				[6, 0],
				[6, 2],
				[2, 2],
				[2, 6],
				[0, 6]
			])
		).toBe(1); // équerre symétrique
	});

	it('figures non convexes du catalogue : axes et angles droits saillants', () => {
		const byPoints = (first: Point, n: number) =>
			figurePropertiesOf(
				FIGURE_CARDS.findIndex(
					(f) => f.points.length === n && f.points[0][0] === first[0] && f.points[0][1] === first[1]
				)
			);
		const cross = byPoints([2, 0], 12);
		expect([cross.axes, cross.rightAngles]).toEqual([4, 8]); // les 4 coins rentrants ne comptent pas
		const tee = byPoints([3, 0], 8);
		expect([tee.axes, tee.rightAngles]).toEqual([1, 6]);
		const bracket = figureProperties([
			[0, 0],
			[6, 0],
			[6, 2],
			[2, 2],
			[2, 7],
			[0, 7]
		]);
		expect([bracket.axes, bracket.rightAngles]).toEqual([0, 5]); // le coin (2, 2) est rentrant
		const house = figureProperties([
			[0, 0],
			[6, 0],
			[6, 5],
			[3, 8],
			[0, 5]
		]);
		expect([house.axes, house.rightAngles]).toEqual([1, 3]); // le toit aussi est droit
	});

	it('le sens de parcours ne change pas les angles droits', () => {
		const bracket: Point[] = [
			[0, 0],
			[6, 0],
			[6, 2],
			[2, 2],
			[2, 7],
			[0, 7]
		];
		expect(figureProperties([...bracket].reverse()).rightAngles).toBe(5);
	});

	it('reconnaît angle droit et côtés parallèles sur une figure penchée', () => {
		const p = figureProperties([
			[0, 0],
			[6, 3],
			[4, 7],
			[-2, 4]
		]);
		expect(p.rectangle).toBe(true);
		expect(p.rhombus).toBe(false);
		expect(p.parallelSides).toBe(true);
	});
});

describe('le catalogue du pack des figures', () => {
	it('chaque figure est un vrai polygone : pas deux fois la même, côtés qui ne se croisent pas', () => {
		const seen = new Set<string>();
		for (const { points } of FIGURE_CARDS) {
			const key = JSON.stringify(points);
			expect(seen.has(key)).toBe(false);
			seen.add(key);
			const n = points.length;
			for (let i = 0; i < n; i++)
				for (let j = i + 2; j < n; j++) {
					if (i === 0 && j === n - 1) continue;
					expect(crosses(points[i], points[(i + 1) % n], points[j], points[(j + 1) % n])).toBe(
						false
					);
				}
		}
	});

	// Le nom est la seule déclaration : il doit dire vrai sur les sommets.
	it('le nom de chaque figure s’accorde avec ses sommets', () => {
		FIGURE_CARDS.forEach(({ name }, card) => {
			const p = figurePropertiesOf(card);
			const where = `${name} n°${card}`;
			if (name.startsWith('triangle')) {
				expect(p.sides, where).toBe(3);
				expect(p.rightAngle, where).toBe(name.includes('rectangle'));
				expect(p.twoSidesEqual, where).toBe(
					name.includes('isocèle') || name.includes('équilatéral')
				);
				expect(p.allSidesEqual, where).toBe(name.includes('équilatéral'));
			}
			if (['quadrilatère', 'cerf-volant'].includes(name)) {
				expect(p.sides, where).toBe(4);
				expect(p.parallelSides, where).toBe(false);
			}
			if (name === 'cerf-volant') {
				expect(p.axes, where).toBe(1);
				expect(p.twoSidesEqual, where).toBe(true);
			}
			if (name.startsWith('trapèze')) {
				expect(p.parallelSides, where).toBe(true);
				expect(p.rectangle || p.rhombus, where).toBe(false);
				expect(p.rightAngle, where).toBe(name === 'trapèze rectangle');
				expect(p.axes, where).toBe(name === 'trapèze isocèle' ? 1 : 0);
			}
			if (name === 'parallélogramme') {
				expect(p.parallelSides, where).toBe(true);
				expect([p.rightAngle, p.rhombus, p.axes], where).toEqual([false, false, 0]);
			}
			if (name === 'rectangle') expect([p.rectangle, p.rhombus], where).toEqual([true, false]);
			if (name === 'losange') expect([p.rectangle, p.rhombus], where).toEqual([false, true]);
			if (name === 'carré') expect([p.rectangle, p.rhombus], where).toEqual([true, true]);
			if (name.startsWith('pentagone')) expect(p.sides, where).toBe(5);
			if (name.startsWith('hexagone')) expect(p.sides, where).toBe(6);
			if (name === 'octogone') expect(p.sides, where).toBe(8);
			if (name === 'polygone à 12 côtés') expect(p.sides, where).toBe(12);
			if (name.endsWith('régulier')) {
				expect(p.allSidesEqual, where).toBe(true);
				expect(p.axes, where).toBe(p.sides);
			}
		});
	});

	it('assez de figures que les questions départagent pour remplir une grille', () => {
		const signatures = new Set(FIGURE_CARDS.map((_, card) => figureSignature(card)));
		expect(signatures.size).toBeGreaterThanOrEqual(GRID_SIZE + 4);
	});
});

describe('les questions du pack des figures', () => {
	it('clés toutes différentes, assez courtes pour la route du duel (30)', () => {
		const keys = FIGURE_QUESTIONS.map(figureQuestionKey);
		expect(new Set(keys).size).toBe(keys.length);
		for (const key of keys) expect(key.length).toBeLessThanOrEqual(30);
	});

	it('chaque question coupe le catalogue (ni toujours oui, ni toujours non)', () => {
		for (const question of FIGURE_QUESTIONS) {
			const answers = FIGURE_CARDS.map((_, card) =>
				figureSignature(card).charAt(FIGURE_QUESTIONS.indexOf(question))
			);
			expect(new Set(answers).size, figureQuestionKey(question)).toBe(2);
		}
	});

	it('un carré est un rectangle et un losange, et la correction le dit', () => {
		const square = cardNamed('carré');
		expect(figureQuestionFact(square, RECTANGLE)).toBe(
			'ce carré est un rectangle (4 angles droits)'
		);
		expect(figureQuestionFact(square, RHOMBUS)).toBe(
			'ce carré est un losange (4 côtés de même longueur)'
		);
		expect(figureQuestionFact(cardNamed('losange'), RECTANGLE)).toBe(
			'ce losange n’est pas un rectangle'
		);
	});

	it('les corrections disent le vrai nombre de côtés et d’axes', () => {
		const triangle = cardNamed('triangle');
		expect(figureQuestionFact(triangle, { kind: 'fig_sides', sides: 4 })).toBe(
			'ce triangle a 3 côtés'
		);
		expect(figureQuestionFact(cardNamed('rectangle'), { kind: 'fig_many_axes' })).toBe(
			'ce rectangle a 2 axes de symétrie'
		);
		expect(figureQuestionFact(cardNamed('triangle isocèle'), { kind: 'fig_many_axes' })).toBe(
			'ce triangle isocèle a un seul axe de symétrie'
		);
		expect(figureQuestionFact(triangle, { kind: 'fig_axis' })).toBe(
			'ce triangle n’a pas d’axe de symétrie'
		);
		expect(figureLabel(cardNamed('carré'))).toBe('le carré');
		expect(figureLabel(cardNamed('hexagone'))).toBe('l’hexagone');
		expect(figureQuestionFact(cardNamed('hexagone'), { kind: 'fig_sides', sides: 4 })).toBe(
			'cet hexagone a 6 côtés'
		);
		expect(figureQuestionFact(cardNamed('octogone'), { kind: 'fig_axis' })).toBe(
			'cet octogone a un seul axe de symétrie'
		);
		expect(figureQuestionFact(cardNamed('carré'), { kind: 'fig_right_angle' })).toBe(
			'ce carré a 4 angles droits'
		);
		expect(figureQuestionFact(cardNamed('triangle rectangle'), { kind: 'fig_right_angle' })).toBe(
			'ce triangle rectangle a un angle droit'
		);
	});
});

describe('les questions des figures passent par questions.ts', () => {
	it('réponse, texte, correction et clé', () => {
		const square = cardNamed('carré');
		expect(answerQuestion(square, RECTANGLE)).toBe(true);
		expect(answerQuestion(cardNamed('losange'), RECTANGLE)).toBe(false);
		expect(questionText(RHOMBUS)).toBe('Ta figure est-elle un losange ?');
		expect(questionFact(square, RHOMBUS)).toBe(
			'ce carré est un losange (4 côtés de même longueur)'
		);
		expect(questionKey({ kind: 'fig_sides', sides: 3 })).toBe('fig_sides:3');
	});
});

describe('le tirage d’une grille de figures', () => {
	it('24 cartes différentes, que les questions départagent toutes deux à deux', () => {
		for (let seed = 1; seed <= 200; seed++) {
			const grid = drawFigureGrid(seeded(seed));
			expect(grid).toHaveLength(GRID_SIZE);
			expect(new Set(grid.map(figureSignature)).size).toBe(GRID_SIZE);
			expect([...grid].sort((a, b) => a - b)).toEqual(grid);
		}
	});

	it('rejouable : même graine, même grille ; graines différentes, grilles différentes', () => {
		expect(drawFigureGrid(seeded(7))).toEqual(drawFigureGrid(seeded(7)));
		expect(drawFigureGrid(seeded(7))).not.toEqual(drawFigureGrid(seeded(8)));
	});
});
