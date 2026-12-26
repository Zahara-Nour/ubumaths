/**
 * Bloc ```schema-barres — un nombre écrit dans le schéma
 * ======================================================
 *
 * Les nombres d'une case viennent de l'auteur (`?2.5`), de la réponse attendue
 * (`2{,}5`, `58\,578` en LaTeX) ou de la saisie MathLive de l'élève : le schéma
 * les écrit à la française, en texte simple (un `<text>` SVG ou Typst ne lit pas
 * le LaTeX).
 *
 * @module ubumark/utils/schema-barres-number
 */

/** `2{,}5` → `2,5` ; `58\,578` → `58 578` ; `2.5` → `2,5` ; accolades retirées */
export function schemaBarresNumberText(raw: string): string {
	return raw
		.replace(/\{,\}/g, ',')
		.replace(/\\[,;: ]/g, ' ')
		.replace(/\\!/g, '')
		.replace(/[{}]/g, '')
		.replace(/(\d)\.(\d)/g, '$1,$2')
		.trim();
}
