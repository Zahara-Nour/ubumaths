/**
 * Jugement d'une réponse « programme de calcul » (bloc ```calcul d'un modèle de question) : le
 * programme de l'élève et le programme attendu, écrits en notation texte, sont rejoués par
 * l'interpréteur (ADR 0039) sur chaque nombre d'essai ; la réponse est juste s'ils affichent les
 * mêmes nombres, dans le même ordre, pour chaque essai. Un seul essai ne suffit pas : `× 2` et
 * `+ 2` donnent tous deux 4 en partant de 2.
 *
 * Quand l'attendu dépend du nombre choisi, le programme de l'élève doit en dépendre aussi : avec
 * un seul essai (« pour 3, affiche 10 »), `afficher 10` coïnciderait sinon. La dépendance est
 * mesurée sur des nombres témoins, pas en cherchant le bloc « nombre » (`nombre × 0 + 10` ne
 * dépend pas du nombre).
 *
 * Dès qu'un des deux programmes tire au hasard, ce sont leurs bilans qu'on compare (`bilan.ts`) :
 * mêmes affichages possibles, mêmes chances, sur tous les cas. Rien n'est tiré.
 *
 * Sans dépendance à Blockly : s'exécute aussi sous Node (correction).
 */

import {
	bilanDuTexte,
	bilanSansHasard,
	memesBilans,
	tireAuHasard,
	TROP_DE_CAS,
	utiliseNombreChoisi,
	type Bilan
} from './bilan';
import {
	egauxCalcul,
	executerCalcul,
	LIMITE_PAS_CAS,
	messageErreurCalcul,
	type NiveauCalcul
} from './interpreteur';
import { ecrireNombreCalcul, texteVersEtatCalcul } from './notation';

// =============================================================================
// Types
// =============================================================================

export type ProgrammeCalculLu =
	{ ok: true; sorties: number[][] } | { ok: false; message: string; essai?: number };

export type BilansLus =
	| { ok: true; bilans: Bilan[] }
	| { ok: false; message: string; essai?: number; tropDeCas?: boolean };

export interface VerdictCalcul {
	juste: boolean;
	/** Pourquoi le programme n'a pas pu être jugé (illisible, rien d'affiché, division par zéro…). */
	message?: string;
}

// =============================================================================
// Constantes
// =============================================================================

/** Nombres d'essai sans `essais:` : négatif, zéro, un, petits et grands entiers, décimal. */
export const ESSAIS_PAR_DEFAUT: readonly number[] = [-3, 0, 1, 2, 5, 10, 0.5];

/** Essais au plus dans un bloc (chaque essai rejoue deux programmes). */
export const ESSAIS_MAX = 20;

export const RIEN_AFFICHE = 'Ton programme n’affiche rien.';

export const PROGRAMME_CONSTANT =
	'Ton programme affiche toujours la même chose, quel que soit le nombre choisi.';

export { TROP_DE_CAS };

export const MANQUE_LE_HASARD =
	'Ton programme affiche toujours la même chose : il doit tirer un nombre au hasard.';

/** Le programme tire, mais cela ne change rien à ce qu'il affiche. */
export const TOUJOURS_PAREIL =
	'Ton programme affiche toujours la même chose, quel que soit le nombre tiré.';

export const HASARD_EN_TROP =
	'Ton programme n’affiche pas toujours la même chose : ici, il ne faut pas de hasard.';

/** Pas permis pour mesurer la dépendance au nombre choisi (`dependDuNombre`), tous témoins compris. */
const LIMITE_PAS_TEMOINS = 300_000;

// =============================================================================
// Fonctions
// =============================================================================

/** Mêmes nombres affichés, dans le même ordre, à la marge près (`egauxCalcul`). */
export function memesAffichages(a: readonly number[], b: readonly number[]): boolean {
	return a.length === b.length && a.every((x, i) => egauxCalcul(x, b[i]));
}

/**
 * Lit un programme écrit et l'exécute sur chaque essai, avec les blocs du niveau (5e par
 * défaut) ; rend ses affichages, ou l'erreur. Programme sans hasard (sinon `lireBilansCalcul`).
 */
