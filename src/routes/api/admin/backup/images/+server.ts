/**
 * Images des banques dans la sauvegarde (admin)
 *
 * - GET `?bank=exercises|questions` : la liste des fichiers du compartiment
 * - POST (formulaire : `confirm`, `bank`, `path`, `file`) : remet une image absente ; une image
 *   déjà présente n'est pas touchée
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { z } from 'zod';
import { requireBackupAdmin } from '#lib/server/admin/backup-access.ts';
import { assertTypedConfirmation } from '#lib/server/confirmAction.ts';
import {
	ImageRefusal,
	imageBankSchema,
	imagePathSchema,
	listBankImages,
	restoreBankImage
} from '#lib/server/admin/backup-images.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/admin/backup/images/+server');

const RESTORE_CONFIRM_KEYWORD = 'RESTAURER';

const HARD_LIMIT_BYTES = 10 * 1024 * 1024;

const listQuerySchema = z.object({ bank: imageBankSchema });

const restoreFieldsSchema = z.object({
	confirm: z.string().max(50),
	bank: imageBankSchema,
	path: imagePathSchema
});

export const GET: RequestHandler = async ({ url, locals }) => {
	const { supabase } = await requireBackupAdmin(locals);

	const query = listQuerySchema.safeParse({ bank: url.searchParams.get('bank') });
	if (!query.success) throw error(400, 'Banque inconnue');

	try {
		return Response.json({ images: await listBankImages(supabase, query.data.bank) });
	} catch (err) {
		logger.error('Liste des images :', err);
		throw error(500, 'Impossible de lister les images');
	}
};

export const POST: RequestHandler = async ({ request, locals }) => {
	const { supabase } = await requireBackupAdmin(locals);

	let form: FormData;
	try {
		form = await request.formData();
	} catch {
		throw error(400, 'Formulaire illisible');
	}
	const fields = restoreFieldsSchema.safeParse({
		confirm: form.get('confirm'),
		bank: form.get('bank'),
		path: form.get('path')
	});
	if (!fields.success) throw error(400, fields.error.issues[0].message);

	assertTypedConfirmation(fields.data.confirm, RESTORE_CONFIRM_KEYWORD);

	const file = form.get('file');
	if (!(file instanceof File)) throw error(400, 'Image manquante');
	// Au-delà, l'hébergeur a déjà refusé la requête ; la borne exacte est dans `restoreBankImage`
	if (file.size > HARD_LIMIT_BYTES) throw error(413, 'Image trop lourde');

	const bytes = new Uint8Array(await file.arrayBuffer());
	try {
		const outcome = await restoreBankImage(supabase, fields.data.bank, fields.data.path, bytes);
		return Response.json({ outcome });
	} catch (err) {
		if (err instanceof ImageRefusal) throw error(422, err.message);
		logger.error(`Image ${fields.data.path} non remise :`, err);
		throw error(500, 'Image non remise : écriture impossible');
	}
};
