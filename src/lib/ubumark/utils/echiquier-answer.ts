/**
 * Réponse d'un échiquier à construire (bloc ```echiquier, `construire: oui`)
 * =========================================================================
 *
 * Réponse de l'élève : le tableau qu'il a construit, en JSON — ses en-têtes de lignes et de
 * colonnes dans SON ordre, et la donnée posée dans chaque case ('' : rien de choisi) :
 *
 *   `{"lignes":["prix total","prix unitaire"],"colonnes":["pommes"],"cases":[["?"],["3 €/kg"]]}`
 *
 * Réponse attendue (`expectedAnswer` de la case) : le tableau de l'auteur, même forme.
 *
 * Le juge ne regarde pas l'ordre (Q3 de la phase 0) : juste si les en-têtes sont les mêmes
 * (comparés sans les majuscules ni les espaces en trop) et si chaque donnée est dans la case
 * qui croise sa ligne et sa colonne, les cases vides de l'auteur laissées vides.
 *
 * @module ubumark/utils/echiquier-answer
 */

import { cleEchiquier } from '../parser/echiquier-parser';
import type { EchiquierSpec } from '../types/echiquier';

// ============================================================================
// TYPES
// ============================================================================

/** Un tableau : en-têtes et données (réponse de l'élève ou attendue) */
export interface TableauEchiquier {
	lignes: string[];
	colonnes: string[];
	/** `cases[ligne][colonne]`, '' : case vide */
	cases: string[][];
}

export interface VerdictEchiquier {
	juste: boolean;
	/** Pourquoi c'est faux, pour l'élève ; absent pour une attente illisible */
	message?: string;
	/** Rangs (dans le tableau de l'élève) des lignes et colonnes qui ne servent pas */
	lignesFausses: number[];
	colonnesFausses: number[];
	/** Cases fausses de l'élève, `[ligne, colonne]` */
	casesFausses: [number, number][];
}

// ============================================================================
// CONSTANTES
// ============================================================================

export const ECHIQUIER_INCOMPLET = 'Choisis un en-tête pour chaque ligne et chaque colonne.';
export const ECHIQUIER_ILLISIBLE = 'Ton tableau ne se lit pas : recommence-le.';

/** Le tableau de départ de l'élève : une ligne, une colonne, rien de choisi */
export const TABLEAU_VIDE: TableauEchiquier = { lignes: [''], colonnes: [''], cases: [['']] };

// ============================================================================
// LECTURE ET ÉCRITURE
// ============================================================================

const estTexte = (x: unknown): x is string => typeof x === 'string';
const estListe = (v: unknown): v is string[] => Array.isArray(v) && v.every(estTexte);

/** Un tableau lu depuis du JSON ; null s'il n'a pas la forme écrite par `ecrireTableau` */
function lireTableau(texte: string): TableauEchiquier | null {
	let lu: unknown;
	try {
		lu = JSON.parse(texte);
	} catch {
		return null;
	}
	if (typeof lu !== 'object' || lu === null) return null;
	const o = lu as Record<string, unknown>;
	if (!estListe(o.lignes) || !estListe(o.colonnes)) return null;
	if (!Array.isArray(o.cases) || !o.cases.every(estListe)) return null;
	const cases = o.cases as string[][];
	const lignes = o.lignes;
	const colonnes = o.colonnes;
	// Cases manquantes lues vides : le tableau a toujours la taille de ses en-têtes
	return {
		lignes,
		colonnes,
		cases: lignes.map((_, l) => colonnes.map((__, c) => cases[l]?.[c] ?? ''))
	};
}

/** Tableau en texte (réponse de la case) */
export function ecrireTableau(tableau: TableauEchiquier): string {
	return JSON.stringify({
		lignes: tableau.lignes,
		colonnes: tableau.colonnes,
		cases: tableau.cases
	});
}

/** Lit la réponse de l'élève ; '' : le tableau de départ ; null si elle est illisible */
export function lireReponseEchiquier(texte: string): TableauEchiquier | null {
	if (texte.trim() === '') return TABLEAU_VIDE;
	return lireTableau(texte);
}

/** Réponse attendue d'un échiquier à construire : le tableau de l'auteur */
export function expectedEchiquierAnswer(spec: EchiquierSpec): string {
	return ecrireTableau({ lignes: spec.lignes, colonnes: spec.colonnes, cases: spec.cases });
}

/** Lit une réponse attendue ; null si elle n'a pas la forme écrite par `expectedEchiquierAnswer` */
export function readExpectedEchiquierAnswer(expected: string): TableauEchiquier | null {
	const lu = lireTableau(expected);
	return lu !== null && lu.lignes.length > 0 && lu.colonnes.length > 0 ? lu : null;
}

/** Le tableau de départ, sans rien de choisi ? (réponse vide) */
export function tableauVide(tableau: TableauEchiquier): boolean {
	return (
		tableau.lignes.every((t) => t.trim() === '') &&
		tableau.colonnes.every((t) => t.trim() === '') &&
		tableau.cases.flat().every((t) => t.trim() === '')
	);
}

