/**
 * Ce que la conduite d'une ligne (`calcul.ts`) demande à l'outil qui la lance
 * (registre-reference, étape D, PR D1 ; ADR 0048, troisième étage).
 *
 * L'Atelier le fournit (ses cartes, son historique, son tracé) ; `pnpm math`
 * aussi, sur sa mémoire des objets nue (`math-terminal/session.ts`). La
 * conduite est ainsi UNE : la même ligne reçoit la même réponse dans les deux
 * outils. Ce module ne charge rien : un type seulement.
 */

import type { DefinitionHolder } from '#lib/object-memory/definition.ts';
import type { FigureHolder } from '#lib/object-memory/figure-line.ts';
import type { Created, ObjectMemory, Refused, Updated } from '#lib/object-memory/object-memory.ts';
import type { Provenance } from '#lib/atelier/parse.ts';
import type { Atelier } from '#lib/atelier/atelier.svelte.ts';
import type { DomainMode } from '#lib/atelier/domain-mode.ts';

// =============================================================================
// Types
// =============================================================================

/** L'outil devant la conduite : qui range, qui garde la mémoire, ce qu'il montre. */
export interface CalcHolder extends DefinitionHolder, FigureHolder {
	/** La mémoire des objets : le contexte de calcul, les mesures, la dernière réponse. */
	readonly memory: ObjectMemory;
	/**
	 * L'Atelier lui-même, quand c'est lui qui conduit : ce qui écrit dans la grille
	 * ou pose une carte (`.tabuler`, `.relever`, la carte `f⁻¹`). Absent sans écran.
	 */
	readonly screen?: Atelier;
	/** Celle de `DefinitionHolder`, qui accepte aussi l'appel de `FigureHolder`. */
	update(
		name: string,
		definition: string,
		provenance?: Provenance,
		letter?: string,
		interval?: string | null
	): Updated | Refused;
	/** Garder les simplifications qui changent le domaine, ou les dire (réglage de l'Atelier). */
	readonly domainMode: DomainMode;
	/** Montrer (ou non) un objet sur le graphique ; absent sans écran. */
	setPlotted?(name: string, plotted: boolean, withList?: string): void;
	/** La carte de la dérivée de `name` (`f′`), comme le bouton « Dériver » ; absent sans écran. */
	createDerivative?(name: string): Created | Refused;
	rememberLaw(variable: string, head: string): void;
	lawOf(variable: string): string | undefined;
	approximateNames(): ReadonlySet<string>;
	angleQuantities(): ReadonlySet<string>;
}
