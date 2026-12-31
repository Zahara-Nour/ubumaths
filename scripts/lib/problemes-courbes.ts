/**
 * Problèmes des blocs ```courbe d'un texte
 * ========================================
 *
 * Erreurs et avertissements que l'auteur voit sous le graphique : ceux du parseur
 * (`courbe-parser`) et ceux du dessin (`courbe-scene` : termes ou points hors de la fenêtre…).
 * Lu par `scripts/questions/sonde-courbes.ts`.
 */

import { findCourbeBlocks, parseCourbe } from '../../src/lib/ubumark/parser/courbe-parser';
import type { CourbeIssue } from '../../src/lib/ubumark/types/courbe';
import { buildCourbeScene } from '../../src/lib/ubumark/utils/courbe-scene';
import { lignesASonder } from './lignes-a-sonder';

export interface ProblemesCourbes {
	/** Nombre de blocs ```courbe lus */
	blocs: number;
	problemes: CourbeIssue[];
}

/** Une valeur, ou une liste de valeurs (« 3, 4, 5… ») : elle change d'un tirage à l'autre */
const VALEURS = /[−-]?\d+(?:[.,]\d+)?(?:(?:, | et | à )[−-]?\d+(?:[.,]\d+)?)*(?:, )?…?/g;

/** Le même défaut sur deux tirages a la même clé : seules les valeurs du message changent */
export function cleDuProbleme(p: CourbeIssue): string {
	return `${p.message} [${p.content ?? ''}]`.replace(VALEURS, '#');
}

export function problemesDesCourbes(texte: string): ProblemesCourbes {
	const lignes = lignesASonder(texte);
	const blocs = findCourbeBlocks(lignes);
	const problemes = blocs.flatMap((b) => {
		const bloc = parseCourbe(lignes, b.startIndex, b.endIndex);
		// Bloc en erreur : pas de dessin
		const dessin = bloc.spec ? buildCourbeScene(bloc.spec).warnings : [];
		return [...bloc.errors, ...bloc.warnings, ...dessin];
	});
	return { blocs: blocs.length, problemes };
}
