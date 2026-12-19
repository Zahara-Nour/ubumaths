/**
 * Conservation des signalements (écart D48) : capture retirée, puis signalement effacé
 * ===================================================================================
 *
 * Décision de David (2026-12-19) : un signalement part 90 jours après son traitement, 1 an
 * au plus après son envoi, avec sa capture ; si la capture résiste, le signalement est
 * gardé et repris la semaine suivante. Base et stockage simulés en mémoire.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { purgeExpiredBugReports, RETENTION_BATCH_LIMIT } from '../bug-reports-retention';

// ============================================================================
// TYPES
// ============================================================================

interface Report {
	id: string;
	user_id: string;
	screenshot_path: string | null;
	/** Fichiers du dossier <auteur>/<rapport>/ (rendus par list_expired_bug_reports). */
	storage_paths: string[];
}

// ============================================================================
// CONSTANTES
// ============================================================================

const AUTEUR = '11111111-1111-4111-8111-111111111111';
const R1 = '22222222-2222-4222-8222-222222222221';
const R2 = '22222222-2222-4222-8222-222222222222';
const R3 = '22222222-2222-4222-8222-222222222223';
const BUCKET = 'bug-report-screenshots';

// ============================================================================
// VARIABLES
// ============================================================================

let reports: Map<string, Report>;
let files: Set<string>;
let resisting: Set<string>;
let listError: { message: string } | null;
let rpc: ReturnType<typeof vi.fn>;

// ============================================================================
// FUNCTIONS
// ============================================================================

function capture(id: string): string {
	return `${AUTEUR}/${id}/capture.png`;
}

function addReport(id: string, withScreenshot: boolean, extraFiles: string[] = []): void {
	const path = withScreenshot ? capture(id) : null;
	const folder = [...(path ? [path] : []), ...extraFiles.map((f) => `${AUTEUR}/${id}/${f}`)];
	reports.set(id, { id, user_id: AUTEUR, screenshot_path: path, storage_paths: folder });
	for (const f of folder) files.add(f);
}

/** Client de service simulé : rapports en mémoire, stockage en mémoire. */
function fakeClient(): SupabaseClient<Database> {
	rpc = vi.fn(async (name: string) => {
		if (name !== 'list_expired_bug_reports') throw new Error(`rpc inattendue : ${name}`);
		if (listError) return { data: null, error: listError };
		return { data: [...reports.values()], error: null };
	});

	const from = (table: string) => {
		if (table !== 'bug_reports') throw new Error(`table inattendue : ${table}`);
		return {
			select: () => ({
				eq: (_col: string, id: string) => ({
					maybeSingle: async () => ({ data: reports.get(id) ?? null, error: null })
				})
			}),
			delete: () => ({
				eq: (_col: string, id: string) => ({
					select: async () => {
						const existed = reports.delete(id);
						return { data: existed ? [{ id }] : [], error: null };
					}
				})
			})
		};
	};

	const storage = {
		from: (bucket: string) => ({
			remove: async (paths: string[]) => {
				expect(bucket).toBe(BUCKET);
				if (paths.some((p) => resisting.has(p))) {
					return { data: null, error: { message: 'stockage indisponible' } };
				}
				const removed = paths.filter((p) => files.delete(p)).map((name) => ({ name }));
				return { data: removed, error: null };
			}
		})
	};

	return { rpc, from, storage } as unknown as SupabaseClient<Database>;
}

// ============================================================================
// TESTS
// ============================================================================

beforeEach(() => {
	reports = new Map();
	files = new Set();
	resisting = new Set();
	listError = null;
});

describe('purgeExpiredBugReports', () => {
	it('retire la capture puis efface le signalement ; sans capture, efface la ligne', async () => {
		addReport(R1, true);
		addReport(R2, false);

		const result = await purgeExpiredBugReports(fakeClient());

		expect(result).toEqual({ listed: 2, deleted: 2, failed: 0 });
		expect(reports.size).toBe(0);
		expect(files.size).toBe(0);
		expect(rpc).toHaveBeenCalledWith('list_expired_bug_reports', {
			p_limit: RETENTION_BATCH_LIMIT
		});
	});

	it('une capture qui résiste : signalement gardé, compté en échec ; les autres partent', async () => {
		addReport(R1, true);
		addReport(R2, true);
		addReport(R3, false);
		resisting.add(capture(R2));

		const result = await purgeExpiredBugReports(fakeClient());

		expect(result).toEqual({ listed: 3, deleted: 2, failed: 1 });
		expect([...reports.keys()]).toEqual([R2]);
		expect(files.has(capture(R2))).toBe(true);
	});

	it('tous les fichiers du dossier du signalement partent avant la ligne', async () => {
		// Capture actuelle et ancienne capture restée (retrait « au mieux » échoué).
		addReport(R1, true, ['ancienne.png']);

		const result = await purgeExpiredBugReports(fakeClient());

		expect(result).toEqual({ listed: 1, deleted: 1, failed: 0 });
		expect(files.size).toBe(0);
		expect(reports.size).toBe(0);
	});

	it('un fichier du dossier qui résiste garde le signalement', async () => {
		addReport(R1, true, ['ancienne.png']);
		resisting.add(`${AUTEUR}/${R1}/ancienne.png`);

		const result = await purgeExpiredBugReports(fakeClient());

		expect(result).toEqual({ listed: 1, deleted: 0, failed: 1 });
		expect(reports.has(R1)).toBe(true);
	});

	it('rien d’expiré : rien à faire', async () => {
		const result = await purgeExpiredBugReports(fakeClient());
		expect(result).toEqual({ listed: 0, deleted: 0, failed: 0 });
	});

	it('une liste illisible lève : elle ne passe pas pour « rien à effacer »', async () => {
		listError = { message: 'panne' };
		await expect(purgeExpiredBugReports(fakeClient())).rejects.toThrow('panne');
	});
});
