/**
 * Atelier — un morceau EN UN POINT : `f(x) = sin(x)/x pour x ≠ 0, 1 pour x = 0`.
 *
 * Chantier `fonctions-par-morceaux`, PR 3 (phase 0 validée par David le
 * 2026-11-28, « je suis tes recos », journal
 * `docs/wip/fonctions-par-morceaux-progress.md` § PR 3) : la condition
 * `x = a` (un point, ou plusieurs reliés par « ou ») s'écrit comme les autres ;
 * `x ≠ a` marchait déjà. Q7 : une fonction faite seulement de points est
 * refusée. Les ronds du tracé (Géométrie) : point plein isolé, rond vide du
 * trou bouché ailleurs, rond plein quand la valeur est prise (Q5, Q6).
 */

import { describe, it, expect } from 'vitest';
import { CalcDesk } from '../desk.svelte';
import { Atelier } from '../atelier.svelte';
import { fieldLatexOf } from '../mathfield';
import { intervalLabelOf, POINTS_ONLY } from '../interval';
import { AtelierFigure, syncFigure } from '../figure-sync';
import type { Entry } from '../desk.svelte';
import { createTransformer } from '#lib/geometry-core/viewport/viewport.ts';
import { functionToSVG } from '#lib/geometry-core/rendering/svg-primitives.ts';

// =============================================================================
// Aides
// =============================================================================

function desk(...definitions: string[]): CalcDesk {
	const d = new CalcDesk(new Atelier());
	for (const definition of definitions) {
		d.submit(definition);
		if (d.entries.at(-1)?.failed) {
			throw new Error(`définition refusée : ${definition} — ${d.entries.at(-1)?.text}`);
		}
	}
	return d;
}

function last(d: CalcDesk): Entry {
	const entry = d.entries.at(-1);
	if (entry === undefined) throw new Error('aucune ligne');
	return entry;
}

function answer(d: CalcDesk, line: string): { text: string; failed: boolean } {
	d.submit(line);
	const entry = last(d);
	return { text: entry.text, failed: entry.failed };
}

function slide(d: CalcDesk, name: string, value: number): void {
	const moved = d.atelier.slideTo(name, value);
	if (!moved.ok) throw new Error(moved.message);
}

const SINC = 'f(x) = sin(x)/x pour x ≠ 0, 1 pour x = 0';
const HOLE_FILLED = 'g(x) = (x^2-1)/(x-1) pour x ≠ 1, 2 pour x = 1';

// =============================================================================
// Calcul : nominal
// =============================================================================

describe('Calcul : un morceau en un point', () => {
	it('sin(x)/x pour x ≠ 0, 1 pour x = 0 : f(0) = 1, f(π) = 0, définie sur ℝ', () => {
		const d = desk(SINC);
		expect(d.atelier.get('f')?.status).toBe('ok');
		expect(answer(d, 'f(0)')).toEqual({ text: '1', failed: false });
		expect(answer(d, 'f(π)')).toEqual({ text: '0', failed: false });
		expect(intervalLabelOf(d.atelier.get('f')!)).toBeNull();
	});

	it('(x²−1)/(x−1) pour x ≠ 1, 2 pour x = 1 : g(1) = 2, g(3) = 4', () => {
		const d = desk(HOLE_FILLED);
		expect(answer(d, 'g(1)')).toEqual({ text: '2', failed: false });
		expect(answer(d, 'g(3)')).toEqual({ text: '4', failed: false });
	});

	it('plusieurs points dans un morceau : 0 pour x = 0 ou x = 1', () => {
		const d = desk('f(x) = 1/(x^2-x) pour x ≠ 0 et x ≠ 1, 0 pour x = 0 ou x = 1');
		expect(answer(d, 'f(0)')).toEqual({ text: '0', failed: false });
		expect(answer(d, 'f(1)')).toEqual({ text: '0', failed: false });
		expect(answer(d, 'f(2)')).toEqual({ text: '1/2', failed: false });
	});

	it('un point entre deux morceaux : x pour x < 0, 7 pour x = 0, x^2 pour x > 0', () => {
		const d = desk('f(x) = x pour x < 0, 7 pour x = 0, x^2 pour x > 0');
		expect(answer(d, 'f(0)')).toEqual({ text: '7', failed: false });
		expect(answer(d, 'f(-2)')).toEqual({ text: '-2', failed: false });
		expect(answer(d, 'f(3)')).toEqual({ text: '9', failed: false });
		expect(intervalLabelOf(d.atelier.get('f')!)).toBeNull();
	});

	it('« sinon » après un point : 1 pour x = 0, x sinon', () => {
		const d = desk('f(x) = 1 pour x = 0, x sinon');
		expect(answer(d, 'f(0)')).toEqual({ text: '1', failed: false });
		expect(answer(d, 'f(5)')).toEqual({ text: '5', failed: false });
	});

	it('un point qui ne bouche pas tout : x pour x < 0, 5 pour x = 1 — ensemble ]−∞ ; 0[ ∪ {1}', () => {
		const d = desk('f(x) = x pour x < 0, 5 pour x = 1');
		expect(answer(d, 'f(1)')).toEqual({ text: '5', failed: false });
		expect(answer(d, 'f(0,5)').failed).toBe(true);
		expect(intervalLabelOf(d.atelier.get('f')!)).toContain('{1}');
	});

	it('le point suit le curseur : x^2 pour x ≠ k, 5 pour x = k', () => {
		const d = desk('k = 2', 'f(x) = x^2 pour x ≠ k, 5 pour x = k');
		expect(answer(d, 'f(2)')).toEqual({ text: '5', failed: false });
		expect(answer(d, 'f(3)')).toEqual({ text: '9', failed: false });
		slide(d, 'k', 3);
		expect(answer(d, 'f(3)')).toEqual({ text: '5', failed: false });
		expect(answer(d, 'f(2)')).toEqual({ text: '4', failed: false });
	});

	it('x ≠ a reste comme avant : x pour x ≠ 0 (ensemble choisi ℝ \\ {0})', () => {
		const d = desk('p(x) = x pour x ≠ 0');
		expect(answer(d, 'p(0)').failed).toBe(true);
		expect(answer(d, 'p(1)')).toEqual({ text: '1', failed: false });
	});
});

