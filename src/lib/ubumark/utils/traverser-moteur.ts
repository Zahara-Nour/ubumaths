/**
 * Moteur du bloc ```traverser
 * ===========================
 *
 * - `codeCase` / `lireCodeCase` : une case en code court (`+4`, `*-3`, `^2`, `>3`, `|2|5`,
 *   `%2`), pour la réponse attendue.
 * - `suivre` : le calcul d'un chemin, case après case, jusqu'au contrôle qui bloque.
 * - `tirerTraverser` : d'une graine, une grille à un seul chemin juste, selon les réglages.
 *
 * Tout est entier : aucun arrondi. Sans dépendance à l'écran : le parseur, le juge, l'écran et
 * le PDF le partagent.
 *
 * @module ubumark/utils/traverser-moteur
 */

import { createRandomSource, randomIndex, randomInt, shuffled } from '#lib/utils/random.ts';
import type { RandomSource } from '#lib/utils/random.ts';
import {
	TRAVERSER_CARRES_MAX,
	TRAVERSER_EXPLORATION_MAX,
	TRAVERSER_VALEUR_MAX,
	type Case,
	type CaseTraverser,
	type Controle,
	type GrilleTraverser,
	type Operation,
	type ReglagesTraverser,
	type SorteControle,
	type SorteOperation
} from '../types/traverser';

// ============================================================================
// CONSTANTES
// ============================================================================

/** Grilles tirées avant de renoncer (mesures : § Tirage du journal `peages`) */
const ESSAIS = 20_000;

/** Nombres ajoutés ou retirés : 1 à 9 ; départ : -9 à 9, jamais 0 */
const AJOUT_MAX = 9;

/** Jamais 0 ni 1 : la case ne servirait à rien */
const FACTEURS = [-3, -2, -1, 2, 3];

const MULTIPLES = [2, 2, 3, 5];
const SIGNES = ['>', '<', '⩾', '⩽'] as const;

// ============================================================================
// CASES
// ============================================================================

export function estControle(c: CaseTraverser): c is Controle {
	return c.kind === 'comparer' || c.kind === 'distance' || c.kind === 'multiple';
}

/** Une case en code court : `+4`, `-7`, `*-3`, `^2`, `>3`, `>=3`, `|2|5`, `%2` */
export function codeCase(c: CaseTraverser): string {
	switch (c.kind) {
		case 'ajouter':
			return c.n < 0 ? `${c.n}` : `+${c.n}`;
		case 'multiplier':
			return `*${c.n}`;
		case 'carre':
			return '^2';
		case 'comparer':
			return `${c.signe.replace('⩾', '>=').replace('⩽', '<=')}${c.n}`;
		case 'distance':
			return `|${c.centre}|${c.rayon}`;
		case 'multiple':
			return `%${c.n}`;
	}
}

/** Lit un code écrit par `codeCase` ; null s'il est illisible */
export function lireCodeCase(code: string): CaseTraverser | null {
	if (code === '^2') return { kind: 'carre' };
	let m = /^([+-]\d{1,4})$/.exec(code);
	if (m) return { kind: 'ajouter', n: Number(m[1]) };
	m = /^\*(-?\d{1,4})$/.exec(code);
	if (m) return { kind: 'multiplier', n: Number(m[1]) };
	m = /^(>=|<=|>|<)(-?\d{1,4})$/.exec(code);
	if (m) {
		const signe = m[1] === '>=' ? '⩾' : m[1] === '<=' ? '⩽' : (m[1] as '>' | '<');
		return { kind: 'comparer', signe, n: Number(m[2]) };
	}
	m = /^\|(-?\d{1,4})\|(\d{1,4})$/.exec(code);
	if (m) return { kind: 'distance', centre: Number(m[1]), rayon: Number(m[2]) };
	m = /^%([1-9]\d{0,3})$/.exec(code);
	if (m) return { kind: 'multiple', n: Number(m[1]) };
	return null;
}

/** Le nombre passe-t-il cette case ? Toujours vrai pour une opération */
export function passe(c: CaseTraverser, x: number): boolean {
	switch (c.kind) {
		case 'comparer':
			if (c.signe === '>') return x > c.n;
			if (c.signe === '<') return x < c.n;
			return c.signe === '⩾' ? x >= c.n : x <= c.n;
		case 'distance':
			return Math.abs(x - c.centre) < c.rayon;
		case 'multiple':
			return x % c.n === 0;
		default:
			return true;
	}
}

/** Le nombre après cette case ; inchangé par un contrôle */
export function appliquer(c: CaseTraverser, x: number): number {
	switch (c.kind) {
		case 'ajouter':
			return x + c.n;
		case 'multiplier':
			// `+ 0` : jamais de −0
			return x * c.n + 0;
		case 'carre':
			return x * x;
		default:
			return x;
	}
}

// ============================================================================
// CHEMINS
// ============================================================================

