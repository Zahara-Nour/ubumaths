/**
 * Bataille contre le Czar — ambiance sonore : ce qui sonne, et quand
 * ==================================================================
 *
 * Fonctions pures, sans Web Audio (le lecteur est `czar-audio.ts`). Le son ne
 * vient que du tableau projeté ; les appareils des élèves restent muets. Phase 0
 * validée par David le 2026-12-19 (docs/archive/czar-son-progress.md) : modèle du
 * Grand Prix, enregistrements CC0, même réglage « Son » que le Grand Prix.
 *
 * Toute une classe frappe le Czar plusieurs fois par seconde : un son par coup
 * serait une bouillie. D'où les intervalles minimaux entre deux coups, et entre
 * deux boucliers qui arrivent.
 */
import { isFurious, isLastBreath, URGENT_FROM_SECONDS } from './display.ts';
import type { CzarResult, CzarStatus } from './rules.ts';

// Types
export type CzarSound =
	| 'clink'
	| 'drum'
	| 'horn'
	| 'hit'
	| 'star'
	| 'thunder'
	| 'growl'
	| 'roll'
	| 'tick'
	| 'fall'
	| 'roar'
	| 'fanfare'
	| 'laugh';

/** Un son à jouer, après un délai */
export interface CzarSoundCue {
	sound: CzarSound;
	delayMs: number;
}

/** Fond sonore : rien, vent et tambours lents, ou l'orage (furieux) */
export type CzarAmbience = 'off' | 'calm' | 'furious';

export interface CzarSoundDirector {
	/** Un bouclier arrive dans la salle d'attente */
	joined(nowMs: number): CzarSoundCue[];
	/** Départ : tambours du 3, 2, 1, cor sur « En garde ! » */
	start(): CzarSoundCue[];
	/** Un coup juste (étoile ou « −1 ») */
	hit(star: boolean, nowMs: number): CzarSoundCue[];
	/** PV passés de `before` à `after` : seuils furieux et dernière poignée franchis */
	threshold(before: number, after: number, maxHp: number): CzarSoundCue[];
	/** Secondes restantes au sablier, relues souvent : tic-tac à la fin */
	clock(secondsLeft: number): CzarSoundCue[];
	/** Fin de la bataille, une fois */
	finish(result: CzarResult): CzarSoundCue[];
}

// Constantes
/** Rythme du compte à rebours affiché (3, 2, 1, « En garde ! ») */
export const COUNTDOWN_STEP_MS = 900;
/** Au plus un « tchink » par intervalle */
export const CLINK_GAP_MS = 400;
/** Au plus un coup par intervalle */
export const HIT_GAP_MS = 300;
/** Le tic-tac commence à cette seconde du sablier */
export const TICK_FROM_SECONDS = URGENT_FROM_SECONDS;
const GROWL_DELAY_MS = 350;
/** Roulement après le tonnerre, si les deux seuils tombent ensemble */
const ROLL_AFTER_THUNDER_MS = 1800;

// Functions
export function createCzarSoundDirector(): CzarSoundDirector {
	let lastClink = Number.NEGATIVE_INFINITY;
	let lastHit = Number.NEGATIVE_INFINITY;
	let lastTick: number | null = null;
	let finished = false;

	return {
		joined(nowMs) {
			if (nowMs - lastClink < CLINK_GAP_MS) return [];
			lastClink = nowMs;
			return [{ sound: 'clink', delayMs: 0 }];
		},
		start: () => [
			{ sound: 'drum', delayMs: 0 },
			{ sound: 'drum', delayMs: COUNTDOWN_STEP_MS },
			{ sound: 'drum', delayMs: 2 * COUNTDOWN_STEP_MS },
			{ sound: 'horn', delayMs: 3 * COUNTDOWN_STEP_MS }
		],
		hit(star, nowMs) {
			if (nowMs - lastHit < HIT_GAP_MS) return [];
			lastHit = nowMs;
			return [{ sound: star ? 'star' : 'hit', delayMs: 0 }];
		},
		threshold(before, after, maxHp) {
			// Coup fatal : la fin sonne
			if (after <= 0) return [];
			const cues: CzarSoundCue[] = [];
			const turnsFurious = !isFurious(before, maxHp) && isFurious(after, maxHp);
			if (turnsFurious) {
				cues.push({ sound: 'thunder', delayMs: 0 }, { sound: 'growl', delayMs: GROWL_DELAY_MS });
			}
			if (!isLastBreath(before, maxHp) && isLastBreath(after, maxHp)) {
				cues.push({ sound: 'roll', delayMs: turnsFurious ? ROLL_AFTER_THUNDER_MS : 0 });
			}
			return cues;
		},
		clock(secondsLeft) {
			const second = Math.ceil(secondsLeft);
			if (second < 1 || second > TICK_FROM_SECONDS || second === lastTick) return [];
			lastTick = second;
			return [{ sound: 'tick', delayMs: 0 }];
		},
		finish(result) {
			if (finished) return [];
			finished = true;
			return result === 'victory'
				? [
						{ sound: 'fall', delayMs: 0 },
						{ sound: 'roar', delayMs: 400 },
						{ sound: 'fanfare', delayMs: 900 }
					]
				: [{ sound: 'laugh', delayMs: 0 }];
		}
	};
}

/** Fond sonore selon l'état du tableau ; silence pendant le compte à rebours */
export function ambienceOf(
	status: CzarStatus,
	hp: number | null,
	maxHp: number | null,
	countdown: string | null
): CzarAmbience {
	if (status !== 'running' || countdown !== null) return 'off';
	return isFurious(hp, maxHp) ? 'furious' : 'calm';
}
