/**
 * Chantier « automatismes-lycee-proportions » : renvoi du bloc « proportions et pourcentages »
 * (Supabase local requis)
 * ============================================================================================
 *
 * Migration `20261130192051_automatismes_lycee_proportions_renvoi` : ajoute le point de 2de 2-375
 * (« Exploiter la relation entre effectifs, proportions et pourcentages ») aux sept listes
 * d'automatismes du lycée. Journal docs/wip/automatismes-lycee-proportions-progress.md (§ 3, S1).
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
	/** Listes d'automatismes qui visent 2-375, triées. */
	listes: string[];
	/** Nombre de références d'automatismes HORS de 2-375 (aucune ne doit bouger). */
	autresReferences: number;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION = 'supabase/migrations/20261130192051_automatismes_lycee_proportions_renvoi.sql';
const SEPT = ['1_GEN', '1_SPE', '1_TECHNO', '2', 'T_COMP', 'T_SPE', 'T_TECHNO'];

// ============================================================================
// FONCTIONS
// ============================================================================

async function lireEtat(pg: Client): Promise<Etat> {
	const r = await pg.query<{ grade: string }>(
		`select a.grade from public.curriculum_point_automatismes a
		   join public.curriculum_points p on p.id = a.point_id
		  where p.code = '2-375' order by a.grade`
	);
	const autres = await pg.query<{ n: number }>(
		`select count(*)::int as n from public.curriculum_point_automatismes a
		   join public.curriculum_points p on p.id = a.point_id
		  where p.code <> '2-375'`
	);
	return { listes: r.rows.map((x) => x.grade), autresReferences: autres.rows[0].n };
}

// ============================================================================
// SUITE
// ============================================================================

describe('Automatismes de proportions du lycée : renvoi 2-375 (migration de données)', () => {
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

	it('avant : aucune liste ne vise 2-375', () => {
		expect(avant.listes).toEqual([]);
	});

	it('après : 2-375 est dans EXACTEMENT les sept listes du lycée', () => {
		expect(apres.listes).toEqual(SEPT);
	});

	it('aucune autre référence d’automatismes ne change', () => {
		expect(apres.autresReferences).toBe(avant.autresReferences);
	});

	it('le rollback écrit dans la migration rend l’état d’avant', () => {
		expect(annule).toEqual(avant);
	});
});

describe('Automatismes de proportions du lycée : les branches d’échec de la migration', () => {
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
				/le point 2-375 a deja une reference/
			);
		});
	});

	it('2-375 archivé fait échouer la migration', async () => {
		await enTransaction(async () => {
			await pg.query(extractRollback(MIGRATION));
			await pg.query(
				`update public.curriculum_points set archived_at = now() where code = '2-375'`
			);
			await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(
				/le point 2-375 est absent ou archive/
			);
		});
	});
});
