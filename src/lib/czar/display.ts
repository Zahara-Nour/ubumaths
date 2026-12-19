/**
 * Bataille contre le Czar — ce que les écrans calculent (sans DOM)
 * ================================================================
 *
 * Phase 0 de la PR 4 (docs/wip/boss-progress.md) : sablier, barre de vie,
 * Czar furieux sous 25 % de PV, phrases du Czar, messages d'erreur, lien vers
 * l'autre jeu ouvert dans la classe. Jamais un nom ni un rang d'élève.
 */

import type { CzarResult, CzarStatus } from './rules.ts';

// Types
/** Humeur du Czar dessiné : calme, furieux (< 25 % PV), vaincu, fier (sablier vide) */
export type CzarMood = 'calm' | 'furious' | 'beaten' | 'proud';

/** Qui lit le message : l'élève (tutoiement) ou le prof (infinitif) */
export type CzarVoice = 'eleve' | 'prof';

/** Partie ouverte dans la classe, rendue par un lancement refusé (409) */
export interface OpenClassGame {
	kind: 'czar' | 'grand_prix';
	id: string;
}

// Constantes
/** Sous cette part de PV, le Czar est furieux (ADR 0056, point 7) */
export const FURIOUS_BELOW = 0.25;
/** Dernières secondes du sablier : il pulse, et le tic-tac sonne */
export const URGENT_FROM_SECONDS = 15;
/** Sous cette part, le Czar dit qu'il n'a presque plus de PV */
const LAST_BREATH_BELOW = 0.08;

/** Phrases du Czar au tableau (Compendium : « Par Saint Georges ! », « Galopinski ») */
export const CZAR_LINES = {
	lobby: 'Le Czar Alexis attend ses adversaires, sablier en main.',
	start: 'Par Saint Georges ! En garde, Galopinski !',
	hits: [
		'Le Czar vacille !',
		'Joli coup !',
		'Encore un !',
		'Le manteau impérial a pris un coup.',
		'Le Czar fronce les sourcils.'
	],
	furious: 'Le Czar est furieux ! Tenez bon, il faiblit.',
	lastBreath: 'Plus qu’une poignée de points de vie !',
	victory: 'Par Saint Georges ! Vous m’avez vaincu, Galopinski. Je reviendrai.',
	defeat: 'Par Saint Georges ! Revenez quand vous serez prêts, Galopinski !'
} as const;

const SIGNED_OUT: Record<CzarVoice, string> = {
	eleve: 'Tu as été déconnecté : reconnecte-toi, puis rouvre la bataille.',
	prof: 'Session expirée : se reconnecter, puis rouvrir la bataille.'
};
const UNAVAILABLE: Record<CzarVoice, string> = {
	eleve: 'La bataille est indisponible, réessaie dans un instant.',
	prof: 'La bataille est indisponible, réessayer dans un instant'
};

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

/** Ordre des statuts : une relecture ne fait jamais reculer l'écran */
export const CZAR_STATUS_RANK: Record<CzarStatus, number> = { lobby: 0, running: 1, finished: 2 };

// Functions
/** « 4:05 » ; jamais négatif */
export function clockLabel(seconds: number): string {
	const s = Math.max(0, Math.ceil(seconds));
	return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;
}

/** Secondes restantes au sablier, d'après l'heure de fin du serveur */
export function secondsLeft(endsAt: string | null, now: number): number {
	if (!endsAt) return 0;
	return Math.max(0, (Date.parse(endsAt) - now) / 1000);
}

/** Part de PV restante, entre 0 et 1 (1 tant que les PV ne sont pas fixés) */
export function hpFraction(hp: number | null, maxHp: number | null): number {
	if (hp === null || maxHp === null || maxHp <= 0) return 1;
	return Math.min(1, Math.max(0, hp / maxHp));
}

/** Furieux : il reste des PV, mais moins de 25 % */
export function isFurious(hp: number | null, maxHp: number | null): boolean {
	if (hp === null || hp <= 0) return false;
	return hpFraction(hp, maxHp) < FURIOUS_BELOW;
}

/** Dernière poignée : il reste des PV, mais moins de 8 % */
export function isLastBreath(hp: number | null, maxHp: number | null): boolean {
	if (hp === null || hp <= 0) return false;
	return hpFraction(hp, maxHp) < LAST_BREATH_BELOW;
}

/** Humeur à dessiner selon l'état de la bataille */
export function moodOf(
	status: CzarStatus,
	result: CzarResult | null,
	hp: number | null,
	maxHp: number | null
): CzarMood {
	if (status === 'finished') return result === 'victory' ? 'beaten' : 'proud';
	return isFurious(hp, maxHp) ? 'furious' : 'calm';
}

/**
 * Phrase du Czar après un coup : furieux au passage sous 25 %, « dernière poignée »
 * tout près de la fin, sinon une phrase de coup de temps en temps (`roll` dans [0, 1[).
 * `null` : la phrase en place reste.
 */
export function lineAfterHit(
	before: number,
	after: number,
	maxHp: number,
	roll: number
): string | null {
	if (after <= 0) return null;
	if (!isFurious(before, maxHp) && isFurious(after, maxHp)) return CZAR_LINES.furious;
	if (roll >= 0.15) return null;
	if (isLastBreath(after, maxHp)) return CZAR_LINES.lastBreath;
	const hits = CZAR_LINES.hits;
	return hits[Math.floor((roll / 0.15) * hits.length) % hits.length];
}

/** PV du Czar si tous les élèves de la classe rejoignent (fenêtre de lancement) */
export function plannedHp(studentCount: number, hitsPerStudent: number): number {
	return Math.max(0, studentCount) * hitsPerStudent;
}

/** « 1 Galopin prêt », « 12 Galopins prêts » */
export function fightersLabel(count: number): string {
	return count > 1 ? `${count} Galopins prêts` : `${count} Galopin prêt`;
}

/**
 * Message d'une requête refusée par une API de la bataille : le corps `{ error }`
 * du serveur prime ; un 401 dit « déconnecté » (pas « indisponible »).
 */
export function czarFailureMessage(status: number, body: unknown, voice: CzarVoice): string {
	if (status === 401) return SIGNED_OUT[voice];
	if (body && typeof body === 'object' && 'error' in body && typeof body.error === 'string') {
		return body.error;
	}
	return UNAVAILABLE[voice];
}

/** Partie ouverte dans la classe, lue dans le corps d'un 409 de lancement ; sinon `null` */
export function openGameOf(body: unknown): OpenClassGame | null {
	if (!body || typeof body !== 'object' || !('openGame' in body)) return null;
	const game: unknown = body.openGame;
	if (!game || typeof game !== 'object' || !('kind' in game) || !('id' in game)) return null;
	if (game.kind !== 'czar' && game.kind !== 'grand_prix') return null;
	if (typeof game.id !== 'string' || !UUID.test(game.id)) return null;
	return { kind: game.kind, id: game.id };
}

/** Tableau projeté de la partie ouverte */
export function openGameHref(game: OpenClassGame): string {
	return game.kind === 'czar'
		? `/dashboard/teacher/czar/${game.id}`
		: `/dashboard/teacher/grand-prix/${game.id}`;
}

/** Libellé du lien vers la partie ouverte */
export function openGameLabel(game: OpenClassGame): string {
	return game.kind === 'czar' ? 'Aller à la bataille' : 'Aller au Grand Prix';
}

/** Un coup juste au tableau : un « −1 » ou une étoile qui jaillit (position en % de la scène) */
export interface Boom {
	id: number;
	x: number;
	y: number;
	star: boolean;
}
