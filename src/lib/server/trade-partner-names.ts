/**
 * Nom du partenaire d'un échange, lu au moment de l'affichage
 * ===========================================================
 *
 * La base ne recopie plus le nom du partenaire dans l'historique d'un élève (RGPD, décision
 * de David du 2026-12-26) : le texte dit « un élève » et `counterpart_id` désigne le compte.
 * Compte supprimé : la clé étrangère s'est vidée, on affiche « Élève supprimé ».
 *
 * Le nom est lu par le client service : la RLS cache à un élève le profil d'un camarade
 * d'une autre classe. À n'appeler que sur des lignes que la RLS a déjà rendues à la personne.
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// CONSTANTES
// ============================================================================

const logger = createServerLogger('server/trade-partner-names');

export const DELETED_STUDENT_LABEL = 'Élève supprimé';

/** Les textes écrits par `execute_trade` et `log_vip_cards_to_events`, et eux seuls. */
const TRADE_TEXT = /^(Donné à |Carte donnée à |Reçu d’|Carte reçue d’)un élève (?=\(échange #)/;

// ============================================================================
// FONCTIONS
// ============================================================================

function withName(text: string, name: string): string {
	return text.replace(TRADE_TEXT, (_match, start: string) => {
		const prefix = start.endsWith('d’') ? `${start.slice(0, -2)}de ` : start;
		return `${prefix}${name} `;
	});
}

/**
 * Rend les lignes avec le nom actuel du partenaire dans `field`. Les autres lignes (et les
 * échanges d'avant la migration, dont le texte porte encore un nom) sont rendues telles quelles.
 */
export async function withTradePartnerNames<
	Field extends string,
	Row extends { counterpart_id: string | null } & Record<Field, string | null>
>(rows: Row[], field: Field, client?: SupabaseClient<Database>): Promise<Row[]> {
	const isTrade = (row: Row) => TRADE_TEXT.test(row[field] ?? '');
	const ids = [...new Set(rows.filter(isTrade).flatMap((row) => row.counterpart_id ?? []))];

	const names = new Map<string, string>();
	if (ids.length > 0) {
		const { data, error } = await (client ?? createServiceRoleClient())
			.from('profiles')
			.select('id, firstname, lastname, full_name')
			.in('id', ids);
		// Le nom n'orne que le texte : en panne, « un élève » reste lisible.
		if (error) logger.error('Noms des partenaires d’échange illisibles', { error });
		for (const profile of data ?? []) {
			const name =
				`${profile.firstname ?? ''} ${profile.lastname ?? ''}`.trim() || profile.full_name;
			if (name) names.set(profile.id, name);
		}
	}

	return rows.map((row) => {
		if (!isTrade(row)) return row;
		const name =
			row.counterpart_id === null ? DELETED_STUDENT_LABEL : names.get(row.counterpart_id);
		return name ? { ...row, [field]: withName(row[field] ?? '', name) } : row;
	});
}
