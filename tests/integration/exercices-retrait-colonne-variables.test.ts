/**
 * Retrait de la colonne vide `exercises.variables` (écart L247) — base locale requise
 * ===================================================================================
 *
 * Les valeurs tirées d'un exercice vivent dans sa version (`shared.variables`,
 * `variations[].variables`) ; la colonne de l'exercice ne servait plus.
 *
 * 1. Après les migrations : ni colonne, ni index, ni contrainte, ni `is_exercise_parameterized` ;
 *    aucune fonction ne rend plus le champ, et leurs droits n'ont pas bougé.
 * 2. Une colonne NON vide arrête la migration : rien n'est perdu en silence.
 * 3. Le retour arrière documenté remet la forme, et la migration se rejoue après lui.
 *
 * Le contenu rendu par les trois fonctions est éprouvé par `versions-exercices*`,
 * `security-share-tokens` et `worksheet-by-share-token`.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, beforeEach, afterEach } from 'vitest';
import { readFileSync } from 'node:fs';
import type { Client } from 'pg';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { extractRollback } from '../helpers/database/migration-rollback';
import { RETRAIT_COLONNE_VARIABLES as MIGRATION } from '../helpers/database/later-migrations';

// ============================================================================
// CONSTANTES
// ============================================================================

/** Ce que la migration retire. */
const REMOVED = [
	'exercises.variables',
	'exercises_variables_is_array',
	'idx_exercises_has_variables',
	'idx_exercises_public_parameterized',
	'is_exercise_parameterized'
];

/** Qui peut appeler chaque fonction réécrite : comme avant la migration. */
const CALLERS = [
	{ name: 'get_shared_exercise', anon: true, authenticated: true, service_role: true },
	{ name: 'get_student_exercises', anon: false, authenticated: true, service_role: true },
	{ name: 'worksheet_reader_payload', anon: false, authenticated: false, service_role: true }
];

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;

// ============================================================================
// FONCTIONS
// ============================================================================

/** Tout ce que la migration retire et qui existe encore. */
async function remains(): Promise<string[]> {
	const { rows } = await pg.query<{ name: string }>(
		`select table_name || '.' || column_name as name from information_schema.columns
		  where table_schema = 'public' and table_name = 'exercises' and column_name = 'variables'
		 union all
		 select indexname from pg_indexes where schemaname = 'public' and indexname = any($1)
		 union all
		 select conname from pg_constraint where conname = any($1)
		 union all
		 select proname from pg_proc
		  where pronamespace = 'public'::regnamespace and proname = any($1)`,
		[REMOVED]
	);
	return rows.map((r) => r.name).sort();
}

/** Fonctions réécrites qui rendent encore le champ `variables`. */
async function stillReturning(): Promise<string[]> {
	const { rows } = await pg.query<{ proname: string }>(
		`select proname from pg_proc
		  where pronamespace = 'public'::regnamespace and proname = any($1)
		    and (prosrc ~ 'e\\.variables' or 'variables' = any(coalesce(proargnames, '{}')))
		  order by proname`,
		[CALLERS.map((c) => c.name)]
	);
	return rows.map((r) => r.proname);
}

async function callers() {
	const { rows } = await pg.query<(typeof CALLERS)[number]>(
		`select proname as name,
		        has_function_privilege('anon', oid, 'execute') as anon,
		        has_function_privilege('authenticated', oid, 'execute') as authenticated,
		        has_function_privilege('service_role', oid, 'execute') as service_role
		   from pg_proc
		  where pronamespace = 'public'::regnamespace and proname = any($1) order by proname`,
		[CALLERS.map((c) => c.name)]
	);
	return rows;
}

// ============================================================================
// SUITE
// ============================================================================

describe('retrait de la colonne exercises.variables', () => {
	beforeAll(async () => {
		pg = await getPostgresClient();
	});

	beforeEach(async () => {
		await pg.query('begin');
	});

	afterEach(async () => {
		await pg.query('rollback');
	});

	it('après les migrations, il ne reste rien', async () => {
		expect(await remains()).toEqual([]);
		expect(await stillReturning()).toEqual([]);
	});

	it('les fonctions réécrites gardent les mêmes appelants', async () => {
		expect(await callers()).toEqual(CALLERS);
	});

	it('une colonne non vide arrête la migration', async () => {
		await pg.query(extractRollback(MIGRATION));
		// Auteur fictif, sans compte de connexion : clés étrangères et triggers coupés le temps du décor
		await pg.query('set local session_replication_role = replica');
		await pg.query(
			`insert into public.exercises (title, category, created_by, variables)
			 values ('Retrait ZZ', 'technique', $1, '[{"name":"a","expression":"2..9"}]')`,
			[crypto.randomUUID()]
		);
		await pg.query('set local session_replication_role = origin');

		await expect(pg.query(readFileSync(MIGRATION, 'utf-8'))).rejects.toThrow(/plus vide/);
	});

	it('le retour arrière remet la forme, puis la migration se rejoue', async () => {
		await pg.query(extractRollback(MIGRATION));
		expect(await remains()).toEqual(REMOVED);
		expect(await stillReturning()).toEqual(CALLERS.map((c) => c.name));
		expect(await callers()).toEqual(CALLERS);

		await pg.query(readFileSync(MIGRATION, 'utf-8'));
		expect(await remains()).toEqual([]);
		expect(await stillReturning()).toEqual([]);
		expect(await callers()).toEqual(CALLERS);
	});
});
