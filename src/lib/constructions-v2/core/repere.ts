/**
 * Directive `@repere` : une construction n'affiche ni grille, ni axes, ni les projections
 * pointillées d'un point libre, sauf si son script écrit `@repere` (décision de David,
 * 2026-12-09, chantier constructions-bibliotheque). Le lecteur lit la directive ici ; à
 * l'exécution elle ne fait rien (`executor.ts`, `handleDirective` l'ignore).
 */
import { parseDsl } from '#lib/geometry-core/dsl/index.ts';

// Constantes
export const REPERE_DIRECTIVE = 'repere';

// Functions
/** Vrai si une instruction du premier niveau du script est `@repere`. Script invalide : faux. */
export function scriptWantsRepere(script: string): boolean {
	try {
		return parseDsl(script).statements.some(
			(statement) => statement.kind === 'directive' && statement.name === REPERE_DIRECTIVE
		);
	} catch {
		return false;
	}
}
