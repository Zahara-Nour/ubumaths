/**
 * La base ne donne plus la correction d'une fiche (Supabase local requis)
 * ======================================================================
 *
 * La page d'une fiche filtrait déjà la correction, mais un appel direct à l'API de la base la
 * donnait à l'élève et au porteur d'un lien. Ces tests appellent donc la base comme eux : client
 * connecté (RLS active) ou client `anon`, jamais le client service.
 *
 * Comportements validés par David le 2026-12-22 (B1 à B7, docs/wip/corrections-fiches-progress.md).
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll, vi } from 'vitest';
import { createClient, type SupabaseClient, type User } from '@supabase/supabase-js';

import { GET as listStudentWorksheets } from '../../src/routes/api/student/worksheets/+server';
import { GET as getStudentWorksheet } from '../../src/routes/api/student/worksheets/[assignmentId]/+server';
import { load as loadPublicExercise } from '../../src/routes/(public)/exercice/[slug]/+page.server';
import {
	cleanupAllTestData,
	createServiceRoleClient,
	newTestLine,
	testAssignmentVersion
} from '../helpers/database/trigger-test-helpers';
import { createAuthenticatedClient } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

// Le serveur lit le contenu des lignes avec le client service : celui de la base de test
vi.mock('#lib/server/serviceRoleClient.ts', async () => {
	const helpers = await import('../helpers/database/trigger-test-helpers');
	return { createServiceRoleClient: helpers.createServiceRoleClient };
});

// ============================================================================
// TYPES
// ============================================================================

type Client = SupabaseClient<Database>;

// ============================================================================
// CONSTANTES
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const COURSE_TOKEN = 'jetonCorrectionsCours0123';
const JOURNAL_TOKEN = 'jetonCorrectionsCahier012';

/** La correction partout où elle peut se trouver : racine, traduction, `shared` */
const VARIATIONS = [
	{
		label: 'guided',
		statement_md: 'ENONCE zzcorr',
		solution_md: 'SECRET',
		answers_md: 'SECRET',
		translations: {
			en: { statement_md: 'STATEMENT', solution_md: 'SECRET', answers_md: 'SECRET' }
		},
		variables: [{ name: 'aire', expression: 'FORMULE' }]
	}
];
const SHARED = {
	statement_md: 'COMMUN',
	solution_md: 'SECRET',
	translations: { en: { statement_md: 'COMMON', solution_md: 'SECRET' } },
	variables: [{ name: 'cote', expression: 'FORMULE' }]
};

const service = createServiceRoleClient();
const visitor: Client = createClient<Database>(SUPABASE_URL, ANON_KEY, {
	auth: { persistSession: false, autoRefreshToken: false }
});

// ============================================================================
// VARIABLES
// ============================================================================

let teacherId: string;
let studentId: string;
let teacher: Client;
let student: Client;
let classId: string;
let worksheetId: string;
let assignmentId: string;
/** Lu par la fiche seulement */
let worksheetOnly: string;
/** Public, et dans la fiche */
let publicExercise: string;
/** Donné seul à l'élève, et dans la fiche */
let givenExercise: string;
/** Assignation « public » hors fiche : n'ouvre rien */
let publicAssignment: string;
/** Assigné à l'élève par un autre que son auteur : n'ouvre rien */
let foreignAssignment: string;

// ============================================================================
// FONCTIONS
// ============================================================================

async function insert(table: string, row: Record<string, unknown>): Promise<string> {
	const { data, error } = await service
		.from(table as never)
		.insert(row as never)
		.select('id')
		.single();
	if (error) throw new Error(`${table} : ${error.message}`);
	return (data as { id: string }).id;
}

async function exercise(): Promise<string> {
	const { id } = (await TestData.exercise(teacherId).create()) as { id: string };
	const { error } = await service
		.from('exercise_versions')
		.update({ variations: VARIATIONS as never, shared: SHARED as never })
		.eq('exercise_id', id);
	if (error) throw new Error(`version : ${error.message}`);
	// Ancien format, à la racine de l'exercice : l'API de création l'accepte encore
	const root = await service
		.from('exercises')
		.update({ variables: [{ name: 'vieux', expression: 'FORMULE' }] as never })
		.eq('id', id);
	if (root.error) throw new Error(`exercice : ${root.error.message}`);
	return id;
}

async function versionsRead(client: Client, exerciseId: string): Promise<number> {
	const { data, error } = await client
		.from('exercise_versions')
		.select('id, variations')
		.eq('exercise_id', exerciseId);
	expect(error).toBeNull();
	return data?.length ?? 0;
}

