/**
 * Rangement d'un exercice dans la sauvegarde (écart L244)
 *
 * Notions, thèmes, points du programme, sujet d'examen et type de source : lus à l'export, remis à
 * la restauration (JSON) ou écrits en instructions (SQL).
 *
 * « Remplacer » remet le rangement exactement comme dans le fichier : ce qui a été ajouté depuis
 * est retiré (David, 2026-12-23). Un champ absent (fichier plus ancien) ne touche à rien. Un
 * élément qui ne peut pas revenir (disparu, archivé, numéro de sujet pris) est signalé, et
 * l'exercice revient sans lui.
 *
 * Ordre d'écriture imposé par la base : un point ne se pose que sur une notion de l'exercice, une
 * notion ne se retire pas tant qu'un point en dépend, une seule notion principale à la fois.
 *
 * @module server/admin/exercise-backup-placement
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { ExerciseBackupRecord, RestoreResult } from '#lib/server/validation/backup.ts';
import { fetchAllPages } from '#lib/server/admin/backup-pages.ts';

// ============================================================================
// TYPES
// ============================================================================

type Client = SupabaseClient<Database>;
type Classification = NonNullable<ExerciseBackupRecord['classifications']>[number];
type Placement = Required<
	Pick<ExerciseBackupRecord, 'classifications' | 'theme_ids' | 'point_ids'>
>;

/** Notion ou thème ; archivé, il ne se pose plus, mais reste où il est déjà posé */
interface Named {
	name: string;
	archived: boolean;
}

/** Ce qui existe en base au moment de la restauration */
interface References {
	/** Notions et sous-notions : une branche ne se range pas */
	nodes: Map<string, Named>;
	themes: Map<string, Named>;
	points: Set<string>;
	papers: Set<string>;
	sourceTypes: Set<string>;
}

type SourceColumns = Partial<
	Pick<
		Database['public']['Tables']['exercises']['Row'],
		'exam_paper_id' | 'exam_exercise_number' | 'source_type_id'
	>
>;

// ============================================================================
// EXPORT
// ============================================================================

/** Le rangement de tous les exercices ; un exercice absent de la table n'est rangé nulle part. */
export async function fetchAllPlacements(supabase: Client): Promise<Map<string, Placement>> {
	const byExercise = new Map<string, Placement>();
	const placementOf = (exerciseId: string): Placement => {
		const placement = byExercise.get(exerciseId) ?? emptyPlacement();
		byExercise.set(exerciseId, placement);
		return placement;
	};

	const classifications = await fetchAllPages('Impossible de charger les notions', (from, to) =>
		supabase
			.from('exercise_classifications')
			.select('exercise_id, node_id, is_primary, position')
			.order('exercise_id')
			.order('position')
			.order('node_id')
			.range(from, to)
	);
	for (const { exercise_id, ...row } of classifications) {
		placementOf(exercise_id).classifications.push(row);
	}

	const themes = await fetchAllPages('Impossible de charger les thèmes', (from, to) =>
		supabase
			.from('exercise_theme_links')
			.select('exercise_id, theme_id')
			.order('exercise_id')
			.order('theme_id')
			.range(from, to)
	);
	for (const row of themes) placementOf(row.exercise_id).theme_ids.push(row.theme_id);

	const points = await fetchAllPages('Impossible de charger les points', (from, to) =>
		supabase
			.from('exercise_curriculum_points')
			.select('exercise_id, point_id')
			.order('exercise_id')
			.order('point_id')
			.range(from, to)
	);
	for (const row of points) placementOf(row.exercise_id).point_ids.push(row.point_id);

	return byExercise;
}

export function emptyPlacement(): Placement {
	return { classifications: [], theme_ids: [], point_ids: [] };
}

// ============================================================================
// RESTAURATION (JSON)
// ============================================================================

/**
 * Remet le rangement des exercices d'une restauration. Les listes de référence sont lues une
 * seule fois, et seulement si un exercice du fichier porte un rangement.
 */
