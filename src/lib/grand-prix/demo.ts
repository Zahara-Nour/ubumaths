/**
 * Grand Prix de Phynances — démonstration sans élèves (`/dev/grand-prix-demo`)
 * ===========================================================================
 *
 * Des élèves imaginaires rejoignent la course (écurie la moins remplie, ou
 * couloir libre, comme la vraie), puis répondent chacun à son rythme : des
 * pauses, et de temps en temps une erreur qui leur coûte le trébuchement. Le
 * tableau ne montre pas les erreurs (le serveur ne les annonce pas) : elles
 * ralentissent seulement le cheval. Fonctions pures, sans horloge ni DOM : la
 * page fait avancer le temps (et l'accélère) ; rien en base, aucun compte
 * d'élève. Phase 0 validée par David le 2026-12-19
 * (docs/wip/grand-prix-demo-progress.md).
 */
import type { RandomSource } from '#lib/utils/random.ts';
// Arrivées étalées sur la salle d'attente : même rythme que la démonstration du Czar
import { planDemoJoins } from '#lib/czar/demo.ts';
import { COUNTDOWN_STEP_MS } from './race-sounds.ts';
import {
	finishLineOf,
	MAX_SOLO_RIDERS,
	MAX_TEAMS,
	MIN_RIDERS,
	MIN_TEAMS,
	RACE_NAMES,
	STRIDES_BY_LENGTH,
	STUMBLE_SECONDS,
	type RaceFormat,
	type RaceLength
} from './rules.ts';

// Types
/** Issue voulue : au rythme des élèves, deux chevaux au coude à coude, ou une écurie loin devant */
export type RaceDemoOutcome = 'random' | 'close' | 'rout';

export interface RaceDemoSettings {
	format: RaceFormat;
	/** Élèves imaginaires attendus dans la salle d'attente */
	riders: number;
	/** Écuries (par écuries seulement) */
	teamCount: number;
	length: RaceLength;
	outcome: RaceDemoOutcome;
}

/** Un élève imaginaire arrive (ms depuis l'ouverture de la salle d'attente) */
export interface RaceDemoJoin {
	atMs: number;
	teamIndex: number;
	raceName: string;
}

/** Une bonne réponse (ms depuis « Donner le départ ») */
export interface RaceDemoStride {
	atMs: number;
	teamIndex: number;
}

export interface RaceDemoPlan {
	/** Toutes les foulées, en ordre croissant ; la dernière est celle du gagnant */
	strides: RaceDemoStride[];
	winnerTeam: number | null;
}

// Constantes
export const RACE_DEMO_MAX_RIDERS = 35;
export const RACE_DEMO_DEFAULTS: RaceDemoSettings = {
	format: 'teams',
	riders: 25,
	teamCount: 4,
	length: 'normal',
	outcome: 'random'
};
/** Le gagnant franchit la ligne au bout de ce temps : la démonstration reste courte */
export const RACE_DEMO_SECONDS: Record<RaceLength, number> = { short: 90, normal: 150, long: 240 };
/** Première foulée possible : après « 3, 2, 1, Partez ! » et la lecture de la question */
export const RACE_DEMO_FIRST_STRIDE_MS = 4 * COUNTDOWN_STEP_MS + 1500;
/** Temps de réflexion moyen d'un élève sur une question, en secondes */
const THINK_SECONDS = 8;
/** Part des réponses fausses : l'élève trébuche, puis repart sur une autre question */
const ERROR_CHANCE = 0.2;
const MAX_ERRORS_IN_A_ROW = 3;
/** Part des questions sur lesquelles l'élève s'arrête un moment */
const PAUSE_CHANCE = 0.1;
/** Arrivée serrée et course au hasard : part de piste des autres chevaux */
const CLOSE_OTHERS = { min: 0.55, max: 0.85 } as const;
/** Une écurie écrase la course : part de piste des autres chevaux */
const ROUT_OTHERS = { min: 0.3, max: 0.6 } as const;
/** Les autres chevaux font leur dernière foulée un peu avant l'arrivée */
const OTHERS_LAST_BEFORE_MS = { min: 300, max: 2500 } as const;

