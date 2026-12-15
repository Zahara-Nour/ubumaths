/**
 * GET /api/moderation/messages/[id]/attachments/[attachmentId]
 * =============================================================
 * Ouvre une pièce jointe du message du chat signalé (écart L143) : redirige vers un
 * lien signé d'une heure.
 * AUTH : prof ou admin, ET le message est signalé, ET la pièce jointe est la sienne
 * (décision de David du 2026-12-05 : message signalé seulement, jamais le contexte) ;
 * sinon 404, sans dire si la pièce jointe existe.
 * Voir `src/lib/server/moderation-attachments.ts`.
 */
import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { validateUuidParam } from '#lib/server/validation/params.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { getReportedAttachmentDownloadUrl } from '#lib/server/moderation-attachments.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import { toBrowserAddress } from '#lib/utils/supabase-address.ts';

const logger = createServerLogger(
	'api/moderation/messages/[id]/attachments/[attachmentId]/+server'
);

export const GET: RequestHandler = async ({ params, locals }) => {
	await requireRoles(locals, ['teacher', 'admin']);
	const messageId = validateUuidParam(params.id, 'id');
	const attachmentId = validateUuidParam(params.attachmentId, 'attachmentId');

	let url: string | null;
	try {
		url = await getReportedAttachmentDownloadUrl(
			createServiceRoleClient(),
			messageId,
			attachmentId
		);
	} catch (err) {
		logger.error('[modération] Pièce jointe illisible :', err);
		throw error(500, 'Pièce jointe indisponible');
	}
	if (!url) {
		throw error(404, 'Pièce jointe introuvable');
	}
	// Le lien porte un jeton d'une heure : jamais de cache partagé ni de Referer.
	return new Response(null, {
		status: 303,
		headers: {
			// En dev sur la base locale : par le relais du serveur de dev (inchangé en prod)
			location: toBrowserAddress(url),
			'cache-control': 'private, no-store',
			'referrer-policy': 'no-referrer'
		}
	});
};
