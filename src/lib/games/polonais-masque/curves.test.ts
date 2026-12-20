import { describe, expect, it } from 'vitest';

import {
	CURVE_CARDS,
	CURVE_QUESTIONS,
	curveLabel,
	curveProperties,
	curveOf,
	curvePropertiesOf,
	curveQuestionFact,
	curveQuestionKey,
	curveSignature,
	drawCurveGrid,
	evaluateCurve,
	formulaText,
	isCurveCard,
	type Curve,
	type CurveQuestion
} from './curves.ts';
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

function cardOf(formula: string): number {
	const card = CURVE_CARDS.findIndex((c) => formulaText(c) === formula);
	if (card < 0) throw new Error(`pas de ${formula}`);
	return card;
}

function ask(formula: string, kind: CurveQuestion['kind']): boolean {
	return answerQuestion(cardOf(formula), { kind } as CurveQuestion);
}

function fact(formula: string, kind: CurveQuestion['kind']): string {
	return curveQuestionFact(cardOf(formula), { kind } as CurveQuestion);
}

/** Les abscisses de −r à r, au millième. */
function abscissas(r: number): number[] {
	return Array.from({ length: 2000 * r + 1 }, (_, i) => -r + i / 1000);
}

/** La fenêtre de jeu. */
const XS = abscissas(4);

/** Bien plus large que la fenêtre : une réponse ne doit pas dépendre de la fenêtre (D47). */
const WIDE = abscissas(20);

/**
 * Les propriétés lues sur un tracé point par point, sans rien savoir de la famille : un second
 * calcul, indépendant du calcul exact de `curves.ts`.
 */
function sampled(curve: Curve, xs: readonly number[] = XS) {
	const points = xs
		.map((x) => [x, evaluateCurve(curve, x)] as const)
		.filter(([, y]) => Number.isFinite(y));
	const ys = points.map(([, y]) => y);
	const definedEverywhere = points.length === xs.length;
	const steps = ys.slice(1).map((y, i) => Math.sign(y - ys[i]));
	const increasing = steps.every((s) => s > 0);
	const decreasing = steps.every((s) => s < 0);
	const turns = steps.filter((s, i) => i > 0 && s !== 0 && s !== steps[i - 1]).length;
	const turnsOnce = turns === 1;
	// Un changement de signe ne compte qu'entre deux points voisins (pas de part et d'autre d'un trou)
	const zeros =
		ys.filter((y) => Math.abs(y) < 1e-12).length +
		points.filter(([x, y], i) => i > 0 && y * points[i - 1][1] < 0 && x - points[i - 1][0] < 0.0015)
			.length;
	return {
		definedEverywhere,
		increasing,
		decreasing,
		decreasingThenIncreasing: turnsOnce && steps[0] < 0,
		increasingThenDecreasing: turnsOnce && steps[0] > 0,
		zeros,
		positive: ys.every((y) => y >= -1e-12),
		symmetric: xs.every((x) => {
			const a = evaluateCurve(curve, x);
			const b = evaluateCurve(curve, -x);
			return (Number.isNaN(a) && Number.isNaN(b)) || Math.abs(a - b) < 1e-9;
		})
	};
}

describe('le calcul exact des propriétés', () => {
	it('x² − 4 : décroissante puis croissante, s’annule, pas positive, symétrique', () => {
		const p = curvePropertiesOf(cardOf('x² − 4'));
		expect(p).toMatchObject({
			affine: false,
			increasing: false,
			decreasing: false,
			decreasingThenIncreasing: true,
			increasingThenDecreasing: false,
			zeros: [-2, 2],
			positive: false,
			valueAtZero: -4,
			symmetric: true,
			definedEverywhere: true
		});
	});

	it('1/x n’est ni croissante ni décroissante sur [−4 ; 0[ ∪ ]0 ; 4]', () => {
		const p = curvePropertiesOf(cardOf('1/x'));
		expect(p.decreasing).toBe(false);
		expect(p.increasing).toBe(false);
		expect(p.valueAtZero).toBeUndefined();
		expect(p.definedEverywhere).toBe(false);
		expect(p.zeros).toEqual([]);
	});

	it('sommet hors de la fenêtre : le sens de variation du bon côté', () => {
		const sense = (curve: Curve) => {
			const p = curveProperties(curve);
			return p.increasing ? 'croissante' : p.decreasing ? 'décroissante' : 'autre';
		};
		expect(sense({ family: 'square', a: 1, h: -5, k: 0 })).toBe('croissante');
		expect(sense({ family: 'square', a: 1, h: -4, k: 0 })).toBe('croissante');
		expect(sense({ family: 'square', a: 1, h: 5, k: 0 })).toBe('décroissante');
		expect(sense({ family: 'abs', a: -1, h: 4, k: 0 })).toBe('croissante');
		expect(sense({ family: 'abs', a: -1, h: -6, k: 0 })).toBe('décroissante');
	});

	it('√x : croissante sur [0 ; 4], positive, s’annule en 0, pas définie sur tout [−4 ; 4]', () => {
		const p = curvePropertiesOf(cardOf('√x'));
		expect(p).toMatchObject({
			increasing: true,
			positive: true,
			zeros: [0],
			valueAtZero: 0,
			definedEverywhere: false
		});
	});
});

