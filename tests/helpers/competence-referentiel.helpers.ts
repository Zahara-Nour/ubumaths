/**
 * Helpers for competence referentiel integration tests
 * =====================================================
 *
 * Provides fixtures and utilities specific to the skills / competences system
 * (Family A knowledge and Family B competence tables introduced by migration
 * 20260609120000..20260609120002).
 *
 * These helpers use the service-role client so they bypass RLS and are suitable
 * for test setup / teardown only.  Tests themselves use authenticated clients
 * (createAuthenticatedClient) to validate RLS policies.
 */

import { createServiceRoleClient, generateTestEmail } from './database/trigger-test-helpers';
import { deleteTestAuthUsers } from './database/postgres-client';
import { TestData } from './database/test-data-factory';
import { createAuthenticatedClient } from './database/supabase-client';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';

// ---------------------------------------------------------------------------
// Type aliases for the new tables (not yet in generated database.ts)
// ---------------------------------------------------------------------------

export type SkillRow = {
	id: string;
	family: 'knowledge' | 'competence';
	subdimension_id: string | null;
	regime_acquisition: 'fluence' | 'diversite';
	observable_code: string | null;
	name: string;
	display_order: number;
	niveau_scolaire: string | null;
};

export type StudentSkillStateARow = {
	student_id: string;
	point_id: string;
	is_acquired: boolean;
	total_successes: number;
	distinct_template_successes: number;
	success_days: number;
	last_success_at: string | null;
	last_attempt_at: string | null;
	needs_remediation: boolean;
	updated_at: string;
};

export type StudentSkillStateAViewRow = StudentSkillStateARow & {
	needs_remediation: boolean;
};

export type StudentObservableStateRow = {
	student_id: string;
	observable_id: string;
	count_plus: number;
	count_minus: number;
	is_acquis: boolean;
	last_attempt_at: string | null;
	updated_at: string;
};

export type StudentCompetenceLevelRow = {
	student_id: string;
	math_competence_id: string;
	niveau: 'insuffisante' | 'fragile' | 'satisfaisante' | 'tres_bonne';
	validated_observables: string[] | null;
	missing_for_next: string[] | null;
	task_count: number | null;
	last_recalc_at: string;
};

export type EvaluationTaskRow = {
	id: string;
	teacher_id: string;
	class_id: string | null;
	niveau_scolaire: string;
	name: string;
};

// ---------------------------------------------------------------------------
// Seed lookup helpers
// ---------------------------------------------------------------------------

/**
 * Point de test déterministe pour un « sujet » (fragment de nom) et un rang.
 *
 * Les anciens objectifs (thèmes → objectifs → points) n'existent plus : le point est un point
 * NEUF, posé sur le nœud d'un point réel du programme de 6e, sous un code stable
 * `TEST-SK-<sujet>-<rang>`. L'upsert le remet à l'état initial (régime « diversite », non archivé)
 * à chaque appel ; `cleanupCompetenceTestData` le supprime.
 *
 * Sans grade, VOULU : il reste hors des ensembles exacts que vérifient les tests de seed, et hors
 * de la règle « au plus un point par programme et par modèle » (qui compare les grades). Ces tests
 * portent sur l'acquisition (un tag → un état), pas sur les règles de tag, éprouvées par
 * `tags-modeles-points.test.ts`. Un modèle tagué de deux points de test sans grade n'existe pas en
 * prod (tous les points y ont un grade) : ne pas s'en servir pour prouver une règle de tag.
 */
export async function getKnowledgeSkill(
	service: SupabaseClient<Database>,
	objectiveNameFragment: string,
	nth: number
): Promise<SkillRow> {
	const { data: ancre, error: ancreErr } = await service
		.from('curriculum_points')
		.select('node_id')
		.eq('grade', '6')
		.order('code', { ascending: true })
		.limit(1)
		.single();
	if (ancreErr || !ancre) {
		throw new Error(
			`getKnowledgeSkill: aucun point de 6e pour ancrer le nœud: ${ancreErr?.message}`
		);
	}

	const slug = objectiveNameFragment
		.normalize('NFD')
		.replace(/[\u0300-\u036f]/g, '')
		.replace(/[^A-Za-z0-9]+/g, '-')
		.toUpperCase();
	const code = `TEST-SK-${slug}-${nth}`;

	const { data: point, error: pointErr } = await service
		.from('curriculum_points')
		.upsert(
			{
				code,
				name: `Point de test ${objectiveNameFragment} #${nth}`,
				kind: 'connaissance',
				node_id: ancre.node_id,
				grade: null,
				regime_acquisition: 'diversite',
				archived_at: null,
				display_order: nth
			},
			{ onConflict: 'code' }
		)
		.select('*')
		.single();

	if (pointErr || !point) {
		throw new Error(`getKnowledgeSkill: point de test '${code}' non créé: ${pointErr?.message}`);
	}

	return point as unknown as SkillRow;
}

