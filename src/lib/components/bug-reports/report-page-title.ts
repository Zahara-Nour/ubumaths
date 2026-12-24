/**
 * Nom de la page dans le titre d'un signalement
 * =============================================
 *
 * ⚠️ Le titre d'une page à paramètre peut porter le nom d'un élève (« Suivi de … », « Carnet de
 * liaison — … ») : il survivrait à l'effacement de son compte. Il n'est donc repris que pour une
 * page sans paramètre ; sinon, on donne l'adresse générique de la page (`/dashboard/classes/[id]`).
 */

const MAX_LENGTH = 500;

/** `routeId` : `page.route.id`, `null` sur une adresse inconnue (page 404, titre fixe). */
export function reportPageTitle(documentTitle: string, routeId: string | null): string {
	if (routeId?.includes('[')) {
		return routeId.replace(/\/\([^)]+\)/g, '').slice(0, MAX_LENGTH);
	}
	return documentTitle.replace(/\s*[|–-]\s*Chiphre$/, '').slice(0, MAX_LENGTH);
}