describe('le catalogue du pack des courbes', () => {
	it('pas deux fois la même fonction', () => {
		const formulas = CURVE_CARDS.map(formulaText);
		expect(new Set(formulas).size).toBe(formulas.length);
	});

	it('le calcul exact et le tracé point par point disent la même chose, carte par carte', () => {
		for (const [card, curve] of CURVE_CARDS.entries()) {
			const exact = curvePropertiesOf(card);
			const s = sampled(curve);
			const where = formulaText(curve);
			expect({ where, ...s }).toEqual({
				where,
				definedEverywhere: exact.definedEverywhere,
				increasing: exact.increasing,
				decreasing: exact.decreasing,
				decreasingThenIncreasing: exact.decreasingThenIncreasing,
				increasingThenDecreasing: exact.increasingThenDecreasing,
				zeros: exact.zeros.length,
				positive: exact.positive,
				symmetric: exact.symmetric
			});
			for (const zero of exact.zeros) expect(evaluateCurve(curve, zero)).toBeCloseTo(0, 9);
		}
	});

	it('les réponses ne dépendent pas de la fenêtre : même tracé sur [−20 ; 20]', () => {
		for (const [card, curve] of CURVE_CARDS.entries()) {
			const exact = curvePropertiesOf(card);
			const { definedEverywhere: _, ...wide } = sampled(curve, WIDE);
			const where = formulaText(curve);
			expect({ where, ...wide }).toEqual({
				where,
				increasing: exact.increasing,
				decreasing: exact.decreasing,
				decreasingThenIncreasing: exact.decreasingThenIncreasing,
				increasingThenDecreasing: exact.increasingThenDecreasing,
				zeros: exact.zeros.length,
				positive: exact.positive,
				symmetric: exact.symmetric
			});
		}
	});

	it('tout se lit sur le quadrillage : zéros et sommet sur les demi-unités, f(0) et sommet dans la fenêtre', () => {
		for (const [card, curve] of CURVE_CARDS.entries()) {
			const p = curvePropertiesOf(card);
			const where = formulaText(curve);
			for (const zero of p.zeros) expect(Number.isInteger(zero * 2), where).toBe(true);
			if (p.valueAtZero !== undefined) {
				expect(Math.abs(p.valueAtZero), where).toBeLessThanOrEqual(4);
				expect(Number.isInteger(p.valueAtZero * 2), where).toBe(true);
			}
			// Limites du calcul exact : trou de l'inverse et début de la racine dans la fenêtre
			if (curve.family === 'inverse') expect(Math.abs(curve.h), where).toBeLessThanOrEqual(3);
			if (curve.family === 'sqrt') expect(curve.h, where).toBeLessThanOrEqual(3);
			if (curve.family === 'square' || curve.family === 'abs') {
				expect(Math.abs(curve.h), where).toBeLessThanOrEqual(3);
				expect(Math.abs(curve.k), where).toBeLessThanOrEqual(4);
			}
		}
	});

	it('pas de fonction constante (croissante et décroissante au sens large : réservé)', () => {
		for (const curve of CURVE_CARDS)
			if (curve.family === 'affine') expect(curve.a, formulaText(curve)).not.toBe(0);
	});

	it('assez de courbes que les questions départagent pour remplir une grille', () => {
		const signatures = new Set(CURVE_CARDS.map((_, card) => curveSignature(card)));
		expect(signatures.size).toBeGreaterThanOrEqual(28);
	});
});

