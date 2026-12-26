/**
 * Paquets du prof déjà attribués (L200)
 * =====================================
 *
 * Un paquet source est « attribué » dès qu'il a au moins une ligne dans
 * `srs_deck_assignments`. Ne pas lire `srs_decks.is_assigned` pour ça : ce
 * drapeau marque les COPIES des élèves (lecture seule), le serveur ne le pose
 * jamais sur la source (`api/srs/decks/[id]/assign/+server.ts`).
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';

// Types
type SB = SupabaseClient<Database>;

// Functions
/**
 * Nombre d'attributions de chaque paquet (0 si aucune), lu aux droits de
 * l'appelant : la RLS ne montre que les attributions qu'il a faites.
 * Un compte par paquet (`head`) : rien à tronquer, quelle que soit la classe.
 */
export async function countDeckAssignments(
	supabase: SB,
	deckIds: readonly string[]
): Promise<Map<string, number>> {
	const entries = await Promise.all(
		deckIds.map(async (deckId) => {
			const { count, error } = await supabase
				.from('srs_deck_assignments')
				.select('id', { count: 'exact', head: true })
				.eq('source_deck_id', deckId);
			if (error) throw new Error(`Attributions du paquet ${deckId} : ${error.message}`);
			return [deckId, count ?? 0] as const;
		})
	);
	return new Map(entries);
}