// ============================================================================
// JUGE
// ============================================================================

const guillemets = (t: string) => `« ${t} »`;

/** « La ligne « durée » ne sert pas. » ; « Les lignes « a » et « b » ne servent pas. » */
function phraseEnTrop(quoi: 'ligne' | 'colonne', noms: string[]): string {
	if (noms.length === 1) return `La ${quoi} ${guillemets(noms[0])} ne sert pas.`;
	return `Les ${quoi}s ${liste(noms)} ne servent pas.`;
}

/** « Il manque la ligne « masse ». » */
function phraseManque(quoi: 'ligne' | 'colonne', noms: string[]): string {
	if (noms.length === 1) return `Il manque la ${quoi} ${guillemets(noms[0])}.`;
	return `Il manque les ${quoi}s ${liste(noms)}.`;
}

function liste(noms: string[]): string {
	const g = noms.map(guillemets);
	return g.length === 1 ? g[0] : `${g.slice(0, -1).join(', ')} et ${g[g.length - 1]}`;
}

/** Verdict du tableau de l'élève ; une réponse attendue illisible n'est jamais juste. */
export function echiquierAnswerVerdict(userAnswer: string, expected: string): VerdictEchiquier {
	const rien = { lignesFausses: [], colonnesFausses: [], casesFausses: [] };
	const attendu = readExpectedEchiquierAnswer(expected);
	if (attendu === null) return { juste: false, ...rien };
	const eleve = lireReponseEchiquier(userAnswer);
	if (eleve === null) return { juste: false, message: ECHIQUIER_ILLISIBLE, ...rien };
	if ([...eleve.lignes, ...eleve.colonnes].some((t) => t.trim() === '')) {
		return { juste: false, message: ECHIQUIER_INCOMPLET, ...rien };
	}

	const cles = (t: readonly string[]) => t.map(cleEchiquier);
	const [lE, cE, lA, cA] = [eleve.lignes, eleve.colonnes, attendu.lignes, attendu.colonnes].map(
		cles
	);
	// Un en-tête choisi deux fois : le second est en trop
	const enTrop = (eleveCles: string[], attenduCles: string[]) =>
		eleveCles.flatMap((cle, i) =>
			!attenduCles.includes(cle) || eleveCles.indexOf(cle) !== i ? [i] : []
		);
	const lignesFausses = enTrop(lE, lA);
	const colonnesFausses = enTrop(cE, cA);
	const lignesManquantes = attendu.lignes.filter((_, i) => !lE.includes(lA[i]));
	const colonnesManquantes = attendu.colonnes.filter((_, i) => !cE.includes(cA[i]));

	if (
		lignesFausses.length > 0 ||
		colonnesFausses.length > 0 ||
		lignesManquantes.length > 0 ||
		colonnesManquantes.length > 0
	) {
		const phrases = [
			...(lignesFausses.length > 0
				? [
						phraseEnTrop(
							'ligne',
							lignesFausses.map((i) => eleve.lignes[i])
						)
					]
				: []),
			...(colonnesFausses.length > 0
				? [
						phraseEnTrop(
							'colonne',
							colonnesFausses.map((i) => eleve.colonnes[i])
						)
					]
				: []),
			...(lignesManquantes.length > 0 ? [phraseManque('ligne', lignesManquantes)] : []),
			...(colonnesManquantes.length > 0 ? [phraseManque('colonne', colonnesManquantes)] : [])
		];
		return {
			juste: false,
			message: phrases.join(' '),
			lignesFausses,
			colonnesFausses,
			casesFausses: []
		};
	}

	// Mêmes en-têtes : chaque case de l'élève contre celle de l'auteur au même croisement
	const casesFausses: [number, number][] = [];
	eleve.cases.forEach((ligne, l) =>
		ligne.forEach((donnee, c) => {
			const attendue = attendu.cases[lA.indexOf(lE[l])]?.[cA.indexOf(cE[c])] ?? '';
			if (cleEchiquier(donnee) !== cleEchiquier(attendue)) casesFausses.push([l, c]);
		})
	);
	if (casesFausses.length === 0) return { juste: true, ...rien };
	const n = casesFausses.length;
	return {
		juste: false,
		message:
			n === 1
				? `Les en-têtes sont justes, mais la case ${guillemets(eleve.lignes[casesFausses[0][0]])} – ${guillemets(eleve.colonnes[casesFausses[0][1]])} n'est pas la bonne.`
				: `Les en-têtes sont justes, mais ${n} cases ne sont pas les bonnes.`,
		lignesFausses: [],
		colonnesFausses: [],
		casesFausses
	};
}

export function isEchiquierAnswerCorrect(userAnswer: string, expected: string): boolean {
	return echiquierAnswerVerdict(userAnswer, expected).juste;
}