describe('l’écriture des formules', () => {
	it('signes, puissances, virgule décimale', () => {
		expect(CURVE_CARDS.map(formulaText)).toEqual(
			expect.arrayContaining([
				'x',
				'−x + 1',
				'2x − 3',
				'x² − 4',
				'−(x − 1)² + 1',
				'0,5x² − 2',
				'1/x',
				'1/(x − 1)',
				'√(x + 4)',
				'−√x',
				'x³ + 1',
				'|x| − 2',
				'−|x − 2| − 1'
			])
		);
	});

	it('la carte se lit « la fonction x ↦ … »', () => {
		expect(curveLabel(cardOf('x² − 4'))).toBe('la fonction x ↦ x² − 4');
	});
});

describe('les questions du pack des courbes', () => {
	it('onze questions, clés toutes différentes, assez courtes pour la route du duel (30)', () => {
		expect(CURVE_QUESTIONS).toHaveLength(11);
		const keys = CURVE_QUESTIONS.map(curveQuestionKey);
		expect(new Set(keys).size).toBe(keys.length);
		for (const key of keys) expect(key.length).toBeLessThanOrEqual(30);
	});

	it('chaque question coupe le catalogue (ni toujours oui, ni toujours non)', () => {
		for (const question of CURVE_QUESTIONS) {
			const answers = CURVE_CARDS.map((_, card) => answerQuestion(card, question));
			expect(answers, curveQuestionKey(question)).toContain(true);
			expect(answers, curveQuestionKey(question)).toContain(false);
		}
	});

	it('le vocabulaire mathématique (D47)', () => {
		const texts = CURVE_QUESTIONS.map(questionText);
		expect(texts).toEqual([
			'Ta fonction est-elle affine ?',
			'Est-elle croissante ?',
			'Est-elle décroissante ?',
			'Est-elle décroissante, puis croissante ?',
			'Est-elle croissante, puis décroissante ?',
			'A-t-on f(0) = 0 ?',
			'Ta fonction s’annule-t-elle ?',
			'Est-elle positive ?',
			'f(0) est-il strictement positif ?',
			'Sa courbe est-elle symétrique par rapport à l’axe des ordonnées ?',
			'Est-elle définie sur tout [−4 ; 4] ?'
		]);
	});

	it('quelques réponses connues', () => {
		expect(ask('x', 'curve_affine')).toBe(true);
		expect(ask('x²', 'curve_affine')).toBe(false);
		expect(ask('−x³', 'curve_decreasing')).toBe(true);
		expect(ask('−x² + 4', 'curve_up_down')).toBe(true);
		expect(ask('|x − 1|', 'curve_down_up')).toBe(true);
		expect(ask('x + 2', 'curve_f0_positive')).toBe(true);
		expect(ask('1/x', 'curve_f0_zero')).toBe(false);
		expect(ask('1/x', 'curve_f0_positive')).toBe(false);
		expect(ask('1/x + 1', 'curve_vanishes')).toBe(true);
		expect(ask('x² + 1', 'curve_positive')).toBe(true);
		expect(ask('|x|', 'curve_symmetric')).toBe(true);
		expect(ask('√(x + 4)', 'curve_defined')).toBe(true);
		expect(ask('√x', 'curve_defined')).toBe(false);
	});
});

