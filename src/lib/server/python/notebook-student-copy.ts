/**
 * Copie de l'élève d'un carnet assigné non verrouillé (V265).
 *
 * Décisions de David (2026-12-18) : à l'ouverture d'un carnet assigné dont
 * l'assignation n'est pas en lecture seule, l'élève travaille dans une copie
 * enregistrée à lui — créée la première fois, retrouvée ensuite. Le lien vers
 * le carnet d'origine est `python_notebooks.source_notebook_id`, unique par
 * élève et carnet d'origine. La copie compte dans la limite de 50 carnets.
 *
 * Les identifiants de cellules sont gardés tels quels : les vérifications
 * faites dans la copie s'enregistrent sous le carnet d'origine, rangées par
 * `cell_id` (suivi du prof, `python-notebook/[id]/results`).
 *
 * Aucun droit nouveau : l'insertion passe par le client de l'élève, sous la
 * RLS « Users can insert own notebooks with limit ».
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database, Json } from '#lib/types/database.ts';
import { toJson } from '#lib/types/database-helpers.ts';
import { asNotebookContent, type NotebookContent } from '#lib/types/notebook.ts';

// Types

export interface OriginNotebook {
	id: string;
	title: string;
	description: string | null;
	content: Json;
}

export type StudentCopyResult = { kind: 'copy'; id: string } | { kind: 'limit' };

// Constantes

/** Même limite que la policy d'insertion et le trigger `check_python_notebooks_limit`. */
export const MAX_NOTEBOOKS_PER_USER = 50;

/** Code Postgres d'une violation d'unicité (deux ouvertures simultanées). */
const UNIQUE_VIOLATION = '23505';

// Functions

/**
 * Contenu de la copie : les cellules telles quelles (mêmes identifiants), les
 * dates du carnet remises à maintenant (la route d'enregistrement les exige).
 */
function copyContent(origin: OriginNotebook): NotebookContent {
	const source = asNotebookContent(origin.content);
	if (!source) throw new Error('Contenu du carnet d’origine illisible');
	const now = new Date().toISOString();
	return {
		...source,
		metadata: { ...source.metadata, title: origin.title, created_at: now, updated_at: now }
	};
}

async function findCopy(
	supabase: SupabaseClient<Database>,
	studentId: string,
	originId: string
): Promise<string | null> {
	const { data, error } = await supabase
		.from('python_notebooks')
		.select('id')
		.eq('author_id', studentId)
		.eq('source_notebook_id', originId)
		.maybeSingle();
	if (error) throw new Error(`Recherche de la copie impossible : ${error.message}`);
	return data?.id ?? null;
}

/**
 * Retrouve la copie de l'élève, ou la crée. Rend `limit` si l'élève a déjà
 * ses 50 carnets (rien n'est créé). Lève une erreur sur une panne de la base.
 */
export async function findOrCreateStudentCopy(
	supabase: SupabaseClient<Database>,
	studentId: string,
	origin: OriginNotebook
): Promise<StudentCopyResult> {
	const existing = await findCopy(supabase, studentId, origin.id);
	if (existing) return { kind: 'copy', id: existing };

	const { count, error: countError } = await supabase
		.from('python_notebooks')
		.select('id', { count: 'exact', head: true })
		.eq('author_id', studentId);
	if (countError) throw new Error(`Comptage des carnets impossible : ${countError.message}`);
	if ((count ?? 0) >= MAX_NOTEBOOKS_PER_USER) return { kind: 'limit' };

	const content = copyContent(origin);
	const { data: inserted, error: insertError } = await supabase
		.from('python_notebooks')
		.insert({
			title: origin.title,
			description: origin.description,
			content: toJson(content),
			author_id: studentId,
			source_notebook_id: origin.id,
			is_public: false,
			is_template: false
		})
		.select('id')
		.single();

	if (insertError) {
		// Deux ouvertures simultanées : l'autre a créé la copie, on la reprend.
		if (insertError.code === UNIQUE_VIOLATION) {
			const raced = await findCopy(supabase, studentId, origin.id);
			if (raced) return { kind: 'copy', id: raced };
		}
		throw new Error(`Création de la copie impossible : ${insertError.message}`);
	}

	return { kind: 'copy', id: inserted.id };
}
