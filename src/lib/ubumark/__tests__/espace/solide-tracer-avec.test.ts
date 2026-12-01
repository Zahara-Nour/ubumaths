/**
 * Bloc ```solide : vecteur à tracer (`tracer:`) sur une figure qui porte des
 * droites, des plans, des segments, des angles droits, un repère ou un point
 * d'intersection — outil n° 74 d'`outils-manquants.md`, lot `solide-repere`
 * (phase 0 du journal `docs/wip/outil-solide-repere-progress.md`, comportements 15 à 20)
 *
 * Cube de côté 4 : A(0,0,0) B(4,0,0) D(0,0,4) E(0,4,0) G(4,4,4) — AB vers la
 * droite, AD vers le fond, AE vers le haut. I milieu de [AE] = (0,2,0) ; (IG)
 * perce (BDE) (x + y + z = 4) en K = (0,8 ; 2,4 ; 0,8).
 */
import { describe, expect, it } from 'vitest';
import { generateEspaceTypst } from '#lib/ubumark/generators/espace-typst.ts';
import { parseEspaceContent } from '#lib/ubumark/parser/espace-parser.ts';
import type { SolideSpec } from '#lib/ubumark/types/espace.ts';
import { buildSolideScene } from '#lib/ubumark/utils/espace-solides.ts';
import {
	expectedSolideAnswer,
	isSolideAnswerCorrect,
	solideClickablePoints,
	solideSolutionVector
} from '#lib/ubumark/utils/solide-gestes.ts';

const CUBE = ['forme: cube 4', 'sommets: A B C D E F G H'];
/** L'exemple suivi de la phase 0 */
const AK = [
	...CUBE,
	'points: I milieu AE, K intersection (IG) (BDE)',
	'droites: (IG)',
	'plans: (BDE)',
	'tracer: vecteur AK depuis A',
	'tourner: oui'
];

const read = (...lines: string[]) => parseEspaceContent(lines.join('\n'), 'solide');
const spec = (...lines: string[]) => {
	const node = read(...lines);
	expect(node.errors).toEqual([]);
	return node.spec as SolideSpec;
};
const errors = (...lines: string[]) => read(...lines).errors;
const names = (s: SolideSpec) => solideClickablePoints(s).map((p) => p.name);

describe('```solide — tracer: avec droites, plans, intersection (comportements 15 et 17)', () => {
	it('l’exemple suivi se lit : K se touche, AK depuis A est la réponse', () => {
		const s = spec(...AK);
		expect(s.task).toBeDefined();
		expect(s.droites).toHaveLength(1);
		expect(s.plans).toHaveLength(1);
		expect(names(s)).toEqual(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'K']);
		expect(expectedSolideAnswer(s)).toBe('A/K');
		expect(isSolideAnswerCorrect('A/K', expectedSolideAnswer(s))).toBe(true);
		expect(isSolideAnswerCorrect('A/I', expectedSolideAnswer(s))).toBe(false);
	});

	it('origine libre : la combinaison se lit avec un point d’intersection', () => {
		// AK + KG = AG
		const s = spec(
			...CUBE,
			'points: I milieu AE, K intersection (IG) (BDE)',
			'tracer: vecteur AK + KG'
		);
		expect(expectedSolideAnswer(s)).toBe('A/G');
	});

	it('la scène du geste garde droites et plans', () => {
		const scene = buildSolideScene(spec(...AK));
		expect(scene.droites).toHaveLength(1);
		expect(scene.plans).toHaveLength(1);
	});

	it('PDF : droite, plan et, au corrigé, la flèche juste en plus', () => {
		const node = read(...AK);
		const blank = generateEspaceTypst(node);
		const solved = generateEspaceTypst(node, { solved: true });
		expect(blank).not.toContain('Solide indisponible');
		expect(solved.length).toBeGreaterThan(blank.length);
		expect(solideSolutionVector(node.spec as SolideSpec)).not.toBeNull();
	});
});

describe('```solide — tracer: avec segments et angles droits (question (a))', () => {
	it('segments: et angles-droits: vont avec tracer:', () => {
		const s = spec(...CUBE, 'segments: [AG]', 'angles-droits: AEG', 'tracer: vecteur AB');
		expect(s.segments).toHaveLength(1);
		expect(s.rightAngles).toHaveLength(1);
		expect(s.task).toBeDefined();
	});
});

