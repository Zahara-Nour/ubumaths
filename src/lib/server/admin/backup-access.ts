/**
 * Accès à la sauvegarde des exercices : la garde admin et le client qui va avec.
 *
 * Aucune policy n'ouvre à l'admin les exercices privés du prof ni l'écriture d'un exercice :
 * avec son client, la RLS rendait une sauvegarde incomplète sans erreur (L238). La sauvegarde
 * passe donc par le client service, APRÈS `requireAdmin` ; le reste du site garde la RLS
 * (décision de David du 2026-12-23).
 *
 * @module server/admin/backup-access
 */

import { requireAdmin, type AdminAuthResult } from '#lib/server/middleware/auth.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';

/**
 * @returns le client service et l'identifiant de l'admin
 * @throws 401 sans session, 403 si ni admin ni mode administration ; aucune lecture avant
 */
export async function requireBackupAdmin(locals: App.Locals): Promise<AdminAuthResult> {
	const { adminUserId } = await requireAdmin(locals);
	return { supabase: createServiceRoleClient(), adminUserId };
}
