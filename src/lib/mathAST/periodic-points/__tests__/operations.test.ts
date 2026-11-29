/**
 * Brique des points périodiques (ADR 0047) : réunion, points communs,
 * différence, appartenance, mise en écriture. Points PARSÉS (invariant 4).
 */

import { describe, it, expect } from 'vitest';
import type { MathNode } from '../../types';
import type { PeriodicOptions, PeriodicPoints } from '../types';
import { parseLatex } from '../../parser';
import { toLatex } from '../../latex-generator';
import {
	commonPeriodicPoints,
	containsPeriodicPoint,
	differencePeriodicPoints,
	unionPeriodicPoints,
	writePeriodicPoints
} from '../operations';
import { nodeKit, nodeNumber } from '../node-kit';

// =============================================================================
// Aides
// =============================================================================

const APPROX: PeriodicOptions = { approximate: true };

function node(latex: string): MathNode {
	return parseLatex(latex);
}

/** `{bases} + k·period`, et à côté `{isolated}`, depuis du LaTeX. */
function set(
	bases: readonly string[],
	period: string | null,
	isolated: readonly string[] = []
): PeriodicPoints<MathNode> {
	const periodNode = period === null ? null : node(period);
	return {
		bases: bases.map(node),
		period:
			periodNode === null ? null : { node: periodNode, numeric: nodeNumber(periodNode) ?? NaN },
		isolated: isolated.map(node)
	};
}

/** Ce qu'on lit d'un résultat : valeurs des bases, de la période, des isolés. */
function values(result: PeriodicPoints<MathNode> | null): {
	bases: number[];
	period: number | null;
	isolated: number[];
} | null {
	if (result === null) return null;
	const round = (x: number | null) => (x === null ? NaN : Math.round(x * 1e9) / 1e9);
	return {
		bases: result.bases.map((b) => round(nodeNumber(b))),
		period: result.period === null ? null : round(result.period.numeric),
		isolated: result.isolated.map((p) => round(nodeNumber(p)))
	};
}

const r = (x: number) => Math.round(x * 1e9) / 1e9;
const PI = Math.PI;

// =============================================================================
// Réunion
// =============================================================================

describe('unionPeriodicPoints — réunion', () => {
	it('kπ et π/2 + kπ forment une seule famille kπ/2', () => {
		const result = unionPeriodicPoints(
			[set(['0'], '\\pi'), set(['\\frac{\\pi}{2}'], '\\pi')],
			nodeKit
		);
		expect(values(result)).toEqual({ bases: [0], period: r(PI / 2), isolated: [] });
		// Période écrite exactement par `nodeKit` (écriture du domaine : π/2 en ligne)
		expect(result?.period && toLatex(result.period.node)).toBe('\\pi / 2');
	});

	it('kπ et π/4 + kπ/2 : trois bases sur π, en ordre croissant', () => {
		const result = unionPeriodicPoints(
			[set(['0'], '\\pi'), set(['\\frac{\\pi}{4}'], '\\frac{\\pi}{2}')],
			nodeKit
		);
		expect(values(result)).toEqual({
			bases: [0, r(PI / 4), r((3 * PI) / 4)],
			period: r(PI),
			isolated: []
		});
	});

	it('une famille contenue dans l’autre : la plus grande, à sa période la plus courte', () => {
		const result = unionPeriodicPoints(
			[set(['0'], '\\frac{\\pi}{6}'), set(['0'], '\\pi')],
			nodeKit
		);
		expect(values(result)).toEqual({ bases: [0], period: r(PI / 6), isolated: [] });
	});

	it('deux familles décalées d’une partie rationnelle (1 + kπ et kπ) restent deux bases', () => {
		const result = unionPeriodicPoints([set(['1'], '\\pi'), set(['0'], '\\pi')], nodeKit);
		expect(values(result)).toEqual({ bases: [0, 1], period: r(PI), isolated: [] });
	});

	it('un point isolé à côté d’une famille : π/2 + kπ et {1}', () => {
		const result = unionPeriodicPoints(
			[set(['\\frac{\\pi}{2}'], '\\pi'), set([], null, ['1'])],
			nodeKit
		);
		expect(values(result)).toEqual({ bases: [r(PI / 2)], period: r(PI), isolated: [1] });
	});

	it('un point isolé déjà membre de la famille disparaît : kπ et {π}', () => {
		const result = unionPeriodicPoints(
			[set(['0'], '\\pi'), set([], null, ['\\pi', '2\\pi'])],
			nodeKit
		);
		expect(values(result)).toEqual({ bases: [0], period: r(PI), isolated: [] });
	});

	it('des points isolés seuls : dédoublonnés, en ordre croissant, sans période', () => {
		const result = unionPeriodicPoints([set([], null, ['3', '-2']), set([], null, ['3'])], nodeKit);
		expect(values(result)).toEqual({ bases: [], period: null, isolated: [-2, 3] });
	});

	it('plus de 512 points sur la période commune : refus', () => {
		const result = unionPeriodicPoints(
			[set(['0'], '\\frac{\\pi}{300}'), set(['0'], '\\frac{\\pi}{301}')],
			nodeKit
		);
		expect(result).toBeNull();
	});

	it('périodes sans commune mesure (π et 1) : refus, même en approché', () => {
		expect(unionPeriodicPoints([set(['0'], '\\pi'), set(['0'], '1')], nodeKit)).toBeNull();
		expect(unionPeriodicPoints([set(['0'], '\\pi'), set(['0'], '1')], nodeKit, APPROX)).toBeNull();
	});

	it('une base qui ne se lit pas c + qπ : refus en exact, réunion en approché', () => {
		const families = [set(['\\arcsin\\left(\\frac{1}{3}\\right)'], '2\\pi'), set(['0'], '\\pi')];
		expect(unionPeriodicPoints(families, nodeKit)).toBeNull();
		expect(values(unionPeriodicPoints(families, nodeKit, APPROX))).toEqual({
			bases: [0, r(Math.asin(1 / 3)), r(PI)],
			period: r(2 * PI),
			isolated: []
		});
	});

	it('plafond du multiple commun (maxCommonMultiple) : 2π/13 et 2π/14 refusés au-delà de 12', () => {
		const families = [set(['0'], '\\frac{2\\pi}{13}'), set(['0'], '\\frac{2\\pi}{14}')];
		expect(unionPeriodicPoints(families, nodeKit, { maxCommonMultiple: 12 })).toBeNull();
		expect(values(unionPeriodicPoints(families, nodeKit))?.period).toBe(r(2 * PI));
	});
});

