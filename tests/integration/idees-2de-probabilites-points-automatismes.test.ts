/**
 * Chantier « idees-2de-probabilites » : quatre points neufs, automatismes de probabilités de 2de
 * (Supabase local requis)
 * ============================================================================================
 *
 * Migration `20261129104855_idees_2de_probabilites_points_automatismes` : crée les points 2-497 à
 * 2-500 (rubrique « Automatismes > Probabilités », sur les nœuds de « Probabilités > Expériences
 * aléatoires ») et leurs références d'automatismes de 2de. Journal
 * docs/wip/idees-2de-probabilites-progress.md.
 *
 * La migration est déjà appliquée à la base locale : le test retire d'abord les points (rollback
 * écrit dans la migration) pour repartir de l'état d'avant, puis rejoue la migration **depuis son
 * fichier**, dans une transaction annulée à la fin.
 *
 * @vitest-environment node
 *
 * @migration-de-donnees : hors des PR, rejoué la nuit (scripts/ci-integration-exclusions.sh)
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { readFileSync } from 'node:fs';
import type { Client } from 'pg';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { extractRollback } from '../helpers/database/migration-rollback';
import { readNodePaths } from '../helpers/database/classification-paths';
import { POINTS_2DE_PROBABILITES, undoLaterMigrations } from '../helpers/database/later-migrations';

// ============================================================================
// TYPES
// ============================================================================

interface Etat {
	/** Les points neufs présents : attributs et chemin du nœud. */
	points: string[];
	/** Références d'automatismes des points neufs, `code§grade`. */
	references: string[];
	/** Rang d'affichage des AUTRES points de 2de, par code. */
	rangs: Map<string, number>;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION =
	'supabase/migrations/20261129104855_idees_2de_probabilites_points_automatismes.sql';
const CODES = ['2-497', '2-498', '2-499', '2-500'];
const RUBRIQUE = 'Automatismes > Probabilités';
const SIMPLE = 'Probabilités > Expériences aléatoires > probabilité simple';
const EVENEMENTS = 'Probabilités > Expériences aléatoires > événements';
const EQUIPROBABILITE = 'Probabilités > Expériences aléatoires > équiprobabilité';
const POINTS = [
	['2-497', "Savoir qu'une probabilité est un nombre entre 0 et 1", 'connaissance', '57', SIMPLE],
	['2-498', "Calculer la probabilité de l'évènement contraire", 'savoir_faire', '58', SIMPLE],
	[
		'2-499',
		"Calculer la probabilité d'un évènement comme somme des probabilités des issues qui le composent",
		'savoir_faire',
		'59',
		EVENEMENTS
	],
	[
		'2-500',
		"Utiliser la relation $P(A) = \\tfrac{\\text{Card}(A)}{\\text{Card}(\\Omega)}$ dans le cas de l'équiprobabilité",
		'savoir_faire',
		'60',
		EQUIPROBABILITE
	]
].map(([code, nom, sorte, rang, noeud]) =>
	[code, '2', nom, sorte, 'attendu', 'fluence', RUBRIQUE, rang, noeud].join('§')
);
const REFERENCES = CODES.flatMap((c) =>
	['1_GEN', '1_SPE', '1_TECHNO', '2', 'T_COMP', 'T_SPE'].map((g) => `${c}§${g}`)
);

// ============================================================================
// FONCTIONS
// ============================================================================

async function lireEtat(pg: Client): Promise<Etat> {
	const chemins = new Map<string, string>();
	for (const [id, node] of await readNodePaths(pg)) chemins.set(id, node.path);
	const p = await pg.query<{
		code: string;
		grade: string;
		name: string;
		kind: string;
		exigence: string;
		regime_acquisition: string;
		rubrique: string;
		display_order: number;
		node_id: string;
	}>(`select * from public.curriculum_points where code = any($1) order by code`, [CODES]);
	const r = await pg.query<{ code: string; grade: string }>(
		`select p.code, a.grade from public.curriculum_point_automatismes a
		   join public.curriculum_points p on p.id = a.point_id
		  where p.code = any($1) order by p.code, a.grade`,
		[CODES]
	);
	const o = await pg.query<{ code: string; display_order: number }>(
		`select code, display_order from public.curriculum_points
		  where grade = '2' and not (code = any($1))`,
		[CODES]
	);
	return {
		points: p.rows.map((x) =>
			[
				x.code,
				x.grade,
				x.name,
				x.kind,
				x.exigence,
				x.regime_acquisition,
				x.rubrique,
				String(x.display_order),
				chemins.get(x.node_id) ?? '∅'
			].join('§')
		),
		references: r.rows.map((x) => `${x.code}§${x.grade}`),
		rangs: new Map(o.rows.map((x) => [x.code, x.display_order]))
	};
}

// ============================================================================
// SUITE
// ============================================================================

