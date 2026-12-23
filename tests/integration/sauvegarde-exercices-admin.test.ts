/**
 * Sauvegarde des exercices par les routes de l'admin (écart L238) — base locale requise
 * ============================================================================
 *
 * Question d'accès (tranchée par David le 2026-12-23) : l'admin, par la page de sauvegarde
 * SEULEMENT, lit et restaure tous les exercices, privés du prof compris. Partout ailleurs, la
 * RLS les lui cache toujours (vérifié ici) ; un autre compte est refusé avant toute lecture.
 *
 * On appelle les vraies routes avec une vraie session : appeler `exportBackupJSON` avec le client
 * service ne montrerait pas quel client la route utilise.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll, vi } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';

import type { Database } from '#lib/types/database.ts';
import type { ExerciseBackup, RestoreResult } from '#lib/server/validation/backup.ts';
import { restoreFromBackup } from '#lib/server/admin/exercise-backup.ts';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { createAuthenticatedClient } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';

// Le client service du serveur lit l'environnement : ici, celui de la pile de TEST
const mocks = vi.hoisted(() => ({ createServiceRoleClient: vi.fn() }));
vi.mock('#lib/server/serviceRoleClient.ts', () => mocks);

import { GET, POST } from '../../src/routes/api/admin/exercises/backup/+server';
import { GET as GET_STATS } from '../../src/routes/api/admin/exercises/backup-stats/+server';

// ============================================================================
// TYPES
// ============================================================================

type Handler = (event: unknown) => Promise<Response>;
type Account = { id: string; role: string; client: SupabaseClient<Database> };

// ============================================================================
// CONSTANTES
// ============================================================================

const service = createServiceRoleClient();
const BACKUP_URL = 'http://localhost/api/admin/exercises/backup';

// ============================================================================
// VARIABLES
// ============================================================================

let admin: Account;
let teacher: Account;
let privateId: string;
let publicId: string;
let templateId: string;

// ============================================================================
// FONCTIONS
// ============================================================================

async function account(role: 'admin' | 'teacher'): Promise<Account> {
	const profile = await TestData.profile().withRole(role).create();
	return { id: profile.id, role, client: await createAuthenticatedClient(profile.email) };
}

function localsOf(who: Account | null) {
	return {
		user: who && { id: who.id },
		profile: who && { id: who.id, role: who.role, email: `${who.role}@example.test` },
		supabase: who?.client
	};
}

/** Le fichier rendu par la route, réduit à ce que CE test a créé (la base a d'autres restes) */
async function download(who: Account | null): Promise<ExerciseBackup> {
	const response = await (GET as unknown as Handler)({
		url: new URL(BACKUP_URL),
		locals: localsOf(who)
	});
	const backup: ExerciseBackup = await response.json();
	const mine = (record: { created_by: string | null }) => record.created_by === teacher.id;
	return {
		...backup,
		data: {
			exercises: backup.data.exercises.filter(mine),
			exercise_templates: backup.data.exercise_templates.filter(mine),
			exercise_favorites: backup.data.exercise_favorites.filter((f) => f.user_id === teacher.id),
			exercise_share_tokens: backup.data.exercise_share_tokens.filter(mine)
		}
	};
}

async function restore(
	who: Account,
	backup: ExerciseBackup,
	conflict_strategy: 'skip' | 'replace'
): Promise<RestoreResult> {
	const request = new Request(BACKUP_URL, {
		method: 'POST',
		body: JSON.stringify({ confirm: 'RESTAURER', backup, options: { conflict_strategy } })
	});
	const response = await (POST as unknown as Handler)({ request, locals: localsOf(who) });
	return response.json();
}

