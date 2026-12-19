/**
 * Blocs figés d'un exercice Blocs (journal `blockly-playground`, Q5) : dans le programme de
 * départ, le prof fige des blocs que l'élève ne peut ni déplacer, ni modifier, ni supprimer ; il
 * complète autour.
 *
 * Un bloc figé porte les trois drapeaux de Blockly (`deletable`, `movable`, `editable` à faux),
 * sérialisés dans l'état : ce que le prof voit est ce que l'élève reçoit, et la vérification du
 * serveur (`figesIntacts`) les reconnaît à `deletable: false`.
 *
 * Le menu « Figer ce bloc » / « Libérer ce bloc » n'apparaît que dans les espaces de travail
 * déclarés par `permettreDeFiger` (le programme de départ du formulaire du prof).
 */

import * as Blockly from 'blockly';

// =============================================================================
// Constantes
// =============================================================================

const ID_MENU = 'chiphre_figer_bloc';

/** Classe CSS d'un bloc figé (contour en pointillés). */
export const CLASSE_FIGE = 'chiphre-bloc-fige';

// =============================================================================
// Variables
// =============================================================================

/** Espaces où le prof peut figer, et ce qu'il faut faire après (enregistrer l'état). */
const espacesFigeables = new WeakMap<Blockly.Workspace, () => void>();

// =============================================================================
// Fonctions
// =============================================================================

export function estFige(bloc: Blockly.Block): boolean {
	return !bloc.isOwnDeletable();
}

/** Contour du bloc figé, à refaire après un chargement (le SVG ne garde pas la classe). */
function marquer(bloc: Blockly.BlockSvg): void {
	bloc.getSvgRoot().classList.toggle(CLASSE_FIGE, estFige(bloc));
}

/** Marque les blocs figés d'un espace (après `load` ou un changement). */
export function marquerFiges(espace: Blockly.WorkspaceSvg): void {
	for (const bloc of espace.getAllBlocks(false)) marquer(bloc);
}

export function figerBloc(bloc: Blockly.BlockSvg, fige: boolean): void {
	bloc.setDeletable(!fige);
	bloc.setMovable(!fige);
	bloc.setEditable(!fige);
	marquer(bloc);
}

/** Fige ou libère tous les blocs de l'espace (boutons « Tout figer » / « Tout libérer »). */
export function figerTout(espace: Blockly.WorkspaceSvg, fige: boolean): void {
	for (const bloc of espace.getAllBlocks(false)) {
		if (!bloc.isShadow()) figerBloc(bloc, fige);
	}
	espacesFigeables.get(espace)?.();
}

function enregistrerMenu(): void {
	if (Blockly.ContextMenuRegistry.registry.getItem(ID_MENU)) return;
	Blockly.ContextMenuRegistry.registry.register({
		id: ID_MENU,
		scopeType: Blockly.ContextMenuRegistry.ScopeType.BLOCK,
		weight: 0,
		displayText: (scope) =>
			scope.block && estFige(scope.block) ? 'Libérer ce bloc' : 'Figer ce bloc',
		preconditionFn: (scope) =>
			scope.block && !scope.block.isShadow() && espacesFigeables.has(scope.block.workspace)
				? 'enabled'
				: 'hidden',
		callback: (scope) => {
			const bloc = scope.block;
			if (!bloc) return;
			figerBloc(bloc, !estFige(bloc));
			espacesFigeables.get(bloc.workspace)?.();
		}
	});
}

/**
 * Ajoute « Figer ce bloc » au menu des blocs de cet espace. Changer les drapeaux ne lève aucun
 * événement de Blockly : `apres` est appelé pour que l'état gardé suive. Rend de quoi retirer.
 */
export function permettreDeFiger(espace: Blockly.WorkspaceSvg, apres: () => void): () => void {
	enregistrerMenu();
	espacesFigeables.set(espace, apres);
	return () => espacesFigeables.delete(espace);
}
