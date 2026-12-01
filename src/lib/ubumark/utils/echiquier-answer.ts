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
 * Griser (PR 2, `griser:`) : la réponse dit aussi les rangs des lignes et colonnes grisées
 * (`"lignesGrises":[1],"colonnesGrises":[0]`, absents : rien de grisé). Quand l'attendue en a,
 * le tableau juste doit aussi avoir le même grisage (comparé par en-tête, pas par rang) ;
 * un tableau faux reçoit son message, le grisage n'est pas jugé.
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
	/** Rangs des lignes grisées ; absent : le geste n'est pas demandé (ou rien de grisé) */
	lignesGrises?: number[];
	/** Rangs des colonnes grisées */
	colonnesGrises?: number[];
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
	/** Rangs des lignes et colonnes au grisage faux (à griser, ou grisées à tort) ; vides
	 * tant que le tableau lui-même est faux */
	lignesGrisFausses: number[];
	colonnesGrisFausses: number[];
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

/** Rangs grisés lus : entiers dans le tableau, sans doublon, triés ; absent si pas une liste */
function lireRangs(v: unknown, taille: number): number[] | undefined {
	if (!Array.isArray(v)) return undefined;
	const rangs = v.filter(
		(r): r is number => Number.isInteger(r) && (r as number) >= 0 && (r as number) < taille
	);
	return [...new Set(rangs)].sort((a, b) => a - b);
}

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
	const lignesGrises = lireRangs(o.lignesGrises, lignes.length);
	const colonnesGrises = lireRangs(o.colonnesGrises, colonnes.length);
	return {
		lignes,
		colonnes,
		cases: lignes.map((_, l) => colonnes.map((__, c) => cases[l]?.[c] ?? '')),
		...(lignesGrises === undefined ? {} : { lignesGrises }),
		...(colonnesGrises === undefined ? {} : { colonnesGrises })
	};
}

/** Tableau en texte (réponse de la case) */
export function ecrireTableau(tableau: TableauEchiquier): string {
	return JSON.stringify({
		lignes: tableau.lignes,
		colonnes: tableau.colonnes,
		cases: tableau.cases,
		...(tableau.lignesGrises === undefined ? {} : { lignesGrises: tableau.lignesGrises }),
		...(tableau.colonnesGrises === undefined ? {} : { colonnesGrises: tableau.colonnesGrises })
	});
}

/** Lit la réponse de l'élève ; '' : le tableau de départ ; null si elle est illisible */
export function lireReponseEchiquier(texte: string): TableauEchiquier | null {
	if (texte.trim() === '') return TABLEAU_VIDE;
	return lireTableau(texte);
}

/** Réponse attendue d'un échiquier à construire : le tableau de l'auteur */
export function expectedEchiquierAnswer(spec: EchiquierSpec): string {
	return ecrireTableau(tableauDeLAuteur(spec));
}

/** Le tableau de l'auteur, avec les rangs à griser quand `griser:` est écrit */
export function tableauDeLAuteur(spec: EchiquierSpec): TableauEchiquier {
	const tableau = { lignes: spec.lignes, colonnes: spec.colonnes, cases: spec.cases };
	if (!spec.griser) return tableau;
	return { ...tableau, ...rangsGrises(spec) };
}

