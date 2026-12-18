/**
 * Grand Prix de Phynances — ambiance sonore : ce qui sonne, et quand
 * ===================================================================
 *
 * Fonctions pures, sans Web Audio (le lecteur est `race-audio.ts`). Le son ne
 * vient que du tableau projeté (écran du prof) ; les appareils des élèves
 * restent muets. Phase 0 validée par David le 2026-12-18
 * (docs/wip/grand-prix-son-progress.md) : enregistrements CC0, son actif par
 * défaut, fond de foule pendant la course.
 *
 * Par écuries, 30 élèves font avancer les chevaux plusieurs fois par seconde :
 * un son par foulée serait une bouillie. D'où les intervalles minimaux entre
 * deux sabots, et entre deux hourras.
 */

// Types
export type RaceSound = 'beep' | 'start' | 'hooves' | 'cheer' | 'roar' | 'fanfare';

/** Un son à jouer, après un délai (compte à rebours) */
export interface SoundCue {
	sound: RaceSound;
	delayMs: number;
}

export interface SoundDirector {
	/** Départ : bips du compte à rebours, trompette sur « Partez ! » */
	start(): SoundCue[];
	/** Un cheval avance */
	stride(nowMs: number): SoundCue[];
	/** Prise de tête ou dernière ligne droite */
	highlight(nowMs: number): SoundCue[];
	/** Arrivée ; sans gagnant (course arrêtée), silence */
	finish(winnerTeam: number | null): SoundCue[];
}

type PreferenceStorage = Pick<Storage, 'getItem' | 'setItem'>;

// Constantes
/** Rythme du compte à rebours affiché (3, 2, 1, « Partez ! ») */
export const COUNTDOWN_STEP_MS = 900;
/** Au plus un bruit de sabots par intervalle */
export const HOOVES_GAP_MS = 350;
/** Au plus un hourra par intervalle */
export const CHEER_GAP_MS = 2500;
const PREFERENCE_KEY = 'grand-prix-son';

// Functions
export function createSoundDirector(): SoundDirector {
	let lastHooves = Number.NEGATIVE_INFINITY;
	let lastCheer = Number.NEGATIVE_INFINITY;

	return {
		start: () => [
			{ sound: 'beep', delayMs: 0 },
			{ sound: 'beep', delayMs: COUNTDOWN_STEP_MS },
			{ sound: 'beep', delayMs: 2 * COUNTDOWN_STEP_MS },
			{ sound: 'start', delayMs: 3 * COUNTDOWN_STEP_MS }
		],
		stride(nowMs) {
			if (nowMs - lastHooves < HOOVES_GAP_MS) return [];
			lastHooves = nowMs;
			return [{ sound: 'hooves', delayMs: 0 }];
		},
		highlight(nowMs) {
			if (nowMs - lastCheer < CHEER_GAP_MS) return [];
			lastCheer = nowMs;
			return [{ sound: 'cheer', delayMs: 0 }];
		},
		finish: (winnerTeam) =>
			winnerTeam === null
				? []
				: [
						{ sound: 'roar', delayMs: 0 },
						{ sound: 'fanfare', delayMs: 0 }
					]
	};
}

/**
 * Le stockage du navigateur, ou null s'il est refusé : lire `localStorage`
 * lève une `SecurityError` (cookies bloqués, certains modes privés)
 */
export function browserStorage(): PreferenceStorage | null {
	try {
		return typeof localStorage === 'undefined' ? null : localStorage;
	} catch {
		return null;
	}
}

/** Son actif par défaut ; un stockage refusé ne casse rien */
export function readSoundEnabled(storage: PreferenceStorage | null): boolean {
	try {
		return storage?.getItem(PREFERENCE_KEY) !== 'off';
	} catch {
		return true;
	}
}

export function writeSoundEnabled(storage: PreferenceStorage | null, enabled: boolean): void {
	try {
		storage?.setItem(PREFERENCE_KEY, enabled ? 'on' : 'off');
	} catch {
		// Stockage refusé : le réglage vaut pour cette page seulement
	}
}
