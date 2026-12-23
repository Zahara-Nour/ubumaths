/**
 * Les Comptes de Mère Ubu — les grilles du jeu de récréation
 * ===========================================================
 *
 * Chantier `comptes-mere-ubu`, étape 3 (journal `docs/archive/wip/comptes-mere-ubu-progress.md`).
 * Une grille du bloc ```rayer (moteur `#lib/ubumark/utils/rayer-moteur.ts`) : l'élève raye
 * les nombres en trop jusqu'à ce que chaque ligne et chaque colonne donne son total.
 *
 * Module partagé par la page (navigateur) et la route `POST /api/games/comptes` (serveur) :
 * une partie se décrit par sa sorte et un nombre (registre, graine, date) ; la grille en est
 * TIRÉE, à l'identique des deux côtés. Le serveur ne croit donc pas le navigateur : il retire la
 * grille et rejuge les cases rayées avant de verser une gidouille.
 *
 * - Campagne : 15 registres à graine fixe (les mêmes pour tous), puis le registre libre (une
 *   graine neuve à chaque partie).
 * - Compte du jour : une grille tirée de la date de Paris, la même pour tous.
 *
 * @module games/comptes/comptes
 */

import type { Case, GrilleRayer, Nombres, NombresKind } from '#lib/ubumark/types/rayer.ts';
import { tirerGrille } from '#lib/ubumark/utils/rayer-moteur.ts';
import {
	casesRayees,
	ecrireRayees,
	rayerAnswerVerdict,
	type VerdictRayer
} from '#lib/ubumark/utils/rayer-answer.ts';

// ============================================================================
// TYPES
// ============================================================================

/** Une partie : un registre de la campagne, le registre libre, ou le Compte du jour */
export type Partie =
	| { kind: 'registre'; numero: number }
	| { kind: 'libre'; graine: number }
	| { kind: 'jour'; date: string };

interface Format {
	colonnes: number;
	lignes: number;
	nombres: Nombres;
}

interface Registre extends Format {
	numero: number;
	graine: number;
	/** Valeur de la partie pour le bonus de la semaine (gidouilles) */
	valeur: number;
}

