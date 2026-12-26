/**
 * Suppression d'un compte élève (RGPD art. 17)
 * =============================================
 *
 * Le déroulé commun aux deux portes :
 * - l'élève lui-même, page Profil (`/api/account/delete`) ;
 * - l'admin, page Users (`/api/admin/users/[id]/delete`).
 *
 * 1. ligne `requested` dans `account_deletion_audit` (adresse hachée, jamais en clair) ;
 * 2. `delete_user_account` : efface messages et références sans ON DELETE, échoue d'un
 *    bloc si une référence reste, rend les chemins exacts des fichiers à retirer, notés
 *    aussitôt dans le journal (suppression coupée ensuite : le cron finit) ;
 * 3. `auth.admin.deleteUser` : la cascade emporte le profil et le reste ;
 *    puis second vidage du journal d'audit (`minimize_account_audit_logs`) ;
 * 4. retrait des fichiers du storage, au mieux (le cron hebdomadaire reprend) ;
 * 5. ligne d'audit `completed`, sans identifiant, IP, navigateur ni noms de fichiers retirés.
 *
 * Les déclencheurs de `profiles` font le reste dans la transaction qui efface le compte :
 * preuve de l'accord des parents, identifiant retiré des traces en échec et des échanges
 * des partenaires (migration …_suppression_trace_et_preuve_accord).
 *
 * Le compte effacé, le journal du serveur ne nomme plus l'élève : `auditId` seulement.
 *
 * Les gardes (identité, rôle, confirmation, limite de débit) restent dans les routes.
 */

import { error } from '@sveltejs/kit';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database, Json } from '#lib/types/database.ts';
import {
	ANONYMIZED_TRACE,
	accountState,
	removeAccountFiles,
	withoutFileNames
} from '#lib/server/deleted-account-files.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// TYPES
// ============================================================================

