/**
 * Lien d'abonnement d'agenda du professeur — création et lecture
 * =============================================================
 *
 * Le lien ouvre les cours particuliers sans compte (Calendrier d'Apple ne se connecte pas) : son
 * jeton est un secret, montré une seule fois ; la base n'en garde que l'empreinte.
 *
 * @module server/lesson-calendar
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import { z } from 'zod';
import type { Database } from '#lib/types/database.ts';
import {
	carnetTokenSchema,
	generateCarnetToken,
	hashCarnetToken
} from '#lib/server/carnet/carnet.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import type { CalendarLesson } from '#lib/utils/lesson-calendar.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// TYPES
// ============================================================================

type SB = SupabaseClient<Database>;

export interface CalendarLinkStatus {
	created_at: string;
	last_read_at: string | null;
}

// ============================================================================
// CONSTANTS
// ============================================================================

const logger = createServerLogger('server/lesson-calendar');

/** Même forme que le jeton du carnet : 32 octets aléatoires en base64url. */
export const calendarTokenSchema = carnetTokenSchema;

const lessonsSchema: z.ZodType<CalendarLesson[]> = z.array(
	z.object({
		id: z.uuid(),
		class_name: z.string(),
		date: z.string().regex(/^\d{4}-\d{2}-\d{2}$/),
		start: z.string().regex(/^\d{2}:\d{2}$/),
		end: z.string().regex(/^\d{2}:\d{2}$/),
		updated_at: z.string()
	})
);

// ============================================================================
// FUNCTIONS
// ============================================================================

/** Dates du lien du professeur ; `null` : pas encore de lien. Panne : exception. */
export async function readCalendarLink(
	supabase: SB,
	teacherId: string
): Promise<CalendarLinkStatus | null> {
	const { data, error } = await supabase
		.from('lesson_calendar_links')
		.select('created_at, last_read_at')
		.eq('teacher_id', teacherId)
		.maybeSingle();
	if (error) throw new Error(`Lien d'agenda illisible : ${error.message}`);
	return data;
}

/** Crée le lien, ou remplace l'ancien. Rend le jeton en clair ; `null` : échec. */
export async function replaceCalendarLink(supabase: SB): Promise<string | null> {
	const token = generateCarnetToken();
	const { error } = await supabase.rpc('replace_lesson_calendar_link', {
		p_token_hash: hashCarnetToken(token)
	});
	if (error) {
		logger.error('[replace_lesson_calendar_link]', error.message);
		return null;
	}
	return token;
}

/** Les cours, pour le détenteur du lien ; `null` : lien inconnu ou remplacé. Panne : exception. */
export async function readCalendarByToken(token: string): Promise<CalendarLesson[] | null> {
	const { data, error } = await createServiceRoleClient().rpc('get_lesson_calendar', {
		p_token_hash: hashCarnetToken(token)
	});
	if (error) {
		logger.error('[get_lesson_calendar]', error.message);
		throw new Error('Agenda indisponible');
	}
	return data === null ? null : lessonsSchema.parse(data);
}
