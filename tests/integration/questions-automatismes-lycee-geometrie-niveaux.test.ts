/**
 * automatismes-lycee-geometrie : niveau du brouillon (Supabase local requis)
 * ==============================================================================
 *
 * Migration `20261201161251_questions_automatismes_lycee_geometrie_niveaux` : le brouillon du lot
 * passe du niveau 1 au premier niveau libre de son nœud.
 * Journal : docs/wip/automatismes-lycee-geometrie-progress.md (§ 7).
 *
 * Les modèles n'existent qu'en production. Le test fabrique donc l'état de la prod — des copies
 * minimales portant les VRAIS identifiants, brouillons au niveau 1 (relevé du 2026-12-01) — puis
 * rejoue la migration **depuis son fichier**, puis son rollback, dans une transaction annulée à la fin.
 *
 * @vitest-environment node
 *
 * @migration-de-donnees : hors des PR, rejoué la nuit (scripts/ci-integration-exclusions.sh)
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { readFileSync } from 'node:fs';
import type { Client } from 'pg';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { TestData } from '../helpers/database/test-data-factory';
import { extractRollback } from '../helpers/database/migration-rollback';
import { insertProdCopies } from '../helpers/database/prod-copies';

// ============================================================================
// TYPES
// ============================================================================

interface Modele {
	level: number;
	status: string;
	date: string;
}

type Etat = Record<string, Modele>;

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION =
	'supabase/migrations/20261201161251_questions_automatismes_lycee_geometrie_niveaux.sql';

/** Brouillon du lot : niveau relevé (1) → niveau posé */
const NIVEAUX: Record<string, number> = {
	'b30c4428-70ef-42e1-9f18-39202a380b41': 2
};

const IDS = Object.keys(NIVEAUX);

/** Date de modification fabriquée : elle ne doit pas bouger (le niveau n'est pas du contenu). */
const AVANT = '2026-01-02T03:04:05.000Z';

// ============================================================================
// FONCTIONS
// ============================================================================

async function sansTriggerDeDate(pg: Client, sql: string, params: unknown[]): Promise<void> {
	await pg.query(
		'alter table public.question_templates disable trigger update_question_templates_updated_at'
	);
	await pg.query(sql, params);
	await pg.query(
		'alter table public.question_templates enable trigger update_question_templates_updated_at'
	);
}

/** Range la copie sur son nœud (sans point : hors programme), comme la migration de rangement. */
async function ranger(pg: Client): Promise<void> {
	for (const id of IDS) {
		await sansTriggerDeDate(
			pg,
			`update public.question_templates
			    set classification_node_id = (
			      select s.id from public.classification_nodes s
			        join public.classification_nodes n on n.id = s.parent_id
			        join public.classification_nodes b on b.id = n.parent_id
			       where b.name = 'Géométrie' and n.name = 'Trigonométrie du triangle rectangle'
			         and s.name = 'calcul de longueurs')
			  where id = $1`,
			[id]
		);
	}
}

async function lireEtat(pg: Client): Promise<Etat> {
	const q = await pg.query<{ id: string; level: number; status: string; updated_at: Date }>(
		'select id, level, status, updated_at from public.question_templates where id = any($1::uuid[])',
		[IDS]
	);
	const etat: Etat = {};
	for (const r of q.rows) {
		etat[r.id] = { level: r.level, status: r.status, date: r.updated_at.toISOString() };
	}
	return etat;
}

// ============================================================================
// SUITE
// ============================================================================

describe('automatismes-lycee-geometrie : niveau du brouillon (migration de données)', () => {
	let pg: Client;
	let avant: Etat;
	let apres: Etat;
	let annule: Etat;

	beforeAll(async () => {
		await cleanupAllTestData();
		const prof = await TestData.profile().withRole('teacher').create();
		pg = await getPostgresClient();

		await pg.query('begin');
		await insertProdCopies(pg, {
			templateIds: IDS,
			exerciseIds: [],
			authorId: prof.id,
			timestamp: AVANT
		});
		await ranger(pg);
		avant = await lireEtat(pg);
		await pg.query(readFileSync(MIGRATION, 'utf-8'));
		apres = await lireEtat(pg);
		await pg.query(extractRollback(MIGRATION));
		annule = await lireEtat(pg);
	}, 60_000);

	afterAll(async () => {
		await pg.query('rollback');
		await cleanupAllTestData();
	});

	it('au départ : un brouillon au niveau 1, rangé', () => {
		expect(Object.keys(avant)).toHaveLength(1);
		for (const id of IDS) {
			expect(avant[id].level, id).toBe(1);
			expect(avant[id].status, id).toBe('draft');
		}
	});

	it('pose le niveau du brouillon, sans toucher au statut ni à la date', () => {
		for (const [id, niveau] of Object.entries(NIVEAUX)) {
			expect(apres[id].level, id).toBe(niveau);
			expect(apres[id].status, id).toBe('draft');
			expect(apres[id].date, id).toBe(AVANT);
		}
	});

	it('le rollback rend l’état de départ', () => {
		expect(annule).toEqual(avant);
	});

	it('refuse un modèle qui a changé depuis le relevé, sans rien écrire', async () => {
		await pg.query('savepoint derange');
		await sansTriggerDeDate(pg, 'update public.question_templates set level = 3 where id = $1', [
			IDS[0]
		]);
		await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(/niveaux différents/);
		await pg.query('rollback to savepoint derange');
		expect(await lireEtat(pg)).toEqual(avant);
	});

	it('refuse un brouillon pas encore rangé (rangement non joué), sans rien écrire', async () => {
		await pg.query('savepoint sansnoeud');
		await sansTriggerDeDate(
			pg,
			'update public.question_templates set classification_node_id = null where id = $1',
			[IDS[0]]
		);
		await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(/niveaux différents/);
		await pg.query('rollback to savepoint sansnoeud');
		expect(await lireEtat(pg)).toEqual(avant);
	});

	it('le rollback refuse un modèle qui n’est plus au niveau posé', async () => {
		await pg.query('savepoint rb');
		await pg.query(readFileSync(MIGRATION, 'utf-8'));
		await pg.query('update public.question_templates set level = 4 where id = $1', [IDS[0]]);
		await expect(pg.query(extractRollback(MIGRATION))).rejects.toThrow(/rollback refusé/);
		await pg.query('rollback to savepoint rb');
	});
});
