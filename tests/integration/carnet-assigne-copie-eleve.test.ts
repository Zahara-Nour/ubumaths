/**
 * V265 — un carnet assigné non verrouillé s'ouvre dans la copie de l'élève
 * =========================================================================
 *
 * Décisions de David (2026-12-18) :
 *   - à l'ouverture d'un carnet assigné non verrouillé, l'élève obtient une
 *     copie enregistrée à lui (créée la 1re fois, retrouvée ensuite) ;
 *   - le lien copie ↔ carnet d'origine est une colonne de `python_notebooks`
 *     (`source_notebook_id`), unique par élève et carnet d'origine ;
 *   - la copie compte dans la limite de 50 carnets ;
 *   - les vérifications faites dans la copie s'enregistrent sous le carnet
 *     d'origine (suivi du prof).
 *
 * Question d'accès : personne ne gagne d'accès. Les témoins ci-dessous
 * vérifient que la RLS en place suffit (l'élève crée ses carnets, le prof lit
 * ceux de ses élèves, un camarade ne lit pas la copie).
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';
import {
	findOrCreateStudentCopy,
	readAssignmentAccess
} from '#lib/server/python/notebook-student-copy.ts';
import { notebookContentSchema } from '#lib/server/validation/notebooks.ts';

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const service = createServiceRoleClient();

// Forme réelle d'un carnet enregistré par l'éditeur (schéma de la route PUT).
const ORIGIN_CONTENT = {
	version: '1.0',
	metadata: {
		title: 'Carnet V265 ZZ',
		created_at: '2026-09-01T08:00:00.000Z',
		updated_at: '2026-09-02T08:00:00.000Z'
	},
	cells: [
		{
			id: 'cell-code-1',
			type: 'code',
			source: 'x = 1',
			execution_count: 1,
			outputs: [{ output_type: 'stream', name: 'stdout', text: '1\n' }],
			state: 'success'
		},
		{
			id: 'cell-checkpoint-1',
			type: 'checkpoint',
			source: '',
			execution_count: null,
			outputs: [],
			state: 'idle',
			checkpoint: { mode: 'variable_check', expected_vars: { x: 3 } },
			hint: 'Change la valeur de x.'
		}
	]
};

async function clientFor(email: string): Promise<SupabaseClient<Database>> {
	const client = createClient<Database>(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`sign-in failed for ${email}: ${error.message}`);
	return client;
}

async function insertNotebook(row: Record<string, unknown>): Promise<string> {
	const { data, error } = await service
		.from('python_notebooks')
		.insert(row as never)
		.select('id')
		.single();
	if (error) throw new Error(`python_notebooks: ${error.message}`);
	return data.id;
}

async function copiesOf(studentId: string, originId: string): Promise<string[]> {
	const { data, error } = await service
		.from('python_notebooks')
		.select('id')
		.eq('author_id', studentId)
		.eq('source_notebook_id', originId);
	expect(error).toBeNull();
	return (data ?? []).map((r) => r.id);
}

describe('V265 — copie de l’élève d’un carnet assigné non verrouillé', () => {
	let teacherId: string;
	let teacher: SupabaseClient<Database>;
	let classId: string;
	let originId: string;
	let studentId: string;
	let student: SupabaseClient<Database>;
	let classmate: SupabaseClient<Database>;
	let fullStudentId: string;
	let fullStudent: SupabaseClient<Database>;

	async function origin() {
		const { data, error } = await service
			.from('python_notebooks')
			.select('id, title, description, content')
			.eq('id', originId)
			.single();
		if (error) throw new Error(error.message);
		return data;
	}

	beforeAll(async () => {
		await cleanupAllTestData();

		const t = await TestData.profile().withRole('teacher').create();
		teacherId = t.id;
		teacher = await clientFor(t.email);
		const klass = await TestData.class().withName('2de V265 ZZ').create();
		classId = klass.id;

		const mkStudent = async () => {
			const p = await TestData.profile().withRole('student').create();
			const { error } = await service
				.from('class_members')
				.insert({ class_id: classId, student_id: p.id, status: 'active' });
			expect(error).toBeNull();
			return { id: p.id, client: await clientFor(p.email) };
		};
		const s = await mkStudent();
		studentId = s.id;
		student = s.client;
		classmate = (await mkStudent()).client;
		const f = await mkStudent();
		fullStudentId = f.id;
		fullStudent = f.client;

		originId = await insertNotebook({
			title: 'Carnet V265 ZZ',
			description: 'Consigne ZZ',
			content: ORIGIN_CONTENT,
			author_id: teacherId
		});
		const { error: aErr } = await service.from('python_notebook_assignments').insert({
			notebook_id: originId,
			class_id: classId,
			shared_by: teacherId,
			readonly: false
		});
		expect(aErr).toBeNull();

		// L'élève « plein » a déjà ses 50 carnets.
		const rows = Array.from({ length: 50 }, (_, i) => ({
			title: `Carnet plein ${i} ZZ`,
			content: { version: '1.0', metadata: {}, cells: [] },
			author_id: fullStudentId
		}));
		const { error: fullErr } = await service.from('python_notebooks').insert(rows);
		expect(fullErr).toBeNull();
	});

	afterAll(async () => {
		await cleanupAllTestData();
	});

	it('à la première ouverture, crée une copie à l’élève, liée au carnet d’origine', async () => {
		const result = await findOrCreateStudentCopy(student, studentId, await origin());
		expect(result.kind).toBe('copy');
		if (result.kind !== 'copy') return;

		const { data: copy, error } = await service
			.from('python_notebooks')
			.select('*')
			.eq('id', result.id)
			.single();
		expect(error).toBeNull();
		const row = copy as Record<string, unknown>;
		expect(row.author_id).toBe(studentId);
		expect(row.source_notebook_id).toBe(originId);
		expect(row.title).toBe('Carnet V265 ZZ');
		expect(row.description).toBe('Consigne ZZ');
		expect(row.is_public).toBe(false);
		expect(row.is_template).toBe(false);
		// Mêmes identifiants de cellules : les vérifications sont rangées par
		// `cell_id` sous le carnet d'origine.
		const cells = (row.content as { cells: Array<{ id: string }> }).cells;
		expect(cells.map((c) => c.id)).toEqual(['cell-code-1', 'cell-checkpoint-1']);
		// La copie s'enregistre : son contenu passe le schéma de la route PUT,
		// avec ses propres dates (pas celles du carnet du prof).
		expect(notebookContentSchema.safeParse(row.content).success).toBe(true);
		const metadata = (row.content as { metadata: Record<string, unknown> }).metadata;
		expect(metadata.created_at).not.toBe(ORIGIN_CONTENT.metadata.created_at);
	});

	it('à l’ouverture suivante, retrouve la même copie sans en créer d’autre', async () => {
		const first = await findOrCreateStudentCopy(student, studentId, await origin());
		const second = await findOrCreateStudentCopy(student, studentId, await origin());
		expect(second).toEqual(first);
		expect(await copiesOf(studentId, originId)).toHaveLength(1);
	});

	it('deux ouvertures simultanées ne créent qu’une copie', async () => {
		const o = await origin();
		const otherOrigin = await insertNotebook({ ...o, id: undefined, author_id: teacherId });
		const oo = { ...o, id: otherOrigin };
		const [a, b] = await Promise.all([
			findOrCreateStudentCopy(student, studentId, oo),
			findOrCreateStudentCopy(student, studentId, oo)
		]);
		expect(a).toEqual(b);
		expect(await copiesOf(studentId, otherOrigin)).toHaveLength(1);
	});

	it('une seconde copie du même carnet pour le même élève est refusée par la base', async () => {
		const { error } = await student.from('python_notebooks').insert({
			title: 'Doublon ZZ',
			content: ORIGIN_CONTENT,
			author_id: studentId,
			source_notebook_id: originId
		});
		expect(error?.code).toBe('23505');
	});

	it('la copie compte dans la limite de 50 carnets', async () => {
		const result = await findOrCreateStudentCopy(fullStudent, fullStudentId, await origin());
		expect(result.kind).toBe('limit');
		expect(await copiesOf(fullStudentId, originId)).toHaveLength(0);
	});

	it('le prof de l’élève lit sa copie ; un camarade ne la lit pas', async () => {
		const [copyId] = await copiesOf(studentId, originId);
		const { data: seenByTeacher } = await teacher
			.from('python_notebooks')
			.select('id')
			.eq('id', copyId);
		expect(seenByTeacher).toHaveLength(1);
		const { data: seenByClassmate } = await classmate
			.from('python_notebooks')
			.select('id')
			.eq('id', copyId);
		expect(seenByClassmate).toHaveLength(0);
	});

	it('une vérification faite dans la copie s’enregistre sous le carnet d’origine, lue par le prof', async () => {
		const { error } = await student.rpc('upsert_checkpoint_run', {
			p_notebook_id: originId,
			p_cell_id: 'cell-checkpoint-1',
			p_status: 'passed',
			p_error_message: null as unknown as string
		});
		expect(error).toBeNull();
		const { data } = await teacher
			.from('python_notebook_checkpoint_runs')
			.select('user_id, status')
			.eq('notebook_id', originId);
		expect(data).toEqual([{ user_id: studentId, status: 'passed' }]);
	});

	it('le carnet d’origine supprimé, la copie reste à l’élève, déliée', async () => {
		const o = await origin();
		const doomed = await insertNotebook({ ...o, id: undefined, author_id: teacherId });
		const result = await findOrCreateStudentCopy(student, studentId, { ...o, id: doomed });
		expect(result.kind).toBe('copy');
		if (result.kind !== 'copy') return;

		// Suppression par le prof, sous SA session : l'action de la clé étrangère
		// délie la copie de l'élève qu'il ne peut pas modifier lui-même.
		const { data: deleted, error } = await teacher
			.from('python_notebooks')
			.delete()
			.eq('id', doomed)
			.select('id');
		expect(error).toBeNull();
		expect(deleted).toEqual([{ id: doomed }]);
		const { data } = await service
			.from('python_notebooks')
			.select('id, source_notebook_id')
			.eq('id', result.id)
			.single();
		expect(data).toEqual({ id: result.id, source_notebook_id: null });
	});

	it('plusieurs assignations du même carnet : lecture seule dès qu’une l’est', async () => {
		const o = await origin();
		const twice = await insertNotebook({ ...o, id: undefined, author_id: teacherId });
		const klass2 = await TestData.class().withName('2de V265 bis ZZ').create();
		const { error: mErr } = await service
			.from('class_members')
			.insert({ class_id: klass2.id, student_id: studentId, status: 'active' });
		expect(mErr).toBeNull();
		const { error: aErr } = await service.from('python_notebook_assignments').insert([
			{ notebook_id: twice, class_id: classId, shared_by: teacherId, readonly: false },
			{ notebook_id: twice, class_id: klass2.id, shared_by: teacherId, readonly: true }
		]);
		expect(aErr).toBeNull();

		expect(await readAssignmentAccess(student, twice)).toEqual({ assigned: true, readonly: true });
		expect(await readAssignmentAccess(student, originId)).toEqual({
			assigned: true,
			readonly: false
		});
		expect(await readAssignmentAccess(classmate, twice)).toEqual({
			assigned: true,
			readonly: false
		});
	});
});
