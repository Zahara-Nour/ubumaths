/**
 * Exercices hors programme (ADR 0058) : la note du prof et les refus de la base.
 *
 * La note vit dans `exercise_off_programme_notes`, jamais sur la ligne d'`exercises` : l'élève lit
 * cette ligne en entier, la note est réservée à l'auteur et à l'admin (RLS).
 *
 * @module server/exercise-off-programme
 */
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { ExerciseBackupRecord, RestoreResult } from '#lib/server/validation/backup.ts';
import { fetchAllPages } from '#lib/server/admin/backup-pages.ts';
import { OFF_PROGRAMME_REQUIRES_GRADE_MESSAGE } from '#lib/exercises/off-programme.ts';

type Client = SupabaseClient<Database>;
type EscapeSQL = (value: unknown) => string;

// ============================================================================
// CONSTANTES
// ============================================================================

export const OFF_PROGRAMME_HAS_POINTS_MESSAGE =
	'Cet exercice porte des points du programme : retire-les avant de cocher « Hors programme ».';
export const OFF_PROGRAMME_TAKES_NO_POINT_MESSAGE =
	'Exercice hors programme : il ne porte aucun point du programme.';

/** Refus de la base (migration 20261224070502), reconnus à leur message. */
const REFUSALS: readonly [string, string][] = [
	['exercises_off_programme_requires_grade', OFF_PROGRAMME_REQUIRES_GRADE_MESSAGE],
	['exercise has curriculum points', OFF_PROGRAMME_HAS_POINTS_MESSAGE],
	['off programme exercise takes no curriculum point', OFF_PROGRAMME_TAKES_NO_POINT_MESSAGE]
];

// ============================================================================
// REFUS
// ============================================================================

/** Message français d'un refus lié au hors programme ; `null` pour toute autre erreur. */
export function offProgrammeWriteRefusal(
	err: { code?: string; message?: string } | null | undefined
): string | null {
	if (err?.code !== '23514') return null;
	return REFUSALS.find(([marker]) => err.message?.includes(marker))?.[1] ?? null;
}

// ============================================================================
// NOTE DU PROF
// ============================================================================

/** La note, `null` s'il n'y en a pas (ou si l'appelant n'y a pas droit). Lève si illisible. */
export async function fetchOffProgrammeNote(
	supabase: Client,
	exerciseId: string
): Promise<string | null> {
	const { data, error } = await supabase
		.from('exercise_off_programme_notes')
		.select('note')
		.eq('exercise_id', exerciseId)
		.maybeSingle();
	if (error) throw new Error(`Note illisible : ${error.message}`);
	return data?.note ?? null;
}

/** Écrit la note, ou la retire (`null` ou vide). Lève si l'écriture est refusée. */
export async function saveOffProgrammeNote(
	supabase: Client,
	exerciseId: string,
	note: string | null
): Promise<void> {
	const text = note?.trim();
	if (!text) {
		// Zéro ligne retirée : il n'y avait pas de note
		const { error } = await supabase
			.from('exercise_off_programme_notes')
			.delete()
			.eq('exercise_id', exerciseId)
			.select('exercise_id');
		if (error) throw new Error(`Note non retirée : ${error.message}`);
		return;
	}
	const { data, error } = await supabase
		.from('exercise_off_programme_notes')
		.upsert({ exercise_id: exerciseId, note: text, updated_at: new Date().toISOString() })
		.select('exercise_id');
	if (error || data.length !== 1) {
		throw new Error(`Note non enregistrée : ${error?.message ?? 'écriture refusée'}`);
	}
}

// ============================================================================
// SAUVEGARDE
// ============================================================================

/** Les notes de tous les exercices, pour la sauvegarde. */
export async function fetchAllOffProgrammeNotes(supabase: Client): Promise<Map<string, string>> {
	const rows = await fetchAllPages('Impossible de charger les notes hors programme', (from, to) =>
		supabase
			.from('exercise_off_programme_notes')
			.select('exercise_id, note')
			.order('exercise_id')
			.range(from, to)
	);
	return new Map(rows.map((row) => [row.exercise_id, row.note]));
}

/**
 * Recoche la case et remet la note d'un exercice restauré. APRÈS ses points : la base refuse la case
 * tant qu'il en porte. La case décochée, elle, s'écrit avec la ligne (avant les points). Fichier
 * antérieur à la case : rien ne change. Ne lève pas : signale.
 */
export async function restoreOffProgramme(
	supabase: Client,
	record: ExerciseBackupRecord,
	result: RestoreResult
): Promise<void> {
	if (record.off_programme === undefined) return;
	const fail = (table: string, error: string) =>
		result.errors.push({ table, record_id: record.id, error });

	if (record.off_programme) {
		const { data, error } = await supabase
			.from('exercises')
			.update({ off_programme: true })
			.eq('id', record.id)
			.select('id');
		if (error || data.length !== 1) {
			const reason = offProgrammeWriteRefusal(error) ?? error?.message ?? 'écriture refusée';
			fail('exercises', `Case « Hors programme » non remise : ${reason}`);
			return;
		}
	}
	try {
		const note = record.off_programme ? (record.off_programme_note ?? null) : null;
		await saveOffProgrammeNote(supabase, record.id, note);
	} catch (err) {
		fail('exercise_off_programme_notes', err instanceof Error ? err.message : String(err));
	}
}

/** Les mêmes écritures en SQL, à placer après celles des points. */
export function offProgrammeSQL(record: ExerciseBackupRecord, escapeSQL: EscapeSQL): string {
	const id = escapeSQL(record.id);
	const lines = [`DELETE FROM exercise_off_programme_notes WHERE exercise_id = ${id};`];
	if (record.off_programme) {
		lines.push(`UPDATE exercises SET off_programme = TRUE WHERE id = ${id};`);
		if (record.off_programme_note) {
			lines.push(
				`INSERT INTO exercise_off_programme_notes (exercise_id, note) VALUES (${id}, ${escapeSQL(record.off_programme_note)});`
			);
		}
	}
	return lines.join('\n');
}
