/**
 * La fiche d'un AUTRE élève : prénom, nom, avatar, rôle — rien d'autre.
 *
 * Règle de David (2026-12-31) : un élève ne lit d'un autre que ce qu'un écran
 * utilise. Un écran d'élève passe donc par ces fonctions, jamais par
 * `from('profiles')`, réservé à sa propre fiche. La base décide qui est lisible
 * (camarade actif, ami, demandeur d'amitié) : un élève illisible est absent du
 * résultat, sans erreur.
 *
 * @module utils/peer-profiles
 */
import type { PostgrestError, SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';

/** Ce que la base rend de la fiche d'un autre élève. */
export interface PeerProfile {
	id: string;
	firstname: string | null;
	lastname: string | null;
	full_name: string | null;
	avatar_url: string | null;
	role: Database['public']['Enums']['user_role'];
}

type PeerProfilesResult =
	{ data: PeerProfile[]; error: null } | { data: null; error: PostgrestError };

/** Les fiches lisibles parmi `ids` (doublons et vides ignorés). */
export async function fetchPeerProfiles(
	supabase: SupabaseClient<Database>,
	ids: (string | null | undefined)[]
): Promise<PeerProfilesResult> {
	const uniques = [...new Set(ids.filter((id): id is string => !!id))];
	if (uniques.length === 0) return { data: [], error: null };

	const { data, error } = await supabase.rpc('get_peer_profiles', { p_user_ids: uniques });
	return error ? { data: null, error } : { data: data ?? [], error: null };
}

/** Prénom et nom, ou `fallback` si la fiche est absente ou sans nom. */
export function peerDisplayName(
	peer: Pick<PeerProfile, 'firstname' | 'lastname'> | null | undefined,
	fallback: string
): string {
	return `${peer?.firstname ?? ''} ${peer?.lastname ?? ''}`.trim() || fallback;
}
