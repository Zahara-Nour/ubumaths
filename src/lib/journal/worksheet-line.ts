/**
 * La ligne qu'écrit « Ajouter au cahier de texte » (page d'une fiche, d'un exercice Blocs)
 * ======================================================================================
 *
 * ADR 0053 (Q5) ; mon-travail PR 3, point 4. La ligne cite la fiche seule (« fait »
 * automatique) ; le texte en plus du prof la rend mixte (l'élève coche).
 *
 * Le texte d'une ligne est de l'ubumark (texte, références `[[…]]`, formules), pas du HTML :
 * le lecteur ubumark l'échappe à l'affichage.
 *
 * Fonctions pures, sans base, lues par le dialogue comme par le serveur.
 *
 * @module journal/worksheet-line
 */

// ============================================================================
// CONSTANTS
// ============================================================================

/** Ce qu'une référence `[[worksheet:…|libellé]]` ne supporte pas dans son libellé. */
const LABEL_BREAKERS = /[[\]|]/g;

/** Libellé d'une fiche sans titre. */
const UNTITLED = 'Fiche';

/** Libellé d'un exercice Blocs sans titre. */
const UNTITLED_BLOCKLY = 'Exercice Blocs';

/** Libellé d'un exercice sans titre. */
const UNTITLED_EXERCISE = 'Exercice';
const UNTITLED_PYTHON_EXERCISE = 'Exercice Python';
const UNTITLED_SERIES = 'Série';
const UNTITLED_CONSTRUCTION = 'Construction';

/** Libellé d'un contrôle sans titre. */
const UNTITLED_ASSESSMENT = 'Contrôle';

/** Longueur maximale du texte en plus (même ordre que les lignes du cahier). */
export const MAX_EXTRA_TEXT = 1000;

// ============================================================================
// FUNCTIONS
// ============================================================================

/** Le libellé de la référence : le titre de la fiche, sans ce qui casserait la référence. */
export function worksheetReferenceLabel(title: string | null | undefined): string {
	const label = (title ?? '').replace(LABEL_BREAKERS, ' ').replace(/\s+/g, ' ').trim();
	return label || UNTITLED;
}

/**
 * Le texte de la ligne : la référence de la fiche, puis, à la ligne, le texte en plus du
 * prof (lignes vides et espaces de bord retirés).
 */
export function worksheetLineContent(
	worksheetId: string,
	title: string | null | undefined,
	extraText = ''
): string {
	return citationLine(
		`[[worksheet:${worksheetId.toLowerCase()}|${worksheetReferenceLabel(title)}]]`,
		extraText
	);
}

/**
 * La ligne d'un exercice Blocs (mon-travail PR 4) : sa référence, puis le texte en plus du prof.
 */
export function blocklyLineContent(
	exerciseId: string,
	title: string | null | undefined,
	extraText = ''
): string {
	const label = (title ?? '').replace(LABEL_BREAKERS, ' ').replace(/\s+/g, ' ').trim();
	return citationLine(
		`[[blockly_exercise:${exerciseId.toLowerCase()}|${label || UNTITLED_BLOCKLY}]]`,
		extraText
	);
}

/**
 * La ligne d'un contrôle (mon-travail PR 6) : sa référence (id de l'ÉVALUATION), puis le texte
 * en plus du prof.
 */
export function assessmentLineContent(
	evaluationId: string,
	title: string | null | undefined,
	extraText = ''
): string {
	const label = (title ?? '').replace(LABEL_BREAKERS, ' ').replace(/\s+/g, ' ').trim();
	return citationLine(
		`[[assessment:${evaluationId.toLowerCase()}|${label || UNTITLED_ASSESSMENT}]]`,
		extraText
	);
}

/** La ligne d'un exercice (mon-travail PR 8) : sa référence, puis le texte en plus du prof. */
export function exerciseLineContent(
	exerciseId: string,
	title: string | null | undefined,
	extraText = ''
): string {
	const label = (title ?? '').replace(LABEL_BREAKERS, ' ').replace(/\s+/g, ' ').trim();
	return citationLine(
		`[[exercise:${exerciseId.toLowerCase()}|${label || UNTITLED_EXERCISE}]]`,
		extraText
	);
}

/** La ligne d'un exercice Python (mon-travail PR 9) : sa référence, puis le texte en plus du prof. */
export function pythonExerciseLineContent(
	exerciseId: string,
	title: string | null | undefined,
	extraText = ''
): string {
	const label = (title ?? '').replace(LABEL_BREAKERS, ' ').replace(/\s+/g, ' ').trim();
	return citationLine(
		`[[python_exercise:${exerciseId.toLowerCase()}|${label || UNTITLED_PYTHON_EXERCISE}]]`,
		extraText
	);
}

/** La ligne d'une série (mon-travail PR 10) : sa référence, puis le texte en plus du prof. */
export function seriesLineContent(
	seriesId: string,
	title: string | null | undefined,
	extraText = ''
): string {
	const label = (title ?? '').replace(LABEL_BREAKERS, ' ').replace(/\s+/g, ' ').trim();
	return citationLine(
		`[[series:${seriesId.toLowerCase()}|${label || UNTITLED_SERIES}]]`,
		extraText
	);
}

/** La ligne d'une construction (mon-travail PR 11) : sa référence, puis le texte en plus du prof. */
export function constructionLineContent(
	constructionId: string,
	title: string | null | undefined,
	extraText = ''
): string {
	const label = (title ?? '').replace(LABEL_BREAKERS, ' ').replace(/\s+/g, ' ').trim();
	return citationLine(
		`[[construction:${constructionId.toLowerCase()}|${label || UNTITLED_CONSTRUCTION}]]`,
		extraText
	);
}

/** La référence, puis, à la ligne, le texte en plus (lignes vides et espaces de bord retirés). */
function citationLine(reference: string, extraText: string): string {
	const extra = extraText
		.split(/\r?\n/)
		.map((line) => line.trim())
		.filter((line) => line !== '')
		.join('\n');
	return extra ? `${reference}\n${extra}` : reference;
}
