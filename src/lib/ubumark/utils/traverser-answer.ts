/**
 * Réponse d'une grille à traverser (bloc ```traverser, `traverser: oui`)
 * ======================================================================
 *
 * Réponse de l'élève : son chemin, `ligne,colonne` séparées d'une espace (`1,1 2,1 2,2`), écrit
 * et lu comme celui du labyrinthe. Réponse attendue (`expectedAnswer` de la case) : la grille et
 * la solution, en JSON :
 *
 *   `{"colonnes":3,"depart":5,"cible":16,"cases":["+4","-2",…],"chemin":"1,1 2,1 …"}`
 *
 * Le juge refait le calcul du chemin de l'élève, sans le comparer à la solution : il dit où le
 * chemin casse, et accepterait un autre chemin juste.
 *
 * @module ubumark/utils/traverser-answer
 */

import { ecrireChemin, lireChemin } from './labyrinthe-answer';
import { codeCase, lireCodeCase, rangDeCase, suivre, type PasDeCalcul } from './traverser-moteur';
import type { CaseTraverser, GrilleTraverser } from '../types/traverser';

// ============================================================================
// TYPES
// ============================================================================

export interface VerdictTraverser {
	juste: boolean;
	/** Pourquoi c'est faux, pour l'élève ; absent pour une réponse vide ou illisible */
	message?: string;
	/** Rang, dans le chemin de l'élève, de la case où ça casse */
	rang?: number;
}

// ============================================================================
// CONSTANTES
// ============================================================================

export const TRAVERSER_ENTREE = 'Ton chemin ne part pas de la case en haut à gauche.';
export const TRAVERSER_SAUT = 'Ton chemin saute d’une case à une case qui n’est pas sa voisine.';
export const TRAVERSER_DEUX_FOIS = 'Ton chemin passe deux fois par la même case.';
export const TRAVERSER_SORTIE = 'Ton chemin n’arrive pas à la sortie.';

// ============================================================================
// ÉCRITURE
// ============================================================================

/** Un nombre écrit pour l'élève : `−3` */
export const ecrireNombre = (n: number): string => (n < 0 ? `−${-n}` : `${n}`);

/** Une case en deux morceaux : « passe si » puis la condition ; une opération n'a que `texte` */
export function morceauxCase(c: CaseTraverser): { avant: string; texte: string } {
	switch (c.kind) {
		case 'ajouter':
			return { avant: '', texte: c.n < 0 ? `− ${-c.n}` : `+ ${c.n}` };
		case 'multiplier':
			return { avant: '', texte: `× ${c.n < 0 ? `(${ecrireNombre(c.n)})` : c.n}` };
		case 'carre':
			return { avant: '', texte: 'au carré' };
		case 'comparer':
			return { avant: 'passe si', texte: `${c.signe} ${ecrireNombre(c.n)}` };
		case 'distance': {
			const dedans = c.centre === 0 ? 'x' : c.centre > 0 ? `x − ${c.centre}` : `x + ${-c.centre}`;
			return { avant: 'passe si', texte: `|${dedans}| < ${c.rayon}` };
		}
		case 'multiple':
			return { avant: 'passe si', texte: c.n === 2 ? 'pair' : `multiple de ${c.n}` };
	}
}

/** Une case écrite pour l'élève : « + 4 », « × (−3) », « passe si > 3 » */
export function ecrireCase(c: CaseTraverser): string {
	const { avant, texte } = morceauxCase(c);
	return avant === '' ? texte : `${avant} ${texte}`;
}

// ============================================================================
// RÉPONSE ATTENDUE
// ============================================================================

/** Réponse attendue d'une grille à traverser : la grille et le bon chemin */
export function expectedTraverserAnswer(g: GrilleTraverser): string {
	return JSON.stringify({
		colonnes: g.colonnes,
		depart: g.depart,
		cible: g.cible,
		cases: g.cases.map(codeCase),
		chemin: ecrireChemin(g.chemin)
	});
}

const estEntier = (v: unknown): v is number => typeof v === 'number' && Number.isInteger(v);

