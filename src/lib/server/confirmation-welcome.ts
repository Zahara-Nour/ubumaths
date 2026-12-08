/**
 * Bienvenue après la confirmation de l'adresse
 * =============================================
 *
 * Le lien du courriel de confirmation mène à `/dashboard?bienvenue=1` (cf.
 * `routes/(public)/auth/confirm/+server.ts`) : l'élève, déjà connecté, lit une fois
 * « Ton adresse est confirmée », avec le nom de sa classe pour qu'il sache qu'il est
 * au bon endroit. Décision de David du 2026-12-08, chantier `confirmation-arrivee`.
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('lib/server/confirmation-welcome.ts');

/** Paramètre d'adresse posé par la page de confirmation. */
export const WELCOME_PARAM = 'bienvenue';

/** Le message, selon les classes de l'élève. */
export function welcomeMessage(classNames: readonly string[]): string {
	const base = 'Ton adresse est confirmée. Bienvenue';
	if (classNames.length === 0) return `${base} !`;
	if (classNames.length === 1) return `${base} dans la classe ${classNames[0]} !`;
	const last = classNames[classNames.length - 1];
	return `${base} dans tes classes ${classNames.slice(0, -1).join(', ')} et ${last} !`;
}

/**
 * Message pour l'élève, d'après ses classes actives (lues au client de l'élève : la RLS
 * lui montre ses propres adhésions). Une lecture en échec n'empêche pas la bienvenue.
 */
export async function fetchWelcomeMessage(
	supabase: SupabaseClient<Database>,
	studentId: string
): Promise<string> {
	const { data, error } = await supabase
		.from('class_members')
		.select('classes(name)')
		.eq('student_id', studentId)
		.eq('status', 'active');
	if (error) {
		logger.error('Classes de la bienvenue illisibles :', error);
		return welcomeMessage([]);
	}
	const names = (data ?? [])
		.map((row) => {
			const cls = Array.isArray(row.classes) ? row.classes[0] : row.classes;
			return cls?.name ?? null;
		})
		.filter((name): name is string => !!name);
	return welcomeMessage(names);
}
