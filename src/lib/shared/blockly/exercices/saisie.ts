/**
 * Saisie d'un exercice Blocs par le prof (journal `blockly-playground`, PR 2c) : ce qu'il tape
 * dans le formulaire (valeurs de départ, lignes attendues) ↔ la configuration, et les phrases que
 * l'élève lit (valeurs d'un cas, exigences).
 *
 * Écriture d'une valeur :
 *   - nombre : `4`, `-2,5` ou `0.75` ;
 *   - vrai / faux : `vrai`, `faux` ;
 *   - texte : tel quel (`bonjour`), ou entre guillemets pour un texte qui se lirait autrement
 *     (`"4"`, `"vrai"`, `""`) ;
 *   - liste : entre crochets, éléments séparés par `;` (`[1; 2,5; chat]`), ou par `,` s'il n'y a
 *     aucun `;` (`[1, 2, 3.5]`, le point est alors le séparateur décimal) ; pas de liste dans une
 *     liste (le schéma de la configuration n'en accepte pas).
 *
 * Sans dépendance à Blockly.
 */

import type { ExigencesExercice, ValeurDeDepart } from './configuration';
import { nomDuBloc } from './configuration';

// =============================================================================
// Types
// =============================================================================

type Scalaire = number | string | boolean;

export type LectureValeur = { ok: true; valeur: ValeurDeDepart } | { ok: false; message: string };

type LectureScalaire = { ok: true; valeur: Scalaire } | { ok: false; message: string };

// =============================================================================
// Constantes
// =============================================================================

const NOMBRE = /^-?\d+(?:[.,]\d+)?$/;

const GUILLEMETS: readonly (readonly [string, string])[] = [
	['"', '"'],
	['«', '»'],
	['“', '”']
];

// =============================================================================
// Fonctions — lecture
// =============================================================================

function entreGuillemets(texte: string): string | null {
	for (const [ouvrant, fermant] of GUILLEMETS) {
		if (texte.length >= 2 && texte.startsWith(ouvrant) && texte.endsWith(fermant)) {
			return texte.slice(ouvrant.length, texte.length - fermant.length).trim();
		}
	}
	return null;
}

function lireScalaire(brut: string): LectureScalaire {
	const texte = brut.trim();
	if (texte === '') return { ok: false, message: 'Écris une valeur.' };
	const cite = entreGuillemets(texte);
	if (cite !== null) return { ok: true, valeur: cite };
	if (NOMBRE.test(texte)) {
		const n = Number(texte.replace(',', '.'));
		if (!Number.isFinite(n)) return { ok: false, message: `${texte} : nombre trop grand.` };
		return { ok: true, valeur: n };
	}
	const minuscules = texte.toLowerCase();
	if (minuscules === 'vrai') return { ok: true, valeur: true };
	if (minuscules === 'faux') return { ok: true, valeur: false };
	if (texte.startsWith('[')) {
		return { ok: false, message: 'Pas de liste dans une liste.' };
	}
	return { ok: true, valeur: texte };
}

/** Lit une valeur de départ tapée par le prof (règles en tête du module). */
export function lireValeur(brut: string): LectureValeur {
	const texte = brut.trim();
	if (texte.startsWith('[') && texte.endsWith(']')) {
		const dedans = texte.slice(1, -1).trim();
		if (dedans === '') return { ok: true, valeur: [] };
		const separateur = dedans.includes(';') ? ';' : ',';
		const elements: Scalaire[] = [];
		for (const morceau of dedans.split(separateur)) {
			const lu = lireScalaire(morceau);
			if (!lu.ok) return lu;
			elements.push(lu.valeur);
		}
		return { ok: true, valeur: elements };
	}
	return lireScalaire(texte);
}

/** Lignes attendues dans la console : une par ligne ; le saut de ligne final ne compte pas. */
export function lireAffichages(texte: string): string[] {
	if (texte === '') return [];
	const lignes = texte.replace(/\r\n?/g, '\n').split('\n');
	if (lignes.at(-1) === '') lignes.pop();
	return lignes;
}

// =============================================================================
// Fonctions — écriture
// =============================================================================

function ecrireNombre(n: number): string {
	return String(n).replace('.', ',');
}

function ecrireScalaire(valeur: Scalaire): string {
	if (typeof valeur === 'number') return ecrireNombre(valeur);
	if (typeof valeur === 'boolean') return valeur ? 'vrai' : 'faux';
	// Texte qui se relirait autrement (nombre, vrai, crochet, guillemet, espaces au bord) : cité
	const relu = lireScalaire(valeur);
	const intact = relu.ok && relu.valeur === valeur && !valeur.includes(';');
	return intact ? valeur : `"${valeur}"`;
}

/** Réécrit une valeur de départ pour le formulaire ; `lireValeur` la relit à l'identique. */
export function ecrireValeur(valeur: ValeurDeDepart): string {
	if (Array.isArray(valeur)) return `[${valeur.map(ecrireScalaire).join('; ')}]`;
	return ecrireScalaire(valeur);
}

export function ecrireAffichages(lignes: readonly string[]): string {
	return lignes.join('\n');
}

// =============================================================================
// Fonctions — phrases pour l'élève
// =============================================================================

function montrer(valeur: ValeurDeDepart): string {
	if (Array.isArray(valeur)) return `[${valeur.map(montrer).join('; ')}]`;
	if (typeof valeur === 'string') return `« ${valeur} »`;
	return ecrireScalaire(valeur);
}

/** « n = 4, mot = « chat » » : les valeurs d'un cas, pour le menu de « Lancer » et le verdict. */
export function resumeDesValeurs(valeurs: Readonly<Record<string, ValeurDeDepart>>): string {
	const paires = Object.entries(valeurs);
	if (paires.length === 0) return 'sans valeur de départ';
	return paires.map(([nom, valeur]) => `${nom} = ${montrer(valeur)}`).join(', ');
}

/** Exigences de l'exercice, en phrases courtes pour l'élève (avant qu'il vérifie). */
export function exigencesEnPhrases(exigences: ExigencesExercice): string[] {
	const phrases: string[] = [];
	if (exigences.boucle) phrases.push('Utilise une boucle.');
	if (exigences.condition) phrases.push('Utilise une condition (« si »).');
	if (exigences.blocsMax !== null) phrases.push(`Au plus ${exigences.blocsMax} blocs.`);
	if (exigences.blocsInterdits.length > 0) {
		// Deux types peuvent porter le même nom (« répéter … fois ») : un nom, une fois
		const noms = [...new Set(exigences.blocsInterdits.map(nomDuBloc))];
		phrases.push(`Sans les blocs : ${noms.map((nom) => `« ${nom} »`).join(', ')}.`);
	}
	return phrases;
}
