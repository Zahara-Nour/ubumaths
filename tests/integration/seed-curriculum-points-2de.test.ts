/**
 * Seed des points de 2de + références d'automatismes — (Supabase local requis)
 * ===========================================================================
 *
 * Migration `20261008235000_seed_curriculum_points_2de` : les points du
 * programme de seconde générale et technologique (codes 2-201…2-400), les
 * références d'automatismes du grade '2' vers le parcours antérieur ET vers la
 * 2de elle-même (auto-références C13), et la restructuration C2 de la branche
 * Logique. VALIDÉS par David le 2026-10-08 (docs/archive/wip/arbre-notions/seed-2de.md :
 * puces multi-parties, discutables 1-5, L1-L4). Puis la passe « points vagues »
 * (migration `20261010200000_points_vagues_2de`, validée le 2026-10-08,
 * docs/archive/wip/arbre-notions/passe-points-vagues-2de.md) : 2-332 retiré, cinq libellés
 * spécifiés, 2-262 sur la notion Calcul littéral → 199 points. Puis les scissions validées par
 * David (migration `20261017090000_scission_points_programme`) : deux points ⚙ de la partie
 * Automatismes du BO (2-401 périmètre d'un polygone, 2-402 interpréter les quartiles), rangés
 * avant 2-235, et le trou laissé par 2-332 refermé → 201 points ; fixture transformée par
 * docs/archive/wip/arbre-notions/c5-scissions-generer.py.
 *
 * La preuve est INTÉGRALE : chaque point de la fixture avec TOUS ses attributs
 * (chemin du nœud compris), rien d'autre au grade '2', l'ensemble exact des
 * références (l'ancien seed, supprimé en étape 4, n'est plus vérifié).
 * Lecture ANONYME (B6).
 *
 * Puis la passe des points du lycée (migration `20261022180000_passe_points_lycee`, validée
 * le 2026-10-22) : coupes, points ⚙ et puces rétablies → 294 points ; fixture transformée par
 * docs/archive/wip/passe-lycee/generer-migration.py.
 *
 * Puis la PR 2 de l'étape e (migration `20261023220000_passe_lycee_libelles_points`, décidée le
 * 2026-10-23) : 2-273 retrouve « par exemple » ; fixture transformée par
 * docs/archive/wip/passe-lycee/generer-libelles-points.py.
 *
 * Puis le point ⚙ 2-496 « application numérique d'une formule » (migration
 * `20261106162749_automatismes_1spe_point_application_numerique`, validée le 2026-11-06,
 * chantier automatismes-1spe) → 295 points ; ajouté à la main dans la fixture.
 *
 * Puis 2-307 et 2-310 passent de la notion Géométrie repérée à Figures planes › triangles et
 * Figures planes › médiatrice et bissectrice (migration
 * `20261109110745_questions_2de_approfondissements_8_rangement_tags`, validée le 2026-11-09,
 * chantier questions-2de-demonstrations) ; fixture modifiée à la main.
 *
 * Puis les quatre points ⚙ 2-497 à 2-500 « Automatismes > Probabilités » (migration
 * `20261129104855_idees_2de_probabilites_points_automatismes`, validée le 2026-11-29, chantier
 * idees-2de-probabilites) → 299 points, rangs 57 à 60 ; ajoutés à la main dans la fixture.
 *
 * Puis les trois points ⚙ 2-501 à 2-503 « Automatismes > Calcul numérique et algébrique » et les
 * renvois du bloc « calcul » (migration `20261130101520_automatismes_lycee_calcul_points_et_renvois`,
 * validée le 2026-11-30, chantier automatismes-lycee-calcul) → 302 points, rangs 52 à 54 ; fixture
 * modifiée par script (rangs ⩾ 52 décalés de trois, références ajoutées).
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll } from 'vitest';
import { readFileSync } from 'node:fs';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';

// ============================================================================
// TYPES
// ============================================================================

interface FixturePoint {
	code: string;
	grade: '2';
	display_order: number;
	name: string;
	kind: string;
	exigence: string;
	regime_acquisition: string;
	rubrique: string;
	branche: string;
	notion: string;
	sous_notion: string | null;
}

interface PointRow {
	id: string;
	code: string;
	grade: string | null;
	display_order: number;
	name: string;
	kind: string;
	exigence: string;
	regime_acquisition: string;
	rubrique: string | null;
	node_id: string | null;
	rang: number | null;
}

interface NodeRow {
	id: string;
	kind: string;
	parent_id: string | null;
	name: string;
	position: number;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const fixture: {
	version: string;
	points: FixturePoint[];
	references: { code: string; grade: string }[];
} = JSON.parse(readFileSync('tests/integration/fixtures/seed-2de-points.json', 'utf-8'));

/** Signature complète d'un point, chemin du nœud compris. */
function signature(p: {
	code: string;
	grade: string | null;
	display_order: number;
	name: string;
	kind: string;
	exigence: string;
	regime_acquisition: string;
	rubrique: string | null;
	path: string;
}): string {
	return [
		p.code,
		p.grade,
		p.display_order,
		p.name,
		p.kind,
		p.exigence,
		p.regime_acquisition,
		p.rubrique,
		p.path
	].join('§');
}

