/**
 * Thèmes proposés d'après les nœuds d'un exercice (ADR 0058, PR 2).
 */
import { describe, it, expect } from 'vitest';
import {
	proposeThemes,
	unmatchedThemeIds,
	initialThemeSelection,
	nodesUnderBranch,
	type ExerciseTheme,
	type ExerciseThemeGroup,
	type ThemeNodeLink
} from '../themes.ts';

// ============================================================================
// Décor
// ============================================================================

const groups: ExerciseThemeGroup[] = [
	{ id: 'g-analyse', key: 'analyse', name: 'Analyse', position: 1 },
	{ id: 'g-ou', key: 'geometrie-ou', name: 'Géométrie : où', position: 8 },
	{ id: 'g-avec', key: 'geometrie-avec-quoi', name: 'Géométrie : avec quoi', position: 9 },
	{ id: 'g-pour', key: 'geometrie-pour-quoi', name: 'Géométrie : pour faire quoi', position: 10 }
];

function theme(id: string, group_id: string, position: number, archived = false): ExerciseTheme {
	return { id, key: id, name: id, group_id, position, archived };
}

const themes: ExerciseTheme[] = [
	theme('derivation', 'g-analyse', 5),
	theme('optimisation', 'g-analyse', 6),
	theme('logarithme', 'g-analyse', 8),
	theme('convexite', 'g-analyse', 16),
	theme('ancien', 'g-analyse', 30, true),
	theme('geometrie-plane', 'g-ou', 1),
	theme('geometrie-espace', 'g-ou', 2),
	theme('geometrie-avec-coordonnees', 'g-avec', 1),
	theme('geometrie-sans-coordonnees', 'g-avec', 2),
	theme('geometrie-mesures', 'g-pour', 3)
];

const links: ThemeNodeLink[] = [
	{ theme_id: 'logarithme', node_id: 'ln-derivee' },
	{ theme_id: 'logarithme', node_id: 'ln-equations' },
	{ theme_id: 'logarithme', node_id: 'ln-courbe' },
	{ theme_id: 'convexite', node_id: 'inflexion' },
	{ theme_id: 'derivation', node_id: 'variations' },
	{ theme_id: 'optimisation', node_id: 'variations' },
	{ theme_id: 'ancien', node_id: 'ln-courbe' },
	{ theme_id: 'geometrie-plane', node_id: 'pythagore' },
	{ theme_id: 'geometrie-mesures', node_id: 'pythagore' },
	{ theme_id: 'geometrie-plane', node_id: 'milieu-distance' },
	{ theme_id: 'geometrie-avec-coordonnees', node_id: 'milieu-distance' },
	{ theme_id: 'geometrie-mesures', node_id: 'milieu-distance' },
	{ theme_id: 'geometrie-espace', node_id: 'solides' },
	// Complexes › Interprétation géométrique : un thème de géométrie, hors de la branche Géométrie
	{ theme_id: 'geometrie-plane', node_id: 'affixes-distances' }
];

/** Nœuds de la branche Géométrie de l'arbre. */
const geometryNodes = new Set(['pythagore', 'milieu-distance', 'solides']);

const catalog = { groups, themes, links };

// ============================================================================
// Tests
// ============================================================================

