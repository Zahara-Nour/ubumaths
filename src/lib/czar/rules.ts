/**
 * Bataille contre le Czar — règles communes au serveur et aux écrans
 * ==================================================================
 *
 * ADR 0056 (septième forme de série). Toute la classe affronte le Czar Alexis,
 * projeté au tableau : chaque bonne réponse lui retire 1 PV, une erreur ne lui
 * en rend aucun. PV = élèves inscrits au départ × longueur ; la classe gagne si
 * le Czar tombe à 0 avant la fin du sablier.
 */

// Types
export type CzarLength = 'short' | 'normal' | 'long';
export type CzarStatus = 'lobby' | 'running' | 'finished';
export type CzarResult = 'victory' | 'defeat';

/**
 * Annonces du serveur sur le canal privé `czar:<id>` : des nombres, jamais un
 * identifiant ni un nom d'élève (ADR 0056, point 8). Une erreur n'est jamais
 * annoncée (phase 0 de la PR 3, Q2). La fin au sablier vide est annoncée par la
 * relecture qui la constate (`stopped: false`, défaite) : chaque écran compte
 * aussi le temps et relit la bataille à `endsAt` + 2 s, sans attendre l'annonce.
 */
export interface CzarEvents {
	fighter_joined: { fighterCount: number };
	started: { maxHp: number; endsAt: string };
	/** Un coup juste : les PV qui restent */
	hit: { hp: number };
	finished: { result: CzarResult; hp: number; stopped: boolean };
	abandoned: Record<string, never>;
	/** Une question signalée : le nombre de signalements de la bataille, sans rang ni nom */
	flagged: { flagCount: number };
}
export type CzarEventName = keyof CzarEvents;

// Constantes
/** Bonnes réponses par élève, en moyenne, pour faire tomber le Czar (ADR 0056, point 3) */
export const HITS_BY_LENGTH: Record<CzarLength, number> = { short: 3, normal: 5, long: 8 };
/** Sabliers proposés au lancement, en minutes (ADR 0056, point 5) */
export const CZAR_DURATIONS_MINUTES = [5, 8, 12] as const;
export type CzarDurationMinutes = (typeof CZAR_DURATIONS_MINUTES)[number];
/** Attente après une erreur, correction affichée (ADR 0056, point 4) */
export const CZAR_WAIT_SECONDS = 3;
/** Questions tirées : autant qu'au Grand Prix ; les tours bouclent au-delà */
export const MIN_CZAR_QUESTIONS = 120;
/** Borne de la base (`czar_battles.question_count`) */
export const MAX_CZAR_QUESTIONS = 500;
/** Tolérance après le sablier : une réponse arrivée jusque-là compte (Q3, PR 2) */
export const CZAR_GRACE_SECONDS = 2;

export { JOIN_CODE_ALPHABET, JOIN_CODE_LENGTH, JOIN_CODE_PATTERN } from '#lib/class-game/rules.ts';

// Functions
/** Canal privé d'une bataille */
export function czarTopic(battleId: string): string {
	return `czar:${battleId}`;
}
