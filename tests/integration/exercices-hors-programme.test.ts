/**
 * Exercices hors programme (ADR 0058, chantier aller-plus-loin, PR 2) — base locale requise
 * ============================================================================
 *
 * Comportements validés par David le 2026-12-24 : la case « Hors programme » exige un niveau choisi
 * à la main, exclut les points du programme (dans les deux sens) et coupe le niveau calculé. Accès :
 * la case se lit avec l'exercice ; la note du prof, par l'auteur et l'admin seulement.
 *
 * Doit échouer sans la migration 20261224070502.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll, afterEach } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	exportBackupJSON,
	exportBackupSQL,
	restoreFromBackup
} from '#lib/server/admin/exercise-backup.ts';
import type { ExerciseBackup } from '#lib/server/validation/backup.ts';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

type LocalClient = SupabaseClient<Database>;

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const clientOptions = { auth: { persistSession: false, autoRefreshToken: false } };

/** Service : décor et relecture seulement, jamais pour une assertion d'accès. */
const service = createServiceRoleClient();
const anon: LocalClient = createClient<Database>(SUPABASE_URL, ANON_KEY, clientOptions);

const NOTE = 'Programme de 2012';

async function clientFor(email: string): Promise<LocalClient> {
	const client = createClient<Database>(SUPABASE_URL, ANON_KEY, clientOptions);
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible : ${error.message}`);
	return client;
}

async function must<T>(
	query: PromiseLike<{ data: T; error: { message: string } | null }>
): Promise<NonNullable<T>> {
	const { data, error } = await query;
	if (error) throw new Error(error.message);
	return data as NonNullable<T>;
}

describe('exercices hors programme', () => {
	let teacherId: string;
	let studentId: string;
	let teacher: LocalClient;
	let adminId: string;
	let admin: LocalClient;
	let student: LocalClient;
	let spot: { node: string; point: string };
	let emptyNode: string;

	async function exercise(
		row: Partial<Database['public']['Tables']['exercises']['Insert']> = {},
		{ nodes = [] as string[], points = [] as string[] } = {}
	): Promise<string> {
		const { id } = await must(
			service
				.from('exercises')
				.insert({ created_by: teacherId, category: 'application', title: 'Test', ...row })
				.select('id')
				.single()
		);
		if (nodes.length > 0) {
			await must(
				service
					.from('exercise_classifications')
					.insert(nodes.map((node_id) => ({ exercise_id: id, node_id })))
			);
		}
		if (points.length > 0) {
			await must(
				service
					.from('exercise_curriculum_points')
					.insert(points.map((point_id) => ({ exercise_id: id, point_id })))
			);
		}
		return id;
	}

	const offProgramme = (extra: Record<string, unknown> = {}) =>
		exercise({ off_programme: true, extra_grades: ['1_SPE'], ...extra });

	const giveToStudent = (exerciseId: string) =>
		must(
			service.from('exercise_assignments').insert({
				exercise_id: exerciseId,
				assigned_by: teacherId,
				assigned_to_type: 'student',
				student_id: studentId,
				is_active: true
			})
		);

	const writeNote = (exerciseId: string) =>
		must(
			service.from('exercise_off_programme_notes').insert({ exercise_id: exerciseId, note: NOTE })
		);

	const notesOf = async (client: LocalClient, exerciseId: string) =>
		client.from('exercise_off_programme_notes').select('note').eq('exercise_id', exerciseId);

	beforeAll(async () => {
		await cleanupAllTestData();
		const teacherProfile = await TestData.profile().withRole('teacher').create();
		const adminProfile = await TestData.profile().withRole('admin').create();
		const studentProfile = await TestData.profile().withRole('student').create();
		teacherId = teacherProfile.id;
		adminId = adminProfile.id;
		studentId = studentProfile.id;
		teacher = await clientFor(teacherProfile.email);
		admin = await clientFor(adminProfile.email);
		student = await clientFor(studentProfile.email);

		const pg = await getPostgresClient();
		const { rows } = await pg.query(
			`select n.id as node, p.id as point
			   from public.classification_nodes n join public.curriculum_points p on p.node_id = n.id
			  where n.kind = 'notion' and n.archived_at is null and p.archived_at is null
			    and p.grade = '2' order by n.id, p.id limit 1`
		);
		spot = rows[0];
		const [branch] = await must(
			service.from('classification_nodes').select('id').eq('kind', 'branch').limit(1)
		);
		emptyNode = (
			await must(
				service
					.from('classification_nodes')
					.insert({ kind: 'notion', parent_id: branch.id, name: `TEST ${crypto.randomUUID()}` })
					.select('id')
					.single()
			)
		).id;
	});

	afterEach(async () => {
		await must(service.from('exercises').delete().in('created_by', [teacherId, adminId]));
	});

	afterAll(async () => {
		await must(service.from('classification_nodes').delete().eq('id', emptyNode));
		await cleanupAllTestData();
	});

	describe('la case', () => {
		it('décochée par défaut ; le prof la coche avec un niveau choisi à la main', async () => {
			const id = await exercise();
			const { data: before } = await teacher
				.from('exercises')
				.select('off_programme')
				.eq('id', id)
				.single();
			expect(before).toEqual({ off_programme: false });

			const { data, error } = await teacher
				.from('exercises')
				.update({ off_programme: true, extra_grades: ['1_SPE'] })
				.eq('id', id)
				.select('off_programme');
			expect(error).toBeNull();
			expect(data).toEqual([{ off_programme: true }]);
		});

		it('refusée sans niveau, et le dernier niveau ne se retire plus', async () => {
			const id = await exercise();
			const { error } = await teacher
				.from('exercises')
				.update({ off_programme: true })
				.eq('id', id)
				.select('id');
			expect(error?.code).toBe('23514');
			expect(error?.message).toContain('exercises_off_programme_requires_grade');

			const off = await offProgramme();
			const { error: emptied } = await teacher
				.from('exercises')
				.update({ extra_grades: [] })
				.eq('id', off)
				.select('id');
			expect(emptied?.message).toContain('exercises_off_programme_requires_grade');
		});

		it('refusée tant que l’exercice porte un point du programme', async () => {
			const id = await exercise({}, { nodes: [spot.node], points: [spot.point] });
			const check = () =>
				teacher
					.from('exercises')
					.update({ off_programme: true, extra_grades: ['1_SPE'] })
					.eq('id', id)
					.select('id');
			const { error } = await check();
			expect(error?.code).toBe('23514');
			expect(error?.message).toContain('has curriculum points');

			await must(
				teacher.from('exercise_curriculum_points').delete().eq('exercise_id', id).select('point_id')
			);
			expect((await check()).error).toBeNull();
		});

		it('cochée, aucun point ne se pose ; décochée, il se pose de nouveau', async () => {
			const id = await exercise(
				{ off_programme: true, extra_grades: ['1_SPE'] },
				{ nodes: [spot.node] }
			);
			const tag = () =>
				teacher
					.from('exercise_curriculum_points')
					.insert({ exercise_id: id, point_id: spot.point })
					.select('point_id');
			const { error } = await tag();
			expect(error?.code).toBe('23514');
			expect(error?.message).toContain('takes no curriculum point');

			await must(
				teacher.from('exercises').update({ off_programme: false }).eq('id', id).select('id')
			);
			expect((await tag()).error).toBeNull();
		});

		it('un élève qui tente de poser un point n’apprend rien : refus de droits', async () => {
			const id = await offProgramme({ is_public: true });
			const { error } = await student
				.from('exercise_curriculum_points')
				.insert({ exercise_id: id, point_id: spot.point })
				.select('point_id');
			expect(error?.code).toBe('42501');
		});
	});

	describe('le niveau', () => {
		it('hors programme : aucun niveau calculé, ni notion signalée, seulement les niveaux choisis', async () => {
			const id = await exercise({}, { nodes: [spot.node, emptyNode] });
			const levelOf = () =>
				must(teacher.from('exercise_levels').select('*').eq('exercise_id', id).single());
			expect(await levelOf()).toMatchObject({
				basis: 'nodes',
				unlinked_node_ids: [emptyNode],
				off_programme: false
			});

			await must(
				service
					.from('exercises')
					.update({ off_programme: true, extra_grades: ['1_SPE'] })
					.eq('id', id)
			);
			expect(await levelOf()).toEqual({
				exercise_id: id,
				basis: null,
				computed_grades: [],
				unlinked_node_ids: [],
				extra_grades: ['1_SPE'],
				off_programme: true
			});
		});

		it('un exercice au programme de l’année suivante garde son niveau calculé (comportement 5)', async () => {
			const id = await exercise({}, { nodes: [spot.node], points: [spot.point] });
			expect(
				await must(teacher.from('exercise_levels').select('*').eq('exercise_id', id).single())
			).toMatchObject({ basis: 'points', computed_grades: ['2'], off_programme: false });
		});

		it('recherche : trouvé au niveau choisi, pas à un ancien niveau coché', async () => {
			const id = await offProgramme({ extra_grades: ['T_SPE'], grades: ['2'] });
			const old = await exercise({ grades: ['2'] });
			const search = async (p_level: string) =>
				(await must(teacher.rpc('search_exercise_bank', { p_level, p_only_mine: true })))
					.map((row) => row.exercise_id)
					.sort();
			expect(await search('T_SPE')).toEqual([id, old].sort());
			// Décor : sans la case, l'ancien niveau coché compte encore
			expect(await search('2')).toEqual([old]);
			expect(await search('none')).toEqual([]);
		});
	});

	describe('accès', () => {
		it('la case se lit avec l’exercice donné à l’élève ; la note, jamais', async () => {
			const id = await offProgramme();
			await writeNote(id);
			await giveToStudent(id);

			const { data } = await student.from('exercises').select('off_programme').eq('id', id);
			expect(data).toEqual([{ off_programme: true }]);
			expect(await notesOf(student, id)).toMatchObject({ data: [], error: null });
		});

		// Un seul compte prof en base : « pas l'auteur » = un exercice créé par l'admin
		it('exercice public d’un autre auteur : la note reste fermée au prof et au visiteur', async () => {
			const id = await offProgramme({ is_public: true, created_by: adminId });
			await writeNote(id);
			expect((await teacher.from('exercises').select('id').eq('id', id)).data).toHaveLength(1);
			expect(await notesOf(teacher, id)).toMatchObject({ data: [], error: null });
			const visitor = await notesOf(anon, id);
			expect(visitor.data).toBeNull();
			expect(visitor.error?.code).toBe('42501');
		});

		it('l’auteur et l’admin lisent la note', async () => {
			const id = await offProgramme();
			await writeNote(id);
			expect((await notesOf(teacher, id)).data).toEqual([{ note: NOTE }]);
			expect((await notesOf(admin, id)).data).toEqual([{ note: NOTE }]);
		});

		it('l’auteur écrit, change et retire sa note ; un autre prof et l’élève non', async () => {
			const mine = await offProgramme({ is_public: true });
			const foreign = await offProgramme({ is_public: true, created_by: adminId });
			const upsert = (client: LocalClient, exercise_id: string, note: string) =>
				client.from('exercise_off_programme_notes').upsert({ exercise_id, note }).select('note');
			expect((await upsert(teacher, foreign, 'x')).error?.code).toBe('42501');
			expect((await upsert(student, mine, 'x')).error?.code).toBe('42501');
			expect((await upsert(teacher, mine, 'Avant')).data).toEqual([{ note: 'Avant' }]);
			expect((await upsert(teacher, mine, NOTE)).data).toEqual([{ note: NOTE }]);

			await writeNote(foreign);
			const remove = (client: LocalClient, id: string) =>
				client.from('exercise_off_programme_notes').delete().eq('exercise_id', id).select('note');
			expect((await remove(teacher, foreign)).data).toEqual([]);
			expect((await remove(student, mine)).data).toEqual([]);
			expect((await remove(teacher, mine)).data).toEqual([{ note: NOTE }]);
		});

		it('note existante d’un autre auteur : ni modifiée ni prise ; l’admin, lui, peut l’écrire', async () => {
			const mine = await exercise({ off_programme: true, extra_grades: ['1_SPE'] });
			const other = await exercise({
				off_programme: true,
				extra_grades: ['1_SPE'],
				created_by: adminId,
				is_public: true
			});
			await must(
				service
					.from('exercise_off_programme_notes')
					.upsert([mine, other].map((exercise_id) => ({ exercise_id, note: NOTE })))
					.select('note')
			);
			const table = () => teacher.from('exercise_off_programme_notes');
			// Refus RLS : zéro ligne, sans erreur
			expect(
				await table().update({ note: 'Prise' }).eq('exercise_id', other).select('note')
			).toMatchObject({ data: [], error: null });
			await must(
				service.from('exercise_off_programme_notes').delete().eq('exercise_id', other).select()
			);
			const moved = await table().update({ exercise_id: other }).eq('exercise_id', mine).select();
			expect(moved.error?.code).toBe('42501');

			const byAdmin = await admin
				.from('exercise_off_programme_notes')
				.update({ note: 'Par l’admin' })
				.eq('exercise_id', mine)
				.select('note');
			expect(byAdmin.data).toEqual([{ note: 'Par l’admin' }]);
		});
	});

	describe('sauvegarde', () => {
		const stateOf = async (id: string) => {
			const pg = await getPostgresClient();
			const { rows } = await pg.query(
				`select e.off_programme, e.extra_grades, n.note,
					(select count(*)::int from public.exercise_curriculum_points p where p.exercise_id = e.id) as points
				 from public.exercises e
				 left join public.exercise_off_programme_notes n on n.exercise_id = e.id where e.id = $1`,
				[id]
			);
			return rows[0];
		};
		const EXPECTED = { off_programme: true, extra_grades: ['1_SPE'], note: NOTE, points: 0 };

		async function backupOf(id: string) {
			const backup = await exportBackupJSON(service, 'admin@example.test');
			const only: ExerciseBackup = {
				...backup,
				data: {
					exercises: backup.data.exercises.filter((e) => e.id === id),
					exercise_templates: [],
					exercise_favorites: [],
					exercise_share_tokens: []
				}
			};
			return only;
		}

		/** L'exercice revenu au programme depuis la sauvegarde : un point, plus de case ni de note */
		async function backToProgramme(id: string) {
			await must(
				service.from('exercise_off_programme_notes').delete().eq('exercise_id', id).select('note')
			);
			await must(
				service.from('exercises').update({ off_programme: false, extra_grades: [] }).eq('id', id)
			);
			await must(
				service.from('exercise_curriculum_points').insert({ exercise_id: id, point_id: spot.point })
			);
		}

		async function offProgrammeWithNote() {
			const id = await exercise(
				{ off_programme: true, extra_grades: ['1_SPE'] },
				{ nodes: [spot.node] }
			);
			await writeNote(id);
			return id;
		}

		it('exercice supprimé : la case et la note reviennent', async () => {
			const id = await offProgrammeWithNote();
			const backup = await backupOf(id);
			await must(service.from('exercises').delete().eq('id', id));
			const result = await restoreFromBackup(service, backup, { conflict_strategy: 'skip' });
			expect(result.errors).toEqual([]);
			expect(await stateOf(id)).toEqual(EXPECTED);
		});

		it('« remplacer » : la case revient malgré un point posé depuis', async () => {
			const id = await offProgrammeWithNote();
			const backup = await backupOf(id);
			await backToProgramme(id);
			const result = await restoreFromBackup(service, backup, { conflict_strategy: 'replace' });
			expect(result.errors).toEqual([]);
			expect(await stateOf(id)).toEqual(EXPECTED);
		});

		it('« remplacer » dans l’autre sens : la case et la note partent, le point revient', async () => {
			const id = await exercise({}, { nodes: [spot.node], points: [spot.point] });
			const backup = await backupOf(id);
			await must(
				service.from('exercise_curriculum_points').delete().eq('exercise_id', id).select('point_id')
			);
			await must(
				service
					.from('exercises')
					.update({ off_programme: true, extra_grades: ['1_SPE'] })
					.eq('id', id)
			);
			await writeNote(id);
			const result = await restoreFromBackup(service, backup, { conflict_strategy: 'replace' });
			expect(result.errors).toEqual([]);
			expect(await stateOf(id)).toEqual({
				off_programme: false,
				extra_grades: [],
				note: null,
				points: 1
			});
		});

		it('fichier antérieur à la case : elle reste comme en base', async () => {
			const id = await offProgrammeWithNote();
			const backup = await backupOf(id);
			const {
				off_programme: _o,
				off_programme_note: _n,
				extra_grades: _g,
				...legacy
			} = backup.data.exercises[0];
			backup.data.exercises = [legacy];
			const result = await restoreFromBackup(service, backup, { conflict_strategy: 'replace' });
			expect(result.errors).toEqual([]);
			expect(await stateOf(id)).toEqual(EXPECTED);
		});

		it('sauvegarde SQL : rejouée par-dessus un exercice revenu au programme', async () => {
			const id = await offProgrammeWithNote();
			const statements = (await exportBackupSQL(service, 'admin@example.test'))
				.split('\n\n')
				.filter((block) => block.includes(`'${id}'`));
			await backToProgramme(id);
			const pg = await getPostgresClient();
			for (const sql of statements) await pg.query(sql);
			expect(await stateOf(id)).toEqual(EXPECTED);
		});
	});

	it('le tag « grand classique » est au catalogue', async () => {
		const { data } = await teacher.from('tags').select('name').eq('slug', 'grand-classique');
		expect(data).toHaveLength(1);
	});
});
