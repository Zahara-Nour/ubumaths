/**
 * Réponse d'une formule de tableur (bloc ```tableur d'une question)
 * =================================================================
 *
 * Une case par cellule `?`. Réponse de l'élève : sa formule, telle qu'il l'a tapée
 * (`= a2 × 2`). Réponse attendue (`expectedAnswer` de la case) : JSON de la cellule jugée, des
 * cellules écrites de la grille et des formules de l'auteur (`expectedTableurAnswer`) — le
 * juge n'a pas besoin du bloc, que l'énoncé masqué d'une évaluation ne dit plus en entier.
 *
 * Juge (`jugerFormuleTableur`) : la formule de l'élève et celle de l'auteur sont calculées
 * par le tableur de l'Atelier sur la grille affichée, puis sur `TABLEUR_ESSAIS` grilles où
 * toutes les cellules nombres changent ; mêmes valeurs partout → juste. Les autres cellules
 * `?` qu'elle cite prennent les valeurs justes (la formule de l'auteur) : une erreur ailleurs
 * ne rend pas cette case fausse.
 *
 * @module ubumark/utils/tableur-answer
 */

import type { CellValue } from '#lib/atelier/formula';
import type { TableurSpec } from '../types/tableur';
import {
	calculerFeuille,
	cellulesCitees,
	citeDesCellules,
	ecrireValeur,
	estFormule,
	formuleTableur,
	grillesEssais,
	memeValeur,
	nombreDe
} from './tableur-moteur';

// ============================================================================
// TYPES
// ============================================================================

/** Ce que le juge sait d'une case : la cellule, la grille écrite, les formules de l'auteur */
export interface TableurAttendu {
	/** La cellule jugée (`B2`) */
	cible: string;
	/** Texte des cellules écrites (nombres et mots), hors cellules `?` */
	cellules: Record<string, string>;
	/** La formule de l'auteur de chaque cellule `?` */
	attendus: Record<string, string>;
}

/** Une grille du juge : la grille affichée (rang 0), puis les grilles d'essai */
export interface EssaiTableur {
	rang: number;
	/** Les cellules nombres dont dépend la formule de l'auteur, et leur texte dans cette grille */
	cellules: { adresse: string; texte: string }[];
	/** Ce que donne la formule de l'élève (`14`, `7/3`) ; null : elle ne se calcule pas */
	eleve: string | null;
	/** Ce que donne la formule de l'auteur */
	attendu: string;
	juste: boolean;
}

export interface VerdictTableur {
	juste: boolean;
	/** Pourquoi c'est faux, pour l'élève */
	message?: string;
	/** Les grilles calculées (vide : formule absente ou sans `=`) */
	essais: EssaiTableur[];
}

// ============================================================================
// MESSAGES
// ============================================================================

export const TABLEUR_AUCUNE_FORMULE = 'Tu n’as écrit aucune formule.';
export const TABLEUR_SANS_EGAL = 'Une formule commence par =.';
export const TABLEUR_PROPRE_CELLULE = 'Ta formule utilise sa propre cellule.';
const NE_DONNE_RIEN = 'Ta formule ne donne rien.';
/** Longueur maximale d'une formule tapée (le champ la borne aussi, `maxlength`) */
export const TABLEUR_FORMULE_MAX = 200;
export const TABLEUR_TROP_LONGUE = `Ta formule est trop longue : ${TABLEUR_FORMULE_MAX} caractères au plus.`;
/** Une formule qui n'est qu'un texte : `="admis"` */
const MOT_SEUL = /^=\s*"([^"]*)"\s*$/;
const CELLULES_NOMMEES_MAX = 3;

// ============================================================================
// ATTENDU
// ============================================================================

/** Réponse attendue de la case de la cellule `cible` (formules de l'auteur toutes connues) */
export function expectedTableurAnswer(spec: TableurSpec, cible: string): string {
	const attendus: Record<string, string> = {};
	for (const adresse of spec.cases) attendus[adresse] = spec.attendus[adresse] ?? '';
	return JSON.stringify({ cible, cellules: spec.cellules, attendus });
}

function estTexteParCle(valeur: unknown): valeur is Record<string, string> {
	return (
		typeof valeur === 'object' &&
		valeur !== null &&
		!Array.isArray(valeur) &&
		Object.values(valeur).every((v) => typeof v === 'string')
	);
}