/**
 * Force le régime de validation d'un point (fixture de test).
 *
 * Le seed du programme ne distingue pas les automatismes — tous les points
 * héritent du défaut `capacite_attendue`. Les tests qui exercent la règle
 * `automatisme` (§6.1) posent donc elles-mêmes le champ sur le point ciblé.
 */
export async function setPointRegime(
	service: SupabaseClient<Database>,
	pointId: string,
	regime: 'fluence' | 'diversite'
): Promise<void> {
	const { error } = await service
		.from('curriculum_points' as never)
		.update({ regime_acquisition: regime } as never)
		.eq('id', pointId);
	if (error) throw new Error(`setPointRegime failed: ${error.message}`);
}

/** Fetch a competence observable by (competence code, observable_code). */
export async function getObservableSkill(
	service: SupabaseClient<Database>,
	competenceCode: string,
	observableCode: string
): Promise<SkillRow> {
	// Resolve competence id
	const { data: comp, error: compErr } = await service
		.from('math_competences' as never)
		.select('id')
		.eq('code', competenceCode)
		.single();

	if (compErr || !comp) {
		throw new Error(`getObservableSkill: competence '${competenceCode}' not found`);
	}

	// Find skill via subdimension (skills carry observable_code per subdimension)
	const { data: skill, error: skillErr } = await service
		.from('observables' as never)
		.select('*, math_competence_subdimensions!observables_subdimension_id_fkey(math_competence_id)')
		.eq('observable_code', observableCode)
		.limit(20);

	if (skillErr || !skill) {
		throw new Error(`getObservableSkill: error loading skills: ${skillErr?.message}`);
	}

	// Filter by competence id
	const matching = (
		skill as Array<
			SkillRow & { math_competence_subdimensions: { math_competence_id: string } | null }
		>
	).filter(
		(s) => s.math_competence_subdimensions?.math_competence_id === (comp as { id: string }).id
	);

	if (matching.length === 0) {
		throw new Error(
			`getObservableSkill: no observable '${observableCode}' for competence '${competenceCode}'`
		);
	}

	return matching[0] as SkillRow;
}

/** Return the UUID of a math_competence by code. */
export async function getMathCompetenceId(
	service: SupabaseClient<Database>,
	code: string
): Promise<string> {
	const { data, error } = await service
		.from('math_competences' as never)
		.select('id')
		.eq('code', code)
		.single();

	if (error || !data) {
		throw new Error(`getMathCompetenceId: competence '${code}' not found: ${error?.message}`);
	}

	return (data as { id: string }).id;
}

// ---------------------------------------------------------------------------
// Attempt insertion helpers (service role — for cache pre-population)
// ---------------------------------------------------------------------------

/**
 * Range le modèle sur le nœud du point : la base refuse de taguer un modèle qui n'est pas rangé
 * sur le nœud du point (ou sur sa notion). Sans effet si le modèle y est déjà.
 */
async function rangerModeleSurNoeudDuPoint(
	service: SupabaseClient<Database>,
	templateId: string,
	pointId: string
): Promise<void> {
	const { data: point, error: pointErr } = await service
		.from('curriculum_points')
		.select('node_id')
		.eq('id', pointId)
		.single();
	if (pointErr || !point) {
		throw new Error(
			`rangerModeleSurNoeudDuPoint: point ${pointId} introuvable: ${pointErr?.message}`
		);
	}
	const { error } = await service
		.from('question_templates')
		.update({ classification_node_id: point.node_id })
		.eq('id', templateId);
	if (error) {
		throw new Error(`rangerModeleSurNoeudDuPoint: rangement refusé: ${error.message}`);
	}
}

