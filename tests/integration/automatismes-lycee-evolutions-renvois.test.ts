/**
 * Chantier « automatismes-lycee-evolutions » : renvois du bloc « évolutions et variations »
 * (Supabase local requis)
 * ============================================================================================
 *
 * Migration `20261201005115_automatismes_lycee_evolutions_renvois` : ajoute trois points de 2de aux
 * listes d'automatismes du lycée. 2-366 (coefficient multiplicateur) va dans les sept listes ;
 * 2-368 (produit des coefficients) et 2-478 (inverse des coefficients) dans les six listes de 1re
 * et Tle. Journal docs/wip/automatismes-lycee-evolutions-progress.md (§ 3, S1).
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
	/** Listes d'automatismes qui visent chacun des trois points, triées. */
	listes: Record<string, string[]>;
	/** Nombre de références d'automatismes HORS des trois points (aucune ne doit bouger). */
	autresReferences: number;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION = 'supabase/migrations/20261201005115_automatismes_lycee_evolutions_renvois.sql';
const POINTS = ['2-366', '2-368', '2-478'];
const SIX = ['1_GEN', '1_SPE', '1_TECHNO', 'T_COMP', 'T_SPE', 'T_TECHNO'];
const SEPT = ['1_GEN', '1_SPE', '1_TECHNO', '2', 'T_COMP', 'T_SPE', 'T_TECHNO'];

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

describe('Automatismes d’évolutions du lycée : renvois 2-366, 2-368, 2-478 (migration de données)', () => {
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

	it('avant : aucune liste ne vise les trois points', () => {
		expect(avant.listes).toEqual({ '2-366': [], '2-368': [], '2-478': [] });
	});

	it('après : 2-366 est dans EXACTEMENT les sept listes du lycée', () => {
		expect(apres.listes['2-366']).toEqual(SEPT);
	});

	it('après : 2-368 et 2-478 sont dans EXACTEMENT les six listes de 1re et Tle', () => {
		expect(apres.listes['2-368']).toEqual(SIX);
		expect(apres.listes['2-478']).toEqual(SIX);
	});

	it('aucune autre référence d’automatismes ne change', () => {
		expect(apres.autresReferences).toBe(avant.autresReferences);
	});

	it('le rollback écrit dans la migration rend l’état d’avant', () => {
		expect(annule).toEqual(avant);
	});
});

describe('Automatismes d’évolutions du lycée : les branches d’échec de la migration', () => {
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

	it('un des trois points archivé fait échouer la migration', async () => {
		await enTransaction(async () => {
			await pg.query(extractRollback(MIGRATION));
			await pg.query(
				`update public.curriculum_points set archived_at = now() where code = '2-478'`
			);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/est absent ou archive/
			);
		});
	});
});