// Functions
function between(min: number, max: number, random: RandomSource): number {
	return min + (max - min) * random();
}

function clampInt(value: number, min: number, max: number, fallback: number): number {
	return Number.isFinite(value) ? Math.min(max, Math.max(min, Math.floor(value))) : fallback;
}

/** Réglages ramenés dans leurs bornes (individuelle : 8 élèves au plus, comme la vraie course) */
export function normalizeRaceDemoSettings(settings: RaceDemoSettings): RaceDemoSettings {
	const maxRiders = settings.format === 'solo' ? MAX_SOLO_RIDERS : RACE_DEMO_MAX_RIDERS;
	return {
		...settings,
		riders: Math.min(
			maxRiders,
			clampInt(settings.riders, MIN_RIDERS, RACE_DEMO_MAX_RIDERS, RACE_DEMO_DEFAULTS.riders)
		),
		teamCount: clampInt(settings.teamCount, MIN_TEAMS, MAX_TEAMS, RACE_DEMO_DEFAULTS.teamCount)
	};
}

/** Couloirs de la course : les écuries, ou les 8 couloirs de l'individuelle */
export function raceDemoLaneCount(settings: RaceDemoSettings): number {
	return settings.format === 'solo' ? MAX_SOLO_RIDERS : settings.teamCount;
}

function shuffled<T>(items: readonly T[], random: RandomSource): T[] {
	const copy = [...items];
	for (let i = copy.length - 1; i > 0; i--) {
		const j = Math.floor(random() * (i + 1));
		[copy[i], copy[j]] = [copy[j], copy[i]];
	}
	return copy;
}

function pickOne<T>(items: readonly T[], random: RandomSource): T {
	return items[Math.min(items.length - 1, Math.floor(random() * items.length))];
}

/**
 * Arrivées des élèves imaginaires, en ordre croissant. Comme la vraie course :
 * par écuries, l'écurie la moins remplie (au hasard à égalité) ; en
 * individuelle, un couloir libre au hasard. Noms de course tous différents.
 */
export function planRaceDemoJoins(
	settings: RaceDemoSettings,
	random: RandomSource
): RaceDemoJoin[] {
	const lanes = raceDemoLaneCount(settings);
	const count = Math.min(settings.riders, settings.format === 'solo' ? lanes : settings.riders);
	const times = planDemoJoins(count, random);
	const names = shuffled(RACE_NAMES, random);
	const filled = Array.from({ length: lanes }, () => 0);
	return times.map((atMs, i) => {
		const fewest = Math.min(...filled);
		const candidates = filled.flatMap((n, lane) =>
			settings.format === 'solo' ? (n === 0 ? [lane] : []) : n === fewest ? [lane] : []
		);
		const teamIndex = pickOne(candidates, random);
		filled[teamIndex] += 1;
		return { atMs, teamIndex, raceName: names[i % names.length] };
	});
}

/**
 * Instants bruts des bonnes réponses d'une écurie (unité : la seconde de
 * réflexion), chaque foulée revenant à un cavalier selon sa vitesse. Une erreur
 * coûte le trébuchement et une question de plus ; une pause, plusieurs questions.
 */
function rawStrideTimes(speeds: readonly number[], total: number, random: RandomSource): number[] {
	const speedSum = speeds.reduce((sum, s) => sum + s, 0);
	const counts = speeds.map(() => 0);
	for (let i = 0; i < total; i++) {
		let pick = random() * speedSum;
		let who = 0;
		while (who < speeds.length - 1 && pick >= speeds[who]) {
			pick -= speeds[who];
			who++;
		}
		counts[who]++;
	}
	const raw: number[] = [];
	counts.forEach((count, who) => {
		let t = 0;
		for (let j = 0; j < count; j++) {
			const think = () => (THINK_SECONDS * between(0.6, 1.4, random)) / speeds[who];
			// Au plus MAX_ERRORS_IN_A_ROW erreurs d'affilée (un hasard truqué ne boucle pas)
			for (let e = 0; e < MAX_ERRORS_IN_A_ROW && random() < ERROR_CHANCE; e++) {
				t += think() + STUMBLE_SECONDS;
			}
			t += random() < PAUSE_CHANCE ? think() * between(3, 5, random) : think();
			raw.push(t);
		}
	});
	return raw.sort((a, b) => a - b);
}

