/**
 * Courbe à tracer point par point (outil 60) : analyse du bloc, juge, phrases.
 */

import { describe, it, expect } from 'vitest';
import { parseCourbeContent } from '../../parser/courbe-parser';
import {
	curveAnswer,
	isTracedCurveCorrect,
	readCurveAnswer,
	tracedCurveMistakes,
	withCurvePoint,
	type ExpectedCurve
} from '../../utils/courbe-tracee';

const WINDOW = ['x: -3 ; 3', 'y: -2 ; 8', 'grille: 1'];
const parse = (...lines: string[]) => parseCourbeContent([...WINDOW, ...lines].join('\n'));
const CURVE: ExpectedCurve = { name: '', expression: 'x^2 - 1', from: -3, to: 3, minPoints: 7 };
const ALL = '-3;8/-2;3/-1;0/0;-1/1;0/2;3/3;8';

describe('analyse de `tracer: courbe`', () => {
	it('nominal : intervalle, 7 points par défaut (abscisses entières)', () => {
		const node = parse('tracer: courbe y = x² - 1 sur [-3 ; 3]');
		expect(node.errors).toEqual([]);
		expect(node.spec!.courbeTracee).toEqual({
			name: '',
			expression: 'x^2 - 1',
			from: -3,
			to: 3,
			minPoints: 7,
			line: 4
		});
		expect(node.spec!.tracer).toBeUndefined();
	});

	it('sans `sur` : la fenêtre en x ; nom ; nombre de points demandé', () => {
		const node = parse('tracer: courbe f(x) = x^2 - 1 avec 4 points');
		expect(node.spec!.courbeTracee).toMatchObject({ name: 'f', from: -3, to: 3, minPoints: 4 });
	});

	it('grille fine : par défaut, seules les abscisses entières comptent', () => {
		const node = parseCourbeContent(
			['x: -2 ; 2', 'y: -2 ; 2', 'grille: 0.5', 'tracer: courbe y = x/2'].join('\n')
		);
		expect(node.spec!.courbeTracee!.minPoints).toBe(5);
	});

	it('refus : borne hors nœud, trop peu de nœuds, avec placer:, illisible', () => {
		expect(parse('tracer: courbe y = x^2 + 0.5').errors[0].message).toMatch(
			/commencer et finir sur un nœud/
		);
		expect(parse('tracer: courbe y = x^2 - 1 sur [0 ; 1]').errors[0].message).toMatch(
			/il en faut 3/
		);
		expect(parse('tracer: courbe y = x^2 - 1 avec 2 points').errors[0].message).toMatch(
			/au moins 3 points/
		);
		expect(parse('tracer: courbe y = x^2 - 1 avec 9 points').errors[0].message).toMatch(
			/ne passe que par 7 nœuds/
		);
		expect(parse('tracer: courbe y = x^2 - 1', 'placer: A=(1 ; 0)').errors[0].message).toMatch(
			/un seul geste/
		);
		expect(parse('tracer: courbe y = a*x').errors[0].message).toMatch(/en x seulement/);
		expect(parse('tracer: courbe x^2').errors[0].message).toMatch(/illisible/);
	});

	it('refus : une fonction dessinée qui serait la réponse, ou de même nom', () => {
		expect(parse('f(x) = x^2 - 1', 'tracer: courbe f(x) = x^2 - 1').errors[0].message).toMatch(
			/nom f déjà utilisé/
		);
		expect(parse('f(x) = 2x', 'tracer: courbe f(x) = x^2 - 1').errors[0].message).toMatch(
			/nom f déjà utilisé/
		);
		expect(parse('g(x) = x^2 - 1', 'tracer: courbe y = x^2 - 1').errors[0].message).toMatch(
			/dessinerait la réponse/
		);
		expect(parse('g(x) = (x-1)(x+1)', 'tracer: courbe y = x^2 - 1').errors[0].message).toMatch(
			/dessinerait la réponse/
		);
		expect(parse('g(x) = 2x', 'tracer: courbe y = x^2 - 1').errors).toEqual([]);
	});

	it('`Courbe` avec une majuscule se lit', () => {
		expect(parse('tracer: Courbe y = x^2 - 1').spec!.courbeTracee).toMatchObject({ minPoints: 7 });
	});
});

describe('juge et phrases', () => {
	it('juste : tous les points, dans n’importe quel ordre', () => {
		expect(isTracedCurveCorrect(ALL, 'courbe x^2 - 1 sur -3;3 points 7')).toBe(true);
		const shuffled = ALL.split('/').reverse().join('/');
		expect(isTracedCurveCorrect(shuffled, 'courbe x^2 - 1 sur -3;3 points 7')).toBe(true);
	});

	it('point faux : nommé, avec la bonne valeur (et le nom de la fonction s’il y en a un)', () => {
		const wrong = ALL.replace('-2;3', '-2;-5');
		expect(tracedCurveMistakes(wrong, CURVE)).toEqual([
			'Le point (-2 ; -5) n’est pas sur la courbe : pour x = -2, y = 3.'
		]);
		expect(tracedCurveMistakes(wrong, { ...CURVE, name: 'f' })).toEqual([
			'Le point (-2 ; -5) n’est pas sur la courbe : f(-2) = 3.'
		]);
	});

	it('courbe incomplète, trop peu de points, rien posé', () => {
		expect(tracedCurveMistakes('-3;8/-2;3/-1;0/0;-1/1;0', CURVE)).toEqual([
			'La courbe doit aller de x = -3 à x = 3.',
			'Il faut au moins 7 points.'
		]);
		expect(tracedCurveMistakes('-3;8/0;-1/3;8', CURVE)).toEqual(['Il faut au moins 7 points.']);
		expect(tracedCurveMistakes('', CURVE)).toEqual(['Tu n’as placé aucun point.']);
	});

	it('point hors de l’intervalle', () => {
		const curve = { ...CURVE, from: -2, to: 2, minPoints: 5 };
		expect(tracedCurveMistakes(`${'-2;3/-1;0/0;-1/1;0/2;3'}/3;8`, curve)).toEqual([
			'Le point (3 ; 8) est en dehors de [-2 ; 2].',
			'La courbe doit aller de x = -2 à x = 2.'
		]);
	});

	it('deux points sur la même verticale : faux, même tous sur la courbe', () => {
		const forged = '-3;8/-3;8/-3;8/-3;8/-3;8/-3;8/3;8';
		expect(isTracedCurveCorrect(forged, 'courbe x^2 - 1 sur -3;3 points 7')).toBe(false);
		expect(tracedCurveMistakes(forged, CURVE)).toEqual([
			'Un seul point par verticale : x = -3 en a plusieurs.',
			'Il faut au moins 7 points.'
		]);
		expect(isTracedCurveCorrect(`${ALL}/0;-1`, 'courbe x^2 - 1 sur -3;3 points 7')).toBe(false);
	});

	it('poser un point remplace celui de même abscisse ; réponse triée', () => {
		const points = withCurvePoint(readCurveAnswer('1;0/-1;0'), { x: 1, y: 3 });
		expect(curveAnswer(points)).toBe('-1;0/1;3');
	});
});

describe('corrigé dessiné (`solution: oui`)', () => {
	it('la courbe en segments et ses nœuds d’abscisse entière', async () => {
		const { solvedOverlay } = await import('../../utils/courbe-solution');
		const node = parse('tracer: courbe y = x^2 - 1', 'solution: oui');
		expect(node.errors).toEqual([]);
		const overlay = solvedOverlay(node.spec!);
		expect(overlay.marks).toHaveLength(7);
		expect(overlay.traces.length).toBeGreaterThan(50);
	});
});