/** Lit une réponse attendue ; null si elle n'a pas la forme écrite par `expectedTraverserAnswer` */
export function readExpectedTraverserAnswer(expected: string): GrilleTraverser | null {
	let lu: unknown;
	try {
		lu = JSON.parse(expected);
	} catch {
		return null;
	}
	if (typeof lu !== 'object' || lu === null) return null;
	const o = lu as Record<string, unknown>;
	if (!estEntier(o.colonnes) || o.colonnes < 1) return null;
	if (!estEntier(o.depart) || !estEntier(o.cible)) return null;
	if (!Array.isArray(o.cases) || o.cases.length === 0) return null;
	const lignes = o.cases.length / o.colonnes;
	if (!Number.isInteger(lignes)) return null;
	const cases: CaseTraverser[] = [];
	for (const code of o.cases) {
		const c = typeof code === 'string' ? lireCodeCase(code) : null;
		if (c === null) return null;
		cases.push(c);
	}
	if (typeof o.chemin !== 'string') return null;
	const chemin = lireChemin(o.chemin);
	if (chemin === null || chemin.length === 0) return null;
	return { colonnes: o.colonnes, lignes, depart: o.depart, cible: o.cible, cases, chemin };
}

/** Réponse juste à donner en exemple : la solution */
export function traverserSolutionAnswer(attendu: GrilleTraverser): string {
	return ecrireChemin(attendu.chemin);
}

// ============================================================================
// JUGE
// ============================================================================

/** Verdict du chemin de l'élève ; une réponse attendue illisible n'est jamais juste. */
export function traverserAnswerVerdict(userAnswer: string, expected: string): VerdictTraverser {
	const g = readExpectedTraverserAnswer(expected);
	if (g === null) return { juste: false };
	const chemin = lireChemin(userAnswer);
	if (chemin === null || chemin.length === 0) return { juste: false };

	// Un tracé que l'écran ne permet pas (envoi forgé) : faux, sans calcul
	const rangs: number[] = [];
	for (const [i, c] of chemin.entries()) {
		if (c.ligne < 1 || c.ligne > g.lignes || c.col < 1 || c.col > g.colonnes) {
			return { juste: false };
		}
		if (i === 0 && (c.ligne !== 1 || c.col !== 1)) {
			return { juste: false, message: TRAVERSER_ENTREE, rang: 0 };
		}
		const avant = chemin[i - 1];
		if (i > 0 && Math.abs(avant.ligne - c.ligne) + Math.abs(avant.col - c.col) !== 1) {
			return { juste: false, message: TRAVERSER_SAUT, rang: i };
		}
		const rang = rangDeCase(c, g.colonnes);
		if (rangs.includes(rang)) return { juste: false, message: TRAVERSER_DEUX_FOIS, rang: i };
		rangs.push(rang);
	}

	const pas = suivre(g.cases, g.depart, rangs);
	const dernier = pas[pas.length - 1];
	const rang = pas.length - 1;
	if (dernier.bloque) {
		return {
			juste: false,
			message: `La case « ${ecrireCase(g.cases[dernier.rang])} » bloque ton nombre : il vaut ${ecrireNombre(dernier.valeur)}.`,
			rang
		};
	}
	if (dernier.rang !== g.cases.length - 1) {
		return { juste: false, message: TRAVERSER_SORTIE, rang };
	}
	if (dernier.valeur !== g.cible) {
		return {
			juste: false,
			message: `Tu sors avec ${ecrireNombre(dernier.valeur)}, il fallait ${ecrireNombre(g.cible)}.`,
			rang
		};
	}
	return { juste: true };
}

export function isTraverserAnswerCorrect(userAnswer: string, expected: string): boolean {
	return traverserAnswerVerdict(userAnswer, expected).juste;
}

// ============================================================================
// CORRIGÉ
// ============================================================================

/** Le calcul du bon chemin : la valeur après chaque case */
export function calculDuChemin(g: GrilleTraverser): PasDeCalcul[] {
	return suivre(
		g.cases,
		g.depart,
		g.chemin.map((c) => rangDeCase(c, g.colonnes))
	);
}

/** Le même calcul en une ligne : « 5 → 9 → 14 → 14 → 12 → 13 → 12 → 16 » */
export function cheminDit(g: GrilleTraverser): string {
	return [g.depart, ...calculDuChemin(g).map((p) => p.valeur)].map(ecrireNombre).join(' → ');
}
