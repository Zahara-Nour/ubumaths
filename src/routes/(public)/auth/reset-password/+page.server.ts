/**
 * Password Reset Request - Server Actions
 *
 * FLOW:
 * 1. User enters their email address — or a child's login id (`noelie42`)
 * 2. Server sends password reset email via Supabase
 * 3. User receives email with reset link pointing to /auth/update-password
 * 4. User clicks link and is taken to password update page
 *
 * CHILD ACCOUNT (PR 3): the account address is fictitious. The link goes to the student's own
 * confirmed address if there is one (typed here, or reached through the login id), otherwise to
 * the parent's CONFIRMED address, sent by Brevo; it opens /auth/reset-password/parent, which changes the
 * password without logging the parent in (`#lib/server/child-password.ts`).
 *
 * SECURITY:
 * - Server-side processing ensures email sending is secure
 * - Rate limiting is handled by Supabase
 * - We don't reveal if an email exists or not (prevents user enumeration)
 */
import { fail } from '@sveltejs/kit';
import type { Actions } from './$types';
import { createServerLogger } from '#lib/utils/logger.ts';
import { requestPasswordResetSchema } from '#lib/server/validation/auth.ts';
import { isChildAccountEmail } from '#lib/utils/child-account.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { createChildResetToken, findChildResetTarget } from '#lib/server/child-password.ts';
import { sendChildPasswordResetEmail } from '#lib/server/email/brevo.ts';
import { resolveLoginEmail } from '#lib/server/student-email.ts';
import { waitForResponseFloor } from '#lib/server/response-floor.ts';
import { runAfterResponse } from '#lib/server/after-response.ts';
import {
	checkPasswordResetRateLimitByEmail,
	checkPasswordResetRateLimitByIP
} from '#lib/server/rateLimiter.ts';

const logger = createServerLogger('auth/reset-password/+page.server.ts');

/**
 * Durée plancher de la réponse neutre : le chemin de l'enfant à parent confirmé (jeton +
 * Brevo) est plus lent que les autres ; sans plancher, le temps trahirait l'existence d'un
 * tel enfant (audit de la PR 3, F-a).
 */
const RESPONSE_FLOOR_MS = 2000;

/** Generic success — never reveals whether the account exists (anti-enumeration). */
const GENERIC_SUCCESS = {
	success: true as const,
	message:
		'Si un compte existe avec cette adresse ou cet identifiant, un lien pour choisir un nouveau mot de passe va être envoyé.'
};

/** Lien à l'élève (adresse confirmée), sinon au parent ; rien si aucune n'est confirmée. */
async function sendChildResetLink(childEmail: string): Promise<void> {
	const service = createServiceRoleClient();
	const target = await findChildResetTarget(service, childEmail);
	if (!target.ok) {
		logger.info('Child password reset skipped:', target.reason);
		return;
	}
	const token = await createChildResetToken(service, target.userId);
	if (!token) return;
	// L'adresse a pu être retirée ou changée pendant ce temps : le lien n'y part plus.
	const still = await findChildResetTarget(service, childEmail);
	if (!still.ok || still.email !== target.email) return;
	const sent = await sendChildPasswordResetEmail(target.email, {
		childFirstname: target.firstname,
		loginId: target.loginId,
		userId: target.userId,
		token,
		recipient: target.recipient
	});
	if (!sent.success) logger.error('Child password reset email not sent:', sent.error);
}

export const actions = {
	/**
	 * Request password reset action
	 *
	 * Sends a password reset email to the user
	 */
	resetPassword: async ({ request, locals: { supabase }, url, getClientAddress }) => {
		// SECURITY (finding H7): validate with Zod and rate-limit BEFORE calling the
		// mailer — otherwise this is an unauthenticated email-bomb / Brevo-quota drain.
		const formData = await request.formData();
		const rawEmail = String(formData.get('email') ?? '');
		const validation = requestPasswordResetSchema.safeParse({ email: rawEmail });
		if (!validation.success) {
			return fail(400, { error: validation.error.issues[0].message, email: rawEmail });
		}
		const startedAt = Date.now();

		// If rate-limited, return the SAME generic success (don't leak the limit state
		// or the account's existence) but skip sending.
		const ipLimit = await checkPasswordResetRateLimitByIP(getClientAddress());
		// Adresse personnelle d'un compte à identifiant → adresse du compte : même chemin et même
		// compteur que l'identifiant (la réponse, neutre, ne montre jamais qu'il est atteint).
		// Après la limite par IP : pas de lecture en base sans plafond.
		const email = ipLimit.allowed
			? await resolveLoginEmail(createServiceRoleClient, validation.data.email)
			: validation.data.email;
		if (!ipLimit.allowed || !(await checkPasswordResetRateLimitByEmail(email)).allowed) {
			logger.warn('Password reset rate limited');
			await waitForResponseFloor(startedAt, RESPONSE_FLOOR_MS);
			return GENERIC_SUCCESS;
		}

		// L'adresse d'un enfant inscrit par son parent est fictive : GoTrue y enverrait le
		// lien pour rien. Le lien part à l'élève ou au parent, si l'adresse est confirmée. Même
		// réponse neutre dans tous les cas (pas d'énumération). L'envoi part APRÈS la
		// réponse : un Brevo lent ne dépasse plus le plancher, le temps ne dit rien.
		if (isChildAccountEmail(email)) {
			runAfterResponse(sendChildResetLink(email), 'lien de mot de passe');
			await waitForResponseFloor(startedAt, RESPONSE_FLOOR_MS);
			return GENERIC_SUCCESS;
		}

		// Send password reset email
		// The redirectTo URL is where the user will land after clicking the link
		const redirectTo = `${url.origin}/auth/update-password`;

		logger.info('Sending password reset email');

		const { error } = await supabase.auth.resetPasswordForEmail(email, {
			redirectTo
		});

		if (error) {
			logger.error('Password reset error:', error.message);
			// Don't reveal if the email exists or not for security
			// Return generic success message
		}

		// Always return success to prevent user enumeration
		// (Don't tell attackers if an email exists in the system)
		logger.info('Password reset email sent (or email not found)');
		await waitForResponseFloor(startedAt, RESPONSE_FLOOR_MS);
		return GENERIC_SUCCESS;
	}
} satisfies Actions;
