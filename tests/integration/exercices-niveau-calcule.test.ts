/**
 * Niveau calculé des exercices (ADR 0058, chantier annales-bac, PR 4) — base locale requise
 * ============================================================================
 *
 * Règle : un niveau G est possible si l'exercice a un point du programme de G et aucun d'un
 * niveau qui vient après G (`grade_predecessors`) ; un programme parallèle (Tle spé, Tle
 * complémentaires) ne gêne pas l'autre. Sans point, repli sur ses nœuds : chacun doit avoir un
 * point vu au plus tard en G (un nœud compte les points de sa descendance). Le niveau calculé = les niveaux possibles les plus tôt (une
 * liste : « 1re spé · 1re techno »). Un nœud sans aucun point est signalé.
 *
 * Question d'accès (validée par David le 2026-12-21) : les points du programme d'un
 * exercice se lisent dès qu'on lit l'exercice (élèves, visiteurs d'un exercice public),
 * comme ses nœuds ; l'écriture reste prof et admin.
 *
 * Doit échouer sans la migration du niveau calculé (vue, colonne et policy absentes,
 * expertes sans la Tle spé dans leur parcours).
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll, afterEach } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	cleanupAllTestData,
	TEST_SERVICE_ROLE_KEY
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

type LocalClient = SupabaseClient<Database>;
type GradeCode = string;

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const clientOptions = { auth: { persistSession: false, autoRefreshToken: false } };

/** Service : décor et relecture seulement, jamais pour une assertion d'accès. */
const service: LocalClient = createClient<Database>(
	SUPABASE_URL,
	TEST_SERVICE_ROLE_KEY,
	clientOptions
);
const anon: LocalClient = createClient<Database>(SUPABASE_URL, ANON_KEY, clientOptions);

