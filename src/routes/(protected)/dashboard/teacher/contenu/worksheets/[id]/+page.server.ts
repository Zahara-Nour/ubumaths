import type { PageServerLoad } from './$types';
import { redirect, error } from '@sveltejs/kit';
import { z } from 'zod';
import { fetchWorksheetCitations } from '#lib/server/worksheets/citations.ts';
import { listWorksheetStyles } from '#lib/server/worksheets/worksheet-styles.ts';
import { loadExerciseFilterOptions } from '#lib/server/exercise-filter-options.ts';
import { loadWorksheetVersionChoices } from '#lib/server/exercise-versions.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import { VERSION_PARAM, requestedVersionNumber } from '#lib/exercises/edited-version.ts';
import type { WorksheetVersionWithUsage } from '#lib/server/worksheets/worksheet-versions.ts';
import type { WorksheetTracksView } from '#lib/worksheets/worksheet-tracks.ts';

const logger = createServerLogger('dashboard/teacher/contenu/worksheets/[id]/+page.server');

// UUID validation schema
const uuidSchema = z.string().uuid();

/**
 * Load worksheet details with sections and exercises
 */
export const load: PageServerLoad = async ({ locals, params, fetch, url }) => {
	const { user } = await locals.safeGetSession();
	if (!user) {
		throw redirect(303, '/auth/login');
	}

	// Validate worksheet ID
	const idValidation = uuidSchema.safeParse(params.id);
	if (!idValidation.success) {
		throw error(400, 'ID de feuille invalide');
	}

	// Les versions de la fiche (ADR 0050) : laquelle afficher dépend de `?version=<numéro>`
	const versionsResponse = await fetch(`/api/worksheets/${params.id}/versions`);
	if (!versionsResponse.ok) {
		if (versionsResponse.status === 404) throw error(404, 'Fiche introuvable');
		if (versionsResponse.status === 403) throw error(403, 'Accès refusé');
		throw error(500, 'Erreur lors du chargement de la feuille');
	}
	const { versions } = (await versionsResponse.json()) as {
		versions: WorksheetVersionWithUsage[];
	};
	const requested = requestedVersionNumber(url.searchParams);
	const editedVersion =
		requested === null ? versions.at(-1) : versions.find((version) => version.number === requested);
	if (!editedVersion) {
		throw error(
			404,
			url.searchParams.has(VERSION_PARAM) ? 'Version de fiche introuvable' : 'Fiche introuvable'
		);
	}

	// Les lectures sont indépendantes : les enchaîner faisait payer un
	// aller-retour de plus à chaque ouverture de fiche.
	const [response, citations, versionChoices, tracks] = await Promise.all([
		fetch(`/api/worksheets/${params.id}?version=${editedVersion.id}`),
		fetchWorksheetCitations(locals.supabase, idValidation.data),
		// Versions des exercices de la fiche (ADR 0044 point 6) : ici plutôt que dans l'API
		// partagée, pour la même raison que `citations` ci-dessous. Illisibles : la fiche reste
		// éditable, sans le menu des versions.
		loadWorksheetVersionChoices(locals.supabase, idValidation.data, editedVersion.id).catch(
			(cause: unknown) => {
				logger.error('Versions des exercices illisibles :', cause);
				return { active_assignments: 0, lines: {} };
			}
		),
		// Déclinaisons de la fiche et exercices réservés de la version (ADR 0050, 2b-2). Illisibles :
		// la fiche reste éditable, sans carte ni pastilles
		fetch(`/api/worksheets/${params.id}/tracks?version=${editedVersion.id}`).then(
			async (tracksResponse) => {
				if (tracksResponse.ok) return (await tracksResponse.json()) as WorksheetTracksView;
				logger.error('Déclinaisons illisibles :', tracksResponse.status);
				return null;
			}
		)
	]);

	if (!response.ok) {
		if (response.status === 404) {
			throw error(404, 'Fiche introuvable');
		}
		if (response.status === 403) {
			throw error(403, 'Accès refusé');
		}
		throw error(500, 'Erreur lors du chargement de la feuille');
	}

	const data = await response.json();

	// Les styles de l'AUTEUR de la fiche : l'admin qui ouvre la fiche du prof
	// voit le style qu'elle porte, comme le PDF.
	const [styles, filterOptions] = await Promise.all([
		listWorksheetStyles(locals.supabase, data.worksheet.created_by),
		// Listes des filtres du sélecteur d'exercices (ADR 0058) ; leur arbre des notions
		// sert aussi aux notions de la fiche (ADR 0041)
		loadExerciseFilterOptions(locals.supabase)
	]);

	return {
		worksheet: data.worksheet,
		// Les séances qui citent cette fiche PAR NUMÉRO d'exercice.
		//
		// Chargé ici plutôt qu'ajouté à `/api/worksheets/[id]` : cet avertissement
		// ne concerne que la page d'édition, et la réponse de l'API est partagée
		// avec d'autres consommateurs — dont un schéma Zod qui laisserait tomber le
		// champ en silence.
		citations,
		versionChoices,
		// Versions de la fiche et celle affichée (ADR 0050)
		worksheetVersions: versions,
		editedVersionId: editedVersion.id,
		tracks,
		// Le menu « Style » : ceux de Chiphre, puis ceux du prof (lot 3b)
		styles,
		nodes: filterOptions.nodes,
		filterOptions,
		user
	};
};
