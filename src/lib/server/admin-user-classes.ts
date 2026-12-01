/**
 * Classes d'un élève vues depuis l'admin
 * ======================================
 *
 * Retirer un élève d'une classe ARCHIVE son inscription (décision de David du
 * 2026-09-13 : garder la trace du passage), elle ne la supprime pas. Relire
 * toutes les inscriptions après un retrait remettait donc l'étiquette de la
 * classe quittée : l'admin croyait que le clic n'avait rien fait.
 *
 * Seules les inscriptions actives font les « classes de l'élève », comme dans
 * la recherche (`admin_search_users`).
 *
 * @module server/admin-user-classes
 */

// Types
export interface MembershipRow {
	class_id: string;
	status: string;
}

// Functions
/** Les classes où l'élève est inscrit aujourd'hui (inscriptions archivées écartées). */
export function activeClassIds(memberships: readonly MembershipRow[] | null | undefined): string[] {
	return (memberships ?? []).filter((m) => m.status === 'active').map((m) => m.class_id);
}
