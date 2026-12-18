/**
 * Ce que le Palotin, gardien de la Chatterie, a à en dire
 * ========================================================
 *
 * Les nouveautés d'abord (naissance, croissance, étoile : celles qu'aucun écran
 * de fin de séance n'a montrées), sinon les Mathoux en sieste. Une nouveauté
 * n'est rendue qu'une fois par le serveur : la lire, c'est la consommer.
 *
 * Demandé APRÈS l'affichage : le calcul de la collection n'alourdit pas les
 * chargements. Partagé par la maison (`BuddyWidget`) et les passages
 * (`PalotinPresence`).
 *
 * Gardé 10 minutes dans l'onglet (en mémoire, jamais stocké), pour l'élève qui
 * l'a demandé : une classe qui revient à l'accueil entre deux courses ne
 * recalcule plus la Chatterie à chaque retour (81 appels à la base par retour,
 * mesure du 2026-12-18, chantier `badges-legers`). Les nouveautés, elles, sont
 * consommées par la lecture : seules les siestes sont redites. Revers accepté :
 * un Mathou né entre-temps est annoncé jusqu'à 10 minutes plus tard (tout de
 * suite à la Chatterie et en fin de séance de révision, qui oublie l'annonce).
 */

import { resolve } from '$app/paths';
import type { BuddyExpression } from '#lib/types/buddy.ts';
import { nappingPhrase } from '#lib/mathoux/collection-logic.ts';
import { mathouxSummarySchema } from '#lib/mathoux/summary.ts';
import { newsSummaryPhrase } from '#lib/mathoux/news.ts';

// Types
export interface ChatterieAnnouncement {
	/** `news` : passage important ; `napping` : passage spontané (soumis au plafond) */
	kind: 'news' | 'napping';
	message: string;
	expression: BuddyExpression;
}

// Constantes
export const CHATTERIE_HREF = resolve('dashboard/student/chatterie');
export const CHATTERIE_LINK = { href: CHATTERIE_HREF, label: 'Aller à la Chatterie' };
/** Durée pendant laquelle l'onglet redit l'annonce sans redemander au serveur. */
export const CHATTERIE_MEMORY_MS = 10 * 60_000;

// Variables
/** Dernière réponse lue : siestes de l'élève `studentId`, lue à `readAt`. */
let remembered: { studentId: string; readAt: number; napping: number } | null = null;
/** Incrémenté par chaque oubli : une réponse partie avant ne réécrit pas la mémoire. */
let generation = 0;

// Functions
function nappingAnnouncement(napping: number): ChatterieAnnouncement | null {
	return napping > 0
		? { kind: 'napping', message: `${nappingPhrase(napping)}.`, expression: 'thinking' }
		: null;
}

/**
 * L'annonce, ou `null` si rien à dire, ou si la réponse est en échec ou inattendue.
 * `studentId` absent : rien n'est gardé, la demande part à chaque fois.
 */
export async function fetchChatterieAnnouncement(
	studentId: string | null | undefined,
	now: number = Date.now()
): Promise<ChatterieAnnouncement | null> {
	if (
		studentId &&
		remembered?.studentId === studentId &&
		now - remembered.readAt < CHATTERIE_MEMORY_MS
	) {
		return nappingAnnouncement(remembered.napping);
	}
	const startedAt = generation;
	try {
		const response = await fetch('/api/student/mathoux');
		if (!response.ok) return null;
		const parsed = mathouxSummarySchema.safeParse(await response.json());
		if (!parsed.success) return null;
		const { napping } = parsed.data;
		// Gardée seulement si le serveur a calculé pour l'élève affiché (un autre onglet a
		// pu connecter quelqu'un d'autre), et si rien ne l'a oubliée pendant la demande
		if (studentId && parsed.data.studentId === studentId && startedAt === generation) {
			remembered = { studentId, readAt: now, napping };
		}
		const news = newsSummaryPhrase(parsed.data.news);
		if (news) return { kind: 'news', message: news, expression: 'happy' };
		return nappingAnnouncement(napping);
	} catch {
		return null;
	}
}

/** Oublie l'annonce gardée : la prochaine visite redemande au serveur. */
export function forgetChatterieAnnouncement(): void {
	remembered = null;
	generation++;
}