// =============================================================================
// Calcul : refus
// =============================================================================

describe('Calcul : refus d’un morceau en un point', () => {
	it('le point déjà pris par un autre morceau : x pour x ≤ 0, 1 pour x = 0', () => {
		const d = desk();
		const refused = answer(d, 'f(x) = x pour x ≤ 0, 1 pour x = 0');
		expect(refused.failed).toBe(true);
		expect(refused.text).toMatch(/^Les conditions se chevauchent sur \{0\}/);
		expect(d.atelier.get('f')).toBeUndefined();
	});

	it('deux morceaux sur le même point : 1 pour x = 0, 2 pour x = 0, x sinon', () => {
		const d = desk();
		const refused = answer(d, 'f(x) = 1 pour x = 0, 2 pour x = 0, x sinon');
		expect(refused.failed).toBe(true);
		expect(refused.text).toMatch(/^Les conditions se chevauchent/);
	});

	it('la formule non définie en son point : 1/x pour x = 0', () => {
		const d = desk();
		const refused = answer(d, 'f(x) = x pour x > 0, 1/x pour x = 0');
		expect(refused.failed).toBe(true);
		expect(refused.text).toContain("n'est pas défini");
		expect(refused.text).toContain('0');
	});

	it('Q7 : une fonction faite d’un seul point, 1 pour x = 0', () => {
		const d = desk();
		expect(answer(d, 'f(x) = 1 pour x = 0')).toEqual({ text: POINTS_ONLY, failed: true });
		expect(d.atelier.get('f')).toBeUndefined();
	});

	it('Q7 : une fonction faite de points, 1 pour x = 0, 2 pour x = 1', () => {
		const d = desk();
		expect(answer(d, 'f(x) = 1 pour x = 0, 2 pour x = 1')).toEqual({
			text: POINTS_ONLY,
			failed: true
		});
	});

	it('revue : un ensemble vide se dit vide, x pour x ≠ 1 et x = 1', () => {
		const d = desk();
		const refused = answer(d, 'f(x) = x pour x ≠ 1 et x = 1');
		expect(refused.failed).toBe(true);
		expect(refused.text).toBe("L'intervalle est vide.");
	});

	it('le curseur qui pose le point sur un autre morceau : carte en erreur, puis retour', () => {
		const d = desk('k = 0', 'f(x) = x pour x > 1, 5 pour x = k');
		expect(d.atelier.get('f')?.status).toBe('ok');
		slide(d, 'k', 2);
		const f = d.atelier.get('f');
		expect(f?.status).toBe('error');
		expect(f?.message).toMatch(/^Les conditions se chevauchent/);
		slide(d, 'k', 0);
		expect(d.atelier.get('f')?.status).toBe('ok');
	});

	it('les commandes restent refusées (Q3)', () => {
		const d = desk(SINC);
		const refused = answer(d, '.dériver f');
		expect(refused.failed).toBe(true);
		expect(refused.text).toContain('f est définie par morceaux');
	});
});

// =============================================================================
// La carte
// =============================================================================

