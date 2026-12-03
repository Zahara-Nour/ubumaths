/**
 * Versions d'une fiche (ADR 0050) : laquelle lire.
 *
 * Sections et lignes d'une fiche appartiennent à une version. Trois lectures :
 * - une AFFECTATION lit la version qu'elle désigne (`worksheet_assignments.worksheet_version_id`),
 *   lue avec l'affectation par chaque route qui en part ;
 * - l'ÉDITEUR lit et écrit la dernière version (plus grand numéro), `editedWorksheetVersionId` ;
 * - ce qui montre la fiche hors affectation (liens de partage, renvois du cahier de textes,
 *   couverture du programme) lit la dernière version PRÊTE, `latestReadyWorksheetVersionId` (Q7).
 *
 * Lectures soumises à la RLS de l'appelant : un élève ne lit aucune version (la note du prof peut
 * nommer une classe) ; ces fonctions sont pour le prof et l'admin.
 *
 * @module server/worksheets/worksheet-version
 */

import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/worksheets/worksheet-version');

type Sb = App.Locals['supabase'];

/**
 * La version que l'éditeur montre et modifie : la dernière (ADR 0050). `null` : fiche illisible
 * pour l'appelant, ou lecture en échec (journalisée).
 */
export async function editedWorksheetVersionId(
	supabase: Sb,
	worksheetId: string
): Promise<string | null> {
	const { data, error } = await supabase
		.from('worksheet_versions')
		.select('id')
		.eq('worksheet_id', worksheetId)
		.order('number', { ascending: false })
		.limit(1)
		.maybeSingle();
	if (error) {
		logger.error('[worksheet-version] version éditée illisible:', error);
		return null;
	}
	return data?.id ?? null;
}

/**
 * La dernière version prête (Q7) : celle que montrent la fiche hors affectation et une affectation
 * neuve par défaut. `null` : aucune lisible.
 */
export async function latestReadyWorksheetVersionId(
	supabase: Sb,
	worksheetId: string
): Promise<string | null> {
	const { data, error } = await supabase
		.from('worksheet_versions')
		.select('id')
		.eq('worksheet_id', worksheetId)
		.eq('status', 'ready')
		.order('number', { ascending: false })
		.limit(1)
		.maybeSingle();
	if (error) {
		logger.error('[worksheet-version] dernière version prête illisible:', error);
		return null;
	}
	return data?.id ?? null;
}
