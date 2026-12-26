/**
 * Forme `demidroite(O, A, angle=θ)` : demi-droite d'origine O qui fait θ
 * avec [OA) (θ > 0 : sens inverse des aiguilles d'une montre). Et
 * `point(A, longueur=distance(B, C), …)` / `segment(A, longueur=distance(B, C), …)`.
 */

import { describe, it, expect } from 'vitest';
import { runDsl, serializeDsl } from '../index';
import { geoToNumber } from '../../compute/to-number';
import { numeric } from '../../types/geo-value';
import { isRay } from '../../types/elements';

type Run = ReturnType<typeof runDsl>;

function pos(run: Run, id: string) {
	const p = run.figure.getPosition(id);
	if (!p) throw new Error(`pas de position pour ${id}`);
	return { x: geoToNumber(p.x), y: geoToNumber(p.y) };
}

function idOf(run: Run, name: string): string {
	const id = run.symbols.get(name)?.figureId;
	if (!id) throw new Error(`symbole ${name} introuvable`);
	return id;
}

/** Angle polaire (degrés) de la direction de la demi-droite `name`. */
function rayDirectionDeg(run: Run, name: string): number {
	const el = run.figure.getElementById(idOf(run, name));
	if (!el || !isRay(el)) throw new Error(`${name} n'est pas une demi-droite`);
	const o = pos(run, el.originId);
	const t = pos(run, el.throughId);
	return (Math.atan2(t.y - o.y, t.x - o.x) * 180) / Math.PI;
}

describe('demidroite(O, A, angle=θ)', () => {
	it('50° dans le sens inverse des aiguilles d’une montre depuis [OA)', () => {
		const run = runDsl(
			['O = point(0, 0)', 'A = point(4, 0)', 'd = demidroite(O, A, angle=50)'].join('\n')
		);
		expect(run.figure.getElementById(idOf(run, 'd'))?.type).toBe('ray');
		expect(rayDirectionDeg(run, 'd')).toBeCloseTo(50);
	});

	it('angle négatif : de l’autre côté de [OA)', () => {
		const run = runDsl(
			['O = point(0, 0)', 'A = point(4, 0)', 'd = demidroite(O, A, angle=-50)'].join('\n')
		);
		expect(rayDirectionDeg(run, 'd')).toBeCloseTo(-50);
	});

	it('[OA) oblique : l’angle se compte depuis [OA)', () => {
		const run = runDsl(
			['O = point(1, 1)', 'A = point(1, 5)', 'd = demidroite(O, A, angle=30)'].join('\n')
		);
		expect(rayDirectionDeg(run, 'd')).toBeCloseTo(120);
	});

	it('origine en O ; seul l’élément principal est visible (point d’appui caché)', () => {
		const run = runDsl(
			['O = point(0, 0)', 'A = point(4, 0)', 'd = demidroite(O, A, angle=50)'].join('\n')
		);
		const el = run.figure.getElementById(idOf(run, 'd'));
		if (!el || !isRay(el)) throw new Error('pas une demi-droite');
		expect(el.originId).toBe(idOf(run, 'O'));
		expect(run.figure.getElementById(el.throughId)?.visible).toBe(false);
	});

	it('réactive : bouger A ou O fait suivre la demi-droite', () => {
		const run = runDsl(
			['O = point(0, 0)', 'A = point(4, 0)', 'd = demidroite(O, A, angle=50)'].join('\n')
		);
		run.figure.movePoint(idOf(run, 'A'), numeric(0), numeric(4));
		run.figure.recompute();
		expect(rayDirectionDeg(run, 'd')).toBeCloseTo(140);
		run.figure.movePoint(idOf(run, 'O'), numeric(0), numeric(8));
		run.figure.recompute();
		// [OA) pointe maintenant vers le bas (-90°) : 50° plus loin, -40°.
		expect(rayDirectionDeg(run, 'd')).toBeCloseTo(-40);
		const el = run.figure.getElementById(idOf(run, 'd'));
		if (!el || !isRay(el)) throw new Error('pas une demi-droite');
		expect(pos(run, el.originId)).toEqual({ x: 0, y: 8 });
	});

	it('l’angle suit un curseur', () => {
		const run = runDsl(
			[
				'O = point(0, 0)',
				'A = point(4, 0)',
				'a = slider(0, 180, 30)',
				'd = demidroite(O, A, angle=a)'
			].join('\n')
		);
		expect(rayDirectionDeg(run, 'd')).toBeCloseTo(30);
		run.figure.moveSlider(idOf(run, 'a'), 120);
		run.figure.recompute();
		expect(rayDirectionDeg(run, 'd')).toBeCloseTo(120);
	});

	it('round-trip : le script sérialisé redonne la même direction', () => {
		const run = runDsl(
			['O = point(0, 0)', 'A = point(4, 0)', 'd = demidroite(O, A, angle=50)'].join('\n')
		);
		const script = serializeDsl(run.figure, run.symbols);
		expect(script).toContain('d = demidroite(O, A, angle=50)');
		const again = runDsl(script);
		expect(rayDirectionDeg(again, 'd')).toBeCloseTo(50);
	});

	it('erreur : O et A confondus', () => {
		expect(() =>
			runDsl(['O = point(0, 0)', 'A = point(0, 0)', 'd = demidroite(O, A, angle=50)'].join('\n'))
		).toThrow(/confondus/);
	});

	it('erreur : angle qui n’est pas un nombre', () => {
		expect(() =>
			runDsl(
				[
					'O = point(0, 0)',
					'A = point(4, 0)',
					'B = point(1, 1)',
					'd = demidroite(O, A, angle=B)'
				].join('\n')
			)
		).toThrow(/angle/);
	});

	it('erreur : un seul point, la forme est rappelée', () => {
		expect(() => runDsl(['O = point(0, 0)', 'd = demidroite(O, angle=50)'].join('\n'))).toThrow(
			/demidroite/
		);
	});
});

describe('longueur=distance(B, C) pour point() et segment()', () => {
	it('point(A, longueur=distance(B, C), direction=D)', () => {
		const run = runDsl(
			[
				'A = point(0, 0)',
				'B = point(1, 1)',
				'C = point(4, 5)',
				'D = point(10, 0)',
				'E = point(A, longueur=distance(B, C), direction=D)'
			].join('\n')
		);
		const e = pos(run, idOf(run, 'E'));
		expect(e.x).toBeCloseTo(5);
		expect(e.y).toBeCloseTo(0);
	});

	it('segment(A, longueur=distance(A, B), angle=90)', () => {
		const run = runDsl(
			[
				'A = point(0, 0)',
				'B = point(3, 0)',
				's = segment(A, longueur=distance(A, B), angle=90)'
			].join('\n')
		);
		const el = run.figure.getElementById(idOf(run, 's'));
		if (!el || el.type !== 'segment') throw new Error('pas un segment');
		const end = pos(run, el.endId);
		expect(end.x).toBeCloseTo(0);
		expect(end.y).toBeCloseTo(3);
	});
});