/** Rangs des lignes et colonnes à griser du tableau de l'auteur */
export function rangsGrises(spec: EchiquierSpec): {
	lignesGrises: number[];
	colonnesGrises: number[];
} {
	const rangs = (entetes: string[], grises: string[]) =>
		entetes.flatMap((t, i) => (grises.some((g) => cleEchiquier(g) === cleEchiquier(t)) ? [i] : []));
	return {
		lignesGrises: rangs(spec.lignes, spec.lignesGrises),
		colonnesGrises: rangs(spec.colonnes, spec.colonnesGrises)
	};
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

/** « la colonne « poires » ne sert pas : grise-la » ; « les lignes … servent : ne les grise pas » */
function phraseGris(quoi: 'ligne' | 'colonne', noms: string[], aGriser: boolean): string {
	const un = noms.length === 1;
	const sujet = un ? `la ${quoi} ${guillemets(noms[0])}` : `les ${quoi}s ${liste(noms)}`;
	if (aGriser) return `${sujet} ${un ? 'ne sert pas : grise-la' : 'ne servent pas : grise-les'}`;
	return `${sujet} ${un ? 'sert : ne la grise pas' : 'servent : ne les grise pas'}`;
}

const majuscule = (t: string) => t.charAt(0).toUpperCase() + t.slice(1);

/**
 * Le grisage d'un tableau juste contre celui de l'auteur (comparés par en-tête) : rangs faux
 * chez l'élève, et le message ; null s'il est juste
 */
function verdictGris(
	eleve: TableauEchiquier,
	attendu: TableauEchiquier
): { message: string; lignesGrisFausses: number[]; colonnesGrisFausses: number[] } | null {
	const cles = (entetes: string[], rangs: number[] | undefined) =>
		new Set((rangs ?? []).map((r) => cleEchiquier(entetes[r] ?? '')));
	const fausses = (entetes: string[], eleveRangs?: number[], attenduCles?: Set<string>) => {
		const grises = new Set(eleveRangs ?? []);
		return entetes.flatMap((t, i) =>
			grises.has(i) !== (attenduCles?.has(cleEchiquier(t)) ?? false) ? [i] : []
		);
	};
	const lA = cles(attendu.lignes, attendu.lignesGrises);
	const cA = cles(attendu.colonnes, attendu.colonnesGrises);
	const lignesGrisFausses = fausses(eleve.lignes, eleve.lignesGrises, lA);
	const colonnesGrisFausses = fausses(eleve.colonnes, eleve.colonnesGrises, cA);
	if (lignesGrisFausses.length === 0 && colonnesGrisFausses.length === 0) return null;

	const lignesE = new Set(eleve.lignesGrises ?? []);
	const colonnesE = new Set(eleve.colonnesGrises ?? []);
	const noms = (entetes: string[], rangs: number[], grisees: Set<number>, aGriser: boolean) =>
		rangs.filter((r) => grisees.has(r) !== aGriser).map((r) => entetes[r]);
	const morceaux: string[] = [];
	// D'abord ce qui manque (à griser), puis ce qui est grisé à tort ; lignes avant colonnes
	for (const aGriser of [true, false]) {
		const l = noms(eleve.lignes, lignesGrisFausses, lignesE, aGriser);
		const c = noms(eleve.colonnes, colonnesGrisFausses, colonnesE, aGriser);
		if (l.length > 0) morceaux.push(phraseGris('ligne', l, aGriser));
		if (c.length > 0) morceaux.push(phraseGris('colonne', c, aGriser));
	}
	const [premier, ...suite] = morceaux;
	const message = [
		`Ton tableau est juste, mais ${premier}.`,
		...suite.map((m) => `${majuscule(m)}.`)
	].join(' ');
	return { message, lignesGrisFausses, colonnesGrisFausses };
}

/** Verdict du tableau de l'élève ; une réponse attendue illisible n'est jamais juste. */
export function echiquierAnswerVerdict(userAnswer: string, expected: string): VerdictEchiquier {
	const rien = {
		lignesFausses: [],
		colonnesFausses: [],
		casesFausses: [],
		lignesGrisFausses: [],
		colonnesGrisFausses: []
	};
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
			...rien,
			juste: false,
			message: phrases.join(' '),
			lignesFausses,
			colonnesFausses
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
	if (casesFausses.length === 0) {
		// Tableau juste : le grisage, s'il est demandé (rangs dans l'attendue)
		const gris = attendu.lignesGrises === undefined ? null : verdictGris(eleve, attendu);
		if (gris === null) return { juste: true, ...rien };
		return { ...rien, juste: false, ...gris };
	}
	const n = casesFausses.length;
	return {
		...rien,
		juste: false,
		message:
			n === 1
				? `Les en-têtes sont justes, mais la case ${guillemets(eleve.lignes[casesFausses[0][0]])} – ${guillemets(eleve.colonnes[casesFausses[0][1]])} n'est pas la bonne.`
				: `Les en-têtes sont justes, mais ${n} cases ne sont pas les bonnes.`,
		casesFausses
	};
}

export function isEchiquierAnswerCorrect(userAnswer: string, expected: string): boolean {
	return echiquierAnswerVerdict(userAnswer, expected).juste;
}
