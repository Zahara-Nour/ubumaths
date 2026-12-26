import { describe, expect, it } from 'vitest';
import { computeAverage, parseGradeRow, type Grade } from '../averages.ts';
import { cloneState, DEFAULT_STATE, MAX_ROWS, readState, SCENARIOS } from '../scenarios.ts';

// Functions

function grades(rows: (typeof DEFAULT_STATE)['rows']): Grade[] {
	return rows.flatMap((row) => {
		const parsed = parseGradeRow(row);
		return parsed.ok ? [parsed.grade] : [];
	});
}

describe('scénarios', () => {
	it('toutes leurs lignes sont des notes valides', () => {
		for (const scenario of [{ state: DEFAULT_STATE }, ...SCENARIOS]) {
			for (const row of scenario.state.rows) expect(parseGradeRow(row).ok, row.score).toBe(true);
		}
	});

	it('l’interro sur 5 : A et C s’écartent nettement', () => {
		const interro = SCENARIOS.find((s) => s.id === 'interro');
		const list = grades(interro?.state.rows ?? []);
		expect(computeAverage('scaled', list)).toBeCloseTo(37 / 3, 10);
		expect(computeAverage('points', list)).toBeCloseTo(15.6, 10);
	});

	it('le coefficient 3 : B s’écarte de A', () => {
		const coefficient = SCENARIOS.find((s) => s.id === 'coefficient');
		const list = grades(coefficient?.state.rows ?? []);
		expect(computeAverage('weighted', list)).toBeCloseTo(10.6, 10);
	});

	it('cloneState : modifier la copie ne touche pas le scénario', () => {
		const copy = cloneState(DEFAULT_STATE);
		copy.rows[0].score = '9';
		copy.next.outOf = '5';
		expect(DEFAULT_STATE.rows[0].score).toBe('4');
		expect(DEFAULT_STATE.next.outOf).toBe('20');
	});
});

describe('readState', () => {
	it('relit un état gardé', () => {
		expect(readState(JSON.stringify(DEFAULT_STATE))).toEqual(DEFAULT_STATE);
	});

	it('rien de gardé, JSON abîmé ou forme inattendue : null', () => {
		expect(readState(null)).toBeNull();
		expect(readState('{pas du json')).toBeNull();
		expect(readState(JSON.stringify({ rows: 'non' }))).toBeNull();
		expect(readState(JSON.stringify({ rows: [{ score: 12 }], next: {} }))).toBeNull();
	});

	it('refuse trop de lignes ou des cases trop longues', () => {
		const many = { ...DEFAULT_STATE, rows: Array(MAX_ROWS + 1).fill(DEFAULT_STATE.rows[0]) };
		expect(readState(JSON.stringify(many))).toBeNull();
		const long = { ...DEFAULT_STATE, next: { outOf: '1'.repeat(21), coefficient: '1' } };
		expect(readState(JSON.stringify(long))).toBeNull();
	});
});