/** Lit une réponse attendue ; null si elle n'a pas la forme écrite par `expectedTableurAnswer` */
export function readExpectedTableurAnswer(expected: string): TableurAttendu | null {
	let lu: unknown;
	try {
		lu = JSON.parse(expected);
	} catch {
		return null;
	}
	if (typeof lu !== 'object' || lu === null) return null;
	const { cible, cellules, attendus } = lu as Record<string, unknown>;
	if (typeof cible !== 'string' || !estTexteParCle(cellules) || !estTexteParCle(attendus)) {
		return null;
	}
	if (!estFormule(attendus[cible] ?? '')) return null;
	return { cible, cellules, attendus };
}

/** La formule de l'auteur d'une case (le corrigé, `expectedAnswerLatex`) */
export function formuleAttendueTableur(expected: string): string | null {
	const lu = readExpectedTableurAnswer(expected);
	return lu === null ? null : lu.attendus[lu.cible];
}

// ============================================================================
// JUGE
// ============================================================================

/** La feuille d'une grille : ses cellules, les formules de l'auteur, la formule jugée dans la cible */
function feuille(
	grille: Readonly<Record<string, string>>,
	attendu: TableurAttendu,
	formule: string
): Map<string, string> {
	const textes = new Map(Object.entries(grille));
	for (const [adresse, reference] of Object.entries(attendu.attendus)) {
		textes.set(adresse, formuleTableur(reference));
	}
	textes.set(attendu.cible, formule);
	return textes;
}

/**
 * Les cellules nombres dont dépend la formule de l'auteur de la cible, en passant par les
 * autres cellules `?` qu'elle cite ; dans l'ordre de la grille.
 */
export function cellulesUtiles(attendu: TableurAttendu): string[] {
	const grille = [...Object.keys(attendu.cellules), ...Object.keys(attendu.attendus)].sort(
		compareAdresses
	);
	const utiles = new Set<string>();
	const vues = new Set<string>();
	const visiter = (adresse: string) => {
		if (vues.has(adresse)) return;
		vues.add(adresse);
		for (const citee of cellulesCitees(attendu.attendus[adresse] ?? '', grille)) {
			if (citee in attendu.attendus) visiter(citee);
			else if (nombreDe(attendu.cellules[citee] ?? '') !== null) utiles.add(citee);
		}
	};
	visiter(attendu.cible);
	return grille.filter((adresse) => utiles.has(adresse));
}

/** Ordre de lecture d'une feuille : ligne par ligne, de gauche à droite */
export function compareAdresses(a: string, b: string): number {
	const [, ca, la] = /^([A-Z]+)(\d+)$/.exec(a) ?? ['', a, '0'];
	const [, cb, lb] = /^([A-Z]+)(\d+)$/.exec(b) ?? ['', b, '0'];
	return Number(la) - Number(lb) || ca.localeCompare(cb);
}

/** « si A2 vaut 3 », « si A2 vaut 3 et B2 vaut 5 », ou « si les nombres changent » */
function siLesNombres(cellules: EssaiTableur['cellules']): string {
	if (cellules.length === 0 || cellules.length > CELLULES_NOMMEES_MAX) {
		return 'si les nombres changent';
	}
	const dits = cellules.map((c) => `${c.adresse} vaut ${c.texte}`);
	const fin = dits.pop();
	return `si ${dits.length > 0 ? `${dits.join(', ')} et ${fin}` : fin}`;
}

/** Pourquoi une valeur de l'élève ne se compare pas : la phrase pour lui, ou null */
function probleme(valeur: CellValue | undefined): string | null {
	if (valeur === undefined) return NE_DONNE_RIEN;
	if (valeur.kind === 'error') {
		return valeur.label === 'cycle' ? TABLEUR_PROPRE_CELLULE : valeur.message;
	}
	if (valeur.kind === 'empty') {
		const vide = /^(\S+) est vide\.$/.exec(valeur.message ?? '');
		return vide ? `La cellule ${vide[1]} est vide.` : NE_DONNE_RIEN;
	}
	return null;
}

const majuscule = (texte: string) => texte.charAt(0).toUpperCase() + texte.slice(1);

