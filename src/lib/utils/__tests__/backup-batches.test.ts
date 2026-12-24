import { describe, it, expect } from 'vitest';
import { mergeRestoreResults, splitBackup } from '../backup-batches';
import type { RestoreResult } from '#lib/server/validation/backup.ts';

type Batch = { version: string; data: Record<string, { id: string }[]> };

const record = (id: string, size = 100) => ({ id, text: 'é'.repeat(size) });

function backupOf(exercises: unknown[], tokens: unknown[] = []) {
	return {
		version: '1.0',
		data: {
			exercises,
			exercise_templates: [],
			exercise_favorites: [],
			exercise_share_tokens: tokens
		}
	};
}

const idsOf = (batches: unknown[], table: string) =>
	(batches as Batch[]).map((batch) => batch.data[table].map((r) => r.id));

describe('splitBackup', () => {
	it('petit fichier : un seul envoi, identique', () => {
		const backup = backupOf([record('a')], [record('t')]);
		expect(splitBackup(backup)).toEqual([backup]);
	});

	it('gros fichier : chaque envoi sous la limite en OCTETS, rien de perdu, liens à la fin', () => {
		const backup = backupOf([record('a'), record('b'), record('c')], [record('t')]);
		// Un enregistrement pèse un peu plus de 200 octets (« é » en vaut deux)
		const batches = splitBackup(backup, 500);
		expect(idsOf(batches, 'exercises')).toEqual([['a', 'b'], ['c']]);
		expect(idsOf(batches, 'exercise_share_tokens')).toEqual([[], ['t']]);
		expect((batches as Batch[]).every((batch) => batch.version === '1.0')).toBe(true);
	});

	it('un exercice plus gros que la limite part seul', () => {
		const batches = splitBackup(backupOf([record('a'), record('gros', 900), record('b')]), 500);
		expect(idsOf(batches, 'exercises')).toEqual([['a'], ['gros'], ['b']]);
	});

	it('sauvegarde vide, ou fichier d’une autre forme : rendu tel quel, au serveur de répondre', () => {
		expect(splitBackup(backupOf([]))).toEqual([backupOf([])]);
		for (const other of [null, [], 'texte', { data: { exercises: [] } }]) {
			expect(splitBackup(other)).toEqual([other]);
		}
	});
});

describe('mergeRestoreResults', () => {
	it('additionne les comptes et garde toutes les erreurs', () => {
		const result = (success: boolean, imported: number): RestoreResult => ({
			success,
			stats: {
				exercises: { imported, skipped: 1, replaced: 0, failed: success ? 0 : 1 },
				exercise_templates: { imported: 0, skipped: 0, replaced: 0, failed: 0 },
				exercise_favorites: { imported: 0, skipped: 0, replaced: 0, failed: 0 },
				exercise_share_tokens: { imported: 0, skipped: 0, replaced: 0, failed: 0 }
			},
			errors: success ? [] : [{ table: 'exercises', record_id: 'x', error: 'refus' }]
		});
		const merged = mergeRestoreResults([result(true, 2), result(false, 3)]);
		expect(merged.success).toBe(false);
		expect(merged.stats.exercises).toEqual({ imported: 5, skipped: 2, replaced: 0, failed: 1 });
		expect(merged.errors).toHaveLength(1);
	});
});
