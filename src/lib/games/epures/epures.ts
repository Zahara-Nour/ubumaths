/**
 * Les Épures d'Achras — la campagne et le verdict d'une épure
 * ===========================================================
 *
 * Jeu de récréation (chantier `epures-achras`, étape 4, phase 0 validée par David le
 * 2026-12-23). Une épure = une figure à compléter à budget de gestes, à la règle et au compas.
 * Les 20 épures sont tirées des modèles publiés par le serveur
 * (`#lib/server/games/epures-modeles.ts`) ; ce module, partagé par la page et le serveur,
 * les juge avec le juge du bloc.
 *
 * Verdict : `gagnee` (juste, dans le budget), `trop_longue` (juste, trop de gestes : pas de
 * gidouille, mais la réponse compte juste et l'épure suivante s'ouvre), `fausse`.
 *
 * @module games/epures
 */

// Inscrit le calcul des positions dont le juge a besoin (effet de bord voulu)
import '#lib/questions/construction/positions-setup.ts';
import {
	CONSTRUCTION_ANSWER_LIMITS,
	parseConstructionAnswer
} from '#lib/questions/construction/answer.ts';
import { countGestures } from '#lib/questions/construction/epure.ts';
import { judgeConstruction } from '#lib/questions/construction/judge.ts';
import {
	constructionExpected,
	constructionPositions,
	constructionShapes
} from '#lib/questions/construction/positions.ts';
import { readConstructionHeader } from '#lib/ubumark/parser/construction-parser.ts';
import type { CapitalPairs } from '#lib/mathAST/parser/types.ts';
import type { VerdictEpure } from './campagne.ts';

// ============================================================================
// TYPES
// ============================================================================

/** Une épure prête à jouer, de la campagne ou du jour */
export interface FigureEpure {
	/** Texte de l'énoncé, sans la figure */
	enonce: string;
	/** Texte du bloc ```figure-a-completer, entre les clôtures */
	source: string;
	/** Nombre de gestes visé */
	budget: number;
	/** Sens de `AB` dans l'énoncé (longueur ou produit), celui du modèle */
	capitalPairs?: CapitalPairs;
}

/** Une épure de la campagne */
export interface Epure extends FigureEpure {
	numero: number;
}

/**
 * Ce qui désigne l'épure jouée : son numéro dans la campagne, ou la date de l'épure du jour et
 * l'empreinte de sa figure (un modèle publié en journée change l'épure du jour)
 */
export type PartieEpure = { numero: number } | { date: string; empreinte: string };

export interface JugementEpure {
	verdict: VerdictEpure;
	gestes: number;
	/** Ce que lit l'élève ; null si l'épure est gagnée */
	message: string | null;
}

// ============================================================================
// CONSTANTES
// ============================================================================

/** Le plus long trait écrit (un report, six nombres en pleine précision) */
const TRAIT_LE_PLUS_LONG = 150;

const MESSAGE_FAUSSE = 'Ce n’est pas la construction demandée.';

// ============================================================================
// FONCTIONS
// ============================================================================

/** Gestes déjà tracés : les traits encore là, pas les points (0 si la réponse est illisible) */
export function gestesTraces(reponse: string): number {
	return countGestures(parseConstructionAnswer(reponse) ?? []);
}

/**
 * La figure refuse les traits au-delà des plafonds de la réponse, sans le dire : la page
 * prévient dès qu'un trait de plus pourrait être refusé.
 */
export function figurePleine(reponse: string): boolean {
	return (
		(parseConstructionAnswer(reponse)?.length ?? 0) >= CONSTRUCTION_ANSWER_LIMITS.objects ||
		reponse.length > CONSTRUCTION_ANSWER_LIMITS.chars - TRAIT_LE_PLUS_LONG
	);
}

/** Juge une construction ; null si elle est vide ou illisible (rien à juger) */
export function jugerEpure(
	{ source, budget }: Pick<FigureEpure, 'source' | 'budget'>,
	reponse: string
): JugementEpure | null {
	const objets = parseConstructionAnswer(reponse);
	if (objets === null || objets.length === 0) return null;
	const gestes = countGestures(objets);
	const { status, feedback } = judgeConstruction(
		readConstructionHeader(source).spec.checks,
		constructionPositions(source),
		reponse,
		constructionShapes(source),
		constructionExpected(source),
		source
	);
	if (status !== 'correct') {
		return { verdict: 'fausse', gestes, message: feedback ?? MESSAGE_FAUSSE };
	}
	if (gestes > budget) {
		return {
			verdict: 'trop_longue',
			gestes,
			message: `Juste, mais en ${gestes} gestes : on peut en ${budget}.`
		};
	}
	return { verdict: 'gagnee', gestes, message: null };
}