/** Une grille prête à jouer : sa forme, ses nombres, ses totaux, sa solution */
export interface GrilleComptes extends GrilleRayer {
	echelle: 1 | 10;
	/** Sorte des nombres de la grille */
	sorte: NombresKind;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const ENTIERS_1_9: Nombres = { kind: 'entiers', min: 1, max: 9, echelle: 1 };
const ENTIERS_1_20: Nombres = { kind: 'entiers', min: 1, max: 20, echelle: 1 };
const DECIMAUX: Nombres = { kind: 'decimaux', min: 1, max: 99, echelle: 10 };
const RELATIFS: Nombres = { kind: 'relatifs', min: -9, max: 9, echelle: 1 };

/** Les paliers de la campagne : trois registres chacun, du plus simple au plus dur */
const PALIERS: ReadonlyArray<Format & { valeur: number }> = [
	{ colonnes: 3, lignes: 3, nombres: ENTIERS_1_9, valeur: 1 },
	{ colonnes: 4, lignes: 4, nombres: ENTIERS_1_9, valeur: 2 },
	{ colonnes: 5, lignes: 5, nombres: ENTIERS_1_20, valeur: 4 },
	{ colonnes: 4, lignes: 4, nombres: DECIMAUX, valeur: 5 },
	{ colonnes: 5, lignes: 5, nombres: RELATIFS, valeur: 6 }
];

const REGISTRES_PAR_PALIER = 3;

/** Graine du registre n : fixe, la même pour tous les joueurs */
const GRAINE_REGISTRE_0 = 7300;

/** Les 15 registres de la campagne */
export const REGISTRES: readonly Registre[] = PALIERS.flatMap((palier, p) =>
	Array.from({ length: REGISTRES_PAR_PALIER }, (_, i) => {
		const numero = p * REGISTRES_PAR_PALIER + i + 1;
		return { ...palier, numero, graine: GRAINE_REGISTRE_0 + numero };
	})
);

export const NOMBRE_REGISTRES = REGISTRES.length;

const LIBRE: Format & { valeur: number } = {
	colonnes: 5,
	lignes: 5,
	nombres: RELATIFS,
	valeur: 6
};

const JOUR: Format & { valeur: number } = {
	colonnes: 5,
	lignes: 5,
	nombres: ENTIERS_1_9,
	valeur: 4
};

/** Bornes d'une graine du registre libre (entier positif sur 31 bits) */
export const GRAINE_MIN = 1;
export const GRAINE_MAX = 2_147_483_647;

/** Graines essayées, l'une après l'autre, si une graine ne donne aucune grille */
const ESSAIS_GRAINES = 20;
const PAS_GRAINE = 7919;

const DATE_ISO = /^\d{4}-\d{2}-\d{2}$/;

// ============================================================================
// FONCTIONS
// ============================================================================

function formatDe(partie: Partie): (Format & { valeur: number; graine: number }) | null {
	if (partie.kind === 'registre') {
		const registre = REGISTRES.find((r) => r.numero === partie.numero);
		return registre ?? null;
	}
	if (partie.kind === 'libre') {
		const { graine } = partie;
		if (!Number.isInteger(graine) || graine < GRAINE_MIN || graine > GRAINE_MAX) return null;
		return { ...LIBRE, graine };
	}
	const graine = graineDuJour(partie.date);
	return graine === null ? null : { ...JOUR, graine };
}

/**
 * La graine d'une date `AAAA-MM-JJ` (20261219 pour le 19 décembre 2026) ; null si la
 * date n'existe pas.
 */
export function graineDuJour(date: string): number | null {
	if (!DATE_ISO.test(date)) return null;
	const lue = new Date(`${date}T00:00:00Z`);
	if (Number.isNaN(lue.getTime()) || lue.toISOString().slice(0, 10) !== date) return null;
	return Number(date.replaceAll('-', ''));
}

/**
 * La date du jour à Paris, `AAAA-MM-JJ` : le Compte du jour change à minuit, heure de Paris.
 * La gidouille du jour, elle, se compte dans le fuseau de l'école (`credit_daily_game_reward`) :
 * pour une école hors de l'heure de Paris, les deux jours peuvent différer autour de minuit.
 */
export function dateDuJour(maintenant: Date = new Date()): string {
	// fr-CA écrit les dates en AAAA-MM-JJ
	return new Intl.DateTimeFormat('fr-CA', {
		timeZone: 'Europe/Paris',
		year: 'numeric',
		month: '2-digit',
		day: '2-digit'
	}).format(maintenant);
}

/** La veille d'une date `AAAA-MM-JJ` */
export function veilleDe(date: string): string {
	const jour = new Date(`${date}T00:00:00Z`);
	jour.setUTCDate(jour.getUTCDate() - 1);
	return jour.toISOString().slice(0, 10);
}

/**
 * La grille d'une partie, la même dans le navigateur et sur le serveur ; null pour une
 * partie inconnue (registre hors campagne, graine hors bornes, date impossible).
 */
export function grilleDe(partie: Partie): GrilleComptes | null {
	const format = formatDe(partie);
	if (format === null) return null;
	for (let essai = 0; essai < ESSAIS_GRAINES; essai++) {
		const graine = (format.graine + essai * PAS_GRAINE) % GRAINE_MAX;
		const grille = tirerGrille(format.colonnes, format.lignes, format.nombres, graine);
		if (grille !== null) {
			return { ...grille, echelle: format.nombres.echelle, sorte: format.nombres.kind };
		}
	}
	return null;
}

/** Valeur d'une partie réussie pour le bonus de la semaine (gidouilles) ; 0 si inconnue */
export function valeurDe(partie: Partie): number {
	return formatDe(partie)?.valeur ?? 0;
}

/** Une graine neuve pour le registre libre */
export function nouvelleGraine(random: () => number = Math.random): number {
	return GRAINE_MIN + Math.floor(random() * (GRAINE_MAX - GRAINE_MIN));
}

/** Le verdict du juge du bloc ```rayer sur les cases rayées (message compris) */
export function jugerComptes(grille: GrilleComptes, rayees: readonly Case[]): VerdictRayer {
	const attendu = JSON.stringify({
		echelle: grille.echelle,
		valeurs: grille.valeurs,
		lignes: grille.totauxLignes,
		colonnes: grille.totauxColonnes,
		rayees: ecrireRayees(casesRayees(grille.rayees))
	});
	return rayerAnswerVerdict(ecrireRayees(rayees), attendu);
}
