/**
 * Le Polonais masqué : le pack des figures planes (CM2, 6e). Lot 5 du journal
 * docs/archive/wip/qui-est-ce-progress.md : figures codées (angles droits, côtés égaux), questions
 * « Est-ce un rectangle ? » et « Est-ce un losange ? » (un carré est les deux), ni cercle, ni
 * centre de symétrie, ni angles aigus ou obtus.
 *
 * Une carte est un NUMÉRO : son rang dans `FIGURE_CARDS`. Chaque figure n'est rangée qu'avec
 * ses sommets et son nom : toutes les réponses sont calculées (`figure-geometry.ts`).
 */

import { figureProperties, type FigureProperties, type Point } from './figure-geometry.ts';
import { GRID_SIZE } from './pack-id.ts';

// ============================================================================
// Types
// ============================================================================

export interface Figure {
	/** Le nom de la figure, sans article : « triangle isocèle », « carré ». Tous masculins. */
	name: string;
	/** Les sommets dans l'ordre du tour, repère mathématique (y vers le haut). */
	points: readonly Point[];
}

export type FigureSides = 3 | 4;

export type FigureQuestion =
	| { kind: 'fig_sides'; sides: FigureSides }
	| { kind: 'fig_more_than_4' }
	| { kind: 'fig_right_angle' }
	| { kind: 'fig_all_equal' }
	| { kind: 'fig_two_equal' }
	| { kind: 'fig_parallel' }
	| { kind: 'fig_axis' }
	| { kind: 'fig_many_axes' }
	| { kind: 'fig_rectangle' }
	| { kind: 'fig_rhombus' };

// ============================================================================
// Constantes
// ============================================================================

/** Polygone régulier à n sommets, de rayon r, un sommet dans la direction `start`. */
function regular(n: number, r: number, start: number): Point[] {
	return Array.from({ length: n }, (_, i): Point => {
		const angle = start + (2 * Math.PI * i) / n;
		return [r * Math.cos(angle), r * Math.sin(angle)];
	});
}

const UP = Math.PI / 2;

/**
 * Le catalogue. Une même famille y est plusieurs fois (tournée, allongée) : le tirage n'en garde
 * qu'une par grille quand elles répondent pareil à tout.
 */
// prettier-ignore
export const FIGURE_CARDS: readonly Figure[] = [
	// Triangles
	{ name: 'triangle', points: [[0, 0], [8, 0], [3, 5]] },
	{ name: 'triangle', points: [[0, 0], [9, 2], [2, 6]] },
	{ name: 'triangle rectangle', points: [[0, 0], [8, 0], [0, 5]] },
	{ name: 'triangle rectangle', points: [[0, 0], [6, 3], [4, 7]] },
	{ name: 'triangle isocèle', points: [[0, 0], [8, 0], [4, 7]] },
	{ name: 'triangle isocèle', points: [[0, 6], [6, 6], [3, 0]] },
	{ name: 'triangle rectangle isocèle', points: [[0, 0], [6, 0], [0, 6]] },
	{ name: 'triangle rectangle isocèle', points: [[0, 0], [6, 0], [3, 3]] },
	{ name: 'triangle équilatéral', points: regular(3, 5, UP) },
	{ name: 'triangle équilatéral', points: regular(3, 5, -UP) },
	// Quadrilatères
	{ name: 'quadrilatère', points: [[0, 0], [7, 1], [8, 6], [2, 5]] },
	{ name: 'quadrilatère', points: [[0, 0], [7, 0], [8, 5], [0, 3]] },
	{ name: 'quadrilatère', points: [[0, 0], [5, 0], [8, 4], [1, 6]] },
	{ name: 'quadrilatère', points: [[0, 0], [4, 2], [8, 0], [4, 8]] },
	{ name: 'trapèze', points: [[0, 0], [9, 0], [7, 4], [1, 4]] },
	{ name: 'trapèze rectangle', points: [[0, 0], [9, 0], [6, 4], [0, 4]] },
	{ name: 'trapèze rectangle', points: [[0, 0], [8, 0], [4, 4], [0, 4]] },
	{ name: 'trapèze isocèle', points: [[0, 0], [10, 0], [7, 4], [3, 4]] },
	{ name: 'parallélogramme', points: [[0, 0], [7, 0], [9, 4], [2, 4]] },
	{ name: 'parallélogramme', points: [[0, 0], [6, 2], [8, 6], [2, 4]] },
	{ name: 'rectangle', points: [[0, 0], [9, 0], [9, 5], [0, 5]] },
	{ name: 'rectangle', points: [[0, 0], [6, 3], [4, 7], [-2, 4]] },
	{ name: 'losange', points: [[0, 4], [3, 0], [6, 4], [3, 8]] },
	{ name: 'losange', points: [[0, 0], [5, 0], [8, 4], [3, 4]] },
	{ name: 'carré', points: [[0, 0], [6, 0], [6, 6], [0, 6]] },
	{ name: 'carré', points: [[3, 0], [6, 3], [3, 6], [0, 3]] },
	{ name: 'cerf-volant', points: [[3, 0], [6, 4], [3, 9], [0, 4]] },
	{ name: 'cerf-volant', points: [[3, 0], [6, 5], [3, 8], [0, 5]] },
	{ name: 'cerf-volant', points: [[0, 0], [8, 2], [6.8, 6.8], [2, 8]] },
	// Plus de quatre côtés
	{ name: 'pentagone', points: [[0, 0], [7, 0], [9, 4], [4, 7], [-1, 3]] },
	{ name: 'pentagone', points: [[0, 0], [8, 0], [9, 3], [5, 6], [1, 6]] },
	{ name: 'pentagone', points: [[0, 0], [7, 0], [8, 4], [3, 7], [0, 4]] },
	{ name: 'pentagone', points: [[0, 0], [6, 0], [6, 5], [3, 8], [0, 5]] },
	{ name: 'pentagone régulier', points: regular(5, 5, UP) },
	// voulu : deux côtés égaux et parallèles, sans axe (un profil que nulle autre figure n'a)
	{ name: 'hexagone', points: [[0, 0], [5, -1], [9, 2], [8, 6], [3, 8], [-1, 4]] },
	{ name: 'hexagone', points: [[0, 3], [2, 0], [8, 0], [10, 3], [8, 6], [2, 6]] },
	{ name: 'hexagone', points: [[0, 0], [6, 0], [6, 2], [2, 2], [2, 7], [0, 7]] },
	{ name: 'hexagone', points: [[0, 0], [6, 0], [6, 2], [2, 2], [2, 6], [0, 6]] },
	{ name: 'hexagone régulier', points: regular(6, 5, 0) },
	{ name: 'octogone', points: [[3, 0], [5, 0], [5, 6], [8, 6], [8, 8], [0, 8], [0, 6], [3, 6]] },
	{ name: 'polygone à 12 côtés', points: [[2, 0], [4, 0], [4, 2], [6, 2], [6, 4], [4, 4], [4, 6], [2, 6], [2, 4], [0, 4], [0, 2], [2, 2]] }
];

