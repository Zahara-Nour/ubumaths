/**
 * /api/blockly-exercises — exercices Blocs
 *
 * GET  : exercices publics non archivés (anon compris) ; `?mine=true` : ceux du prof connecté
 *        (publics ou non) non archivés, `&archived=true` : ses archivés.
 * POST : un prof crée un exercice ; refusé si sa solution ne réussit pas ses propres cas.
 *
 * Accès : `src/lib/server/blockly-exercises.ts` (la RLS fait la frontière, l'API n'élargit rien).
 */
import { error } from '@sveltejs/kit';

import {
	COLONNES_EXERCICE,
	CORPS_EXERCICE_MAX,
	enregistrerExercice,
	exerciceBlocsSchema,
	lireCorpsJson,
	listeSchema,
	messageZod
} from '#lib/server/blockly-exercises.ts';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { problemesDeLaSolution } from '#lib/shared/blockly/exercices/verification.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

import type { RequestHandler } from './$types';

// ============================================================================
// CONSTANTES
// ============================================================================

const logger = createServerLogger('api/blockly-exercises/+server');

/** Liste : sans le programme de départ (lourd), ni l'auteur (un identifiant de prof). */
const COLONNES_LISTE = 'id, title, level, is_public, archived_at, created_at, updated_at';

/** PostgREST : `offset` au-delà du total, avec `count: 'exact'` (416). */
const HORS_DU_TOTAL = 'PGRST103';

// ============================================================================
// HANDLERS
// ============================================================================

export const GET: RequestHandler = async ({ locals, url }) => {
	const requete = listeSchema.safeParse(Object.fromEntries(url.searchParams));
	if (!requete.success) {
		throw error(400, `Paramètres invalides : ${messageZod(requete.error.issues)}`);
	}
	const { mine, archived, level, limit, offset } = requete.data;

	let query = locals.supabase.from('blockly_exercises').select(COLONNES_LISTE, { count: 'exact' });
	if (mine === 'true') {
		const { user } = await requireRole(locals, 'teacher');
		query = query.eq('author_id', user.id);
		query =
			archived === 'true' ? query.not('archived_at', 'is', null) : query.is('archived_at', null);
	} else {
		// Un exercice public archivé sort de la liste ; son lien direct reste ouvert (Q2).
		query = query.eq('is_public', true).is('archived_at', null);
	}
	if (level) query = query.eq('level', level);

	const {
		data,
		error: erreur,
		count
	} = await query
		.order('updated_at', { ascending: false })
		.order('id', { ascending: true })
		.range(offset, offset + limit - 1);
	if (erreur?.code === HORS_DU_TOTAL) {
		return Response.json({ exercices: [], total: count ?? 0, limit, offset });
	}
	if (erreur) {
		logger.error('Lecture des exercices Blocs impossible :', erreur);
		throw error(500, 'Impossible de charger les exercices');
	}
	return Response.json({ exercices: data ?? [], total: count ?? 0, limit, offset });
};

export const POST: RequestHandler = async ({ locals, request }) => {
	await requireRole(locals, 'teacher');
	const corps = exerciceBlocsSchema.safeParse(await lireCorpsJson(request, CORPS_EXERCICE_MAX));
	if (!corps.success) throw error(400, messageZod(corps.error.issues));
	const saisi = corps.data;

	const problemes = problemesDeLaSolution({
		configuration: saisi.configuration,
		depart: saisi.starter,
		solution: saisi.solution
	});
	if (problemes.length > 0) {
		return Response.json(
			{ message: 'La solution ne réussit pas ses propres cas.', problemes },
			{ status: 400 }
		);
	}

	// Exercice et solution d'un coup (une transaction, sous la RLS du prof)
	const ecrit = await enregistrerExercice(locals.supabase, saisi);
	if (!ecrit.ok) {
		if (ecrit.status === 500)
			logger.error('Création d’un exercice Blocs impossible :', ecrit.cause);
		throw error(ecrit.status, 'Impossible de créer l’exercice');
	}

	const { data: exercice, error: erreur } = await locals.supabase
		.from('blockly_exercises')
		.select(COLONNES_EXERCICE)
		.eq('id', ecrit.id)
		.single();
	if (erreur) {
		logger.error('Exercice Blocs créé mais illisible :', erreur);
		throw error(500, 'Exercice créé, mais impossible de le relire');
	}

	return Response.json(
		{ exercice: { ...exercice, solution: saisi.solution, configuration: saisi.configuration } },
		{ status: 201 }
	);
};
