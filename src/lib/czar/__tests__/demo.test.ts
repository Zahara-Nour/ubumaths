import { describe, it, expect } from 'vitest';
import { createRandomSource } from '#lib/utils/random.ts';
import {
	CZAR_DEMO_DEFAULTS,
	CZAR_DEMO_MAX_FIGHTERS,
	DEMO_FIRST_HIT_MS,
	DEMO_JOIN_SPAN_MS,
	demoMaxHp,
	hitsDue,
	normalizeDemoSettings,
	planDemoHits,
	planDemoJoins,
	type CzarDemoSettings
} from '../demo';

// Constantes
const SEEDS = [1, 7, 42, 2026, 99_999];

// Functions
function settings(overrides: Partial<CzarDemoSettings> = {}): CzarDemoSettings {
	return { ...CZAR_DEMO_DEFAULTS, ...overrides };
}

function isAscending(values: readonly number[]): boolean {
	return values.every((v, i) => i === 0 || values[i - 1] <= v);
}

describe('Démonstration du Czar : réglages', () => {
	it('par défaut : 25 élèves, longueur normale, sablier de 2 min, victoire', () => {
		expect(CZAR_DEMO_DEFAULTS).toEqual({
			fighters: 25,
			length: 'normal',
			minutes: 2,
			outcome: 'victory'
		});
	});

	it('PV = élèves × 3, 5 ou 8 selon la longueur, comme la vraie bataille', () => {
		expect(demoMaxHp(25, 'short')).toBe(75);
		expect(demoMaxHp(25, 'normal')).toBe(125);
		expect(demoMaxHp(25, 'long')).toBe(200);
		expect(demoMaxHp(1, 'short')).toBe(3);
	});

	it('nombre d’élèves ramené entre 1 et 35, sablier inconnu ramené au défaut', () => {
		expect(normalizeDemoSettings(settings({ fighters: 0 })).fighters).toBe(1);
		expect(normalizeDemoSettings(settings({ fighters: 80 })).fighters).toBe(CZAR_DEMO_MAX_FIGHTERS);
		expect(normalizeDemoSettings(settings({ fighters: 12.7 })).fighters).toBe(12);
		expect(normalizeDemoSettings(settings({ fighters: Number.NaN })).fighters).toBe(25);
		const odd = { ...settings(), minutes: 7 } as unknown as CzarDemoSettings;
		expect(normalizeDemoSettings(odd).minutes).toBe(2);
	});
});

describe('Démonstration du Czar : les élèves rejoignent', () => {
	it('un par un, en quelques secondes, dans l’ordre', () => {
		for (const seed of SEEDS) {
			const joins = planDemoJoins(25, createRandomSource(seed));
			expect(joins).toHaveLength(25);
			expect(isAscending(joins)).toBe(true);
			expect(joins[0]).toBeGreaterThan(0);
			expect(joins.at(-1)).toBeLessThanOrEqual(DEMO_JOIN_SPAN_MS);
		}
	});

	it('un seul élève : il arrive quand même', () => {
		expect(planDemoJoins(1, createRandomSource(3))).toHaveLength(1);
	});
});

describe('Démonstration du Czar : les coups', () => {
	it('victoire : autant de coups que de PV, le dernier avant la fin du sablier', () => {
		for (const seed of SEEDS) {
			for (const length of ['short', 'normal', 'long'] as const) {
				for (const minutes of [1, 2, 5] as const) {
					const s = settings({ length, minutes, outcome: 'victory' });
					const hits = planDemoHits(s, 25, createRandomSource(seed));
					const durationMs = minutes * 60_000;
					expect(hits).toHaveLength(demoMaxHp(25, length));
					expect(isAscending(hits)).toBe(true);
					expect(hits[0]).toBeGreaterThanOrEqual(DEMO_FIRST_HIT_MS);
					// Victoire nette : il reste du sable, et la fin ne tombe pas tout de suite
					expect(hits.at(-1)).toBeLessThan(durationMs * 0.9);
					expect(hits.at(-1)).toBeGreaterThan(durationMs * 0.6);
				}
			}
		}
	});

	it('sablier vide : il reste des PV au Czar (une petite part), aucun coup après le sablier', () => {
		for (const seed of SEEDS) {
			const s = settings({ outcome: 'defeat' });
			const maxHp = demoMaxHp(25, s.length);
			const hits = planDemoHits(s, 25, createRandomSource(seed));
			const left = maxHp - hits.length;
			expect(left).toBeGreaterThanOrEqual(1);
			expect(left).toBeLessThanOrEqual(Math.ceil(maxHp * 0.2));
			expect(isAscending(hits)).toBe(true);
			expect(hits[0]).toBeGreaterThanOrEqual(DEMO_FIRST_HIT_MS);
			expect(hits.at(-1)).toBeLessThan(s.minutes * 60_000);
		}
	});

	it('le Czar passe par la furie : la défaite reste sous 25 % de PV', () => {
		for (const seed of SEEDS) {
			const s = settings({ outcome: 'defeat', length: 'short', fighters: 10 });
			const maxHp = demoMaxHp(10, 'short');
			const hits = planDemoHits(s, 10, createRandomSource(seed));
			expect((maxHp - hits.length) / maxHp).toBeLessThan(0.25);
		}
	});

	it('plus petite bataille : 1 élève, courte, 1 min', () => {
		const win = planDemoHits(
			settings({ fighters: 1, length: 'short', minutes: 1 }),
			1,
			createRandomSource(5)
		);
		expect(win).toHaveLength(3);
		const lose = planDemoHits(
			settings({ fighters: 1, length: 'short', minutes: 1, outcome: 'defeat' }),
			1,
			createRandomSource(5)
		);
		expect(lose.length).toBeGreaterThanOrEqual(1);
		expect(lose.length).toBeLessThanOrEqual(2);
	});

	it('chacun à son rythme, avec des pauses : les écarts entre coups ne sont pas réguliers', () => {
		const hits = planDemoHits(settings({ fighters: 3, length: 'long' }), 3, createRandomSource(11));
		const gaps = hits.slice(1).map((t, i) => t - hits[i]);
		const sorted = [...gaps].sort((a, b) => a - b);
		const median = sorted[Math.floor(sorted.length / 2)];
		expect(sorted.at(-1)).toBeGreaterThan(3 * median);
	});

	it('les PV sont fixés par les élèves présents au départ, pas par le réglage', () => {
		const hits = planDemoHits(settings({ fighters: 25 }), 9, createRandomSource(4));
		expect(hits).toHaveLength(demoMaxHp(9, 'normal'));
	});

	it('même graine, même bataille', () => {
		const a = planDemoHits(settings(), 25, createRandomSource(8));
		const b = planDemoHits(settings(), 25, createRandomSource(8));
		expect(a).toEqual(b);
	});
});

describe('Démonstration du Czar : coups à jouer entre deux instants', () => {
	const plan = [1000, 1000, 2500, 4000];

	it('compte les coups de ]depuis, jusqu’à]', () => {
		expect(hitsDue(plan, 0, 999)).toBe(0);
		expect(hitsDue(plan, 0, 1000)).toBe(2);
		expect(hitsDue(plan, 1000, 2500)).toBe(1);
		expect(hitsDue(plan, 2500, 10_000)).toBe(1);
		expect(hitsDue(plan, 0, 10_000)).toBe(4);
	});

	it('intervalle vide ou à l’envers : aucun coup', () => {
		expect(hitsDue(plan, 2000, 2000)).toBe(0);
		expect(hitsDue(plan, 3000, 2000)).toBe(0);
	});
});
