/**
 * Bornes d'une série, sans le tirage des questions : lues par la page du test AVANT que le moteur
 * de maths soit chargé (chantier `automaths-test-lcp`). Aucun import ici.
 */

/** Plus grande graine tirée (entier 32 bits positif, borne du schéma de sauvegarde) */
export const MAX_QUESTION_SEED = 2 ** 31 - 1;

/** Durée d'une question quand la série n'en donne pas (panier : 20 s) */
export const DEFAULT_QUESTION_DELAY_SECONDS = 20;
