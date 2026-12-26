/**
 * Réponse d'une grille à rayer (bloc ```rayer, `rayer: oui`)
 * ==========================================================
 *
 * Réponse de l'élève : ses cases rayées, `ligne,colonne` séparées d'une espace, dans l'ordre de
 * lecture (`1,2 3,1`) ; '' : rien de rayé. Réponse attendue (`expectedAnswer` de la case) : les
 * nombres, les totaux et la solution, en JSON :
 *
 *   `{"echelle":1,"valeurs":[[-3,7,5],…],"lignes":[6,…],"colonnes":[…],"rayees":"1,2 3,1"}`
 *
 * Le juge suit les totaux, pas la solution : juste si chaque ligne et chaque colonne, sans ses
 * cases rayées, donne son total. La grille tirée n'a qu'une solution, c'est donc la sienne.
 *
 * @module ubumark/utils/rayer-answer
 */

import { ecrireValeur } from './rayer-moteur';
import type { Case, RayerSpec } from '../types/rayer';

// ============================================================================
// TYPES
// ============================================================================

export interface RayerAttendu {
	echelle: 1 | 10;
	valeurs: number[][];
	/** Totaux des lignes, puis des colonnes, en unités de l'échelle */
	lignes: number[];
	colonnes: number[];
	/** La solution, dans l'ordre de lecture */
	rayees: Case[];
}

export interface VerdictRayer {
	juste: boolean;
	/** Pourquoi c'est faux, pour l'élève ; absent pour une grille sans rien de rayé */
	message?: string;
	/** Lignes fausses (0 = en haut) et colonnes fausses (0 = à gauche), pour les marquer */
	lignesFausses: number[];
	colonnesFausses: number[];
}

// ============================================================================
// CONSTANTES
// ============================================================================

const CASE = /^(\d+),(\d+)$/;

const ORDINAUX = ['1re', '2e', '3e', '4e', '5e', '6e'];

// ============================================================================
// CASES RAYÉES EN TEXTE
// ============================================================================

const cle = (c: Case) => `${c.ligne},${c.col}`;

/** Cases rayées en texte, dans l'ordre de lecture, sans doublon : `1,2 3,1` */
export function ecrireRayees(cases: readonly Case[]): string {
	const triees = [...cases].sort((a, b) => a.ligne - b.ligne || a.col - b.col);
	return [...new Set(triees.map(cle))].join(' ');
}

/** Lit des cases écrites par `ecrireRayees` ; null si le texte est illisible */
export function lireRayees(texte: string): Case[] | null {
	const cases: Case[] = [];
	for (const mot of texte.trim().split(/\s+/).filter(Boolean)) {
		const m = CASE.exec(mot);
		if (!m) return null;
		cases.push({ ligne: Number(m[1]), col: Number(m[2]) });
	}
	return cases;
}

/** La solution d'une grille tirée, en cases */
export function casesRayees(rayees: readonly (readonly boolean[])[]): Case[] {
	return rayees.flatMap((ligne, l) =>
		ligne.flatMap((r, c) => (r ? [{ ligne: l + 1, col: c + 1 }] : []))
	);
}

// ============================================================================
// RÉPONSE ATTENDUE
// ============================================================================

/** Réponse attendue d'une grille à rayer : les nombres, les totaux et la solution */
export function expectedRayerAnswer(spec: RayerSpec): string {
	return JSON.stringify({
		echelle: spec.nombres.echelle,
		valeurs: spec.valeurs,
		lignes: spec.totauxLignes,
		colonnes: spec.totauxColonnes,
		rayees: ecrireRayees(casesRayees(spec.rayees))
	});
}

const estEntier = (v: unknown): v is number => typeof v === 'number' && Number.isInteger(v);
const estListe = (v: unknown, n: number): v is number[] =>
	Array.isArray(v) && v.length === n && v.every(estEntier);

