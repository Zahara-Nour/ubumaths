/**
 * Dashboard Main Page Server Load Function
 * ==========================================
 *
 * This is the server load function for the /dashboard route.
 * It inherits authentication and profile data from the parent layout.
 *
 * ROLE-BASED DASHBOARD PATTERN:
 * ------------------------------
 * This page doesn't enforce specific roles - instead, it passes the profile
 * to the client component (+page.svelte), which renders different dashboard
 * views based on the user's role:
 *
 * - role === 'student'  → Renders StudentDashboard.svelte
 * - role === 'teacher'  → Renders TeacherDashboard.svelte
 * - role === 'admin'    → Renders AdminDashboard.svelte
 *
 * AUTHENTICATION:
 * ---------------
 * Access control is handled by the parent layout (+layout.server.ts).
 * By the time this function runs, we're guaranteed:
 * - User is authenticated (redirected to /login if not)
 * - Profile exists in the database
 * - Profile contains a valid role
 *
 * DATA INHERITANCE:
 * -----------------
 * We use `await parent()` to get data from +layout.server.ts.
 * This is efficient because:
 * - No duplicate database queries
 * - Profile is already fetched and verified
 * - SvelteKit automatically deduplicates parent() calls
 *
 * WHY NOT ENFORCE ROLE HERE:
 * --------------------------
 * We could use `requireRole(profile, ['student', 'teacher', 'admin'])`,
 * but that's redundant since all three roles should access /dashboard.
 * Instead, we let the client component handle role-based rendering.
 *
 * For routes that SHOULD restrict by role (e.g., /dashboard/admin),
 * those would use requireRole() in their +page.server.ts.
 */

import type { PageServerLoad } from './$types';
import { getStudentWorkInbox } from '#lib/server/student-inbox.ts';
import type { StudentWorkInbox } from '#lib/types/student-inbox.ts';
import type { WeekConfig } from '#lib/utils/week-config.ts';
import {
	getNotionsProgression,
	getCompetencesProgression,
	type NotionsProgression,
	type CompetencesProgression
} from '#lib/server/progression/student-progression.ts';
import { loadStudentAgendas, type StudentAgenda } from '#lib/server/lesson-agenda.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import {
	WELCOME_PARAM,
	fetchWelcomeMessage,
	welcomeMessage
} from '#lib/server/confirmation-welcome.ts';

const logger = createServerLogger('(protected)/dashboard/+page.server');

