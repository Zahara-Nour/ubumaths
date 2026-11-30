/**
 * Bloc ```solide + `tracer: vecteur …` — analyse, réponse attendue, juge, phrases,
 * correction et PDF (chantier `solide-vecteur`, lot 2 ; spécification :
 * `docs/wip/solide-vecteur-progress.md`, Phase 0, points 2 à 5)
 *
 * Cube de côté 2 : A(0,0,0) B(2,0,0) C(2,0,2) D(0,0,2) E(0,2,0) F(2,2,0)
 * G(2,2,2) H(0,2,2) — AB vers la droite, AD vers le fond, AE vers le haut.
 */
import { describe, expect, it } from 'vitest';
import { generateEspaceTypst } from '#lib/ubumark/generators/espace-typst.ts';
import { parseEspaceContent } from '#lib/ubumark/parser/espace-parser.ts';
import type { SolideSpec } from '#lib/ubumark/types/espace.ts';
import { buildSolideScene, solideArrowBetween } from '#lib/ubumark/utils/espace-solides.ts';
import {
	BOTH_MISSING,
	END_MISSING,
	SAME_POINT,
	WRONG_DIRECTION,
	WRONG_ORIGIN,
	combinationLatex,
	expectedSolideAnswer,
	isSolideAnswerCorrect,
	readSolideAnswer,
	solideAnswer,
	solideClickablePoints,
	solidePointAt,
	solidePointNearness,
	solideSolutionVector,
	solideTouchedPoint,
	solideVectorMistake
} from '#lib/ubumark/utils/solide-gestes.ts';
import {
	VUE_DE_DEPART,
	VUE_DROITE_PITCH,
	VUE_DROITE_YAW,
	turnVue,
	type EspaceVue
} from '#lib/ubumark/utils/espace-vue.ts';

const CUBE = ['forme: cube 2', 'sommets: A B C D E F G H'];

const read = (...lines: string[]) => parseEspaceContent(lines.join('\n'), 'solide');
const spec = (...lines: string[]) => {
	const node = read(...lines);
	expect(node.errors).toEqual([]);
	return node.spec as SolideSpec;
};
const errors = (...lines: string[]) => read(...lines).errors.join(' | ');
const expectedOf = (...lines: string[]) => expectedSolideAnswer(spec(...lines));

