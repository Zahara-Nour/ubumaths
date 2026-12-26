/**
 * Écrire la probabilité d'une poignée — contexte des composants markdown
 * =====================================================================
 *
 * Les poignées de l'aire (chantier lois-post-bac, L1g ; phase 0 § 6g, Q-G-2
 * tranchée par David le 2026-12-06) : le bouton « Écrire » ajoute en bas de
 * l'historique la probabilité trouvée (`P(1,25 ⩽ Y ⩽ 2)`), comme tapée. Seul
 * l'Atelier fournit ce contexte ; ailleurs, pas de bouton.
 *
 * @module components/markdown/law-writer
 */

import { getContext, hasContext, setContext } from 'svelte';

const LAW_WRITER_KEY = Symbol('markdown-law-writer');

export interface LawWriter {
	/**
	 * La loi retenue de `variable` est-elle encore celle de la ligne (`head`) ?
	 * Sinon `P(…)` tapé lirait une autre loi : pas de bouton.
	 */
	canWrite(variable: string, head: string): boolean;
	/** Ajouter la ligne en bas de l'historique, comme tapée */
	write(line: string): void;
}

/** L'Atelier : les descendants peuvent écrire une probabilité dans l'historique. */
export function provideLawWriter(writer: LawWriter): void {
	setContext<LawWriter>(LAW_WRITER_KEY, writer);
}

/** Celui qui écrit les probabilités, ou null hors de l'Atelier. */
export function readLawWriter(): LawWriter | null {
	return hasContext(LAW_WRITER_KEY) ? getContext<LawWriter>(LAW_WRITER_KEY) : null;
}
