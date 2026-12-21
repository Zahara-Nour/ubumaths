/**
 * Purges de conformité, suite : écarts L217 (B), L218, L219, L220
 * ===============================================================
 *
 * Phase 0 validée par David le 2026-12-21, journal `docs/wip/ecarts-conformite-purges-progress.md` :
 *   - L217 (B) : une trace de suppression gardée plus d'un an perd son IP et son navigateur ;
 *   - L218 : (1) le vidage des lignes d'audit d'un élève se rejoue après l'effacement de
 *     son identifiant (fonction du serveur seul) ; (2) la ligne d'audit qui retire son
 *     identifiant d'un profil dont il avait changé le statut est vidée ;
 *   - L219 : la purge de chaque nuit note « partial » quand une étape échoue et qu'une
 *     autre réussit ; un effacement de données d'élèves en échec reste « failed » ;
 *   - L220 : le vidage trouve les lignes d'un élève par index, sans relire la table.
 *
 * DOIT échouer sans la migration `…_purges_conformite_suite.sql`.
 *
 * `pnpm test:integration tests/integration/purges-conformite-suite.test.ts`.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';

// ============================================================================
// TYPES
// ============================================================================

type Role = 'anon' | 'authenticated' | 'service_role';

interface LigneAudit {
	old_values: unknown;
	new_values: unknown;
	ip_address: string | null;
	user_agent: string | null;
}

interface TraceSuppression {
	ip_address: string | null;
	user_agent: string | null;
	email_hash: string;
	cleanup_result: unknown;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const service = createServiceRoleClient();

const VALEURS = { firstname: 'zz-prenom-fictif' };
const IP = '192.0.2.20';
const NAVIGATEUR = 'zz-navigateur-fictif-suite';
const CHEMINS = { storage_paths: { 'bug-report-screenshots': ['zz/zz/capture.png'] } };

// ============================================================================
// HELPERS
// ============================================================================

/** Requête sous un rôle de l'API, compte dans le jeton, puis tout est annulé. */
async function codeEnTantQue(
	role: Role,
	userId: string | null,
	sql: string,
	params: unknown[] = []
): Promise<string | null> {
	const pg = await getPostgresClient();
	await pg.query('begin');
	try {
		await pg.query(`set local role ${role}`);
		await pg.query(`select set_config('request.jwt.claims', $1, true)`, [
			JSON.stringify(userId ? { sub: userId, role } : { role })
		]);
		await pg.query(sql, params);
		return null;
	} catch (err) {
		const code = (err as { code?: string }).code;
		if (!code) throw err;
		return code;
	} finally {
		await pg.query('rollback');
	}
}

/** Ligne d'audit posée par le propriétaire de la base, avec valeurs, IP et navigateur. */
async function ligneAudit(
	userId: string | null,
	tableName: string,
	recordId: string,
	values: Record<string, unknown> = VALEURS
): Promise<string> {
	const pg = await getPostgresClient();
	const { rows } = await pg.query<{ id: string }>(
		`insert into public.audit_logs
		   (user_id, action, table_name, record_id, old_values, new_values, ip_address, user_agent)
		 values ($1, 'UPDATE', $2, $3, $4::jsonb, $4::jsonb, $5, $6)
		 returning id`,
		[userId, tableName, recordId, JSON.stringify(values), IP, NAVIGATEUR]
	);
	return rows[0].id;
}

async function lireAudit(id: string): Promise<LigneAudit | undefined> {
	const pg = await getPostgresClient();
	const { rows } = await pg.query<LigneAudit>('select * from public.audit_logs where id = $1', [
		id
	]);
	return rows[0];
}

function estVidee(ligne: LigneAudit | undefined): boolean {
	return (
		ligne !== undefined &&
		ligne.old_values === null &&
		ligne.new_values === null &&
		ligne.ip_address === null &&
		ligne.user_agent === null
	);
}

/** Trace de suppression de compte avec IP et navigateur, demandée il y a `age`. */
async function traceSuppression(
	age: string,
	statut: string,
	cleanupResult: Record<string, unknown> | null,
	fichiersRetires: boolean
): Promise<string> {
	const pg = await getPostgresClient();
	const { rows } = await pg.query<{ id: string }>(
		`insert into public.account_deletion_audit
		   (email_hash, status, cleanup_result, requested_at, completed_at, storage_removed_at,
		    ip_address, user_agent)
		 values ('zz-empreinte-suite', $1, $2::jsonb, now() - $3::interval, now() - $3::interval,
		   case when $4 then now() - $3::interval end, $5::inet, $6)
		 returning id`,
		[
			statut,
			cleanupResult === null ? null : JSON.stringify(cleanupResult),
			age,
			fichiersRetires,
			IP,
			NAVIGATEUR
		]
	);
	return rows[0].id;
}

