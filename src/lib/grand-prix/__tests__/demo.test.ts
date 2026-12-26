import { describe, it, expect } from 'vitest';
import { createRandomSource } from '#lib/utils/random.ts';
import { gapText } from '../display';
import { finishLineOf, MAX_SOLO_RIDERS, RACE_NAMES, STRIDES_BY_LENGTH } from '../rules';
import {
	RACE_DEMO_DEFAULTS,
	RACE_DEMO_FIRST_STRIDE_MS,
	RACE_DEMO_MAX_RIDERS,
	RACE_DEMO_SECONDS,
	normalizeRaceDemoSettings,
	planRaceDemoJoins,
	planRaceDemoStrides,
	stridesDue,
	type RaceDemoSettings
} from '../demo';

// Functions
function settingsOf(patch: Partial<RaceDemoSettings>): RaceDemoSettings {
	return normalizeRaceDemoSettings({ ...RACE_DEMO_DEFAULTS, ...patch });
}

/** Cavaliers par couloir, d'après les arrivées prévues */
function ridersByTeam(settings: RaceDemoSettings, seed: number): Map<number, number> {
	const counts = new Map<number, number>();
	for (const join of planRaceDemoJoins(settings, createRandomSource(seed))) {
		counts.set(join.teamIndex, (counts.get(join.teamIndex) ?? 0) + 1);
	}
	return counts;
}

/** Foulées de chaque couloir à l'arrivée du gagnant */
function finalStrides(settings: RaceDemoSettings, seed: number) {
	const riders = ridersByTeam(settings, seed);
	const plan = planRaceDemoStrides(settings, riders, createRandomSource(seed + 1));
	const strides = new Map<number, number>();
	for (const s of plan.strides) strides.set(s.teamIndex, (strides.get(s.teamIndex) ?? 0) + 1);
	const perRider = STRIDES_BY_LENGTH[settings.format][settings.length];
	const lines = new Map(
		[...riders].map(([team, count]) => [team, finishLineOf(settings.format, perRider, count)])
	);
	return { riders, plan, strides, lines };
}

const SEEDS = [1, 2, 3, 7, 42, 99, 1234, 2026];

describe('Grand Prix, démonstration : réglages', () => {
	it('par défaut : par écuries, 25 élèves, 4 écuries, course normale, issue au hasard', () => {
		expect(RACE_DEMO_DEFAULTS).toEqual({
			format: 'teams',
			riders: 25,
			teamCount: 4,
			length: 'normal',
			outcome: 'random'
		});
	});

	it('par écuries : de 2 à 35 élèves, de 2 à 6 écuries', () => {
		expect(settingsOf({ riders: 80 }).riders).toBe(RACE_DEMO_MAX_RIDERS);
		expect(settingsOf({ riders: 1 }).riders).toBe(2);
		expect(settingsOf({ riders: Number.NaN }).riders).toBe(25);
		expect(settingsOf({ teamCount: 9 }).teamCount).toBe(6);
		expect(settingsOf({ teamCount: 1 }).teamCount).toBe(2);
	});

	it('individuelle : 8 élèves au plus, comme la vraie course', () => {
		expect(settingsOf({ format: 'solo', riders: 25 }).riders).toBe(MAX_SOLO_RIDERS);
		expect(settingsOf({ format: 'solo', riders: 5 }).riders).toBe(5);
		expect(settingsOf({ format: 'solo', riders: 1 }).riders).toBe(2);
	});

	it('durées de la démonstration : 1 min 30, 2 min 30, 4 min', () => {
		expect(RACE_DEMO_SECONDS).toEqual({ short: 90, normal: 150, long: 240 });
	});
});

describe('Grand Prix, démonstration : arrivées dans la salle d’attente', () => {
	it('un élève imaginaire par arrivée, dans l’ordre du temps, avec des noms de course tous différents', () => {
		const joins = planRaceDemoJoins(settingsOf({ riders: 35 }), createRandomSource(3));
		expect(joins).toHaveLength(35);
		expect(joins.map((j) => j.atMs)).toEqual(joins.map((j) => j.atMs).sort((a, b) => a - b));
		expect(new Set(joins.map((j) => j.raceName)).size).toBe(35);
		for (const j of joins) expect(RACE_NAMES as readonly string[]).toContain(j.raceName);
	});

	it('par écuries : chacun rejoint l’écurie la moins remplie (écart d’un cavalier au plus)', () => {
		for (const seed of SEEDS) {
			const counts = [...ridersByTeam(settingsOf({ riders: 25, teamCount: 4 }), seed).values()];
			expect(counts).toHaveLength(4);
			expect(Math.max(...counts) - Math.min(...counts)).toBeLessThanOrEqual(1);
		}
	});

	it('individuelle : un couloir par cavalier, parmi les 8', () => {
		const joins = planRaceDemoJoins(
			settingsOf({ format: 'solo', riders: 6 }),
			createRandomSource(5)
		);
		const lanes = joins.map((j) => j.teamIndex);
		expect(new Set(lanes).size).toBe(6);
		for (const lane of lanes) {
			expect(lane).toBeGreaterThanOrEqual(0);
			expect(lane).toBeLessThan(MAX_SOLO_RIDERS);
		}
	});
});

