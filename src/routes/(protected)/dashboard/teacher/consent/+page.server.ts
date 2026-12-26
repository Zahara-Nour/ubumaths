/**
 * Teacher Consent Management Page - Server-Side Logic
 * =====================================================
 *
 * Handles data loading and actions for managing parental consent.
 * RGPD Article 8 compliance for minors under 15.
 *
 * FEATURES:
 * - Load students requiring consent (grouped by class)
 * - Show consent status (pending, granted, expired, in grace period)
 * - Send/resend consent emails
 * - Update parent email addresses
 */

import { error, fail } from '@sveltejs/kit';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { PageServerLoad, Actions } from './$types';
import { z } from 'zod';
import { AGE_QUESTION_GRADE } from '#lib/utils/age-declaration.ts';
import { requireRole, requireRoles } from '#lib/server/middleware/auth.ts';
import { verifyTeacherStudent } from '#lib/server/middleware/student-access.ts';
import { getUnassignedStudents } from '#lib/server/students.ts';
import type { Database } from '#lib/types/database.ts';
import { requiresParentalConsent } from '#lib/utils/consent.ts';
import { isBrevoConfigured } from '#lib/server/email/brevo.ts';
import {
	closePendingConsentRequest,
	newConsentLink
} from '#lib/server/parental-consent-requests.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('(protected)/dashboard/teacher/consent/+page.server');

/**
 * Student with consent information
 */
export interface StudentConsentInfo {
	id: string;
	firstname: string | null;
	lastname: string | null;
	email: string | null;
	avatar_url: string | null;
	grade: string | null;
	consent_required: boolean;
	consent_granted_at: string | null;
	consent_grace_period_ends: string | null;
	/** Réponse à la question d'âge en 2nde ('15_plus' | 'under_15' | null). */
	age_declaration: string | null;
	age_declared_at: string | null;
	parent_email: string | null;
	consent_status: 'granted' | 'pending' | 'expired' | 'grace_period' | 'not_required';
	email_count: number;
	last_email_sent_at: string | null;
}

/**
 * Class with students requiring consent
 */
export interface ClassWithConsentStudents {
	id: string;
	name: string;
	students: StudentConsentInfo[];
}

type StudentProfile = Pick<
	Database['public']['Tables']['profiles']['Row'],
	| 'id'
	| 'firstname'
	| 'lastname'
	| 'email'
	| 'avatar_url'
	| 'grade'
	| 'consent_required'
	| 'consent_granted_at'
	| 'consent_grace_period_ends'
	| 'age_declaration'
	| 'age_declared_at'
>;

const STUDENT_COLUMNS =
	'id, firstname, lastname, email, avatar_url, grade, consent_required, consent_granted_at, consent_grace_period_ends, age_declaration, age_declared_at';

/** Rubrique des élèves hors classe, comme sur la page des classes. */
const UNASSIGNED_GROUP = { id: 'hors-classe', name: 'Non assignés' };

async function loadUnassignedStudents(
	teacherId: string,
	supabase: SupabaseClient<Database>
): Promise<StudentProfile[]> {
	const ids = (await getUnassignedStudents(teacherId, supabase)).map((s) => s.id);
	if (ids.length === 0) return [];
	const { data, error: profilesError } = await supabase
		.from('profiles')
		.select(STUDENT_COLUMNS)
		.in('id', ids)
		.order('lastname');
	if (profilesError) {
		logger.error('[Consent Page] Élèves hors classe illisibles :', profilesError);
		throw error(500, 'Erreur lors du chargement des élèves');
	}
	return data;
}

