/**
 * Bilan d'un programme de calcul qui tire au hasard : ce qu'il peut afficher, et avec quelles
 * chances. Rien n'est tiré : tous les cas sont examinés (deux dés : 36), le bilan est exact et
 * toujours le même. Deux programmes de même bilan simulent la même expérience.
 *
 * Sans dépendance à Blockly : s'exécute aussi sous Node (correction).
 */

import {
	BLOC_ALEATOIRE,
	contientBloc,
	egauxCalcul,
	LIMITE_PAS_CAS,
	messageErreurCalcul,
	parcourirCas,
	type BudgetCas,
	type ErreurCalcul,
	type NiveauCalcul
} from './interpreteur';
import { texteVersEtatCalcul } from './notation';

// =============================================================================
// Types
// =============================================================================

/** Probabilité exacte, réduite. */
export interface Chances {
	n: bigint;
	d: bigint;
}

export interface Bilan {
	/** Nombre de cas examinés. */
	cas: number;
	/** Tous les cas ont-ils les mêmes chances ? */
	equiprobables: boolean;
	/** Ce que chaque cas affiche ; sa probabilité est 1 / univers. */
	issues: { affichages: number[]; univers: bigint }[];
}

export type BilanLu =
	{ ok: true; bilan: Bilan } | { ok: false; message: string; tropDeCas?: boolean };

/** Une ligne de deux bilans comparés : un affichage, et ses chances dans chacun. */
export interface LigneBilan {
	affichages: number[];
	a: Chances;
	b: Chances;
}

// =============================================================================
// Constantes
// =============================================================================

export const TROP_DE_CAS =
	'Ton programme fait trop de tirages : il a trop de cas possibles pour être vérifié.';

// =============================================================================
// Fonctions — bilan
// =============================================================================

/** Le programme écrit contient-il « nombre aléatoire » ? Illisible : non. */
export function tireAuHasard(texte: string): boolean {
	const lu = texteVersEtatCalcul(texte);
	return lu.ok && contientBloc(lu.etat, BLOC_ALEATOIRE);
}

/** Le programme écrit se sert-il du nombre choisi ? Illisible : non. */
export function utiliseNombreChoisi(texte: string): boolean {
	const lu = texteVersEtatCalcul(texte);
	return lu.ok && contientBloc(lu.etat, 'calcul_nombre_choisi');
}

/** Bilan d'un programme écrit, pour un nombre choisi ; l'erreur d'un seul cas suffit à le refuser. */
export function bilanDuTexte(
	texte: string,
	nombre: number,
	niveau: NiveauCalcul,
	budget: BudgetCas = { pas: LIMITE_PAS_CAS }
): BilanLu {
	const lu = texteVersEtatCalcul(texte);
	if (!lu.ok) return lu;
	const issues: Bilan['issues'] = [];
	const erreurs: ErreurCalcul[] = [];
	const complet = parcourirCas(lu.etat, nombre, niveau, budget, (resultat, univers) => {
		if (!resultat.ok) erreurs.push(resultat.erreur);
		else issues.push({ affichages: resultat.affichages, univers });
		return resultat.ok;
	});
	if (erreurs.length > 0) return { ok: false, message: messageErreurCalcul(erreurs[0]) };
	if (!complet) return { ok: false, message: TROP_DE_CAS, tropDeCas: true };
	return {
		ok: true,
		bilan: {
			cas: issues.length,
			equiprobables: issues.every((issue) => issue.univers === issues[0].univers),
			issues
		}
	};
}

// =============================================================================
// Fonctions — comparaison
// =============================================================================

function pgcd(a: bigint, b: bigint): bigint {
	while (b !== 0n) [a, b] = [b, a % b];
	return a;
}

function plus(x: Chances, n: bigint, d: bigint): Chances {
	const haut = x.n * d + n * x.d;
	const bas = x.d * d;
	const diviseur = pgcd(haut, bas);
	return { n: haut / diviseur, d: bas / diviseur };
}

/** Numéro de chaque nombre affiché : deux nombres égaux à la marge du calcul ont le même. */
function numeroter(bilans: readonly Bilan[]): Map<number, number> {
	const valeurs = new Set<number>();
	for (const { issues } of bilans) {
		for (const { affichages } of issues) for (const x of affichages) valeurs.add(x);
	}
	const numeros = new Map<number, number>();
	let numero = 0;
	let precedente: number | null = null;
	for (const x of [...valeurs].sort((u, v) => u - v)) {
		if (precedente !== null && !egauxCalcul(x, precedente)) numero++;
		numeros.set(x, numero);
		precedente = x;
	}
	return numeros;
}

function comparerAffichages(x: readonly number[], y: readonly number[]): number {
	for (let i = 0; i < Math.min(x.length, y.length); i++) if (x[i] !== y[i]) return x[i] - y[i];
	return x.length - y.length;
}

/** Tous les affichages possibles des deux bilans, rangés, avec leurs chances dans chacun. */
export function comparerBilans(a: Bilan, b: Bilan): LigneBilan[] {
	const numeros = numeroter([a, b]);
	/** Affichage → pour chaque bilan, nombre de cas par univers */
	const groupes = new Map<string, { affichages: number[]; cas: [Compte, Compte] }>();
	[a, b].forEach((bilan, cote) => {
		for (const { affichages, univers } of bilan.issues) {
			const cle = affichages.map((x) => numeros.get(x)).join(' ');
			let groupe = groupes.get(cle);
			if (!groupe) {
				groupe = { affichages, cas: [new Map(), new Map()] };
				groupes.set(cle, groupe);
			}
			const compte = groupe.cas[cote];
			compte.set(univers, (compte.get(univers) ?? 0) + 1);
		}
	});
	return [...groupes.values()]
		.map(({ affichages, cas }) => ({ affichages, a: total(cas[0]), b: total(cas[1]) }))
		.sort((x, y) => comparerAffichages(x.affichages, y.affichages));
}

/** Nombre de cas par univers. */
type Compte = Map<bigint, number>;

function total(compte: Compte): Chances {
	let somme: Chances = { n: 0n, d: 1n };
	for (const [univers, cas] of compte) somme = plus(somme, BigInt(cas), univers);
	return somme;
}

export function memesChances(x: Chances, y: Chances): boolean {
	return x.n === y.n && x.d === y.d;
}

/** Mêmes affichages possibles, avec les mêmes chances. */
export function memesBilans(a: Bilan, b: Bilan): boolean {
	return comparerBilans(a, b).every((ligne) => memesChances(ligne.a, ligne.b));
}

/** Le programme affiche-t-il la même chose dans tous les cas ? */
export function bilanSansHasard(bilan: Bilan): boolean {
	return comparerBilans(bilan, bilan).length === 1;
}

/**
 * Des chances en toutes lettres : « 6 sur 36 » (sur le nombre de cas, comme on les compte en
 * classe) quand elles s'y écrivent, sinon la fraction réduite ; « jamais », « toujours ».
 */
export function ecrireChances(chances: Chances, cas: number): string {
	if (chances.n === 0n) return 'jamais';
	if (chances.n === chances.d) return 'toujours';
	const surCas = chances.n * BigInt(cas);
	if (surCas % chances.d === 0n) return `${surCas / chances.d} sur ${cas}`;
	return `${chances.n} sur ${chances.d}`;
}