/** Les questions du pack, dans l'ordre où la liste les montre. */
export const FIGURE_QUESTIONS: readonly FigureQuestion[] = [
	{ kind: 'fig_sides', sides: 3 },
	{ kind: 'fig_sides', sides: 4 },
	{ kind: 'fig_more_than_4' },
	{ kind: 'fig_right_angle' },
	{ kind: 'fig_all_equal' },
	{ kind: 'fig_two_equal' },
	{ kind: 'fig_parallel' },
	{ kind: 'fig_axis' },
	{ kind: 'fig_many_axes' },
	{ kind: 'fig_rectangle' },
	{ kind: 'fig_rhombus' }
];

/** Les propriétés de chaque carte, calculées une fois. */
const PROPERTIES: readonly FigureProperties[] = FIGURE_CARDS.map((f) => figureProperties(f.points));

// ============================================================================
// Fonctions
// ============================================================================

export function isFigureCard(card: number): boolean {
	return Number.isInteger(card) && card >= 0 && card < FIGURE_CARDS.length;
}

export function figureOf(card: number): Figure {
	if (!isFigureCard(card)) throw new Error(`Carte inconnue du pack des figures : ${card}`);
	return FIGURE_CARDS[card];
}

export function figurePropertiesOf(card: number): FigureProperties {
	figureOf(card);
	return PROPERTIES[card];
}

/** La carte nommée : « le carré », « le triangle isocèle ». */
export function figureLabel(card: number): string {
	return `${startsWithVowel(figureOf(card).name) ? 'l’' : 'le '}${figureOf(card).name}`;
}

/**
 * La lettre d'une carte : sa place dans la grille, A pour la première, X pour la 24e (D34).
 * « ? » pour une carte absente ou au-delà de Z (sauvegarde bricolée) : l'écran ne plante pas.
 */
export function figureLetter(grid: readonly number[], card: number): string {
	const index = grid.indexOf(card);
	if (index < 0 || index >= 26) return '?';
	return String.fromCharCode(65 + index);
}

export function isFigureQuestion(question: { kind: string }): question is FigureQuestion {
	return question.kind.startsWith('fig_');
}

export function answerFigureQuestion(card: number, question: FigureQuestion): boolean {
	const p = figurePropertiesOf(card);
	switch (question.kind) {
		case 'fig_sides':
			return p.sides === question.sides;
		case 'fig_more_than_4':
			return p.sides > 4;
		case 'fig_right_angle':
			return p.rightAngle;
		case 'fig_all_equal':
			return p.allSidesEqual;
		case 'fig_two_equal':
			return p.twoSidesEqual;
		case 'fig_parallel':
			return p.parallelSides;
		case 'fig_axis':
			return p.axes >= 1;
		case 'fig_many_axes':
			return p.axes > 1;
		case 'fig_rectangle':
			return p.rectangle;
		case 'fig_rhombus':
			return p.rhombus;
	}
}