describe('```solide — tracer: (analyse)', () => {
	it('somme de vecteurs, origine imposée', () => {
		expect(spec(...CUBE, 'tracer: vecteur AB + AD + AE depuis A').task).toEqual({
			kind: 'vecteur',
			terms: [
				{ coef: 1, from: 0, to: 1 },
				{ coef: 1, from: 0, to: 3 },
				{ coef: 1, from: 0, to: 4 }
			],
			origin: 0
		});
	});

	it('origine libre : `depuis` facultatif', () => {
		expect(spec(...CUBE, 'tracer: vecteur AB').task).toEqual({
			kind: 'vecteur',
			terms: [{ coef: 1, from: 0, to: 1 }],
			origin: null
		});
	});

	it('coefficients entiers et demis, signes, points déclarés', () => {
		const s = spec(
			...CUBE,
			'points: I milieu AE, K milieu CG',
			'tracer: vecteur AB + AD - 1/2 AE depuis E'
		);
		expect(s.task?.terms).toEqual([
			{ coef: 1, from: 0, to: 1 },
			{ coef: 1, from: 0, to: 3 },
			{ coef: -0.5, from: 0, to: 4 }
		]);
		expect(
			spec(...CUBE, 'points: I milieu AE', 'tracer: vecteur 2 AI depuis A').task?.terms
		).toEqual([{ coef: 2, from: 0, to: 8 }]);
		expect(spec(...CUBE, 'tracer: vecteur -AB + AD depuis B').task?.terms).toEqual([
			{ coef: -1, from: 0, to: 1 },
			{ coef: 1, from: 0, to: 3 }
		]);
		// Coefficient collé au nom, 3/2
		expect(
			spec(...CUBE, 'points: I milieu AE', 'tracer: vecteur 3/2AI + 1/2 AI depuis A').task?.terms
		).toEqual([
			{ coef: 1.5, from: 0, to: 8 },
			{ coef: 0.5, from: 0, to: 8 }
		]);
	});

	it('vecteurs: et tracer: vont ensemble', () => {
		const s = spec(...CUBE, 'vecteurs: AB, AD', 'tracer: vecteur AB + AD');
		expect(s.vectors).toHaveLength(2);
		expect(s.task?.terms).toHaveLength(2);
	});

	it('refusé : solide rond, sans sommets:', () => {
		expect(errors('forme: cylindre 2 5', "sommets: O O'", "tracer: vecteur OO'")).toMatch(
			/polyèdres seulement/
		);
		expect(errors('forme: cube 2', 'tracer: vecteur AB')).toMatch(/nomme les sommets/);
	});

	it('refusé : nom inconnu, `depuis` sur un point inconnu', () => {
		expect(errors(...CUBE, 'tracer: vecteur AZ')).toMatch(/aucun point ne s’appelle Z/);
		expect(errors(...CUBE, 'tracer: vecteur AB depuis Z')).toMatch(/aucun point ne s’appelle Z/);
	});

	it('refusé : vecteur nul (un terme, ou la somme)', () => {
		expect(errors(...CUBE, 'tracer: vecteur AA')).toMatch(/vecteur nul/);
		expect(errors(...CUBE, 'tracer: vecteur AB - AB')).toMatch(/vecteur nul/);
		expect(errors(...CUBE, 'tracer: vecteur AB + BA')).toMatch(/vecteur nul/);
	});

	it('refusé : l’extrémité ne tombe sur aucun point cliquable', () => {
		// Depuis l'origine imposée : A + 2 AB sort du cube
		expect(errors(...CUBE, 'tracer: vecteur 2 AB depuis A')).toMatch(
			/depuis A, l’extrémité ne tombe sur aucun point/
		);
		// Origine libre : aucun représentant entre deux points du solide
		expect(errors(...CUBE, 'tracer: vecteur 2 AB')).toMatch(/aucun point/);
		expect(errors(...CUBE, 'tracer: vecteur 1/2 AB')).toMatch(/aucun point/);
	});

	it('refusé : dénominateur au-delà de 4, coefficient nul, écriture non comprise', () => {
		expect(errors(...CUBE, 'tracer: vecteur 1/5 AB')).toMatch(/dénominateur 2, 3 ou 4/);
		expect(errors(...CUBE, 'tracer: vecteur 1/0 AB')).toMatch(/dénominateur 2, 3 ou 4/);
		expect(errors(...CUBE, 'tracer: vecteur 0 AB + AD')).toMatch(/coefficient nul/);
		expect(errors(...CUBE, 'tracer: AB + AD')).toMatch(/tracer: vecteur AB \+ AD/);
		expect(errors(...CUBE, 'tracer: vecteur AB AD')).toMatch(/non compris/);
		expect(errors(...CUBE, 'tracer: vecteur A')).toMatch(/deux points/);
	});

	it('refusé : deux lignes tracer:', () => {
		expect(errors(...CUBE, 'tracer: vecteur AB', 'tracer: vecteur AD')).toMatch(
			/« tracer » déjà donnée ligne 3/
		);
	});

	it('case: posée par le générateur ; sans tracer:, refusée', () => {
		expect(read('case: 2', ...CUBE, 'tracer: vecteur AB').caseIndex).toBe(2);
		expect(errors('case: 2', ...CUBE)).toMatch(/case: sans objet sans tracer:/);
	});
});

describe('points cliquables', () => {
	it('sommets nommés, puis points déclarés, avec leurs indices', () => {
		const s = spec('forme: cube 2', 'sommets: A B C D - - - -', 'points: I milieu AC');
		expect(solideClickablePoints(s).map((p) => [p.index, p.name])).toEqual([
			[0, 'A'],
			[1, 'B'],
			[2, 'C'],
			[3, 'D'],
			[8, 'I']
		]);
	});

	it('leur position à l’écran : celle de la scène', () => {
		const s = spec(...CUBE, 'points: I milieu AE');
		const scene = buildSolideScene(s);
		expect(solidePointAt(scene, 6)).toEqual(scene.vertices[6]);
		expect(solidePointAt(scene, 8)).toEqual(scene.points[0]);
	});
});

