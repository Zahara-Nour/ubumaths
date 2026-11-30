/**
 * Chantier « automatismes-lycee-calcul » : points ⚙ et renvois du bloc « calcul numérique et
 * algébrique » (Supabase local requis)
 * ============================================================================================
 *
 * Migration `20261130101520_automatismes_lycee_calcul_points_et_renvois` : crée les points 2-501 à
 * 2-503 (2de) et 1SPE-438 (1re spé), rubrique « Automatismes > Calcul numérique et algébrique », leurs
 * références d'automatismes, et les renvois des listes vers huit points existants. Journal
 * docs/wip/automatismes-lycee-calcul-progress.md (§ 3).
 *
 * La migration est déjà appliquée à la base locale : le test retire d'abord ses effets (rollback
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
import { undoLaterMigrations } from '../helpers/database/later-migrations';

// ============================================================================
// TYPES
// ============================================================================

interface Etat {
	/** Les points neufs présents : attributs et chemin du nœud. */
	points: string[];
	/** Références d'automatismes des points neufs et des points renvoyés, `code§grade`. */
	references: string[];
	/** Rang d'affichage des AUTRES points de 2de et de 1re spé, par code. */
	rangs: Map<string, number>;
	/** Nombre de références d'automatismes HORS des douze points (aucune ne doit bouger). */
	autresReferences: number;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION =
	'supabase/migrations/20261130101520_automatismes_lycee_calcul_points_et_renvois.sql';
