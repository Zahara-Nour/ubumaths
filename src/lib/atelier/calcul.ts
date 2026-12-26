/**
 * Atelier — la vue Calcul, ce qui n'appartient qu'à l'Atelier
 *
 * La conduite d'une ligne est commune aux outils (`#lib/conduite/line.ts`) :
 * l'Atelier, la calculatrice et `pnpm math` donnent la même réponse à la même
 * ligne. Ce module garde ce qui demande l'Atelier lui-même : sa session (avec
 * sa grille et ses cartes) et la réponse que montre la carte d'une mesure.
 *
 * @module atelier/calcul
 */

import type { Atelier } from './atelier.svelte';
import type { MathNode } from '#lib/mathAST/types.ts';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput, type LineSession } from '#lib/conduite/line.ts';

// =============================================================================
// Types
// =============================================================================

/** La session de la vue Calcul : l'Atelier lui-même, avec sa grille et ses cartes. */
export interface CalcSession extends LineSession {
	readonly atelier: Atelier;
}

// =============================================================================
// Variables
// =============================================================================

/** Une session de calcul par atelier, pour les cartes (`valueAnswerOf`). */
const cardSessions = new WeakMap<Atelier, CalcSession>();

/**
 * Ce que Calcul répond quand on tape le nom de cette valeur — la carte d'une
 * mesure l'affiche tel quel : une seule source de vérité (revue de la PR 2).
 * `null` si Calcul refuse.
 */
export function valueAnswerOf(
	atelier: Atelier,
	name: string
): {
	readonly text: string;
	readonly latex: string;
	/** La valeur approchée que Calcul propose à côté (`≈ 1,4142`), en texte. */
	readonly approximate?: string;
	/** La même valeur en décimal, quand elle l'est exactement (`17/5` → `3{,}4`), en LaTeX. */
	readonly decimalLatex?: string;
	/** L'arbre de la réponse, pour la dire en clair (`√2` plutôt que `sqrt(2)`). */
	readonly ast?: MathNode;
} | null {
	let session = cardSessions.get(atelier);
	if (session === undefined) {
		session = { atelier, engine: new WebReplEngine(), seed: () => 1, quiet: true };
		cardSessions.set(atelier, session);
	}
	// Le mode de la console (exact / décimal) : la carte le lit dans la mémoire, par le
	// contexte de calcul, et dit ce que dit Calcul (PR C9a)
	const result = runInput(session, name);
	if (result.kind !== 'calcul') return null;
	// « Valeur approchée » : `\approx 1{,}4142`, ou `= 3{,}4` quand le décimal est exact
	const alternative = result.alternative?.label === 'Valeur approchée' ? result.alternative : null;
	const shown = alternative?.latex.replace(/^\\approx\s*/, '').trim() ?? '';
	const exactDecimal = shown.startsWith('=');
	return {
		text: result.output,
		latex: result.latex ?? result.output,
		...(result.ast !== undefined && { ast: result.ast }),
		...(alternative !== null && exactDecimal && { decimalLatex: shown.slice(1).trim() }),
		...(alternative !== null && !exactDecimal && { approximate: `≈ ${plainApproximate(shown)}` })
	};
}

/**
 * Une valeur approchée en clair, depuis son LaTeX : `1{,}4142~\mathrm{cm}` →
 * `1,4142 cm`, `36{,}87~{}^{\circ}` → `36,87°` (revue de #1630 : le LaTeX
 * brut s'affichait).
 */
function plainApproximate(latex: string): string {
	return (
		latex
			.replace(/\{,\}/g, ',')
			// Chiffres groupés (`12\,345`, V341) : l'espace fine insécable du texte
			.replace(/(?<=\d)\\,(?=\d)/g, '\u202f')
			.replace(/~?\{\}\^\{\\circ\}/g, '°')
			.replace(/~\\(?:mathrm|text)\{([^{}]*)\}/g, ' $1')
			.replace(/\^2/g, '²')
			.replace(/\^3/g, '³')
	);
}