export const load: PageServerLoad = async ({ locals }) => {
	// Auth guard (throws if not a teacher). Queries below are scoped by RLS.
	const { user } = await requireRole(locals, 'teacher');
	const supabase = locals.supabase;

	// Get all classes for this teacher
	const { data: classes, error: classError } = await supabase
		.from('classes')
		.select('id, name')
		.eq('is_active', true)
		.order('name');

	if (classError) {
		logger.error('[Consent Page] Error fetching classes:', classError);
		throw error(500, 'Erreur lors du chargement des classes');
	}

	// Get all students in these classes with consent info
	const classIds = classes?.map((c) => c.id) || [];

	// Fetch students with consent information
	const { data: memberships, error: memberError } = await supabase
		.from('class_members')
		.select(
			`
			class_id,
			student:profiles!class_members_student_id_fkey(${STUDENT_COLUMNS})
		`
		)
		.in('class_id', classIds);

	if (memberError) {
		logger.error('[Consent Page] Error fetching students:', memberError);
		throw error(500, 'Erreur lors du chargement des élèves');
	}

	// Élèves par groupe : leurs classes, puis la rubrique « Non assignés » (hors classe, T55),
	// sans répéter un élève déjà montré dans une classe.
	const entries: { groupId: string; student: StudentProfile }[] = [];
	for (const membership of memberships ?? []) {
		// membership.student may be an array or object depending on Supabase typing
		const student = Array.isArray(membership.student) ? membership.student[0] : membership.student;
		if (student) entries.push({ groupId: membership.class_id, student });
	}
	const listed = new Set(entries.map((e) => e.student.id));
	for (const student of await loadUnassignedStudents(user.id, supabase)) {
		if (!listed.has(student.id)) entries.push({ groupId: UNASSIGNED_GROUP.id, student });
	}

	// Fetch parental consents for these students
	const studentIds = entries.map((e) => e.student.id);

	const { data: consents, error: consentsError } = await supabase
		.from('parental_consents')
		.select('student_id, parent_email, status, email_count, last_email_sent_at')
		.in('student_id', studentIds)
		.order('created_at', { ascending: false });

	if (consentsError) {
		logger.error('Lecture impossible :', consentsError);
		throw error(500, 'Impossible de charger les données');
	}

	// Create a map of student_id to latest consent
	const consentMap = new Map<
		string,
		{
			parent_email: string | null;
			status: string;
			email_count: number;
			last_email_sent_at: string | null;
		}
	>();
	for (const consent of consents || []) {
		// Only keep the first (latest) consent per student
		if (!consentMap.has(consent.student_id)) {
			consentMap.set(consent.student_id, {
				parent_email: consent.parent_email,
				status: consent.status,
				email_count: consent.email_count,
				last_email_sent_at: consent.last_email_sent_at
			});
		}
	}

	// Build class-student structure with consent status
	const classStudentMap = new Map<string, StudentConsentInfo[]>();

	for (const { groupId: classId, student } of entries) {
		// Élèves d'un niveau soumis (règle de la base : tout sauf 1re/terminale, primaire et
		// niveau inconnu compris), ou déjà soumis en base : une dispense reste visible pour
		// pouvoir être levée.
		const needsConsent = requiresParentalConsent(student.grade) || student.consent_required;

		if (!needsConsent) continue;

		const consent = consentMap.get(student.id);
		const now = new Date();

		// Determine consent status
		let consentStatus: StudentConsentInfo['consent_status'] = 'not_required';

		if (!student.consent_required) {
			consentStatus = 'not_required';
		} else if (student.consent_granted_at) {
			consentStatus = 'granted';
		} else if (
			student.consent_grace_period_ends &&
			new Date(student.consent_grace_period_ends) > now
		) {
			consentStatus = 'grace_period';
		} else if (consent?.status === 'pending') {
			consentStatus = 'pending';
		} else if (consent?.status === 'expired') {
			consentStatus = 'expired';
		} else {
			consentStatus = 'pending';
		}

		const studentInfo: StudentConsentInfo = {
			id: student.id,
			firstname: student.firstname,
			lastname: student.lastname,
			email: student.email,
			avatar_url: student.avatar_url,
			grade: student.grade,
			consent_required: student.consent_required,
			consent_granted_at: student.consent_granted_at,
			consent_grace_period_ends: student.consent_grace_period_ends,
			age_declaration: student.age_declaration,
			age_declared_at: student.age_declared_at,
			parent_email: consent?.parent_email || null,
			consent_status: consentStatus,
			email_count: consent?.email_count || 0,
			last_email_sent_at: consent?.last_email_sent_at || null
		};

		if (!classStudentMap.has(classId)) {
			classStudentMap.set(classId, []);
		}
		classStudentMap.get(classId)!.push(studentInfo);
	}

	// Build final structure
	const classesWithStudents: ClassWithConsentStudents[] = [...(classes || []), UNASSIGNED_GROUP]
		.filter((c) => classStudentMap.has(c.id))
		.map((c) => ({
			id: c.id,
			name: c.name,
			students: classStudentMap.get(c.id) || []
		}));

	// The consent email is sent server-side via Brevo (see api/consent/send-email),
	// so availability depends on the transactional email service, not a per-teacher
	// Google/Gmail integration.
	const emailServiceReady = isBrevoConfigured();

	// Calculate stats
	const allStudents = classesWithStudents.flatMap((c) => c.students);
	const stats = {
		total: allStudents.length,
		granted: allStudents.filter((s) => s.consent_status === 'granted').length,
		pending: allStudents.filter(
			(s) => s.consent_status === 'pending' || s.consent_status === 'expired'
		).length,
		graceCount: allStudents.filter((s) => s.consent_status === 'grace_period').length
	};

	return {
		classes: classesWithStudents,
		emailServiceReady,
		stats
	};
};

