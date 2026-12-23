/**
 * Sauvegarde des exercices avec le compte ADMIN (écart L238) — base locale requise
 * ============================================================================
 *
 * La route `/api/admin/exercises/backup` lit et écrit avec le client de l'admin, soumis à la
 * RLS : `versions-exercices-sauvegarde.test.ts`, lui, passe par le client service et ne voit
 * pas un refus. Ici, vraie session admin.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';

import type { Database } from '#lib/types/database.ts';
import {
	exportBackupJSON,
	getBackupStats,
	restoreFromBackup
} from '#lib/server/admin/exercise-backup.ts';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { createAuthenticatedClient } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';

const service = createServiceRoleClient();
const ADMIN_EMAIL = 'admin-sauvegarde@example.test';

let admin: SupabaseClient<Database>;
let privateId: string;
let publicId: string;

beforeAll(async () => {
	await cleanupAllTestData();
	const teacher = await TestData.profile().withRole('teacher').create();
	const adminProfile = await TestData.profile().withRole('admin').create();
	admin = await createAuthenticatedClient(adminProfile.email);
	privateId = (await TestData.exercise(teacher.id).create()).id;
	publicId = (await TestData.exercise(teacher.id).create()).id;
	for (const [id, isPublic] of [
		[privateId, false],
		[publicId, true]
	] as const) {
		const { error } = await service.from('exercises').update({ is_public: isPublic }).eq('id', id);
		if (error) throw new Error(error.message);
	}
});

afterAll(async () => {
	await cleanupAllTestData();
});

describe('sauvegarde faite par l’admin', () => {
	it('témoin : l’exercice public y est, avec sa version', async () => {
		const backup = await exportBackupJSON(admin, ADMIN_EMAIL);
		const record = backup.data.exercises.find((e) => e.id === publicId);
		expect(record?.versions).toHaveLength(1);
	});

	it('l’exercice privé du prof y est, avec sa version', async () => {
		const backup = await exportBackupJSON(admin, ADMIN_EMAIL);
		const record = backup.data.exercises.find((e) => e.id === privateId);
		expect(record?.versions).toHaveLength(1);
	});

	it('le compte affiché sur la page les compte tous', async () => {
		expect((await getBackupStats(admin)).exercises).toBe(2);
	});
});

describe('restauration faite par l’admin', () => {
	it('un exercice supprimé revient, avec sa version', async () => {
		const backup = await exportBackupJSON(service, ADMIN_EMAIL);
		await service.from('exercises').delete().eq('id', privateId);
		const result = await restoreFromBackup(admin, backup, { conflict_strategy: 'skip' });
		expect(result.errors).toEqual([]);
		const { data } = await service
			.from('exercise_versions')
			.select('number')
			.eq('exercise_id', privateId);
		expect(data).toEqual([{ number: 1 }]);
	});

	it('« remplacer » remet le titre sauvegardé', async () => {
		const backup = await exportBackupJSON(service, ADMIN_EMAIL);
		const title = backup.data.exercises.find((e) => e.id === publicId)?.title;
		await service.from('exercises').update({ title: 'Titre abîmé' }).eq('id', publicId);
		const result = await restoreFromBackup(admin, backup, { conflict_strategy: 'replace' });
		const { data } = await service.from('exercises').select('title').eq('id', publicId).single();
		expect({ title: data?.title, stats: result.stats.exercises, errors: result.errors }).toEqual({
			title,
			stats: { imported: 0, skipped: 0, replaced: 2, failed: 0 },
			errors: []
		});
	});
});