export interface PasDeCalcul {
	/** Rang de la case dans la grille (ordre de lecture, 0 = entrée) */
	rang: number;
	/** Le nombre après la case (inchangé si elle le bloque) */
	valeur: number;
	bloque: boolean;
}

/** Le calcul d'un chemin (rangs de cases) ; s'arrête au contrôle qui bloque */
export function suivre(
	cases: readonly CaseTraverser[],
	depart: number,
	chemin: readonly number[]
): PasDeCalcul[] {
	const pas: PasDeCalcul[] = [];
	let x = depart;
	for (const rang of chemin) {
		if (!passe(cases[rang], x)) {
			pas.push({ rang, valeur: x, bloque: true });
			return pas;
		}
		x = appliquer(cases[rang], x);
		pas.push({ rang, valeur: x, bloque: false });
	}
	return pas;
}

/** Les cases voisines d'une case : droite, bas, gauche, haut */
function voisines(ici: number, colonnes: number, total: number): number[] {
	const col = ici % colonnes;
	return [
		...(col + 1 < colonnes ? [ici + 1] : []),
		...(ici + colonnes < total ? [ici + colonnes] : []),
		...(col > 0 ? [ici - 1] : []),
		...(ici >= colonnes ? [ici - colonnes] : [])
	];
}

const cheminsParTaille = new Map<string, readonly (readonly number[])[]>();

/** Tous les chemins de l'entrée à la sortie, chaque case une fois au plus (184 en 4 x 4) */
export function cheminsDeLaGrille(
	colonnes: number,
	lignes: number
): readonly (readonly number[])[] {
	const cle = `${colonnes}x${lignes}`;
	const connus = cheminsParTaille.get(cle);
	if (connus) return connus;
	const sortie = colonnes * lignes - 1;
	const chemins: number[][] = [];
	const avancer = (chemin: number[]) => {
		const ici = chemin[chemin.length - 1];
		if (ici === sortie) {
			chemins.push(chemin);
			return;
		}
		for (const v of voisines(ici, colonnes, sortie + 1)) {
			if (!chemin.includes(v)) avancer([...chemin, v]);
		}
	};
	avancer([0]);
	cheminsParTaille.set(cle, chemins);
	return chemins;
}

export const caseDuRang = (rang: number, colonnes: number): Case => ({
	ligne: Math.floor(rang / colonnes) + 1,
	col: (rang % colonnes) + 1
});

export const rangDeCase = (c: Case, colonnes: number): number =>
	(c.ligne - 1) * colonnes + c.col - 1;

/**
 * Les cases que l'élève peut toucher en traçant : l'entrée, puis la dernière (pour l'effacer) et
 * ses voisines libres ; à la sortie, la dernière seulement.
 */
export function casesTouchables(
	{ colonnes, lignes }: Pick<GrilleTraverser, 'colonnes' | 'lignes'>,
	chemin: readonly Case[]
): Case[] {
	if (chemin.length === 0) return [{ ligne: 1, col: 1 }];
	const pris = new Set(chemin.map((c) => rangDeCase(c, colonnes)));
	const derniere = chemin[chemin.length - 1];
	const ici = rangDeCase(derniere, colonnes);
	const total = colonnes * lignes;
	if (ici === total - 1) return [derniere];
	const libres = voisines(ici, colonnes, total).filter((v) => !pris.has(v));
	return [derniere, ...libres.map((v) => caseDuRang(v, colonnes))];
}

// ============================================================================
// TIRAGE
// ============================================================================

const pris = <T>(liste: readonly T[], random: RandomSource): T =>
	liste[randomIndex(liste.length, random)];

function tirerOperation(sorte: SorteOperation, random: RandomSource): Operation {
	switch (sorte) {
		case '+':
			return { kind: 'ajouter', n: randomInt(1, AJOUT_MAX, random) };
		case '-':
			return { kind: 'ajouter', n: -randomInt(1, AJOUT_MAX, random) };
		case '×':
			return { kind: 'multiplier', n: pris(FACTEURS, random) };
		case 'carré':
			return { kind: 'carre' };
	}
}

function tirerControle(sorte: SorteControle, random: RandomSource): Controle {
	switch (sorte) {
		case 'comparaison':
			return { kind: 'comparer', signe: pris(SIGNES, random), n: randomInt(-9, 9, random) };
		case 'distance':
			return {
				kind: 'distance',
				centre: randomInt(-5, 5, random),
				rayon: randomInt(2, 9, random)
			};
		case 'multiple':
			return { kind: 'multiple', n: pris(MULTIPLES, random) };
	}
}

