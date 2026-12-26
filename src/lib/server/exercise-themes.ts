/**
 * Thèmes d'un exercice (ADR 0058, PR 2)
 * =====================================
 *
 * Lecture de la liste des thèmes (groupes, thèmes, correspondance avec l'arbre)
 * et enregistrement des thèmes choisis d'un exercice.
 *
 * La base fait foi sur les droits : policies « prof ET auteur de l'exercice »
 * (comme ses nœuds) ; un thème archivé ne se coche plus (trigger, 23514). Le
 * serveur refuse d'abord, en 400, un thème inconnu ou archivé.
 *
 * Chaque écriture lit les lignes rendues : un refus RLS d'un DELETE rend zéro
 * ligne, sans erreur.
 *
 * Remplacement en deux écritures (retrait, puis ajout), sans transaction : un
 * échec de l'ajout laisse les retraits faits (l'éditeur relit alors la page).
 * Le calcul se fait d'après la liste lue au départ : un thème posé entre-temps
 * par un autre onglet reste posé, et figure dans la liste rendue.
 */
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { ExerciseThemeRef, ThemeCatalog, ThemeNodeLink } from '#lib/exercises/themes.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// Types
// ============================================================================

export type ThemesChange =
	{ ok: true; themeIds: string[] } | { ok: false; status: 400 | 403 | 500; message: string };

type ThemesFailure = Extract<ThemesChange, { ok: false }>;

// ============================================================================
// Constantes
// ============================================================================

const REFUSED: ThemesFailure = {
	ok: false,
	status: 403,
	message: 'Thèmes refusés : seul le prof auteur de l’exercice peut les choisir.'
};

const FAILED: ThemesFailure = {
	ok: false,
	status: 500,
	message: 'Les thèmes n’ont pas pu être enregistrés.'
};

/** La correspondance se lit par pages : PostgREST plafonne une réponse à 1 000 lignes. */
const LINKS_PAGE_SIZE = 1000;

const logger = createServerLogger('server/exercise-themes');

// ============================================================================
// Fonctions
// ============================================================================

async function loadThemeNodeLinks(supabase: SupabaseClient<Database>): Promise<ThemeNodeLink[]> {
	const links: ThemeNodeLink[] = [];
	for (let from = 0; ; from += LINKS_PAGE_SIZE) {
		const { data, error } = await supabase
			.from('exercise_theme_nodes')
			.select('theme_id, node_id')
			.order('theme_id')
			.order('node_id')
			.range(from, from + LINKS_PAGE_SIZE - 1);
		if (error) throw new Error(`Correspondance illisible : ${error.message}`);
		links.push(...(data ?? []));
		if (!data || data.length < LINKS_PAGE_SIZE) return links;
	}
}

/** Groupes, thèmes (archivés compris : un lien posé garde son nom) et correspondance. */
export async function loadThemeCatalog(supabase: SupabaseClient<Database>): Promise<ThemeCatalog> {
	const [groups, themes, links] = await Promise.all([
		supabase.from('exercise_theme_groups').select('id, key, name, position').order('position'),
		supabase
			.from('exercise_themes')
			.select('id, key, name, group_id, position, archived_at')
			.order('position'),
		loadThemeNodeLinks(supabase)
	]);
	if (groups.error) throw new Error(`Groupes de thèmes illisibles : ${groups.error.message}`);
	if (themes.error) throw new Error(`Thèmes illisibles : ${themes.error.message}`);
	return {
		groups: groups.data ?? [],
		themes: (themes.data ?? []).map(({ archived_at, ...t }) => ({
			...t,
			archived: archived_at !== null
		})),
		links
	};
}

/**
 * Jointure PostgREST d'un exercice vers ses thèmes choisis, à placer dans un
 * `exercise:exercises(…)`. Une chaîne, invisible au typecheck : prouvée par
 * `tests/integration/exercices-sans-anciens-champs.test.ts`.
 */
export const EXERCISE_THEME_LINKS =
	'theme_links:exercise_theme_links(theme:exercise_themes(name, position, group:exercise_theme_groups(key, position)))';

/** Ligne rendue par `EXERCISE_THEME_LINKS`. */
export interface ExerciseThemeLinkRow {
	theme: {
		name: string;
		position: number;
		group: { key: string; position: number } | null;
	} | null;
}

/** Thèmes d'un exercice dans l'ordre de la liste (groupe, puis position). */
export function toThemeRefs(rows: readonly ExerciseThemeLinkRow[] | null): ExerciseThemeRef[] {
	return (rows ?? [])
		.flatMap(({ theme }) => (theme?.group ? [{ ...theme, group: theme.group }] : []))
		.sort((a, b) => a.group.position - b.group.position || a.position - b.position)
		.map((t) => ({ name: t.name, group_key: t.group.key }));
}