export function lireProgrammeCalcul(
	texte: string,
	essais: readonly number[],
	niveau: NiveauCalcul = '5e'
): ProgrammeCalculLu {
	const lu = texteVersEtatCalcul(texte);
	if (!lu.ok) return lu;
	const sorties: number[][] = [];
	for (const essai of essais) {
		const resultat = executerCalcul(lu.etat, essai, niveau);
		if (!resultat.ok) {
			return {
				ok: false,
				essai,
				message: `Avec le nombre ${ecrireNombreCalcul(essai)} : ${messageErreurCalcul(resultat.erreur)}`
			};
		}
		sorties.push(resultat.affichages);
	}
	return { ok: true, sorties };
}

/**
 * Bilans d'un programme écrit sur chaque essai (programmes qui tirent au hasard) ; sans nombre
 * choisi dans le programme, le même bilan pour tous. Les essais se partagent les pas permis.
 */
export function lireBilansCalcul(
	texte: string,
	essais: readonly number[],
	niveau: NiveauCalcul
): BilansLus {
	const depend = utiliseNombreChoisi(texte);
	const budget = { pas: LIMITE_PAS_CAS };
	const bilans: Bilan[] = [];
	for (const essai of essais) {
		if (!depend && bilans.length > 0) {
			bilans.push(bilans[0]);
			continue;
		}
		const lu = bilanDuTexte(texte, essai, niveau, budget);
		if (!lu.ok) {
			// Le nombre n'est cité que s'il y est pour quelque chose
			const cite = depend && !lu.tropDeCas;
			return {
				...lu,
				essai,
				message: cite ? `Avec le nombre ${ecrireNombreCalcul(essai)} : ${lu.message}` : lu.message
			};
		}
		bilans.push(lu.bilan);
	}
	return { ok: true, bilans };
}

/** Rien d'affiché, dans aucun cas. */
export function bilanMuet(bilan: Bilan): boolean {
	return bilan.issues.every((issue) => issue.affichages.length === 0);
}

/**
 * `dependDuNombre` d'un programme qui tire au hasard : ses bilans changent-ils avec le nombre ?
 * null (on ne sait pas) si un témoin a trop de cas et qu'aucune différence n'a été vue.
 */
function bilanDependDuNombre(texte: string, niveau: NiveauCalcul): boolean | null {
	if (!utiliseNombreChoisi(texte)) return false;
	const budget = { pas: LIMITE_PAS_TEMOINS };
	let premier: Bilan | null = null;
	let compares = 0;
	let incomplet = false;
	for (const temoin of ESSAIS_PAR_DEFAUT) {
		const lu = bilanDuTexte(texte, temoin, niveau, budget);
		if (!lu.ok) {
			incomplet ||= lu.tropDeCas === true;
			continue;
		}
		if (premier !== null && !memesBilans(lu.bilan, premier)) return true;
		premier ??= lu.bilan;
		compares++;
	}
	return incomplet || compares < 2 ? null : false;
}

/** Jugement dès qu'un des deux programmes tire au hasard : bilans comparés, essai par essai. */
function jugerAvecHasard(
	reponse: string,
	attendu: string,
	essais: readonly number[],
	niveau: NiveauCalcul
): VerdictCalcul {
	const reference = lireBilansCalcul(attendu, essais, niveau);
	if (!reference.ok || reference.bilans.some(bilanMuet)) return { juste: false };
	const eleve = lireBilansCalcul(reponse, essais, niveau);
	if (!eleve.ok) return { juste: false, message: eleve.message };
	if (eleve.bilans.every(bilanMuet)) return { juste: false, message: RIEN_AFFICHE };
	if (!eleve.bilans.every((bilan, i) => memesBilans(bilan, reference.bilans[i]))) {
		// Un même bilan sert à plusieurs essais : il n'est regardé qu'une fois
		const eleveFixe = [...new Set(eleve.bilans)].every(bilanSansHasard);
		const referenceFixe = [...new Set(reference.bilans)].every(bilanSansHasard);
		if (eleveFixe && !referenceFixe) {
			return { juste: false, message: tireAuHasard(reponse) ? TOUJOURS_PAREIL : MANQUE_LE_HASARD };
		}
		if (referenceFixe && !eleveFixe) return { juste: false, message: HASARD_EN_TROP };
		return { juste: false };
	}
	if (dependDuNombre(attendu, niveau) === true && dependDuNombre(reponse, niveau) === false) {
		return { juste: false, message: PROGRAMME_CONSTANT };
	}
	return { juste: true };
}

