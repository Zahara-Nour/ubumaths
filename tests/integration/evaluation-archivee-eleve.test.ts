/**
 * Contrôle archivé : l'élève destinataire le relit (écart D22) — intégration
 * ===========================================================================
 *
 * Migration `20261205072436_controle_archive_lisible_eleve.sql`. Décision de
 * David (2026-12-05) : archiver range le contrôle côté prof ; l'élève
 * destinataire garde le contrôle, sa série et sa note. Un brouillon reste
 * illisible ; un ancien membre de la classe ne lit rien.
 *
 * DOIT échouer sans la migration (« l'élève nommé relit… », « le membre actif
 * relit… »). `pnpm test:integration tests/integration/evaluation-archivee-eleve.test.ts`.
 *
 * @vitest-environment node
 */

import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';

// Types
type Person = { id: string; client: SupabaseClient };
type Created = { seriesId: string; evaluationId: string };

// Constantes
const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const SERVICE_KEY =
	process.env.SUPABASE_TEST_SERVICE_ROLE_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImV4cCI6MTk4MzgxMjk5Nn0.EGIM96RAZx35lJzdJsyH-qQwv8Hdp7fsn3W0YpN81IU';
const CATEGORIES = [{ category: 'entiers/1', quantity: 2, delay: 20 }];

// Variables
const service = createClient(SUPABASE_URL, SERVICE_KEY, {
	auth: { persistSession: false, autoRefreshToken: false }
});

let teacher: Person;
/** Nommé sur le contrôle archivé et sur le brouillon. */
let named: Person;
/** Membre actif de K1, destinataire par sa classe. */
let classmate: Person;
/** Ancien membre (archivé) de K1. */
let formerMember: Person;
/** Membre actif d'une autre classe : destinataire de rien. */
let outsider: Person;

let archivedEval: Created; // archivée, assignée à `named` et à K1
let draftEval: Created; // brouillon, assigné à `named` (témoin : reste illisible)

// Functions
async function signIn(email: string): Promise<SupabaseClient> {
	const client = createClient(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

async function person(role: 'student' | 'teacher'): Promise<Person> {
	const profile = await TestData.profile().withRole(role).create();
	return { id: profile.id, client: await signIn(profile.email) };
}

/** Série + évaluation posées par le service, au nom du prof. */
async function createEvaluation(
	status: 'draft' | 'published' | 'archived',
	targets: { classId?: string; studentId?: string }[]
): Promise<Created> {
	const { data: series, error: seriesError } = await service
		.from('series')
		.insert({
			title: `Archivée ZZ ${status}`,
			grade: '6',
			items: CATEGORIES,
			created_by: teacher.id
		})
		.select('id')
		.single();
	expect(seriesError, 'décor : série').toBeNull();
	const { data: evaluation, error: evaluationError } = await service
		.from('evaluations')
		.insert({ series_id: series!.id, form: 'interactive', status, created_by: teacher.id })
		.select('id')
		.single();
	expect(evaluationError, 'décor : évaluation').toBeNull();
	for (const target of targets) {
		const { error } = await service.from('evaluation_assignments').insert({
			evaluation_id: evaluation!.id,
			assigned_by: teacher.id,
			class_id: target.classId ?? null,
			student_id: target.studentId ?? null
		});
		expect(error, 'décor : assignation').toBeNull();
	}
	return { seriesId: series!.id, evaluationId: evaluation!.id };
}

/** Ce que l'élève lit du contrôle : évaluation, série, assignations. */
async function whatIsRead(client: SupabaseClient, created: Created) {
	const { data: evaluations, error: e1 } = await client
		.from('evaluations')
		.select('id')
		.eq('id', created.evaluationId);
	const { data: series, error: e2 } = await client
		.from('series')
		.select('id')
		.eq('id', created.seriesId);
	const { data: assignments, error: e3 } = await client
		.from('evaluation_assignments')
		.select('id')
		.eq('evaluation_id', created.evaluationId);
	expect([e1, e2, e3]).toEqual([null, null, null]);
	return {
		evaluation: (evaluations ?? []).length,
		series: (series ?? []).length,
		assignments: (assignments ?? []).length
	};
}

describe('contrôle archivé, côté élève (20261205072436)', () => {
	beforeAll(async () => {
		await cleanupAllTestData();

		teacher = await person('teacher');
		named = await person('student');
		classmate = await person('student');
		formerMember = await person('student');
		outsider = await person('student');

		const k1 = await TestData.class().withName('5e A archivée ZZ').create();
		const k2 = await TestData.class().withName('5e B archivée ZZ').create();
		const { error } = await service.from('class_members').insert([
			{ class_id: k1.id, student_id: classmate.id, status: 'active' },
			{ class_id: k1.id, student_id: formerMember.id, status: 'archived' },
			{ class_id: k2.id, student_id: outsider.id, status: 'active' },
			// Une assignation nominative exige un élève inscrit
			{ class_id: k2.id, student_id: named.id, status: 'active' }
		]);
		expect(error, 'décor : inscriptions').toBeNull();

		archivedEval = await createEvaluation('archived', [
			{ studentId: named.id },
			{ classId: k1.id }
		]);
		draftEval = await createEvaluation('draft', [{ studentId: named.id }]);
	}, 180_000);

	afterAll(async () => {
		await cleanupAllTestData();
	});

	it('l’élève nommé relit le contrôle archivé, sa série et son assignation', async () => {
		expect(await whatIsRead(named.client, archivedEval)).toEqual({
			evaluation: 1,
			series: 1,
			assignments: 1
		});
	});

	it('le membre actif de la classe destinataire le relit aussi', async () => {
		expect(await whatIsRead(classmate.client, archivedEval)).toEqual({
			evaluation: 1,
			series: 1,
			assignments: 1
		});
	});

	it('un ancien membre de la classe ne lit rien', async () => {
		expect(await whatIsRead(formerMember.client, archivedEval)).toEqual({
			evaluation: 0,
			series: 0,
			assignments: 0
		});
	});

	it('un élève d’une autre classe ne lit rien', async () => {
		expect(await whatIsRead(outsider.client, archivedEval)).toEqual({
			evaluation: 0,
			series: 0,
			assignments: 0
		});
	});

	it('témoin : un brouillon assigné reste illisible pour l’élève nommé', async () => {
		expect(await whatIsRead(named.client, draftEval)).toEqual({
			evaluation: 0,
			series: 0,
			assignments: 0
		});
	});

	it('l’élève ne peut pas désarchiver lui-même (0 ligne, base inchangée)', async () => {
		const { data } = await named.client
			.from('evaluations')
			.update({ status: 'published' })
			.eq('id', archivedEval.evaluationId)
			.select('id');
		expect(data).toEqual([]);
		const { data: truth } = await service
			.from('evaluations')
			.select('status')
			.eq('id', archivedEval.evaluationId)
			.single();
		expect(truth?.status).toBe('archived');
	});
});
