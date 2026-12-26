/**
 * K4 du chantier calculatrice : l'application Hasard (décision 17).
 * K4-N1, K4-N2, K4-L1, K4-E1.
 */

import { describe, expect, it } from 'vitest';
import { createRandomSource } from '#lib/utils/random.ts';
import {
	DEFAULT_HASARD,
	MAX_REPETITIONS,
	TRACK_POINTS,
	drawBetween,
	flipCoin,
	formatFrequency,
	readWholeNumber,
	simulate,
	type HasardSettings
} from '../hasard';

function settings(change: Partial<HasardSettings>): HasardSettings {
	return { ...DEFAULT_HASARD, ...change };
}

function ok<T>(outcome: { ok: true; value: T } | { ok: false; message: string }): T {
	if (!outcome.ok) throw new Error(outcome.message);
	return outcome.value;
}

function message(outcome: { ok: boolean; message?: string }): string {
	if (outcome.ok) throw new Error('attendu : un refus');
	return outcome.message ?? '';
}

describe('lire un nombre entier tapé', () => {
	it('entiers, espaces de milliers, signe', () => {
		expect(readWholeNumber('1000')).toBe(1000);
		expect(readWholeNumber(' 10 000 ')).toBe(10000);
		expect(readWholeNumber('-3')).toBe(-3);
		expect(readWholeNumber('−3')).toBe(-3);
	});

	it('vide, décimal, lettres → null', () => {
		expect(readWholeNumber('')).toBeNull();
		expect(readWholeNumber('2,5')).toBeNull();
		expect(readWholeNumber('2.5')).toBeNull();
		expect(readWholeNumber('dix')).toBeNull();
	});
});

describe('K4-N1 : tirer une fois', () => {
	it('un entier entre 1 et 6, bornes comprises, toutes atteintes', () => {
		const random = createRandomSource(7);
		const seen = new Set<number>();
		for (let k = 0; k < 600; k++) {
			const value = ok(drawBetween('1', '6', random));
			expect(value).toBeGreaterThanOrEqual(1);
			expect(value).toBeLessThanOrEqual(6);
			seen.add(value);
		}
		expect([...seen].sort()).toEqual([1, 2, 3, 4, 5, 6]);
	});

	it('a = b : toujours a', () => {
		expect(ok(drawBetween('4', '4', createRandomSource(1)))).toBe(4);
	});

	it('pile ou face', () => {
		const random = createRandomSource(3);
		const seen = new Set(Array.from({ length: 50 }, () => flipCoin(random)));
		expect([...seen].sort()).toEqual(['Face', 'Pile']);
	});
});

describe('K4-E1 : refus d’une phrase pour un tirage', () => {
	it('a > b', () => {
		expect(message(drawBetween('6', '1', createRandomSource(1)))).toMatch(/plus petit/);
	});

	it('nombre non entier ou vide', () => {
		expect(message(drawBetween('1,5', '6', createRandomSource(1)))).toMatch(/entiers/);
		expect(message(drawBetween('', '6', createRandomSource(1)))).toMatch(/entiers/);
	});

	it('bornes trop grandes', () => {
		expect(message(drawBetween('1', '10000000000', createRandomSource(1)))).toMatch(
			/1 000 000 000/
		);
	});
});

describe('K4-N1 : simuler 1 000 lancers de dé', () => {
	const result = ok(
		simulate(settings({ experiment: 'die', repetitions: '1000' }), createRandomSource(42))
	);

	it('six issues, de 1 à 6, total 1 000', () => {
		expect(result.n).toBe(1000);
		expect(result.issues.map((issue) => issue.label)).toEqual(['1', '2', '3', '4', '5', '6']);
		expect(result.issues.reduce((sum, issue) => sum + issue.count, 0)).toBe(1000);
	});

	it('la fréquence de chaque issue au fil des lancers, jusqu’à la fréquence finale', () => {
		expect(result.steps[0]).toBe(1);
		expect(result.steps.at(-1)).toBe(1000);
		expect(result.steps.length).toBeLessThanOrEqual(TRACK_POINTS);
		result.issues.forEach((issue, i) => {
			const track = result.tracks[i];
			expect(track.length).toBe(result.steps.length);
			expect(track.at(-1)).toBeCloseTo(issue.count / 1000, 12);
			for (const frequency of track) {
				expect(frequency).toBeGreaterThanOrEqual(0);
				expect(frequency).toBeLessThanOrEqual(1);
			}
		});
	});

	it('même graine, mêmes effectifs', () => {
		const again = ok(
			simulate(settings({ experiment: 'die', repetitions: '1000' }), createRandomSource(42))
		);
		expect(again.issues).toEqual(result.issues);
	});

	it('n petit : un point par lancer', () => {
		const ten = ok(
			simulate(settings({ experiment: 'die', repetitions: '10' }), createRandomSource(1))
		);
		expect(ten.steps).toEqual([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]);
	});
});

