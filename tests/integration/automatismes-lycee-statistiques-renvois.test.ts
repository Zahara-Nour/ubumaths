/**
 * Chantier « automatismes-lycee-statistiques » : renvois du bloc « statistiques »
 * (Supabase local requis)
 * ===============================================================================
 *
 * Migration `20261201191229_automatismes_lycee_statistiques_renvois` : ajoute deux points de 2de
 * (2-371, 2-479 : influence sur la moyenne, sur la médiane, de l'ajout ou du retrait d'une valeur)
 * aux SIX listes d'automatismes qui portent les indicateurs (2de, 1re, T_SPE, T_COMP ; pas
 * T_TECHNO). Journal docs/wip/automatismes-lycee-statistiques-progress.md (§ 3, S1).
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
	/** Listes d'automatismes qui visent chacun des deux points, triées. */
	listes: Record<string, string[]>;
	/** Nombre de références d'automatismes HORS des deux points (aucune ne doit bouger). */
	autresReferences: number;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION = 'supabase/migrations/20261201191229_automatismes_lycee_statistiques_renvois.sql';
const POINTS = ['2-371', '2-479'];
/** Triées comme `order by a.grade` (collation de la base : « 1… » < « 2 » < « T… »). */
const SIX = ['1_GEN', '1_SPE', '1_TECHNO', '2', 'T_COMP', 'T_SPE'];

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

describe('Automatismes de statistiques du lycée : deux renvois de 2de (migration de données)', () => {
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

	it('avant : aucune liste ne vise les deux points', () => {
		expect(avant.listes).toEqual(Object.fromEntries(POINTS.map((c) => [c, []])));
	});

	it('après : chacun des deux points est dans EXACTEMENT les six listes (jamais T_TECHNO)', () => {
		expect(apres.listes).toEqual(Object.fromEntries(POINTS.map((c) => [c, SIX])));
	});

	it('aucune autre référence d’automatismes ne change', () => {
		expect(apres.autresReferences).toBe(avant.autresReferences);
	});

	it('le rollback écrit dans la migration rend l’état d’avant', () => {
		expect(annule).toEqual(avant);
	});
});

describe('Automatismes de statistiques du lycée : les branches d’échec de la migration', () => {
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
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/a deja une reference/
			);
		});
	});

	it('un des deux points archivé fait échouer la migration', async () => {
		await enTransaction(async () => {
			await pg.query(extractRollback(MIGRATION));
			await pg.query(
				`update public.curriculum_points set archived_at = now() where code = '2-479'`
			);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/est absent ou archive/
			);
		});
	});
});
