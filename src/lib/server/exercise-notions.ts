/**
 * Rangement d'un exercice sur ses notions (écart D41)
 * ===================================================
 *
 * Un exercice se range sur une ou plusieurs notions (ou sous-notions) de
 * l'arbre, dont une principale au plus (`exercise_classifications`). Sans
 * rangement, il reste hors programme : c'est permis (David, 2026-11-24).
 *
 * La base fait foi sur les droits et les règles :
 * - policies « prof ET auteur de l'exercice » (migration de l'arbre des notions) ;
 * - une branche ne se range pas (`classification_target_is_leafish`, 23514) ;
 * - retirer une notion dont dépend un point coché est refusé
 *   (`exercise_classifications_guard_point_tags`, 23514, le code du point dans
 *   le message).
 *
 * Chaque écriture lit les lignes rendues (`.select()`) : un refus RLS rend zéro
 * ligne, sans erreur.
 *
 * Principale : la première notion ajoutée l'est ; quand on la retire, la
 * suivante (plus petite position) le devient.
 */
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// Types
// ============================================================================

export interface ExerciseNotion {
	node_id: string;
	is_primary: boolean;
	position: number;
}

export type NotionChange =
	| { ok: true; notions: ExerciseNotion[] }
	| { ok: false; status: 400 | 403 | 404 | 409 | 500; message: string };

interface DbError {
	code?: string;
	message?: string;
}

// ============================================================================
// Constantes
// ============================================================================

const COLUMNS = 'node_id, is_primary, position';

const REFUSED: NotionChange = {
	ok: false,
	status: 403,
	message: 'Rangement refusé : seul le prof auteur de l’exercice peut le ranger.'
};

const logger = createServerLogger('server/exercise-notions');

// ============================================================================
// Fonctions
// ============================================================================

/** Notions de l'exercice, la principale d'abord, puis par position. */
export async function listExerciseNotions(
	supabase: SupabaseClient<Database>,
	exerciseId: string
): Promise<ExerciseNotion[]> {
	const { data, error } = await supabase
		.from('exercise_classifications')
		.select(COLUMNS)
		.eq('exercise_id', exerciseId)
		.order('is_primary', { ascending: false })
		.order('position', { ascending: true });
	if (error) throw new Error(`Rangements illisibles : ${error.message}`);
	return data ?? [];
}

/** Code du point cité par la garde de retrait (« … porte le point 1SPE-287, … »). */
export function pointCodeOfGuard(message: string | undefined): string | null {
	const match = /porte le point (\S+?),/.exec(message ?? '');
	return match ? match[1] : null;
}

function failure(where: string, error: DbError): NotionChange {
	if (error.code === '42501') return REFUSED;
	if (error.code === '23503') {
		return { ok: false, status: 400, message: 'Notion introuvable.' };
	}
	logger.error(`[notions] ${where} :`, error);
	return { ok: false, status: 500, message: 'Le rangement n’a pas pu être enregistré.' };
}

async function done(supabase: SupabaseClient<Database>, exerciseId: string): Promise<NotionChange> {
	return { ok: true, notions: await listExerciseNotions(supabase, exerciseId) };
}

/** Range l'exercice sur `nodeId` ; déjà rangé là : rien ne change. */
export async function addExerciseNotion(
	supabase: SupabaseClient<Database>,
	exerciseId: string,
	nodeId: string
): Promise<NotionChange> {
	const current = await listExerciseNotions(supabase, exerciseId);
	if (current.some((n) => n.node_id === nodeId)) return { ok: true, notions: current };

	const position = current.reduce((max, n) => Math.max(max, n.position + 1), 0);
	const { data, error } = await supabase
		.from('exercise_classifications')
		.insert({
			exercise_id: exerciseId,
			node_id: nodeId,
			is_primary: current.length === 0,
			position
		})
		.select(COLUMNS);

	if (error) {
		if (error.code === '23514') {
			return {
				ok: false,
				status: 400,
				message: 'Choisissez une notion ou une sous-notion : une branche ne se range pas.'
			};
		}
		// Ajout simultané (autre onglet) : l'état voulu est atteint.
		if (error.code === '23505') return done(supabase, exerciseId);
		return failure('ajout', error);
	}
	if (!data || data.length === 0) return REFUSED;
	return done(supabase, exerciseId);
}

/** Retire `nodeId` des notions de l'exercice ; déjà retiré : rien ne change. */
export async function removeExerciseNotion(
	supabase: SupabaseClient<Database>,
	exerciseId: string,
	nodeId: string
): Promise<NotionChange> {
	const { data, error } = await supabase
		.from('exercise_classifications')
		.delete()
		.eq('exercise_id', exerciseId)
		.eq('node_id', nodeId)
		.select(COLUMNS);

	if (error) {
		if (error.code === '23514') {
			const code = pointCodeOfGuard(error.message);
			return {
				ok: false,
				status: 409,
				message: code
					? `Le point ${code} est coché sur cette notion : décochez-le d’abord.`
					: 'Un point coché dépend de cette notion : décochez-le d’abord.'
			};
		}
		return failure('retrait', error);
	}

	const removedPrimary = (data ?? []).some((n) => n.is_primary);
	if (removedPrimary) {
		const [next] = await listExerciseNotions(supabase, exerciseId);
		if (next) {
			const promoted = await markPrimary(supabase, exerciseId, next.node_id);
			if (!promoted.ok) return promoted;
		}
	}
	return done(supabase, exerciseId);
}

/** Fait de `nodeId` la notion principale de l'exercice. */
export async function setPrimaryExerciseNotion(
	supabase: SupabaseClient<Database>,
	exerciseId: string,
	nodeId: string
): Promise<NotionChange> {
	const current = await listExerciseNotions(supabase, exerciseId);
	const target = current.find((n) => n.node_id === nodeId);
	if (!target) {
		return { ok: false, status: 404, message: 'L’exercice n’est pas rangé sur cette notion.' };
	}
	if (target.is_primary) return { ok: true, notions: current };

	// L'index unique « une principale au plus » impose de retirer l'ancienne d'abord.
	if (current.some((n) => n.is_primary)) {
		const { data, error } = await supabase
			.from('exercise_classifications')
			.update({ is_primary: false })
			.eq('exercise_id', exerciseId)
			.eq('is_primary', true)
			.select(COLUMNS);
		if (error) return failure('principale retirée', error);
		if (!data || data.length === 0) return REFUSED;
	}
	const promoted = await markPrimary(supabase, exerciseId, nodeId);
	if (!promoted.ok) return promoted;
	return done(supabase, exerciseId);
}

async function markPrimary(
	supabase: SupabaseClient<Database>,
	exerciseId: string,
	nodeId: string
): Promise<NotionChange> {
	const { data, error } = await supabase
		.from('exercise_classifications')
		.update({ is_primary: true })
		.eq('exercise_id', exerciseId)
		.eq('node_id', nodeId)
		.select(COLUMNS);
	if (error) return failure('principale posée', error);
	if (!data || data.length === 0) return REFUSED;
	return { ok: true, notions: [] };
}
