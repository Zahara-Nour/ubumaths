/**
 * Purges de conformité : journal d'audit des comptes supprimés, purge du dimanche,
 * signalements expirés (écarts D48, D50, D51)
 * ==============================================================================
 *
 * Décisions de David (2026-12-19), journal `docs/wip/ecarts-conformite-conservation-progress.md` :
 *   - D50 : à la suppression d'un compte, ses lignes d'`audit_logs` (son profil, ce qu'il a
 *     fait, ses lignes d'exercices) gardent date et action, perdent les valeurs copiées,
 *     l'IP et le navigateur ; les lignes d'un autre compte sans lien ne bougent pas ;
 *   - D51 : la purge du dimanche est « partielle » quand une étape échoue ;
 *     `background_job_runs` est gardé 1 an ; `account_deletion_audit` est purgée à 1 an,
 *     sauf les lignes dont les fichiers ne sont pas encore retirés du stockage ;
 *   - D48 : un signalement est effacé 90 jours après son traitement, 1 an au plus après
 *     son envoi ; la liste des signalements expirés n'est lisible que par le serveur.
 *
 * DOIT échouer sans la migration `…_purges_conformite.sql`.
 *
 * `pnpm test:integration tests/integration/purges-conformite.test.ts`.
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
type Resultat<T> = { rows: T[]; code: string | null };

interface LigneAudit {
	id: string;
	user_id: string | null;
	action: string;
	table_name: string;
	record_id: string | null;
	old_values: unknown;
	new_values: unknown;
	ip_address: string | null;
	user_agent: string | null;
	created_at: Date;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const service = createServiceRoleClient();

/** Valeurs copiées fictives, reconnaissables. */
const VALEURS = { firstname: 'zz-prenom-fictif', email: 'zz-fictif@test.local' };
const IP = '192.0.2.10';
const NAVIGATEUR = 'zz-navigateur-fictif';