describe('réponse attendue et juge', () => {
	it('origine imposée : un seul couple', () => {
		expect(expectedOf(...CUBE, 'tracer: vecteur AB + AD + AE depuis A')).toBe('A/G');
		expect(expectedOf(...CUBE, 'tracer: vecteur AB depuis D')).toBe('D/C');
	});

	it('origine libre : depuis le premier point du premier vecteur, puis tout représentant', () => {
		const expected = expectedOf(...CUBE, 'tracer: vecteur AB');
		expect(expected.split('|')[0]).toBe('A/B');
		expect(expected.split('|').sort()).toEqual(['A/B', 'D/C', 'E/F', 'H/G']);
		expect(isSolideAnswerCorrect('H/G', expected)).toBe(true);
		expect(isSolideAnswerCorrect('B/A', expected)).toBe(false);
	});

	it('origine libre, avec des points déclarés (½ AE)', () => {
		const expected = expectedOf(
			...CUBE,
			'points: I milieu AE, J milieu BF',
			'tracer: vecteur 1/2 AE'
		);
		expect(expected.split('|')[0]).toBe('A/I');
		expect(expected.split('|').sort()).toEqual(['A/I', 'B/J', 'I/E', 'J/F']);
	});

	it('origine libre, le premier point ne porte pas le vecteur : le premier couple qui tombe', () => {
		// Depuis B : B + BA + ½ AE = milieu de [AE], non déclaré ; depuis J (milieu de [BF]) : E
		const s = spec(...CUBE, 'points: J milieu BF', 'tracer: vecteur BA + 1/2 AE');
		expect(expectedSolideAnswer(s)).toBe('J/E');
		expect(solideSolutionVector(s)).toEqual({ from: 8, to: 4 });
	});

	it('juge : extrémité − origine = la combinaison, origine imposée exigée', () => {
		const expected = expectedOf(...CUBE, 'tracer: vecteur AB + AD + AE depuis A');
		expect(isSolideAnswerCorrect('A/G', expected)).toBe(true);
		expect(isSolideAnswerCorrect(' A/G ', expected)).toBe(true);
		expect(isSolideAnswerCorrect('A/C', expected)).toBe(false);
		expect(isSolideAnswerCorrect('', expected)).toBe(false);
		expect(isSolideAnswerCorrect('A/', expected)).toBe(false);
		const imposed = expectedOf(...CUBE, 'tracer: vecteur AB depuis A');
		expect(isSolideAnswerCorrect('D/C', imposed)).toBe(false);
	});

	it('réponse : deux noms séparés par /', () => {
		expect(solideAnswer('A', 'G')).toBe('A/G');
		expect(solideAnswer("A'", null)).toBe("A'/");
		expect(readSolideAnswer('A/G')).toEqual({ from: 'A', to: 'G' });
		expect(readSolideAnswer('A/')).toEqual({ from: 'A', to: null });
		expect(readSolideAnswer('')).toEqual({ from: null, to: null });
	});
});

describe('phrases de la correction', () => {
	const sum = spec(...CUBE, 'tracer: vecteur AB + AD + AE');

	it('juste : aucune phrase', () => {
		expect(solideVectorMistake('A/G', sum)).toBeNull();
	});

	it('rien posé ; origine imposée, extrémité manquante', () => {
		expect(solideVectorMistake('', sum)).toEqual({ text: BOTH_MISSING });
		expect(BOTH_MISSING).toBe('Il faut placer l’origine et l’extrémité.');
		const imposed = spec(...CUBE, 'tracer: vecteur AB depuis A');
		expect(solideVectorMistake('A/', imposed)).toEqual({ text: END_MISSING });
	});

	it('origine libre posée, extrémité manquante : seule l’extrémité est demandée', () => {
		expect(solideVectorMistake('A/', sum)).toEqual({ text: END_MISSING });
	});

	it('même point', () => {
		expect(solideVectorMistake('A/A', sum)).toEqual({ text: SAME_POINT });
		expect(SAME_POINT).toBe('Ton origine et ton extrémité sont au même endroit.');
	});

	it('sens inversé', () => {
		expect(solideVectorMistake('G/A', sum)).toEqual({ text: WRONG_DIRECTION });
		expect(WRONG_DIRECTION).toBe('Ta flèche va dans le mauvais sens.');
	});

	it('origine imposée, bon vecteur ailleurs', () => {
		const imposed = spec(...CUBE, 'tracer: vecteur AB depuis A');
		expect(solideVectorMistake('D/C', imposed)).toEqual({ text: WRONG_ORIGIN });
	});

	it('autre vecteur : la flèche tracée et la combinaison, en LaTeX propre', () => {
		expect(solideVectorMistake('A/C', sum)).toEqual({
			text: 'Ta flèche représente $\\overrightarrow{AC}$, pas $\\overrightarrow{AB}+\\overrightarrow{AD}+\\overrightarrow{AE}$.'
		});
		const half = spec(...CUBE, 'points: K milieu CG', 'tracer: vecteur AB + AD - 1/2 AE depuis E');
		expect(solideVectorMistake('E/C', half)?.text).toBe(
			'Ta flèche représente $\\overrightarrow{EC}$, pas $\\overrightarrow{AB}+\\overrightarrow{AD}-\\frac{1}{2}\\overrightarrow{AE}$.'
		);
	});

	it('LaTeX de la combinaison : pas de 1 devant, signes, demis', () => {
		const s = spec(
			...CUBE,
			'points: I milieu AE',
			'tracer: vecteur -AB + 2 AI + 3/2 AI - 1/2 AI - AI'
		);
		expect(combinationLatex(s)).toBe(
			'-\\overrightarrow{AB}+2\\overrightarrow{AI}+\\frac{3}{2}\\overrightarrow{AI}-\\frac{1}{2}\\overrightarrow{AI}-\\overrightarrow{AI}'
		);
	});
});

