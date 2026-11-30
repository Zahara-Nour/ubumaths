/**
 * Un bloc dans un élément d'associer demande-t-il quelque chose à l'élève ?
 * =========================================================================
 *
 * Un élément d'un ```associer peut contenir un bloc d'affichage (outil 27). Un bloc
 * qui porte une case (droite graduée à `placer:`, horloge à régler, barres à
 * construire, tableau à compléter…) n'y a pas sa place : l'élève répond déjà par le
 * geste d'associer. Chaque bloc est reconnu par la fonction qui, au générateur, lui
 * ouvre une case (`assign-blank-indices.ts`) : la même règle aux deux endroits.
 *
 * La courbe a sa propre garde, avec son message (`placer:`, `tracer:`), dans le parseur.
 * Les tableaux statistiques (`effectifs`, `tableau-croise`, `loi`) acceptent des cellules `?`,
 * mais le générateur ne leur ouvre aucune case : rien à chercher pour eux ici.
 *
 * @module ubumark/parser/associer-item-gesture
 */

import { findBuildCollections } from './collection-parser';
import { findBuildMonnaies } from './monnaie-parser';
import { findLinesToPlace } from './number-line-parser';
import { findHorlogesToPlace } from './horloge-parser';
import { findBarsToPlace, findBoxPlotsToPlace } from './stat-chart-parser';
import { findPartagesToColorier } from './partage-parser';
import { findCubesToBuild, findPatronsToBuild, findSolidesToBuild } from './espace-parser';
import { findTrigCirclesToPlace } from './trig-circle-parser';
import { findSchemasBarresACompleter } from './schema-barres-parser';
import { findVariationsToFill } from './variation-table-parser';

// Constantes
export const ASSOCIER_ITEM_GESTURE_MESSAGE =
	'un bloc dans un élément ne doit rien demander à l’élève (pas de case dedans)';

/** Les blocs à case d'un texte, un chercheur par sorte (hors courbe) */
const FINDERS: ((markdown: string) => readonly unknown[])[] = [
	findBuildCollections,
	findBuildMonnaies,
	findLinesToPlace,
	findHorlogesToPlace,
	findBarsToPlace,
	findBoxPlotsToPlace,
	findPartagesToColorier,
	findCubesToBuild,
	findPatronsToBuild,
	findSolidesToBuild,
	findTrigCirclesToPlace,
	findSchemasBarresACompleter,
	findVariationsToFill
];

// Functions
/** Le contenu d'un élément (retrait déjà retiré) contient-il un bloc à case ? */
export function associerItemAsksSomething(item: string): boolean {
	return FINDERS.some((find) => find(item).length > 0);
}