// Annulation de la réponse d'âge d'un élève (C16)
const resetAgeDeclarationSchema = z.object({
	studentId: z.string().uuid()
});

/** Délai de grâce rouvert quand la réponse d'âge est annulée. */
const AGE_RESET_GRACE_DAYS = 30;

// Schema for updating parent email
const updateParentEmailSchema = z.object({
	studentId: z.string().uuid(),
	parentEmail: z.string().email('Email parent invalide').toLowerCase().trim()
});

export const actions: Actions = {
	/**
	 * Annule la réponse d'âge d'un élève : la question lui sera reposée.
	 * Client du professeur (locals.supabase) : le garde guard_profile_consent_fields
	 * laisse passer un professeur ou un administrateur, et la RLS s'applique.
	 */
	resetAgeDeclaration: async ({ request, locals }) => {
		const { user } = await requireRoles(locals, ['teacher', 'admin']);
		const supabase = locals.supabase;

		const formData = await request.formData();
		const validation = resetAgeDeclarationSchema.safeParse({
			studentId: formData.get('studentId')
		});
		if (!validation.success) {
			return fail(400, { error: 'Élève invalide' });
		}
		const { studentId } = validation.data;

		const hasAccess = await verifyTeacherStudent(user.id, studentId, supabase);
		if (!hasAccess) {
			return fail(403, { error: 'Modification réservée aux élèves du professeur' });
		}

		const graceEnds = new Date(Date.now() + AGE_RESET_GRACE_DAYS * 24 * 60 * 60 * 1000);
		const { data, error: updateError } = await supabase
			.from('profiles')
			.update({
				age_declaration: null,
				age_declared_at: null,
				consent_required: true,
				consent_grace_period_ends: graceEnds.toISOString()
			})
			.eq('id', studentId)
			// Seulement un élève de 2nde qui a répondu : sinon la question ne lui serait
			// jamais reposée (1re, terminale) ou son délai serait relancé sans raison.
			.eq('grade', AGE_QUESTION_GRADE)
			.not('age_declaration', 'is', null)
			.select('id');

		if (updateError) {
			logger.error('[Consent Page] Annulation de la réponse d’âge impossible :', updateError);
			return fail(500, { error: "Erreur lors de l'annulation de la déclaration" });
		}

		// Un refus de la RLS ne rend pas d'erreur : zéro ligne.
		// Zéro ligne aussi si l'élève n'est pas en 2nde ou n'a pas répondu.
		if (!data || data.length !== 1) {
			return fail(403, { error: "La déclaration n'a pas pu être annulée" });
		}

		return { success: true };
	},

	updateParentEmail: async ({ request, locals }) => {
		const { user } = await requireRole(locals, 'teacher');
		const supabase = locals.supabase;

		const formData = await request.formData();
		const validation = updateParentEmailSchema.safeParse({
			studentId: formData.get('studentId'),
			parentEmail: formData.get('parentEmail')
		});

		if (!validation.success) {
			return fail(400, { error: validation.error.issues[0].message });
		}

		const { studentId, parentEmail } = validation.data;

		// Verify teacher has access to this student
		const hasAccess = await verifyTeacherStudent(user.id, studentId, supabase);
		if (!hasAccess) {
			return fail(403, { error: 'Modification réservée aux élèves du professeur' });
		}

		// Check if consent record exists, create or update
		const { data: requests, error: existingError } = await supabase
			.from('parental_consents')
			.select('id, status, parent_email')
			.eq('student_id', studentId)
			.order('created_at', { ascending: false });

		// Une panne de lecture n'est pas « aucune demande » : on créerait par-dessus.
		if (existingError) {
			logger.error('Lecture impossible :', existingError);
			throw error(500, 'Impossible de vérifier l’état actuel');
		}

		// L'adresse d'une demande confirmée est celle où part le lien « Mot de passe oublié »
		// de l'enfant : la réécrire l'enverrait à une adresse que personne n'a confirmée
		// (audit de la PR 3, M1). Toutes les demandes comptent, comme pour l'envoi : l'accord
		// peut porter sur une demande qui n'est pas la dernière.
		const existing = requests.at(0);
		if (requests.some((r) => r.status === 'granted')) {
			return fail(409, {
				error: 'Le parent a déjà confirmé cette adresse : elle ne peut plus être changée.'
			});
		}

		// Client service : seul le serveur crée ou modifie une demande (T53, T54), élève hors
		// classe compris (T55). L'accès à l'élève vient d'être vérifié, et la demande a été lue
		// avec le client du prof (RLS).
		const service = createServiceRoleClient();

		// Demande en attente : son lien est peut-être déjà parti à l'ancienne adresse, et
		// l'accorderait à la nouvelle. Elle est fermée ; une nouvelle demande, à jeton neuf,
		// est créée plus bas (contre-revue de la PR 3).
		const replacesPending = existing?.status === 'pending';
		if (replacesPending && existing.parent_email === parentEmail) {
			return { success: true };
		}
		if (replacesPending && !(await closePendingConsentRequest(service, existing.id))) {
			return fail(409, { error: "L'adresse n'a pas pu être changée." });
		}

		if (existing && !replacesPending) {
			const { data: updated, error: updateError } = await service
				.from('parental_consents')
				.update({ parent_email: parentEmail })
				.eq('id', existing.id)
				.neq('status', 'granted')
				.select('id');

			if (updateError) {
				logger.error('[Consent Page] Update error:', updateError);
				return fail(500, { error: 'Erreur lors de la mise à jour' });
			}
			// Zéro ligne : demande confirmée entre-temps.
			if (!updated || updated.length !== 1) {
				return fail(409, { error: "L'adresse n'a pas pu être changée." });
			}
		} else {
			// T53 : qui crée la demande choisit l'empreinte, donc connaîtrait le lien qui
			// l'accorde.
			const { error: insertError } = await service.from('parental_consents').insert({
				student_id: studentId,
				parent_email: parentEmail,
				status: 'pending',
				email_count: 0,
				// Lien fabriqué au premier envoi (`/api/consent/send-email`), qui change l'empreinte.
				consent_token_hash: newConsentLink().hash
			});

			if (insertError) {
				logger.error('[Consent Page] Insert error:', insertError);
				return fail(500, { error: 'Erreur lors de la création' });
			}
		}

		return { success: true };
	}
};