/** Insert a single Family A (knowledge) skill_attempt via service role. */
export async function insertKnowledgeAttempt(
	service: SupabaseClient<Database>,
	params: {
		studentId: string;
		skillId: string;
		templateId: string;
		success: boolean;
		source?: 'auto' | 'srs' | 'teacher' | 'student_self';
		/** Instant de la réponse (défaut : maintenant) ; un acquis demande deux jours (ADR 0060) */
		createdAt?: Date;
	}
): Promise<void> {
	// Family A: the attempt references a template; the after-insert trigger derives
	// the skill from the template's tags. Tag the template with skillId first, then
	// insert WITHOUT skill_id (chk_attempt_regime requires observable_id NULL when
	// template_id is set).
	await rangerModeleSurNoeudDuPoint(service, params.templateId, params.skillId);
	const { error: tagErr } = await service
		.from('question_template_points' as never)
		.upsert({ template_id: params.templateId, point_id: params.skillId } as never, {
			onConflict: 'template_id,point_id'
		});
	if (tagErr) {
		throw new Error(`insertKnowledgeAttempt tag failed: ${tagErr.message}`);
	}

	const { error } = await service.from('skill_attempts').insert({
		student_id: params.studentId,
		template_id: params.templateId,
		success: params.success,
		source: params.source ?? 'auto',
		...(params.createdAt && { created_at: params.createdAt.toISOString() })
	});

	if (error) {
		throw new Error(`insertKnowledgeAttempt failed: ${error.message}`);
	}
}

/** Il y a `days` jours, à la même heure : une réponse d'un autre jour (ADR 0060) */
export function daysAgo(days: number): Date {
	return new Date(Date.now() - days * 24 * 60 * 60 * 1000);
}

/** Insert a single Family B (competence) skill_attempt via service role. */
export async function insertCompetenceAttempt(
	service: SupabaseClient<Database>,
	params: {
		studentId: string;
		skillId: string;
		taskId: string;
		code: 'plus' | 'minus';
		source?: 'auto' | 'teacher' | 'student_self';
	}
): Promise<void> {
	const { error } = await service.from('skill_attempts').insert({
		student_id: params.studentId,
		observable_id: params.skillId,
		task_id: params.taskId,
		code: params.code,
		source: params.source ?? 'teacher'
	});

	if (error) {
		throw new Error(`insertCompetenceAttempt failed: ${error.message}`);
	}
}

// ---------------------------------------------------------------------------
// Cache read helpers
// ---------------------------------------------------------------------------

/** Read the Family A cache row for (student, skill). Returns null if absent. */
export async function getSkillStateA(
	service: SupabaseClient<Database>,
	studentId: string,
	skillId: string
): Promise<StudentSkillStateARow | null> {
	const { data, error } = await service
		.from('student_point_state' as never)
		.select('*')
		.eq('student_id', studentId)
		.eq('point_id', skillId)
		.maybeSingle();

	if (error) throw new Error(`getSkillStateA failed: ${error.message}`);
	return data as StudentSkillStateARow | null;
}

/** Read the VIEW row (includes to_review flag). Returns null if absent. */
export async function getSkillStateAView(
	service: SupabaseClient<Database>,
	studentId: string,
	skillId: string
): Promise<StudentSkillStateAViewRow | null> {
	const { data, error } = await service
		.from('student_point_state_v' as never)
		.select('*')
		.eq('student_id', studentId)
		.eq('point_id', skillId)
		.maybeSingle();

	if (error) throw new Error(`getSkillStateAView failed: ${error.message}`);
	return data as StudentSkillStateAViewRow | null;
}

/** Read the Family B observable cache row for (student, skill). */
export async function getObservableState(
	service: SupabaseClient<Database>,
	studentId: string,
	skillId: string
): Promise<StudentObservableStateRow | null> {
	const { data, error } = await service
		.from('student_observable_state' as never)
		.select('*')
		.eq('student_id', studentId)
		.eq('observable_id', skillId)
		.maybeSingle();

	if (error) throw new Error(`getObservableState failed: ${error.message}`);
	return data as StudentObservableStateRow | null;
}

/** Read the competence-level cache row for (student, math_competence). */
export async function getCompetenceLevel(
	service: SupabaseClient<Database>,
	studentId: string,
	mathCompetenceId: string
): Promise<StudentCompetenceLevelRow | null> {
	const { data, error } = await service
		.from('student_competence_level' as never)
		.select('*')
		.eq('student_id', studentId)
		.eq('math_competence_id', mathCompetenceId)
		.maybeSingle();

	if (error) throw new Error(`getCompetenceLevel failed: ${error.message}`);
	return data as StudentCompetenceLevelRow | null;
}

// ---------------------------------------------------------------------------
// Fake question_template helper
// ---------------------------------------------------------------------------

/** Create a minimal question_template row for use as template_id in attempts. */
export async function createFakeTemplate(
	service: SupabaseClient<Database>,
	createdBy: string
): Promise<string> {
	const { data, error } = await service
		.from('question_templates')
		.insert({
			title: `test-template-${crypto.randomUUID()}`,
			// CHECK question_templates_type_check: valid types only (not 'direct').
			type: 'numerical_exact',
			level: 1,
			// CHECK question_templates_valid_grades: is_valid_grade_array accepts '6', not '6e'.
			grades: ['6'],
			status: 'published',
			// CHECK variations_minimum_one: jsonb_array_length(variations) >= 1.
			variations: [{}],
			created_by: createdBy
		})
		.select('id')
		.single();

	if (error || !data) {
		throw new Error(`createFakeTemplate failed: ${error?.message}`);
	}

	return data.id;
}