/** Bucket des captures des signalements ; en-tête PNG (le bucket n'accepte que des images). */
const CAPTURES = 'bug-report-screenshots';
const IMAGE = new Uint8Array([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

// ============================================================================
// HELPERS
// ============================================================================

/**
 * Joue une requête sous un rôle de l'API, avec le compte donné dans le jeton, puis annule
 * tout : mêmes droits que par PostgREST, `auth.uid()` réel pour un compte connecté.
 */
async function enTantQue<T extends Record<string, unknown>>(
	role: Role,
	userId: string | null,
	sql: string,
	params: unknown[] = []
): Promise<Resultat<T>> {
	const pg = await getPostgresClient();
	await pg.query('begin');
	try {
		await pg.query(`set local role ${role}`);
		await pg.query(`select set_config('request.jwt.claims', $1, true)`, [
			JSON.stringify(userId ? { sub: userId, role } : { role })
		]);
		const { rows } = await pg.query<T>(sql, params);
		return { rows, code: null };
	} catch (err) {
		const code = (err as { code?: string }).code;
		if (!code) throw err;
		return { rows: [], code };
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

/** Passage de la tâche posé par le propriétaire de la base, commencé il y a `age`. */
async function passage(age: string): Promise<string> {
	const pg = await getPostgresClient();
	const { rows } = await pg.query<{ id: string }>(
		`insert into public.background_job_runs (job_name, status, started_at, completed_at)
		 values ('zz_tache_de_test', 'success', now() - $1::interval, now() - $1::interval)
		 returning id`,
		[age]
	);
	return rows[0].id;
}

/** Trace de suppression de compte, demandée il y a `age`. */
async function traceSuppression(
	age: string,
	statut: string,
	cleanupResult: Record<string, unknown> | null,
	fichiersRetires: boolean
): Promise<string> {
	const pg = await getPostgresClient();
	const { rows } = await pg.query<{ id: string }>(
		`insert into public.account_deletion_audit
		   (email_hash, status, cleanup_result, requested_at, completed_at, storage_removed_at)
		 values ('zz-empreinte', $1, $2::jsonb, now() - $3::interval, now() - $3::interval,
		   case when $4 then now() - $3::interval end)
		 returning id`,
		[statut, cleanupResult === null ? null : JSON.stringify(cleanupResult), age, fichiersRetires]
	);
	return rows[0].id;
}

async function existe(table: string, id: string): Promise<boolean> {
	const pg = await getPostgresClient();
	const { rows } = await pg.query(`select 1 from ${table} where id = $1`, [id]);
	return rows.length === 1;
}

/** Signalement posé par le propriétaire de la base (hors gardes de l'API). */
async function signalement(
	auteur: string,
	statut: string,
	creeIlYa: string,
	traiteIlYa: string | null
): Promise<string> {
	const pg = await getPostgresClient();
	const { rows } = await pg.query<{ id: string }>(
		`insert into public.bug_reports
		   (user_id, category, title, description, status, created_at, updated_at, resolved_at)
		 values ($1, 'bug', 'zz-signalement', 'zz-description fictive assez longue', $2,
		   now() - $3::interval, now() - $3::interval,
		   case when $4::text is null then null else now() - $4::interval end)
		 returning id`,
		[auteur, statut, creeIlYa, traiteIlYa]
	);
	return rows[0].id;
}

/**
 * Lance la purge du dimanche dans une transaction annulée, après `preparer` (qui y pose
 * de quoi faire échouer une étape), et rend le statut écrit de son passage.
 */
async function statutDeLaPurge(preparer: string[] = []): Promise<string> {
	const pg = await getPostgresClient();
	await pg.query('begin');
	try {
		for (const sql of preparer) await pg.query(sql);
		await pg.query('select public.run_cleanup_expired_data()');
		const { rows } = await pg.query<{ status: string }>(
			`select status from public.background_job_runs
			 where job_name = 'retention_cleanup' order by started_at desc limit 1`
		);
		return rows[0].status;
	} finally {
		await pg.query('rollback');
	}
}

/** Déclencheur qui fait échouer tout effacement de `table` (étape de purge en échec). */
function echecSur(table: string): string[] {
	return [
		`create function pg_temp.zz_echec() returns trigger language plpgsql as $$
		 begin raise exception 'zz-echec provoque'; end; $$`,
		`create trigger zz_echec before delete on public.${table}
		 for each statement execute function pg_temp.zz_echec()`
	];
}

// ============================================================================
// TESTS
// ============================================================================

describe('purges de conformité (D48, D50, D51)', () => {
	let teacherId: string;
	let adminId: string;

	beforeAll(async () => {
		await cleanupAllTestData();
		teacherId = (await TestData.profile().withRole('teacher').create()).id;
		adminId = (await TestData.profile().withRole('admin').create()).id;
	});

	afterAll(async () => {
		const pg = await getPostgresClient();
		await pg.query(`delete from public.background_job_runs where job_name = 'zz_tache_de_test'`);
		await pg.query(`delete from public.account_deletion_audit where email_hash = 'zz-empreinte'`);
		await pg.query(`delete from public.bug_reports where title = 'zz-signalement'`);
		await pg.query(`delete from public.audit_logs where user_agent = $1`, [NAVIGATEUR]);
		await cleanupAllTestData();
	});

	describe('D50 : journal d’audit d’un compte supprimé', () => {
		let eleve: string;
		let autre: string;
		let parLui: string;
		let sonProfilParLeProf: string;
		let sonExercice: string;
		let ligneDeLAutre: string;
		let saCompletion: string;
		let saMaitrise: string;

		beforeAll(async () => {
			eleve = (await TestData.profile().withRole('student').create()).id;
			autre = (await TestData.profile().withRole('student').create()).id;
			// Ce qu'il a fait, son profil modifié par le prof, une ligne d'exercice à lui
			// (identifiant de ligne quelconque, élève dans les valeurs), un camarade sans lien.
			parLui = await ligneAudit(eleve, 'exercise_completions', crypto.randomUUID());
			sonProfilParLeProf = await ligneAudit(teacherId, 'profiles', eleve);
			sonExercice = await ligneAudit(null, 'exercise_completions', crypto.randomUUID(), {
				student_id: eleve,
				completed_at: '2026-01-01'
			});
			ligneDeLAutre = await ligneAudit(autre, 'profiles', autre);
			// Ses lignes d'exercices dont l'audit ne nomme QUE la ligne (modification sans
			// student_id dans le diff) : seul record_id les rattache à lui.
			const pg = await getPostgresClient();
			const exercice = await TestData.exercise(teacherId).create();
			const completion = await pg.query<{ id: string }>(
				`insert into exercise_completions (exercise_id, student_id) values ($1, $2) returning id`,
				[exercice.id, eleve]
			);
			const maitrise = await pg.query<{ id: string }>(
				`insert into student_exercise_mastery (exercise_id, student_id) values ($1, $2)
				 returning id`,
				[exercice.id, eleve]
			);
			saCompletion = await ligneAudit(teacherId, 'exercise_completions', completion.rows[0].id, {
				completed_at: '2026-01-01'
			});
			saMaitrise = await ligneAudit(teacherId, 'student_exercise_mastery', maitrise.rows[0].id, {
				status: 'mastered'
			});

			const { error: rpcError } = await service.rpc('delete_user_account', { p_user_id: eleve });
			expect(rpcError).toBeNull();
			const { error: authError } = await service.auth.admin.deleteUser(eleve);
			expect(authError).toBeNull();
		});

		it('ses lignes gardent date, action, table, auteur et ligne visée, sans valeurs, IP ni navigateur', async () => {
			// Ce qu'il a fait : l'auteur devient NULL avec le compte (clé étrangère
			// audit_logs_user_id_fkey, ON DELETE SET NULL), la ligne reste.
			for (const [id, auteur, table, cible] of [
				[parLui, null, 'exercise_completions', null],
				[sonProfilParLeProf, teacherId, 'profiles', eleve],
				[sonExercice, null, 'exercise_completions', null],
				[saCompletion, teacherId, 'exercise_completions', null],
				[saMaitrise, teacherId, 'student_exercise_mastery', null]
			] as const) {
				const ligne = await lireAudit(id);
				expect(ligne, id).toBeDefined();
				expect(ligne?.old_values).toBeNull();
				expect(ligne?.new_values).toBeNull();
				expect(ligne?.ip_address).toBeNull();
				expect(ligne?.user_agent).toBeNull();
				expect(ligne?.action).toBe('UPDATE');
				expect(ligne?.table_name).toBe(table);
				expect(ligne?.user_id).toBe(auteur);
				if (cible) expect(ligne?.record_id).toBe(cible);
				expect(ligne?.created_at).toBeInstanceOf(Date);
			}
		});

		it('plus aucune ligne d’audit à son nom ne porte de valeurs, cascade comprise', async () => {
			const pg = await getPostgresClient();
			const { rows } = await pg.query<{ n: number }>(
				`select count(*)::int as n from public.audit_logs
				 where (user_id = $1 or (table_name = 'profiles' and record_id = $1)
				        or old_values ->> 'student_id' = $1::text
				        or new_values ->> 'student_id' = $1::text)
				   and (old_values is not null or new_values is not null
				        or ip_address is not null or user_agent is not null)`,
				[eleve]
			);
			expect(rows[0].n).toBe(0);
		});

		it('la ligne d’un autre compte sans lien ne bouge pas', async () => {
			const ligne = await lireAudit(ligneDeLAutre);
			expect(ligne?.new_values).toEqual(VALEURS);
			expect(ligne?.old_values).toEqual(VALEURS);
			expect(ligne?.ip_address).toBe(IP);
			expect(ligne?.user_agent).toBe(NAVIGATEUR);
		});
	});

	describe('D51 : purge du dimanche', () => {
		let passageRecent: string;
		let passageAncien: string;
		let fichiersARetirer: string;
		let fichiersRetires: string;
		let sansFichiers: string;
		let listeVide: string;
		let traceRecente: string;
		let sansCleDeFichiers: string;
		let echecAvecFichiers: string;

		beforeAll(async () => {
			passageRecent = await passage('200 days');
			passageAncien = await passage('400 days');
			const chemins = { storage_paths: { 'bug-report-screenshots': ['zz/zz/capture.png'] } };
			fichiersARetirer = await traceSuppression('2 years', 'completed', chemins, false);
			fichiersRetires = await traceSuppression('2 years', 'completed', chemins, true);
			sansFichiers = await traceSuppression('2 years', 'rate_limited', null, false);
			listeVide = await traceSuppression(
				'2 years',
				'failed',
				{ storage_paths: { 'chat-attachments': [] } },
				false
			);
			traceRecente = await traceSuppression('1 month', 'completed', chemins, true);
			// Résultat de nettoyage sans liste de fichiers lisible : on ne sait pas ce qui reste.
			sansCleDeFichiers = await traceSuppression(
				'2 years',
				'completed',
				{ messages_deleted: 1 },
				false
			);
			// Suppression en échec qui porte des fichiers : gardée (écart L217 du registre).
			echecAvecFichiers = await traceSuppression('2 years', 'failed', chemins, false);

			const pg = await getPostgresClient();
			await pg.query('select public.run_cleanup_expired_data()');
		});

		it('passages des tâches : 200 jours gardé, 400 jours effacé', async () => {
			expect(await existe('public.background_job_runs', passageRecent)).toBe(true);
			expect(await existe('public.background_job_runs', passageAncien)).toBe(false);
		});

		it('le passage annonce 1 an de conservation des passages', async () => {
			const pg = await getPostgresClient();
			const { rows } = await pg.query<{ metadata: Record<string, unknown> }>(
				`select metadata from public.background_job_runs
				 where job_name = 'retention_cleanup' order by started_at desc limit 1`
			);
			// Clés posées au démarrage, remplacées à la fin : les durées restent visibles.
			expect(rows[0].metadata).toMatchObject({
				retention_periods: { background_job_runs_days: 365, account_deletion_audit_days: 365 }
			});
		});

		it('traces de suppression de plus d’un an : effacées si plus aucun fichier à retirer', async () => {
			expect(await existe('public.account_deletion_audit', fichiersRetires)).toBe(false);
			expect(await existe('public.account_deletion_audit', sansFichiers)).toBe(false);
			expect(await existe('public.account_deletion_audit', listeVide)).toBe(false);
		});

		it('trace de plus d’un an aux fichiers pas encore retirés : gardée', async () => {
			expect(await existe('public.account_deletion_audit', fichiersARetirer)).toBe(true);
		});

		it('trace de plus d’un an au résultat sans liste de fichiers : gardée', async () => {
			expect(await existe('public.account_deletion_audit', sansCleDeFichiers)).toBe(true);
		});

		it('suppression en échec de plus d’un an, avec fichiers : gardée', async () => {
			expect(await existe('public.account_deletion_audit', echecAvecFichiers)).toBe(true);
		});

		it('trace récente : gardée', async () => {
			expect(await existe('public.account_deletion_audit', traceRecente)).toBe(true);
		});

		it('toutes les étapes réussies : « success »', async () => {
			expect(await statutDeLaPurge()).toBe('success');
		});

		it('une étape en échec : « partial »', async () => {
			expect(await statutDeLaPurge(echecSur('user_presence'))).toBe('partial');
		});

		it('une sous-purge isolée en échec (mesures de performance) : « partial »', async () => {
			expect(await statutDeLaPurge(echecSur('web_vital_samples'))).toBe('partial');
		});

		it('la purge des traces de suppression en échec : « partial »', async () => {
			expect(await statutDeLaPurge(echecSur('account_deletion_audit'))).toBe('partial');
		});
	});

	describe('D48 : signalements expirés', () => {
		let traite91: string;
		let nonTraite366: string;
		let traite89: string;
		let rouvert: string;
		let auteur: string;
		const deposes: string[] = [];

		beforeAll(async () => {
			auteur = (await TestData.profile().withRole('student').create()).id;
			traite91 = await signalement(auteur, 'resolved', '120 days', '91 days');
			nonTraite366 = await signalement(auteur, 'pending', '366 days', null);
			traite89 = await signalement(auteur, 'wont_fix', '120 days', '89 days');
			// Rouvert : la date de traitement est effacée, le compteur repart.
			rouvert = await signalement(auteur, 'pending', '200 days', null);
			// Dossier du signalement expiré : capture actuelle, ancienne capture restée, et un
			// fichier dans le dossier d'un autre signalement (jamais rendu avec celui-ci).
			for (const chemin of [
				`${auteur}/${traite91}/actuelle.png`,
				`${auteur}/${traite91}/ancienne.png`,
				`${auteur}/${rouvert}/autre.png`
			]) {
				const { error } = await service.storage
					.from(CAPTURES)
					.upload(chemin, IMAGE, { contentType: 'image/png', upsert: true });
				if (error) throw new Error(`dépôt de ${chemin} impossible : ${error.message}`);
				deposes.push(chemin);
			}
		});

		afterAll(async () => {
			await service.storage.from(CAPTURES).remove(deposes);
		});

		it('le serveur liste les signalements expirés, et eux seuls', async () => {
			const { rows, code } = await enTantQue<{
				id: string;
				screenshot_path: string | null;
				storage_paths: string[];
			}>('service_role', null, 'select * from public.list_expired_bug_reports(100)');
			expect(code).toBeNull();
			const ids = rows.map((r) => r.id);
			expect(ids).toContain(traite91);
			expect(ids).toContain(nonTraite366);
			expect(ids).not.toContain(traite89);
			expect(ids).not.toContain(rouvert);
			expect(Object.keys(rows[0]).sort()).toEqual([
				'id',
				'screenshot_path',
				'storage_paths',
				'user_id'
			]);
		});

		it('rend tous les fichiers du dossier du signalement, et ceux-là seuls', async () => {
			const { rows, code } = await enTantQue<{ id: string; storage_paths: string[] }>(
				'service_role',
				null,
				'select * from public.list_expired_bug_reports(100)'
			);
			expect(code).toBeNull();
			const ligne = rows.find((r) => r.id === traite91);
			expect(ligne?.storage_paths).toEqual([
				`${auteur}/${traite91}/actuelle.png`,
				`${auteur}/${traite91}/ancienne.png`
			]);
			expect(rows.find((r) => r.id === nonTraite366)?.storage_paths).toEqual([]);
		});

		it('la liste est bornée', async () => {
			const { rows } = await enTantQue(
				'service_role',
				null,
				'select * from public.list_expired_bug_reports(1)'
			);
			expect(rows).toHaveLength(1);
		});

		it('un compte connecté (admin compris) et le visiteur sont refusés', async () => {
			for (const [role, id] of [
				['authenticated', adminId],
				['authenticated', teacherId],
				['anon', null]
			] as const) {
				const { code } = await enTantQue(
					role,
					id,
					'select * from public.list_expired_bug_reports(100)'
				);
				expect(code, `${role} ${id}`).toBe('42501');
			}
		});

		it('le serveur efface un signalement expiré (aucune clé étrangère ne bloque)', async () => {
			const { data, error } = await service
				.from('bug_reports')
				.delete()
				.eq('id', traite91)
				.select('id');
			expect(error).toBeNull();
			expect(data).toHaveLength(1);
		});
	});
});
