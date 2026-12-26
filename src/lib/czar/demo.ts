/**
 * Bataille contre le Czar — démonstration sans élèves (`/dev/czar-demo`)
 * =====================================================================
 *
 * Des élèves imaginaires rejoignent puis frappent le Czar, chacun à son rythme,
 * avec des pauses. Fonctions pures, sans horloge ni DOM : la page fait avancer
 * le temps (et l'accélère) ; rien en base, aucun compte d'élève. Phase 0 validée
 * par David le 2026-12-19 (docs/archive/czar-demo-progress.md).
 */
import type { RandomSource } from '#lib/utils/random.ts';
import { HITS_BY_LENGTH, type CzarLength } from './rules.ts';
import { COUNTDOWN_STEP_MS } from './czar-sounds.ts';

// Types
/** Issue voulue : le Czar tombe, ou le sablier se vide avant */
export type CzarDemoOutcome = 'victory' | 'defeat';

export const CZAR_DEMO_MINUTES = [1, 2, 5] as const;
export type CzarDemoMinutes = (typeof CZAR_DEMO_MINUTES)[number];

export interface CzarDemoSettings {
	/** Élèves imaginaires attendus dans la salle d'attente */
	fighters: number;
	length: CzarLength;
	minutes: CzarDemoMinutes;
	outcome: CzarDemoOutcome;
}

// Constantes
export const CZAR_DEMO_MIN_FIGHTERS = 1;
export const CZAR_DEMO_MAX_FIGHTERS = 35;
export const CZAR_DEMO_DEFAULTS: CzarDemoSettings = {
	fighters: 25,
	length: 'normal',
	minutes: 2,
	outcome: 'victory'
};
/** Tous les élèves imaginaires ont rejoint au bout de ce temps */
export const DEMO_JOIN_SPAN_MS = 6000;
/** Premier coup possible : après « 3, 2, 1, En garde ! » et la lecture de la question */
export const DEMO_FIRST_HIT_MS = 4 * COUNTDOWN_STEP_MS + 1500;
/** Victoire : le Czar tombe entre ces parts du sablier */
const VICTORY_AT = { min: 0.68, max: 0.85 } as const;
/** Sablier vide : part des PV qui reste au Czar */
const DEFEAT_LEFT = { min: 0.04, max: 0.15 } as const;
/** Sablier vide : le dernier coup tombe un peu avant la fin */
const DEFEAT_LAST_HIT_BEFORE_END_MS = 1500;
/** Un élève sur ce nombre de questions s'arrête un moment (question difficile) */
const PAUSE_CHANCE = 0.15;

// Functions
/** PV du Czar : élèves présents au départ × longueur (comme la vraie bataille) */
export function demoMaxHp(fighters: number, length: CzarLength): number {
	return Math.max(0, fighters) * HITS_BY_LENGTH[length];
}

/** Réglages ramenés dans leurs bornes (élèves entre 1 et 35, sablier proposé) */
export function normalizeDemoSettings(settings: CzarDemoSettings): CzarDemoSettings {
	const fighters = Number.isFinite(settings.fighters)
		? Math.min(
				CZAR_DEMO_MAX_FIGHTERS,
				Math.max(CZAR_DEMO_MIN_FIGHTERS, Math.floor(settings.fighters))
			)
		: CZAR_DEMO_DEFAULTS.fighters;
	const minutes = (CZAR_DEMO_MINUTES as readonly number[]).includes(settings.minutes)
		? settings.minutes
		: CZAR_DEMO_DEFAULTS.minutes;
	return { ...settings, fighters, minutes };
}

function between(min: number, max: number, random: RandomSource): number {
	return min + (max - min) * random();
}

/** Instants d'arrivée (ms depuis l'ouverture), un par élève, en ordre croissant */
export function planDemoJoins(fighters: number, random: RandomSource): number[] {
	const count = Math.max(0, Math.floor(fighters));
	// Arrivées irrégulières : des écarts au hasard, ramenés sur la durée d'attente
	const steps = Array.from({ length: count }, () => between(0.3, 1.7, random));
	const total = steps.reduce((sum, step) => sum + step, 0);
	let elapsed = 0;
	return steps.map((step) => {
		elapsed += step;
		return Math.max(1, Math.round((elapsed / total) * DEMO_JOIN_SPAN_MS));
	});
}

/**
 * Instants des coups justes (ms depuis « Lancer la bataille »), en ordre croissant.
 * Victoire : autant de coups que de PV, le dernier entre 68 et 85 % du sablier.
 * Sablier vide : il reste 4 à 15 % des PV (au moins 1), le dernier coup juste
 * avant la fin. Chaque élève a sa vitesse et ses pauses ; l'ensemble est ensuite
 * étiré sur la bataille.
 */
export function planDemoHits(
	settings: CzarDemoSettings,
	presentFighters: number,
	random: RandomSource
): number[] {
	const fighters = Math.max(1, Math.floor(presentFighters));
	const durationMs = settings.minutes * 60_000;
	const maxHp = demoMaxHp(fighters, settings.length);
	const victory = settings.outcome === 'victory';
	const total = victory
		? maxHp
		: Math.max(
				0,
				maxHp - Math.max(1, Math.round(maxHp * between(DEFEAT_LEFT.min, DEFEAT_LEFT.max, random)))
			);
	if (total === 0) return [];
	const lastMs = victory
		? durationMs * between(VICTORY_AT.min, VICTORY_AT.max, random)
		: durationMs - DEFEAT_LAST_HIT_BEFORE_END_MS;

	// Qui frappe : chaque coup revient à un élève, selon sa vitesse
	const speeds = Array.from({ length: fighters }, () => between(0.5, 1.5, random));
	const speedSum = speeds.reduce((sum, s) => sum + s, 0);
	const counts = speeds.map(() => 0);
	for (let i = 0; i < total; i++) {
		let pick = random() * speedSum;
		let who = 0;
		while (who < fighters - 1 && pick >= speeds[who]) {
			pick -= speeds[who];
			who++;
		}
		counts[who]++;
	}

	// Quand : le temps de réflexion de chaque élève, avec de temps en temps une pause
	const raw: number[] = [];
	counts.forEach((count, who) => {
		let t = 0;
		for (let j = 0; j < count; j++) {
			const think = between(0.6, 1.4, random) / speeds[who];
			t += random() < PAUSE_CHANCE ? think * between(3, 5, random) : think;
			raw.push(t);
		}
	});
	raw.sort((a, b) => a - b);

	// Étirées sur la bataille : du premier coup possible au dernier coup voulu
	const first = raw[0];
	const spread = raw[raw.length - 1] - first;
	const span = Math.max(0, lastMs - DEMO_FIRST_HIT_MS);
	return raw.map((t) =>
		spread === 0 ? lastMs : Math.round(DEMO_FIRST_HIT_MS + ((t - first) / spread) * span)
	);
}

/** Coups prévus dans ]depuis, jusqu'à] (plan en ordre croissant) */
export function hitsDue(plan: readonly number[], fromMs: number, toMs: number): number {
	if (toMs <= fromMs) return 0;
	let count = 0;
	for (const t of plan) {
		if (t > toMs) break;
		if (t > fromMs) count++;
	}
	return count;
}
