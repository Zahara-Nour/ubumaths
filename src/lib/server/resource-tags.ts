/**
 * Unified tag junction — the single source of truth.
 *
 * `resource_tags` (migration 20260908130000) replaces three shapes that used to
 * coexist: `exercise_tags`, `python_exercise_tags`, and the free-form
 * `tags text[]` columns of constructions, worksheets and parody evaluations.
 *
 * Since this module became the source rather than a mirror, failures are NO
 * LONGER swallowed: a tag that fails to save must fail visibly, because it is
 * now the only place the tag exists. The previous silence was defensible while
 * nothing read the table; it would be data loss now.
 *
 * The old shapes still exist in the database — dropping them is a destructive
 * migration, handled separately — but nothing reads or writes them any more.
 *
 * @module server/resource-tags
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { ResourceKind } from '#lib/resources/kinds.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/resource-tags');

type SB = SupabaseClient<Database>;

/**
 * Kinds `resource_tags` accepts, beyond the five addressable resource kinds.
 * These have tags but no page of their own yet — they are taggable, not
 * addressable.
 */
export type TaggableKind =
	| ResourceKind
	| 'python_exercise'
	| 'construction'
	| 'worksheet'
	| 'parody_evaluation'
	| 'geometry_figure';

/** Les types que `resource_tags` accepte, pour valider une entrée non fiable. */
export const TAGGABLE_KINDS = [
	'exercise',
	'question',
	'assessment',
	'chapter',
	'document',
	'python_exercise',
	'construction',
	'worksheet',
	'parody_evaluation',
	// Figures géométriques stockées (ADR 0027) : étiquetables ; la citation dans
	// le cahier (type de ressource adressable) viendra au lot 2
	'geometry_figure'
] as const;

/** Garde de type pour un `kind` venant d'un paramètre d'URL. */
export function isTaggableKind(value: unknown): value is TaggableKind {
	return typeof value === 'string' && (TAGGABLE_KINDS as readonly string[]).includes(value);
}

/**
 * Resolve tag names against the unified `tags` catalogue, creating what is
 * missing.
 *
 * Delegated to the `resolve_tag_ids` SQL function rather than done here, because
 * uniqueness is enforced on the generated `slug` and the slug is only computable
 * in the database. Matching names client-side loses tags silently: a name whose
 * slug already exists under another spelling fails to insert, and a re-read by
 * `name` cannot find it — the row is stored under the other spelling.
 *
 * @throws when the resolution fails
 */
async function resolveUnifiedTagIds(supabase: SB, names: string[]): Promise<string[]> {
	const wanted = [...new Set(names.map((n) => n.trim()).filter(Boolean))];
	if (wanted.length === 0) return [];

	const { data, error } = await supabase.rpc('resolve_tag_ids', { p_names: wanted });

	if (error) {
		logger.error('[resource-tags] resolve_tag_ids failed', { message: error.message });
		// Une liste vide se lirait « aucun tag voulu » et ferait tout effacer (L251)
		throw error;
	}

	return (data ?? []).map((row) => row.id);
}

/**
 * Replace a resource's tags with the given names.
 *
 * Synchronises the whole set: what is absent from `tagNames` is removed, what is
 * new is added. Names are resolved (and created if needed) against the shared
 * catalogue, on their canonical slug.
 *
 * Names are resolved BEFORE anything is removed: if that fails, the existing tags
 * are left untouched.
 *
 * @throws when the resolution or the write fails — the caller must know, this is
 * the only copy
 */
export async function syncResourceTags(
	supabase: SB,
	kind: TaggableKind,
	resourceId: string,
	tagNames: string[]
): Promise<void> {
	const tagIds = await resolveUnifiedTagIds(supabase, tagNames);

	const { error: delErr } = await supabase
		.from('resource_tags')
		.delete()
		.eq('resource_kind', kind)
		.eq('resource_id', resourceId);

	if (delErr) {
		logger.error('[resource-tags] suppression impossible', {
			kind,
			resourceId,
			message: delErr.message
		});
		throw delErr;
	}

	if (tagIds.length === 0) return;

	const { error: upsertErr } = await supabase.from('resource_tags').upsert(
		tagIds.map((tag_id) => ({ resource_kind: kind, resource_id: resourceId, tag_id })),
		{ onConflict: 'resource_kind,resource_id,tag_id', ignoreDuplicates: true }
	);

	if (upsertErr) {
		logger.error('[resource-tags] écriture impossible', {
			kind,
			resourceId,
			message: upsertErr.message
		});
		throw upsertErr;
	}
}

/** Tables dont une ligne neuve s'annule si ses tags ne s'enregistrent pas */
type UndoableTable = 'worksheets' | 'constructions' | 'parody_evaluations';