async function studentPage(): Promise<string> {
	const user = { id: studentId } as User;
	const response = await getStudentWorksheet({
		locals: {
			supabase: student,
			safeGetSession: vi.fn().mockResolvedValue({ user }),
			user,
			requestId: crypto.randomUUID()
		},
		params: { assignmentId },
		url: new URL('http://localhost/test')
	} as never);
	expect(response.status).toBe(200);
	return JSON.stringify(await response.json());
}

/** Le badge « Corrections disponibles », sur la carte de la liste et sur la page de la fiche */
async function badges(): Promise<{ card: boolean | undefined; page: boolean }> {
	const response = await listStudentWorksheets({
		locals: {
			supabase: student,
			safeGetSession: vi.fn().mockResolvedValue({ user: { id: studentId } as User }),
			user: { id: studentId } as User,
			requestId: crypto.randomUUID()
		},
		url: new URL('http://localhost/api/student/worksheets')
	} as never);
	const list = (await response.json()) as {
		worksheets: { assignment_id: string; show_corrections: boolean }[];
	};
	return {
		card: list.worksheets.find((w) => w.assignment_id === assignmentId)?.show_corrections,
		page: (JSON.parse(await studentPage()) as { show_corrections: boolean }).show_corrections
	};
}

async function setAssignment(
	values: Database['public']['Tables']['worksheet_assignments']['Update']
): Promise<void> {
	const { error } = await service
		.from('worksheet_assignments')
		.update(values)
		.eq('id', assignmentId);
	if (error) throw new Error(`affectation : ${error.message}`);
}

async function purgeTokens(): Promise<void> {
	await service.from('class_course_share_tokens').delete().eq('token', COURSE_TOKEN);
	await service.from('class_journal_share_tokens').delete().eq('token', JOURNAL_TOKEN);
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	await purgeTokens();

	const teacherProfile = await TestData.profile().withRole('teacher').create();
	const studentProfile = await TestData.profile().withRole('student').create();
	teacherId = teacherProfile.id;
	studentId = studentProfile.id;
	teacher = (await createAuthenticatedClient(teacherProfile.email)) as unknown as Client;
	student = (await createAuthenticatedClient(studentProfile.email)) as unknown as Client;
	classId = ((await TestData.class().create()) as { id: string }).id;
	// Un ancien membre ne relit ses fiches que si la classe a une année scolaire (B5)
	const day = (offset: number) =>
		new Date(Date.now() + offset * 86_400_000).toISOString().slice(0, 10);
	const schoolId = await insert('schools', {
		name: `École corrections ${Date.now()}`,
		city: 'Testville',
		country: 'France'
	});
	const yearId = await insert('school_years', {
		school_id: schoolId,
		name: 'Année corrections',
		start_date: day(-30),
		end_date: day(300),
		is_active: true
	});
	const { error: yearError } = await service
		.from('classes')
		.update({ school_year_id: yearId })
		.eq('id', classId);
	if (yearError) throw new Error(yearError.message);
	await insert('class_members', { class_id: classId, student_id: studentId });

	worksheetOnly = await exercise();
	publicExercise = await exercise();
	givenExercise = await exercise();
	publicAssignment = await exercise();
	foreignAssignment = await exercise();
	const { error: publicError } = await service
		.from('exercises')
		.update({ is_public: true })
		.eq('id', publicExercise);
	if (publicError) throw new Error(publicError.message);
	await insert('exercise_assignments', {
		exercise_id: givenExercise,
		assigned_by: teacherId,
		assigned_to_type: 'student',
		student_id: studentId,
		is_active: true
	});
	await insert('exercise_assignments', {
		exercise_id: publicAssignment,
		assigned_by: teacherId,
		assigned_to_type: 'public',
		is_active: true
	});
	const admin = await TestData.profile().withRole('admin').create();
	await insert('exercise_assignments', {
		exercise_id: foreignAssignment,
		assigned_by: admin.id,
		assigned_to_type: 'student',
		student_id: studentId,
		is_active: true
	});

	worksheetId = await insert('worksheets', {
		title: 'Fiche corrigée',
		type: 'worksheet',
		status: 'published',
		created_by: teacherId
	});
	let position = 0;
	for (const exerciseId of [worksheetOnly, publicExercise, givenExercise]) {
		const { data: version } = await service
			.from('exercise_versions')
			.select('id')
			.eq('exercise_id', exerciseId)
			.single();
		position += 1;
		await insert('worksheet_exercises', {
			...(await newTestLine(worksheetId)),
			worksheet_id: worksheetId,
			exercise_id: exerciseId,
			exercise_version_id: version?.id,
			position
		});
	}
	assignmentId = await insert('worksheet_assignments', {
		worksheet_id: worksheetId,
		...(await testAssignmentVersion(worksheetId)),
		status: 'active',
		show_corrections: false,
		created_by: teacherId
	});
	await insert('worksheet_assignment_classes', { assignment_id: assignmentId, class_id: classId });

	// Lien de cours : la fiche publiée dans un chapitre visible
	const chapterId = await insert('class_chapters', {
		class_id: classId,
		title: 'Chapitre',
		is_visible: true
	});
	await insert('chapter_worksheets', {
		chapter_id: chapterId,
		worksheet_id: worksheetId,
		published_at: new Date(Date.now() - 86_400_000).toISOString()
	});
	await insert('class_course_share_tokens', { class_id: classId, token: COURSE_TOKEN });

	// Lien de cahier : la fiche citée dans une séance d'il y a deux jours
	await insert('class_journal_entries', {
		class_id: classId,
		entry_date: new Date(Date.now() - 2 * 86_400_000).toISOString().slice(0, 10),
		is_published: true,
		lesson_content: `[[worksheet:${worksheetId}|Fiche corrigée]]`
	});
	await insert('class_journal_share_tokens', { class_id: classId, token: JOURNAL_TOKEN });
});