describe('les corrections', () => {
	it('disent les variations, avec un contre-exemple pour 1/x', () => {
		expect(fact('x² − 4', 'curve_increasing')).toBe(
			'pour f(x) = x² − 4, f est décroissante sur [−4 ; 0], puis croissante sur [0 ; 4]'
		);
		expect(fact('1/x', 'curve_increasing')).toBe(
			'pour f(x) = 1/x, f est décroissante sur [−4 ; 0[ et sur ]0 ; 4]'
		);
		expect(fact('√x', 'curve_decreasing')).toBe('pour f(x) = √x, f est croissante sur [0 ; 4]');
		expect(fact('1/x', 'curve_decreasing')).toBe(
			'pour f(x) = 1/x, f est décroissante sur [−4 ; 0[ et sur ]0 ; 4], mais pas sur [−4 ; 0[ ∪ ]0 ; 4] : −1 < 1 et f(−1) < f(1)'
		);
	});

	it('disent f(0), ou que f(0) n’existe pas', () => {
		expect(fact('x² − 4', 'curve_f0_zero')).toBe('pour f(x) = x² − 4, f(0) = −4');
		expect(fact('1/x', 'curve_f0_positive')).toBe(
			'pour f(x) = 1/x, f(0) n’existe pas : f n’est pas définie en 0'
		);
	});

	it('disent où f s’annule, ou qu’elle ne s’annule pas', () => {
		expect(fact('x² − 4', 'curve_vanishes')).toBe('pour f(x) = x² − 4, f s’annule en −2 et en 2');
		expect(fact('x² + 1', 'curve_vanishes')).toBe('pour f(x) = x² + 1, f ne s’annule jamais');
	});

	it('donnent un nombre où f est négative', () => {
		expect(fact('x² − 4', 'curve_positive')).toBe(
			'pour f(x) = x² − 4, f n’est pas positive : f(0) = −4'
		);
		expect(fact('x² + 1', 'curve_positive')).toBe(
			'pour f(x) = x² + 1, f(x) ≥ 0 pour tout x de [−4 ; 4]'
		);
	});

	it('symétrie et ensemble de définition', () => {
		expect(fact('|x|', 'curve_symmetric')).toBe(
			'pour f(x) = |x|, la courbe est symétrique par rapport à l’axe des ordonnées : f(−x) = f(x)'
		);
		expect(fact('x + 2', 'curve_symmetric')).toBe(
			'pour f(x) = x + 2, la courbe n’est pas symétrique par rapport à l’axe des ordonnées : f(−1) = 1 et f(1) = 3'
		);
		expect(fact('1/(x − 1)', 'curve_defined')).toBe(
			'pour f(x) = 1/(x − 1), f n’est pas définie en 1'
		);
		expect(fact('√x', 'curve_defined')).toBe('pour f(x) = √x, f est définie sur [0 ; 4] seulement');
	});

	it('aucune correction ne laisse passer NaN, Infinity ou une écriture à rallonge', () => {
		for (const card of CURVE_CARDS.keys())
			for (const question of CURVE_QUESTIONS) {
				const text = questionFact(card, question);
				expect(text).not.toMatch(/NaN|Infinity|undefined|\d[.,]\d{3}/);
				expect(text).not.toMatch(/-\d/); // le moins typographique partout
				// Toujours un exemple chiffré quand la réponse est non
				expect(text).not.toMatch(/prend des valeurs|ordonnées$/);
			}
	});
});

describe('les questions des courbes passent par questions.ts', () => {
	it('réponse, texte, correction et clé', () => {
		const question: CurveQuestion = { kind: 'curve_positive' };
		const card = cardOf('x² + 1');
		expect(answerQuestion(card, question)).toBe(true);
		expect(questionText(question)).toBe('Est-elle positive ?');
		expect(questionFact(card, question)).toBe(curveQuestionFact(card, question));
		expect(questionKey(question)).toBe('curve_positive');
	});
});

describe('le tirage d’une grille de courbes', () => {
	it('24 cartes différentes, que les questions départagent toutes deux à deux', () => {
		for (let seed = 1; seed <= 50; seed++) {
			const grid = drawCurveGrid(seeded(seed));
			expect(grid).toHaveLength(GRID_SIZE);
			expect(grid.every(isCurveCard)).toBe(true);
			expect(new Set(grid.map(curveSignature)).size).toBe(GRID_SIZE);
		}
	});

	it('rejouable : même graine, même grille ; graines différentes, grilles différentes', () => {
		expect(drawCurveGrid(seeded(7))).toEqual(drawCurveGrid(seeded(7)));
		expect(drawCurveGrid(seeded(7))).not.toEqual(drawCurveGrid(seeded(8)));
	});

	it('une carte hors catalogue est refusée', () => {
		expect(isCurveCard(-1)).toBe(false);
		expect(isCurveCard(CURVE_CARDS.length)).toBe(false);
		expect(() => curveOf(CURVE_CARDS.length)).toThrow();
	});
});