export function createPlacementRestorer(supabase: Client, result: RestoreResult) {
	let references: Promise<References> | undefined;
	const loadReferences = () => (references ??= fetchReferences(supabase));

	return {
		/** Colonnes à écrire avec la ligne d'`exercises` ; à lire AVANT cette écriture. */
		async sourceColumns(record: ExerciseBackupRecord): Promise<SourceColumns> {
			const columns: SourceColumns = {};
			const fail = (table: string, error: string) =>
				result.errors.push({ table, record_id: record.id, error });

			if (record.source_type_id !== undefined) {
				columns.source_type_id = record.source_type_id;
				if (record.source_type_id) {
					const { sourceTypes } = await loadReferences();
					if (!sourceTypes.has(record.source_type_id)) {
						columns.source_type_id = null;
						fail('source_types', `Le type de source ${record.source_type_id} n’existe plus`);
					}
				}
			}

			if (record.exam_paper_id !== undefined) {
				const paperId = record.exam_paper_id;
				const number = record.exam_exercise_number ?? null;
				columns.exam_paper_id = null;
				columns.exam_exercise_number = null;
				if (paperId && number !== null) {
					const { papers } = await loadReferences();
					if (!papers.has(paperId)) {
						fail('exam_papers', `Le sujet d’examen ${paperId} n’existe plus`);
					} else if (await isPaperNumberTaken(supabase, record.id, paperId, number)) {
						fail(
							'exam_papers',
							`Un autre exercice est déjà l’exercice ${number} de ce sujet d’examen`
						);
					} else {
						columns.exam_paper_id = paperId;
						columns.exam_exercise_number = number;
					}
				}
			}
			return columns;
		},

		/** Notions, thèmes et points, une fois l'exercice écrit. Ne lève pas : signale. */
		async restoreLinks(record: ExerciseBackupRecord): Promise<void> {
			if (!record.classifications && !record.theme_ids && !record.point_ids) return;
			const { data: current, error } = await supabase
				.from('exercises')
				.select(
					'id, exercise_classifications(node_id, is_primary, position), exercise_theme_links(theme_id), exercise_curriculum_points(point_id)'
				)
				.eq('id', record.id)
				.single();
			if (error) {
				result.errors.push({
					table: 'exercise_classifications',
					record_id: record.id,
					error: `Rangement illisible : ${error.message}`
				});
				return;
			}

			const attempt = async (table: string, write: (fail: Fail) => Promise<void>) => {
				const fail: Fail = (message) =>
					result.errors.push({ table, record_id: record.id, error: message });
				try {
					await write(fail);
				} catch (err) {
					fail(err instanceof Error ? err.message : String(err));
				}
			};
			const currentPoints = current.exercise_curriculum_points.map((p) => p.point_id);

			// Les points retirés d'abord, les points ajoutés après les notions (ordre imposé, en-tête)
			const { point_ids, classifications, theme_ids } = record;
			if (point_ids) {
				await attempt('exercise_curriculum_points', () =>
					removePoints(supabase, record.id, without(currentPoints, point_ids))
				);
			}
			if (classifications) {
				await attempt('exercise_classifications', async (fail) =>
					replaceClassifications(
						supabase,
						record.id,
						classifications,
						current.exercise_classifications,
						(await loadReferences()).nodes,
						fail
					)
				);
			}
			if (point_ids) {
				await attempt('exercise_curriculum_points', async (fail) =>
					addPoints(
						supabase,
						record.id,
						without(point_ids, currentPoints),
						(await loadReferences()).points,
						fail
					)
				);
			}
			if (theme_ids) {
				await attempt('exercise_theme_links', async (fail) =>
					replaceThemes(
						supabase,
						record.id,
						theme_ids,
						current.exercise_theme_links.map((t) => t.theme_id),
						(await loadReferences()).themes,
						fail
					)
				);
			}
		}
	};
}

export type PlacementRestorer = ReturnType<typeof createPlacementRestorer>;

type Fail = (message: string) => void;

