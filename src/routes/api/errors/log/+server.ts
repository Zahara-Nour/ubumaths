/**
 * API Route: POST /api/errors/log
 * Log a new error (from client or server)
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { logError, type LogErrorData } from '#lib/server/errorMonitoring.ts';
import { logErrorSchema } from '#lib/server/validation/errors.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { rateLimitSubject } from '#lib/server/rate-limit-subject.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/errors/log/+server');

export const POST: RequestHandler = async ({ request, locals, getClientAddress }) => {
	try {
		// ✅ SECURITY: Rate limit by IP to prevent DoS (IPv6 : par préfixe /64, L152)
		await rateLimit(`error-log:${rateLimitSubject(getClientAddress())}`, 20, 60000); // 20 / min

		// ✅ SECURITY: Validate input with Zod
		// Corps illisible → null, que Zod refuse (400), au lieu d'une SyntaxError (500)
		const bodyRaw: unknown = await request.json().catch(() => null);
		const validation = logErrorSchema.safeParse(bodyRaw);

		if (!validation.success) {
			throw error(400, validation.error.issues[0].message);
		}

		const errorData = validation.data as LogErrorData;

		// Get user context if session exists
		const { user } = await locals.safeGetSession();

		// Une erreur « critical » alerte les admins en urgence : seul un compte approuvé
		// peut la déclencher. L'inscription est ouverte et un compte en attente garde
		// l'accès à cette route : sans approbation, l'erreur est gardée en « error ».
		if (locals.profile?.status !== 'approved' && errorData.severity === 'critical') {
			errorData.severity = 'error';
		}
		// Rôle déjà lu par le hook (`locals.profile`) : pas de second appel à la base
		// pour chaque erreur reçue (écart L213, charge pendant un ralentissement)
		const userContext: Pick<LogErrorData, 'user_id' | 'user_role'> = {};
		if (user?.id) {
			userContext.user_id = user.id;
			if (locals.profile?.id === user.id) userContext.user_role = locals.profile.role;
		}

		// Merge error data with user context
		const completeErrorData: LogErrorData = {
			...errorData,
			...userContext
		};

		// Log the error
		const result = await logError(locals.supabase, completeErrorData);

		if (!result.success) {
			logger.error('Failed to log error:', result.error);
			throw error(500, result.error || 'Failed to log error');
		}

		return Response.json({ success: true, id: result.id });
	} catch (err) {
		// If this is already a SvelteKit error, rethrow it
		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}

		logger.error('Error in /api/errors/log:', err);
		throw error(500, 'Internal server error');
	}
};