/** Lit une réponse attendue ; null si elle n'a pas la forme écrite par `expectedRayerAnswer` */
export function readExpectedRayerAnswer(expected: string): RayerAttendu | null {
	let lu: unknown;
	try {
		lu = JSON.parse(expected);
	} catch {
		return null;
	}
	if (typeof lu !== 'object' || lu === null) return null;
	const o = lu as Record<string, unknown>;
	if (o.echelle !== 1 && o.echelle !== 10) return null;
	if (!Array.isArray(o.valeurs) || o.valeurs.length === 0) return null;
	const colonnes = Array.isArray(o.valeurs[0]) ? o.valeurs[0].length : 0;
	if (colonnes === 0 || !o.valeurs.every((l) => estListe(l, colonnes))) return null;
	const valeurs = o.valeurs as number[][];
	if (!estListe(o.lignes, valeurs.length) || !estListe(o.colonnes, colonnes)) return null;
	if (typeof o.rayees !== 'string') return null;
	const rayees = lireRayees(o.rayees);
	if (rayees === null) return null;
	return { echelle: o.echelle, valeurs, lignes: o.lignes, colonnes: o.colonnes, rayees };
}

/** Réponse juste à donner en exemple : la solution */
export function rayerSolutionAnswer(attendu: RayerAttendu): string {
	return ecrireRayees(attendu.rayees);
}

// ============================================================================
// JUGE
// ============================================================================

function message(lignes: number[], colonnes: number[]): string {
	const noms = [
		...lignes.map((l) => `la ${ORDINAUX[l]} ligne`),
		...colonnes.map((c) => `la ${ORDINAUX[c]} colonne`)
	];
	const sujet =
		noms.length === 1 ? noms[0] : `${noms.slice(0, -1).join(', ')} et ${noms[noms.length - 1]}`;
	const fin = noms.length === 1 ? 'ne donne pas son total.' : 'ne donnent pas leur total.';
	return `${sujet.charAt(0).toUpperCase()}${sujet.slice(1)} ${fin}`;
}

/** Verdict des cases rayées par l'élève ; une réponse attendue illisible n'est jamais juste. */
export function rayerAnswerVerdict(userAnswer: string, expected: string): VerdictRayer {
	const rien = { lignesFausses: [], colonnesFausses: [] };
	const attendu = readExpectedRayerAnswer(expected);
	if (attendu === null) return { juste: false, ...rien };
	const cases = lireRayees(userAnswer);
	if (cases === null || cases.length === 0) return { juste: false, ...rien };
	const nLignes = attendu.valeurs.length;
	const nColonnes = attendu.colonnes.length;
	const dehors = cases.some(
		(c) => c.ligne < 1 || c.ligne > nLignes || c.col < 1 || c.col > nColonnes
	);
	if (dehors) return { juste: false, ...rien };

	const rayee = new Set(cases.map(cle));
	const gardee = (l: number, c: number) => !rayee.has(cle({ ligne: l + 1, col: c + 1 }));
	const lignesFausses = attendu.valeurs
		.map((ligne, l) => ligne.reduce((s, v, c) => s + (gardee(l, c) ? v : 0), 0))
		.flatMap((somme, l) => (somme === attendu.lignes[l] ? [] : [l]));
	const colonnesFausses = attendu.colonnes.flatMap((total, c) =>
		attendu.valeurs.reduce((s, ligne, l) => s + (gardee(l, c) ? ligne[c] : 0), 0) === total
			? []
			: [c]
	);
	if (lignesFausses.length === 0 && colonnesFausses.length === 0) {
		return { juste: true, ...rien };
	}
	return {
		juste: false,
		message: message(lignesFausses, colonnesFausses),
		lignesFausses,
		colonnesFausses
	};
}

export function isRayerAnswerCorrect(userAnswer: string, expected: string): boolean {
	return rayerAnswerVerdict(userAnswer, expected).juste;
}

// ============================================================================
// CORRIGÉ
// ============================================================================

/**
 * Le calcul d'une ligne (0 = en haut) avec ses nombres gardés : `−3 + 5 + 4 = 6`, les
 * négatifs entre parenthèses après le premier terme ; `0` pour une ligne toute rayée
 */
export function calculDeLigne(attendu: RayerAttendu, ligne: number): string {
	const rayee = new Set(attendu.rayees.map(cle));
	const gardes = attendu.valeurs[ligne].filter(
		(_, c) => !rayee.has(cle({ ligne: ligne + 1, col: c + 1 }))
	);
	const ecrire = (v: number) => ecrireValeur(v, attendu.echelle);
	const termes = gardes.map((v, i) => (i > 0 && v < 0 ? `(${ecrire(v)})` : ecrire(v)));
	const total = ecrire(attendu.lignes[ligne]);
	return termes.length === 0 ? `0 = ${total}` : `${termes.join(' + ')} = ${total}`;
}
