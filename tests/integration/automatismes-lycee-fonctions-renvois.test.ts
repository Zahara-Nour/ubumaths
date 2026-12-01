/**
 * Chantier « automatismes-lycee-fonctions » : renvois du bloc « fonctions et représentations »
 * (Supabase local requis)
 * =============================================================================================
 *
 * Migration `20261201100514_automatismes_lycee_fonctions_renvois` : ajoute six points de 2de
 * (2-338, 2-453 résolutions graphiques ; 2-350, 2-473 extrémums et tableau de variations ; 2-439,
 * 2-442 équation réduite et pente) aux six listes d'automatismes de 1re et Tle. Journal
 * docs/wip/automatismes-lycee-fonctions-progress.md (§ 3, S1).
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
	/** Listes d'automatismes qui visent chacun des six points, triées. */
	listes: Record<string, string[]>;
	/** Nombre de références d'automatismes HORS des six points (aucune ne doit bouger). */
	autresReferences: number;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION = 'supabase/migrations/20261201100514_automatismes_lycee_fonctions_renvois.sql';
const POINTS = ['2-338', '2-350', '2-439', '2-442', '2-453', '2-473'];
const SIX = ['1_GEN', '1_SPE', '1_TECHNO', 'T_COMP', 'T_SPE', 'T_TECHNO'];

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

describe('Automatismes de fonctions du lycée : six renvois de 2de (migration de données)', () => {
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

	it('avant : aucune liste ne vise les six points', () => {
		expect(avant.listes).toEqual(Object.fromEntries(POINTS.map((c) => [c, []])));
	});

	it('après : chacun des six points est dans EXACTEMENT les six listes de 1re et Tle', () => {
		expect(apres.listes).toEqual(Object.fromEntries(POINTS.map((c) => [c, SIX])));
	});

	it('aucune autre référence d’automatismes ne change', () => {
		expect(apres.autresReferences).toBe(avant.autresReferences);
	});

	it('le rollback écrit dans la migration rend l’état d’avant', () => {
		expect(annule).toEqual(avant);
	});
});

describe('Automatismes de fonctions du lycée : les branches d’échec de la migration', () => {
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

	it('un des six points archivé fait échouer la migration', async () => {
		await enTransaction(async () => {
			await pg.query(extractRollback(MIGRATION));
			await pg.query(
				`update public.curriculum_points set archived_at = now() where code = '2-473'`
			);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/est absent ou archive/
			);
		});
	});
});
