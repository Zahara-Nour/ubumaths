/**
 * Service Role Supabase Client
 *
 * Creates a Supabase client with service role key that bypasses RLS.
 * Use ONLY for server-side operations that require elevated permissions:
 * - Job logging (background_job_runs table)
 * - System operations (cron jobs, background tasks)
 * - Administrative operations
 *
 * SECURITY:
 * - NEVER expose service role client to client-side code
 * - NEVER use for user-initiated operations (use locals.supabase instead)
 * - Service role bypasses ALL RLS policies
 * - Only use when RLS bypass is explicitly required
 */

import { createClient } from '@supabase/supabase-js';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import { dev } from '$app/env';

const logger = createServerLogger('server/serviceRoleClient');

/**
 * Allowed paths for service role client usage.
 * Add new paths here when legitimate use cases are identified.
 */
const ALLOWED_SERVICE_ROLE_PATHS = [
	// Cron jobs
	'/api/cron/',
	'/riddles/auto-select',
	// Server utilities that need RLS bypass
	'rateLimiter.ts',
	'errorMonitoring.ts',
	// Mesures de performance : table écrite par le serveur seul, sans compte
	'lib/server/web-vitals/reception.ts',
	// Relevé des mesures : lecture pour le calcul du p75, derrière un jeton dédié
	'lib/server/web-vitals/releve.ts',
	// Notifications système : la base les refuse aux comptes connectés
	'lib/server/notifications.ts',
	'serviceRoleClient.ts',
	// SRS operations
	'srs/',
	// Mémoire de révision (Q171) : la base refuse l'écriture de srs_card_stats aux
	// comptes connectés ; userId de la session, lecture restée au client de l'élève
	'lib/server/srs/fsrs-actions.ts',
	// Test files
	'.test.ts',
	// Profil créé à la connexion Google : valeurs imposées par le serveur
	'/auth/callback',
	// Inscription par code de classe : résolution du code par une RPC réservée à
	// service_role, derrière les limites de débit (pas d'énumération des codes)
	'/auth/register/+page.server',
	// Lien d'inscription d'une classe : même RPC, puis nom de la classe et de l'école
	// d'une classe aux inscriptions ouvertes, derrière le plafond par réseau (fermé en panne)
	'lib/server/class-signup-link.ts',
	// Invitation de cours particulier : lecture par le lien (RPC réservée à service_role,
	// jeton vérifié en base) et création du compte de l'enfant, après la forme du jeton,
	// le formulaire et la limite de débit
	'/auth/register/invitation/[token]/+page.server',
	// Connexion et mot de passe oublié : adresse personnelle confirmée d'un compte à identifiant
	// → adresse du compte (RPC réservée à service_role ; réponse jamais rendue au visiteur)
	'lib/server/student-email.ts',
	'/auth/reset-password/+page.server',
	'/auth/reset-password/parent/+page.server',
	// Adresse de l'élève : table écrite par le serveur seul, APRÈS la forme du jeton et la
	// limite de débit (clic du courriel) ou la garde prof/admin (fiche de l'élève)
	'/auth/confirm-email/[token]/+page.server',
	'/api/admin/users/[id]/email',
	// Lien du cours (ADR 0025) : chemin de stockage d'un document rendu par une RPC
	// réservée à service_role, jeton vérifié en base, puis URL signée de 60 s
	'/cours/[token]/document/[id]/+server',
	// Fichier d'un document de chapitre (ADR 0029) : servi APRÈS la lecture de sa ligne
	// avec le client de l'utilisateur (RLS : chapitre visible, document publié) ; le
	// fichier d'un élément de modèle vit sous `templates/…`, sans règle de stockage élève
	'/api/documents/[id]/+server',
	// Notes de cours : dossier Drive de la classe (aucun droit à l'élève), lu APRÈS la
	// vérification de l'inscription active avec les droits de la personne
	'lib/server/class-notes/',
	// Suppression d'un modèle (ADR 0029) : ses fichiers `templates/<id>/` après la
	// suppression VÉRIFIÉE de sa ligne, quand la règle de stockage ne s'applique plus
	'lib/server/chapter-templates.ts',
	// Consentement parental : IP et navigateur relevés par le serveur, pas par le client
	'/consent/',
	// Carnet de liaison (ADR 0040) : fonctions à lien réservées à service_role, appelées
	// APRÈS la forme du jeton et la limite de débit des routes ; aucune policy `anon`
	'lib/server/carnet/',
	// Agenda du professeur : cours lus par le lien d'abonnement (RPC réservée à service_role,
	// jeton vérifié en base), APRÈS la forme du jeton et la limite de débit de la route
	'lib/server/lesson-calendar.ts',
	// Agendas personnels du professeur : le lien iCloud n'est lisible par aucun compte (D9) ;
	// `teacherId` vient de la session, APRÈS `requireRoles`
	'lib/server/busy-calendars.ts',
	// Style d'une fiche (lot 4b, D11) : l'élève destinataire reçoit la mise en page
	// du style de l'auteur ; il n'a aucun droit sur les tables des styles
	'lib/server/worksheets/worksheet-styles.ts',
	// Contenu des lignes d'une fiche (énoncé et correction), pour des lignes déjà obtenues avec
	// les droits de la personne ; la correction ne sort qu'une fois libérée
	'lib/server/worksheets/line-contents.ts',
	// La Descente de la Vistule : le serveur seul écrit les Bêtes (aucun droit INSERT à
	// l'élève) ; identifiant de la session vérifié par `assertSessionStudent`
	'lib/server/descente/spawn.ts',
	// Combat : PV de la Bête, victoire (`record_beast_victory`) et trace au lieu `descente`
	// (refusé à l'élève) ; même garde `assertSessionStudent`
	'lib/server/descente/combat.ts',
	// Question d'âge en 2nde : la base refuse à l'élève l'écriture de sa réponse
	'/api/student/age-declaration',
	// Exercices Blocs : solution et cas cachés (auteur seul en base) lus pour vérifier ou pour
	// les cas visibles, APRÈS la lecture de l'exercice sous la RLS de la personne ; un cas
	// caché ne sort jamais (`configurationPublique`, `verifierExercice`)
	'/api/blockly-exercises/[id]/+server',
	'/api/blockly-exercises/[id]/verifier/+server',
	// GDPR account deletion (requires auth.admin.deleteUser)
	'/api/account/delete',
	// Suppression d'un élève par l'admin : même déroulé, APRÈS `requireAdmin`, le rôle
	// élève de la cible et le nom retapé vérifiés par la route
	'/api/admin/users/[id]/delete',
	// Export RGPD : jour du dernier passage (table sans policy) et messages de chat de la personne
	// (conversations quittées, messages supprimés), filtrés sur l'identité de la session
	'/api/account/export',
	// Pièces jointes de la messagerie : bucket privé sans policy de storage ; l'accès est
	// vérifié avec la RLS de l'utilisateur avant de signer (message-attachments.ts)
	'/api/messages/[id]/attachments/+server',
	'/api/messages/attachments/[attachmentId]/+server',
	// Nature d'un modèle (carte de cours, statut) lue même en brouillon — lecture seule ;
	// trace au lieu `descente` écrite par le serveur pour l'élève de la session
	'lib/server/skill-attempts/record-attempt.ts',
	// Fin de série : nature « carte » lue même en brouillon (pas d'XP pour une carte)
	'/api/tests/save',
	// Série donnée : un passage terminé est écrit par le serveur seul, pour l'élève de la session
	'/api/series/dons/[donId]/passages',
	// Évaluation notée (ADR 0015) : séance, graines, réponses et note écrites par le serveur
	'/api/evaluations/',
	// Grand Prix (ADR 0052) : tables écrites par le serveur seul, fonctions
	// `grand_prix_*` réservées à service_role, après vérification de l'utilisateur
	'lib/server/grand-prix/',
	// Bataille contre le Czar (ADR 0056) : même règle que le Grand Prix, fonctions `czar_*`
	'lib/server/czar/',
	'evaluation-attempts.ts',
	// « Un souci ? » : modèle d'une question de contrôle, de Grand Prix ou de Czar, retrouvé quand
	// l'admin lit un signalement ; lecture seule, APRÈS `requireAdmin`, si l'auteur y était
	'lib/server/bug-report-work.ts',
	// Marché : auto-acceptation vérifiée en base (serveur seul) et resoumission d'une
	// proposition, que la RLS ne permet plus au proposant que de retirer (Q147)
	'lib/server/marketplace/auto-accept.ts',
	'/api/marketplace/listings/[id]/proposals/',
	// Modération : soft-delete d'un message, droits vérifiés par la route (la RLS du prof
	// refusait l'écriture ou ne touchait aucune ligne, 2026-10-10)
	'/api/moderation/messages/[id]/+server',
	// Invitations de cours particulier : la table n'est écrite que par le serveur, APRÈS
	// la garde `requireAdmin` de la page (aucune écriture ouverte aux comptes connectés)
	'/dashboard/admin/cours-particuliers/+page.server',
	// Sauvegarde des exercices : privés du prof compris, que la RLS cache à l'admin ; APRÈS
	// la garde `requireAdmin` (L238)
	'lib/server/admin/backup-access.ts',
	// Élévation admin : e-mail du compte admin, invisible au prof par la RLS (B5)
	'/api/admin/elevate/+server',
	// Énigmes : la justesse d'une tentative est calculée par le serveur, jamais par l'élève
	'/api/riddles/[id]/submit/+server',
	// Énigmes : type de saisie et choix d'un QCM, rangés avec la réponse attendue dans
	// `riddle_solutions` que l'élève ne lit pas ; lus seulement pour les énigmes que sa
	// RLS lui a déjà rendues, et jamais envoyés avec la valeur ni la correction
	'/dashboard/student/riddles/+page.server',
	'/dashboard/student/riddles/[id]/+page.server',
	// Marché : verrous des cartes d'une proposition et compteur de l'annonce
	'lib/server/marketplace/proposal-locks.ts',
	'lib/server/marketplace/acceptance.ts',
	// Marché : auteurs en lecture seule, masqués (A2 ; la fonction n'est pas exposée)
	'lib/server/marketplace/hidden-creators.ts',
	// Nom du partenaire d'un échange, lu à l'affichage : seulement pour les lignes
	// d'historique que la RLS a déjà rendues à la personne
	'lib/server/trade-partner-names.ts',
	'/api/marketplace/proposals/[id]/',
	// Game milestone awards (student_achievements RLS only allows service_role inserts)
	'/api/games/2048/scores',
	'/api/games/mathemo/scores',
	// Comptes de Mère Ubu : Comptes du jour et récompense, après rejugement de la grille
	'/api/games/comptes',
	// Épures d'Achras : trace en récréation et récompense, après rejugement de la construction
	'/api/games/epures',
	// Péages d'Empoche-les-Bains : jours réussis, trace et récompense, après rejugement du chemin
	'/api/games/peages',
	// Cartes VIP (Q131-Q137) : attribution, défausse, restitution, verrous et
	// traduction d'instances réservés au serveur, appelés APRÈS les contrôles
	// des routes (exchange, choose, marché)
	'lib/server/vip-card-grants.ts',
	'marketplace/helpers.ts',
	// Récompenses (lot 3, Q141) : XP du compagnon et succès réservés au serveur,
	// appelés APRÈS le contrôle d'identité de la route
	'lib/server/buddy-queries.ts',
	// Semaines actives du Palotin (chantier `regularite`, B2) : élève de la session
	// seulement ; `student_last_visits` sans policy, traces et classes filtrées par
	// `student_id`, rien d'autre que le nom du moment ne sort
	'lib/server/buddy-weeks.ts',
	'lib/server/achievements/service.ts',
	// Mémoire des Mathoux (Chatterie) : `authenticated` n'a que SELECT sur
	// `student_mathoux` ; écrite par le serveur pour l'élève de la session, après le calcul
	'lib/server/mathoux/collection.ts',
	// Décorations (panse et colliers) : achat et pose réservés à `service_role`, pour l’élève de la
	// session ; consentement vérifié avant l'achat
	'/api/student/mathoux/decorations/',
	// Boutique d'avatars : achat et port réservés à `service_role` (buy_avatar,
	// set_worn_avatar), pour l'élève de la session ; consentement vérifié avant l'achat
	'/api/student/avatars/buy/',
	'/api/student/avatars/wear/'
] as const;

