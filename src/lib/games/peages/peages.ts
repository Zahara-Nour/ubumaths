/**
 * Les Péages d'Empoche-les-Bains — les grilles du jeu de récréation
 * =================================================================
 *
 * Chantier `peages`, PR 3 (journal `docs/wip/peages-progress.md`). Une grille du bloc
 * ```traverser (moteur `#lib/ubumark/utils/traverser-moteur.ts`) : l'élève trace le chemin qui
 * mène son nombre à la valeur demandée.
 *
 * Module partagé par la page (navigateur) et la route `POST /api/games/peages` (serveur) : une
 * partie se décrit par sa campagne et un nombre (numéro, graine, date) ; la grille en est
 * TIRÉE, à l'identique des deux côtés. Le serveur ne croit donc pas le navigateur : il retire
 * la grille et rejuge le chemin avant de verser une gidouille.
 *
 * - Deux campagnes à graines fixes (les mêmes grilles pour tous) : les Péages (relatifs, 5e et
 *   4e) et les Écluses de Turingrad (distances, 2de) ; puis la grille libre de chacune.
 * - Les deux premières grilles d'une campagne sont d'apprentissage : le nombre s'affiche, elles
 *   ne comptent ni comme réponse ni pour les gidouilles.
 * - Péage et Écluse du jour : tirés de la date de Paris, les mêmes pour tous.
 *
 * @module games/peages/peages
 */

import type { Case, GrilleTraverser, ReglagesTraverser } from '#lib/ubumark/types/traverser.ts';
import { GRAINE_MAX, GRAINE_MIN, graineDuJour } from '#lib/games/comptes/comptes.ts';
import { ecrireChemin } from '#lib/ubumark/utils/labyrinthe-answer.ts';
import {
	expectedTraverserAnswer,
	traverserAnswerVerdict,
	type VerdictTraverser
} from '#lib/ubumark/utils/traverser-answer.ts';
import { tirerTraverser } from '#lib/ubumark/utils/traverser-moteur.ts';

// ============================================================================
// TYPES
// ============================================================================

export type Campagne = 'peages' | 'ecluses';

/** Une partie : une grille de campagne, la grille libre, ou celle du jour */
export type Partie =
	| { kind: 'grille'; campagne: Campagne; numero: number }
	| { kind: 'libre'; campagne: Campagne; graine: number }
	| { kind: 'jour'; campagne: Campagne; date: string };

/** Sorte de grille : celle d'un modèle de question (`peages-modele.ts`) */
export type SortePeages =
	| 'sommes-petite'
	| 'sommes-grande'
	| 'produits-petite'
	| 'produits-grande'
	| 'distances-petite'
	| 'distances-grande';

interface Format {
	sorte: SortePeages;
	colonnes: number;
	lignes: number;
	/** Valeur pour le bonus de la semaine (gidouilles) ; 0 : grille d'apprentissage */
	valeur: number;
}

/** Une grille prête à jouer, avec sa sorte */
export interface GrillePeages extends GrilleTraverser {
	sorte: SortePeages;
}

// ============================================================================
// CONSTANTES
// ============================================================================

export const CAMPAGNES: readonly Campagne[] = ['peages', 'ecluses'];

/** Les réglages des modèles de même sorte (`docs/wip/questions/lot-traverser.py`) */
const REGLAGES: Record<SortePeages, Pick<ReglagesTraverser, 'operations' | 'controles'>> = {
	'sommes-petite': { operations: ['+', '-'], controles: [] },
	'sommes-grande': { operations: ['+', '-'], controles: ['comparaison'] },
	'produits-petite': { operations: ['+', '-', '×'], controles: [] },
	'produits-grande': { operations: ['+', '-', '×'], controles: ['comparaison'] },
	'distances-petite': { operations: ['+', '-', '×'], controles: ['distance'] },
	'distances-grande': { operations: ['+', '-', '×', 'carré'], controles: ['distance'] }
};

/** `[sorte, colonnes, lignes, valeur, graine]` : graines choisies en regardant chaque grille */
type LigneCampagne = readonly [SortePeages, number, number, number, number];