afterAll(async () => {
	await purgeTokens();
	// Dans cet ordre : une ligne de fiche et une assignation retiennent leur exercice, et un exercice
	// public resté orphelin fausserait les recherches de la suite suivante
	await service.from('exercise_assignments').delete().eq('student_id', studentId);
	await service.from('exercise_assignments').delete().eq('assigned_by', teacherId);
	for (const [table, column] of [
		['worksheets', 'created_by'],
		['exercises', 'created_by']
	]) {
		const { error } = await service
			.from(table as never)
			.delete()
			.eq(column, teacherId);
		expect(error, table).toBeNull();
	}
	await cleanupAllTestData();
});

// ============================================================================
// L'ÉLÈVE, PAR LA BASE
// ============================================================================

describe('exercice lu par une fiche seulement', () => {
	it('B1 : l’élève lit la fiche d’identité, pas le contenu', async () => {
		const { data } = await student.from('exercises').select('id').eq('id', worksheetOnly);
		expect(data).toHaveLength(1);
		expect(await versionsRead(student, worksheetOnly)).toBe(0);
	});

	it('B1 : ni par la ligne de la fiche', async () => {
		const { data, error } = await student
			.from('worksheet_exercises')
			.select(
				'id, version:exercise_versions!worksheet_exercises_exercise_version_fkey(id, variations)'
			)
			.eq('worksheet_id', worksheetId)
			.eq('exercise_id', worksheetOnly);
		expect(error).toBeNull();
		expect(data).toHaveLength(1);
		expect(data?.[0].version).toBeNull();
	});

	it('B1 : ni par `latest_exercise_versions`, ni en cherchant dans le texte', async () => {
		const latest = await student.rpc('latest_exercise_versions', {
			p_exercise_ids: [worksheetOnly, publicExercise, givenExercise]
		});
		expect(latest.error).toBeNull();
		expect(latest.data?.map((v) => v.exercise_id).sort()).toEqual(
			[publicExercise, givenExercise].sort()
		);

		// `search_exercises` : l'ancienne, gardée le temps que la prod ne l'appelle plus
		for (const name of ['search_exercise_bank', 'search_exercises'] as const) {
			const search = await student.rpc(name, { p_search: 'zzcorr' });
			expect(search.error).toBeNull();
			expect(search.data?.map((r) => r.exercise_id).sort()).toEqual(
				[publicExercise, givenExercise].sort()
			);
		}
	});

	it('B2 : libérée, la correction arrive par la page ; la base ne la donne toujours pas', async () => {
		await setAssignment({ show_corrections: true, correction_release_mode: 'immediate' });
		expect(await studentPage()).toContain('SECRET');
		expect(await versionsRead(student, worksheetOnly)).toBe(0);
	});

	it('B3 : reprise, elle disparaît de la page, l’énoncé reste', async () => {
		await setAssignment({ show_corrections: false });
		const page = await studentPage();
		expect(page).toContain('ENONCE');
		expect(page).not.toContain('SECRET');
	});
});

it('un exercice privé, ouvert par son adresse publique, est refusé (403) et non en panne', async () => {
	await expect(
		loadPublicExercise({
			params: { slug: worksheetOnly },
			locals: { supabase: student },
			url: new URL(`http://localhost/exercice/${worksheetOnly}`)
		} as never)
	).rejects.toMatchObject({ status: 403 });
});

