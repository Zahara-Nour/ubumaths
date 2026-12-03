/**
 * Adresse d'API de l'éditeur de fiche, pour la version affichée (ADR 0050)
 * =========================================================================
 *
 * Les routes d'écriture de l'éditeur visent la version de la fiche qu'il affiche (`?version=<id>`) ;
 * sans paramètre, la dernière. Une ligne ou une section d'une autre version y est refusée (404).
 *
 * @module worksheets/worksheet-version-url
 */

/** `path` avec `?version=<id>` (ou `&version=`) ; inchangée sans version */
export function worksheetApiUrl(path: string, worksheetVersionId?: string | null): string {
	if (!worksheetVersionId) return path;
	const separator = path.includes('?') ? '&' : '?';
	return `${path}${separator}version=${encodeURIComponent(worksheetVersionId)}`;
}
