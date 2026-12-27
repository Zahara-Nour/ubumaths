/**
 * Agendas personnels du professeur : liens « Calendrier public » d'iCloud
 * ======================================================================
 *
 * Le lien est un secret : qui l'a lit tout le calendrier. Il est écrit une fois, lu par le serveur
 * seul (`service_role`), jamais rendu à l'écran ni écrit dans un journal. Du calendrier, seules
 * sortent des heures (`busy-ics.ts`) ; rien n'en est enregistré.
 *
 * @module server/busy-calendars
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import { z } from 'zod';
import type { Database } from '#lib/types/database.ts';
import { busyDayFromIcs, mergeBusy } from '#lib/server/busy-ics.ts';
import { refuse, type LessonRefusal } from '#lib/server/class-lessons.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { formDataTransforms } from '#lib/server/validation/common.ts';
import type { BusyDay } from '#lib/utils/busy-day.ts';
import { parisNow } from '#lib/utils/class-lessons.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// TYPES
// ============================================================================

type SB = SupabaseClient<Database>;

export interface BusyCalendar {
	id: string;
	name: string;
	created_at: string;
}

// ============================================================================
// CONSTANTS
// ============================================================================

const logger = createServerLogger('server/busy-calendars');

const TIMEOUT_MS = 8000;
const MAX_REDIRECTS = 3;
const MAX_BYTES = 5 * 1024 * 1024;

/** Même règle que la contrainte de `busy_calendars.url`. */
const CALENDAR_HOST = /^(p\d{1,4}-)?(caldav|calendars)\.icloud\.com$/;
const CALENDAR_PATH = /^\/published\/[A-Za-z0-9/_.%=~+-]+$/;

const NOT_A_CALENDAR =
	'Ce lien n’est pas un calendrier public d’iCloud. Dans Calendrier, cochez « Calendrier public », puis copiez le lien proposé.';

// ============================================================================
// SCHEMAS
// ============================================================================

export const addBusyCalendarSchema = z.object({
	name: z.string().trim().min(1, 'Nom manquant').max(40, 'Nom trop long'),
	link: z.string().trim().min(1, 'Lien manquant').max(600, 'Lien trop long')
});

export const busyCalendarIdSchema = z.object({ calendarId: formDataTransforms.uuid });

// ============================================================================
// FUNCTIONS
// ============================================================================