export function figureQuestionText(question: FigureQuestion): string {
	switch (question.kind) {
		case 'fig_sides':
			return `Ta figure a-t-elle ${question.sides} côtés ?`;
		case 'fig_more_than_4':
			return 'Ta figure a-t-elle plus de 4 côtés ?';
		case 'fig_right_angle':
			return 'Ta figure a-t-elle un angle droit ?';
		case 'fig_all_equal':
			return 'Tous ses côtés ont-ils la même longueur ?';
		case 'fig_two_equal':
			return 'A-t-elle deux côtés de même longueur ?';
		case 'fig_parallel':
			return 'A-t-elle deux côtés parallèles ?';
		case 'fig_axis':
			return 'A-t-elle un axe de symétrie ?';
		case 'fig_many_axes':
			return 'A-t-elle plus d’un axe de symétrie ?';
		case 'fig_rectangle':
			return 'Ta figure est-elle un rectangle ?';
		case 'fig_rhombus':
			return 'Ta figure est-elle un losange ?';
	}
}

function axesFact(axes: number): string {
	if (axes === 0) return 'n’a pas d’axe de symétrie';
	if (axes === 1) return 'a un seul axe de symétrie';
	return `a ${axes} axes de symétrie`;
}

/** « hexagone », « octogone » : élision (« l’hexagone », « cet hexagone »), h muet compris. */
function startsWithVowel(name: string): boolean {
	return /^[aeiouyéèh]/i.test(name);
}

/** Ce qui est vrai pour la carte, en clair : « ce carré est un rectangle (4 angles droits) ». */
export function figureQuestionFact(card: number, question: FigureQuestion): string {
	const { name } = figureOf(card);
	const subject = `${startsWithVowel(name) ? 'cet' : 'ce'} ${name}`;
	const p = figurePropertiesOf(card);
	const yes = answerFigureQuestion(card, question);
	switch (question.kind) {
		case 'fig_sides':
		case 'fig_more_than_4':
			return `${subject} a ${p.sides} côtés`;
		case 'fig_right_angle':
			if (!yes) return `${subject} n’a pas d’angle droit`;
			return p.rightAngles === 1
				? `${subject} a un angle droit`
				: `${subject} a ${p.rightAngles} angles droits`;
		case 'fig_all_equal':
			return yes
				? `${subject} a tous ses côtés de même longueur`
				: `${subject} n’a pas tous ses côtés de même longueur`;
		case 'fig_two_equal':
			return yes
				? `${subject} a deux côtés de même longueur`
				: `${subject} n’a pas deux côtés de même longueur`;
		case 'fig_parallel':
			return yes ? `${subject} a deux côtés parallèles` : `${subject} n’a pas de côtés parallèles`;
		case 'fig_axis':
		case 'fig_many_axes':
			return `${subject} ${axesFact(p.axes)}`;
		case 'fig_rectangle':
			return yes
				? `${subject} est un rectangle (4 angles droits)`
				: `${subject} n’est pas un rectangle`;
		case 'fig_rhombus':
			return yes
				? `${subject} est un losange (4 côtés de même longueur)`
				: `${subject} n’est pas un losange`;
	}
}

export function figureQuestionKey(question: FigureQuestion): string {
	return question.kind === 'fig_sides' ? `fig_sides:${question.sides}` : question.kind;
}

/** Les réponses d'une carte à toutes les questions : deux cartes de même signature sont inséparables. */
export function figureSignature(card: number): string {
	return FIGURE_QUESTIONS.map((q) => (answerFigureQuestion(card, q) ? '1' : '0')).join('');
}

/**
 * 24 cartes, dans l'ordre du catalogue (triangles d'abord). Jamais deux cartes qu'aucune question
 * ne départage : on peut toujours finir par une question.
 */
export function drawFigureGrid(rng: () => number): number[] {
	const pool = FIGURE_CARDS.map((_, i) => i);
	const chosen: number[] = [];
	const signatures = new Set<string>();
	for (let i = 0; i < pool.length && chosen.length < GRID_SIZE; i++) {
		const j = i + Math.floor(rng() * (pool.length - i));
		[pool[i], pool[j]] = [pool[j], pool[i]];
		const sig = figureSignature(pool[i]);
		if (signatures.has(sig)) continue;
		chosen.push(pool[i]);
		signatures.add(sig);
	}
	if (chosen.length < GRID_SIZE)
		throw new Error('Pas assez de figures séparables pour une grille.');
	return chosen.sort((a, b) => a - b);
}