const GRILLES: Record<Campagne, readonly LigneCampagne[]> = {
	peages: [
		['sommes-petite', 3, 3, 0, 9195],
		['sommes-petite', 3, 3, 0, 9243],
		['sommes-petite', 4, 3, 1, 9335],
		['sommes-grande', 4, 3, 2, 9444],
		['sommes-grande', 4, 3, 2, 9559],
		['sommes-grande', 4, 4, 2, 9645],
		['produits-petite', 3, 3, 3, 9768],
		['produits-petite', 4, 3, 3, 9836],
		['produits-petite', 4, 3, 3, 9911],
		['produits-grande', 4, 3, 4, 10087],
		['produits-grande', 4, 4, 4, 10126],
		['produits-grande', 4, 4, 4, 10262]
	],
	ecluses: [
		['distances-petite', 3, 3, 0, 10332],
		['distances-petite', 3, 3, 0, 10488],
		['distances-petite', 3, 3, 4, 10568],
		['distances-petite', 4, 3, 4, 10689],
		['distances-petite', 4, 3, 4, 10726],
		['distances-grande', 4, 3, 6, 10874],
		['distances-grande', 4, 3, 6, 10906],
		['distances-grande', 4, 4, 6, 11010],
		['distances-grande', 4, 4, 6, 11127]
	]
};

export const NOMBRE_GRILLES: Record<Campagne, number> = {
	peages: GRILLES.peages.length,
	ecluses: GRILLES.ecluses.length
};

/** Grilles d'apprentissage au début de chaque campagne */
const NOMBRE_APPRENTISSAGE = 2;

const LIBRE: Record<Campagne, Format> = {
	peages: { sorte: 'produits-grande', colonnes: 4, lignes: 4, valeur: 4 },
	ecluses: { sorte: 'distances-grande', colonnes: 4, lignes: 4, valeur: 6 }
};

const JOUR: Record<Campagne, Format> = {
	peages: { sorte: 'produits-grande', colonnes: 4, lignes: 3, valeur: 4 },
	ecluses: { sorte: 'distances-grande', colonnes: 4, lignes: 3, valeur: 4 }
};

// ============================================================================
// FONCTIONS
// ============================================================================

function formatDe(partie: Partie): (Format & { graine: number }) | null {
	if (partie.kind === 'grille') {
		const ligne = GRILLES[partie.campagne][partie.numero - 1];
		if (ligne === undefined) return null;
		const [sorte, colonnes, lignes, valeur, graine] = ligne;
		return { sorte, colonnes, lignes, valeur, graine };
	}
	if (partie.kind === 'libre') {
		const { graine } = partie;
		if (!Number.isInteger(graine) || graine < GRAINE_MIN || graine > GRAINE_MAX) return null;
		return { ...LIBRE[partie.campagne], graine };
	}
	const graine = graineDuJour(partie.date);
	return graine === null ? null : { ...JOUR[partie.campagne], graine };
}

/**
 * La grille d'une partie, la même dans le navigateur et sur le serveur ; null pour une
 * partie inconnue (numéro hors campagne, graine hors bornes, date impossible).
 */
export function grilleDe(partie: Partie): GrillePeages | null {
	const format = formatDe(partie);
	if (format === null) return null;
	const { sorte, colonnes, lignes, graine } = format;
	const grille = tirerTraverser({ ...REGLAGES[sorte], colonnes, lignes, detour: false }, graine);
	return grille === null ? null : { ...grille, sorte };
}

/** Grille d'apprentissage : le nombre s'affiche, rien n'est compté ni gagné */
export function estApprentissage(partie: Partie): boolean {
	return partie.kind === 'grille' && partie.numero <= NOMBRE_APPRENTISSAGE;
}

/** Valeur d'une partie réussie pour le bonus de la semaine (gidouilles) ; 0 si inconnue */
export function valeurDe(partie: Partie): number {
	return formatDe(partie)?.valeur ?? 0;
}

/** Le verdict du juge du bloc ```traverser sur un chemin (message et case où il casse) */
export function jugerPeages(grille: GrilleTraverser, chemin: readonly Case[]): VerdictTraverser {
	return traverserAnswerVerdict(ecrireChemin(chemin), expectedTraverserAnswer(grille));
}