/** Adresse `https://` d'un calendrier public d'iCloud ; `null` : autre chose. */
export function publicCalendarUrl(text: string): string | null {
	let url: URL;
	try {
		url = new URL(text.trim().replace(/^webcal:\/\//i, 'https://'));
	} catch {
		return null;
	}
	if (url.protocol !== 'https:' || url.port || url.username || url.password) return null;
	if (!CALENDAR_HOST.test(url.hostname) || !CALENDAR_PATH.test(url.pathname)) return null;
	return `https://${url.hostname}${url.pathname}`;
}

async function readCapped(response: Response): Promise<string> {
	if (!response.body) throw new Error('réponse vide');
	const reader = response.body.getReader();
	const chunks: Uint8Array[] = [];
	let size = 0;
	for (;;) {
		const { done, value } = await reader.read();
		if (done) return Buffer.concat(chunks).toString('utf8');
		size += value.byteLength;
		if (size > MAX_BYTES) {
			await reader.cancel();
			throw new Error('calendrier trop lourd');
		}
		chunks.push(value);
	}
}

/**
 * Lit un calendrier public. Chaque adresse, redirections comprises, doit rester chez iCloud.
 * L'erreur levée ne porte jamais l'adresse : elle finit dans un journal.
 */
export async function fetchCalendar(link: string, fetcher: typeof fetch = fetch): Promise<string> {
	const signal = AbortSignal.timeout(TIMEOUT_MS);
	let address = publicCalendarUrl(link);
	for (let hop = 0; hop <= MAX_REDIRECTS; hop++) {
		if (!address) throw new Error('adresse hors d’iCloud');
		let response: Response;
		try {
			response = await fetcher(address, { redirect: 'manual', signal });
		} catch {
			throw new Error('iCloud injoignable');
		}
		if (response.status >= 300 && response.status < 400) {
			const location = response.headers.get('location');
			await response.body?.cancel();
			address =
				location && URL.canParse(location, address)
					? publicCalendarUrl(new URL(location, address).href)
					: null;
			continue;
		}
		if (!response.ok) {
			await response.body?.cancel();
			throw new Error(`réponse ${response.status}`);
		}
		return readCapped(response);
	}
	throw new Error('trop de redirections');
}

/** Agendas du professeur, sans leur lien. Panne : exception. */
export async function loadBusyCalendars(supabase: SB, teacherId: string): Promise<BusyCalendar[]> {
	const { data, error } = await supabase
		.from('busy_calendars')
		.select('id, name, created_at')
		.eq('teacher_id', teacherId)
		.order('created_at');
	if (error) throw new Error(`Agendas illisibles : ${error.message}`);
	return data;
}

/** Ajoute un agenda, après l'avoir lu une fois : un lien qui ne marche pas n'est pas gardé. */
export async function addBusyCalendar(
	supabase: SB,
	input: z.infer<typeof addBusyCalendarSchema>,
	fetcher: typeof fetch = fetch
): Promise<{ ok: true } | LessonRefusal> {
	const url = publicCalendarUrl(input.link);
	if (!url) return refuse(400, NOT_A_CALENDAR);
	try {
		busyDayFromIcs(await fetchCalendar(url, fetcher), parisNow().date);
	} catch (reason) {
		logger.warn('Agenda refusé :', reason instanceof Error ? reason.message : 'illisible');
		return refuse(502, 'Cet agenda n’a pas pu être lu. Vérifiez le lien, puis réessayez.');
	}
	const { error } = await supabase.rpc('add_busy_calendar', { p_name: input.name, p_url: url });
	if (!error) return { ok: true };
	if (error.message === 'already_added') return refuse(400, 'Cet agenda est déjà ajouté.');
	if (error.message === 'too_many_calendars') return refuse(400, 'Cinq agendas au plus.');
	// Ni `details` ni l'objet entier : PostgreSQL y recopie la ligne, lien compris
	logger.error('[add_busy_calendar]', error.code);
	return refuse(500, 'Impossible d’ajouter cet agenda.');
}

export async function removeBusyCalendar(
	supabase: SB,
	calendarId: string
): Promise<{ ok: true } | LessonRefusal> {
	const { data, error } = await supabase
		.from('busy_calendars')
		.delete()
		.eq('id', calendarId)
		.select('id');
	if (error) {
		logger.error('Agenda non retiré :', error.message);
		return refuse(500, 'Impossible de retirer cet agenda.');
	}
	return data.length > 0 ? { ok: true } : refuse(404, 'Agenda introuvable');
}

/**
 * La journée du professeur connecté : ses cours, et les heures prises dans ses agendas.
 * `teacherId` vient de la session, jamais de la requête. Panne de la base : exception.
 */
export async function loadBusyDay(
	supabase: SB,
	teacherId: string,
	date: string,
	fetcher: typeof fetch = fetch
): Promise<BusyDay> {
	const [lessons, calendars] = await Promise.all([
		supabase
			.from('class_lessons')
			.select('id, start_time, end_time, class:classes!inner(name)')
			.eq('lesson_date', date)
			.eq('status', 'planned')
			.eq('class.is_active', true)
			.order('start_time'),
		createServiceRoleClient().from('busy_calendars').select('name, url').eq('teacher_id', teacherId)
	]);
	if (lessons.error) throw new Error(`Cours illisibles : ${lessons.error.message}`);
	if (calendars.error) throw new Error(`Agendas illisibles : ${calendars.error.message}`);

	const day: BusyDay = {
		lessons: lessons.data.map((lesson) => ({
			id: lesson.id,
			class_name: lesson.class.name,
			start: lesson.start_time.slice(0, 5),
			end: lesson.end_time.slice(0, 5)
		})),
		busy: [],
		allDay: 0,
		unavailable: []
	};
	await Promise.all(
		calendars.data.map(async ({ name, url }) => {
			try {
				const read = busyDayFromIcs(await fetchCalendar(url, fetcher), date);
				day.busy.push(...read.busy);
				day.allDay += read.allDay;
			} catch (reason) {
				logger.warn('Agenda illisible :', reason instanceof Error ? reason.message : 'inconnu');
				day.unavailable.push(name);
			}
		})
	);
	day.busy = mergeBusy(day.busy);
	return day;
}
