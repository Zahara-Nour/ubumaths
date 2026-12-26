/**
 * Contenu du cahier de texte — format et aperçu
 * =============================================
 *
 * Le cahier de texte (`class_journal_entries.lesson_content`,
 * `journal_entry_homework.content`) est écrit en **ubumark** depuis le chantier
 * cahier-ubumark (décision de David du 2026-10-25). Avant, il l'était en HTML
 * (`bind:htmlValue` de TipTap) ; les lignes HTML ont été converties le
 * 2026-11-08 (migration 20261106164230) et la lecture HTML retirée ensuite.
 *
 * @module journal/content
 */

import { referencesToLabels } from '#lib/resources/references.ts';
import {
	ACTIVITY_KIND_LABELS,
	DETAIL_KIND_LABELS,
	parseActivityKind,
	parseCalloutKind,
	stripMarkdown
} from '#lib/ubumark/index.ts';

// Chevrons d'une ligne de citation (`> `, `> > `…)
const QUOTE_PREFIX_REGEX = /^\s*(?:>\s?)+/;
// Marqueur d'encadré en tête de ligne : `[!cours]`, `[!méthode]`…
const MARKER_REGEX = /^\[!([^\]\s]*)\]\s*/;

/**
 * Citations à plat pour un aperçu : chevrons retirés, marqueur d'encadré
 * remplacé par son étiquette (`> [!cours]` → `Cours :`). Mot inconnu : laissé
 * tel quel, comme à l'affichage.
 */
function flattenQuotes(content: string): string {
	return content
		.split('\n')
		.map((line) => {
			const prefix = line.match(QUOTE_PREFIX_REGEX);
			if (!prefix) return line;
			const rest = line.slice(prefix[0].length);
			const marker = rest.match(MARKER_REGEX);
			if (!marker) return rest;
			const activity = parseActivityKind(marker[1]);
			const callout = parseCalloutKind(marker[1]);
			const label = activity
				? ACTIVITY_KIND_LABELS[activity]
				: callout
					? DETAIL_KIND_LABELS[callout]
					: null;
			return label ? `${label} : ${rest.slice(marker[0].length)}` : rest;
		})
		.join('\n');
}

/**
 * Texte brut d'un contenu du cahier, pour les aperçus (grille de la semaine,
 * carte de travail) : ni marque markdown, les références réduites à
 * leur libellé.
 *
 * Les références passent AVANT `stripMarkdown` : un type comme
 * `worksheet_exercise` contient un tiret bas, que la règle de l'italique
 * prendrait pour une marque.
 *
 * `maxLength` : au-delà, le texte est coupé et suivi de « ... ».
 */
export function journalContentPreview(
	content: string | null | undefined,
	maxLength?: number
): string {
	if (!content) return '';
	const text = stripMarkdown(referencesToLabels(flattenQuotes(content)));
	const preview = text.replace(/\s+/g, ' ').trim();
	if (maxLength === undefined || preview.length <= maxLength) return preview;
	return preview.slice(0, maxLength).trimEnd() + '...';
}
