/**
 * Grand Prix de Phynances — la foule des tribunes : qui réagit, et comment
 * =========================================================================
 *
 * Fonctions pures, sans DOM (le dessin est `RaceCrowd.svelte`). Comme le son,
 * la foule n'existe qu'au tableau projeté. Phase 0 validée par David le
 * 2026-12-18 (docs/wip/grand-prix-foule-progress.md) :
 *
 * - en écuries, une tribune par écurie : seule celle du cheval concerné réagit ;
 * - en solo, un couloir est un élève : une foule mêlée, qui fête la course et
 *   jamais un cavalier contre un autre ;
 * - aucune réaction aux mauvaises réponses.
 *
 * `beat` change chaque fois qu'une tribune doit rejouer son animation : le
 * composant s'en sert de clé.
 */

import { laneLetter } from './display.ts';
import type { RaceFormat } from './rules.ts';

// Types
export type CrowdLayout = 'stands' | 'mixed';

/**
 * - calm : ondule doucement ; lean : se penche au départ ; hop : sautille ;
 * - ola : la vague passe ; olaUp : la vague passe, puis la tribune rebondit ;
 * - olaLoop : la vague tourne en boucle ; stand : debout, bras en l'air ;
 * - party : fait la fête ; clap : applaudit.
 */
export type StandMood =
	'calm' | 'lean' | 'hop' | 'ola' | 'olaUp' | 'olaLoop' | 'stand' | 'party' | 'clap';

export interface Stand {
	/** Écurie de la tribune ; null : la foule mêlée du solo */
	teamIndex: number | null;
	mood: StandMood;
	beat: number;
}

export interface CrowdBubble {
	text: string;
	/** Tribune au-dessus de laquelle elle s'affiche ; null : au milieu */
	teamIndex: number | null;
	beat: number;
}

export interface CrowdScene {
	layout: CrowdLayout;
	stands: Stand[];
	bubble: CrowdBubble | null;
	confetti: boolean;
	/** Tribune sous les confettis ; null : tout le stade */
	confettiTeam: number | null;
	flashes: boolean;
}

export interface CrowdDirector {
	scene(): CrowdScene;
	/** Compte à rebours */
	start(): CrowdScene;
	/** Un cheval avance */
	stride(teamIndex: number, nowMs: number): CrowdScene;
	/** Un cheval prend la tête */
	lead(teamIndex: number, nowMs: number): CrowdScene;
	/** Un cheval entre dans la dernière ligne droite */
	lastStraight(teamIndex: number): CrowdScene;
	/** Arrivée ; sans gagnant (course arrêtée), la foule se rassoit */
	finish(winnerTeam: number | null): CrowdScene;
}

// Constantes
/** Une même tribune sautille au plus une fois par intervalle */
export const STAND_HOP_GAP_MS = 600;
/** Au plus une ola par intervalle (elle dure près de 2 s) */
export const OLA_GAP_MS = 2500;
/** Durée d'une ola sur tout le stade : une foulée ne la coupe pas */
export const OLA_BUSY_MS = 2500;
/** Ola puis rebonds de la tribune du meneur */
export const OLA_UP_BUSY_MS = 4500;
/** Humeurs qui durent : une foulée ne les interrompt pas */
const SUSTAINED: ReadonlySet<StandMood> = new Set(['olaLoop', 'stand']);

// Functions
/** Pseudo-hasard stable (position des spectateurs, confettis) : rien ne bouge d'une image à l'autre */
export function crowdNoise(i: number): number {
	const x = Math.sin(i * 12.9898) * 43758.5453;
	return x - Math.floor(x);
}

export function layoutOf(format: RaceFormat): CrowdLayout {
	return format === 'teams' ? 'stands' : 'mixed';
}