it('B5 : l’ancien membre relit sa fiche, aux mêmes règles', async () => {
	const setStatus = async (status: 'active' | 'archived') => {
		const { data, error } = await service
			.from('class_members')
			.update({ status })
			.eq('student_id', studentId)
			.select('id');
		expect(error).toBeNull();
		expect(data).toHaveLength(1);
	};
	await setStatus('archived');
	try {
		const page = await studentPage();
		expect(page).toContain('ENONCE');
		expect(page).not.toContain('SECRET');
		expect(await versionsRead(student, worksheetOnly)).toBe(0);
	} finally {
		await setStatus('active');
	}
});

describe('badge « Corrections disponibles » : la carte et la page disent la même chose (L239)', () => {
	const day = 86_400_000;
	const at = (offset: number) => new Date(Date.now() + offset * day).toISOString();
	let lineIds: string[];

	/** Masque ou montre la correction de ces lignes, pour cette distribution */
	async function setLines(ids: string[], show: boolean): Promise<void> {
		const { data, error } = await service
			.from('worksheet_assignment_exercise_settings')
			.upsert(
				ids.map((id) => ({
					assignment_id: assignmentId,
					worksheet_exercise_id: id,
					show_correction: show
				})),
				{ onConflict: 'assignment_id,worksheet_exercise_id' }
			)
			.select('id');
		expect(error).toBeNull();
		expect(data).toHaveLength(ids.length);
	}

	beforeAll(async () => {
		const { data } = await service
			.from('worksheet_exercises')
			.select('id')
			.eq('worksheet_id', worksheetId);
		lineIds = (data ?? []).map((line) => line.id);
		expect(lineIds).toHaveLength(3);
	});

	afterAll(async () => {
		await service
			.from('worksheet_assignment_exercise_settings')
			.delete()
			.eq('assignment_id', assignmentId);
		await setAssignment({
			show_corrections: false,
			correction_release_mode: 'immediate',
			correction_release_at: null
		});
	});

	it.each([
		['manuel, pas publiées', 'manual', null, false],
		['manuel, publiées', 'manual', -1, true],
		['programmées, avant la date', 'scheduled', 1, false],
		['programmées, après la date', 'scheduled', -1, true],
		['immédiat', 'immediate', null, true]
	] as const)('%s', async (_name, mode, offset, expected) => {
		await setAssignment({
			show_corrections: true,
			correction_release_mode: mode,
			correction_release_at: offset === null ? null : at(offset)
		});
		expect(await badges()).toEqual({ card: expected, page: expected });
	});

	it('publiées, en partie masquées : badge ; toutes masquées : plus de badge', async () => {
		await setAssignment({ show_corrections: true, correction_release_mode: 'immediate' });
		await setLines(lineIds.slice(1), false);
		expect(await badges()).toEqual({ card: true, page: true });
		await setLines(lineIds, false);
		expect(await badges()).toEqual({ card: false, page: false });
	});
});

describe('B4 : public ou donné seul, même s’il est aussi dans une fiche', () => {
	it('l’exercice public se lit, sans compte compris', async () => {
		expect(await versionsRead(student, publicExercise)).toBe(1);
		expect(await versionsRead(visitor, publicExercise)).toBe(1);
	});

	it('l’exercice donné seul se lit, par l’élève seulement', async () => {
		expect(await versionsRead(student, givenExercise)).toBe(1);
		expect(await versionsRead(visitor, givenExercise)).toBe(0);
	});

	it('`get_student_exercises` : une assignation « public » ne donne rien', async () => {
		const { data, error } = await student.rpc('get_student_exercises', { p_student_id: studentId });
		expect(error).toBeNull();
		const ids = data?.map((e) => e.exercise_id) ?? [];
		expect(ids).toContain(givenExercise);
		expect(ids).toContain(publicExercise);
		expect(ids).not.toContain(publicAssignment);
		expect(ids).not.toContain(foreignAssignment);
		expect(ids).not.toContain(worksheetOnly);
		expect(await versionsRead(student, foreignAssignment)).toBe(0);
	});
});

it('B6 : le prof lit le contenu de tous ses exercices', async () => {
	for (const id of [worksheetOnly, publicExercise, givenExercise, publicAssignment]) {
		expect(await versionsRead(teacher, id)).toBe(1);
	}
});

// ============================================================================
// LES LIENS SANS COMPTE
// ============================================================================