describe('correction : la flèche juste', () => {
	it('depuis l’origine imposée', () => {
		expect(solideSolutionVector(spec(...CUBE, 'tracer: vecteur AB depuis H'))).toEqual({
			from: 7,
			to: 6
		});
	});

	it('origine libre : depuis le premier point du premier vecteur', () => {
		expect(solideSolutionVector(spec(...CUBE, 'tracer: vecteur AB + AD + AE'))).toEqual({
			from: 0,
			to: 6
		});
		expect(solideSolutionVector(spec(...CUBE, 'tracer: vecteur DC'))).toEqual({ from: 3, to: 2 });
	});
});

describe('PDF', () => {
	it('le solide seul ; `solved` dessine la flèche juste, en vert (outil 24)', () => {
		const plain = generateEspaceTypst(read(...CUBE));
		const task = generateEspaceTypst(read(...CUBE, 'tracer: vecteur AB + AD + AE'));
		expect(task).toBe(plain);
		const solved = generateEspaceTypst(read(...CUBE, 'tracer: vecteur AB + AD + AE'), {
			solved: true
		});
		// Une pointe de plus que le solide seul, la seule qui ne soit pas noire
		expect(solved.split('polygon(fill: rgb(').length - 1).toBe(1);
		expect(solved.split('polygon(fill: black').length - 1).toBe(0);
		expect(plain.split('polygon(fill: ').length - 1).toBe(0);
	});
});

describe('flèche de l’élève à l’écran', () => {
	it('même dessin qu’un vecteur donné', () => {
		const s = spec(...CUBE, 'vecteurs: AG');
		const scene = buildSolideScene(s);
		const arrow = solideArrowBetween(solidePointAt(scene, 0), solidePointAt(scene, 6));
		const given = scene.arrows[0];
		const points = (a: typeof arrow) => [...a.shaft, ...a.head].flatMap((p) => [p.x, p.y]);
		points(arrow).forEach((v, i) => expect(v).toBeCloseTo(points(given)[i], 9));
		expect(arrow.small).toBe(false);
	});
});

const TETRA = ['forme: pyramide triangle 4 3', 'sommets: S A B C', 'points: G centre ABC'];

