/**
 * « Aujourd'hui » dans « Mon travail » : le calendrier lu par l'élève (base locale)
 * ================================================================================
 *
 * Module : src/lib/server/student-today.ts ; migration
 * 20261215170547_eleve_lit_vacances_de_son_ecole.sql (Q8, David le 2026-12-15).
 * Règles : docs/wip/aujourd-hui-progress.md, PR 1 ; PR 2 : automatismes du jour
 * (niveau de la classe, points ⚡, modèles publiés et traces lus par l'élève).
 *
 * Lu par le client CONNECTÉ de l'élève : un refus RLS sur les vacances rendrait
 * zéro ligne sans erreur, et le prochain cours tomberait en pleines vacances.
 * Le décor est posé par `pg` (superutilisateur).
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import type { Client } from 'pg';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import { getStudentToday, readAutomatismeCandidates } from '#lib/server/student-today.ts';
import type { Database } from '#lib/types/database.ts';
import type { StudentWorkInbox, WorkItem } from '#lib/types/student-inbox.ts';

// ============================================================================
// CONSTANTS
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const MS_PER_DAY = 86_400_000;

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let eleveId: string;
let eleve: SupabaseClient<Database>;
let ecoleId: string;
let classeId: string;
/** Jour de référence ; les vacances vont de J-1 à J+3. */
let today: string;
/** Modèles posés par le décor des automatismes (retirés à la fin). */
const modeles: string[] = [];

// ============================================================================
// FUNCTIONS
// ============================================================================

function isoPlus(days: number): string {
	return new Date(Date.parse(`${today}T00:00:00Z`) + days * MS_PER_DAY).toISOString().slice(0, 10);
}

/** Midi à Paris (11 h UTC en hiver, 10 h en été : le jour civil est le même). */
function midi(iso: string): Date {
	return new Date(`${iso}T11:00:00Z`);
}

async function un<T>(query: string, params: unknown[] = []): Promise<T> {
	const { rows } = await pg.query(query, params);
	expect(rows).toHaveLength(1);
	return rows[0] as T;
}

function travail(itemId: string, dueDate: string): WorkItem {
	return {
		source: 'homework',
		itemId,
		assignmentId: itemId,
		title: itemId,
		classId: classeId,
		className: 'Classe ZZ',
		via: 'class',
		dueAt: `${dueDate}T23:59:59.999Z`,
		status: 'todo',
		viewed: false,
		doneAt: null,
		href: '',
		assignedAt: `${today}T00:00:00.000Z`
	};
}