// =============================================================================
// Mise en écriture
// =============================================================================

describe('writePeriodicPoints — mise en écriture', () => {
	it('période raccourcie ; dans chaque orbite, la base la plus proche de 0', () => {
		const result = writePeriodicPoints(
			set(
				['\\frac{\\pi}{6}', '\\frac{5\\pi}{6}', '-\\frac{\\pi}{6}', '-\\frac{5\\pi}{6}'],
				'2\\pi'
			),
			nodeKit
		);
		expect(values(result)).toEqual({
			bases: [r(-PI / 6), r(PI / 6)],
			period: r(PI),
			isolated: []
		});
	});

	it('à égalité de distance à 0, la base positive : {−π/2 ; π/2} + 2kπ → π/2 + kπ', () => {
		const result = writePeriodicPoints(
			set(['-\\frac{\\pi}{2}', '\\frac{\\pi}{2}'], '2\\pi'),
			nodeKit
		);
		expect(values(result)).toEqual({ bases: [r(PI / 2)], period: r(PI), isolated: [] });
	});

	it('diviseurs choisis par l’appelant : {0 ; 2π/3 ; 4π/3} + 2kπ reste tel quel avec [2]', () => {
		const thirds = set(['0', '\\frac{2\\pi}{3}', '\\frac{4\\pi}{3}'], '2\\pi');
		expect(values(writePeriodicPoints(thirds, nodeKit))).toEqual({
			bases: [0],
			period: r((2 * PI) / 3),
			isolated: []
		});
		expect(values(writePeriodicPoints(thirds, nodeKit, { divisors: [2] }))).toEqual({
			bases: [0, r((2 * PI) / 3), r((4 * PI) / 3)],
			period: r(2 * PI),
			isolated: []
		});
	});

	it('une base sans orbite réunie garde son écriture : 3π/4 + kπ reste 3π/4', () => {
		const result = writePeriodicPoints(set(['\\frac{3\\pi}{4}'], '\\pi'), nodeKit);
		expect(result && toLatex(result.bases[0])).toBe(toLatex(node('\\frac{3\\pi}{4}')));
	});
});

// =============================================================================
// Points communs
// =============================================================================

