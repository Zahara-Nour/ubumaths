/**
 * Le contenu des lignes d'une fiche, lu par le SERVEUR pour un élève ou un visiteur
 * ================================================================================
 *
 * Le contenu d'une version porte l'énoncé ET la correction. Un élève n'a pas à lire la correction
 * avant sa libération : la base ne doit donc pas lui ouvrir la version, et le serveur la lit à sa
 * place, puis n'envoie que ce que `correction-visibility.ts` autorise.
 *
 * ⚠️ Client service : AUCUNE règle d'accès ne s'applique ici. L'appelant n'y passe que des lignes
 * de fiche déjà obtenues avec les droits de la personne (lecture sous sa RLS, ou fonction de lien
 * de partage), jamais un identifiant venu de la requête.
 *
 * @module server/worksheets/line-contents
 */

import { withLineVersion, WORKSHEET_LINE_VERSION } from '#lib/server/exercise-versions.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import type { ExerciseVersionContent } from '#lib/types/database-helpers.ts';

/** Lignes par requête : la liste part dans l'adresse, dont la longueur est bornée */
const LINES_PER_QUERY = 100;

/**
 * Le contenu de la version de chaque ligne (`worksheet_exercises.id`). Une ligne sans contenu
 * lisible est une panne, pas une fiche vide : erreur.
 */
export async function fetchLineContents(
	lineIds: readonly string[]
): Promise<Map<string, ExerciseVersionContent>> {
	const contents = new Map<string, ExerciseVersionContent>();
	const ids = [...new Set(lineIds)];
	if (ids.length === 0) return contents;

	const service = createServiceRoleClient();
	for (let start = 0; start < ids.length; start += LINES_PER_QUERY) {
		const { data, error } = await service
			.from('worksheet_exercises')
			.select(`id, ${WORKSHEET_LINE_VERSION}`)
			.in('id', ids.slice(start, start + LINES_PER_QUERY));
		if (error) throw new Error(`Contenu des lignes illisible : ${error.message}`);
		for (const line of data ?? []) {
			if (line.version) contents.set(line.id, line.version);
		}
	}
	const missing = ids.filter((id) => !contents.has(id));
	if (missing.length > 0) {
		throw new Error(`Lignes de fiche sans contenu lisible : ${missing.join(', ')}`);
	}
	return contents;
}

/**
 * Des lignes lues avec `exercise:exercises(…)` sous les droits de la personne, chacune avec le
 * contenu de SA version (ADR 0044). Une ligne dont l'exercice est illisible reste sans contenu.
 */
export async function withLineContents<L extends { id: string; exercise: object | null }>(
	lines: readonly L[]
) {
	const contents = await fetchLineContents(
		lines.filter((line) => line.exercise !== null).map((line) => line.id)
	);
	return lines.map((line) => withLineVersion({ ...line, version: contents.get(line.id) ?? null }));
}