describe('```solide — tracer: avec un repère (comportement 16)', () => {
	it('repere: + tracer: AM depuis A, M (1 ; 0,5 ; 1)', () => {
		const s = spec(
			'forme: cube 2',
			'sommets: A B C D E F G H',
			'repere: A ; AB, AD, AE',
			'points: M (1 ; 0,5 ; 1)',
			'tracer: vecteur AM depuis A'
		);
		expect(expectedSolideAnswer(s)).toBe('A/M');
		// Les vecteurs du repère sont dessinés
		expect(buildSolideScene(s).arrows).toHaveLength(3);
	});

	it('corrigé PDF avec un repère : la flèche juste en couleur, les trois du repère en noir', () => {
		const node = read(
			'forme: cube 2',
			'sommets: A B C D E F G H',
			'repere: A ; AB, AD, AE',
			'points: M (1 ; 0,5 ; 1)',
			'tracer: vecteur AM depuis A'
		);
		const heads = (typst: string) =>
			[...typst.matchAll(/polygon\(fill: (black|rgb\([^)]*\))/g)].map((m) => m[1]);
		expect(heads(generateEspaceTypst(node))).toEqual(['black', 'black', 'black']);
		const solved = heads(generateEspaceTypst(node, { solved: true }));
		expect(solved.filter((h) => h === 'black')).toHaveLength(3);
		expect(solved.filter((h) => h !== 'black')).toHaveLength(1);
	});

	it('forme: repere : O, I, J, K et les points déclarés se touchent', () => {
		const s = spec(
			'forme: repere 4 4 4',
			'points: A (2 ; 0 ; 0), B (0 ; 3 ; 0), C (0 ; 0 ; 2)',
			'plans: (ABC)',
			'tracer: vecteur AB depuis A'
		);
		expect(names(s)).toEqual(['O', 'I', 'J', 'K', 'A', 'B', 'C']);
		expect(expectedSolideAnswer(s)).toBe('A/B');
	});

	it('forme: repere, origine libre : tout représentant entre points touchables', () => {
		// OI = vecteur de (0;0;0) à (1;0;0) ; A(2;0;0), P(3;0;0) : IA et AP en sont aussi
		const s = spec(
			'forme: repere 4 4 4',
			'points: A (2 ; 0 ; 0), P (3 ; 0 ; 0)',
			'tracer: vecteur OI'
		);
		expect(expectedSolideAnswer(s).split('|')).toEqual(['O/I', 'I/A', 'A/P']);
	});
});

describe('```solide — tracer: refus inchangés (comportements 18 à 20)', () => {
	it('section: + tracer: seuls restent ce qu’ils étaient (acceptés)', () => {
		expect(errors(...CUBE, 'section: parallele ABCD 1', 'tracer: vecteur AB')).toEqual([]);
	});

	it('repere:, plans:, intersection avec section: restent refusés', () => {
		expect(errors(...CUBE, 'repere: A ; AB, AD, AE', 'section: parallele ABCD 1')[0]).toContain(
			'ne va pas encore avec section:'
		);
		expect(errors(...CUBE, 'plans: (BDE)', 'section: parallele ABCD 1').join(' ')).toMatch(
			/plans: ne va pas encore avec section:/
		);
		expect(
			errors(...CUBE, 'points: K intersection (AG) (BH)', 'section: parallele ABCD 1').join(' ')
		).toMatch(/intersection ne va pas encore avec section:/);
	});

	it('droites: avec section: reste refusé', () => {
		expect(errors(...CUBE, 'droites: (AG)', 'section: parallele ABCD 1').join(' ')).toMatch(
			/droites: ne va pas encore avec section:/
		);
	});

	it('le vecteur attendu doit finir sur un point qu’on peut toucher', () => {
		expect(
			errors(
				...CUBE,
				'points: I milieu AE',
				'droites: (IG)',
				'tracer: vecteur AI + AI + AI depuis A'
			).length
		).toBeGreaterThan(0);
	});
});
