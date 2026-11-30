/**
 * Bloc ```tableur — le calcul des feuilles
 * ========================================
 *
 * Le bloc ne recalcule pas lui-même : il appelle le tableur de l'Atelier
 * (`atelier/formula.ts`, `computeGrid`), le même moteur que la grille de l'Atelier (fonctions
 * SOMME, MOYENNE…, valeurs exactes, mêmes messages). `computeGrid` lit les objets de l'Atelier
 * qu'une formule peut citer : ici, un Atelier VIDE, construit une fois à la demande (aucun
 * objet, aucune liste) ; il ne sert qu'à cela.
 *
 * Les grilles d'essai : toutes les cellules nombres changent de valeur (même genre de nombre :
 * entier, décimal au même nombre de chiffres après la virgule, même signe), tirées d'une
 * graine qui vient de la grille elle-même — le serveur et le navigateur tirent les mêmes.
 *
 * @module ubumark/utils/tableur-moteur
 */

import { Atelier } from '#lib/atelier/atelier.svelte';
import { computeGrid, normalizeFormula, type CellValue } from '#lib/atelier/formula';
import { toCustom } from '#lib/mathAST/custom-generator.ts';
import { readListValue } from '#lib/statistics/read-value.ts';
import { createRandomSource, randomInt, type RandomSource } from '#lib/utils/random.ts';

// ============================================================================
// CONSTANTES
// ============================================================================

/** Nombre de grilles d'essai, en plus de la grille affichée */
export const TABLEUR_ESSAIS = 5;

