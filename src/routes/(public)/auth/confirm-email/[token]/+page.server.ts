/**
 * Confirmer son adresse personnelle (élève)
 * =========================================
 *
 * Chantier `parcours-inscription` (docs/wip/parcours-inscription-progress.md), S4. Le courriel
 * de confirmation mène ici. L'affichage n'appelle PAS la base : les antivirus de messagerie
 * ouvrent les liens. Seul le bouton (POST) confirme (`confirmStudentEmail`). Rien n'est dit
 * d'un lien inconnu, expiré ou remplacé ; aucune session n'est ouverte.
 *
 * Le jeton est dans le chemin : `Referrer-Policy: strict-origin` (`referrer-policy.ts`), chemin
 * masqué dans l'analytique et le journal des erreurs (`analytics-redact.ts`).
 */
import { fail } from '@sveltejs/kit';
import type { Actions, PageServerLoad } from './$types';
import { privateLessonTokenSchema } from '#lib/server/validation/private-lessons.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { confirmStudentEmail } from '#lib/server/student-email.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { rateLimitSubject } from '#lib/server/rate-limit-subject.ts';

// Constantes

/** Un élève clique une ou deux fois ; plus serait un essai de deviner. */
const MAX_PER_MINUTE = 10;

// Functions

export const load: PageServerLoad = async ({ params, setHeaders }) => {
	setHeaders({ 'X-Robots-Tag': 'noindex, nofollow', 'Cache-Control': 'private, no-store' });
	return { wellFormed: privateLessonTokenSchema.safeParse(params.token).success };
};

export const actions = {
	confirm: async ({ params, getClientAddress }) => {
		const token = privateLessonTokenSchema.safeParse(params.token);
		if (!token.success) return fail(410, { outcome: 'invalid' as const });
		await rateLimit(
			`student-email-confirm:${rateLimitSubject(getClientAddress())}`,
			MAX_PER_MINUTE,
			60_000
		);

		const result = await confirmStudentEmail(createServiceRoleClient(), token.data);
		if (result.ok) return { outcome: 'confirmed' as const, hasLoginId: result.loginId !== null };
		return result.reason === 'invalid'
			? fail(410, { outcome: 'invalid' as const })
			: fail(500, { outcome: 'error' as const });
	}
} satisfies Actions;