/**
 * Check if caller path is in the allowed list for service role usage.
 * Warns in development mode when used from unexpected locations.
 *
 * Note: This is dev-only by design. Production monitoring should be handled
 * by observability tools (Sentry, Datadog, etc.) not console warnings.
 */
function auditServiceRoleUsage(): void {
	if (!dev) return; // Only audit in development

	const stack = new Error().stack;
	if (!stack) return;

	// Parse stack trace to find the first caller outside this file
	// This is more robust than using a fixed index which varies by environment
	const stackLines = stack.split('\n');
	let callerLine: string | undefined;

	for (let i = 1; i < stackLines.length; i++) {
		const line = stackLines[i];
		if (line && !line.includes('serviceRoleClient.ts')) {
			callerLine = line.trim();
			break;
		}
	}

	if (!callerLine) {
		logger.warn(
			'\x1b[33m%s\x1b[0m',
			'[SECURITY WARNING] Could not determine service role client caller from stack trace'
		);
		return;
	}

	// Check if caller is in allowed paths
	const isAllowed = ALLOWED_SERVICE_ROLE_PATHS.some((path) => callerLine!.includes(path));

	if (!isAllowed) {
		logger.warn(
			'\x1b[33m%s\x1b[0m', // Yellow color
			`[SECURITY WARNING] Service role client used from unexpected location:\n  ${callerLine}\n` +
				`  Allowed paths: ${ALLOWED_SERVICE_ROLE_PATHS.join(', ')}\n` +
				`  If this is a legitimate use case, add the path to ALLOWED_SERVICE_ROLE_PATHS in serviceRoleClient.ts`
		);
	}
}

