/**
 * Onglet ouvert à l'arrivée sur « Mes Bataillons » (liste des classes du prof).
 *
 * `?classe=<id>` ouvre la classe demandée si elle est dans la liste ; sinon, ou sans
 * paramètre, la première classe. Sert aux captures de la doc (`pnpm doc:captures`), qui
 * doivent viser une classe fictive, et à tout lien qui veut ouvrir une classe précise.
 */
export function initialClassTab(
	classIds: readonly string[],
	requested: string | null
): string | undefined {
	if (requested && classIds.includes(requested)) return requested;
	return classIds[0];
}
