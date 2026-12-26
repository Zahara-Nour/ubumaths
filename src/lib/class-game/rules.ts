/**
 * Jeux de classe (Grand Prix, Bataille contre le Czar) — règles communes
 * =====================================================================
 *
 * Le prof lance la partie, ses élèves la rejoignent par un code affiché au
 * tableau (ADR 0051, ADR 0056). Module partagé par le client et le serveur.
 */

import type { BuildKind } from '#lib/questions/types.ts';

/**
 * Blocs de défi : des jeux de plusieurs minutes (modèles publiés : 1 à 5 min), trop longs
 * pour le rythme d'une partie ; le tirage écarte les questions qui en ont une case (chantier
 * `comptes-mere-ubu`, étape 1, liste validée par David le 2026-12-19). Un nouveau défi s'y
 * ajoute ; un bloc qui peut être court (`yohaku`, `echiquier`) n'y entre pas.
 */
export const CHALLENGE_KINDS: ReadonlySet<BuildKind> = new Set<BuildKind>([
	'rayer',
	'traverser',
	'labyrinthe',
	'tortue',
	'motif',
	'robot'
]);

/** Code affiché au tableau : 4 signes sans ambiguïté (ni I, O, 0, 1) */
export const JOIN_CODE_ALPHABET = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
export const JOIN_CODE_LENGTH = 4;
export const JOIN_CODE_PATTERN = /^[A-HJ-NP-Z2-9]{4}$/;