function tirerCases(r: ReglagesTraverser, random: RandomSource): CaseTraverser[] {
	const n = r.colonnes * r.lignes;
	const auCarre = r.operations.includes('carré');
	const autres = r.operations.filter((o) => o !== 'carré');
	const cases: CaseTraverser[] = Array.from({ length: n }, () =>
		tirerOperation(pris(autres, random), random)
	);
	// Jamais à l'entrée : un contrôle y dirait seulement si le départ passe
	const places = shuffled(
		Array.from({ length: n - 1 }, (_, i) => i + 1),
		random
	);
	if (r.controles.length > 0) {
		const combien = randomInt(1, Math.max(1, Math.round(n / 4)), random);
		for (const i of places.splice(0, combien)) {
			cases[i] = tirerControle(pris(r.controles, random), random);
		}
	}
	if (auCarre) {
		const combien = randomInt(1, n >= 9 ? TRAVERSER_CARRES_MAX : 1, random);
		for (const i of places.splice(0, combien)) cases[i] = { kind: 'carre' };
	}
	return cases;
}

/**
 * Partout où l'élève peut aller, impasses comprises, aucun nombre au-delà de
 * `TRAVERSER_EXPLORATION_MAX` : on avance jusqu'au contrôle qui bloque ou à la sortie.
 */
function explorationTenue(
	cases: readonly CaseTraverser[],
	depart: number,
	colonnes: number
): boolean {
	const vues = new Set<number>();
	const avancer = (ici: number, x: number): boolean => {
		if (!passe(cases[ici], x)) return true;
		const y = appliquer(cases[ici], x);
		if (Math.abs(y) > TRAVERSER_EXPLORATION_MAX) return false;
		if (ici === cases.length - 1) return true;
		vues.add(ici);
		const tenue = voisines(ici, colonnes, cases.length).every((v) => vues.has(v) || avancer(v, y));
		vues.delete(ici);
		return tenue;
	};
	return avancer(0, depart);
}

/** Un tirage : une grille qui tient toutes les règles, ou null */
export function essayerTraverser(
	r: ReglagesTraverser,
	random: RandomSource
): GrilleTraverser | null {
	const { colonnes, lignes } = r;
	const chemins = cheminsDeLaGrille(colonnes, lignes);
	const plusCourt = colonnes + lignes - 1;
	const cases = tirerCases(r, random);
	const depart = randomInt(1, AJOUT_MAX, random) * (random() < 0.5 ? -1 : 1);
	if (!explorationTenue(cases, depart, colonnes)) return null;

	/** Valeur de sortie → les chemins qui la donnent en passant tous les contrôles */
	const parValeur = new Map<number, (readonly number[])[]>();
	/** Valeurs qu'un chemin bloqué donnerait sans les contrôles */
	const bloquees = new Set<number>();
	for (const chemin of chemins) {
		let x = depart;
		let libre = true;
		for (const rang of chemin) {
			libre &&= passe(cases[rang], x);
			x = appliquer(cases[rang], x);
		}
		if (!libre) bloquees.add(x);
		else parValeur.set(x, [...(parValeur.get(x) ?? []), chemin]);
	}

	const bonnes = [...parValeur].flatMap(([cible, trouves]) => {
		if (trouves.length !== 1 || cible === depart) return [];
		if (r.controles.length > 0) {
			if (!bloquees.has(cible)) return [];
			if (!trouves[0].some((rang) => estControle(cases[rang]))) return [];
		}
		if (r.detour && trouves[0].length <= plusCourt) return [];
		const valeurs = [depart, ...suivre(cases, depart, trouves[0]).map((p) => p.valeur)];
		if (valeurs.some((v) => Math.abs(v) > TRAVERSER_VALEUR_MAX)) return [];
		return [{ cible, chemin: trouves[0] }];
	});
	if (bonnes.length === 0) return null;
	const { cible, chemin } = pris(bonnes, random);
	return {
		colonnes,
		lignes,
		depart,
		cible,
		cases,
		chemin: chemin.map((rang) => caseDuRang(rang, colonnes))
	};
}

/**
 * La grille d'une graine : même graine, même grille ; null si aucune grille ne convient
 * (réglages refusés à l'écriture par le parseur). Ce qui est tenu : un seul chemin juste, aucune
 * valeur au-delà de `TRAVERSER_VALEUR_MAX` dessus ni de `TRAVERSER_EXPLORATION_MAX` ailleurs,
 * impasses comprises (jusqu'au contrôle qui bloque), valeur demandée autre que le départ, un
 * contrôle qui sert (un chemin bloqué donnerait aussi la valeur demandée) et un contrôle sur le
 * bon chemin, détour si demandé.
 *
 * ⚠️ Seule la graine est gardée dans l'énoncé d'une instance, alors que le juge lit la grille
 * écrite dans la réponse attendue : toute modification du tirage (ici, `utils/random.ts`)
 * redessinerait une autre grille sur les copies existantes. Test « golden » :
 * `traverser-parser.test.ts`, « graine figée ».
 */
export function tirerTraverser(r: ReglagesTraverser, graine: number): GrilleTraverser | null {
	const random = createRandomSource(graine);
	for (let essai = 0; essai < ESSAIS; essai++) {
		const grille = essayerTraverser(r, random);
		if (grille !== null) return grille;
	}
	return null;
}
