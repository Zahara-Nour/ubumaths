/**
 * Restauration d'une sauvegarde d'exercices en plusieurs envois.
 *
 * L'hébergeur refuse une requête de plus de 4,5 Mo, et la sauvegarde complète la dépasse
 * (6,6 Mo pour 459 exercices, mesuré le 2026-12-23) : la page découpe le fichier et additionne
 * les comptes rendus.
 */

import type { RestoreResult } from '#lib/server/validation/backup.ts';

/** Octets d'enregistrements par envoi, avec de la marge sous les 4,5 Mo */
export const BATCH_BYTES = 3_000_000;

/** Dans l'ordre d'écriture : favoris et liens de partage pointent des exercices déjà revenus */
const TABLES = [
	'exercises',
	'exercise_templates',
	'exercise_favorites',
	'exercise_share_tokens'
] as const;

type Tables = Record<(typeof TABLES)[number], unknown[]>;

function isRecord(value: unknown): value is Record<string, unknown> {
	return typeof value === 'object' && value !== null && !Array.isArray(value);
}

function emptyTables(): Tables {
	return {
		exercises: [],
		exercise_templates: [],
		exercise_favorites: [],
		exercise_share_tokens: []
	};
}

/**
 * Le fichier en plusieurs sauvegardes complètes, chacune sous `maxBytes` (un enregistrement plus
 * gros part seul). Fichier d'une autre forme : rendu tel quel, c'est le serveur qui le refuse.
 */
export function splitBackup(backup: unknown, maxBytes = BATCH_BYTES): unknown[] {
	if (!isRecord(backup) || !isRecord(backup.data)) return [backup];
	const { data } = backup;
	if (!TABLES.every((table) => Array.isArray(data[table]))) return [backup];

	const encoder = new TextEncoder();
	const batches: Tables[] = [emptyTables()];
	let size = 0;
	for (const table of TABLES) {
		for (const record of data[table] as unknown[]) {
			const bytes = encoder.encode(JSON.stringify(record)).length;
			if (size > 0 && size + bytes > maxBytes) {
				batches.push(emptyTables());
				size = 0;
			}
			batches[batches.length - 1][table].push(record);
			size += bytes;
		}
	}
	return batches.map((tables) => ({ ...backup, data: tables }));
}

/** Un seul compte rendu pour tous les envois : réussi si tous le sont. */
export function mergeRestoreResults(results: RestoreResult[]): RestoreResult {
	const none = () => ({ imported: 0, skipped: 0, replaced: 0, failed: 0 });
	const merged: RestoreResult = {
		success: results.every((result) => result.success),
		stats: {
			exercises: none(),
			exercise_templates: none(),
			exercise_favorites: none(),
			exercise_share_tokens: none()
		},
		errors: results.flatMap((result) => result.errors)
	};
	for (const { stats } of results) {
		for (const table of TABLES) {
			merged.stats[table].imported += stats[table].imported;
			merged.stats[table].skipped += stats[table].skipped;
			merged.stats[table].replaced += stats[table].replaced;
			merged.stats[table].failed += stats[table].failed;
		}
	}
	return merged;
}
