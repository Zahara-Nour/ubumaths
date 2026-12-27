/**
 * Account Data Export API Endpoint
 * =================================
 *
 * GDPR Article 20 compliant data portability.
 *
 * GET /api/account/export
 *
 * Security:
 * - Requires authentication
 * - Rate limited: un export réussi par heure et par personne, cinq essais au plus
 * - Does NOT export sensitive tokens (Google OAuth)
 *
 * Returns:
 * - JSON object containing all user's personal data
 * - Structured by category for clarity
 * - Includes metadata (export date, data categories)
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireAuth } from '#lib/server/middleware/auth.ts';
import { rateLimit, releaseRateLimit } from '#lib/server/middleware/rateLimit.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import {
	EXPORT_SIGNED_URL_TTL,
	signBugReportScreenshots
} from '#lib/server/bug-report-screenshots.ts';
import type { Json } from '#lib/types/database.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/account/export');

/** Plafond `max_rows` de PostgREST (supabase/config.toml) : taille d'une page. */
const PAGE_SIZE = 1000;

/** Colonnes des Bêtes exportées (La Descente de la Vistule). */
const BEAST_COLUMNS =
	'beast_key, kind, province, point_id, max_hp, hp, appeared_at, leaves_at, defeated_at, rewarded_gidouilles';

/** Colonnes des signalements exportées : pas `resolved_by`, l'identité de l'admin qui a répondu. */
const BUG_REPORT_COLUMNS =
	'id, category, severity, title, description, page_url, user_agent, viewport_size, session_context, screenshot_path, auto_generated, status, resolution_notes, resolved_at, created_at, updated_at';

/**
 * Contexte d'un signalement sans la copie du journal d'erreurs que portent les plus anciens :
 * ce journal est réservé à l'admin (décision du 2026-10-13).
 */
function withoutErrorLog(context: Json | null): Json | null {
	if (!context || typeof context !== 'object' || Array.isArray(context)) return context;
	const { recentErrors: _errors, slowRequests: _requests, ...rest } = context;
	return rest;
}

type ReadResult<Data> = PromiseLike<{ data: Data; error: { message: string } | null }>;

/**
 * Toutes les lignes d'une lecture, page par page : le plafond de 1 000 lignes de PostgREST
 * tronquerait l'export en silence, quelle que soit la `limit` demandée (écart T61).
 * `fetchPage` doit trier sur une clé unique, sinon une ligne peut manquer ou se répéter.
 * Les listes imbriquées (`test_answers`, `tutor_messages`) restent sous ce plafond PAR parent :
 * 1 000 réponses par session, 1 000 messages par conversation avec le tuteur.
 *
 * Lève sur une lecture en panne : un export RGPD qui annoncerait « aucune donnée » serait
 * faux. La route rend alors 500 et la personne peut réessayer.
 */
async function readAllPages<Row>(
	table: string,
	fetchPage: (from: number, to: number) => ReadResult<Row[] | null>
): Promise<Row[]> {
	const rows: Row[] = [];
	for (let from = 0; ; from += PAGE_SIZE) {
		const { data, error: readError } = await fetchPage(from, from + PAGE_SIZE - 1);
		if (readError) throw new Error(`${table} illisible : ${readError.message}`);
		const page = data ?? [];
		rows.push(...page);
		if (page.length < PAGE_SIZE) return rows;
	}
}

/** Lecture d'une ligne au plus (`maybeSingle`) : lève sur une panne, `null` si elle n'existe pas. */
async function readOne<Row>(table: string, query: ReadResult<Row>): Promise<Row> {
	const { data, error: readError } = await query;
	if (readError) throw new Error(`${table} illisible : ${readError.message}`);
	return data;
}

/**
 * Un export réussi par heure ; un export en échec ne compte pas (écart L256), dans la limite
 * de cinq essais : l'export lit une trentaine de tables.
 */
const RATE_LIMIT_MAX = 1;
const RATE_LIMIT_MAX_ATTEMPTS = 5;
const RATE_LIMIT_WINDOW_MS = 60 * 60 * 1000; // 1 hour