describe('liens sans compte', () => {
	async function byJournal(): Promise<unknown> {
		const { data, error } = await visitor.rpc('get_worksheet_by_share_token', {
			p_token: JOURNAL_TOKEN,
			p_worksheet_id: worksheetId
		});
		expect(error).toBeNull();
		return data;
	}

	async function byCourse(): Promise<unknown> {
		const { data, error } = await visitor.rpc('get_course_worksheet_by_share_token', {
			p_token: COURSE_TOKEN,
			p_worksheet_id: worksheetId
		});
		expect(error).toBeNull();
		return data;
	}

	/** Trois exercices, dans l'ordre, réduits à leur identité (L237) */
	function expectNoContent(data: unknown): void {
		const { exercises } = data as {
			exercises: { position: number; exercise_id: string; exercise: Record<string, unknown> }[];
		};
		expect(exercises).toHaveLength(3);
		expect(exercises.map(({ position }) => position)).toEqual(
			exercises.map(({ position }) => position).sort((a, b) => a - b)
		);
		for (const line of exercises) {
			expect(Object.keys(line.exercise).sort()).toEqual(['generic_functions', 'id', 'title']);
			expect(line.exercise.id).toBe(line.exercise_id);
		}
		const text = JSON.stringify(data);
		for (const hidden of ['SECRET', 'FORMULE', 'ENONCE', 'STATEMENT', 'COMMUN', 'COMMON']) {
			expect(text).not.toContain(hidden);
		}
	}

	it('L237 : le lien de cours ne donne ni correction, ni formules, ni énoncé à trous', async () => {
		expectNoContent(await byCourse());
	});

	it('L237 : le lien de cahier non plus', async () => {
		expectNoContent(await byJournal());
	});

	it('B7 : sujet d’évaluation passée, la correction reste, par le lien et avec compte', async () => {
		const { error } = await service
			.from('class_journal_entries')
			.update({ assessment_worksheet_ids: [worksheetId] })
			.eq('class_id', classId);
		expect(error).toBeNull();

		const subject = JSON.stringify(await byJournal());
		for (const kept of ['ENONCE', 'COMMUN', 'SECRET', 'FORMULE']) expect(subject).toContain(kept);
		const own = await student.rpc('get_assessment_worksheet_for_student', {
			p_worksheet_id: worksheetId
		});
		expect(own.error).toBeNull();
		expect(JSON.stringify(own.data)).toContain('SECRET');
		// Le lien de COURS n'ouvre jamais le contenu
		expectNoContent(await byCourse());
	});
});

// ============================================================================
// LES COPIES DE LA CORRECTION
// ============================================================================

describe('tuteur : la correction recopiée dans les anciennes conversations', () => {
	let conversationId: string;

	beforeAll(async () => {
		conversationId = await insert('tutor_conversations', {
			student_id: studentId,
			class_id: classId,
			exercise_id: worksheetOnly,
			exercise_statement: 'ENONCE',
			exercise_correction: 'SECRET'
		});
	});

	it('n’est plus lisible, et n’est pas effacée', async () => {
		for (const client of [student, teacher]) {
			const { data, error } = await client
				.from('tutor_conversations')
				.select('exercise_correction')
				.eq('id', conversationId);
			expect(error?.code).toBe('42501');
			expect(data).toBeNull();
		}
		const { data } = await service
			.from('tutor_conversations')
			.select('exercise_correction')
			.eq('id', conversationId)
			.single();
		expect(data?.exercise_correction).toBe('SECRET');
	});

	it('toutes les autres colonnes restent lisibles', async () => {
		const { data: row } = await service
			.from('tutor_conversations')
			.select('*')
			.eq('id', conversationId)
			.single();
		const others = Object.keys(row ?? {}).filter((c) => c !== 'exercise_correction');
		expect(others.length).toBeGreaterThan(10);
		const { data, error } = await student
			.from('tutor_conversations')
			.select(others.join(', '))
			.eq('id', conversationId);
		expect(error).toBeNull();
		expect(data).toHaveLength(1);
	});

	it('l’élève ouvre et met à jour ses conversations comme avant', async () => {
		const created = await student
			.from('tutor_conversations')
			.insert({ student_id: studentId, exercise_id: givenExercise, exercise_statement: 'ENONCE' })
			.select('id')
			.single();
		expect(created.error).toBeNull();
		const id = created.data?.id ?? '';
		const updated = await student
			.from('tutor_conversations')
			.update({ message_count: 3 })
			.eq('id', id)
			.select('message_count');
		expect(updated.error).toBeNull();
		expect(updated.data).toEqual([{ message_count: 3 }]);
	});
});
