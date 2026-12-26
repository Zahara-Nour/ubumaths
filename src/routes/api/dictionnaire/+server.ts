/**
 * GET /api/dictionnaire — les entrées visibles du dictionnaire (ADR 0022)
 *
 * Public, comme l'était le fichier du dictionnaire envoyé au navigateur. La
 * réponse est la même pour tous : mise en cache par le navigateur (1 min) et
 * par le CDN (90 s), au plus 4 minutes de retard en tout avec la mémoire du
 * serveur. `?frais` : relecture de la base, pour le prof seulement (sinon
 * ignoré : n'importe qui ne doit pas pouvoir faire relire la base à volonté).
 */

import type { RequestHandler } from './$types';
import {
	DICTIONARY_EDITOR_CACHE,
	DICTIONARY_PUBLIC_CACHE,
	isDictionaryEditor,
	loadDictionary
} from '#lib/server/dictionary/load.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/dictionnaire/+server');

export const GET: RequestHandler = async ({ locals, url, setHeaders }) => {
	const fresh = url.searchParams.has('frais') && isDictionaryEditor(locals);
	let entries;
	try {
		entries = await loadDictionary(locals.supabase, { fresh });
	} catch (cause) {
		logger.error('[dictionnaire] lecture impossible', cause);
		return Response.json({ message: 'Dictionnaire indisponible' }, { status: 503 });
	}
	setHeaders({ 'cache-control': fresh ? DICTIONARY_EDITOR_CACHE : DICTIONARY_PUBLIC_CACHE });
	return Response.json(entries);
};