describe('la carte : un morceau en un point', () => {
	it('réaffiche « pour x = 0 », et le champ relu redonne la même fonction', () => {
		const d = desk(SINC);
		const latex = fieldLatexOf(d.atelier.get('f')!, d.atelier.functionNames);
		expect(latex).not.toContain('cases');
		expect(latex.match(/\\text\{ pour \}/g)).toHaveLength(2);
		const updated = d.atelier.update('f', latex, 'keyboard');
		expect(updated.ok).toBe(true);
		expect(answer(d, 'f(0)')).toEqual({ text: '1', failed: false });
	});

	it('écrit dans le champ de maths : x\\text{ pour }x\\ne1,2\\text{ pour }x=1', () => {
		const atelier = new Atelier();
		const created = atelier.create(
			{
				kind: 'function',
				name: 'g',
				definition: '\\frac{x^2-1}{x-1}\\text{ pour }x\\ne1,2\\text{ pour }x=1'
			},
			'keyboard'
		);
		expect(created.ok).toBe(true);
		expect(atelier.get('g')?.status).toBe('ok');
	});

	it('MathLive colle les mots : 1pourx=0,xsinon', () => {
		const atelier = new Atelier();
		const created = atelier.create(
			{ kind: 'function', name: 'f', definition: '1pourx=0,x\\text{ sinon}' },
			'keyboard'
		);
		expect(created.ok).toBe(true);
		expect(atelier.get('f')?.status).toBe('ok');
	});
});

// =============================================================================
// Géométrie : les ronds (Q5, Q6)
// =============================================================================

describe('Géométrie : point isolé et trou bouché', () => {
	const DIMS = { width: 400, height: 400 };
	const TRANSFORMER = createTransformer({ xMin: -10, xMax: 10, yMin: -10, yMax: 10 }, 400, 400);

	function markersAt(definition: string, x: number) {
		const d = desk(definition);
		const name = definition[0];
		d.atelier.setInFigure(name, true);
		const target = new AtelierFigure();
		syncFigure(d.atelier.memory, target);
		const element = target.figure
			.getAllElements()
			.find((el) => el.visible && el.type === 'function' && el.label === name);
		if (element === undefined) throw new Error(`pas de courbe ${name}`);
		const svg = functionToSVG(element.id, target.figure, TRANSFORMER, DIMS);
		if (svg === null) throw new Error(`courbe ${name} sans tracé`);
		const at = TRANSFORMER.mathToSvg(x, 0).x;
		return (svg.endpointMarkers ?? [])
			.filter((m) => Math.abs(m.cx - at) < 1)
			.map((m) => ({
				y: Math.round(TRANSFORMER.svgToMath(m.cx, m.cy).y * 100) / 100,
				filled: m.bracketType === 'closed'
			}))
			.sort((a, b) => a.y - b.y);
	}

	it('trou bouché ailleurs : rond vide en (1 ; 2), point plein en (1 ; 5)', () => {
		expect(markersAt('g(x) = (x^2-1)/(x-1) pour x ≠ 1, 5 pour x = 1', 1)).toEqual([
			{ y: 2, filled: false },
			{ y: 5, filled: true }
		]);
	});

	it('Q5 : trou bouché au même endroit, un rond plein en (0 ; 1)', () => {
		expect(markersAt(SINC, 0)).toEqual([{ y: 1, filled: true }]);
	});

	it('point sans courbe autour : 1/x pour x ≠ 0, 0 pour x = 0', () => {
		expect(markersAt('f(x) = 1/x pour x ≠ 0, 0 pour x = 0', 0)).toEqual([{ y: 0, filled: true }]);
	});

	it('revue : un trou entre les morceaux, rond vide en (0 ; 0)', () => {
		expect(markersAt('f(x) = x pour x < 0, x^2 pour x > 0', 0)).toEqual([{ y: 0, filled: false }]);
	});

	it('revue : un point loin des autres morceaux, x pour x < 0, 5 pour x = 1', () => {
		expect(markersAt('f(x) = x pour x < 0, 5 pour x = 1', 1)).toEqual([{ y: 5, filled: true }]);
	});

	it('revue : une borne non simple, 1 pour x = 1/2, x sinon', () => {
		expect(markersAt('f(x) = 1 pour x = 1/2, x sinon', 0.5)).toEqual([
			{ y: 0.5, filled: false },
			{ y: 1, filled: true }
		]);
	});

	it('le saut garde ses ronds : vide en (2 ; 2), plein en (2 ; 4)', () => {
		expect(markersAt('f(x) = x pour x < 2, x^2 pour x ≥ 2', 2)).toEqual([
			{ y: 2, filled: false },
			{ y: 4, filled: true }
		]);
	});
});