export const GET: RequestHandler = async ({ locals }) => {
	// Step 1: Authenticate user
	const { user } = await requireAuth(locals);
	const userId = user.id;
	const supabase = locals.supabase;

	logger.info('Data export requested', { userId });

	// Step 2: Rate limiting. Le quota est pris AVANT la lecture (deux demandes simultanées ne
	// passent pas) et rendu dans le `catch` si l'export échoue.
	const quotaKey = `account_export:${userId}`;
	await rateLimit(quotaKey, RATE_LIMIT_MAX, RATE_LIMIT_WINDOW_MS);

	try {
		await rateLimit(
			`account_export_attempts:${userId}`,
			RATE_LIMIT_MAX_ATTEMPTS,
			RATE_LIMIT_WINDOW_MS
		);

		// Step 3: Fetch all user data in parallel
		const [
			profile,
			skillState,
			competenceLevel,
			skillAttempts,
			observableState,
			completions,
			mastery,
			flashcardDecks,
			messages,
			privateMessages,
			friendships,
			notifications,
			gamePlayer,
			rewardEvents,
			classMemberships,
			testSessions,
			givenSeries,
			seriesRuns,
			tutorConversations,
			mathoux,
			mathouDecorations,
			avatars,
			comptesDuJour,
			epuresDuJour,
			peagesDuJour,
			beasts,
			combatMoves,
			buddy,
			bugReportRows,
			lastVisit,
			ownEmail
		] = await Promise.all([
			// Profile data
			readOne('profiles', supabase.from('profiles').select('*').eq('id', userId).maybeSingle()),

			// Évaluation — contenus disciplinaires : état acquis par point de programme
			readAllPages('student_point_state', (from, to) =>
				supabase
					.from('student_point_state')
					.select(
						'point_id, is_acquired, total_successes, distinct_template_successes, success_days, needs_remediation, last_success_at, last_attempt_at'
					)
					.eq('student_id', userId)
					.order('point_id')
					.range(from, to)
			),

			// Évaluation — référentiel de COMPÉTENCES (famille B) : niveau par compétence transversale
			readAllPages('student_competence_level', (from, to) =>
				supabase
					.from('student_competence_level')
					.select(
						'math_competence_id, niveau, validated_observables, missing_for_next, task_count, last_recalc_at'
					)
					.eq('student_id', userId)
					.order('math_competence_id')
					.range(from, to)
			),

			// Évaluation — traces (couche brute commune aux deux référentiels), avec lieu,
			// durées, graine, réponse tapée et verdict par case (ADR 0038, N15)
			readAllPages('skill_attempts', (from, to) =>
				supabase
					.from('skill_attempts')
					.select(
						'observable_id, success, with_help, phase_blocage, grade, template_id, task_id, source, created_at, place, response_ms, allotted_ms, end_reason, seed, answer_parts, part_verdicts, answered_as_choice'
					)
					.eq('student_id', userId)
					.order('created_at')
					.order('id')
					.range(from, to)
			),

			// Évaluation — indicateurs observables par point du programme
			readAllPages('student_observable_state', (from, to) =>
				supabase
					.from('student_observable_state')
					.select('observable_id, count_plus, count_minus, is_acquis, last_attempt_at')
					.eq('student_id', userId)
					.order('observable_id')
					.range(from, to)
			),

			// Activité — exercices complétés (≠ évaluation référentielle)
			readAllPages('exercise_completions', (from, to) =>
				supabase
					.from('exercise_completions')
					.select(
						'exercise_id, assignment_id, completed_at, last_viewed_at, view_count, created_at'
					)
					.eq('student_id', userId)
					.order('created_at')
					.order('id')
					.range(from, to)
			),

			// Activité — statut de maîtrise par exercice
			readAllPages('student_exercise_mastery', (from, to) =>
				supabase
					.from('student_exercise_mastery')
					.select('exercise_id, status, updated_at')
					.eq('student_id', userId)
					.order('exercise_id')
					.range(from, to)
			),

			// Activité — decks de révision possédés par l'élève (srs_cards n'a pas de propriétaire)
			readAllPages('srs_decks', (from, to) =>
				supabase
					.from('srs_decks')
					.select('id, name, description, deck_type, created_at, updated_at')
					.eq('owner_id', userId)
					.order('id')
					.range(from, to)
			),

			// Messages de chat écrits par la personne (écart T44), lus au client service et filtrés
			// sur l'identité de la SESSION : la RLS cache ceux d'une conversation quittée et ceux
			// qui sont supprimés, encore en base (`deleted_at` le dit ; pas qui a supprimé)
			readAllPages('messages', (from, to) =>
				createServiceRoleClient()
					.from('messages')
					.select('id, conversation_id, content, plain_text, created_at, deleted_at')
					.eq('sender_id', userId)
					.order('created_at')
					.order('id')
					.range(from, to)
			),

			// Messages privés envoyés, ceux que la personne a retirés de ses envoyés compris
			// (`deleted_by_sender` le dit)
			readAllPages('private_messages', (from, to) =>
				supabase
					.from('private_messages')
					.select('id, subject, content, plain_text, sent_at, deleted_by_sender')
					.eq('sender_id', userId)
					.order('sent_at')
					.order('id')
					.range(from, to)
			),

			// Friendships (both directions)
			readAllPages('friendships', (from, to) =>
				supabase
					.from('friendships')
					.select('requester_id, addressee_id, status, friendship_type, created_at')
					.or(`requester_id.eq.${userId},addressee_id.eq.${userId}`)
					.order('id')
					.range(from, to)
			),

			// Notifications targeted at this user (model uses target_user_ids[], not user_id)
			readAllPages('notifications', (from, to) =>
				supabase
					.from('notifications')
					.select('id, type, title, message, priority, created_at')
					.contains('target_user_ids', [userId])
					.order('created_at')
					.order('id')
					.range(from, to)
			),

			// Game player data
			readOne(
				'game_players',
				supabase
					.from('game_players')
					.select('level, xp, prestige, total_combats, combats_won, combats_lost, last_played_at')
					.eq('user_id', userId)
					.maybeSingle()
			),

			// Reward events (unified audit trail: gidouilles, bonus, vip cards, achievements)
			readAllPages('reward_events', (from, to) =>
				supabase
					.from('reward_events')
					.select('reward_type, event_type, amount, item_name, description, created_at')
					.eq('student_id', userId)
					.order('created_at')
					.order('id')
					.range(from, to)
			),

			// Class memberships
			readAllPages('class_members', (from, to) =>
				supabase
					.from('class_members')
					.select('class_id, status, joined_at')
					.eq('student_id', userId)
					.order('class_id')
					.range(from, to)
			),

			// Activité — sessions automaths et détail des réponses (décision du 2026-09-28)
			readAllPages('test_sessions', (from, to) =>
				supabase
					.from('test_sessions')
					.select(
						'id, mode, items, score, grade, points_earned, total_questions, time_spent, completed_at, evaluation_id, created_at, test_answers(template_id, question_instance, user_answer, is_correct, points, status, time_spent, attempts, created_at)'
					)
					.eq('user_id', userId)
					.order('created_at')
					.order('id')
					.range(from, to)
			),

			// Activité — séries données par le prof, et leurs passages terminés (donner-serie)
			readAllPages('series_assignments', (from, to) =>
				supabase
					.from('series_assignments')
					.select('id, series_id, due_date, note, created_at')
					.eq('student_id', userId)
					.order('created_at')
					.order('id')
					.range(from, to)
			),
			readAllPages('series_assignment_runs', (from, to) =>
				supabase
					.from('series_assignment_runs')
					.select(
						'assignment_id, total_questions, correct_answers, missed_template_ids, created_at'
					)
					.eq('student_id', userId)
					.order('created_at')
					.order('id')
					.range(from, to)
			),

			// Tuteur IA : conversations et messages (C12, décision de David du 2026-10-11)
			readAllPages('tutor_conversations', (from, to) =>
				supabase
					.from('tutor_conversations')
					.select(
						// Inférences sur l'élève comprises (niveau d'aide, triche détectée, effort) : le
						// droit d'accès (art. 15) les couvre. Pas `exercise_correction` : contenu du prof,
						// que l'élève ne lit pas avant sa libération.
						'id, exercise_topic, exercise_statement, started_at, ended_at, message_count, max_help_level_reached, effort_score, topics_covered, created_at, tutor_messages(role, content, help_method_used, help_level, cheat_detected, created_at)'
					)
					.eq('student_id', userId)
					.order('created_at')
					.order('id')
					.range(from, to)
			),

			// Jeux — mémoire des Mathoux (Chatterie) : meilleur stade, étoiles, sieste et
			// décorations portées (panse, cou, yeux, tête) par notion
			readAllPages('student_mathoux', (from, to) =>
				supabase
					.from('student_mathoux')
					.select(
						'notion_id, best_stage, starred_grades, asleep, decoration, collar, glasses, hat, first_seen_at, updated_at'
					)
					.eq('student_id', userId)
					.order('notion_id')
					.range(from, to)
			),

			// Jeux — décorations achetées dans la Chatterie (panse, colliers, lunettes,
			// chapeaux : vingt au plus)
			readAllPages('student_mathou_decorations', (from, to) =>
				supabase
					.from('student_mathou_decorations')
					.select('decoration, price_paid, purchased_at')
					.eq('student_id', userId)
					.order('decoration')
					.range(from, to)
			),

			// Jeux — avatars achetés dans la boutique d'avatars (lisibles par l'élève seul)
			readAllPages('student_avatars', (from, to) =>
				supabase
					.from('student_avatars')
					.select('avatar_key, price_paid, purchased_at')
					.eq('student_id', userId)
					.order('avatar_key')
					.range(from, to)
			),

			// Jeux — Les Comptes de Mère Ubu : Comptes du jour réussis (lisibles par l'élève
			// seul ; un par jour au plus)
			readAllPages('comptes_daily_wins', (from, to) =>
				supabase
					.from('comptes_daily_wins')
					.select('played_on, created_at')
					.eq('student_id', userId)
					.order('played_on')
					.range(from, to)
			),

			// Jeux — Les Épures d'Achras : épures du jour gagnées (lisibles par l'élève seul)
			readAllPages('epures_daily_wins', (from, to) =>
				supabase
					.from('epures_daily_wins')
					.select('played_on, created_at')
					.eq('student_id', userId)
					.order('played_on')
					.range(from, to)
			),

			// Jeux — Les Péages d'Empoche-les-Bains : jours réussis (lisibles par l'élève seul)
			readAllPages('peages_daily_wins', (from, to) =>
				supabase
					.from('peages_daily_wins')
					.select('played_on, created_at')
					.eq('student_id', userId)
					.order('played_on')
					.range(from, to)
			),

			// Jeux — La Descente de la Vistule : Bêtes de l'élève (vivantes, reparties,
			// vaincues : le carnet), lisibles par lui seul
			readAllPages('student_beasts', (from, to) =>
				supabase
					.from('student_beasts')
					.select(BEAST_COLUMNS)
					.eq('student_id', userId)
					.order('appeared_at')
					.order('id')
					.range(from, to)
			),

			// Jeux — La Descente : coups et sorts gagnés, lus par pages eux aussi
			readAllPages('student_combat_moves', (from, to) =>
				supabase
					.from('student_combat_moves')
					.select('move_key, notion_id, earned_at, announced_at')
					.eq('student_id', userId)
					.order('move_key')
					.range(from, to)
			),

			// Jeux — le Palotin de l'élève (une ligne par élève ; décision de David, 2026-10-18)
			readOne(
				'student_buddies',
				supabase
					.from('student_buddies')
					.select(
						'palotin_type, level, xp, xp_earned_today, last_xp_date, current_streak, longest_streak, last_activity_date, constance_days_this_week, constance_week_start, themes_explored, equipped_skin_id, change_count, chosen_at, choice_reminder_dismissed_at, created_at, updated_at'
					)
					.eq('student_id', userId)
					.maybeSingle()
			),

			// Signalements « Un souci ? » (écart T58), que l'élève relit déjà dans « Mes signalements »
			readAllPages('bug_reports', (from, to) =>
				supabase
					.from('bug_reports')
					.select(BUG_REPORT_COLUMNS)
					.eq('user_id', userId)
					.order('created_at')
					.order('id')
					.range(from, to)
			),

			// Jeux — jour du dernier passage et retour à fêter (Palotin triste au retour,
			// 2026-10-21). Lisibles par le serveur seul (aucune policy) : lus au client
			// service, filtrés sur l'identité de la SESSION.
			readOne(
				'student_last_visits',
				createServiceRoleClient()
					.from('student_last_visits')
					.select('last_visit_date, welcome_back_on, week_celebrated_on')
					.eq('student_id', userId)
					.maybeSingle()
			),

			// Adresse personnelle d'un compte à identifiant (chantier `parcours-inscription`)
			readOne(
				'student_emails',
				supabase
					.from('student_emails')
					.select('email, confirmed_at, pending_email')
					.eq('student_id', userId)
					.maybeSingle()
			)
		]);

		// Image d'un signalement : lien d'un jour, signé avec les droits de l'élève. Image
		// illisible : lien nul, `screenshot_path` dit qu'elle existe
		const bugReports = await signBugReportScreenshots(
			supabase,
			bugReportRows.map((report) => ({
				...report,
				session_context: withoutErrorLog(report.session_context),
				screenshot_url: null
			})),
			EXPORT_SIGNED_URL_TTL
		);

		// Step 4: Build export object
		if (!profile) {
			throw error(404, 'Profil non trouvé');
		}

		// Remove sensitive fields from profile
		const sanitizedProfile = {
			id: profile.id,
			email: profile.email,
			adresse_personnelle: ownEmail,
			firstname: profile.firstname,
			lastname: profile.lastname,
			avatar_url: profile.avatar_url,
			// Boutique d'avatars : avatar porté (clé du catalogue) et photo Google gardée
			worn_avatar: profile.worn_avatar,
			google_avatar_url: profile.google_avatar_url,
			role: profile.role,
			grade: profile.grade,
			gidouilles: profile.gidouilles,
			bonus: profile.bonus,
			vip_cards: profile.vip_cards,
			// Consentement parental et déclaration d'âge (C12, 2026-10-11)
			consent_required: profile.consent_required,
			consent_granted_at: profile.consent_granted_at,
			consent_grace_period_ends: profile.consent_grace_period_ends,
			age_declaration: profile.age_declaration,
			age_declared_at: profile.age_declared_at,
			created_at: profile.created_at,
			updated_at: profile.updated_at
		};

		// Titre des séries données : `series` est fermée à l'élève, la fonction ne rend que les siennes
		const { data: seriesTitles, error: titlesError } = await supabase.rpc(
			'get_my_series_assignments'
		);
		if (titlesError) throw new Error(`titres des séries illisibles : ${titlesError.message}`);
		const givenTitles = new Map((seriesTitles ?? []).map((row) => [row.id, row.title]));

		const exportData = {
			// Metadata
			_metadata: {
				exported_at: new Date().toISOString(),
				user_id: userId,
				format_version: '1.4',
				gdpr_article: 'Article 20 - Droit à la portabilité',
				categories: [
					'profile',
					'evaluation',
					'activite',
					'communications',
					'social',
					'gaming',
					'rewards',
					'classes',
					'tuteur',
					'signalements'
				]
			},

			// Profile
			profile: sanitizedProfile,

			// Évaluation : points du programme (`connaissances`) + compétences mathématiques
			evaluation: {
				connaissances: skillState,
				competences: competenceLevel,
				tentatives: skillAttempts,
				observables: observableState
			},

			// Activité sur les exercices (distincte de l'évaluation référentielle)
			activite: {
				completions: completions,
				mastery: mastery,
				flashcard_decks: flashcardDecks,
				automaths_sessions: testSessions,
				series_donnees: givenSeries.map((given) => ({
					...given,
					title: givenTitles.get(given.id) ?? null
				})),
				series_passages: seriesRuns
			},

			// Communications
			communications: {
				messages_sent: messages,
				private_messages_sent: privateMessages,
				notifications: notifications
			},

			// Social
			social: {
				friendships: friendships
			},

			// Gaming
			gaming: {
				player_stats: gamePlayer,
				mathoux: mathoux,
				mathou_decorations: mathouDecorations,
				avatars: avatars,
				comptes_du_jour: comptesDuJour,
				epures_du_jour: epuresDuJour,
				peages_du_jour: peagesDuJour,
				descente: {
					beasts: beasts,
					combat_moves: combatMoves
				},
				palotin: buddy,
				dernier_passage: lastVisit?.last_visit_date ?? null,
				retour_a_feter: lastVisit?.welcome_back_on ?? null,
				semaine_fetee: lastVisit?.week_celebrated_on ?? null
			},

			// Rewards & Economy
			rewards: {
				events: rewardEvents
			},

			// Tuteur IA
			tuteur: {
				conversations: tutorConversations
			},

			// Signalements « Un souci ? »
			signalements: {
				envoyes: bugReports
			},

			// Classes
			classes: {
				memberships: classMemberships
			}
		};

		// Step 5: Log successful export
		logger.info('Data export completed', {
			userId,
			categories: exportData._metadata.categories.length,
			completions_count: exportData.activite.completions.length,
			messages_count: exportData.communications.messages_sent.length
		});

		// Return with appropriate headers for download
		return Response.json(exportData, {
			headers: {
				'Content-Disposition': `attachment; filename="chiphre-export-${userId.slice(0, 8)}-${new Date().toISOString().split('T')[0]}.json"`,
				'Cache-Control': 'no-store, no-cache, must-revalidate'
			}
		});
	} catch (err) {
		await releaseRateLimit(quotaKey);

		// Re-throw SvelteKit errors
		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}

		logger.error('Data export failed', { userId, error: err });
		throw error(500, "Erreur lors de l'export des données");
	}
};