/**
 * Thèmes de chaque exercice, en une requête. Illisibles → carte vide et erreur
 * journalisée : la page reste utilisable (comme `fetchExerciseLevels`).
 */
export async function fetchExerciseThemeRefs(
	supabase: SupabaseClient<Database>,
	exerciseIds: readonly string[]
): Promise<Map<string, ExerciseThemeRef[]>> {
	if (exerciseIds.length === 0) return new Map();
	const { data, error } = await supabase
		.from('exercises')
		.select(`id, ${EXERCISE_THEME_LINKS}`)
		.in('id', [...exerciseIds]);
	if (error) {
		logger.error('[exercise-themes] lecture impossible', { message: error.message });
		return new Map();
	}
	return new Map((data ?? []).map((row) => [row.id, toThemeRefs(row.theme_links)]));
}

/** Thèmes choisis de l'exercice (identifiants). */
export async function listExerciseThemeIds(
	supabase: SupabaseClient<Database>,
	exerciseId: string
): Promise<string[]> {
	const { data, error } = await supabase
		.from('exercise_theme_links')
		.select('theme_id')
		.eq('exercise_id', exerciseId)
		.order('theme_id');
	if (error) throw new Error(`Thèmes de l’exercice illisibles : ${error.message}`);
	return (data ?? []).map((row) => row.theme_id);
}

/**
 * Remplace les thèmes choisis de l'exercice par `themeIds` : ajoute ceux qui
 * manquent, retire les autres. Un thème inconnu, ou archivé et pas déjà posé,
 * est refusé (400) sans rien écrire.
 */
export async function setExerciseThemes(
	supabase: SupabaseClient<Database>,
	exerciseId: string,
	themeIds: readonly string[]
): Promise<ThemesChange> {
	const wanted = [...new Set(themeIds)];

	let current: string[];
	try {
		current = await listExerciseThemeIds(supabase, exerciseId);
	} catch (err) {
		logger.error('[thèmes] lecture :', err);
		return FAILED;
	}
	const added = wanted.filter((id) => !current.includes(id));
	const removed = current.filter((id) => !wanted.includes(id));

	if (added.length > 0) {
		const { data: known, error } = await supabase
			.from('exercise_themes')
			.select('id, archived_at')
			.in('id', added);
		if (error) {
			logger.error('[thèmes] liste :', error);
			return FAILED;
		}
		if ((known ?? []).length !== added.length) {
			return { ok: false, status: 400, message: 'Thème inconnu.' };
		}
		if ((known ?? []).some((t) => t.archived_at !== null)) {
			return { ok: false, status: 400, message: 'Ce thème est archivé : il ne se coche plus.' };
		}
	}

	if (removed.length > 0) {
		const { data, error } = await supabase
			.from('exercise_theme_links')
			.delete()
			.eq('exercise_id', exerciseId)
			.in('theme_id', removed)
			.select('theme_id');
		if (error) {
			logger.error('[thèmes] retrait :', error);
			return error.code === '42501' ? REFUSED : FAILED;
		}
		if ((data ?? []).length !== removed.length) {
			// Zéro ligne rendue : refus RLS, ou retrait déjà fait (autre onglet).
			let still: string[];
			try {
				still = await listExerciseThemeIds(supabase, exerciseId);
			} catch (err) {
				logger.error('[thèmes] relecture :', err);
				return FAILED;
			}
			if (removed.some((id) => still.includes(id))) return REFUSED;
		}
	}

	if (added.length > 0) {
		// Déjà posé entre-temps (autre onglet) : rien à refaire.
		const { error } = await supabase
			.from('exercise_theme_links')
			.upsert(
				added.map((theme_id) => ({ exercise_id: exerciseId, theme_id })),
				{ onConflict: 'exercise_id,theme_id', ignoreDuplicates: true }
			)
			.select('theme_id');
		if (error) {
			if (error.code === '42501') return REFUSED;
			if (error.code === '23514') {
				return { ok: false, status: 400, message: 'Ce thème est archivé : il ne se coche plus.' };
			}
			if (error.code === '23503') return { ok: false, status: 400, message: 'Thème inconnu.' };
			logger.error('[thèmes] ajout :', error);
			return FAILED;
		}
	}

	try {
		return { ok: true, themeIds: await listExerciseThemeIds(supabase, exerciseId) };
	} catch (err) {
		logger.error('[thèmes] relecture :', err);
		return FAILED;
	}
}
