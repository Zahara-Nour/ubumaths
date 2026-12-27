/**
 * Confirmer son adresse personnelle (élève)
 * =========================================
 *
 * Chantier `parcours-inscription` (docs/wip/parcours-inscription-progress.md), S4. Le courriel
 * de confirmation mène ici. L'affichage n'appelle PAS la base : les antivirus de messagerie
 * ouvrent les liens. Seul le bouton (POST) confirme (`confirmStudentEmail`). Un compte à
 * identifiant doit le taper : l'adresse a pu être mal saisie, et un inconnu tenir le lien. Rien
 * n'est dit d'un lien inconnu, expiré ou remplacé ; aucune session n'est ouverte.
 *
 * Le jeton est dans le chemin : `Referrer-Policy: strict-origin` (`referrer-policy.ts`), chemin
 * masqué dans l'analytique et le journal des erreurs (`analytics-redact.ts`).
 */
import { fail } from '@sveltejs/kit';
import { z } from 'zod';
import type { Actions, PageServerLoad } from './$types';
import { privateLessonTokenSchema } from '#lib/server/validation/private-lessons.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { confirmStudentEmail } from '#lib/server/student-email.ts';
import { sendStudentEmailReplaced } from '#lib/server/email/brevo.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { rateLimitSubject } from '#lib/server/rate-limit-subject.ts';

// Constantes

/** Un élève clique une ou deux fois ; plus serait un essai de deviner. */
const MAX_PER_MINUTE = 10;
const loginIdSchema = z.string().trim().max(254);

// Functions

export const load: PageServerLoad = async ({ params, url, setHeaders }) => {
	setHeaders({ 'X-Robots-Tag': 'noindex, nofollow', 'Cache-Control': 'private, no-store' });
	return {
		wellFormed: privateLessonTokenSchema.safeParse(params.token).success,
		asksLoginId: url.searchParams.get('identifiant') === '1'
	};
};

export const actions = {
	confirm: async ({ params, request, getClientAddress }) => {
		const token = privateLessonTokenSchema.safeParse(params.token);
		if (!token.success) return fail(410, { outcome: 'invalid' as const });
		await rateLimit(
			`student-email-confirm:${rateLimitSubject(getClientAddress())}`,
			MAX_PER_MINUTE,
			60_000
		);

		const typed = loginIdSchema.safeParse((await request.formData()).get('loginId') ?? '');
		const loginId = typed.success ? typed.data : '';

		const result = await confirmStudentEmail(
			createServiceRoleClient(),
			sendStudentEmailReplaced,
			token.data,
			loginId
		);
		if (result.ok) return { outcome: 'confirmed' as const, hasLoginId: result.loginId !== null };
		switch (result.reason) {
			case 'invalid':
			case 'blocked':
				return fail(410, { outcome: result.reason });
			case 'login_id_required':
			case 'wrong_login_id':
				return fail(400, { outcome: result.reason, asksLoginId: true });
			case 'server_error':
				return fail(500, { outcome: 'error' as const, asksLoginId: loginId !== '' });
		}
	}
} satisfies Actions;
