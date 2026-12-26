/**
 * /blocs/exercices — exercices Blocs publics (journal `blockly-playground`, PR 2c). Ouvert sans
 * compte ; filtre par niveau (`?niveau=`). Un prof voit aussi « Nouvel exercice » et « Mes
 * exercices ».
 */
import { z } from 'zod';

import { estProf, lireListe } from '#lib/server/blockly-exercises-pages.ts';
import { NIVEAUX_EXERCICE } from '#lib/shared/blockly/exercices/formulaire.ts';

import type { PageServerLoad } from './$types';

// ============================================================================
// CONSTANTES
// ============================================================================

/** Au-delà, la page le dit (pas de pagination tant qu'il y en a peu). */
const EXERCICES_MONTRES = 100;

const parametresSchema = z.object({ niveau: z.enum(NIVEAUX_EXERCICE).optional().catch(undefined) });

// ============================================================================
// LOAD
// ============================================================================

export const load: PageServerLoad = async ({ fetch, locals, url }) => {
	const { niveau } = parametresSchema.parse({
		niveau: url.searchParams.get('niveau') ?? undefined
	});
	const parametres = new URLSearchParams({ limit: String(EXERCICES_MONTRES) });
	if (niveau) parametres.set('level', niveau);

	const [{ exercices, total }, prof] = await Promise.all([
		lireListe(fetch, parametres),
		estProf(locals)
	]);
	return { exercices, total, niveau: niveau ?? null, prof };
};