/**
 * - `saved` : tags enregistrés ;
 * - `undone` : tags en échec, la ligne créée est supprimée ;
 * - `kept` : tags en échec, et la ligne n'a pas pu être supprimée.
 */
export type NewResourceTagsOutcome = 'saved' | 'undone' | 'kept';

/**
 * Enregistre les tags d'une ligne que la requête en cours VIENT de créer ; en cas
 * d'échec, supprime cette ligne. Sans cela, la ligne restait derrière une erreur et un
 * nouvel essai créait un doublon (L252). Ne lève pas : l'appelant répond selon l'issue.
 */
export async function tagNewResourceOrUndo(
	supabase: SB,
	kind: TaggableKind,
	table: UndoableTable,
	resourceId: string,
	tagNames: string[]
): Promise<NewResourceTagsOutcome> {
	try {
		await syncResourceTags(supabase, kind, resourceId, tagNames);
		return 'saved';
	} catch (cause) {
		logger.error('[resource-tags] tags non enregistrés, création annulée', {
			kind,
			resourceId,
			cause
		});
	}

	// Un refus RLS ne rend pas d'erreur : seule la ligne rendue prouve la suppression
	const { data: deleted, error } = await supabase
		.from(table)
		.delete()
		.eq('id', resourceId)
		.select('id');
	if (error || deleted?.length !== 1) {
		logger.error('[resource-tags] ligne sans tags non supprimée', { kind, resourceId, error });
		return 'kept';
	}
	return 'undone';
}

/**
 * The tag names attached to a resource, alphabetically.
 */
export async function fetchResourceTagNames(
	supabase: SB,
	kind: TaggableKind,
	resourceId: string
): Promise<string[]> {
	const { data, error } = await supabase
		.from('resource_tags')
		.select('tags(name)')
		.eq('resource_kind', kind)
		.eq('resource_id', resourceId);

	if (error) {
		logger.error('[resource-tags] lecture impossible', {
			kind,
			resourceId,
			message: error.message
		});
		throw error;
	}

	const names: string[] = [];
	for (const row of data ?? []) {
		const tag = (row as { tags: { name: string } | null }).tags;
		if (tag?.name) names.push(tag.name);
	}
	return names.sort();
}

/**
 * Tag names for MANY resources at once, keyed by resource id.
 *
 * The per-resource `fetchResourceTagNames` would issue one query per row on a
 * listing page — the classic N+1. Lists must use this instead.
 *
 * Resources without tags are simply absent from the map; callers should default
 * to an empty array rather than expecting a key.
 */
export async function fetchTagNamesForResources(
	supabase: SB,
	kind: TaggableKind,
	resourceIds: string[]
): Promise<Map<string, string[]>> {
	const byResource = new Map<string, string[]>();
	if (resourceIds.length === 0) return byResource;

	const { data, error } = await supabase
		.from('resource_tags')
		.select('resource_id, tags(name)')
		.eq('resource_kind', kind)
		.in('resource_id', resourceIds);

	if (error) {
		logger.error('[resource-tags] lecture groupée impossible', { kind, message: error.message });
		throw error;
	}

	for (const row of data ?? []) {
		const typed = row as { resource_id: string; tags: { name: string } | null };
		if (!typed.tags?.name) continue;
		const names = byResource.get(typed.resource_id) ?? [];
		names.push(typed.tags.name);
		byResource.set(typed.resource_id, names);
	}

	for (const names of byResource.values()) names.sort();
	return byResource;
}

/**
 * Ids of the resources of a kind carrying AT LEAST ONE of the given tags.
 *
 * Deliberately does NOT create missing tags: a list filter must not silently
 * spawn catalogue rows.
 */
export async function fetchResourceIdsByAnyTag(
	supabase: SB,
	kind: TaggableKind,
	names: string[]
): Promise<string[]> {
	if (names.length === 0) return [];

	const { data: tagRows, error: tagsErr } = await supabase
		.from('tags')
		.select('id')
		.in('name', names);

	if (tagsErr) {
		logger.error('[resource-tags] recherche de tags impossible', { message: tagsErr.message });
		throw tagsErr;
	}

	const tagIds = (tagRows ?? []).map((row) => row.id);
	if (tagIds.length === 0) return [];

	const { data: rows, error } = await supabase
		.from('resource_tags')
		.select('resource_id')
		.eq('resource_kind', kind)
		.in('tag_id', tagIds);

	if (error) {
		logger.error('[resource-tags] filtrage par tag impossible', { kind, message: error.message });
		throw error;
	}

	return [...new Set((rows ?? []).map((row) => row.resource_id))];
}
