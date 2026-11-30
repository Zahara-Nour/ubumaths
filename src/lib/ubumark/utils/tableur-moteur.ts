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

/** Graine fixe des tirages du tableur dans le juge (`AtelierDuJuge`) */
const GRAINE_DU_JUGE = 1;

/** Au plus autant de grilles « au seuil » (constantes de la formule de l'auteur et voisins) */
const ESSAIS_AU_SEUIL_MAX = 6;

/** Un nombre écrit dans une formule (`10`, `2,5`), jamais le numéro d'une cellule (`A2`, `$B$3`) */
const CONSTANTE = /(?<![A-Za-z$\d.,])\d+(?:[.,]\d+)?(?!\d)/g;

/** Ce que vaut une formule que le tableur n'a pas su lire (exception du moteur) */
export const TABLEUR_ILLISIBLE = 'Je n’ai pas su lire cette formule.';

// ============================================================================
// L'ATELIER VIDE
// ============================================================================

/**
 * L'Atelier du juge : sa graine des tirages (`ALEA`, `ALEA.ENTRE.BORNES`) est FIXE — celle de
 * l'Atelier est tirée au hasard à sa construction, et le serveur et le navigateur jugeraient
 * autrement la même formule.
 */
class AtelierDuJuge extends Atelier {
	override get gridSeed(): number {
		return GRAINE_DU_JUGE;
	}
}

let atelierVide: Atelier | null = null;

/** L'Atelier sans objet que demande `computeGrid`, construit une seule fois */
function atelier(): Atelier {
	atelierVide ??= new AtelierDuJuge();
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
	try {
		return computeGrid(textes, atelier()).values;
	} catch {
		// Le moteur lève sur une formule trop profonde ou trop longue (garde de mathAST) : chaque
		// formule de la feuille vaut alors une erreur, jamais une exception pour l'appelant
		const erreurs = new Map<string, CellValue>();
		for (const [adresse, texte] of textes) {
			if (estFormule(texte)) {
				erreurs.set(adresse, { kind: 'error', label: 'erreur', message: TABLEUR_ILLISIBLE });
			}
		}
		return erreurs;
	}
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

/** Les nombres écrits dans des formules (`=SI(A2>=10;…)` → 10), sans doublon */
export function constantesDe(formules: readonly string[]): number[] {
	const vus = new Set<number>();
	for (const formule of formules) {
		const texte = formuleTableur(formule).replace(/"[^"]*"/g, '""');
		for (const m of texte.matchAll(CONSTANTE)) vus.add(Number(m[0].replace(',', '.')));
	}
	return [...vus];
}

/**
 * Les valeurs « au seuil » d'une cellule : chaque constante c, c − 1 et c + 1 (et c ± un
 * dernier chiffre pour un décimal), dans le genre de la cellule (entier ou décimal à ses
 * décimales, même signe : ni 0 ni négatif pour une cellule positive), autres que sa valeur.
 */
function valeursAuSeuil(texte: string, valeur: number, constantes: readonly number[]): string[] {
	const decimales = /\//.test(texte) ? 1 : decimalesEcrites(texte);
	const unite = 10 ** decimales;
	const pas = decimales > 0 ? [-1, -1 / unite, 0, 1 / unite, 1] : [-1, 0, 1];
	const vues = new Set<string>();
	for (const c of constantes) {
		for (const d of pas) {
			const nombre = Math.round((c + d) * unite) / unite;
			const memeSigne = valeur > 0 ? nombre > 0 : valeur < 0 ? nombre < 0 : nombre >= 0;
			if (!memeSigne || nombre === valeur) continue;
			vues.add(ecrireNombre(nombre, decimales));
		}
	}
	return [...vues];
}

/**
 * Les grilles d'essai. D'abord les grilles « au seuil » : chaque cellule nombre prend tour à
 * tour les constantes des formules de l'auteur et leurs voisins (`>=10` contre `>10` se
 * départagent à 10) ; puis `nombre` grilles tirées, où chaque cellule nombre reçoit un autre
 * nombre de même genre. Les mots ne changent pas. Même grille → mêmes essais.
 */
export function grillesEssais(
	cellules: Readonly<Record<string, string>>,
	formules: readonly string[] = [],
	nombre = TABLEUR_ESSAIS
): Record<string, string>[] {
	const entrees = Object.entries(cellules).sort(([a], [b]) => a.localeCompare(b));
	const hasard = createRandomSource(graineDe(JSON.stringify(entrees)));
	const grilles: Record<string, string>[] = [];

	const constantes = constantesDe(formules);
	const seuils = new Map<string, string[]>();
	for (const [adresse, texte] of entrees) {
		const valeur = estFormule(texte) ? null : nombreDe(texte);
		if (valeur !== null) seuils.set(adresse, valeursAuSeuil(texte, valeur, constantes));
	}
	const auSeuil = Math.min(
		ESSAIS_AU_SEUIL_MAX,
		Math.max(0, ...[...seuils.values()].map((v) => v.length))
	);
	for (let k = 0; k < auSeuil; k++) {
		const grille: Record<string, string> = {};
		for (const [adresse, texte] of entrees) {
			const valeurs = seuils.get(adresse);
			if (valeurs === undefined) grille[adresse] = texte;
			else if (valeurs.length > 0) grille[adresse] = valeurs[k % valeurs.length];
			else grille[adresse] = autreNombre(texte, nombreDe(texte) ?? 0, hasard);
		}
		grilles.push(grille);
	}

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
