/**
 * Page du dictionnaire, dans « Mes contenus » du prof (ADR 0022, comportements 5 à 9 ;
 * écart D43) : toutes les
 * entrées, masquées comprises. Les enregistrements passent par
 * `/api/teacher/dictionnaire`, qui vérifie les règles de cohérence.
 */

import { error } from '@sveltejs/kit';
import type { PageServerLoad } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { loadEditorDictionary } from '#lib/server/dictionary/editor.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger(
	'(protected)/dashboard/teacher/contenu/dictionnaire/+page.server'
);

export const load: PageServerLoad = async ({ locals }) => {
	await requireRole(locals, 'teacher');
	const supabase = locals.supabase;
	try {
		return { rows: await loadEditorDictionary(supabase) };
	} catch (cause) {
		logger.error('[dictionnaire] lecture du prof impossible', cause);
		throw error(503, 'Dictionnaire indisponible');
	}
};
