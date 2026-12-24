/**
 * Bilan quotidien des élèves (`run_daily_summaries`), écart V375
 * ==============================================================
 *
 * Phase 0 validée par David le 2026-12-24 (journal `ecarts-bilan-quotidien-progress.md`) :
 *   - à 18 h dans le fuseau de l'école, le lendemain d'un jour de cours, l'élève dont quelque
 *     chose a changé la veille reçoit une notification ; lui seul la lit ;
 *   - ni compte de test, ni membre archivé, ni élève sans changement, ni classe sans cours ;
 *   - les gidouilles gardent leurs décimales ;
 *   - relancer la tâche dans la même heure ne double rien ;
 *   - une panne laisse une ligne « failed » dans `background_job_runs`.
 *
 * L'heure ne dépend pas de l'horloge : l'école reçoit le fuseau fixe où il est 18 h. Chaque
 * cas tourne dans une transaction annulée. DOIT échouer sans la migration
 * `…_bilan_quotidien_repare.sql`.
 *
 * `pnpm test:integration tests/integration/bilan-quotidien.test.ts`.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import type { Client } from 'pg';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';

// ============================================================================
// TYPES
// ============================================================================

interface Bilan {
	student_id: string;
	message: string;
	metadata: Record<string, unknown>;
}

interface Passage {
	status: string;
	error_message: string | null;
	metadata: Record<string, unknown>;
}

// ============================================================================
// CONSTANTES
// ============================================================================

/** Fuseau fixe où il est `heure` h à cet instant (`Etc/GMT` compte à l'envers). */
const FUSEAU_SQL = `
	select 'Etc/GMT' || case when d >= 0 then '-' else '+' end || abs(d) as tz
	from (select case when brut > 12 then brut - 24 when brut < -11 then brut + 24 else brut end as d
	      from (select $1::int - extract(hour from now() at time zone 'UTC')::int as brut) x) y`;

// ============================================================================
// VARIABLES
// ============================================================================

let schoolId: string;
let classId: string;
let eleve: string;
let camarade: string;
let compteTest: string;
let archive: string;

// ============================================================================
// HELPERS
// ============================================================================

/** Joue `corps` dans une transaction toujours annulée, école réglée sur `heure` h. */
async function aLHeure(heure: number, corps: (pg: Client, tz: string) => Promise<void>) {
	const pg = await getPostgresClient();
	await pg.query('begin');
	try {
		const { rows } = await pg.query<{ tz: string }>(FUSEAU_SQL, [heure]);
		const tz = rows[0].tz;
		await pg.query('update public.schools set timezone = $2 where id = $1', [schoolId, tz]);
		await corps(pg, tz);
	} finally {
		await pg.query('rollback');
	}
}

/** Cours de la classe, `decalage` jours avant aujourd'hui dans le fuseau. */
async function cours(pg: Client, tz: string, decalage = 1) {
	await pg.query(
		`insert into public.class_schedules (class_id, day_of_week, start_time, end_time)
		 values ($1, extract(dow from (now() at time zone $2)::date - $3::int)::int, '10:00', '11:00')`,
		[classId, tz, decalage]
	);
}

/** Gidouilles gagnées ou perdues à midi, `decalage` jours avant aujourd'hui. */
async function gidouilles(pg: Client, tz: string, studentId: string, delta: number, decalage = 1) {
	await pg.query(
		`insert into public.gidouilles_activity (student_id, class_id, delta, reason, created_at)
		 values ($1, $2, $3, 'zz-bilan',
		         ((now() at time zone $4)::date - $5::int + time '12:00') at time zone $4)`,
		[studentId, classId, delta, tz, decalage]
	);
}

/**
 * Avertissement donné à midi il y a `donne` jours, retiré à 13 h il y a `retire` jours.
 * Clés étrangères et triggers coupés le temps de l'écriture : ni période ni prof à créer.
 */
async function avertissement(pg: Client, tz: string, donne: number, retire: number | null) {
	await pg.query('set local session_replication_role = replica');
	await pg.query(
		`insert into public.student_warnings
		   (student_id, class_id, academic_period_id, warning_type, created_by, created_at, deleted_at)
		 values ($1, $2, gen_random_uuid(), 'C', gen_random_uuid(),
		         ((now() at time zone $3)::date - $4::int + time '12:00') at time zone $3,
		         ((now() at time zone $3)::date - $5::int + time '13:00') at time zone $3)`,
		[eleve, classId, tz, donne, retire]
	);
	await pg.query('set local session_replication_role = origin');
}