async function fetchReferences(supabase: Client): Promise<References> {
	const [nodes, themes, points, papers, sourceTypes] = await Promise.all([
		fetchAllPages('Notions illisibles', (from, to) =>
			supabase
				.from('classification_nodes')
				.select('id, name, archived_at')
				.in('kind', ['notion', 'subnotion'])
				.order('id')
				.range(from, to)
		),
		fetchAllPages('Thèmes illisibles', (from, to) =>
			supabase.from('exercise_themes').select('id, name, archived_at').order('id').range(from, to)
		),
		fetchAllPages('Points du programme illisibles', (from, to) =>
			supabase.from('curriculum_points').select('id').order('id').range(from, to)
		),
		fetchAllPages('Sujets d’examen illisibles', (from, to) =>
			supabase.from('exam_papers').select('id').order('id').range(from, to)
		),
		fetchAllPages('Types de source illisibles', (from, to) =>
			supabase.from('source_types').select('id').order('id').range(from, to)
		)
	]);
	const ids = (rows: { id: string }[]) => new Set(rows.map((row) => row.id));
	const named = (rows: { id: string; name: string; archived_at: string | null }[]) =>
		new Map(rows.map((r) => [r.id, { name: r.name, archived: r.archived_at !== null }]));
	return {
		nodes: named(nodes),
		themes: named(themes),
		points: ids(points),
		papers: ids(papers),
		sourceTypes: ids(sourceTypes)
	};
}

async function isPaperNumberTaken(
	supabase: Client,
	exerciseId: string,
	paperId: string,
	number: number
): Promise<boolean> {
	const { data, error } = await supabase
		.from('exercises')
		.select('id')
		.eq('exam_paper_id', paperId)
		.eq('exam_exercise_number', number)
		.neq('id', exerciseId);
	if (error) throw new Error(`Sujet d’examen illisible : ${error.message}`);
	return data.length > 0;
}

/** Les éléments de `list` absents de `removed` */
function without(list: readonly string[], removed: readonly string[]): string[] {
	const excluded = new Set(removed);
	return list.filter((id) => !excluded.has(id));
}

/** Une écriture refusée par la RLS rend moins de lignes, sans erreur. */
async function mustWrite(
	expected: number,
	query: PromiseLike<{ data: unknown[] | null; error: { message: string } | null }>
): Promise<void> {
	const { data, error } = await query;
	if (error) throw new Error(error.message);
	const written = data?.length ?? 0;
	if (written !== expected) throw new Error(`${written} ligne(s) écrite(s) sur ${expected}`);
}

async function removePoints(supabase: Client, exerciseId: string, ids: string[]): Promise<void> {
	if (ids.length === 0) return;
	await mustWrite(
		ids.length,
		supabase
			.from('exercise_curriculum_points')
			.delete()
			.eq('exercise_id', exerciseId)
			.in('point_id', ids)
			.select('point_id')
	);
}

async function addPoints(
	supabase: Client,
	exerciseId: string,
	ids: string[],
	known: Set<string>,
	fail: Fail
): Promise<void> {
	for (const id of ids) {
		if (!known.has(id)) fail(`Le point du programme ${id} n’existe plus`);
	}
	const rows = ids
		.filter((id) => known.has(id))
		.map((point_id) => ({ exercise_id: exerciseId, point_id }));
	if (rows.length === 0) return;

	const { error } = await supabase.from('exercise_curriculum_points').insert(rows);
	if (!error) return;
	// Un seul point refusé (il n'est plus sur une notion de l'exercice) fait tomber le lot : un par
	// un, les autres reviennent et le refusé est nommé par la base.
	for (const row of rows) {
		const { error: refused } = await supabase.from('exercise_curriculum_points').insert(row);
		if (refused) fail(refused.message);
	}
}