// ---------------------------------------------------------------------------
// Evaluation task helper
// ---------------------------------------------------------------------------

/** Create an evaluation_task via service role. Returns the task id. */
export async function createEvaluationTask(
	service: SupabaseClient<Database>,
	params: {
		teacherId: string;
		classId?: string | null;
		name?: string;
		niveauScolaire?: string;
	}
): Promise<string> {
	// Mono-teacher: evaluation_tasks.teacher_id was dropped (role-based ownership).
	void params.teacherId;
	const { data, error } = await service
		.from('evaluation_tasks')
		.insert({
			class_id: params.classId ?? null,
			name: params.name ?? 'Test task',
			niveau_scolaire: params.niveauScolaire ?? '6e'
		})
		.select('id')
		.single();

	if (error || !data) {
		throw new Error(`createEvaluationTask failed: ${error?.message}`);
	}

	return (data as { id: string }).id;
}

// ---------------------------------------------------------------------------
// Cleanup helper (extends the standard cleanupAllTestData for new tables)
// ---------------------------------------------------------------------------

/**
 * Delete all test data for the competence referentiel tables.
 * Called in afterAll / beforeEach to keep tests isolated.
 * Respects FK cascade order.
 *
 * Strategy: find all test profiles (email @test.com), then delete
 * every dependent row by student_id / teacher_id, then remove the
 * profiles themselves and auth.users entries.
 */
export async function cleanupCompetenceTestData(): Promise<void> {
	const service = createServiceRoleClient();

	// Step 0: les points de test de getKnowledgeSkill — leurs tags, les états des élèves et la
	// couverture des séances d'abord (clés en RESTRICT / NO ACTION depuis L112 : supprimer un
	// point travaillé est refusé), puis les points.
	const { data: testPoints } = await service
		.from('curriculum_points')
		.select('id')
		.like('code', 'TEST-SK-%');
	const testPointIds = (testPoints ?? []).map((p) => p.id);
	if (testPointIds.length > 0) {
		await service
			.from('question_template_points' as never)
			.delete()
			.in('point_id', testPointIds);
		await service.from('student_point_state').delete().in('point_id', testPointIds);
		await service.from('journal_entry_points').delete().in('point_id', testPointIds);
		const { data: deleted } = await service
			.from('curriculum_points')
			.delete()
			.in('id', testPointIds)
			.select('id');
		if ((deleted ?? []).length !== testPointIds.length) {
			throw new Error('cleanupCompetenceTestData: points de test TEST-SK-* non supprimés');
		}
	}

	// Step 1: collect test profile IDs
	const { data: profiles } = await service
		.from('profiles')
		.select('id, role')
		.like('email', '%@test.com');

	if (!profiles || profiles.length === 0) return;

	const allIds = profiles.map((p) => p.id);

	// Step 2: delete attempts (leaf; ON DELETE CASCADE from profiles already handles it,
	// but we do it explicitly to avoid trigger side-effects on non-existent cache rows)
	if (allIds.length > 0) {
		await service
			.from('skill_attempts' as never)
			.delete()
			.in('student_id', allIds);

		// Step 3: caches
		await service
			.from('student_point_state' as never)
			.delete()
			.in('student_id', allIds);
		await service
			.from('student_observable_state' as never)
			.delete()
			.in('student_id', allIds);
		await service
			.from('student_competence_level' as never)
			.delete()
			.in('student_id', allIds);
	}

	// Step 4: evaluation tasks. Mono-teacher dropped evaluation_tasks.teacher_id, so
	// they no longer scope by teacher; purge all (test DB only — seed.sql has none).
	// Delete perimeter first (defensive, even though task_id has ON DELETE CASCADE).
	await service
		.from('evaluation_task_perimeter' as never)
		.delete()
		.not('task_id', 'is', null);
	await service
		.from('evaluation_tasks' as never)
		.delete()
		.not('id', 'is', null);

	// Step 5: fake templates (titre `test-template-…`) — scoped to test users to avoid
	// polluting parallel test sessions (B10: filter by created_by)
	if (allIds.length > 0) {
		await service
			.from('question_templates')
			.delete()
			.like('title', 'test-template-%')
			.in('created_by', allIds);
	}

	// Step 6: class membership + classes
	if (allIds.length > 0) {
		await service.from('class_members').delete().in('student_id', allIds);
	}
	// classes no longer carry teacher_id; purge all (test DB only — seed.sql has none).
	await service.from('classes').delete().not('id', 'is', null);

	// Step 7: profiles + auth users — replica-mode deletion. A client-side
	// `from('profiles').delete()` (or auth.admin.deleteUser) is silently aborted by
	// the local-only storage.protect_delete guard reached via
	// trigger_delete_exercise_images on a cascade, leaking the profile →
	// enforce_single_teacher contamination. deleteTestAuthUsers() removes all
	// @test.com profiles + auth users under session_replication_role=replica.
	await deleteTestAuthUsers();
}