describe('commonPeriodicPoints — points communs', () => {
	it('kπ et kπ/2 ont en commun kπ', () => {
		const result = commonPeriodicPoints(set(['0'], '\\pi'), set(['0'], '\\frac{\\pi}{2}'), nodeKit);
		expect(values(result)).toEqual({ bases: [0], period: r(PI), isolated: [] });
	});

	it('kπ et π/2 + kπ n’ont aucun point commun', () => {
		const result = commonPeriodicPoints(
			set(['0'], '\\pi'),
			set(['\\frac{\\pi}{2}'], '\\pi'),
			nodeKit
		);
		expect(values(result)).toEqual({ bases: [], period: null, isolated: [] });
	});

	it('kπ/2 et kπ/3 ont en commun kπ', () => {
		const result = commonPeriodicPoints(
			set(['0'], '\\frac{\\pi}{2}'),
			set(['0'], '\\frac{\\pi}{3}'),
			nodeKit
		);
		expect(values(result)).toEqual({ bases: [0], period: r(PI), isolated: [] });
	});

	it('une famille et des points : seuls les points membres restent (kπ et {π ; 2})', () => {
		const result = commonPeriodicPoints(set(['0'], '\\pi'), set([], null, ['\\pi', '2']), nodeKit);
		expect(values(result)).toEqual({ bases: [], period: null, isolated: [r(PI)] });
	});

	it('les points isolés communs restent : ({1} ∪ kπ) et {1}', () => {
		const result = commonPeriodicPoints(set(['0'], '\\pi', ['1']), set([], null, ['1']), nodeKit);
		expect(values(result)).toEqual({ bases: [], period: null, isolated: [1] });
	});
});

// =============================================================================
// Différence
// =============================================================================

describe('differencePeriodicPoints — différence', () => {
	it('kπ/2 privé de kπ : π/2 + kπ', () => {
		const result = differencePeriodicPoints(
			set(['0'], '\\frac{\\pi}{2}'),
			set(['0'], '\\pi'),
			nodeKit
		);
		expect(values(result)).toEqual({ bases: [r(PI / 2)], period: r(PI), isolated: [] });
	});

	it('kπ privé de kπ/2 : vide', () => {
		const result = differencePeriodicPoints(
			set(['0'], '\\pi'),
			set(['0'], '\\frac{\\pi}{2}'),
			nodeKit
		);
		expect(values(result)).toEqual({ bases: [], period: null, isolated: [] });
	});

	it('({1} ∪ kπ) privé de {1} : kπ', () => {
		const result = differencePeriodicPoints(
			set(['0'], '\\pi', ['1']),
			set([], null, ['1']),
			nodeKit
		);
		expect(values(result)).toEqual({ bases: [0], period: r(PI), isolated: [] });
	});

	it('une famille privée d’un point qui n’en est pas membre reste la famille : kπ privé de {1}', () => {
		const result = differencePeriodicPoints(set(['0'], '\\pi'), set([], null, ['1']), nodeKit);
		expect(values(result)).toEqual({ bases: [0], period: r(PI), isolated: [] });
	});

	it('une famille privée d’un de ses points ne s’écrit pas : kπ privé de {π} → refus', () => {
		expect(
			differencePeriodicPoints(set(['0'], '\\pi'), set([], null, ['\\pi']), nodeKit)
		).toBeNull();
	});

	it('en approché : {arcsin(1/3) ; π/2} + 2kπ privé de π/2 + 2kπ', () => {
		const result = differencePeriodicPoints(
			set(['\\arcsin\\left(\\frac{1}{3}\\right)', '\\frac{\\pi}{2}'], '2\\pi'),
			set(['\\frac{\\pi}{2}'], '2\\pi'),
			nodeKit,
			APPROX
		);
		expect(values(result)).toEqual({
			bases: [r(Math.asin(1 / 3))],
			period: r(2 * PI),
			isolated: []
		});
	});
});

// =============================================================================
// Appartenance
// =============================================================================

describe('containsPeriodicPoint — appartenance', () => {
	const tan = set(['\\frac{\\pi}{2}'], '\\pi', ['3']);

	it('un membre de la famille, un point isolé, un point hors de l’ensemble', () => {
		expect(containsPeriodicPoint(tan, node('-\\frac{3\\pi}{2}'), nodeKit)).toBe(true);
		expect(containsPeriodicPoint(tan, node('3'), nodeKit)).toBe(true);
		expect(containsPeriodicPoint(tan, node('\\frac{\\pi}{3}'), nodeKit)).toBe(false);
	});

	it('un point qui ne se lit pas c + qπ : indécidable en exact, tranché en approché', () => {
		const point = node('\\arcsin\\left(\\frac{1}{3}\\right)');
		expect(containsPeriodicPoint(tan, point, nodeKit)).toBeNull();
		expect(containsPeriodicPoint(tan, point, nodeKit, APPROX)).toBe(false);
	});
});
