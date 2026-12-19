/**
 * Jeux de classe (Grand Prix, Bataille contre le Czar) — règles communes
 * =====================================================================
 *
 * Le prof lance la partie, ses élèves la rejoignent par un code affiché au
 * tableau (ADR 0051, ADR 0056). Module partagé par le client et le serveur.
 */

/** Code affiché au tableau : 4 signes sans ambiguïté (ni I, O, 0, 1) */
export const JOIN_CODE_ALPHABET = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
export const JOIN_CODE_LENGTH = 4;
export const JOIN_CODE_PATTERN = /^[A-HJ-NP-Z2-9]{4}$/;