/**
 * Le programme affiche-t-il des choses différentes selon le nombre choisi ? Mesuré sur les
 * nombres témoins (`ESSAIS_PAR_DEFAUT`) ; un témoin où le programme s'arrête sur une erreur est
 * ignoré. null : programme illisible, ou moins de deux témoins utilisables (on ne sait pas).
 * Témoins fixes et connus : un polynôme construit pour s'annuler sur chacun tromperait la mesure
 * (cas d'école, pas d'élève).
 */
export function dependDuNombre(texte: string, niveau: NiveauCalcul = '5e'): boolean | null {
	const lu = texteVersEtatCalcul(texte);
	if (!lu.ok) return null;
	if (tireAuHasard(texte)) return bilanDependDuNombre(texte, niveau);
	const sorties: number[][] = [];
	for (const temoin of ESSAIS_PAR_DEFAUT) {
		const resultat = executerCalcul(lu.etat, temoin, niveau);
		if (resultat.ok) sorties.push(resultat.affichages);
	}
	if (sorties.length < 2) return null;
	return sorties.some((s) => !memesAffichages(s, sorties[0]));
}

/**
 * Juge le programme de l'élève contre le programme attendu, avec les blocs du niveau de la
 * question (5e par défaut : un bloc au-dessus est refusé). Ne lève jamais.
 */
export function jugerProgrammeCalcul(
	reponse: string,
	attendu: string,
	essais: readonly number[],
	niveau: NiveauCalcul = '5e'
): VerdictCalcul {
	if (reponse.trim() === '' || essais.length === 0) return { juste: false };
	if (tireAuHasard(attendu) || tireAuHasard(reponse)) {
		return jugerAvecHasard(reponse, attendu, essais, niveau);
	}
	// Un attendu qui ne marche pas, ou n'affiche rien, est refusé à la publication ; ici,
	// jamais juste
	const reference = lireProgrammeCalcul(attendu, essais, niveau);
	if (!reference.ok || reference.sorties.some((s) => s.length === 0)) return { juste: false };
	const eleve = lireProgrammeCalcul(reponse, essais, niveau);
	if (!eleve.ok) return { juste: false, message: eleve.message };
	if (eleve.sorties.every((s) => s.length === 0)) return { juste: false, message: RIEN_AFFICHE };
	if (!eleve.sorties.every((s, i) => memesAffichages(s, reference.sorties[i]))) {
		return { juste: false };
	}
	// Mêmes affichages sur les essais : encore faut-il dépendre du nombre si l'attendu en dépend
	if (dependDuNombre(attendu, niveau) === true && dependDuNombre(reponse, niveau) === false) {
		return { juste: false, message: PROGRAMME_CONSTANT };
	}
	return { juste: true };
}

/** Nombre d'essai écrit : signe (− ou -), entier ou décimal (virgule ou point). */
const NOMBRE_ESSAI = /^[-−]?\d+(?:[.,]\d+)?$/;

/**
 * Lit une liste de nombres d'essai (`-3 ; 0 ; 2,5`) : de 1 à `ESSAIS_MAX` nombres distincts.
 * Rend les nombres, ou le message pour l'auteur.
 */
export function lireEssais(
	texte: string
): { ok: true; essais: number[] } | { ok: false; message: string } {
	const morceaux = texte.split(';').map((m) => m.trim());
	if (morceaux.length === 1 && morceaux[0] === '') {
		return { ok: false, message: 'aucun nombre (ex. -3 ; 0 ; 2,5)' };
	}
	if (morceaux.length > ESSAIS_MAX) return { ok: false, message: `${ESSAIS_MAX} nombres au plus` };
	const essais: number[] = [];
	for (const morceau of morceaux) {
		if (!NOMBRE_ESSAI.test(morceau)) {
			return { ok: false, message: `« ${morceau} » n’est pas un nombre (ex. -3 ; 0 ; 2,5)` };
		}
		const n = Number(morceau.replace('−', '-').replace(',', '.'));
		if (essais.some((e) => e === n)) return { ok: false, message: `${morceau} donné deux fois` };
		essais.push(n);
	}
	return { ok: true, essais };
}

/** Écrit une liste de nombres d'essai, relisible par `lireEssais`. */
export function ecrireEssais(essais: readonly number[]): string {
	return essais.map(ecrireNombreCalcul).join(' ; ');
}