/** Une cellule (`A2`, `$B$3` écrit `B3`) */
const CELLULE = /(?<![A-Za-z_\\$.\d])\$?([A-Z])\$?([1-9]\d*)(?![A-Za-z_\d(])/g;

/** Une plage de cellules (`B2:B8`) */
const PLAGE = /\$?([A-Z])\$?([1-9]\d*)\s*:\s*\$?([A-Z])\$?([1-9]\d*)/g;

/** Une colonne entière (`A:A`) */
const COLONNE_ENTIERE = /(?<![A-Za-z\d$])\$?([A-Z])\s*:\s*\$?([A-Z])(?![A-Za-z\d$])/g;

/** Écart relatif admis entre deux valeurs approchées */
const PRECISION_APPROCHEE = 1e-9;

/** Deux valeurs exactes écrites autrement : seulement la même valeur au flottant près */
const PRECISION_EXACTE = 1e-15;

// ============================================================================
// L'ATELIER VIDE
// ============================================================================

let atelierVide: Atelier | null = null;

/** L'Atelier sans objet que demande `computeGrid`, construit une seule fois */
function atelier(): Atelier {
	atelierVide ??= new Atelier();
	return atelierVide;
}

// ============================================================================
// FORMULES
// ============================================================================

/** Une formule commence par `=` (espaces devant tolérés) */
export function estFormule(texte: string): boolean {
	return texte.trimStart().startsWith('=');
}

/**
 * Une formule tapée, prête pour le tableur : `×` → `*`, `÷` → `/`, `−` → `-`, puis
 * `normalizeFormula` (cellules et fonctions en capitales : `=a2*2` → `=A2*2`). La virgule
 * décimale et les espaces sont lus par le tableur.
 */
export function formuleTableur(texte: string): string {
	const plain = texte
		.trim()
		.replaceAll('×', '*')
		.replaceAll('÷', '/')
		.replaceAll('−', '-')
		.replaceAll('–', '-');
	return normalizeFormula(plain);
}

/** Les morceaux d'une formule hors des textes entre guillemets */
function horsGuillemets(formule: string): string {
	return formule.replace(/"[^"]*"/g, '""');
}

/**
 * Les cellules qu'une formule cite (plages et colonnes entières comprises), parmi celles de la
 * grille ; dans l'ordre de la grille.
 */
export function cellulesCitees(formule: string, grille: readonly string[]): string[] {
	const texte = horsGuillemets(formuleTableur(formule));
	const citees = new Set<string>();
	const dans = (colonne: string, ligne: number) => citees.add(`${colonne}${ligne}`);
	for (const m of texte.matchAll(PLAGE)) {
		const [c1, c2] = [m[1], m[3]].sort();
		const [l1, l2] = [Number(m[2]), Number(m[4])].sort((a, b) => a - b);
		for (const adresse of grille) {
			const lu = lireAdresse(adresse);
			if (lu && lu.colonne >= c1 && lu.colonne <= c2 && lu.ligne >= l1 && lu.ligne <= l2) {
				dans(lu.colonne, lu.ligne);
			}
		}
	}
	for (const m of texte.matchAll(COLONNE_ENTIERE)) {
		const [c1, c2] = [m[1], m[2]].sort();
		for (const adresse of grille) {
			const lu = lireAdresse(adresse);
			if (lu && lu.colonne >= c1 && lu.colonne <= c2) dans(lu.colonne, lu.ligne);
		}
	}
	for (const m of texte.matchAll(CELLULE)) dans(m[1], Number(m[2]));
	return grille.filter((adresse) => citees.has(adresse));
}

/** La formule cite-t-elle au moins une cellule (seule, en plage ou en colonne) ? */
export function citeDesCellules(formule: string): boolean {
	const texte = horsGuillemets(formuleTableur(formule));
	return new RegExp(CELLULE.source).test(texte) || new RegExp(COLONNE_ENTIERE.source).test(texte);
}

/** `B12` → colonne `B`, ligne 12 ; null si ce n'est pas une adresse */
export function lireAdresse(adresse: string): { colonne: string; ligne: number } | null {
	const m = /^([A-Z])([1-9]\d*)$/.exec(adresse);
	return m ? { colonne: m[1], ligne: Number(m[2]) } : null;
}

// ============================================================================
// CALCUL
// ============================================================================

/** Les valeurs de toutes les cellules d'une feuille (texte de chaque cellule non vide) */
export function calculerFeuille(
	textes: ReadonlyMap<string, string>
): ReadonlyMap<string, CellValue> {
	return computeGrid(textes, atelier()).values;
}

/** La valeur d'une cellule qui n'est pas une formule : un nombre, ou null */
export function nombreDe(texte: string): number | null {
	return readListValue(texte.trim());
}

/** Deux résultats de formule égaux : même nombre exact (ou presque, approchés), même mot */
export function memeValeur(a: CellValue | undefined, b: CellValue | undefined): boolean {
	if (a === undefined || b === undefined) return false;
	if (a.kind === 'word' && b.kind === 'word') return a.text.trim() === b.text.trim();
	if (a.kind !== 'number' || b.kind !== 'number') return false;
	const ecart = Math.abs(a.value - b.value);
	const echelle = Math.max(1, Math.abs(a.value), Math.abs(b.value));
	if (a.exact && b.exact) {
		return toCustom(a.node) === toCustom(b.node) || ecart <= PRECISION_EXACTE * echelle;
	}
	return ecart <= PRECISION_APPROCHEE * echelle;
}

/** Ce que montre une cellule calculée : `14`, `7/3`, `2,5`, « oui » */
export function ecrireValeur(valeur: CellValue | undefined): string {
	if (valeur === undefined) return '';
	if (valeur.kind === 'number') return valeur.shown;
	if (valeur.kind === 'word') return `« ${valeur.text} »`;
	return valeur.kind === 'error' ? 'erreur' : 'vide';
}

// ============================================================================
// GRILLES D'ESSAI
// ============================================================================

/** Graine tirée du texte de la grille (FNV-1a) : mêmes grilles d'essai partout */
function graineDe(texte: string): number {
	let h = 0x811c9dc5;
	for (let i = 0; i < texte.length; i++) {
		h ^= texte.charCodeAt(i);
		h = Math.imul(h, 0x01000193);
	}
	return h >>> 0;
}

/** Nombre de chiffres après la virgule écrits (`2,50` → 2) ; 0 pour un entier */
function decimalesEcrites(texte: string): number {
	const m = /[.,](\d+)\s*$/.exec(texte.trim());
	return m ? m[1].length : 0;
}

/** Un autre nombre de même genre : entier ou décimal (mêmes décimales), même signe */
function autreNombre(texte: string, valeur: number, hasard: RandomSource): string {
	const fraction = /\//.test(texte);
	const decimales = fraction ? 1 : decimalesEcrites(texte);
	const unite = 10 ** decimales;
	const signe = valeur < 0 ? -1 : 1;
	const borne = Math.max(10, Math.ceil(Math.abs(valeur) * 2)) * unite;
	for (let essai = 0; essai < 50; essai++) {
		const entier = randomInt(1, borne, hasard);
		// Un décimal reste un décimal (pas de zéro final)
		if (decimales > 0 && entier % 10 === 0) continue;
		const nombre = (signe * entier) / unite;
		if (nombre !== valeur) return ecrireNombre(nombre, decimales);
	}
	return ecrireNombre(valeur + signe, decimales);
}

/** Un nombre à la française, avec ses décimales : `2,5`, `-3` */
function ecrireNombre(nombre: number, decimales: number): string {
	return nombre.toFixed(decimales).replace('.', ',');
}

/**
 * Les grilles d'essai : chaque cellule nombre de `cellules` reçoit un autre nombre de même
 * genre ; les mots ne changent pas. Même grille → mêmes essais.
 */
export function grillesEssais(
	cellules: Readonly<Record<string, string>>,
	nombre = TABLEUR_ESSAIS
): Record<string, string>[] {
	const entrees = Object.entries(cellules).sort(([a], [b]) => a.localeCompare(b));
	const hasard = createRandomSource(graineDe(JSON.stringify(entrees)));
	const grilles: Record<string, string>[] = [];
	for (let k = 0; k < nombre; k++) {
		const grille: Record<string, string> = {};
		for (const [adresse, texte] of entrees) {
			const valeur = estFormule(texte) ? null : nombreDe(texte);
			grille[adresse] = valeur === null ? texte : autreNombre(texte, valeur, hasard);
		}
		grilles.push(grille);
	}
	return grilles;
}
