/**
 * Filtres de la banque d'exercices (ADR 0058 point 9, chantier annales-bac, PR 5) — base locale requise
 * ============================================================================
 *
 * `search_exercise_bank` reçoit tous les filtres et rend la page (identifiants + total), sous la
 * RLS de l'appelant (journal, § « PR 5 — filtres », Q2 à Q6 validées par David le 2026-12-21).
 *
 * Question d'accès : personne ne lit rien de nouveau ; un prof ne retrouve pas par les filtres
 * l'exercice privé d'un autre prof ; anon n'appelle pas la fonction.
 *
 * PR 6 : « pas encore donné à [classe] » (règles validées par David le 2026-12-22).
 *
 * Doit échouer sans la migration (fonction absente).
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
import type { Database, Json } from '#lib/types/database.ts';

type LocalClient = SupabaseClient<Database>;
type SearchArgs = Database['public']['Functions']['search_exercise_bank']['Args'];

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const clientOptions = { auth: { persistSession: false, autoRefreshToken: false } };

/** Service : décor seulement, jamais pour une assertion d'accès. */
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

interface ExerciseSpec {
	title?: string;
	owner?: 'teacher' | 'other';
	isPublic?: boolean;
	category?: string;
	format?: string;
	nodeIds?: string[];
	themeIds?: string[];
	grades?: string[];
	extraGrades?: string[];
	sourceTypeId?: string | null;
	source?: string | null;
	examPaperId?: string | null;
	examNumber?: number | null;
	shared?: Json | null;
	variations?: Json | null;
}