describe('Automatismes de probabilités de 2de : points 2-497 à 2-500 (migration de données)', () => {
	let pg: Client;
	let avant: Etat;
	let apres: Etat;
	let annule: Etat;

	beforeAll(async () => {
		pg = await getPostgresClient();
		await pg.query('begin');
		await undoLaterMigrations(pg, POINTS_2DE_PROBABILITES);
		await pg.query(extractRollback(MIGRATION));
		avant = await lireEtat(pg);
		await pg.query(readFileSync(MIGRATION, 'utf-8'));
		apres = await lireEtat(pg);
		await pg.query(extractRollback(MIGRATION));
		annule = await lireEtat(pg);
	}, 60_000);

	afterAll(async () => {
		await pg.query('rollback');
	});

	it('avant : aucun des quatre points', () => {
		expect([avant.points, avant.references]).toEqual([[], []]);
	});

	it('les quatre points sont créés avec EXACTEMENT leurs attributs, sur leur nœud', () => {
		expect(apres.points).toEqual(POINTS);
	});

	it('chaque point est rattaché aux automatismes de la 2de, des trois 1res (C16), de T_SPE et T_COMP (A1)', () => {
		expect(apres.references).toEqual(REFERENCES);
	});

	it('les points de 2de de rang ⩾ 57 descendent de quatre rangs, les autres ne bougent pas', () => {
		expect([avant.rangs.get('2-402'), apres.rangs.get('2-402')]).toEqual([56, 56]);
		const faux = [...avant.rangs].filter(
			([code, rang]) => apres.rangs.get(code) !== (rang >= 57 ? rang + 4 : rang)
		);
		expect(faux).toEqual([]);
		const rangs = [...apres.rangs.values(), 57, 58, 59, 60].sort((a, b) => a - b);
		expect(rangs).toEqual(rangs.map((_, i) => i + 1));
	});

	it('le rollback écrit dans la migration rend l’état d’avant', () => {
		expect(annule).toEqual(avant);
	});
});

describe('Automatismes de probabilités de 2de : les branches d’échec de la migration', () => {
	let pg: Client;

	beforeAll(async () => {
		pg = await getPostgresClient();
	});

	afterAll(async () => {
		await pg.query('rollback').catch(() => undefined);
	});

	async function enTransaction(corps: () => Promise<void>): Promise<void> {
		await pg.query('begin');
		try {
			await undoLaterMigrations(pg, POINTS_2DE_PROBABILITES);
			await corps();
		} finally {
			await pg.query('rollback');
		}
	}

	// Une ligne par table qui vise un point sans bloquer son `delete` (ou en le bloquant), accrochée
	// au point `$1` ; triggers et clés étrangères coupés le temps de l'insertion.
	const LIGNES: Record<string, string> = {
		question_template_points: `insert into public.question_template_points (template_id, point_id)
			values (gen_random_uuid(), $1)`,
		student_point_state: `insert into public.student_point_state (student_id, point_id)
			values (gen_random_uuid(), $1)`,
		journal_entry_points: `insert into public.journal_entry_points (entry_id, point_id)
			values (gen_random_uuid(), $1)`,
		exercise_curriculum_points: `insert into public.exercise_curriculum_points (exercise_id, point_id)
			values (gen_random_uuid(), $1)`,
		srs_anti_fraud_flags: `insert into public.srs_anti_fraud_flags
			(student_id, capacity_point_id, flag_type, severity, score, window_start, window_end, sample_size)
			values (gen_random_uuid(), $1, 'burst', 1, 0.5, now() - interval '1 hour', now(), 0)`,
		student_beasts: `insert into public.student_beasts
			(student_id, point_id, beast_key, kind, province, hp, max_hp)
			values (gen_random_uuid(), $1, 'bete-fictive', 'ordinary', 'nombrilie', 1, 1)`
	};

	for (const [table, sql] of Object.entries(LIGNES)) {
		it(`une ligne de ${table} sur un des points fait refuser le rollback`, async () => {
			await enTransaction(async () => {
				const { rows } = await pg.query<{ id: string }>(
					`select id from public.curriculum_points where code = '2-499'`
				);
				await pg.query(`set local session_replication_role = replica`);
				await pg.query(sql, [rows[0]?.id]);
				await pg.query(`set local session_replication_role = origin`);
				await expect(pg.query(extractRollback(MIGRATION))).rejects.toThrow(
					/rollback refuse : un contenu ou un suivi vise un des points 2-497 a 2-500/
				);
			});
		});
	}

	it('un code déjà pris fait échouer la migration', async () => {
		await enTransaction(async () => {
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/un des codes 2-497 a 2-500 est deja pris/
			);
		});
	});

	it('2-402 déplacé depuis le relevé fait échouer la migration', async () => {
		await enTransaction(async () => {
			await pg.query(extractRollback(MIGRATION));
			await pg.query(
				`update public.curriculum_points set display_order = 999 where code = '2-402'`
			);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/le rang de 2-402 a change depuis le releve/
			);
		});
	});

	it('le nœud « équiprobabilité » archivé fait échouer la migration (résolution stricte)', async () => {
		await enTransaction(async () => {
			await pg.query(extractRollback(MIGRATION));
			const parChemin = new Map<string, string>();
			for (const [id, node] of await readNodePaths(pg)) parChemin.set(node.path, id);
			await pg.query('update public.classification_nodes set archived_at = now() where id = $1', [
				parChemin.get(EQUIPROBABILITE)
			]);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/points 2-497 a 2-500 non crees/
			);
		});
	});
});