export interface StudentAccountDeletion {
	userId: string;
	/** Adresse du compte supprimé : seul son hachage est gardé. */
	email: string;
	ipAddress: string | null;
	userAgent: string | null;
	/** Personne qui la demande depuis la page Users ; null = l'élève lui-même. */
	requestedBy: string | null;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const logger = createServerLogger('server/account-deletion');

// ============================================================================
// FONCTIONS
// ============================================================================

/**
 * Hachage de l'adresse pour le journal (corrélation possible, aucune donnée en clair).
 */
export async function hashEmail(email: string): Promise<string> {
	const encoder = new TextEncoder();
	const data = encoder.encode(email.toLowerCase().trim());
	const hashBuffer = await crypto.subtle.digest('SHA-256', data);
	const hashArray = Array.from(new Uint8Array(hashBuffer));
	return hashArray.map((b) => b.toString(16).padStart(2, '0')).join('');
}

/**
 * Supprime définitivement un compte élève. Lève une erreur SvelteKit 500 si la base
 * refuse le nettoyage (atomique : rien n'est alors perdu) ou la suppression du compte
 * (le compte reste, mais ses messages et exercices sont déjà effacés : relancer).
 */
export async function deleteStudentAccount(
	serviceClient: SupabaseClient<Database>,
	deletion: StudentAccountDeletion
): Promise<void> {
	const { userId, requestedBy } = deletion;
	const emailHash = await hashEmail(deletion.email);

	// 1. Journal : la demande
	const { data: auditEntry, error: auditError } = await serviceClient
		.from('account_deletion_audit')
		.insert({
			user_id: userId,
			email_hash: emailHash,
			ip_address: deletion.ipAddress,
			user_agent: deletion.userAgent,
			status: 'requested',
			requested_by: requestedBy
		})
		.select('id')
		.single();

	if (auditError) {
		logger.error('Failed to create audit entry', { userId, error: auditError });
		// Par l'élève lui-même : un journal en échec ne bloque pas son droit à l'effacement.
		// Par l'admin : rien n'est supprimé sans trace de qui l'a demandé.
		if (requestedBy !== null) {
			throw error(500, 'La suppression n’a pas pu être enregistrée : rien n’a été supprimé');
		}
	}

	const auditId = auditEntry?.id;
	// Hors du `try` : une erreur imprévue doit encore noter les fichiers à retirer.
	let cleanupResult: Json | null = null;

	try {
		// 2. Nettoyage en base (voir la migration 20261014100000_suppression_compte_art17)
		const { data, error: cleanupError } = await serviceClient.rpc('delete_user_account', {
			p_user_id: userId
		});

		if (cleanupError) {
			logger.error('Database cleanup failed', { userId, error: cleanupError });

			if (auditId) {
				await serviceClient
					.from('account_deletion_audit')
					.update({
						status: 'failed',
						error_message: cleanupError.message,
						completed_at: new Date().toISOString()
					})
					.eq('id', auditId);
			}

			throw error(500, 'Erreur lors du nettoyage des donnees');
		}

		cleanupResult = data;

		// Jamais le résultat dans le journal du serveur : il porte les noms de fichiers.
		logger.info('Database cleanup completed', { userId });

		// Noté AVANT d'effacer le compte : coupée ensuite, la suppression laisse au cron
		// hebdomadaire la liste des fichiers à retirer. Jamais bloquant.
		if (auditId) {
			const { error: pathsError } = await serviceClient
				.from('account_deletion_audit')
				.update({ cleanup_result: cleanupResult })
				.eq('id', auditId);
			if (pathsError) {
				logger.error('Fichiers à retirer non notés', { auditId, error: pathsError });
			}
		}

		// 3. Le compte (cascade sur profiles)
		const { error: authError } = await serviceClient.auth.admin.deleteUser(userId);

		// Réponse perdue (504, coupure) : le compte a pu être effacé quand même. Profil disparu
		// = réussite, sinon la trace garderait un an l'IP d'une suppression faite.
		const accountGone =
			authError !== null && (await accountState(serviceClient, userId)) === 'gone';

		if (authError && !accountGone) {
			logger.error('Auth user deletion failed', { auditId, error: authError });

			if (auditId) {
				await serviceClient
					.from('account_deletion_audit')
					.update({
						status: 'failed',
						error_message: `Auth deletion failed: ${authError.message}`,
						cleanup_result: cleanupResult,
						completed_at: new Date().toISOString()
					})
					.eq('id', auditId);
			}

			throw error(500, 'Erreur lors de la suppression du compte');
		}

		// 3 bis (écart L218) : une ligne d'audit écrite par l'élève entre le RPC et
		// deleteUser (session encore ouverte) a échappé au premier vidage. Jamais
		// bloquant : le compte est déjà supprimé.
		const { error: minimizeError } = await serviceClient.rpc('minimize_account_audit_logs', {
			p_user_id: userId
		});
		if (minimizeError) {
			logger.error('Second vidage du journal d’audit en échec', { auditId, error: minimizeError });
		}

		// 4. Fichiers retirés seulement une fois le compte supprimé : si deleteUser
		// échoue, l'élève n'a pas perdu ses pièces jointes (jamais bloquant). Un retrait
		// incomplet laisse `storage_removed_at` nul : le cron hebdomadaire le reprendra
		// (`src/routes/api/cron/deleted-account-files`).
		const removal = await removeAccountFiles(serviceClient, cleanupResult);
		if (!removal.ok) {
			logger.error('Fichiers du compte non tous retirés, repris par le cron', { auditId });
		}

		// 5. Journal : terminé. Une ligne restée sans `completed` ne serait jamais reprise
		// par le cron des fichiers : l'échec se journalise.
		if (auditId) {
			const { error: finalAuditError } = await serviceClient
				.from('account_deletion_audit')
				.update({
					...ANONYMIZED_TRACE,
					status: 'completed',
					cleanup_result: removal.ok ? withoutFileNames(cleanupResult) : cleanupResult,
					completed_at: new Date().toISOString(),
					...(removal.ok ? { storage_removed_at: new Date().toISOString() } : {})
				})
				.eq('id', auditId);
			if (finalAuditError) {
				logger.error('Audit de suppression non finalisé', { auditId, error: finalAuditError });
			}
		}

		logger.info('Account deletion completed successfully', { auditId, requestedBy });
	} catch (err) {
		// Erreur SvelteKit : statut conservé
		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}

		if (auditId) {
			await serviceClient
				.from('account_deletion_audit')
				.update({
					status: 'failed',
					error_message: err instanceof Error ? err.message : 'Unknown error',
					// Sans la liste, le cron ne reprendrait jamais cette trace
					...(cleanupResult === null ? {} : { cleanup_result: cleanupResult }),
					completed_at: new Date().toISOString()
				})
				.eq('id', auditId);
		}

		logger.error('Unexpected error during account deletion', { auditId, error: err });
		throw error(500, 'Une erreur inattendue est survenue');
	}
}