// ============================================================================
// SUITE
// ============================================================================

describe('Seed des points de 2de (points + références d’automatismes)', () => {
	let anon: SupabaseClient;
	let allPoints: PointRow[];
	let pointRows: PointRow[];
	let nodes: NodeRow[];
	let nodesById: Map<string, NodeRow>;
	let refRows: { point_id: string; grade: string }[];
	let pointsById: Map<string, PointRow>;

	beforeAll(async () => {
		anon = createClient(SUPABASE_URL, ANON_KEY, {
			auth: { persistSession: false, autoRefreshToken: false }
		});

		// Tous les points (la table dépasse largement 1 000 lignes) : on pagine.
		allPoints = [];
		for (let from = 0; ; from += 1000) {
			const { data, error } = await anon
				.from('curriculum_points')
				.select(
					'id, code, grade, display_order, name, kind, exigence, regime_acquisition, rubrique, node_id, rang'
				)
				.order('id')
				.range(from, from + 999);
			if (error) throw new Error(`lecture anon des points refusée : ${error.message}`);
			allPoints.push(...((data ?? []) as PointRow[]));
			if (!data || data.length < 1000) break;
		}
		pointsById = new Map(allPoints.map((p) => [p.id, p]));
		// Le grade, pas le code : l'ancien seed occupe aussi des codes 2-xxx (grade NULL).
		pointRows = allPoints.filter((p) => p.grade === '2');

		nodes = [];
		for (let from = 0; ; from += 1000) {
			const { data, error } = await anon
				.from('classification_nodes')
				.select('id, kind, parent_id, name, position')
				.order('id')
				.range(from, from + 999);
			if (error) throw new Error(`lecture anon des nœuds refusée : ${error.message}`);
			nodes.push(...((data ?? []) as NodeRow[]));
			if (!data || data.length < 1000) break;
		}
		nodesById = new Map(nodes.map((n) => [n.id, n]));

		const { data: refs, error: refErr } = await anon
			.from('curriculum_point_automatismes')
			.select('point_id, grade')
			.eq('grade', '2');
		if (refErr) throw new Error(`lecture anon des références refusée : ${refErr.message}`);
		refRows = (refs ?? []) as { point_id: string; grade: string }[];
	});

	function pathOf(nodeId: string | null): string {
		if (!nodeId) return '∅';
		const parts: string[] = [];
		for (
			let n = nodesById.get(nodeId);
			n;
			n = n.parent_id ? nodesById.get(n.parent_id) : undefined
		) {
			parts.unshift(n.name);
		}
		return parts.join(' > ');
	}

	it('la fixture est bien celle du document validé (302 points, arbre .16)', () => {
		expect(fixture.version).toBe('2026-10-09.16'); // chemins de l'arbre nettoyé (20261012080000)
		expect(fixture.points).toHaveLength(302);
		expect(fixture.points.every((p) => p.grade === '2')).toBe(true);
		expect(fixture.references.length).toBeGreaterThan(50);
	});

	it('les 302 points sont en base, IDENTIQUES à la fixture, chemin du nœud compris', () => {
		const expected = new Set(
			fixture.points.map((p) =>
				signature({
					...p,
					path: [p.branche, p.notion, ...(p.sous_notion ? [p.sous_notion] : [])].join(' > ')
				})
			)
		);
		const actual = new Set(pointRows.map((r) => signature({ ...r, path: pathOf(r.node_id) })));

		const missing = [...expected].filter((s) => !actual.has(s));
		const extra = [...actual].filter((s) => !expected.has(s));
		expect(missing, 'points du document absents ou altérés en base').toEqual([]);
		expect(extra, 'points en base absents du document').toEqual([]);
		expect(pointRows).toHaveLength(302);
	});

	it('les références d’automatismes du grade 2 visent EXACTEMENT les cibles du document', () => {
		const actual = refRows
			.map((r) => `${pointsById.get(r.point_id)?.code ?? `∅(${r.point_id})`}|${r.grade}`)
			.sort();
		const expected = fixture.references.map((r) => `${r.code}|${r.grade}`).sort();
		expect(actual).toEqual(expected);
		// Aucune référence ne vise l'ancien seed (grade NULL).
		expect(refRows.every((r) => pointsById.get(r.point_id)?.grade !== null)).toBe(true);
	});

	it('passe « points vagues » : 2-332 retiré, cinq libellés spécifiés, 2-262 sur la notion', () => {
		expect(pointRows.some((r) => r.code === '2-332')).toBe(false);
		const byCode = new Map(pointRows.map((r) => [r.code, r]));
		expect(byCode.get('2-394')?.name).toBe(
			"Construire un tableau croisé d'effectifs en lien avec une situation donnée"
		);
		expect(byCode.get('2-277')?.name).not.toContain('cette comparaison');
		expect(byCode.get('2-395')?.name).toContain('$P_A(B)$');
		expect(byCode.get('2-392')?.name).toContain(
			'la fréquence observée est proche de la probabilité'
		);
		expect(byCode.get('2-262')?.name).toMatch(/^Calculer sur des expressions algébriques simples/);
		expect(pathOf(byCode.get('2-262')?.node_id ?? null)).toBe('Algèbre > Calcul littéral');
	});

	it('architecture cible et décisions L1-L3 (L2 corrigée par E1) : kinds, exigences, régime', () => {
		expect(pointRows.every((r) => r.rang === null)).toBe(true);
		// Seuls les points ⚙ de la partie Automatismes sont en fluence (deux du C5, quatre de la
		// passe lycée, 2-496 du chantier automatismes-1spe, 2-497 à 2-500 du chantier
		// idees-2de-probabilites, 2-501 à 2-503 du chantier automatismes-lycee-calcul).
		expect(
			pointRows
				.filter((r) => r.regime_acquisition !== 'diversite')
				.map((r) => r.code)
				.sort()
		).toEqual([
			'2-401',
			'2-402',
			'2-489',
			'2-490',
			'2-491',
			'2-492',
			'2-496',
			'2-497',
			'2-498',
			'2-499',
			'2-500',
			'2-501',
			'2-502',
			'2-503'
		]);

		// L1 : tout le bloc Algorithmique et programmation (2-218…2-234 et leurs morceaux de la passe
		// lycée, rangs 28 à 49) en algorithme.
		const bloc = pointRows.filter((r) => r.display_order >= 28 && r.display_order <= 49);
		expect(bloc).toHaveLength(22);
		expect(bloc.every((r) => r.kind === 'algorithme')).toBe(true);
		// L2 corrigée par E1 (migration du seed 1re spé) : les 10 Exemples d'algorithme hors
		// bloc sont des approfondissements ; le bloc reste attendu.
		const exemples = pointRows
			.filter((r) => r.kind === 'algorithme' && (r.display_order < 28 || r.display_order > 49))
			.map((r) => r.code)
			.sort();
		expect(exemples).toEqual([
			'2-241',
			'2-242',
			'2-257',
			'2-283',
			'2-321',
			'2-322',
			'2-361',
			'2-362',
			'2-387',
			'2-388'
		]);
		expect(bloc.every((r) => r.exigence === 'attendu')).toBe(true);
		const exemplesRows = pointRows.filter((r) => exemples.includes(r.code));
		expect(exemplesRows.every((r) => r.exigence === 'approfondissement')).toBe(true);
		// L3 : les 14 Approfondissements possibles sont des savoir-faire.
		const appro = pointRows.filter(
			(r) => r.exigence === 'approfondissement' && r.kind !== 'algorithme'
		);
		expect(appro).toHaveLength(14);
		expect(appro.every((r) => r.kind === 'savoir_faire')).toBe(true);
	});

	it('la branche Logique est restructurée (C2) : 4 notions, sous-notions à leur place', () => {
		const logique = nodes.find((n) => n.kind === 'branch' && n.name === 'Logique');
		expect(logique).toBeDefined();
		const notions = nodes
			.filter((n) => n.parent_id === logique?.id)
			.sort((a, b) => a.position - b.position);
		expect(notions.map((n) => n.name)).toEqual([
			'Proposition mathématique',
			'Implication et équivalence',
			'Quantificateurs et négation',
			'Raisonnements'
		]);
		const enfants = (nom: string) => {
			const notion = notions.find((n) => n.name === nom);
			return nodes
				.filter((n) => n.parent_id === notion?.id)
				.sort((a, b) => a.position - b.position)
				.map((n) => n.name);
		};
		expect(enfants('Proposition mathématique')).toEqual([
			'statut des lettres et des égalités',
			'et, ou, non'
		]);
		expect(enfants('Quantificateurs et négation')).toEqual([
			'pour tout, il existe',
			"négation d'une proposition"
		]);
		expect(enfants('Raisonnements')).toEqual([
			"par l'absurde",
			'par contraposée',
			'disjonction de cas',
			'par équivalence',
			'contre-exemple'
		]);
	});
});