export function createCrowdDirector(
	format: RaceFormat,
	teamIndexes: readonly number[]
): CrowdDirector {
	const layout = layoutOf(format);
	const stands: Stand[] =
		layout === 'stands'
			? [...teamIndexes]
					.sort((a, b) => a - b)
					.map((teamIndex) => ({ teamIndex, mood: 'calm' as StandMood, beat: 0 }))
			: [{ teamIndex: null, mood: 'calm', beat: 0 }];
	const lastHop = new Map<number | null, number>();
	/** Tribune occupée par une ola jusqu'à cet instant */
	const busyUntil = new Map<number | null, number>();
	let lastOla = Number.NEGATIVE_INFINITY;
	let finalStretch = false;
	let finished = false;
	let bubbleBeat = 0;
	let current: CrowdScene = snapshot(null, false, null, false);

	function snapshot(
		bubble: CrowdBubble | null,
		confetti: boolean,
		confettiTeam: number | null,
		flashes: boolean
	): CrowdScene {
		return {
			layout,
			stands: stands.map((s) => ({ ...s })),
			bubble,
			confetti,
			confettiTeam,
			flashes
		};
	}

	function set(stand: Stand, mood: StandMood) {
		stand.mood = mood;
		stand.beat += 1;
	}

	function standFor(teamIndex: number): Stand | undefined {
		return layout === 'stands' ? stands.find((s) => s.teamIndex === teamIndex) : stands[0];
	}

	function bubble(text: string, teamIndex: number): CrowdBubble {
		bubbleBeat += 1;
		return { text, teamIndex: layout === 'stands' ? teamIndex : null, beat: bubbleBeat };
	}

	function known(teamIndex: number): boolean {
		return teamIndexes.includes(teamIndex);
	}

	return {
		scene: () => current,
		start() {
			if (finished) return current;
			for (const stand of stands) set(stand, 'lean');
			current = snapshot(null, false, null, false);
			return current;
		},
		stride(teamIndex, nowMs) {
			const stand = standFor(teamIndex);
			if (finished || !known(teamIndex) || !stand || SUSTAINED.has(stand.mood)) return current;
			const key = stand.teamIndex;
			if (nowMs < (busyUntil.get(key) ?? Number.NEGATIVE_INFINITY)) return current;
			if (nowMs - (lastHop.get(key) ?? Number.NEGATIVE_INFINITY) < STAND_HOP_GAP_MS) {
				return current;
			}
			lastHop.set(key, nowMs);
			set(stand, 'hop');
			current = snapshot(current.bubble, false, null, false);
			return current;
		},
		lead(teamIndex, nowMs) {
			const stand = standFor(teamIndex);
			if (finished || !known(teamIndex) || !stand) return current;
			const text = `Vas-y ${laneLetter(teamIndex)} !`;
			if (finalStretch) {
				// La boucle tourne déjà : le nouveau meneur se lève, sans relancer d'ola
				if (layout === 'stands' && stand.mood !== 'stand') set(stand, 'stand');
			} else if (nowMs - lastOla >= OLA_GAP_MS) {
				lastOla = nowMs;
				for (const s of stands) {
					const up = layout === 'stands' && s === stand;
					set(s, up ? 'olaUp' : 'ola');
					busyUntil.set(s.teamIndex, nowMs + (up ? OLA_UP_BUSY_MS : OLA_BUSY_MS));
				}
			} else if (layout === 'stands') {
				set(stand, 'olaUp');
				busyUntil.set(stand.teamIndex, nowMs + OLA_UP_BUSY_MS);
			}
			current = snapshot(bubble(text, teamIndex), false, null, false);
			return current;
		},
		lastStraight(teamIndex) {
			const stand = standFor(teamIndex);
			if (finished || !known(teamIndex) || !stand) return current;
			finalStretch = true;
			for (const s of stands) {
				if (layout === 'stands' && s === stand) {
					if (s.mood !== 'stand') set(s, 'stand');
				} else if (s.mood !== 'stand' && s.mood !== 'olaLoop') {
					set(s, 'olaLoop');
				}
			}
			current = snapshot(
				bubble(`Allez ${laneLetter(teamIndex)}, allez !`, teamIndex),
				false,
				null,
				false
			);
			return current;
		},
		finish(winnerTeam) {
			if (finished) return current;
			finished = true;
			if (winnerTeam === null || !known(winnerTeam)) {
				for (const s of stands) set(s, 'calm');
				current = snapshot(null, false, null, false);
				return current;
			}
			for (const s of stands) {
				set(s, layout === 'mixed' || s.teamIndex === winnerTeam ? 'party' : 'clap');
			}
			const text = layout === 'stands' ? 'On a gagné !' : `Bravo ${laneLetter(winnerTeam)} !`;
			current = snapshot(
				bubble(text, winnerTeam),
				true,
				layout === 'stands' ? winnerTeam : null,
				true
			);
			return current;
		}
	};
}