async function replaceClassifications(
	supabase: Client,
	exerciseId: string,
	saved: Classification[],
	current: Classification[],
	known: References['nodes'],
	fail: Fail
): Promise<void> {
	const currentByNode = new Map(current.map((c) => [c.node_id, c]));
	const possible = saved.filter(({ node_id }) => {
		if (currentByNode.has(node_id)) return true;
		const node = known.get(node_id);
		if (!node) fail(`La notion ${node_id} n’existe plus, ou ne peut pas ranger un exercice`);
		else if (node.archived) fail(`La notion « ${node.name} » est archivée : elle ne se pose plus`);
		return node !== undefined && !node.archived;
	});
	const wanted = withPrimary(
		possible,
		saved.some((c) => c.is_primary)
	);
	const added = wanted.filter((c) => !currentByNode.has(c.node_id));
	const moved = wanted.filter((c) => {
		const now = currentByNode.get(c.node_id);
		return now && (now.is_primary !== c.is_primary || now.position !== c.position);
	});
	const removed = without(
		current.map((c) => c.node_id),
		wanted.map((c) => c.node_id)
	);

	// L'ancienne principale d'abord : l'index n'en admet qu'une
	const oldPrimary = current.find((c) => c.is_primary)?.node_id;
	if (oldPrimary && oldPrimary !== wanted.find((c) => c.is_primary)?.node_id) {
		await mustWrite(
			1,
			supabase
				.from('exercise_classifications')
				.update({ is_primary: false })
				.eq('exercise_id', exerciseId)
				.eq('node_id', oldPrimary)
				.select('node_id')
		);
	}
	// Ajouts avant retraits : un point gardé peut passer d'une notion retirée à une notion ajoutée
	if (added.length > 0) {
		await mustWrite(
			added.length,
			supabase
				.from('exercise_classifications')
				.insert(
					added.map(({ node_id, is_primary, position }) => ({
						exercise_id: exerciseId,
						node_id,
						is_primary,
						position
					}))
				)
				.select('node_id')
		);
	}
	// Une notion déjà posée se MODIFIE : un upsert la reposerait, et la base le refuse si elle est
	// archivée depuis
	for (const { node_id, is_primary, position } of moved) {
		await mustWrite(
			1,
			supabase
				.from('exercise_classifications')
				.update({ is_primary, position })
				.eq('exercise_id', exerciseId)
				.eq('node_id', node_id)
				.select('node_id')
		);
	}
	if (removed.length > 0) {
		await mustWrite(
			removed.length,
			supabase
				.from('exercise_classifications')
				.delete()
				.eq('exercise_id', exerciseId)
				.in('node_id', removed)
				.select('node_id')
		);
	}
}

/** Principale disparue : la première notion restante le devient (comme dans `exercise-notions.ts`). */
function withPrimary(rows: Classification[], expected: boolean): Classification[] {
	if (!expected || rows.length === 0 || rows.some((c) => c.is_primary)) return rows;
	const first = rows.reduce((a, b) => (b.position < a.position ? b : a));
	return rows.map((c) => (c === first ? { ...c, is_primary: true } : c));
}

async function replaceThemes(
	supabase: Client,
	exerciseId: string,
	saved: string[],
	current: string[],
	known: References['themes'],
	fail: Fail
): Promise<void> {
	const removed = without(current, saved);
	if (removed.length > 0) {
		await mustWrite(
			removed.length,
			supabase
				.from('exercise_theme_links')
				.delete()
				.eq('exercise_id', exerciseId)
				.in('theme_id', removed)
				.select('theme_id')
		);
	}
	// Seuls les manquants : un thème archivé déjà posé reste, la base refuserait de le reposer
	const added = without(saved, current).filter((id) => {
		const theme = known.get(id);
		if (!theme) fail(`Le thème ${id} n’existe plus`);
		else if (theme.archived) fail(`Le thème « ${theme.name} » est archivé : il ne se pose plus`);
		return theme !== undefined && !theme.archived;
	});
	if (added.length > 0) {
		await mustWrite(
			added.length,
			supabase
				.from('exercise_theme_links')
				.insert(added.map((theme_id) => ({ exercise_id: exerciseId, theme_id })))
				.select('theme_id')
		);
	}
}

// ============================================================================
// EXPORT SQL
// ============================================================================
// Le fichier est une seule transaction : une instruction refusée annulerait tout. Un élément qui
// ne peut pas revenir est donc écarté par la requête elle-même, sans compte rendu.

type EscapeSQL = (value: unknown) => string;

/** Valeurs de `exam_paper_id`, `exam_exercise_number` et `source_type_id` dans l'INSERT. */
export function sourceColumnsSQL(record: ExerciseBackupRecord, escapeSQL: EscapeSQL) {
	const number = record.exam_exercise_number ?? null;
	const hasPaper = Boolean(record.exam_paper_id) && number !== null;
	const ifFree = (column: string) =>
		hasPaper
			? `(SELECT ${column} FROM exam_papers p WHERE p.id = ${escapeSQL(record.exam_paper_id)} AND NOT EXISTS (
    SELECT 1 FROM exercises o WHERE o.exam_paper_id = p.id AND o.exam_exercise_number = ${escapeSQL(number)} AND o.id <> ${escapeSQL(record.id)}))`
			: 'NULL';
	return {
		exam_paper_id: ifFree('p.id'),
		exam_exercise_number: ifFree(`${escapeSQL(number)}::smallint`),
		source_type_id: record.source_type_id
			? `(SELECT s.id FROM source_types s WHERE s.id = ${escapeSQL(record.source_type_id)})`
			: 'NULL'
	};
}