async function lancer(pg: Client) {
	await pg.query('select public.run_daily_summaries()');
}

async function bilans(pg: Client): Promise<Bilan[]> {
	const { rows } = await pg.query<Bilan>(
		`select target_user_ids[1] as student_id, message, metadata
		 from public.notifications
		 where system_event_type = 'daily_summary' and target_user_ids && $1::uuid[]`,
		[[eleve, camarade, compteTest, archive]]
	);
	return rows;
}

/** Dernier passage de la tâche noté pendant la transaction. */
async function passage(pg: Client): Promise<Passage | undefined> {
	const { rows } = await pg.query<Passage>(
		`select status, error_message, metadata from public.background_job_runs
		 where job_name = 'daily_summaries' and started_at = now()`
	);
	return rows[0];
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	const pg = await getPostgresClient();
	const ecole = await pg.query<{ id: string }>(
		`insert into public.schools (name, country, city, timezone)
		 values ('ZZ école bilan', 'France', 'ZZ', 'Europe/Paris') returning id`
	);
	schoolId = ecole.rows[0].id;

	// Le prof d'abord : créer une classe ouvre une conversation à son nom.
	await TestData.profile().withRole('teacher').create();
	const profil = () => TestData.profile().withRole('student').create();
	eleve = (await profil()).id;
	camarade = (await profil()).id;
	compteTest = (await profil()).id;
	archive = (await profil()).id;
	const tous = [eleve, camarade, compteTest, archive];
	await pg.query('update public.profiles set school_id = $2 where id = any($1)', [tous, schoolId]);
	await pg.query('update public.profiles set is_test = false where id = any($1)', [
		[eleve, camarade, archive]
	]);
	await pg.query('update public.profiles set is_test = true where id = $1', [compteTest]);

	const classe = await pg.query<{ id: string }>(
		`insert into public.classes (name, school_id, is_active, join_code)
		 values ('ZZ bilan', $1, true, $2) returning id`,
		[schoolId, crypto.randomUUID().slice(0, 8).toUpperCase()]
	);
	classId = classe.rows[0].id;
	await pg.query(
		`insert into public.class_members (class_id, student_id, status)
		 select $1, unnest($2::uuid[]), 'active'`,
		[classId, [eleve, camarade, compteTest]]
	);
	await pg.query(
		`insert into public.class_members (class_id, student_id, status, left_at)
		 values ($1, $2, 'archived', now())`,
		[classId, archive]
	);
});

afterAll(async () => {
	const pg = await getPostgresClient();
	await pg.query('delete from public.classes where id = $1', [classId]);
	await cleanupAllTestData();
	await pg.query('delete from public.schools where id = $1', [schoolId]);
});

// ============================================================================
// TESTS
// ============================================================================

