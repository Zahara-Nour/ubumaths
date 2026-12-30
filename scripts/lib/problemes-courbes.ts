/**
 * Problèmes des blocs ```courbe d'un texte
 * ========================================
 *
 * Erreurs et avertissements que l'élève verrait sous le graphique : ceux du parseur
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
