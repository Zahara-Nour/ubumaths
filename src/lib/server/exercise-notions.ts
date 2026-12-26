/**
 * Rangement d'un exercice sur ses notions (écart D41)
 * ===================================================
 *
 * Un exercice se range sur une ou plusieurs notions (ou sous-notions) de
 * l'arbre (`exercise_classifications`), dans l'ordre d'ajout. Sans rangement,
 * il reste hors programme : c'est permis (David, 2026-11-24). Plus de notion
 * « principale » (ADR 0058) : `is_primary` n'est ni lue ni écrite.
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
 */
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// Types
// ============================================================================

export interface ExerciseNotion {
	node_id: string;
	position: number;
}

export type NotionChange =
	| { ok: true; notions: ExerciseNotion[] }
	| { ok: false; status: 400 | 403 | 409 | 500; message: string };

type NotionFailure = Extract<NotionChange, { ok: false }>;

interface DbError {
	code?: string;
	message?: string;
}

// ============================================================================
// Constantes
// ============================================================================

const COLUMNS = 'node_id, position';

const UNREADABLE: NotionFailure = {
	ok: false,
	status: 500,
	message: 'Le rangement n’a pas pu être relu : rechargez la page.'
};

const REFUSED: NotionFailure = {
	ok: false,
	status: 403,
	message: 'Rangement refusé : seul le prof auteur de l’exercice peut le ranger.'
};

const logger = createServerLogger('server/exercise-notions');

// ============================================================================
// Fonctions
// ============================================================================

/** Notions de l'exercice, par position. */
export async function listExerciseNotions(
	supabase: SupabaseClient<Database>,
	exerciseId: string
): Promise<ExerciseNotion[]> {
	const { data, error } = await supabase
		.from('exercise_classifications')
		.select(COLUMNS)
		.eq('exercise_id', exerciseId)
		.order('position', { ascending: true });
	if (error) throw new Error(`Rangements illisibles : ${error.message}`);
	return data ?? [];
}

/** Code du point cité par la garde de retrait (« … porte le point 1SPE-287, … »). */
export function pointCodeOfGuard(message: string | undefined): string | null {
	const match = /porte le point (\S+?),/.exec(message ?? '');
	return match ? match[1] : null;
}

function failure(where: string, error: DbError): NotionFailure {
	if (error.code === '42501') return REFUSED;
	if (error.code === '23503') {
		return { ok: false, status: 400, message: 'Notion introuvable.' };
	}
	logger.error(`[notions] ${where} :`, error);
	return { ok: false, status: 500, message: 'Le rangement n’a pas pu être enregistré.' };
}

/** Liste relue sans lever : `null` si elle est illisible (erreur journalisée). */
async function readNotions(
	supabase: SupabaseClient<Database>,
	exerciseId: string
): Promise<ExerciseNotion[] | null> {
	try {
		return await listExerciseNotions(supabase, exerciseId);
	} catch (err) {
		logger.error('[notions] relecture :', err);
		return null;
	}
}

/** Liste finale rendue après une écriture réussie. */
async function done(supabase: SupabaseClient<Database>, exerciseId: string): Promise<NotionChange> {
	const notions = await readNotions(supabase, exerciseId);
	return notions ? { ok: true, notions } : UNREADABLE;
}

async function insertNotion(
	supabase: SupabaseClient<Database>,
	exerciseId: string,
	nodeId: string,
	position: number
) {
	return supabase
		.from('exercise_classifications')
		.insert({ exercise_id: exerciseId, node_id: nodeId, position })
		.select(COLUMNS);
}

/** Range l'exercice sur `nodeId` ; déjà rangé là : rien ne change. */
export async function addExerciseNotion(
	supabase: SupabaseClient<Database>,
	exerciseId: string,
	nodeId: string
): Promise<NotionChange> {
	const current = await readNotions(supabase, exerciseId);
	if (!current) return UNREADABLE;
	if (current.some((n) => n.node_id === nodeId)) return { ok: true, notions: current };

	const position = current.reduce((max, n) => Math.max(max, n.position + 1), 0);
	const { data, error } = await insertNotion(supabase, exerciseId, nodeId, position);

	// Même notion rangée entre-temps (autre onglet) : l'état voulu est atteint
	if (error?.code === '23505') return done(supabase, exerciseId);

	if (error) {
		if (error.code === '23514') {
			return {
				ok: false,
				status: 400,
				message: 'Choisissez une notion ou une sous-notion : une branche ne se range pas.'
			};
		}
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

	if (!data || data.length === 0) {
		// Zéro ligne : déjà retirée (rien à faire), ou refus RLS silencieux si
		// la notion est toujours là.
		const now = await readNotions(supabase, exerciseId);
		if (!now) return UNREADABLE;
		if (now.some((n) => n.node_id === nodeId)) return REFUSED;
	}
	return done(supabase, exerciseId);
}