async function lireTrace(id: string): Promise<TraceSuppression | undefined> {
	const pg = await getPostgresClient();
	const { rows } = await pg.query<TraceSuppression>(
		'select * from public.account_deletion_audit where id = $1',
		[id]
	);
	return rows[0];
}

/**
 * Lance la purge de chaque nuit dans une transaction annulée, après `preparer`, et rend
 * le statut écrit de son passage.
 */
async function statutDeLaPurgeDeNuit(preparer: string[] = []): Promise<string> {
	const pg = await getPostgresClient();
	await pg.query('begin');
	try {
		for (const sql of preparer) await pg.query(sql);
		await pg.query('select public.run_cleanup_all()');
		const { rows } = await pg.query<{ status: string }>(
			`select status from public.background_job_runs
			 where job_name = 'cleanup_all' order by started_at desc limit 1`
		);
		return rows[0].status;
	} finally {
		await pg.query('rollback');
	}
}

/** Déclencheur qui fait échouer tout effacement de `table`. */
function echecSur(table: string): string[] {
	return [
		`create function pg_temp.zz_echec() returns trigger language plpgsql as $$
		 begin raise exception 'zz-echec provoque'; end; $$`,
		`create trigger zz_echec before delete on public.${table}
		 for each statement execute function pg_temp.zz_echec()`
	];
}

/** Remplace une fonction de purge par une qui échoue, le temps de la transaction. */
function fonctionEnEchec(nom: string): string[] {
	return [
		`create or replace function public.${nom}() returns integer language plpgsql as $$
		 begin raise exception 'zz-echec provoque'; end; $$`
	];
}

// ============================================================================
// TESTS
// ============================================================================