async function clientFor(email: string): Promise<LocalClient> {
	const client = createClient<Database>(SUPABASE_URL, ANON_KEY, clientOptions);
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

describe('niveau calculé des exercices', () => {
	let teacherId: string;
	let teacher: LocalClient;
	let student: LocalClient;
	let studentId: string;
	let branchId: string;

	/** Nœuds créés par un test, du plus profond au moins profond pour le ménage. */
	const createdNodes: string[] = [];
	const createdExercises: string[] = [];

	async function node(kind: 'notion' | 'subnotion', parentId: string): Promise<string> {
		const { data, error } = await service
			.from('classification_nodes')
			.insert({
				kind,
				name: `TEST ${kind} ${crypto.randomUUID().slice(0, 8)}`,
				parent_id: parentId
			})
			.select('id')
			.single();
		if (error) throw new Error(`nœud impossible : ${error.message}`);
		createdNodes.unshift(data.id);
		return data.id;
	}

	async function point(nodeId: string, grade: GradeCode, archived = false): Promise<string> {
		const { data, error } = await service
			.from('curriculum_points')
			.insert({
				code: `TST-${crypto.randomUUID().slice(0, 8)}`,
				name: `Point ${grade}`,
				kind: 'savoir_faire',
				grade,
				node_id: nodeId,
				archived_at: archived ? new Date().toISOString() : null
			})
			.select('id')
			.single();
		if (error) throw new Error(`point impossible : ${error.message}`);
		return data.id;
	}

	/** Exercice du prof, rangé dans `nodeIds`, tagué avec `pointIds`. */
	async function exercise(
		nodeIds: string[],
		pointIds: string[] = [],
		isPublic = false
	): Promise<string> {
		const { data, error } = await service
			.from('exercises')
			.insert({
				created_by: teacherId,
				category: 'application',
				title: 'Exercice de test',
				is_public: isPublic
			})
			.select('id')
			.single();
		if (error) throw new Error(`exercice impossible : ${error.message}`);
		createdExercises.push(data.id);
		if (nodeIds.length > 0) {
			const { error: cErr } = await service
				.from('exercise_classifications')
				.insert(nodeIds.map((node_id) => ({ exercise_id: data.id, node_id })));
			if (cErr) throw new Error(`rangement impossible : ${cErr.message}`);
		}
		if (pointIds.length > 0) {
			const { error: pErr } = await service
				.from('exercise_curriculum_points')
				.insert(pointIds.map((point_id) => ({ exercise_id: data.id, point_id })));
			if (pErr) throw new Error(`points impossibles : ${pErr.message}`);
		}
		return data.id;
	}

	async function levelOf(exerciseId: string, client: LocalClient = service) {
		const { data, error } = await client
			.from('exercise_levels')
			.select('basis, computed_grades, unlinked_node_ids, extra_grades')
			.eq('exercise_id', exerciseId)
			.maybeSingle();
		if (error) throw new Error(`niveau illisible : ${error.message}`);
		return data;
	}

	beforeAll(async () => {
		await cleanupAllTestData();
		const teacherProfile = await TestData.profile().withRole('teacher').create();
		const studentProfile = await TestData.profile().withRole('student').create();
		teacherId = teacherProfile.id;
		teacher = await clientFor(teacherProfile.email);
		student = await clientFor(studentProfile.email);
		studentId = studentProfile.id;
		const { data, error } = await service
			.from('classification_nodes')
			.insert({ kind: 'branch', name: `TEST branche ${crypto.randomUUID().slice(0, 8)}` })
			.select('id')
			.single();
		if (error) throw new Error(`branche impossible : ${error.message}`);
		branchId = data.id;
	});

	afterEach(async () => {
		if (createdExercises.length > 0) {
			await service.from('exercises').delete().in('id', createdExercises);
			createdExercises.length = 0;
		}
		if (createdNodes.length > 0) {
			await service.from('curriculum_points').delete().in('node_id', createdNodes);
			for (const id of createdNodes) {
				await service.from('classification_nodes').delete().eq('id', id);
			}
			createdNodes.length = 0;
		}
	});

	afterAll(async () => {
		await service.from('classification_nodes').delete().eq('id', branchId);
		await cleanupAllTestData();
	});

	describe('d’après les points du programme', () => {
		it('le premier niveau où tous les points sont vus : 2nde + 1re spé → 1re spé', async () => {
			const notion = await node('notion', branchId);
			const p2 = await point(notion, '2');
			const p1 = await point(notion, '1_SPE');
			const id = await exercise([notion], [p2, p1]);

			expect(await levelOf(id)).toMatchObject({ basis: 'points', computed_grades: ['1_SPE'] });
		});

		it('les points passent avant les nœuds', async () => {
			const notion = await node('notion', branchId);
			await point(notion, '2');
			const pTle = await point(notion, 'T_SPE');
			const id = await exercise([notion], [pTle]);

			expect(await levelOf(id)).toMatchObject({ basis: 'points', computed_grades: ['T_SPE'] });
		});

		it('les expertes suivent la Tle spé : Tle spé + expertes → expertes', async () => {
			const notion = await node('notion', branchId);
			const pSpe = await point(notion, 'T_SPE');
			const pExp = await point(notion, 'T_EXP');
			const id = await exercise([notion], [pSpe, pExp]);

			expect(await levelOf(id)).toMatchObject({ computed_grades: ['T_EXP'] });
		});

		it('la Tle complémentaires suit la 1re spé : 1re spé + Tle comp → Tle comp', async () => {
			const notion = await node('notion', branchId);
			const p1 = await point(notion, '1_SPE');
			const pComp = await point(notion, 'T_COMP');
			const id = await exercise([notion], [p1, pComp]);

			expect(await levelOf(id)).toMatchObject({ computed_grades: ['T_COMP'] });
		});

		// PR 7, Q2 (David, 2026-12-22) : un exercice porte les points de tous les programmes qui le
		// couvrent en entier ; un programme parallèle n'empêche pas l'autre.
		it('deux programmes parallèles : Tle spé + Tle comp → les deux', async () => {
			const notion = await node('notion', branchId);
			const pSpe = await point(notion, 'T_SPE');
			const pComp = await point(notion, 'T_COMP');
			const id = await exercise([notion], [pSpe, pComp]);

			expect(await levelOf(id)).toMatchObject({
				basis: 'points',
				computed_grades: ['T_SPE', 'T_COMP'],
				unlinked_node_ids: []
			});
		});

		it('un point d’une année d’avant n’ajoute pas son niveau : 1re spé + Tle spé + Tle comp', async () => {
			const notion = await node('notion', branchId);
			const p1 = await point(notion, '1_SPE');
			const pSpe = await point(notion, 'T_SPE');
			const pComp = await point(notion, 'T_COMP');
			const id = await exercise([notion], [p1, pSpe, pComp]);

			expect(await levelOf(id)).toMatchObject({ computed_grades: ['T_SPE', 'T_COMP'] });
		});

		it('trois 1res parallèles, dans l’ordre des niveaux', async () => {
			const notion = await node('notion', branchId);
			const points = [
				await point(notion, '1_TECHNO'),
				await point(notion, '1_SPE'),
				await point(notion, '1_GEN')
			];
			const id = await exercise([notion], points);

			expect(await levelOf(id)).toMatchObject({
				computed_grades: ['1_GEN', '1_SPE', '1_TECHNO']
			});
		});

		it('un point archivé d’une année d’après ne compte pas', async () => {
			const notion = await node('notion', branchId);
			const p1 = await point(notion, '1_SPE');
			const pOld = await point(notion, 'T_SPE', true);
			const id = await exercise([notion], [p1, pOld]);

			expect(await levelOf(id)).toMatchObject({ computed_grades: ['1_SPE'] });
		});
	});

	describe('repli sur les nœuds', () => {
		it('un nœud compte les points de sa descendance, le plus bas suffit', async () => {
			const notion = await node('notion', branchId);
			const sub = await node('subnotion', notion);
			await point(sub, '2');
			await point(sub, 'T_SPE');
			const id = await exercise([notion]);

			expect(await levelOf(id)).toMatchObject({ basis: 'nodes', computed_grades: ['2'] });
		});

		it('plusieurs nœuds : le premier niveau qui les couvre tous', async () => {
			const a = await node('notion', branchId);
			const b = await node('notion', branchId);
			await point(a, '2');
			await point(b, '1_SPE');
			const id = await exercise([a, b]);

			expect(await levelOf(id)).toMatchObject({ basis: 'nodes', computed_grades: ['1_SPE'] });
		});

		it('niveaux parallèles : une liste, dans l’ordre des niveaux', async () => {
			const notion = await node('notion', branchId);
			await point(notion, '1_TECHNO');
			await point(notion, '1_SPE');
			const id = await exercise([notion]);

			expect(await levelOf(id)).toMatchObject({ computed_grades: ['1_SPE', '1_TECHNO'] });
		});

		it('nœuds de deux programmes parallèles : aucun niveau commun, sans nœud signalé', async () => {
			const a = await node('notion', branchId);
			const b = await node('notion', branchId);
			await point(a, '1_GEN');
			await point(b, '1_TECHNO');
			const id = await exercise([a, b]);

			expect(await levelOf(id)).toMatchObject({
				basis: 'nodes',
				computed_grades: [],
				unlinked_node_ids: []
			});
		});

		it('un nœud sans aucun point est signalé, et l’exercice n’a pas de niveau', async () => {
			const linked = await node('notion', branchId);
			const empty = await node('notion', branchId);
			await point(linked, '2');
			const id = await exercise([linked, empty]);

			expect(await levelOf(id)).toMatchObject({
				basis: 'nodes',
				computed_grades: [],
				unlinked_node_ids: [empty]
			});
		});

		it('un point archivé (sorti du programme) ne compte pas', async () => {
			const notion = await node('notion', branchId);
			await point(notion, '5', true);
			const id = await exercise([notion]);

			expect(await levelOf(id)).toMatchObject({
				computed_grades: [],
				unlinked_node_ids: [notion]
			});
		});

		it('ni point ni nœud : pas de base, pas de niveau', async () => {
			const id = await exercise([]);

			expect(await levelOf(id)).toMatchObject({
				basis: null,
				computed_grades: [],
				unlinked_node_ids: []
			});
		});
	});

	describe('« possible aussi en… »', () => {
		it('vide par défaut ; le prof l’écrit sur son exercice', async () => {
			const id = await exercise([]);
			expect(await levelOf(id)).toMatchObject({ extra_grades: [] });

			const { data, error } = await teacher
				.from('exercises')
				.update({ extra_grades: ['T_EXP'] })
				.eq('id', id)
				.select('extra_grades');
			expect(error).toBeNull();
			expect(data).toEqual([{ extra_grades: ['T_EXP'] }]);
			expect(await levelOf(id)).toMatchObject({ extra_grades: ['T_EXP'] });
		});

		it('un niveau inconnu est refusé', async () => {
			const id = await exercise([]);
			const { error } = await service
				.from('exercises')
				.update({ extra_grades: ['1re'] })
				.eq('id', id)
				.select('id');
			expect(error?.code).toBe('23514');
		});
	});

	describe('accès', () => {
		it('sans compte : niveau et points d’un exercice public, rien d’un exercice privé', async () => {
			const notion = await node('notion', branchId);
			const p = await point(notion, '2');
			const pub = await exercise([notion], [p], true);
			const priv = await exercise([notion], [p], false);

			expect(await levelOf(pub, anon)).toMatchObject({ computed_grades: ['2'] });
			expect(await levelOf(priv, anon)).toBeNull();

			const { data, error } = await anon
				.from('exercise_curriculum_points')
				.select('exercise_id, point_id')
				.in('exercise_id', [pub, priv]);
			expect(error).toBeNull();
			expect(data).toEqual([{ exercise_id: pub, point_id: p }]);
		});

		it('un élève lit les points et le niveau d’un exercice qui lui est donné', async () => {
			const notion = await node('notion', branchId);
			const p = await point(notion, '2');
			const given = await exercise([notion], [p], false);
			const { error: aErr } = await service.from('exercise_assignments').insert({
				exercise_id: given,
				assigned_by: teacherId,
				assigned_to_type: 'student',
				student_id: studentId,
				is_active: true
			});
			if (aErr) throw new Error(`affectation impossible : ${aErr.message}`);

			const { data, error } = await student
				.from('exercise_curriculum_points')
				.select('point_id')
				.eq('exercise_id', given);
			expect(error).toBeNull();
			expect(data).toEqual([{ point_id: p }]);
			expect(await levelOf(given, student)).toMatchObject({
				basis: 'points',
				computed_grades: ['2']
			});
		});

		it('un élève ne lit pas les points d’un exercice qui ne lui est pas donné', async () => {
			const notion = await node('notion', branchId);
			const p = await point(notion, '2');
			const priv = await exercise([notion], [p], false);

			const { data, error } = await student
				.from('exercise_curriculum_points')
				.select('point_id')
				.eq('exercise_id', priv);
			expect(error).toBeNull();
			expect(data).toEqual([]);
			expect(await levelOf(priv, student)).toBeNull();
		});

		it('un élève ne tague pas un exercice, même public', async () => {
			const notion = await node('notion', branchId);
			const p = await point(notion, '2');
			const pub = await exercise([notion], [], true);

			const { data } = await student
				.from('exercise_curriculum_points')
				.insert({ exercise_id: pub, point_id: p })
				.select('point_id');
			expect(data ?? []).toEqual([]);
			const { count } = await service
				.from('exercise_curriculum_points')
				.select('point_id', { count: 'exact', head: true })
				.eq('exercise_id', pub);
			expect(count).toBe(0);
		});
	});
});
