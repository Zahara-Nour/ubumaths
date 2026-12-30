/**
 * Contenu d'une image d'une banque, pour la sauvegarde (admin)
 *
 * GET `?bank=exercises|questions&path=<chemin dans le compartiment>`
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { z } from 'zod';
import { requireBackupAdmin } from '#lib/server/admin/backup-access.ts';
import {
	downloadBankImage,
	imageBankSchema,
	storedPathSchema
} from '#lib/server/admin/backup-images.ts';

const fileQuerySchema = z.object({ bank: imageBankSchema, path: storedPathSchema });

export const GET: RequestHandler = async ({ url, locals }) => {
	const { supabase } = await requireBackupAdmin(locals);

	const query = fileQuerySchema.safeParse({
		bank: url.searchParams.get('bank'),
		path: url.searchParams.get('path')
	});
	if (!query.success) throw error(400, query.error.issues[0].message);

	const image = await downloadBankImage(supabase, query.data.bank, query.data.path);
	if (!image) throw error(404, 'Image introuvable');

	return new Response(image.blob.stream(), {
		headers: {
			'Content-Type': image.contentType,
			// Jamais interprétée par le navigateur : elle part dans l'archive
			'Content-Disposition': 'attachment',
			'X-Content-Type-Options': 'nosniff',
			'Cache-Control': 'no-store'
		}
	});
};