// ---------------------------------------------------------------------------
// Endpoint call helpers (for skill-attempts-endpoint tests)
// ---------------------------------------------------------------------------

/**
 * Tag a question_template with a skill via the question_template_skills table.
 * Uses service role to bypass RLS.
 *
 * @param service - Service-role Supabase client
 * @param templateId - UUID of the question_template
 * @param skillId - UUID of the skill to tag
 */
export async function tagTemplateWithSkill(
	service: SupabaseClient<Database>,
	templateId: string,
	skillId: string
): Promise<void> {
	await rangerModeleSurNoeudDuPoint(service, templateId, skillId);
	const { error } = await service
		.from('question_template_points' as never)
		.insert({ template_id: templateId, point_id: skillId } as never);

	if (error) {
		// ON CONFLICT DO NOTHING — duplicate tags are silently accepted
		if (error.code !== '23505') {
			throw new Error(`tagTemplateWithSkill failed: ${error.message}`);
		}
	}
}

/**
 * Return type for callSkillAttemptsEndpoint.
 */
export type SkillAttemptsEndpointResult = {
	status: number;
	body: { inserted: number; point_ids: string[] } | { error: string; detail?: string };
};

/**
 * Convenience wrapper: calls the POST /api/skill-attempts endpoint directly
 * (no HTTP server needed) using a pre-built locals object.
 *
 * @param supabase - Supabase client to use (service role or authenticated)
 * @param user - User object to inject via safeGetSession mock
 * @param body - Request body (template_id, success, etc.)
 */
export async function callSkillAttemptsEndpoint(
	supabase: SupabaseClient<Database>,
	user: import('@supabase/supabase-js').User,
	body: {
		template_id: string;
		success: boolean;
		with_help?: boolean;
		phase_blocage?: string;
		place?: string;
	}
): Promise<SkillAttemptsEndpointResult> {
	const { vi } = await import('vitest');
	const { POST } = await import('../../src/routes/api/skill-attempts/+server');

	const locals: App.Locals = {
		supabase: supabase as unknown as App.Locals['supabase'],
		safeGetSession: vi.fn().mockResolvedValue({ user }),
		user,
		profile: null,
		requestId: crypto.randomUUID()
	};

	const request = new Request('http://localhost/api/skill-attempts', {
		method: 'POST',
		headers: { 'Content-Type': 'application/json' },
		// Lieu exigé par l'API (ADR 0038) : Flash-cards par défaut
		body: JSON.stringify({ place: 'flash_cards', ...body })
	});

	try {
		const response = await POST({ request, locals } as never);
		const responseBody = await response.json();
		return { status: response.status, body: responseBody };
	} catch (err: unknown) {
		// SvelteKit error() throws an object with { status, body } shape
		const httpError = err as { status?: number; body?: { message?: string } };
		return {
			status: httpError.status ?? 500,
			body: { error: httpError.body?.message ?? 'unknown error' }
		};
	}
}

/**
 * Find an existing (template, skill) pair from question_template_skills that
 * was created by migration 20260609130000 — i.e., a real seeded 6e template
 * tagged to a real knowledge skill.
 *
 * Returns null if the migration hasn't been applied yet.
 *
 * @param service - Service-role client
 */
export async function getTaggedKnowledgeTemplate(
	service: SupabaseClient<Database>
): Promise<{ template_id: string; point_id: string } | null> {
	const { data, error } = await service
		.from('question_template_points' as never)
		.select('template_id, point_id')
		.limit(1)
		.maybeSingle();

	if (error) {
		throw new Error(`getTaggedKnowledgeTemplate failed: ${error.message}`);
	}

	if (!data) return null;
	const row = data as { template_id: string; point_id: string };
	return { template_id: row.template_id, point_id: row.point_id };
}

// ---------------------------------------------------------------------------
// Re-export commonly used helpers from other files for convenience
// ---------------------------------------------------------------------------

export { TestData, generateTestEmail, createServiceRoleClient, createAuthenticatedClient };