/**
 * Singleton service role client
 *
 * **Why Singleton?**
 * - Reuses the same HTTP client across all requests
 * - Prevents connection pool exhaustion
 * - Improves performance by maintaining persistent connections
 *
 * **HMR Safety**:
 * - Uses `globalThis` to persist client across Hot Module Replacement (HMR) reloads
 * - Without this, Vite's HMR would reset the instance on every file change
 */
const globalForSupabase = globalThis as unknown as {
	supabaseServiceRoleClient: SupabaseClient<Database> | undefined;
};

let serviceRoleClientInstance: SupabaseClient<Database> | null =
	globalForSupabase.supabaseServiceRoleClient || null;

/**
 * Create Supabase client with service role key (bypasses RLS)
 *
 * **Use ONLY for server-side operations like:**
 * - Job logging (background_job_runs)
 * - System maintenance (cleanup tasks)
 * - Administrative operations
 *
 * **DO NOT use for:**
 * - User-initiated operations (use locals.supabase)
 * - Client-side code (service role key is SECRET)
 *
 * @returns {SupabaseClient<Database>} Service role Supabase client
 *
 * @example Job logging in cron endpoint
 * ```typescript
 * import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
 *
 * export const POST: RequestHandler = async () => {
 *   const serviceClient = createServiceRoleClient();
 *
 *   // Start job run
 *   const { data: runId } = await serviceClient.rpc('start_job_run', {
 *     job_name: 'my_cron_job'
 *   });
 *
 *   try {
 *     // Do job work...
 *
 *     // Complete job run
 *     await serviceClient.rpc('complete_job_run', {
 *       run_id: runId,
 *       status: 'success'
 *     });
 *   } catch (err) {
 *     await serviceClient.rpc('complete_job_run', {
 *       run_id: runId,
 *       status: 'failed',
 *       error_message: err.message
 *     });
 *   }
 * };
 * ```
 */
export function createServiceRoleClient(): SupabaseClient<Database> {
	// Audit usage in development mode
	auditServiceRoleUsage();

	// Return existing instance if already created
	if (serviceRoleClientInstance) {
		return serviceRoleClientInstance;
	}

	// Get environment variables from process.env
	const SUPABASE_URL = process.env.PUBLIC_SUPABASE_URL;
	const SERVICE_ROLE_KEY = process.env.SUPABASE_SERVICE_ROLE_KEY;

	if (!SUPABASE_URL || !SERVICE_ROLE_KEY) {
		logger.error('Missing Supabase environment variables for service role client', {
			hasUrl: !!SUPABASE_URL,
			hasKey: !!SERVICE_ROLE_KEY
		});
		throw new Error('Missing Supabase environment variables for service role client');
	}

	// Create new instance and cache it
	serviceRoleClientInstance = createClient<Database>(SUPABASE_URL, SERVICE_ROLE_KEY, {
		auth: {
			autoRefreshToken: false,
			persistSession: false
		}
	});

	// Store in globalThis to persist across HMR reloads
	globalForSupabase.supabaseServiceRoleClient = serviceRoleClientInstance;

	logger.trace('Service role client initialized');
	return serviceRoleClientInstance;
}
