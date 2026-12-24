/**
 * Thèmes d'exercice (ADR 0058)
 * ============================
 *
 * Un thème dit de quoi parle un exercice (« Logarithme », « Convexité ») :
 * liste fermée, à part de l'arbre, plusieurs par exercice. Les nœuds de
 * l'exercice PROPOSENT des thèmes d'après la correspondance (dépliée en base,
 * une ligne par nœud) ; le prof coche. Le filtre ne lit que les thèmes choisis.
 *
 * Fonctions pures, sans import : partagées par le serveur et la page.
 */

// ============================================================================
// Types
// ============================================================================

export interface ExerciseThemeGroup {
	id: string;
	key: string;
	name: string;
	position: number;
}

export interface ExerciseTheme {
	id: string;
	key: string;
	name: string;
	group_id: string;
	position: number;
	archived: boolean;
}

/** Un thème choisi, tel que le lisent l'affichage et le PDF d'un exercice. */
export interface ExerciseThemeRef {
	name: string;
	/** Clé du groupe (`matrices`, `graphes`…) : décide du sens de `AB` (Q-J) */
	group_key: string;
}

/** Une ligne de la correspondance thème ↔ nœud. */
export interface ThemeNodeLink {
	theme_id: string;
	node_id: string;
}

export interface ThemeCatalog {
	groups: ExerciseThemeGroup[];
	themes: ExerciseTheme[];
	links: ThemeNodeLink[];
}

/** Un thème proposé, et le nombre de nœuds de l'exercice qui le proposent. */
export interface ThemeProposal {
	theme_id: string;
	count: number;
}

// ============================================================================
// Constantes
// ============================================================================

/** Sans nœud dans la correspondance : proposé par règle (voir `proposeThemes`). */
export const NO_COORDINATES_THEME_KEY = 'geometrie-sans-coordonnees';
const WITH_COORDINATES_THEME_KEY = 'geometrie-avec-coordonnees';

/** Branche de l'arbre dont les nœuds sont les « nœuds de géométrie » de la règle. */
export const GEOMETRY_BRANCH_NAME = 'Géométrie';

// ============================================================================
// Fonctions
// ============================================================================

/**
 * Identifiants des nœuds rangés sous la branche `branchName` (branche exclue).
 * `nodes` : l'arbre actif, chaque nœud avec son parent.
 */
export function nodesUnderBranch(
	nodes: readonly { id: string; parent_id: string | null; name: string }[],
	branchName: string
): Set<string> {
	const parentOf = new Map(nodes.map((n) => [n.id, n.parent_id]));
	const root = nodes.find((n) => n.parent_id === null && n.name === branchName);
	const under = new Set<string>();
	if (!root) return under;
	for (const node of nodes) {
		let parent = parentOf.get(node.id) ?? null;
		while (parent !== null) {
			if (parent === root.id) {
				under.add(node.id);
				break;
			}
			parent = parentOf.get(parent) ?? null;
		}
	}
	return under;
}

/**
 * Thèmes proposés par les nœuds d'un exercice, du plus fréquent au moins
 * fréquent (puis dans l'ordre des groupes et des thèmes). Jamais un thème
 * archivé.
 *
 * Règle « Géométrie sans coordonnées » (table validée, 2026-12-21) : proposée
 * quand l'exercice a des nœuds de géométrie (`geometryNodeIds` : ceux de la
 * branche Géométrie de l'arbre ; la géométrie des complexes et des matrices
 * propose « avec coordonnées » par la correspondance, décision de David du
 * 2026-12-21) et qu'aucun de ses nœuds ne propose
 * « Géométrie avec coordonnées » ; sa fréquence est le nombre de nœuds de
 * géométrie.
 */
export function proposeThemes(
	nodeIds: readonly string[],
	catalog: ThemeCatalog,
	geometryNodeIds: ReadonlySet<string>
): ThemeProposal[] {
	const themesById = new Map(catalog.themes.map((t) => [t.id, t]));
	const groupsById = new Map(catalog.groups.map((g) => [g.id, g]));
	const nodes = new Set(nodeIds);

	const counts = new Map<string, number>();
	let withCoordinates = false;

	for (const link of catalog.links) {
		if (!nodes.has(link.node_id)) continue;
		const theme = themesById.get(link.theme_id);
		if (!theme) continue;
		if (theme.key === WITH_COORDINATES_THEME_KEY) withCoordinates = true;
		if (theme.archived) continue;
		counts.set(theme.id, (counts.get(theme.id) ?? 0) + 1);
	}

	const geometryNodes = [...nodes].filter((id) => geometryNodeIds.has(id));
	if (geometryNodes.length > 0 && !withCoordinates) {
		const noCoordinates = catalog.themes.find((t) => t.key === NO_COORDINATES_THEME_KEY);
		if (noCoordinates && !noCoordinates.archived) {
			counts.set(noCoordinates.id, geometryNodes.length);
		}
	}

	const rank = (themeId: string): [number, number] => {
		const theme = themesById.get(themeId);
		const group = theme ? groupsById.get(theme.group_id) : undefined;
		return [group?.position ?? 0, theme?.position ?? 0];
	};

	return [...counts.entries()]
		.map(([theme_id, count]) => ({ theme_id, count }))
		.sort((a, b) => {
			if (a.count !== b.count) return b.count - a.count;
			const [ga, ta] = rank(a.theme_id);
			const [gb, tb] = rank(b.theme_id);
			return ga - gb || ta - tb;
		});
}

/**
 * Thèmes choisis qu'aucun nœud de l'exercice ne propose : signalés, pas
 * refusés. Rien à signaler quand l'exercice n'a aucune proposition (sans nœud,
 * toute la liste reste choisissable).
 */
export function unmatchedThemeIds(
	selected: readonly string[],
	proposals: readonly ThemeProposal[]
): string[] {
	if (proposals.length === 0) return [];
	const proposed = new Set(proposals.map((p) => p.theme_id));
	return selected.filter((id) => !proposed.has(id));
}

/**
 * Cases cochées à l'ouverture : les thèmes enregistrés ; s'il n'y en a aucun,
 * TOUS les thèmes proposés (David, 2026-12-21), à enregistrer par le prof.
 */
export function initialThemeSelection(
	saved: readonly string[],
	proposals: readonly ThemeProposal[]
): { selected: string[]; fromProposals: boolean } {
	if (saved.length > 0) return { selected: [...saved], fromProposals: false };
	if (proposals.length === 0) return { selected: [], fromProposals: false };
	return { selected: proposals.map((p) => p.theme_id), fromProposals: true };
}

/** Les thèmes d'identifiants donnés, tels que les lisent `exerciseCapitalPairs` et le PDF. */
export function themeRefsOf(
	ids: readonly string[],
	themes: readonly ExerciseTheme[],
	groups: readonly ExerciseThemeGroup[]
): ExerciseThemeRef[] {
	const groupKeys = new Map(groups.map((g) => [g.id, g.key]));
	return themes
		.filter((t) => ids.includes(t.id))
		.map((t) => ({ name: t.name, group_key: groupKeys.get(t.group_id) ?? '' }));
}