describe('bilan quotidien (V375)', () => {
	it('part à 18 h, avec les décimales, pour le seul élève réel, actif, dont quelque chose a changé', async () => {
		await aLHeure(18, async (pg, tz) => {
			await cours(pg, tz);
			await gidouilles(pg, tz, eleve, 1.25);
			await gidouilles(pg, tz, eleve, 0.25);
			await gidouilles(pg, tz, eleve, -0.4);
			await gidouilles(pg, tz, compteTest, 3);
			await gidouilles(pg, tz, archive, 3);
			await lancer(pg);

			expect(await passage(pg)).toMatchObject({ status: 'success', error_message: null });
			const recus = await bilans(pg);
			expect(recus.map((b) => b.student_id)).toEqual([eleve]);
			expect(recus[0].message).not.toBe('');
			expect(recus[0].metadata).toMatchObject({
				class_name: 'ZZ bilan',
				gidouilles_gained: 1.5,
				gidouilles_lost: 0.4,
				bonus_gained: 0,
				warnings_issued: 0
			});
			const { rows } = await pg.query(
				`select gidouilles_gained::float8 as g, gidouilles_lost::float8 as p
				 from public.daily_summaries where student_id = $1`,
				[eleve]
			);
			expect(rows).toEqual([{ g: 1.5, p: 0.4 }]);
		});
	});

	it('un gain de moins d’une demi-gidouille compte', async () => {
		await aLHeure(18, async (pg, tz) => {
			await cours(pg, tz);
			await gidouilles(pg, tz, eleve, 0.25);
			await lancer(pg);
			expect((await bilans(pg)).map((b) => b.metadata.gidouilles_gained)).toEqual([0.25]);
		});
	});

	it('l’élève lit son bilan, son camarade ne le voit pas', async () => {
		await aLHeure(18, async (pg, tz) => {
			await cours(pg, tz);
			await gidouilles(pg, tz, eleve, 2);
			await lancer(pg);

			const vus: Record<string, number> = {};
			for (const id of [eleve, camarade]) {
				await pg.query('set local role authenticated');
				await pg.query(`select set_config('request.jwt.claims', $1, true)`, [
					JSON.stringify({ sub: id, role: 'authenticated' })
				]);
				const { rows } = await pg.query<{ n: number }>(
					`select (select count(*) from public.notifications
					         where system_event_type = 'daily_summary')::int
					      + (select count(*) from public.daily_summaries)::int as n`
				);
				vus[id] = rows[0].n;
				await pg.query('reset role');
			}
			expect(vus).toEqual({ [eleve]: 2, [camarade]: 0 });
		});
	});

	it('relancée dans la même heure, la tâche ne double rien et réussit', async () => {
		await aLHeure(18, async (pg, tz) => {
			await cours(pg, tz);
			await gidouilles(pg, tz, eleve, 2);
			await lancer(pg);
			await lancer(pg);
			expect(await bilans(pg)).toHaveLength(1);
			const { rows } = await pg.query<{ status: string }>(
				`select status from public.background_job_runs
				 where job_name = 'daily_summaries' and started_at = now()`
			);
			expect(rows.map((r) => r.status)).toEqual(['success', 'success']);
		});
	});

	it('rien hors de 18 h, sans cours la veille, ou pour un jour plus ancien', async () => {
		await aLHeure(17, async (pg, tz) => {
			await cours(pg, tz);
			await gidouilles(pg, tz, eleve, 2);
			await lancer(pg);
			expect(await bilans(pg)).toEqual([]);
		});
		await aLHeure(18, async (pg, tz) => {
			await cours(pg, tz, 2);
			await gidouilles(pg, tz, eleve, 2);
			await lancer(pg);
			expect(await bilans(pg)).toEqual([]);
		});
		await aLHeure(18, async (pg, tz) => {
			await cours(pg, tz);
			await gidouilles(pg, tz, eleve, 2, 2);
			await lancer(pg);
			expect(await passage(pg)).toMatchObject({ status: 'success' });
			expect(await bilans(pg)).toEqual([]);
		});
	});

	it('avertissement donné puis retiré le même jour : l’élève n’en entend pas parler', async () => {
		await aLHeure(18, async (pg, tz) => {
			await cours(pg, tz);
			await avertissement(pg, tz, 1, 1);
			await lancer(pg);
			expect(await passage(pg)).toMatchObject({ status: 'success' });
			expect(await bilans(pg)).toEqual([]);
		});
	});

	it('avertissement : « reçu » le jour où il est donné, « retiré » le jour où il est retiré', async () => {
		await aLHeure(18, async (pg, tz) => {
			await cours(pg, tz);
			await avertissement(pg, tz, 1, null);
			await avertissement(pg, tz, 1, 0);
			await avertissement(pg, tz, 3, 1);
			await lancer(pg);
			expect((await bilans(pg)).map((b) => b.metadata)).toMatchObject([
				{ warnings_issued: 2, warnings_removed: 1 }
			]);
		});
	});

	it('une panne laisse une ligne « failed » et aucun bilan à moitié parti', async () => {
		await aLHeure(18, async (pg, tz) => {
			await cours(pg, tz);
			await gidouilles(pg, tz, eleve, 2);
			// Panne provoquée après l'écriture du bilan : la notification est refusée.
			await pg.query(
				`alter table public.notifications add constraint zz_panne
				 check (system_event_type is distinct from 'daily_summary') not valid`
			);
			await lancer(pg);

			const trace = await passage(pg);
			expect(trace?.status).toBe('failed');
			expect(trace?.error_message).toContain('zz_panne');
			const { rows } = await pg.query('select 1 from public.daily_summaries where class_id = $1', [
				classId
			]);
			expect(rows).toEqual([]);
		});
	});
});