describe('les autres expériences', () => {
	it('pièce : Pile, Face', () => {
		const result = ok(
			simulate(settings({ experiment: 'coin', repetitions: '100' }), createRandomSource(5))
		);
		expect(result.issues.map((issue) => issue.label)).toEqual(['Pile', 'Face']);
		expect(result.issues[0].count + result.issues[1].count).toBe(100);
	});

	it('somme de deux dés : de 2 à 12, 7 la plus fréquente sur 10 000', () => {
		const result = ok(
			simulate(settings({ experiment: 'two-dice', repetitions: '10 000' }), createRandomSource(9))
		);
		expect(result.issues.map((issue) => issue.label)).toEqual([
			'2',
			'3',
			'4',
			'5',
			'6',
			'7',
			'8',
			'9',
			'10',
			'11',
			'12'
		]);
		const most = result.issues.reduce((best, issue) => (issue.count > best.count ? issue : best));
		expect(most.label).toBe('7');
	});

	it('K4-N2 : urne de 3 rouges et 2 bleues, 100 tirages → rouge, bleue', () => {
		const result = ok(
			simulate(
				settings({
					experiment: 'urn',
					repetitions: '100',
					urn: [
						{ name: 'rouge', count: '3' },
						{ name: 'bleue', count: '2' }
					]
				}),
				createRandomSource(11)
			)
		);
		expect(result.issues.map((issue) => issue.label)).toEqual(['rouge', 'bleue']);
		expect(result.issues[0].count + result.issues[1].count).toBe(100);
	});

	it('urne : une couleur sans boule reste dans le tableau, jamais tirée', () => {
		const result = ok(
			simulate(
				settings({
					experiment: 'urn',
					repetitions: '1000',
					urn: [
						{ name: 'verte', count: '0' },
						{ name: 'jaune', count: '1' }
					]
				}),
				createRandomSource(2)
			)
		);
		expect(result.issues).toEqual([
			{ label: 'verte', count: 0 },
			{ label: 'jaune', count: 1000 }
		]);
	});
});

describe('K4-L1 : bornes du nombre de répétitions', () => {
	it('10 000 répétitions en moins d’une seconde', () => {
		const start = performance.now();
		const result = ok(
			simulate(settings({ experiment: 'two-dice', repetitions: '10000' }), createRandomSource(1))
		);
		expect(result.n).toBe(10000);
		expect(performance.now() - start).toBeLessThan(1000);
	});

	it('100 000 acceptées, au-delà refus qui dit la borne', () => {
		expect(
			ok(simulate(settings({ repetitions: String(MAX_REPETITIONS) }), createRandomSource(1))).n
		).toBe(100000);
		expect(message(simulate(settings({ repetitions: '100001' }), createRandomSource(1)))).toMatch(
			/100 000/
		);
	});
});

describe('K4-E1 : refus d’une phrase pour une simulation', () => {
	it('n nul, négatif ou non entier', () => {
		expect(message(simulate(settings({ repetitions: '0' }), createRandomSource(1)))).toMatch(
			/au moins une/
		);
		expect(message(simulate(settings({ repetitions: '-5' }), createRandomSource(1)))).toMatch(
			/au moins une/
		);
		expect(message(simulate(settings({ repetitions: '2,5' }), createRandomSource(1)))).toMatch(
			/entier/
		);
		expect(message(simulate(settings({ repetitions: '' }), createRandomSource(1)))).toMatch(
			/entier/
		);
	});

	it('urne vide', () => {
		const empty = settings({
			experiment: 'urn',
			urn: [
				{ name: 'rouge', count: '0' },
				{ name: 'bleue', count: '0' }
			]
		});
		expect(message(simulate(empty, createRandomSource(1)))).toMatch(/vide/);
		expect(
			message(simulate(settings({ experiment: 'urn', urn: [] }), createRandomSource(1)))
		).toMatch(/vide/);
	});

	it('urne : nombre de boules non entier, couleur sans nom, deux couleurs du même nom', () => {
		const run = (urn: HasardSettings['urn']) =>
			message(simulate(settings({ experiment: 'urn', urn }), createRandomSource(1)));
		expect(run([{ name: 'rouge', count: '1,5' }])).toMatch(/« rouge »/);
		expect(run([{ name: ' ', count: '2' }])).toMatch(/nom/);
		expect(
			run([
				{ name: 'rouge', count: '2' },
				{ name: 'Rouge ', count: '1' }
			])
		).toMatch(/même nom/);
	});

	it('chaque refus tient en une phrase', () => {
		const refusals = [
			message(drawBetween('6', '1', createRandomSource(1))),
			message(simulate(settings({ repetitions: '0' }), createRandomSource(1))),
			message(simulate(settings({ experiment: 'urn', urn: [] }), createRandomSource(1)))
		];
		for (const refusal of refusals) expect(refusal.match(/[.!?]/g)?.length).toBe(1);
	});
});

describe('fréquences écrites', () => {
	it('exacte jusqu’à quatre décimales, sinon arrondie avec ≈', () => {
		expect(formatFrequency(167, 1000)).toBe('0,167');
		expect(formatFrequency(1673, 10000)).toBe('0,1673');
		expect(formatFrequency(5, 10)).toBe('0,5');
		expect(formatFrequency(10, 10)).toBe('1');
		expect(formatFrequency(0, 10)).toBe('0');
		expect(formatFrequency(1, 3)).toBe('≈ 0,3333');
		expect(formatFrequency(16731, 100000)).toBe('≈ 0,1673');
		// Sortie, mais trop rarement pour quatre décimales : jamais « ≈ 0 »
		expect(formatFrequency(1, 100000)).toBe('< 0,0001');
		expect(formatFrequency(4, 100000)).toBe('< 0,0001');
		expect(formatFrequency(5, 100000)).toBe('≈ 0,0001');
	});
});

describe('aucune probabilité théorique', () => {
	it('le résultat ne porte que des effectifs et des fréquences observées', () => {
		const result = ok(
			simulate(settings({ experiment: 'die', repetitions: '100' }), createRandomSource(1))
		);
		expect(Object.keys(result).sort()).toEqual(['issues', 'n', 'steps', 'tracks']);
		expect(Object.keys(result.issues[0]).sort()).toEqual(['count', 'label']);
	});
});
