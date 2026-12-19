import { describe, it, expect } from 'vitest';
import {
	finishLineOf,
	JOIN_CODE_ALPHABET,
	JOIN_CODE_PATTERN,
	MAX_SOLO_RIDERS,
	RACE_NAMES,
	rankStandings,
	raceTopic,
	STRIDES_BY_LENGTH
} from '../rules';

describe('Grand Prix : règles', () => {
	it('ligne : longueur × cavaliers en écuries, longueur en individuelle', () => {
		expect(finishLineOf('teams', 5, 7)).toBe(35);
		expect(finishLineOf('solo', 10, 1)).toBe(10);
		expect(STRIDES_BY_LENGTH.teams).toEqual({ short: 3, normal: 5, long: 8 });
		expect(STRIDES_BY_LENGTH.solo).toEqual({ short: 5, normal: 10, long: 15 });
	});

	it('classement : part de piste parcourue, pas le nombre de foulées', () => {
		const rang = rankStandings([
			{ teamIndex: 0, strides: 4, finishLine: 15 },
			{ teamIndex: 1, strides: 3, finishLine: 10 },
			{ teamIndex: 2, strides: 0, finishLine: null }
		]);
		expect(rang.map((s) => s.teamIndex)).toEqual([1, 0, 2]);
	});

	it('classement : à part égale, le plus de foulées, puis la première écurie', () => {
		const rang = rankStandings([
			{ teamIndex: 2, strides: 3, finishLine: 10 },
			{ teamIndex: 0, strides: 6, finishLine: 20 },
			{ teamIndex: 1, strides: 3, finishLine: 10 }
		]);
		expect(rang.map((s) => s.teamIndex)).toEqual([0, 1, 2]);
	});

	it('codes : alphabet sans I, O, 0, 1, motif de la base', () => {
		expect(JOIN_CODE_ALPHABET).not.toMatch(/[IO01]/);
		for (const signe of JOIN_CODE_ALPHABET) expect(`${signe}AAA`).toMatch(JOIN_CODE_PATTERN);
		expect('K0RX').not.toMatch(JOIN_CODE_PATTERN);
	});

	it('noms de course : distincts, assez nombreux, bornés comme en base', () => {
		expect(new Set(RACE_NAMES).size).toBe(RACE_NAMES.length);
		expect(RACE_NAMES.length).toBeGreaterThanOrEqual(40);
		expect(RACE_NAMES.length).toBeGreaterThan(MAX_SOLO_RIDERS);
		// La variante numérotée (« … II ») reste sous les 60 signes de la base
		expect(RACE_NAMES.every((n) => `${n} II`.length <= 60)).toBe(true);
	});

	it('canal : grand-prix:<id>', () => {
		expect(raceTopic('abc')).toBe('grand-prix:abc');
	});
});
