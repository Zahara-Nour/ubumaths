/**
 * Chantier « automatismes-lycee-probabilites » : renvois du bloc « probabilités »
 * (Supabase local requis)
 * ===============================================================================
 *
 * Migration `20261201233723_automatismes_lycee_probabilites_renvois` : 17 couples (point, liste)
 * d'automatismes. 1SPE-340 (probabilités totales) dans 1_SPE, T_SPE, T_COMP ; 4-049 (deux épreuves)
 * dans les six listes du lycée (pas T_TECHNO) ; 2-390 (P_A(B)) et 2-383 (tableau croisé), déjà dans
 * 1_GEN, ajoutés à 1_SPE, 1_TECHNO, T_SPE, T_COMP. Journal
 * docs/wip/automatismes-lycee-probabilites-progress.md (§ 3, S1 à S3).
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
import { undoLaterMigrations } from '../helpers/database/later-migrations';

// ============================================================================
// TYPES
// ============================================================================

interface Etat {
	/** Listes d'automatismes qui visent chacun des quatre points, triées. */
	listes: Record<string, string[]>;
	/** Nombre de références d'automatismes HORS des quatre points (aucune ne doit bouger). */
	autresReferences: number;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION = 'supabase/migrations/20261201233723_automatismes_lycee_probabilites_renvois.sql';
const POINTS = ['1SPE-340', '2-383', '2-390', '4-049'];
/** Triées comme `order by a.grade` (collation de la base : « 1… » < « 2 » < « T… »). */
const AVANT: Record<string, string[]> = {
	'1SPE-340': [],
	'2-383': ['1_GEN'],
	'2-390': ['1_GEN'],
	'4-049': []
};
const APRES: Record<string, string[]> = {
	'1SPE-340': ['1_SPE', 'T_COMP', 'T_SPE'],
	'2-383': ['1_GEN', '1_SPE', '1_TECHNO', 'T_COMP', 'T_SPE'],
	'2-390': ['1_GEN', '1_SPE', '1_TECHNO', 'T_COMP', 'T_SPE'],
	'4-049': ['1_GEN', '1_SPE', '1_TECHNO', '2', 'T_COMP', 'T_SPE']
};

// ============================================================================
// FONCTIONS
// ============================================================================

async function lireEtat(pg: Client): Promise<Etat> {
	const r = await pg.query<{ code: string; grade: string }>(
		`select p.code, a.grade from public.curriculum_point_automatismes a
		   join public.curriculum_points p on p.id = a.point_id
		  where p.code = any($1) order by p.code, a.grade`,
		[POINTS]
	);
	const listes: Record<string, string[]> = Object.fromEntries(POINTS.map((c) => [c, []]));
	for (const x of r.rows) listes[x.code].push(x.grade);
	const autres = await pg.query<{ n: number }>(
		`select count(*)::int as n from public.curriculum_point_automatismes a
		   join public.curriculum_points p on p.id = a.point_id
		  where p.code <> all($1)`,
		[POINTS]
	);
	return { listes, autresReferences: autres.rows[0].n };
}

// ============================================================================
// SUITE
// ============================================================================

describe('Automatismes de probabilités du lycée : 17 renvois (migration de données)', () => {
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

	it('avant : 2-390 et 2-383 dans la seule liste de 1re générale, 1SPE-340 et 4-049 dans aucune', () => {
		expect(avant.listes).toEqual(AVANT);
	});

	it('après : chaque point est dans EXACTEMENT ses listes (jamais T_TECHNO, 1SPE-340 jamais en 1_GEN)', () => {
		expect(apres.listes).toEqual(APRES);
	});

	it('aucune autre référence d’automatismes ne change', () => {
		expect(apres.autresReferences).toBe(avant.autresReferences);
	});

	it('le rollback écrit dans la migration rend l’état d’avant, renvois 1_GEN existants compris', () => {
		expect(annule).toEqual(avant);
	});
});

describe('Automatismes de probabilités du lycée : les branches d’échec de la migration', () => {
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

	it('un renvoi déjà posé fait échouer la migration', async () => {
		await enTransaction(async () => {
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(/est deja pose/);
		});
	});

	it('un seul des 17 renvois déjà posé suffit à la faire échouer', async () => {
		await enTransaction(async () => {
			await pg.query(extractRollback(MIGRATION));
			await pg.query(
				`insert into public.curriculum_point_automatismes (point_id, grade)
				 select id, 'T_COMP' from public.curriculum_points where code = '2-383'`
			);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(/est deja pose/);
		});
	});

	it('un des quatre points archivé fait échouer la migration', async () => {
		await enTransaction(async () => {
			await pg.query(extractRollback(MIGRATION));
			await pg.query(
				`update public.curriculum_points set archived_at = now() where code = '4-049'`
			);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/est absent ou archive/
			);
		});
	});
});