/** Instants bruts étirés sur [première foulée possible, dernière foulée voulue] */
function stretch(raw: readonly number[], lastMs: number): number[] {
	if (raw.length === 0) return [];
	const first = raw[0];
	const spread = raw[raw.length - 1] - first;
	const span = Math.max(0, lastMs - RACE_DEMO_FIRST_STRIDE_MS);
	return raw.map((t, i) =>
		i === raw.length - 1 || spread === 0
			? lastMs
			: Math.round(RACE_DEMO_FIRST_STRIDE_MS + ((t - first) / spread) * span)
	);
}

/**
 * Les bonnes réponses de la course, du départ à l'arrivée du gagnant (au temps
 * de la longueur choisie). Chaque cavalier a sa vitesse ; une écurie avance au
 * rythme de ses cavaliers.
 * - Au hasard : le gagnant est l'écurie la plus rapide, les autres finissent à
 *   la part de piste que leur rythme leur donne.
 * - Arrivée serrée : les deux plus rapides au coude à coude, le second à une
 *   foulée de la ligne.
 * - Une écurie écrase la course : les autres n'ont pas fait les deux tiers.
 */
export function planRaceDemoStrides(
	settings: RaceDemoSettings,
	ridersByTeam: ReadonlyMap<number, number>,
	random: RandomSource
): RaceDemoPlan {
	const perRider = STRIDES_BY_LENGTH[settings.format][settings.length];
	const teams = [...ridersByTeam]
		.filter(([, riders]) => riders > 0)
		.sort(([a], [b]) => a - b)
		.map(([teamIndex, riders]) => {
			const speeds = Array.from({ length: riders }, () => between(0.6, 1.4, random));
			const finishLine = finishLineOf(settings.format, perRider, riders);
			const rate = speeds.reduce((sum, s) => sum + s, 0) / finishLine;
			return { teamIndex, speeds, finishLine, rate };
		});
	if (teams.length === 0) return { strides: [], winnerTeam: null };

	const byRate = [...teams].sort((a, b) => b.rate - a.rate);
	const winner = byRate[0];
	const second = byRate[1];
	const endMs = RACE_DEMO_SECONDS[settings.length] * 1000;

	const strides: RaceDemoStride[] = [];
	for (const team of teams) {
		let share: number;
		if (team === winner) share = 1;
		else if (settings.outcome === 'close' && team === second) share = 1 - 1 / team.finishLine;
		else if (settings.outcome === 'close')
			share = between(CLOSE_OTHERS.min, CLOSE_OTHERS.max, random);
		else if (settings.outcome === 'rout') share = between(ROUT_OTHERS.min, ROUT_OTHERS.max, random);
		else share = Math.max(CLOSE_OTHERS.min, team.rate / winner.rate);
		const total =
			team === winner
				? team.finishLine
				: Math.max(1, Math.min(team.finishLine - 1, Math.round(share * team.finishLine)));
		const lastMs =
			team === winner
				? endMs
				: endMs - Math.round(between(OTHERS_LAST_BEFORE_MS.min, OTHERS_LAST_BEFORE_MS.max, random));
		for (const atMs of stretch(rawStrideTimes(team.speeds, total, random), lastMs)) {
			strides.push({ atMs, teamIndex: team.teamIndex });
		}
	}
	// À égalité de temps, le gagnant passe en dernier : sa foulée finit la course
	strides.sort(
		(a, b) =>
			a.atMs - b.atMs ||
			Number(a.teamIndex === winner.teamIndex) - Number(b.teamIndex === winner.teamIndex)
	);
	return { strides, winnerTeam: winner.teamIndex };
}

/** Foulées prévues dans ]depuis, jusqu'à] (plan en ordre croissant) */
export function stridesDue(
	plan: readonly RaceDemoStride[],
	fromMs: number,
	toMs: number
): RaceDemoStride[] {
	if (toMs <= fromMs) return [];
	const due: RaceDemoStride[] = [];
	for (const stride of plan) {
		if (stride.atMs > toMs) break;
		if (stride.atMs > fromMs) due.push(stride);
	}
	return due;
}