describe('D-SV2 : fractions de dénominateur 2, 3 ou 4', () => {
	it('tiers : le centre de gravité d’une face triangulaire', () => {
		const s = spec(...TETRA, 'tracer: vecteur 1/3 SA + 1/3 SB + 1/3 SC depuis S');
		expect(expectedSolideAnswer(s)).toBe('S/G');
		expect(isSolideAnswerCorrect('S/G', expectedSolideAnswer(s))).toBe(true);
	});

	it('quarts et tiers au-delà de 1 acceptés (3/4, 5/3, sans espace)', () => {
		expect(read(...CUBE, 'points: I milieu AE', 'tracer: vecteur 3/4 AE + 1/4AE').errors).toEqual(
			[]
		);
		expect(read(...TETRA, 'tracer: vecteur 5/3 AG - 2/3 AG depuis A').errors).toEqual([]);
	});

	it('quarts et tiers au-delà de 1 : extrémité calculée juste', () => {
		expect(expectedOf(...CUBE, 'points: I milieu AE', 'tracer: vecteur 3/4 AE + 1/4AE')).toMatch(
			/^A\/E(\||$)/
		);
		expect(expectedOf(...TETRA, 'tracer: vecteur 5/3 AG - 2/3 AG depuis A')).toBe('A/G');
	});

	it('refusé : zéro en tête dans une fraction', () => {
		expect(errors(...CUBE, 'tracer: vecteur 1/04 AB')).toMatch(/1\/04 : écrire 1\/4/);
		expect(errors(...CUBE, 'tracer: vecteur 01/2 AB')).toMatch(/01\/2 : écrire 1\/2/);
	});

	it('refusé : fraction réductible, avec l’écriture attendue', () => {
		expect(errors(...CUBE, 'tracer: vecteur 2/4 AB + AD')).toMatch(/2\/4 : écrire 1\/2/);
		expect(errors(...CUBE, 'tracer: vecteur 4/2 AB')).toMatch(/4\/2 : écrire 2/);
		expect(errors(...CUBE, 'tracer: vecteur 3/3 AB')).toMatch(/3\/3 : écrire 1/);
	});

	it('LaTeX : tiers et quarts en fractions', () => {
		const s = spec(...TETRA, 'tracer: vecteur 1/3 SA + 1/3 SB + 1/3 SC depuis S');
		expect(combinationLatex(s)).toBe(
			'\\frac{1}{3}\\overrightarrow{SA}+\\frac{1}{3}\\overrightarrow{SB}+\\frac{1}{3}\\overrightarrow{SC}'
		);
		const q = spec(...CUBE, 'tracer: vecteur 3/4 AE + 1/4 AE');
		expect(combinationLatex(q)).toBe(
			'\\frac{3}{4}\\overrightarrow{AE}+\\frac{1}{4}\\overrightarrow{AE}'
		);
	});
});

describe('D-SV2 : vecteurs nommés de vecteurs: dans tracer:', () => {
	const NAMED = [...CUBE, 'vecteurs: u = AB, v = AE, w1 = AD'];

	it('2 u - v : le juge remplace u par AB, v par AE', () => {
		const s = spec(...NAMED, 'tracer: vecteur u + w1 - v depuis E');
		expect(expectedSolideAnswer(s)).toBe('E/C');
		expect(s.task?.terms).toEqual([
			{ coef: 1, from: 0, to: 1, name: 'u' },
			{ coef: 1, from: 0, to: 3, name: 'w1' },
			{ coef: -1, from: 0, to: 4, name: 'v' }
		]);
	});

	it('noms et paires de points mélangés, coefficient collé ou non', () => {
		const s = spec(...NAMED, 'points: J milieu BF', 'tracer: vecteur 1/2v + AB depuis A');
		expect(expectedSolideAnswer(s)).toBe('A/J');
		expect(s.task?.terms[0]).toEqual({ coef: 0.5, from: 0, to: 4, name: 'v' });
		expect(s.task?.terms[1]).toEqual({ coef: 1, from: 0, to: 1 });
	});

	it('phrases : la combinaison telle que l’auteur l’a écrite', () => {
		const s = spec(...NAMED, 'tracer: vecteur u + w1 - v depuis E');
		expect(combinationLatex(s)).toBe('\\vec{u}+\\vec{w_{1}}-\\vec{v}');
		expect(solideVectorMistake('E/H', s)?.text).toBe(
			'Ta flèche représente $\\overrightarrow{EH}$, pas $\\vec{u}+\\vec{w_{1}}-\\vec{v}$.'
		);
		const t = spec(...NAMED, 'points: J milieu BF', 'tracer: vecteur u + 1/2 v - AD');
		expect(combinationLatex(t)).toBe('\\vec{u}+\\frac{1}{2}\\vec{v}-\\overrightarrow{AD}');
		expect(expectedSolideAnswer(t)).toBe('D/J');
	});

	it('refusé : nom inconnu, ou aucune ligne vecteurs:', () => {
		expect(errors(...NAMED, 'tracer: vecteur 2 z')).toMatch(
			/z : aucun vecteur de ce nom dans vecteurs:/
		);
		expect(errors(...CUBE, 'tracer: vecteur u + AB')).toMatch(
			/u : aucun vecteur de ce nom dans vecteurs:/
		);
	});

	it('vecteurs: fausse : une seule erreur, celle de vecteurs:', () => {
		const node = read(...CUBE, 'vecteurs: u = AB, v =', 'tracer: vecteur u depuis A');
		expect(node.errors).toHaveLength(1);
		expect(node.errors[0]).toMatch(/^Ligne 3/);
	});

	it('refusé : vecteurs: sans nom, utilisé dans tracer:', () => {
		expect(errors(...CUBE, 'vecteurs: AB', 'tracer: vecteur u')).toMatch(/aucun vecteur de ce nom/);
	});
});