async function mustWrite(query: PromiseLike<{ error: { message: string } | null }>) {
	const { error } = await query;
	if (error) throw new Error(error.message);
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	mocks.createServiceRoleClient.mockReturnValue(service);
	await cleanupAllTestData();
	teacher = await account('teacher');
	admin = await account('admin');
	privateId = (await TestData.exercise(teacher.id).create()).id;
	publicId = (await TestData.exercise(teacher.id).create()).id;
	await mustWrite(
		service.from('exercises').update({ is_public: false, title: 'Privé' }).eq('id', privateId)
	);
	await mustWrite(
		service.from('exercises').update({ is_public: true, title: 'Public' }).eq('id', publicId)
	);
	templateId = crypto.randomUUID();
	await mustWrite(
		service.from('exercise_templates').insert({
			id: templateId,
			title: 'Modèle du prof',
			template_data: {},
			is_system: false,
			created_by: teacher.id
		})
	);
	await mustWrite(
		service.from('exercise_favorites').insert({ user_id: teacher.id, exercise_id: privateId })
	);
	await mustWrite(
		service.from('exercise_share_tokens').insert({
			exercise_id: privateId,
			token: `jeton-de-test-${crypto.randomUUID()}`,
			created_by: teacher.id
		})
	);
});

afterAll(async () => {
	await service.from('exercise_templates').delete().eq('id', templateId);
	// Le nettoyage commun retire le prof, pas ses exercices
	await mustWrite(service.from('exercises').delete().eq('created_by', teacher.id));
	await cleanupAllTestData();
});

// ============================================================================
// TESTS
// ============================================================================

describe('accès', () => {
	it('hors de la sauvegarde, l’admin ne lit toujours pas l’exercice privé', async () => {
		const { data, error } = await admin.client
			.from('exercises')
			.select('id')
			.in('id', [privateId, publicId]);
		expect(error).toBeNull();
		expect(data).toEqual([{ id: publicId }]);
	});

	it('prof sans mode administration : 403 ; sans session : 401 ; aucun client service', async () => {
		mocks.createServiceRoleClient.mockClear();
		await expect(download(teacher)).rejects.toMatchObject({ status: 403 });
		await expect(download(null)).rejects.toMatchObject({ status: 401 });
		await expect(
			restore(teacher, {} as unknown as ExerciseBackup, 'replace')
		).rejects.toMatchObject({ status: 403 });
		await expect(
			(GET_STATS as unknown as Handler)({ locals: localsOf(teacher) })
		).rejects.toMatchObject({ status: 403 });
		expect(mocks.createServiceRoleClient).not.toHaveBeenCalled();
	});
});

describe('téléchargement par l’admin', () => {
	it('public et privé y sont, avec leur version, et ce qui se rattache au privé', async () => {
		const { data } = await download(admin);
		for (const id of [publicId, privateId]) {
			expect(data.exercises.find((e) => e.id === id)?.versions).toHaveLength(1);
		}
		expect(data.exercise_templates.map((t) => t.id)).toContain(templateId);
		expect(data.exercise_favorites.map((f) => f.exercise_id)).toEqual([privateId]);
		expect(data.exercise_share_tokens.map((t) => t.exercise_id)).toEqual([privateId]);
	});

	it('le nombre affiché sur la page est le vrai', async () => {
		const response = await (GET_STATS as unknown as Handler)({ locals: localsOf(admin) });
		const { count } = await service.from('exercises').select('id', { count: 'exact', head: true });
		expect(count).toBeGreaterThanOrEqual(2);
		expect((await response.json()).exercises).toBe(count);
	});
});