describe('filtres de la banque d’exercices', () => {
	let teacherId: string;
	let otherId: string;
	let teacher: LocalClient;
	let student: LocalClient;
	let admin: LocalClient;
	let branchId: string;
	let bacTypeId: string;
	let concoursTypeId: string;
	/** Deux thèmes d'un même groupe, un d'un autre groupe. */
	let themeA1: string;
	let themeA2: string;
	let themeB: string;

	const createdExercises: string[] = [];
	const createdNodes: string[] = [];
	const createdPapers: string[] = [];

	async function node(parentId: string): Promise<string> {
		const { data, error } = await service
			.from('classification_nodes')
			.insert({
				kind: parentId === branchId ? 'notion' : 'subnotion',
				name: `TEST nœud ${crypto.randomUUID().slice(0, 8)}`,
				parent_id: parentId
			})
			.select('id')
			.single();
		if (error) throw new Error(`nœud impossible : ${error.message}`);
		createdNodes.unshift(data.id);
		return data.id;
	}

	async function paper(typeId: string, year: number, centre: string): Promise<string> {
		const { data, error } = await service
			.from('exam_papers')
			.insert({ source_type_id: typeId, year, month: 6, centre })
			.select('id')
			.single();
		if (error) throw new Error(`sujet impossible : ${error.message}`);
		createdPapers.push(data.id);
		return data.id;
	}

	async function exercise(spec: ExerciseSpec = {}): Promise<string> {
		const createdBy = spec.owner === 'other' ? otherId : teacherId;
		const { data, error } = await service
			.from('exercises')
			.insert({
				created_by: createdBy,
				category: spec.category ?? 'application',
				format: spec.format ?? 'classic',
				title: spec.title ?? `Exercice ${crypto.randomUUID().slice(0, 6)}`,
				is_public: spec.isPublic ?? false,
				grades: spec.grades ?? [],
				extra_grades: spec.extraGrades ?? [],
				source_type_id: spec.sourceTypeId ?? null,
				source: spec.source ?? null,
				exam_paper_id: spec.examPaperId ?? null,
				exam_exercise_number: spec.examNumber ?? null
			})
			.select('id')
			.single();
		if (error) throw new Error(`exercice impossible : ${error.message}`);
		createdExercises.push(data.id);
		if (spec.nodeIds?.length) {
			const { error: e } = await service
				.from('exercise_classifications')
				.insert(spec.nodeIds.map((node_id) => ({ exercise_id: data.id, node_id })));
			if (e) throw new Error(`rangement impossible : ${e.message}`);
		}
		if (spec.themeIds?.length) {
			const { error: e } = await service
				.from('exercise_theme_links')
				.insert(spec.themeIds.map((theme_id) => ({ exercise_id: data.id, theme_id })));
			if (e) throw new Error(`thèmes impossibles : ${e.message}`);
		}
		if (spec.shared !== undefined || spec.variations !== undefined) {
			// Une version ancienne, puis la dernière : seule la dernière compte.
			const { error: e } = await service.from('exercise_versions').insert([
				{
					exercise_id: data.id,
					created_by: createdBy,
					number: 1,
					shared: { statement_md: 'ancienne version, mot périmé', solution_md: 'ancienne' },
					variations: []
				},
				{
					exercise_id: data.id,
					created_by: createdBy,
					number: 2,
					shared: spec.shared ?? null,
					variations: spec.variations ?? null
				}
			]);
			if (e) throw new Error(`versions impossibles : ${e.message}`);
		}
		return data.id;
	}

	/** Identifiants rendus, dans l'ordre, parmi les exercices du test. */
	async function search(args: SearchArgs, client: LocalClient = teacher): Promise<string[]> {
		const { data, error } = await client.rpc('search_exercise_bank', { p_limit: 100, ...args });
		if (error) throw new Error(`recherche impossible : ${error.message}`);
		return (data ?? []).map((row) => row.exercise_id).filter((id) => createdExercises.includes(id));
	}

	beforeAll(async () => {
		await cleanupAllTestData();
		const teacherProfile = await TestData.profile().withRole('teacher').create();
		// Mono-professeur : l'autre auteur est l'admin.
		const otherProfile = await TestData.profile().withRole('admin').create();
		teacherId = teacherProfile.id;
		otherId = otherProfile.id;
		teacher = await clientFor(teacherProfile.email);
		admin = await clientFor(otherProfile.email);
		const studentProfile = await TestData.profile().withRole('student').create();
		student = await clientFor(studentProfile.email);

		const { data: branch, error: bErr } = await service
			.from('classification_nodes')
			.insert({ kind: 'branch', name: `TEST branche ${crypto.randomUUID().slice(0, 8)}` })
			.select('id')
			.single();
		if (bErr) throw new Error(`branche impossible : ${bErr.message}`);
		branchId = branch.id;

		const { data: types, error: tErr } = await service.from('source_types').select('id, name');
		if (tErr) throw new Error(`types de source illisibles : ${tErr.message}`);
		const bac = types.find((t) => t.name === 'Bac');
		const concours = types.find((t) => t.name !== 'Bac');
		if (!bac || !concours) throw new Error('types de source absents de la base de test');
		bacTypeId = bac.id;
		concoursTypeId = concours.id;

		const { data: themes, error: thErr } = await service
			.from('exercise_themes')
			.select('id, group_id')
			.is('archived_at', null)
			.order('position');
		if (thErr) throw new Error(`thèmes illisibles : ${thErr.message}`);
		const firstGroup = themes[0].group_id;
		const sameGroup = themes.filter((t) => t.group_id === firstGroup);
		const otherGroup = themes.find((t) => t.group_id !== firstGroup);
		if (sameGroup.length < 2 || !otherGroup) throw new Error('thèmes insuffisants en base de test');
		themeA1 = sameGroup[0].id;
		themeA2 = sameGroup[1].id;
		themeB = otherGroup.id;
	});

	afterEach(async () => {
		if (createdExercises.length > 0) {
			await service.from('exercises').delete().in('id', createdExercises);
			createdExercises.length = 0;
		}
		if (createdPapers.length > 0) {
			await service.from('exam_papers').delete().in('id', createdPapers);
			createdPapers.length = 0;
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

	describe('accès', () => {
		it('anon ne peut pas appeler la fonction', async () => {
			const { error } = await anon.rpc('search_exercise_bank', {});
			expect(error).not.toBeNull();
		});

		it('un exercice privé d’un autre auteur reste invisible ; un public se voit', async () => {
			const hidden = await exercise({ owner: 'other' });
			const shared = await exercise({ owner: 'other', isPublic: true });
			const mine = await exercise();

			const ids = await search({});
			expect(ids).toContain(mine);
			expect(ids).toContain(shared);
			expect(ids).not.toContain(hidden);
		});

		it('un élève ne retrouve que ce qu’il lit déjà, ni par l’énoncé ni par la correction', async () => {
			const hidden = await exercise({
				variations: [{ statement_md: 'mot secret zygomorphe', solution_md: 'sol' }]
			});
			const open = await exercise({
				isPublic: true,
				variations: [{ statement_md: 'Énoncé public', solution_md: 'sol' }]
			});

			expect(await search({ p_search: 'zygomorphe' }, student)).toEqual([]);
			const withCorrection = await search({ p_correction: 'with' }, student);
			expect(withCorrection).toContain(open);
			expect(withCorrection).not.toContain(hidden);
			const { data: readable } = await student.from('exercises').select('id');
			const readableIds = (readable ?? [])
				.map((row) => row.id)
				.filter((id) => createdExercises.includes(id));
			expect((await search({}, student)).sort()).toEqual(readableIds.sort());
		});

		it('l’admin ne retrouve pas par un mot l’exercice privé du prof', async () => {
			await exercise({ variations: [{ statement_md: 'mot secret zygomorphe', solution_md: '' }] });
			expect(await search({ p_search: 'zygomorphe' }, admin)).toEqual([]);
			expect(await search({ p_search: 'zygomorphe' })).toHaveLength(1);
		});

		it('« seulement les miens » écarte les exercices publics des autres', async () => {
			const shared = await exercise({ owner: 'other', isPublic: true });
			const mine = await exercise();

			expect(await search({ p_only_mine: true })).toEqual([mine]);
			expect(shared).toBeTruthy();
		});

		it('le total compte tous les résultats, pas seulement la page', async () => {
			await exercise({ title: 'TOTAL zz' });
			await exercise({ title: 'TOTAL zz' });
			await exercise({ title: 'TOTAL zz' });
			const { data, error } = await teacher.rpc('search_exercise_bank', {
				p_search: 'total zz',
				p_only_mine: true,
				p_limit: 2
			});
			expect(error).toBeNull();
			expect(data).toHaveLength(2);
			expect(data?.[0].total_count).toBe(3);
		});
	});

	describe('Notion', () => {
		it('un nœud inclut sa descendance', async () => {
			const notion = await node(branchId);
			const sub = await node(notion);
			const elsewhere = await node(branchId);
			const deep = await exercise({ nodeIds: [sub] });
			const outside = await exercise({ nodeIds: [elsewhere] });

			const ids = await search({ p_node_ids: [notion] });
			expect(ids).toContain(deep);
			expect(ids).not.toContain(outside);
		});

		it('plusieurs nœuds = ET', async () => {
			const n1 = await node(branchId);
			const n2 = await node(branchId);
			const both = await exercise({ nodeIds: [n1, n2] });
			const onlyOne = await exercise({ nodeIds: [n1] });

			expect(await search({ p_node_ids: [n1, n2] })).toEqual([both]);
			expect(onlyOne).toBeTruthy();
		});

		it('un nœud inconnu est ignoré, comme un thème inconnu', async () => {
			const any = await exercise();
			expect(await search({ p_node_ids: [crypto.randomUUID()] })).toContain(any);
		});

		it('au plus 20 nœuds lus, même par un appel direct', async () => {
			const n1 = await node(branchId);
			const tagged = await exercise({ nodeIds: [n1] });
			// Le 21e nœud (absent de l'exercice) n'est pas lu : le filtre ne garde que n1
			const many = [...Array.from({ length: 20 }, () => n1), crypto.randomUUID()];
			expect(await search({ p_node_ids: many })).toEqual([tagged]);
		});

		it('« non rangés » : seulement les exercices sans nœud', async () => {
			const n1 = await node(branchId);
			await exercise({ nodeIds: [n1] });
			const loose = await exercise();

			expect(await search({ p_unranked: true })).toEqual([loose]);
		});
	});

	describe('Thèmes', () => {
		it('OU dans un groupe', async () => {
			const a1 = await exercise({ themeIds: [themeA1] });
			const a2 = await exercise({ themeIds: [themeA2] });
			const b = await exercise({ themeIds: [themeB] });

			const ids = await search({ p_theme_ids: [themeA1, themeA2] });
			expect(ids).toContain(a1);
			expect(ids).toContain(a2);
			expect(ids).not.toContain(b);
		});

		it('ET entre groupes', async () => {
			const both = await exercise({ themeIds: [themeA1, themeB] });
			await exercise({ themeIds: [themeA1] });
			await exercise({ themeIds: [themeB] });

			expect(await search({ p_theme_ids: [themeA1, themeB] })).toEqual([both]);
		});

		it('un thème inconnu est ignoré', async () => {
			const any = await exercise();
			expect(await search({ p_theme_ids: [crypto.randomUUID()] })).toContain(any);
		});
	});

	describe('Niveau', () => {
		it('possible au niveau choisi, ceux de ce niveau exactement en tête', async () => {
			const third = await exercise({ extraGrades: ['3'] });
			const second = await exercise({ extraGrades: ['2'] });
			const first = await exercise({ extraGrades: ['1_SPE'] });

			const ids = await search({ p_level: '2' });
			expect(ids).toEqual([second, third]);
			expect(ids).not.toContain(first);
		});

		it('« seulement ce qui est nouveau à ce niveau »', async () => {
			await exercise({ extraGrades: ['3'] });
			const second = await exercise({ extraGrades: ['2'] });

			expect(await search({ p_level: '2', p_new_only: true })).toEqual([second]);
		});

		it('les niveaux cochés autrefois ne comptent plus (ADR 0058)', async () => {
			const notion = await node(branchId);
			await service.from('curriculum_points').insert({
				code: `TST-${crypto.randomUUID().slice(0, 8)}`,
				name: 'Point 1re spé',
				kind: 'savoir_faire',
				grade: '1_SPE',
				node_id: notion
			});
			const computed = await exercise({ nodeIds: [notion], grades: ['2'] });

			expect(await search({ p_level: '2' })).not.toContain(computed);
			expect(await search({ p_level: '1_SPE' })).toContain(computed);
		});

		it('« possible aussi en… » compte', async () => {
			const extra = await exercise({ extraGrades: ['2'] });
			expect(await search({ p_level: '2', p_new_only: true })).toEqual([extra]);
		});

		it('« Sans niveau » : ni calculé, ni exception', async () => {
			const none = await exercise({ grades: ['3'] });
			await exercise({ extraGrades: ['2'] });

			expect(await search({ p_level: 'none' })).toEqual([none]);
		});
	});

	describe('Catégorie et format', () => {
		it('combinés en ET', async () => {
			const qcm = await exercise({ category: 'technique', format: 'mcq' });
			await exercise({ category: 'technique' });
			await exercise({ category: 'application', format: 'mcq' });

			expect(await search({ p_category: 'technique', p_format: 'mcq' })).toEqual([qcm]);
		});
	});

	describe('Source', () => {
		it('type : celui du sujet d’examen, ou celui de l’exercice', async () => {
			const p = await paper(bacTypeId, 2025, 'Métropole');
			const fromPaper = await exercise({ examPaperId: p, examNumber: 1 });
			const typed = await exercise({ sourceTypeId: bacTypeId, source: 'Bac blanc' });
			const other = await exercise({ sourceTypeId: concoursTypeId, source: 'Concours' });

			const ids = await search({ p_source_type: bacTypeId });
			expect(ids).toContain(fromPaper);
			expect(ids).toContain(typed);
			expect(ids).not.toContain(other);
		});

		it('« Sans source » : ni type, ni sujet, ni texte', async () => {
			const bare = await exercise();
			await exercise({ source: 'Manuel' });
			await exercise({ sourceTypeId: bacTypeId });

			expect(await search({ p_source_type: 'none' })).toEqual([bare]);
		});

		it('année et centre d’un sujet d’examen (centre sans casse)', async () => {
			const p2025 = await paper(bacTypeId, 2025, 'Métropole');
			const p2024 = await paper(bacTypeId, 2024, 'Métropole');
			const asie = await paper(bacTypeId, 2025, 'Asie');
			const good = await exercise({ examPaperId: p2025, examNumber: 1 });
			await exercise({ examPaperId: p2024, examNumber: 1 });
			await exercise({ examPaperId: asie, examNumber: 1 });

			expect(
				await search({ p_source_type: bacTypeId, p_year: 2025, p_centre: 'métropole' })
			).toEqual([good]);
		});
	});

	describe('Correction', () => {
		it('« sans » = une variante sans correction ; « avec » = toutes en ont une', async () => {
			const full = await exercise({
				variations: [
					{ statement_md: 'a', solution_md: 'sol a' },
					{ statement_md: 'b', solution_md: 'sol b' }
				]
			});
			const partial = await exercise({
				variations: [
					{ statement_md: 'a', solution_md: 'sol a' },
					{ statement_md: 'b', solution_md: '  ' }
				]
			});
			const viaShared = await exercise({
				shared: { solution_md: 'commune' },
				variations: [{ statement_md: 'a', solution_md: '' }]
			});
			const noVersion = await exercise();

			const withIds = await search({ p_correction: 'with' });
			expect(withIds).toContain(full);
			expect(withIds).toContain(viaShared);
			expect(withIds).not.toContain(partial);

			const withoutIds = await search({ p_correction: 'without' });
			expect(withoutIds).toContain(partial);
			expect(withoutIds).toContain(noVersion);
			expect(withoutIds).not.toContain(full);
		});
	});

	describe('Recherche par mots', () => {
		it('lit l’énoncé de la dernière version, sans accents ni majuscules', async () => {
			const hit = await exercise({
				variations: [{ statement_md: 'Étudier la fonction EXPONENTIELLE.', solution_md: '' }]
			});
			await exercise({ variations: [{ statement_md: 'Rien à voir.', solution_md: '' }] });

			expect(await search({ p_search: 'exponentielle' })).toEqual([hit]);
		});

		it('ni la correction, ni une ancienne version', async () => {
			await exercise({
				variations: [{ statement_md: 'Énoncé', solution_md: 'mot caché logarithme' }]
			});
			expect(await search({ p_search: 'logarithme' })).toEqual([]);
			expect(await search({ p_search: 'périmé' })).toEqual([]);
		});

		it('titre et source comme avant ; « % » cherché tel quel', async () => {
			const titled = await exercise({ title: 'Les crêpes au plafond' });
			const percent = await exercise({ title: 'Remise de 20 % zq' });
			await exercise({ title: 'Remise de 20 euros zq' });

			expect(await search({ p_search: 'crepes' })).toEqual([titled]);
			expect(await search({ p_search: '20 % zq' })).toEqual([percent]);
		});
	});

	describe('pas encore donné à une classe', () => {
		const createdWorksheets: string[] = [];
		const createdClasses: string[] = [];
		let studentId: string;

		async function insert(table: string, row: Record<string, unknown>): Promise<string> {
			const { data, error } = await service
				.from(table as never)
				.insert(row as never)
				.select('id')
				.single();
			if (error) throw new Error(`${table} : ${error.message}`);
			return (data as { id: string }).id;
		}

		async function schoolClass(isActive = true): Promise<string> {
			const id = await insert('classes', {
				name: `TEST classe ${crypto.randomUUID().slice(0, 8)}`,
				join_code: crypto.randomUUID().slice(0, 8).toUpperCase(),
				is_active: isActive
			});
			createdClasses.push(id);
			return id;
		}

		interface Distribution {
			classId?: string;
			students?: string[];
			status?: string;
			availableFrom?: string;
			/** Exclut le premier exercice de la déclinaison distribuée (avant que la version se fige). */
			excludeFirst?: boolean;
		}

		/** Une fiche (version 1) avec ces exercices, distribuée ou non. */
		async function worksheet(exerciseIds: string[], distribution?: Distribution) {
			const id = await insert('worksheets', {
				title: 'TEST fiche',
				type: 'worksheet',
				status: distribution?.excludeFirst ? 'draft' : 'published',
				created_by: teacherId
			});
			createdWorksheets.push(id);
			const { data: version, error } = await service
				.from('worksheet_versions')
				.select('id')
				.eq('worksheet_id', id)
				.single();
			if (error) throw new Error(`version de fiche : ${error.message}`);
			const sectionId = await insert('worksheet_sections', {
				worksheet_id: id,
				title: 'Section',
				position: 0
			});
			const lineIds: string[] = [];
			for (const [position, exerciseId] of exerciseIds.entries()) {
				lineIds.push(await addLine(id, version.id, sectionId, exerciseId, position));
			}
			if (distribution?.excludeFirst) {
				const { data: track, error: trackError } = await service
					.from('worksheet_tracks')
					.select('id')
					.eq('worksheet_id', id)
					.eq('is_main', true)
					.single();
				if (trackError) throw new Error(`déclinaison : ${trackError.message}`);
				// Un exercice reste dans une déclinaison au moins : la seconde le garde.
				await insert('worksheet_tracks', { worksheet_id: id, name: 'Autonomes', position: 1 });
				const { error: exclusionError } = await service
					.from('worksheet_exercise_track_exclusions')
					.insert({ worksheet_id: id, worksheet_exercise_id: lineIds[0], track_id: track.id });
				if (exclusionError) throw new Error(`exclusion : ${exclusionError.message}`);
				const { data: published, error: publishError } = await service
					.from('worksheets')
					.update({ status: 'published' })
					.eq('id', id)
					.select('id');
				if (publishError || published.length !== 1) throw new Error('publication impossible');
			}
			if (distribution) {
				const assignmentId = await insert('worksheet_assignments', {
					worksheet_id: id,
					worksheet_version_id: version.id,
					created_by: teacherId,
					status: distribution.status ?? 'active',
					available_from: distribution.availableFrom ?? null
				});
				if (distribution.classId) {
					await insert('worksheet_assignment_classes', {
						assignment_id: assignmentId,
						class_id: distribution.classId
					});
				}
				for (const student_id of distribution.students ?? []) {
					await insert('worksheet_assignment_students', {
						assignment_id: assignmentId,
						student_id
					});
				}
			}
			return { id };
		}

		async function addLine(
			worksheetId: string,
			versionId: string,
			sectionId: string,
			exerciseId: string,
			position: number
		): Promise<string> {
			const { data: exerciseVersion, error } = await service
				.from('exercise_versions')
				.select('id')
				.eq('exercise_id', exerciseId)
				.order('number', { ascending: false })
				.limit(1)
				.single();
			if (error) throw new Error(`version d'exercice : ${error.message}`);
			return insert('worksheet_exercises', {
				worksheet_id: worksheetId,
				worksheet_version_id: versionId,
				section_id: sectionId,
				exercise_id: exerciseId,
				exercise_version_id: exerciseVersion.id,
				position
			});
		}

		/** Exercice avec contenu (une fiche fige une version). */
		const withContent = (spec: ExerciseSpec = {}) =>
			exercise({ variations: [{ statement_md: 'Énoncé', solution_md: '' }], ...spec });

		beforeAll(async () => {
			const { data, error } = await student.auth.getUser();
			if (error) throw new Error(error.message);
			studentId = data.user.id;
		});

		// Avant l'afterEach général : une fiche retient ses exercices.
		afterEach(async () => {
			if (createdWorksheets.length > 0) {
				const { error } = await service.from('worksheets').delete().in('id', createdWorksheets);
				if (error) throw new Error(`ménage des fiches : ${error.message}`);
				createdWorksheets.length = 0;
			}
			const { error: assignmentError } = await service
				.from('exercise_assignments')
				.delete()
				.eq('assigned_by', teacherId);
			if (assignmentError) throw new Error(`ménage des affectations : ${assignmentError.message}`);
			if (createdClasses.length > 0) {
				const { error } = await service.from('classes').delete().in('id', createdClasses);
				if (error) throw new Error(`ménage des classes : ${error.message}`);
				createdClasses.length = 0;
			}
		});

		it('une classe sans rien : tout s’affiche ; sans classe choisie aussi', async () => {
			const classId = await schoolClass();
			const other = await schoolClass();
			const id = await withContent();
			await worksheet([id], { classId: other });
			expect(await search({ p_not_given_to: classId })).toEqual([id]);
			expect(await search({})).toEqual([id]);
		});

		it('cache les exercices d’une fiche distribuée à la classe, et le total suit', async () => {
			const classId = await schoolClass();
			const given = await withContent({ title: 'DONNE zz' });
			const free = await withContent({ title: 'DONNE zz' });
			await worksheet([given], { classId });
			const { data, error } = await teacher.rpc('search_exercise_bank', {
				p_search: 'donne zz',
				p_not_given_to: classId
			});
			expect(error).toBeNull();
			expect(data).toEqual([{ exercise_id: free, total_count: 1 }]);
		});

		it('programmée ou terminée : compte ; brouillon ou annulée : non', async () => {
			const classId = await schoolClass();
			const planned = await withContent();
			const completed = await withContent();
			const draft = await withContent();
			const cancelled = await withContent();
			const later = new Date(Date.now() + 7 * 86_400_000).toISOString();
			await worksheet([planned], { classId, availableFrom: later });
			await worksheet([completed], { classId, status: 'completed' });
			await worksheet([draft], { classId, status: 'draft' });
			await worksheet([cancelled], { classId, status: 'cancelled' });
			const ids = await search({ p_not_given_to: classId });
			expect(ids.sort()).toEqual([draft, cancelled].sort());
		});

		it('compte la version distribuée, pas une version plus récente de la fiche', async () => {
			const classId = await schoolClass();
			const given = await withContent();
			const added = await withContent();
			const sheet = await worksheet([given], { classId });
			const versionId = await insert('worksheet_versions', {
				worksheet_id: sheet.id,
				number: 2
			});
			const sectionId = await insert('worksheet_sections', {
				worksheet_id: sheet.id,
				worksheet_version_id: versionId,
				title: 'Section v2',
				position: 0
			});
			await addLine(sheet.id, versionId, sectionId, added, 0);
			expect(await search({ p_not_given_to: classId })).toEqual([added]);
		});

		it('un exercice exclu de la déclinaison distribuée compte quand même', async () => {
			const classId = await schoolClass();
			const reserved = await withContent();
			await worksheet([reserved], { classId, excludeFirst: true });
			expect(await search({ p_not_given_to: classId })).toEqual([]);
		});

		it('donné à des élèves choisis de la classe : pas encore donné à la classe', async () => {
			const classId = await schoolClass();
			await insert('class_members', { class_id: classId, student_id: studentId });
			const bySheet = await withContent();
			const alone = await withContent();
			await worksheet([bySheet], { students: [studentId] });
			await insert('exercise_assignments', {
				exercise_id: alone,
				assigned_by: teacherId,
				assigned_to_type: 'student',
				student_id: studentId
			});
			const ids = await search({ p_not_given_to: classId });
			expect(ids.sort()).toEqual([bySheet, alone].sort());
		});

		it('donné seul à la classe : caché ; affectation retirée : montré', async () => {
			const classId = await schoolClass();
			const given = await withContent();
			const removed = await withContent();
			const base = { assigned_by: teacherId, assigned_to_type: 'class', class_id: classId };
			await insert('exercise_assignments', { ...base, exercise_id: given });
			await insert('exercise_assignments', { ...base, exercise_id: removed, is_active: false });
			expect(await search({ p_not_given_to: classId })).toEqual([removed]);
		});

		it('publié dans un chapitre de la classe : caché ; seulement rangé : montré', async () => {
			const classId = await schoolClass();
			const published = await withContent();
			const stored = await withContent();
			const chapterId = await insert('class_chapters', { class_id: classId, title: 'Suites' });
			await insert('chapter_exercises', {
				chapter_id: chapterId,
				exercise_id: published,
				published_at: new Date().toISOString()
			});
			await insert('chapter_exercises', { chapter_id: chapterId, exercise_id: stored });
			expect(await search({ p_not_given_to: classId })).toEqual([stored]);
		});

		it('classe inconnue ou inactive : filtre sans effet', async () => {
			const inactive = await schoolClass(false);
			const id = await withContent();
			await worksheet([id], { classId: inactive });
			expect(await search({ p_not_given_to: inactive })).toEqual([id]);
			expect(await search({ p_not_given_to: crypto.randomUUID() })).toEqual([id]);
		});

		it('un élève de la classe n’apprend rien de ce qui est à venir ou caché', async () => {
			const classId = await schoolClass();
			await insert('class_members', { class_id: classId, student_id: studentId });
			const planned = await withContent({ isPublic: true });
			const draft = await withContent({ isPublic: true });
			const later = new Date(Date.now() + 7 * 86_400_000).toISOString();
			await worksheet([planned], { classId, availableFrom: later });
			await worksheet([draft], { classId, status: 'draft' });
			// Chapitre caché, et publication programmée (posée à l'insertion : une mise à jour la
			// ramènerait à maintenant)
			const inHidden = await withContent({ isPublic: true });
			const scheduled = await withContent({ isPublic: true });
			const hiddenChapter = await insert('class_chapters', {
				class_id: classId,
				title: 'Caché',
				is_visible: false
			});
			const openChapter = await insert('class_chapters', {
				class_id: classId,
				title: 'Ouvert',
				is_visible: true
			});
			await insert('chapter_exercises', {
				chapter_id: hiddenChapter,
				exercise_id: inHidden,
				published_at: new Date().toISOString()
			});
			await insert('chapter_exercises', {
				chapter_id: openChapter,
				exercise_id: scheduled,
				published_at: later
			});
			// Témoin : une fiche déjà ouverte à l'élève est bien cachée
			const open = await withContent({ isPublic: true });
			await worksheet([open], { classId });
			const ids = await search({ p_not_given_to: classId }, student);
			expect(ids.sort()).toEqual([planned, draft, inHidden, scheduled].sort());
			expect(await search({ p_not_given_to: classId })).toEqual([draft]);
		});

		it('un élève n’apprend rien d’une classe qui n’est pas la sienne', async () => {
			const classId = await schoolClass();
			const id = await withContent({ isPublic: true });
			await worksheet([id], { classId });
			expect(await search({ p_not_given_to: classId }, student)).toEqual([id]);
			expect(await search({ p_not_given_to: classId })).toEqual([]);
		});
	});
});