const NEUFS = ['1SPE-438', '2-501', '2-502', '2-503'];
const RENVOYES = ['2-260', '2-262', '2-264', '2-266', '2-270', '2-272', '2-425', '3-013'];
const RUBRIQUE = 'Automatismes > Calcul numérique et algébrique';
const NUMERATION = 'Nombres et calculs > Décimaux : numération';
const GRANDEUR = 'Nombres et calculs > Décimaux : numération > arrondis et ordres de grandeur';
const CALCUL_LITTERAL = 'Algèbre > Calcul littéral';
const POINTS = [
	[
		'1SPE-438',
		'1_SPE',
		'Développer, factoriser, réduire une expression algébrique simple',
		'13',
		CALCUL_LITTERAL
	],
	[
		'2-501',
		'2',
		"Passer d'une écriture d'un nombre à une autre (décimale, fractionnaire, pourcentage)",
		'52',
		NUMERATION
	],
	['2-502', '2', 'Estimer un ordre de grandeur', '53', GRANDEUR],
	['2-503', '2', "S'assurer de la vraisemblance, de la cohérence d'un résultat", '54', GRANDEUR]
].map(([code, grade, nom, rang, noeud]) =>
	[code, grade, nom, 'savoir_faire', 'attendu', 'fluence', RUBRIQUE, rang, noeud].join('§')
);
const SIX = ['1_GEN', '1_SPE', '1_TECHNO', '2', 'T_COMP', 'T_SPE'];
const SEPT = [...SIX, 'T_TECHNO'];
const LISTES: Record<string, string[]> = {
	'1SPE-438': ['1_SPE', 'T_COMP', 'T_SPE'],
	'2-260': SEPT,
	'2-262': SIX,
	'2-264': SIX,
	'2-266': SIX,
	'2-270': SEPT,
	'2-272': SEPT,
	'2-425': SIX,
	'2-501': SEPT,
	'2-502': SEPT,
	'2-503': SIX,
	'3-013': SEPT
};
const REFERENCES = Object.keys(LISTES)
	.sort()
	.flatMap((c) => LISTES[c].map((g) => `${c}§${g}`));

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
	}>(`select * from public.curriculum_points where code = any($1) order by code`, [NEUFS]);
	const r = await pg.query<{ code: string; grade: string }>(
		`select p.code, a.grade from public.curriculum_point_automatismes a
		   join public.curriculum_points p on p.id = a.point_id
		  where p.code = any($1) order by p.code, a.grade`,
		[[...NEUFS, ...RENVOYES]]
	);
	const o = await pg.query<{ code: string; display_order: number }>(
		`select code, display_order from public.curriculum_points
		  where grade in ('2', '1_SPE') and not (code = any($1))`,
		[NEUFS]
	);
	const autres = await pg.query<{ n: number }>(
		`select count(*)::int as n from public.curriculum_point_automatismes a
		   join public.curriculum_points p on p.id = a.point_id
		  where not (p.code = any($1))`,
		[[...NEUFS, ...RENVOYES]]
	);
	return {
		autresReferences: autres.rows[0].n,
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

/** Rang attendu après la migration d'un point qui n'est pas neuf. */
function rangApres(code: string, rang: number): number {
	if (code.startsWith('1SPE-')) return rang >= 13 ? rang + 1 : rang;
	return rang >= 52 ? rang + 3 : rang;
}

// ============================================================================
// SUITE
// ============================================================================

describe('Automatismes de calcul du lycée : points 2-501 à 2-503, 1SPE-438 et renvois (migration de données)', () => {
	let pg: Client;
	let avant: Etat;
	let apres: Etat;
	let annule: Etat;

	beforeAll(async () => {
		pg = await getPostgresClient();
		await pg.query('begin');
		await undoLaterMigrations(pg, MIGRATION);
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

	it('avant : aucun point neuf, aucune référence sur les points renvoyés', () => {
		expect([avant.points, avant.references]).toEqual([[], []]);
	});

	it('les quatre points sont créés avec EXACTEMENT leurs attributs, sur leur nœud', () => {
		expect(apres.points).toEqual(POINTS);
	});

	it('les références d’automatismes sont EXACTEMENT celles des listes qui contiennent la puce', () => {
		expect(apres.references).toEqual(REFERENCES);
	});

	it('les points suivants descendent (2de ⩾ 52 de trois rangs, 1re spé ⩾ 13 d’un rang), les autres ne bougent pas', () => {
		expect([avant.rangs.get('2-496'), apres.rangs.get('2-496')]).toEqual([51, 51]);
		expect([avant.rangs.get('1SPE-432'), apres.rangs.get('1SPE-432')]).toEqual([13, 14]);
		const faux = [...avant.rangs].filter(
			([code, rang]) => apres.rangs.get(code) !== rangApres(code, rang)
		);
		expect(faux).toEqual([]);
	});

	it('l’ordre de chaque niveau reste 1..N, sans trou ni doublon', async () => {
		await pg.query('savepoint ordre');
		await pg.query(readFileSync(MIGRATION, 'utf-8'));
		const { rows } = await pg.query<{ grade: string; rangs: number[] }>(
			`select grade, array_agg(display_order order by display_order) as rangs
			   from public.curriculum_points where grade in ('2', '1_SPE') group by grade`
		);
		await pg.query('rollback to savepoint ordre');
		for (const { rangs } of rows) expect(rangs).toEqual(rangs.map((_, i) => i + 1));
	});

	it('aucune autre référence d’automatismes ne change', () => {
		expect(apres.autresReferences).toBe(avant.autresReferences);
	});

	it('le rollback écrit dans la migration rend l’état d’avant', () => {
		expect(annule).toEqual(avant);
	});
});

describe('Automatismes de calcul du lycée : les branches d’échec de la migration', () => {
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
			await undoLaterMigrations(pg, MIGRATION);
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
					`select id from public.curriculum_points where code = '1SPE-438'`
				);
				await pg.query(`set local session_replication_role = replica`);
				await pg.query(sql, [rows[0]?.id]);
				await pg.query(`set local session_replication_role = origin`);
				await expect(pg.query(extractRollback(MIGRATION))).rejects.toThrow(
					/rollback refuse : un contenu ou un suivi vise un des points 2-501 a 2-503, 1SPE-438/
				);
			});
		});
	}

	it('un code déjà pris fait échouer la migration', async () => {
		await enTransaction(async () => {
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/un des codes 2-501 a 2-503, 1SPE-438 est deja pris/
			);
		});
	});

	it('2-496 déplacé depuis le relevé fait échouer la migration', async () => {
		await enTransaction(async () => {
			await pg.query(extractRollback(MIGRATION));
			await pg.query(
				`update public.curriculum_points set display_order = 999 where code = '2-496'`
			);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/le rang de 2-496 a change depuis le releve/
			);
		});
	});

	it('1SPE-432 déplacé depuis le relevé fait échouer la migration', async () => {
		await enTransaction(async () => {
			await pg.query(extractRollback(MIGRATION));
			await pg.query(
				`update public.curriculum_points set display_order = 999 where code = '1SPE-432'`
			);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/le rang de 1SPE-432 a change depuis le releve/
			);
		});
	});

	it('un renvoi déjà posé fait échouer la migration', async () => {
		await enTransaction(async () => {
			await pg.query(extractRollback(MIGRATION));
			await pg.query(
				`insert into public.curriculum_point_automatismes (point_id, grade)
				 select id, '2' from public.curriculum_points where code = '2-264'`
			);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/un des points vises a deja une reference/
			);
		});
	});

	it('un point renvoyé archivé fait échouer la migration', async () => {
		await enTransaction(async () => {
			await pg.query(extractRollback(MIGRATION));
			await pg.query(
				`update public.curriculum_points set archived_at = now() where code = '3-013'`
			);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/un des points vises par les renvois est absent ou archive/
			);
		});
	});

	it('un point neuf déplacé fait refuser le rollback', async () => {
		await enTransaction(async () => {
			await pg.query(
				`update public.curriculum_points set display_order = 999 where code = '2-502'`
			);
			await expect(pg.query(extractRollback(MIGRATION))).rejects.toThrow(
				/rollback refuse : les points 2-501 a 2-503, 1SPE-438 sont absents ou ont change de rang/
			);
		});
	});

	for (const chemin of [NUMERATION, GRANDEUR, CALCUL_LITTERAL]) {
		it(`le nœud « ${chemin} » archivé fait échouer la migration (résolution stricte)`, async () => {
			await enTransaction(async () => {
				await pg.query(extractRollback(MIGRATION));
				const parChemin = new Map<string, string>();
				for (const [id, node] of await readNodePaths(pg)) parChemin.set(node.path, id);
				// Une notion ne s'archive pas tant qu'un enfant est actif : trigger coupé le temps
				// de l'archivage.
				await pg.query(`set local session_replication_role = replica`);
				await pg.query('update public.classification_nodes set archived_at = now() where id = $1', [
					parChemin.get(chemin)
				]);
				await pg.query(`set local session_replication_role = origin`);
				await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
					/points 2-501 a 2-503, 1SPE-438 non crees/
				);
			});
		});
	}
});