export const load: PageServerLoad = async ({ locals, url }) => {
	// Get profile from locals (loaded in hooks.server.ts)
	// This contains the user's role which determines the dashboard view
	const { profile, supabase } = locals;

	// TypeScript safety: profile is guaranteed by (protected) layout
	if (!profile) {
		throw new Error('Profile missing - this should never happen after auth check');
	}

	// Arrivée par le lien du courriel de confirmation : message de bienvenue, une fois
	// (la page retire le paramètre de l'adresse après l'avoir montré).
	let welcome: string | null = null;
	if (url.searchParams.get(WELCOME_PARAM) === '1') {
		welcome =
			profile.role === 'student'
				? await fetchWelcomeMessage(supabase, profile.id)
				: welcomeMessage([]);
	}

	// For teachers, fetch academic periods (needed for StudentQuickActionsTable)
	let academicPeriods: Array<{
		id: string;
		name: string;
		start_date: string;
		end_date: string;
		school_year_id: string;
		period_order: number;
		type: string;
		color: string;
	}> = [];

	/** Semaine de l'école : jours travaillés et jours chômés. */
	let weekConfig: WeekConfig | null = null;

	// For students, fetch additional stats for rewards block
	let riddlesSolved = 0;

	// Resolve school_id: use profile.school_id, or for students fallback to their class's school
	let schoolId = profile.school_id;
	if (!schoolId && profile.role === 'student') {
		const { data: membership, error: membershipError } = await supabase
			.from('class_members')
			.select('classes(school_id)')
			.eq('student_id', profile.id)
			// Une adhésion ARCHIVÉE rattacherait l'élève à son ancienne école.
			// Tranché par David le 2026-09-15 : sans classe active, pas d'école —
			// on retombe sur le défaut plutôt que de prolonger la précédente.
			.eq('status', 'active')
			.limit(1)
			.maybeSingle();

		// Élément de contexte : le repli d'affichage existe déjà, mais son absence
		// ne doit pas se confondre avec une donnée réellement vide.
		if (membershipError && membershipError.code !== 'PGRST116') {
			logger.error('Contexte illisible :', membershipError);
		}
		schoolId = (membership?.classes as unknown as { school_id: string | null })?.school_id ?? null;
	}

	if ((profile.role === 'teacher' || profile.role === 'student') && schoolId) {
		// La semaine de l'école : quels jours sont travaillés. Sans elle, tout ce
		// qui raisonne sur « aujourd'hui » retombe sur un défaut codé en dur — et
		// l'ancienne école chômait le vendredi.
		const { data: school, error: schoolError } = await supabase
			.from('schools')
			.select('timetable')
			.eq('id', schoolId)
			.maybeSingle();

		if (schoolError) {
			logger.error('Configuration de semaine illisible :', schoolError);
		}

		weekConfig =
			((school?.timetable as { week_config?: WeekConfig } | null)?.week_config ?? null) || null;

		// Fetch current school year for academic periods
		const { data: schoolYearData, error: schoolYearDataError } = await supabase
			.from('school_years')
			.select('id')
			.eq('school_id', schoolId)
			.order('start_date', { ascending: false })
			.limit(1)
			.maybeSingle();

		// Élément de contexte : le repli d'affichage existe déjà, mais son absence
		// ne doit pas se confondre avec une donnée réellement vide.
		if (schoolYearDataError && schoolYearDataError.code !== 'PGRST116') {
			logger.error('Contexte illisible :', schoolYearDataError);
		}

		if (schoolYearData) {
			const { data: periods, error: periodsError } = await supabase
				.from('academic_periods')
				.select('id, name, start_date, end_date, school_year_id, period_order, type, color')
				.eq('school_year_id', schoolYearData.id)
				.order('start_date', { ascending: false });

			// Enrichissement d'affichage : son absence ne ferme pas l'écran, mais elle
			// laisse une trace.
			if (periodsError) {
				logger.error('Enrichissement illisible :', periodsError);
			}

			academicPeriods = (periods || []) as typeof academicPeriods;
		}
	}

	/**
	 * Résumé de progression pour la tuile « Ma progression » (élèves seulement).
	 *
	 * ⚠️ Les chiffres viennent de `#lib/server/progression`, la MÊME source que
	 * la page `/dashboard/student/progression`. Ne pas ré-agréger ici : c'est
	 * exactement ce qui a produit une tuile bloquée à zéro pendant que la page
	 * affichait le vrai décompte.
	 */
	let progression: {
		notions: NotionsProgression;
		competences: CompetencesProgression;
	} | null = null;

	if (profile.role === 'student') {
		// Execute queries in parallel for better performance
		const [riddleCount, inbox, notionsProgression, competencesProgression, agendas] =
			await Promise.all([
				// Get count of successfully solved riddles
				supabase
					.from('riddle_attempts')
					.select('*', { count: 'exact', head: true })
					.eq('student_id', profile.id)
					.eq('is_correct', true),
				// Fetch unified work inbox (aggregates all 4 assignment sources)
				getStudentWorkInbox(supabase, profile.id),
				// Tuile « Ma progression » — même source que la page dédiée.
				//
				// ⚠️ Repli explicite : ces deux fonctions LÈVENT en cas d'erreur, ce qui
				// est le bon comportement sur la page dédiée (l'élève y vient pour ça).
				// Ici, non : le tableau de bord porte aussi l'inbox, les exercices et les
				// récompenses. Une VIEW renommée ou un timeout ne doit pas priver les 81
				// élèves de leur page d'accueil pour une tuile de résumé.
				getNotionsProgression(supabase, profile.id, profile.grade).catch((err) => {
					logger.error('[dashboard] progression notions indisponible :', err);
					return null;
				}),
				getCompetencesProgression(supabase, profile.id).catch((err) => {
					logger.error('[dashboard] progression compétences indisponible :', err);
					return null;
				}),
				// Cours particuliers. Classes illisibles : pas de carte (l'élève du lycée n'en a pas).
				loadStudentAgendas(supabase, profile.id).catch((err) => {
					logger.error('[dashboard] prochains cours illisibles :', err);
					return [] as StudentAgenda[];
				})
			]);

		// Sans les DEUX axes, pas de tuile — plutôt qu'une tuile à moitié vraie.
		progression =
			notionsProgression && competencesProgression
				? { notions: notionsProgression, competences: competencesProgression }
				: null;

		// Une lecture en échec compte 0 : la tuile « Énigmes » dit alors « Découvre les
		// énigmes », jamais un faux total
		if (riddleCount.error)
			logger.error('Lecture des énigmes résolues impossible :', riddleCount.error);
		riddlesSolved = riddleCount.count || 0;

		// Return profile to the client component
		// +page.svelte will use profile.role to render the correct dashboard
		return {
			profile,
			riddlesSolved,
			academicPeriods,
			weekConfig,
			inbox,
			agendas,
			progression,
			welcome
		};
	}

	// Return profile to the client component (for non-student roles)
	// +page.svelte will use profile.role to render the correct dashboard
	return {
		profile,
		riddlesSolved,
		academicPeriods,
		weekConfig,
		inbox: null as StudentWorkInbox | null,
		agendas: [] as StudentAgenda[],
		// Les autres rôles n'ont pas de progression d'élève : la tuile ne les concerne pas.
		progression,
		welcome
	};
};