// Chantier `solides-3d`, lot 5 (journal, § 12, comportement 48 et question (a)) : figure à geste
// que l'on tourne — deux points au même endroit de l'écran, le toucher pose celui de devant
describe('```solide + tracer: + tourner: — le point de devant', () => {
	const cube = () => spec(...CUBE, 'tracer: vecteur AB + AD', 'tourner: oui');
	/** Le cube vu bien de face : A cache D, E cache H */
	const DE_FACE: EspaceVue = { yaw: -VUE_DROITE_YAW, pitch: -VUE_DROITE_PITCH, oblique: 0 };
	const zones = (s: SolideSpec, vue: EspaceVue) => {
		const scene = buildSolideScene(s, vue);
		const nearness = solidePointNearness(s, vue);
		return solideClickablePoints(s).map((c) => ({
			index: c.index,
			at: solidePointAt(scene, c.index),
			nearness: nearness[c.index]
		}));
	};

	it('vu de face, A (devant) est plus près de l’œil que D (au fond)', () => {
		const near = solidePointNearness(cube(), DE_FACE);
		expect(near).toHaveLength(8);
		// A B E F devant (0, 1, 4, 5) ; C D G H au fond
		for (const [front, back] of [
			[0, 3],
			[1, 2],
			[4, 7],
			[5, 6]
		]) {
			expect(near[front]).toBeGreaterThan(near[back]);
		}
	});

	it('à la vue de départ (cavalière), le devant reste devant', () => {
		const near = solidePointNearness(cube(), VUE_DE_DEPART);
		expect(near[0]).toBeGreaterThan(near[3]);
	});

	it('un demi-tour échange le devant et le fond', () => {
		const near = solidePointNearness(cube(), turnVue(DE_FACE, Math.PI, 0));
		expect(near[3]).toBeGreaterThan(near[0]);
	});

	it('les points déclarés ont leur profondeur, après les sommets', () => {
		const s = spec(...CUBE, 'points: I milieu AD', 'tracer: vecteur AB', 'tourner: oui');
		const near = solidePointNearness(s, DE_FACE);
		expect(near).toHaveLength(9);
		expect(near[8]).toBeLessThan(near[0]);
		expect(near[8]).toBeGreaterThan(near[3]);
	});

	it('A et D au même endroit : le toucher pose A, celui de devant', () => {
		const all = zones(cube(), DE_FACE);
		const a = all.find((z) => z.index === 0)!;
		const d = all.find((z) => z.index === 3)!;
		expect(Math.hypot(a.at.x - d.at.x, a.at.y - d.at.y)).toBeLessThan(1e-9);
		expect(solideTouchedPoint(all, d.at, 0.2)).toBe(0);
	});

	it('après un demi-tour, au même endroit : D', () => {
		const all = zones(cube(), turnVue(DE_FACE, Math.PI, 0));
		expect(solideTouchedPoint(all, all.find((z) => z.index === 0)!.at, 0.2)).toBe(3);
	});

	it('deux zones qui se recouvrent, doigt nettement sur le point du fond : celui du fond', () => {
		// A devant, D derrière, à 2,5 mm l'un de l'autre ; le doigt à 0,5 mm de D, à 2 mm de A
		const all = [
			{ index: 0, at: { x: 0, y: 0 }, nearness: 1 },
			{ index: 3, at: { x: 0.25, y: 0 }, nearness: 0 }
		];
		expect(solideTouchedPoint(all, { x: 0.2, y: 0 }, 0.2)).toBe(3);
		// Le doigt entre les deux, à 1 mm près : celui de devant
		expect(solideTouchedPoint(all, { x: 0.15, y: 0 }, 0.2)).toBe(0);
		expect(solideTouchedPoint(all, { x: 0.05, y: 0 }, 0.2)).toBe(0);
	});

	it('un seul point sous le doigt : lui, même au fond', () => {
		const all = zones(cube(), VUE_DE_DEPART);
		const d = all.find((z) => z.index === 3)!;
		expect(solideTouchedPoint(all, d.at, 0.2)).toBe(3);
	});

	it('aucun point sous le doigt : rien', () => {
		const all = zones(cube(), VUE_DE_DEPART);
		expect(solideTouchedPoint(all, { x: -5, y: -5 }, 0.2)).toBeNull();
	});
});