/** Instructions qui remettent notions, points et thèmes d'un exercice, dans l'ordre imposé. */
export function linksSQL(record: ExerciseBackupRecord, escapeSQL: EscapeSQL): string {
	const id = escapeSQL(record.id);
	const uuidArray = (ids: string[]) => `ARRAY[${ids.map(escapeSQL).join(', ')}]::uuid[]`;
	const classifications = record.classifications ?? [];
	const themeIds = record.theme_ids ?? [];
	const pointIds = record.point_ids ?? [];

	const lines = [
		`DELETE FROM exercise_curriculum_points WHERE exercise_id = ${id};`,
		`DELETE FROM exercise_classifications WHERE exercise_id = ${id} AND node_id <> ALL (${uuidArray(classifications.map((c) => c.node_id))});`,
		`UPDATE exercise_classifications SET is_primary = FALSE WHERE exercise_id = ${id} AND is_primary;`,
		`DELETE FROM exercise_theme_links WHERE exercise_id = ${id} AND theme_id <> ALL (${uuidArray(themeIds)});`
	];
	if (classifications.length > 0) {
		const rows = classifications.map(
			(c) => `(${escapeSQL(c.node_id)}::uuid, ${escapeSQL(c.is_primary)}, ${escapeSQL(c.position)})`
		);
		const values = `(VALUES ${rows.join(', ')}) AS v (node_id, is_primary, position)`;
		// Déjà posée : modifiée, même archivée depuis. Sinon posée, si elle n'est pas archivée.
		lines.push(`UPDATE exercise_classifications c SET is_primary = v.is_primary, position = v.position
FROM ${values}
WHERE c.exercise_id = ${id} AND c.node_id = v.node_id;`);
		lines.push(`INSERT INTO exercise_classifications (exercise_id, node_id, is_primary, position)
SELECT ${id}, v.node_id, v.is_primary, v.position
FROM ${values}
JOIN classification_nodes n ON n.id = v.node_id AND n.kind IN ('notion', 'subnotion') AND n.archived_at IS NULL
WHERE NOT EXISTS (SELECT 1 FROM exercise_classifications c WHERE c.exercise_id = ${id} AND c.node_id = v.node_id);`);
		if (classifications.some((c) => c.is_primary)) {
			lines.push(`UPDATE exercise_classifications SET is_primary = TRUE
WHERE exercise_id = ${id}
  AND NOT EXISTS (SELECT 1 FROM exercise_classifications c WHERE c.exercise_id = ${id} AND c.is_primary)
  AND node_id = (SELECT c.node_id FROM exercise_classifications c WHERE c.exercise_id = ${id} ORDER BY c.position LIMIT 1);`);
		}
	}
	if (pointIds.length > 0) {
		// Même règle que `exercise_curriculum_points_check_rules`
		lines.push(`INSERT INTO exercise_curriculum_points (exercise_id, point_id)
SELECT ${id}, p.id FROM curriculum_points p
WHERE p.id = ANY (${uuidArray(pointIds)}) AND (p.node_id IS NULL OR EXISTS (
  SELECT 1 FROM exercise_classifications c JOIN classification_nodes n ON n.id = c.node_id
  WHERE c.exercise_id = ${id}
    AND (p.node_id = c.node_id OR (n.kind = 'subnotion' AND p.node_id = n.parent_id))));`);
	}
	if (themeIds.length > 0) {
		lines.push(`INSERT INTO exercise_theme_links (exercise_id, theme_id)
SELECT ${id}, t.id FROM exercise_themes t
WHERE t.id = ANY (${uuidArray(themeIds)}) AND t.archived_at IS NULL
ON CONFLICT DO NOTHING;`);
	}
	return lines.join('\n');
}