describe('Grand Prix, démonstration : la course', () => {
	it('le gagnant franchit la ligne au temps de la longueur choisie, et lui seul', () => {
		for (const format of ['teams', 'solo'] as const) {
			for (const length of ['short', 'normal', 'long'] as const) {
				for (const outcome of ['random', 'close', 'rout'] as const) {
					const settings = settingsOf({
						format,
						length,
						outcome,
						riders: format === 'solo' ? 8 : 25
					});
					const { plan, strides, lines } = finalStrides(settings, 11);
					expect(plan.winnerTeam).not.toBeNull();
					const winner = plan.winnerTeam as number;
					expect(strides.get(winner)).toBe(lines.get(winner));
					for (const [team, line] of lines) {
						if (team !== winner) expect(strides.get(team) ?? 0).toBeLessThan(line);
					}
					const last = plan.strides[plan.strides.length - 1];
					expect(last.teamIndex).toBe(winner);
					expect(last.atMs).toBe(RACE_DEMO_SECONDS[length] * 1000);
				}
			}
		}
	});

	it('aucune foulée avant la fin du compte à rebours, foulées dans l’ordre du temps', () => {
		const { plan } = finalStrides(settingsOf({}), 4);
		expect(plan.strides[0].atMs).toBeGreaterThanOrEqual(RACE_DEMO_FIRST_STRIDE_MS);
		const times = plan.strides.map((s) => s.atMs);
		expect(times).toEqual([...times].sort((a, b) => a - b));
	});

	it('arrivée serrée par écuries : le second est à une foulée, la photo-finish dit « d’une encolure »', () => {
		for (const seed of SEEDS) {
			const { plan, strides, lines } = finalStrides(settingsOf({ outcome: 'close' }), seed);
			const winner = plan.winnerTeam as number;
			const standings = [...lines].map(([teamIndex, finishLine]) => ({
				teamIndex,
				finishLine,
				strides: strides.get(teamIndex) ?? 0
			}));
			standings.sort((a, b) => b.strides / b.finishLine - a.strides / a.finishLine);
			expect(standings[0].teamIndex).toBe(winner);
			expect(standings[1].strides).toBe(standings[1].finishLine - 1);
			expect(gapText('teams', standings[0], standings[1])).toBe("d'une encolure");
		}
	});

	it('arrivée serrée en individuelle : la photo-finish dit « d’une encolure » (V335)', () => {
		for (const seed of SEEDS) {
			const { plan, strides, lines } = finalStrides(
				settingsOf({ format: 'solo', riders: 5, outcome: 'close' }),
				seed
			);
			const standings = [...lines].map(([teamIndex, finishLine]) => ({
				teamIndex,
				finishLine,
				strides: strides.get(teamIndex) ?? 0
			}));
			standings.sort((a, b) => b.strides - a.strides);
			expect(standings[0].teamIndex).toBe(plan.winnerTeam);
			expect(gapText('solo', standings[0], standings[1])).toBe("d'une encolure");
		}
	});

	it('une écurie écrase la course : les autres n’ont pas fait les deux tiers de la piste', () => {
		for (const seed of SEEDS) {
			const { plan, strides, lines } = finalStrides(settingsOf({ outcome: 'rout' }), seed);
			for (const [team, line] of lines) {
				if (team === plan.winnerTeam) continue;
				expect((strides.get(team) ?? 0) / line).toBeLessThan(2 / 3);
			}
		}
	});

	it('au hasard : tout le monde avance, personne ne reste dans les stalles', () => {
		for (const seed of SEEDS) {
			const { strides, lines } = finalStrides(settingsOf({ outcome: 'random' }), seed);
			for (const team of lines.keys()) expect(strides.get(team) ?? 0).toBeGreaterThan(0);
		}
	});
});

describe('Grand Prix, démonstration : horloge', () => {
	it('foulées prévues dans ]depuis, jusqu’à]', () => {
		const plan = [
			{ atMs: 100, teamIndex: 0 },
			{ atMs: 200, teamIndex: 1 },
			{ atMs: 300, teamIndex: 0 }
		];
		expect(stridesDue(plan, 0, 200)).toEqual([plan[0], plan[1]]);
		expect(stridesDue(plan, 200, 250)).toEqual([]);
		expect(stridesDue(plan, 250, 1000)).toEqual([plan[2]]);
		expect(stridesDue(plan, 300, 300)).toEqual([]);
	});
});

describe('Grand Prix, démonstration : hasard truqué', () => {
	it('un hasard toujours à 0 (que des erreurs) ne fait pas boucler la course', () => {
		const settings = settingsOf({ format: 'solo', riders: 2 });
		const plan = planRaceDemoStrides(
			settings,
			new Map([
				[0, 1],
				[1, 1]
			]),
			() => 0
		);
		expect(plan.winnerTeam).not.toBeNull();
	});
});