/** Le verdict de la formule de l'élève pour la case décrite par `attendu` */
export function jugerFormuleTableur(reponse: string, attendu: TableurAttendu): VerdictTableur {
	const texte = reponse.trim();
	if (texte === '') return { juste: false, message: TABLEUR_AUCUNE_FORMULE, essais: [] };
	if (!estFormule(texte)) return { juste: false, message: TABLEUR_SANS_EGAL, essais: [] };
	if (texte.length > TABLEUR_FORMULE_MAX) {
		return { juste: false, message: TABLEUR_TROP_LONGUE, essais: [] };
	}

	const formule = formuleTableur(texte);
	const reference = formuleTableur(attendu.attendus[attendu.cible]);
	const utiles = cellulesUtiles(attendu);
	const grilles = [
		attendu.cellules,
		...grillesEssais(attendu.cellules, Object.values(attendu.attendus))
	];
	// `="admis"` : le tableur refuse un texte seul (hors SI) ; c'est une formule constante,
	// jugée comme `=14`
	const motSeul = MOT_SEUL.exec(formule);

	const essais: EssaiTableur[] = [];
	/** Valeurs de l'élève, rang par rang (les problèmes se disent depuis elles) */
	const valeursEleve: (CellValue | undefined)[] = [];
	for (const [rang, grille] of grilles.entries()) {
		const valeurReference = calculerFeuille(feuille(grille, attendu, reference)).get(attendu.cible);
		const comparable = valeurReference?.kind === 'number' || valeurReference?.kind === 'word';
		// Grille affichée sans valeur juste : rien à attendre (le parseur l'empêche)
		if (!comparable) {
			if (rang === 0) return { juste: false, essais: [] };
			continue;
		}
		const valeurEleve: CellValue | undefined = motSeul
			? { kind: 'word', text: motSeul[1] }
			: calculerFeuille(feuille(grille, attendu, formule)).get(attendu.cible);
		valeursEleve.push(valeurEleve);
		essais.push({
			rang,
			cellules: utiles.map((adresse) => ({ adresse, texte: grille[adresse] ?? '' })),
			eleve: probleme(valeurEleve) === null ? ecrireValeur(valeurEleve) : null,
			attendu: ecrireValeur(valeurReference),
			juste: memeValeur(valeurEleve, valeurReference)
		});
	}

	// La grille affichée d'abord : la formule ne se calcule pas, ou ne donne pas la valeur
	const ici = essais[0];
	const problemeIci = probleme(valeursEleve[0]);
	if (problemeIci !== null) return { juste: false, message: problemeIci, essais };
	if (!ici.juste) {
		return {
			juste: false,
			message: `Ta formule donne ${ici.eleve} au lieu de ${ici.attendu}.`,
			essais
		};
	}

	// Puis les grilles d'essai
	const fausse = essais.findIndex((essai) => !essai.juste);
	if (fausse < 0) return { juste: true, essais };
	const essai = essais[fausse];
	const si = siLesNombres(essai.cellules);
	const problemeEssai = probleme(valeursEleve[fausse]);
	if (problemeEssai !== null) {
		return {
			juste: false,
			message: `${majuscule(si)}, ta formule ne se calcule pas : ${problemeEssai}`,
			essais
		};
	}
	if (!citeDesCellules(formule)) {
		return {
			juste: false,
			message: `Ta formule donne ${ici.eleve} ici, mais ${si}, elle donne encore ${essai.eleve} au lieu de ${essai.attendu}. Une formule doit utiliser les cellules.`,
			essais
		};
	}
	return {
		juste: false,
		message: `${majuscule(si)}, ta formule donne ${essai.eleve} au lieu de ${essai.attendu}.`,
		essais
	};
}

/** Verdict de la formule de l'élève ; une réponse attendue illisible n'est jamais juste */
export function tableurAnswerVerdict(userAnswer: string, expected: string): VerdictTableur {
	const lu = readExpectedTableurAnswer(expected);
	if (lu === null) return { juste: false, essais: [] };
	return jugerFormuleTableur(userAnswer, lu);
}

export function isTableurAnswerCorrect(userAnswer: string, expected: string): boolean {
	return tableurAnswerVerdict(userAnswer, expected).juste;
}