describe('proposeThemes', () => {
	it('propose les thèmes des nœuds, le plus fréquent d’abord', () => {
		const proposals = proposeThemes(
			['inflexion', 'ln-derivee', 'ln-equations', 'ln-courbe'],
			catalog,
			geometryNodes
		);
		expect(proposals).toEqual([
			{ theme_id: 'logarithme', count: 3 },
			{ theme_id: 'convexite', count: 1 }
		]);
	});

	it('à fréquence égale : ordre du groupe puis du thème', () => {
		const proposals = proposeThemes(['variations'], catalog, geometryNodes);
		expect(proposals.map((p) => p.theme_id)).toEqual(['derivation', 'optimisation']);
	});

	it('ne propose jamais un thème archivé', () => {
		const proposals = proposeThemes(['ln-courbe'], catalog, geometryNodes);
		expect(proposals.map((p) => p.theme_id)).toEqual(['logarithme']);
	});

	it('sans nœud, aucune proposition', () => {
		expect(proposeThemes([], catalog, geometryNodes)).toEqual([]);
	});

	it('un nœud inconnu de la correspondance ne propose rien', () => {
		expect(proposeThemes(['inconnu'], catalog, geometryNodes)).toEqual([]);
	});

	it('géométrie sans nœud « avec coordonnées » : propose « Géométrie sans coordonnées »', () => {
		const proposals = proposeThemes(['pythagore', 'solides'], catalog, geometryNodes);
		expect(proposals).toContainEqual({ theme_id: 'geometrie-sans-coordonnees', count: 2 });
	});

	it('géométrie avec un nœud « avec coordonnées » : pas de « sans coordonnées »', () => {
		const proposals = proposeThemes(['pythagore', 'milieu-distance'], catalog, geometryNodes);
		const ids = proposals.map((p) => p.theme_id);
		expect(ids).toContain('geometrie-avec-coordonnees');
		expect(ids).not.toContain('geometrie-sans-coordonnees');
	});

	it('sans géométrie : pas de « sans coordonnées »', () => {
		const ids = proposeThemes(['variations'], catalog, geometryNodes).map((p) => p.theme_id);
		expect(ids).not.toContain('geometrie-sans-coordonnees');
	});

	it('un nœud de complexes qui renvoie à la géométrie plane : pas de « sans coordonnées »', () => {
		const ids = proposeThemes(['affixes-distances'], catalog, geometryNodes).map((p) => p.theme_id);
		expect(ids).toEqual(['geometrie-plane']);
	});

	it('un nœud en double ne compte qu’une fois', () => {
		expect(proposeThemes(['inflexion', 'inflexion'], catalog, geometryNodes)).toEqual([
			{ theme_id: 'convexite', count: 1 }
		]);
	});
});

describe('unmatchedThemeIds', () => {
	it('signale un thème choisi qu’aucun nœud ne propose', () => {
		const proposals = proposeThemes(['ln-derivee'], catalog, geometryNodes);
		expect(unmatchedThemeIds(['logarithme', 'convexite'], proposals)).toEqual(['convexite']);
	});

	it('aucun signalement pour un exercice sans nœud', () => {
		expect(unmatchedThemeIds(['convexite'], [])).toEqual([]);
	});
});

describe('initialThemeSelection', () => {
	it('des thèmes déjà enregistrés : on les garde', () => {
		const proposals = proposeThemes(['ln-derivee'], catalog, geometryNodes);
		expect(initialThemeSelection(['convexite'], proposals)).toEqual({
			selected: ['convexite'],
			fromProposals: false
		});
	});

	it('aucun thème enregistré : tous les proposés arrivent cochés', () => {
		const proposals = proposeThemes(
			['inflexion', 'ln-derivee', 'ln-courbe'],
			catalog,
			geometryNodes
		);
		expect(initialThemeSelection([], proposals)).toEqual({
			selected: ['logarithme', 'convexite'],
			fromProposals: true
		});
	});

	it('ni thème ni proposition : rien de coché', () => {
		expect(initialThemeSelection([], [])).toEqual({ selected: [], fromProposals: false });
	});
});

describe('nodesUnderBranch', () => {
	const tree = [
		{ id: 'geo', parent_id: null, name: 'Géométrie' },
		{ id: 'vecteurs', parent_id: 'geo', name: 'Vecteurs' },
		{ id: 'norme', parent_id: 'vecteurs', name: 'norme' },
		{ id: 'cplx', parent_id: null, name: 'Nombres complexes' },
		{ id: 'interp', parent_id: 'cplx', name: 'Interprétation géométrique' }
	];

	it('rend les notions et sous-notions de la branche, sans la branche', () => {
		expect(nodesUnderBranch(tree, 'Géométrie')).toEqual(new Set(['vecteurs', 'norme']));
	});

	it('branche absente : aucun nœud', () => {
		expect(nodesUnderBranch(tree, 'Inconnue')).toEqual(new Set());
	});
});