describe('purges de conformité, suite (L217, L218, L219, L220)', () => {
	let teacherId: string;

	beforeAll(async () => {
		await cleanupAllTestData();
		teacherId = (await TestData.profile().withRole('teacher').create()).id;
	});

	afterAll(async () => {
		const pg = await getPostgresClient();
		await pg.query(
			`delete from public.account_deletion_audit where email_hash = 'zz-empreinte-suite'`
		);
		await pg.query(`delete from public.audit_logs where user_agent = $1`, [NAVIGATEUR]);
		await cleanupAllTestData();
	});

	describe('L217 (B) : traces de suppression gardées plus d’un an', () => {
		let echecAncien: string;
		let fichiersARetirerAncien: string;
		let recente: string;

		beforeAll(async () => {
			echecAncien = await traceSuppression('2 years', 'failed', CHEMINS, false);
			fichiersARetirerAncien = await traceSuppression('400 days', 'completed', CHEMINS, false);
			recente = await traceSuppression('1 month', 'completed', CHEMINS, false);
			const pg = await getPostgresClient();
			await pg.query('select public.cleanup_account_deletion_audit()');
		});

		it('gardée plus d’un an : la ligne reste, sans IP ni navigateur', async () => {
			for (const id of [echecAncien, fichiersARetirerAncien]) {
				const trace = await lireTrace(id);
				expect(trace, id).toBeDefined();
				expect(trace?.ip_address).toBeNull();
				expect(trace?.user_agent).toBeNull();
				// Ce qui sert à finir le retrait reste.
				expect(trace?.email_hash).toBe('zz-empreinte-suite');
				expect(trace?.cleanup_result).toEqual(CHEMINS);
			}
		});

		it('trace récente : IP et navigateur gardés', async () => {
			const trace = await lireTrace(recente);
			expect(trace?.ip_address).toBe(IP);
			expect(trace?.user_agent).toBe(NAVIGATEUR);
		});
	});

	describe('L218 : restes dans le journal d’audit après une suppression', () => {
		let eleve: string;
		let camarade: string;
		let ligneAvant: string;
		let resultat: Record<string, unknown>;

		beforeAll(async () => {
			eleve = (await TestData.profile().withRole('student').create()).id;
			camarade = (await TestData.profile().withRole('student').create()).id;
			const pg = await getPostgresClient();
			// L'élève avait changé le statut du camarade (posé par le propriétaire).
			await pg.query('update public.profiles set status_changed_by = $1 where id = $2', [
				eleve,
				camarade
			]);
			// Une modification antérieure du camarade, sans lien avec l'élève : intacte.
			ligneAvant = await ligneAudit(teacherId, 'profiles', camarade);

			const { data, error: rpcError } = await service.rpc('delete_user_account', {
				p_user_id: eleve
			});
			expect(rpcError).toBeNull();
			resultat = data as Record<string, unknown>;
		});

		it('(2) le statut du camarade ne nomme plus l’élève, avant même l’effacement du compte', async () => {
			const pg = await getPostgresClient();
			const { rows } = await pg.query<{ status_changed_by: string | null }>(
				'select status_changed_by from public.profiles where id = $1',
				[camarade]
			);
			expect(rows[0].status_changed_by).toBeNull();
			expect(resultat.profiles_status_changed_by_nullified).toBe(1);
		});

		it('(2) aucune ligne d’audit du camarade ne copie plus l’identifiant de l’élève', async () => {
			const pg = await getPostgresClient();
			const { rows } = await pg.query<{ n: number }>(
				`select count(*)::int as n from public.audit_logs
				 where table_name = 'profiles' and record_id = $1
				   and (old_values ->> 'status_changed_by' = $2::text
				        or new_values ->> 'status_changed_by' = $2::text)`,
				[camarade, eleve]
			);
			expect(rows[0].n).toBe(0);
		});

		it('(2) les autres lignes du camarade gardent leurs valeurs', async () => {
			const ligne = await lireAudit(ligneAvant);
			expect(ligne?.new_values).toEqual(VALEURS);
			expect(ligne?.ip_address).toBe(IP);
		});

		it('(1) une ligne écrite entre le vidage et l’effacement du compte est vidée au second passage', async () => {
			// L'élève modifie son profil pendant sa suppression : sa ligne arrive après le
			// premier vidage.
			const pendant = await ligneAudit(eleve, 'profiles', eleve);
			const { error: authError } = await service.auth.admin.deleteUser(eleve);
			expect(authError).toBeNull();
			expect(estVidee(await lireAudit(pendant))).toBe(false);

			const { data, error } = await service.rpc('minimize_account_audit_logs', {
				p_user_id: eleve
			});
			expect(error).toBeNull();
			expect(data).toBe(1);
			expect(estVidee(await lireAudit(pendant))).toBe(true);
		});

		it('(1) le vidage est réservé au serveur : compte connecté et visiteur refusés', async () => {
			const sql = 'select public.minimize_account_audit_logs($1)';
			expect(await codeEnTantQue('authenticated', camarade, sql, [camarade])).toBe('42501');
			expect(await codeEnTantQue('anon', null, sql, [camarade])).toBe('42501');
		});
	});

	describe('L219 : purge de chaque nuit', () => {
		it('tout réussit : « success »', async () => {
			expect(await statutDeLaPurgeDeNuit()).toBe('success');
		});

		it('une étape en échec, les autres réussies : « partial »', async () => {
			expect(await statutDeLaPurgeDeNuit(echecSur('notifications'))).toBe('partial');
		});

		it('l’effacement de données d’élèves en échec : « failed »', async () => {
			expect(await statutDeLaPurgeDeNuit(fonctionEnEchec('purge_grand_prix_races'))).toBe('failed');
		});
	});

	describe('L220 : vidage sans relire toute la table', () => {
		it('chaque branche du vidage a son index sur audit_logs', async () => {
			const pg = await getPostgresClient();
			const { rows } = await pg.query<{ indexdef: string }>(
				`select indexdef from pg_indexes where schemaname = 'public' and tablename = 'audit_logs'`
			);
			const defs = rows.map((r) => r.indexdef).join('\n');
			expect(defs).toMatch(/\(user_id\)/);
			expect(defs).toMatch(/\(table_name, record_id\)/);
			expect(defs).toMatch(/\(\(old_values ->> 'student_id'::text\)\)/);
			expect(defs).toMatch(/\(\(new_values ->> 'student_id'::text\)\)/);
		});

		it('le vidage d’un élève ne parcourt pas toute la table', async () => {
			const pg = await getPostgresClient();
			await pg.query('begin');
			try {
				// Petite table de test : on interdit le parcours complet pour voir si un
				// chemin par index existe pour CHAQUE branche du OR.
				await pg.query('set local enable_seqscan = off');
				const { rows } = await pg.query<{ 'QUERY PLAN': string }>(
					`explain update public.audit_logs
					 set old_values = null
					 where user_id = $1
					    or (table_name = 'profiles' and record_id = $1)
					    or old_values ->> 'student_id' = $1::text
					    or new_values ->> 'student_id' = $1::text`,
					[teacherId]
				);
				const plan = rows.map((r) => r['QUERY PLAN']).join('\n');
				expect(plan).not.toMatch(/Seq Scan on audit_logs/);
			} finally {
				await pg.query('rollback');
			}
		});
	});
});