function boite(items: WorkItem[]): StudentWorkInbox {
	return { late: [], thisWeek: items, later: [], noDeadline: [], doneRecently: [] };
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	pg = await getPostgresClient();
	today = (await un<{ d: string }>(`select to_char(current_date, 'YYYY-MM-DD') as d`)).d;

	ecoleId = (
		await un<{ id: string }>(
			`insert into public.schools (name, city, country) values ('École ZZ aujourd-hui', 'Ville ZZ', 'France') returning id`
		)
	).id;
	const annee = await un<{ id: string }>(
		`insert into public.school_years (school_id, name, start_date, end_date, is_active)
		 values ($1, 'Année ZZ', $2, $3, true) returning id`,
		[ecoleId, isoPlus(-200), isoPlus(200)]
	);
	await pg.query(
		`insert into public.school_holidays (school_year_id, name, start_date, end_date)
		 values ($1, 'Vacances ZZ', $2, $3)`,
		[annee.id, isoPlus(-1), isoPlus(3)]
	);

	// Le prof d'abord : ajouter un élève à une classe ouvre sa conversation avec lui.
	await TestData.profile().withRole('teacher').create();
	const e = await TestData.profile().withRole('student').create();
	eleveId = e.id;
	await pg.query('update public.profiles set school_id = $1 where id = $2', [ecoleId, eleveId]);

	classeId = ((await TestData.class().create()) as { id: string }).id;
	await pg.query('update public.classes set school_id = $1 where id = $2', [ecoleId, classeId]);
	await pg.query(
		`insert into public.class_members (class_id, student_id, joined_at)
		 values ($1, $2, now() - interval '30 days')`,
		[classeId, eleveId]
	);
	// Cours tous les jours : le prochain cours ne dépend que des vacances.
	for (const day of [0, 1, 2, 3, 4, 5, 6]) {
		await pg.query(
			'insert into public.class_schedules (class_id, day_of_week, start_time, end_time) values ($1, $2, $3, $4)',
			[classeId, day, '08:00', '09:00']
		);
	}

	eleve = createClient<Database>(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
	const { error } = await eleve.auth.signInWithPassword({
		email: e.email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible : ${error.message}`);
});

afterAll(async () => {
	await pg.query('delete from public.skill_attempts where student_id = $1', [eleveId]);
	if (modeles.length > 0) {
		await pg.query('delete from public.question_template_points where template_id = any($1)', [
			modeles
		]);
		await pg.query('delete from public.question_templates where id = any($1)', [modeles]);
	}
	await pg.query('delete from public.class_schedules where class_id = $1', [classeId]);
	await pg.query('delete from public.schools where id = $1', [ecoleId]);
	await cleanupAllTestData();
	await pg.end();
});

// ============================================================================
// TESTS
// ============================================================================

describe("« Aujourd'hui » lu par l'élève", () => {
	it('en pleines vacances : mode vacances, aucun travail', async () => {
		const view = await getStudentToday(
			eleve,
			eleveId,
			boite([travail('rentree', isoPlus(4))]),
			midi(today)
		);
		expect(view.mode).toBe('holidays');
		expect(view.items).toEqual([]);
	});

	it('la veille des vacances : le prochain cours est celui de la rentrée', async () => {
		// J-2 : le lendemain (J-1) est en vacances, le prochain cours est J+4.
		const view = await getStudentToday(
			eleve,
			eleveId,
			boite([travail('rentree', isoPlus(4)), travail('apres', isoPlus(5))]),
			midi(isoPlus(-2))
		);
		expect(view.mode).toBe('school');
		expect(view.items.map((line) => line.item.itemId)).toEqual(['rentree']);
	});

	it("l'été : l'année de l'école finie et aucune en cours, c'est les vacances", async () => {
		// L'année va jusqu'à J+200 ; à J+230, plus d'année en cours (David, 2026-12-15).
		const view = await getStudentToday(
			eleve,
			eleveId,
			boite([travail('demain', isoPlus(231))]),
			midi(isoPlus(230))
		);
		expect(view.mode).toBe('holidays');
		expect(view.items).toEqual([]);
	});

	it("année finie depuis plus de 100 jours : plus l'été (année suivante oubliée)", async () => {
		// Fin d'année à J+200 ; J+310 = 110 jours après (David, 2026-12-15).
		const view = await getStudentToday(
			eleve,
			eleveId,
			boite([travail('demain', isoPlus(311))]),
			midi(isoPlus(310))
		);
		expect(view.mode).toBe('school');
		expect(view.items.map((line) => line.item.itemId)).toEqual(['demain']);
	});

	it("le dernier jour de l'année scolaire n'est pas encore l'été", async () => {
		const view = await getStudentToday(eleve, eleveId, boite([]), midi(isoPlus(200)));
		expect(view.mode).toBe('school');
	});

	it("une école sans aucune année saisie n'est jamais en vacances", async () => {
		const sansAnnee = (
			await un<{ id: string }>(
				`insert into public.schools (name, city, country) values ('École ZZ sans année', 'Ville ZZ', 'France') returning id`
			)
		).id;
		const autre = await TestData.profile().withRole('student').create();
		await pg.query('update public.profiles set school_id = $1 where id = $2', [
			sansAnnee,
			autre.id
		]);
		const autreClasse = ((await TestData.class().create()) as { id: string }).id;
		await pg.query('update public.classes set school_id = $1 where id = $2', [
			sansAnnee,
			autreClasse
		]);
		await pg.query(
			`insert into public.class_members (class_id, student_id, joined_at)
			 values ($1, $2, now() - interval '30 days')`,
			[autreClasse, autre.id]
		);
		const client = createClient<Database>(SUPABASE_URL, ANON_KEY, {
			auth: { persistSession: false, autoRefreshToken: false }
		});
		const { error } = await client.auth.signInWithPassword({
			email: autre.email,
			password: DEFAULT_TEST_PASSWORD
		});
		if (error) throw new Error(`connexion impossible : ${error.message}`);
		try {
			const view = await getStudentToday(client, autre.id, boite([]), midi(today));
			expect(view.mode).toBe('school');
		} finally {
			await pg.query('delete from public.schools where id = $1', [sansAnnee]);
		}
	});

	it('hors vacances : le prochain cours est le lendemain', async () => {
		const view = await getStudentToday(
			eleve,
			eleveId,
			boite([travail('demain', isoPlus(11)), travail('apres', isoPlus(12))]),
			midi(isoPlus(10))
		);
		expect(view.mode).toBe('school');
		expect(view.items.map((line) => line.item.itemId)).toEqual(['demain']);
	});
});

describe('« Automatismes du jour » lus par l’élève (PR 2)', () => {
	/**
	 * 6 modèles publiés de 6 points ⚡ automatisme de 1re spé, plus un brouillon et
	 * une carte de cours (publiée) sur deux autres points : jamais tirés.
	 */
	beforeAll(async () => {
		const { rows: points } = await pg.query<{ point_id: string; node_id: string }>(
			`select a.point_id, p.node_id from public.curriculum_point_automatismes a
			 join public.curriculum_points p on p.id = a.point_id
			 where a.grade = '1_SPE' and p.archived_at is null order by a.point_id limit 8`
		);
		expect(points).toHaveLength(8);
		for (const [index, { point_id, node_id }] of points.entries()) {
			const status = index === 6 ? 'draft' : 'published';
			const options = index === 7 ? { courseCard: true } : {};
			// Un lien vers un point exige le modèle rangé sur le nœud du point
			const id = (
				await un<{ id: string }>(
					`insert into public.question_templates
					   (type, title, level, grades, status, variations, classification_node_id, options)
					 values ('numerical_exact', $1, 1, '{1_SPE}', $2, '[{}]'::jsonb, $3, $4) returning id`,
					[`Automatisme ZZ ${index}`, status, node_id, options]
				)
			).id;
			modeles.push(id);
			await pg.query(
				'insert into public.question_template_points (template_id, point_id) values ($1, $2)',
				[id, point_id]
			);
		}
		// Un modèle publié d'un point ⚡ de 3e seulement (ceux de 2de le sont tous aussi
		// en 1re spé) : jamais candidat en 1re spé
		const troisieme = await un<{ point_id: string; node_id: string }>(
			`select a.point_id, p.node_id from public.curriculum_point_automatismes a
			 join public.curriculum_points p on p.id = a.point_id
			 where a.grade = '3' and p.archived_at is null
			   and not exists (select 1 from public.curriculum_point_automatismes b
			                   where b.point_id = a.point_id and b.grade = '1_SPE')
			 order by a.point_id limit 1`
		);
		const idTroisieme = (
			await un<{ id: string }>(
				`insert into public.question_templates
				   (type, title, level, grades, status, variations, classification_node_id)
				 values ('numerical_exact', 'Automatisme ZZ 3e', 1, '{3}', 'published', '[{}]'::jsonb, $1)
				 returning id`,
				[troisieme.node_id]
			)
		).id;
		modeles.push(idTroisieme);
		await pg.query(
			'insert into public.question_template_points (template_id, point_id) values ($1, $2)',
			[idTroisieme, troisieme.point_id]
		);
		await pg.query(`update public.classes set grade = '1_SPE' where id = $1`, [classeId]);
	});

	it('candidats : les modèles publiés du niveau, ni brouillon, ni carte de cours, ni autre niveau', async () => {
		const candidats = await readAutomatismeCandidates(eleve, '1_SPE');
		const miens = candidats
			.map((candidat) => candidat.templateId)
			.filter((id) => modeles.includes(id))
			.sort();
		expect(miens).toEqual(modeles.slice(0, 6).sort());
	});

	function modelesDuLien(href: string | null): string[] {
		expect(href).not.toBeNull();
		const params = new URL(href ?? '', 'https://exemple.test').searchParams;
		const lignes = JSON.parse(decodeURIComponent(params.get('modeles') ?? '[]')) as {
			templateId: string;
		}[];
		return lignes.map((ligne) => ligne.templateId);
	}

	it('élève de 1re spé : 5 modèles publiés des automatismes de son niveau', async () => {
		const view = await getStudentToday(eleve, eleveId, boite([]), new Date());
		const ids = modelesDuLien(view.automatismesHref);
		expect(ids).toHaveLength(5);
		expect(new Set(ids).size).toBe(5);
		// Ni le brouillon (7e modèle) ni la carte de cours (8e)
		for (const id of ids) expect(modeles.slice(0, 6)).toContain(id);
	});

	it('recharger la page redonne la même série', async () => {
		const a = await getStudentToday(eleve, eleveId, boite([]), new Date());
		const b = await getStudentToday(eleve, eleveId, boite([]), new Date());
		expect(b.automatismesHref).toBe(a.automatismesHref);
	});

	it('série du jour faite : la ligne disparaît', async () => {
		const view = await getStudentToday(eleve, eleveId, boite([]), new Date());
		const ids = modelesDuLien(view.automatismesHref);
		for (const id of ids) {
			await pg.query(
				`insert into public.skill_attempts (student_id, source, template_id, success, created_at)
				 values ($1, 'auto', $2, true, now())`,
				[eleveId, id]
			);
		}
		try {
			const apres = await getStudentToday(eleve, eleveId, boite([]), new Date());
			expect(apres.automatismesHref).toBeNull();
		} finally {
			await pg.query('delete from public.skill_attempts where student_id = $1', [eleveId]);
		}
	});

	it('minuit à Paris : une réponse à 0 h 30 compte, une à 23 h 30 la veille non', async () => {
		const jourParis = (
			await un<{ d: string }>(
				`select to_char((now() at time zone 'Europe/Paris')::date, 'YYYY-MM-DD') as d`
			)
		).d;
		const view = await getStudentToday(eleve, eleveId, boite([]), midi(jourParis));
		const ids = modelesDuLien(view.automatismesHref);
		const repondre = async (heureParis: string) => {
			for (const id of ids) {
				await pg.query(
					`insert into public.skill_attempts (student_id, source, template_id, success, created_at)
					 values ($1, 'auto', $2, true, ($3::date + $4::time) at time zone 'Europe/Paris')`,
					[eleveId, id, jourParis, heureParis]
				);
			}
		};
		try {
			// 23 h 30 la veille, heure de Paris : pas aujourd'hui
			await pg.query('delete from public.skill_attempts where student_id = $1', [eleveId]);
			for (const id of ids) {
				await pg.query(
					`insert into public.skill_attempts (student_id, source, template_id, success, created_at)
					 values ($1, 'auto', $2, true, ($3::date - 1 + time '23:30') at time zone 'Europe/Paris')`,
					[eleveId, id, jourParis]
				);
			}
			const veille = await getStudentToday(eleve, eleveId, boite([]), midi(jourParis));
			expect(veille.automatismesHref).not.toBeNull();

			await repondre('00:30');
			const apres = await getStudentToday(eleve, eleveId, boite([]), midi(jourParis));
			expect(apres.automatismesHref).toBeNull();
		} finally {
			await pg.query('delete from public.skill_attempts where student_id = $1', [eleveId]);
		}
	});

	it('réponses d’hier : la série d’aujourd’hui reste à faire', async () => {
		const view = await getStudentToday(eleve, eleveId, boite([]), new Date());
		const ids = modelesDuLien(view.automatismesHref);
		for (const id of ids) {
			await pg.query(
				`insert into public.skill_attempts (student_id, source, template_id, success, created_at)
				 values ($1, 'auto', $2, true, now() - interval '2 days')`,
				[eleveId, id]
			);
		}
		try {
			const apres = await getStudentToday(eleve, eleveId, boite([]), new Date());
			expect(apres.automatismesHref).not.toBeNull();
		} finally {
			await pg.query('delete from public.skill_attempts where student_id = $1', [eleveId]);
		}
	});

	it('élève de 2de : pas de ligne', async () => {
		await pg.query(`update public.classes set grade = '2' where id = $1`, [classeId]);
		try {
			const view = await getStudentToday(eleve, eleveId, boite([]), new Date());
			expect(view.automatismesHref).toBeNull();
		} finally {
			await pg.query(`update public.classes set grade = '1_SPE' where id = $1`, [classeId]);
		}
	});
});