describe('restauration par l’admin', () => {
	it('un exercice supprimé revient : privé, au nom du prof, avec sa version', async () => {
		const backup = await download(admin);
		await mustWrite(service.from('exercises').delete().eq('id', privateId));

		const result = await restore(admin, backup, 'skip');
		expect(result.errors).toEqual([]);
		const { data } = await service
			.from('exercises')
			.select('title, is_public, created_by, exercise_versions(number)')
			.eq('id', privateId)
			.single();
		expect(data).toEqual({
			title: 'Privé',
			is_public: false,
			created_by: teacher.id,
			exercise_versions: [{ number: 1 }]
		});
	});

	it('« remplacer » remet le titre sauvegardé', async () => {
		const backup = await download(admin);
		await mustWrite(service.from('exercises').update({ title: 'Titre abîmé' }).eq('id', publicId));

		const result = await restore(admin, backup, 'replace');
		expect(result.errors).toEqual([]);
		expect(result.stats.exercises).toEqual({ imported: 0, skipped: 0, replaced: 2, failed: 0 });
		const { data } = await service.from('exercises').select('title').eq('id', publicId).single();
		expect(data?.title).toBe('Public');
	});

	it('une ligne que la base n’a pas modifiée est un échec, jamais « remplacée »', async () => {
		const backup = await download(admin);
		const only: ExerciseBackup = {
			...backup,
			data: {
				exercises: backup.data.exercises.filter((e) => e.id === publicId),
				exercise_templates: [],
				exercise_favorites: [],
				exercise_share_tokens: []
			}
		};
		// Client soumis à la RLS : il lit l'exercice public, et sa modification touche zéro ligne
		const result = await restoreFromBackup(admin.client, only, { conflict_strategy: 'replace' });
		expect(result.success).toBe(false);
		expect(result.stats.exercises).toEqual({ imported: 0, skipped: 0, replaced: 0, failed: 1 });
	});
});

describe('ce que « remplacer » ou un fichier forgé ne peut pas faire', () => {
	it('un lien de partage révoqué depuis la sauvegarde reste révoqué', async () => {
		await mustWrite(
			service.from('exercise_share_tokens').insert({
				exercise_id: privateId,
				token: `jeton-de-test-${crypto.randomUUID()}`,
				created_by: teacher.id
			})
		);
		const backup = await download(admin);
		const [link] = backup.data.exercise_share_tokens;
		expect(link.is_active).toBe(true);
		await mustWrite(
			service.from('exercise_share_tokens').update({ is_active: false }).eq('id', link.id)
		);

		expect((await restore(admin, backup, 'replace')).errors).toEqual([]);
		const { data } = await service
			.from('exercise_share_tokens')
			.select('is_active')
			.eq('id', link.id)
			.single();
		expect(data?.is_active).toBe(false);
	});

	it('un exercice n’est jamais attribué à un élève', async () => {
		const student = await TestData.profile().withRole('student').create();
		const backup = await download(admin);
		const [model] = backup.data.exercises;
		const id = crypto.randomUUID();
		const forged: ExerciseBackup = {
			...backup,
			data: {
				exercises: [{ ...model, id, slug: null, created_by: student.id }],
				exercise_templates: [],
				exercise_favorites: [],
				exercise_share_tokens: []
			}
		};
		const result = await restore(admin, forged, 'skip');
		expect(result.success).toBe(false);
		const { data } = await service.from('exercises').select('id').eq('id', id);
		expect(data).toEqual([]);
	});
});

describe('plus de 1000 exercices', () => {
	it('tous dans le fichier, étiquettes comprises', async () => {
		const { data: model } = await service
			.from('exercises')
			.select('*')
			.eq('id', privateId)
			.single();
		if (!model) throw new Error('exercice modèle introuvable');
		// Colonnes recopiées sans celles qui sont uniques ou calculées par la base
		const rows = Array.from({ length: 1005 }, (_, i) => ({
			title: `Lot ${i}`,
			category: model.category,
			distribution_mode: model.distribution_mode,
			variables: model.variables,
			is_public: false,
			created_by: teacher.id
		}));
		const { data: added, error } = await service.from('exercises').insert(rows).select('id');
		if (error) throw new Error(error.message);
		const lastId = added[added.length - 1].id;
		const { data: tags } = await service.rpc('resolve_tag_ids', { p_names: ['lot-sauvegarde'] });
		await mustWrite(
			service
				.from('resource_tags')
				.insert({ resource_kind: 'exercise', resource_id: lastId, tag_id: (tags ?? [])[0].id })
		);

		const { data } = await download(admin);
		expect(new Set(data.exercises.map((e) => e.id)).size).toBe(1007);
		expect(data.exercises.find((e) => e.id === lastId)?.tags).toEqual(['lot-sauvegarde']);
	});
});
