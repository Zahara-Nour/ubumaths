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

/**
 * Refus de l'insertion par la limite de 50 : la policy (`42501`) ou le trigger
 * `check_python_notebooks_limit` (`P0001`), quand un carnet est créé entre le
 * comptage et l'insertion.
 */
const LIMIT_CODES: ReadonlySet<string> = new Set(['42501', 'P0001']);

export interface AssignmentAccess {
	/** Le carnet est assigné à l'élève (RLS : classe active). */
	assigned: boolean;
	/** Au moins une de ses assignations est en lecture seule. */
	readonly: boolean;
}

// Functions

/**
 * Contenu de la copie : les cellules telles quelles (mêmes identifiants), les
 * dates du carnet remises à maintenant (la route d'enregistrement les exige).
 */
export function copyContent(origin: OriginNotebook): NotebookContent {
	const source = asNotebookContent(origin.content);
	if (!source) throw new Error('Contenu du carnet d’origine illisible');
	const now = new Date().toISOString();
	return {
		...source,
		metadata: { ...source.metadata, title: origin.title, created_at: now, updated_at: now }
	};
}

/**
 * Assignations du carnet visibles par l'élève (la RLS ne lui rend que celles
 * de ses classes actives). Plusieurs assignations : lecture seule dès qu'une
 * l'est (repli fermé, l'ordre de lecture ne décide plus) ; `readonly` NULL =
 * modifiable, le défaut de la fonctionnalité.
 */
export async function readAssignmentAccess(
	supabase: SupabaseClient<Database>,
	notebookId: string
): Promise<AssignmentAccess> {
	const { data, error } = await supabase
		.from('python_notebook_assignments')
		.select('readonly')
		.eq('notebook_id', notebookId);
	if (error) throw new Error(`Lecture des assignations impossible : ${error.message}`);
	const rows = data ?? [];
	return {
		assigned: rows.length > 0,
		readonly: rows.some((row) => row.readonly === true)
	};
}

/** La copie de l'élève, sans rien créer (`null` s'il n'en a pas). */
export async function findStudentCopy(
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
	const existing = await findStudentCopy(supabase, studentId, origin.id);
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
			const raced = await findStudentCopy(supabase, studentId, origin.id);
			if (raced) return { kind: 'copy', id: raced };
		}
		// Un carnet créé entre le comptage et l'insertion : la limite est atteinte.
		if (LIMIT_CODES.has(insertError.code)) return { kind: 'limit' };
		throw new Error(`Création de la copie impossible : ${insertError.message}`);
	}

	return { kind: 'copy', id: inserted.id };
}
