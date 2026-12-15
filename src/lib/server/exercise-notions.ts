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
 * Principale : la notion ajoutée sur un exercice sans principale l'est ; quand
 * on la retire, la suivante (plus petite position) le devient. Une bascule se
 * fait en deux écritures (l'index unique « une principale au plus » l'impose) :
 * si l'exercice reste sans principale (écriture interrompue), la relecture
 * finale (`done`) la répare en promouvant la première notion.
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

type NotionFailure = Extract<NotionChange, { ok: false }>;

interface DbError {
	code?: string;
	message?: string;
}

// ============================================================================
// Constantes
// ============================================================================

const COLUMNS = 'node_id, is_primary, position';

const CHANGED: NotionFailure = {
	ok: false,
	status: 409,
	message: 'L’exercice a changé entre-temps : rechargez la page.'
};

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

/**
 * Liste finale rendue après une écriture réussie. Un exercice rangé sans
 * principale (bascule interrompue) est réparé : la première notion le devient.
 */
async function done(supabase: SupabaseClient<Database>, exerciseId: string): Promise<NotionChange> {
	const notions = await readNotions(supabase, exerciseId);
	if (!notions) return UNREADABLE;
	if (notions.length === 0 || notions.some((n) => n.is_primary)) return { ok: true, notions };

	const promoted = await markPrimary(supabase, exerciseId, notions[0].node_id);
	if (!promoted.ok) return promoted;
	const repaired = await readNotions(supabase, exerciseId);
	return repaired ? { ok: true, notions: repaired } : UNREADABLE;
}

async function insertNotion(
	supabase: SupabaseClient<Database>,
	exerciseId: string,
	nodeId: string,
	isPrimary: boolean,
	position: number
) {
	return supabase
		.from('exercise_classifications')
		.insert({ exercise_id: exerciseId, node_id: nodeId, is_primary: isPrimary, position })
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
	let { data, error } = await insertNotion(
		supabase,
		exerciseId,
		nodeId,
		!current.some((n) => n.is_primary),
		position
	);

	if (error?.code === '23505') {
		// Ajout simultané (autre onglet). Soit la même notion vient d'être
		// rangée (l'état voulu est atteint), soit une autre est devenue
		// principale (index « une principale au plus ») : on réessaie une fois
		// sans la marquer principale.
		const now = await readNotions(supabase, exerciseId);
		if (!now) return UNREADABLE;
		if (now.some((n) => n.node_id === nodeId)) return done(supabase, exerciseId);
		const next = now.reduce((max, n) => Math.max(max, n.position + 1), 0);
		({ data, error } = await insertNotion(supabase, exerciseId, nodeId, false, next));
		if (error?.code === '23505') return CHANGED;
	}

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
	// La principale retirée, `done` promeut la suivante.
	return done(supabase, exerciseId);
}

/** Fait de `nodeId` la notion principale de l'exercice. */
export async function setPrimaryExerciseNotion(
	supabase: SupabaseClient<Database>,
	exerciseId: string,
	nodeId: string
): Promise<NotionChange> {
	const current = await readNotions(supabase, exerciseId);
	if (!current) return UNREADABLE;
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
		if (!data || data.length === 0) {
			// Zéro ligne : la principale a changé entre-temps (autre onglet),
			// ou refus silencieux. Plus aucune principale : on poursuit.
			const now = await readNotions(supabase, exerciseId);
			if (!now) return UNREADABLE;
			if (now.some((n) => n.is_primary)) return CHANGED;
		}
	}
	const promoted = await markPrimary(supabase, exerciseId, nodeId);
	if (!promoted.ok) return promoted;
	return done(supabase, exerciseId);
}

async function markPrimary(
	supabase: SupabaseClient<Database>,
	exerciseId: string,
	nodeId: string
): Promise<{ ok: true } | NotionFailure> {
	const { data, error } = await supabase
		.from('exercise_classifications')
		.update({ is_primary: true })
		.eq('exercise_id', exerciseId)
		.eq('node_id', nodeId)
		.select(COLUMNS);
	if (error) {
		// Une autre est devenue principale entre-temps (index unique).
		if (error.code === '23505') return CHANGED;
		return failure('principale posée', error);
	}
	if (!data || data.length === 0) return REFUSED;
	return { ok: true };
}
