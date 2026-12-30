/**
 * Sauvegarde des banques (modèles de questions, images) : qui atteint les routes — base locale requise
 * ============================================================================
 *
 * Question d'accès (David, 2026-12-30) : personne ne gagne d'accès. Les six routes sont à l'admin
 * seul, comme la sauvegarde des exercices (`sauvegarde-exercices-admin.test.ts`) ; un prof, un
 * élève ou un visiteur est refusé AVANT toute lecture, et le client service n'est jamais créé.
 *
 * On appelle les vraies routes avec une vraie session : appeler les fonctions avec le client
 * service ne montrerait pas que la garde passe d'abord.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll, vi } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';

import type { Database } from '#lib/types/database.ts';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { createAuthenticatedClient } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';

// Le client service du serveur lit l'environnement : ici, celui de la pile de TEST
const mocks = vi.hoisted(() => ({ createServiceRoleClient: vi.fn() }));
vi.mock('#lib/server/serviceRoleClient.ts', () => mocks);

import {
	GET as GET_PAGE,
	POST as POST_RESTORE
} from '../../src/routes/api/admin/questions/backup/+server';
import { POST as POST_PREVIEW } from '../../src/routes/api/admin/questions/backup/preview/+server';
import {
	GET as GET_IMAGES,
	POST as POST_IMAGE
} from '../../src/routes/api/admin/backup/images/+server';
import { GET as GET_IMAGE_FILE } from '../../src/routes/api/admin/backup/images/file/+server';

// ============================================================================
// TYPES
// ============================================================================

type Handler = (event: unknown) => Promise<Response>;
type Role = 'admin' | 'teacher' | 'student';
type Account = { id: string; role: Role; client: SupabaseClient<Database> };

// ============================================================================
// CONSTANTES
// ============================================================================

const service = createServiceRoleClient();
const ORIGIN = 'http://localhost';
const PNG = new Uint8Array([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a, 1, 2, 3]);
const FOLDER = `test-acces-${crypto.randomUUID().slice(0, 8)}`;

// ============================================================================
// VARIABLES
// ============================================================================

let admin: Account;
let teacher: Account;
let student: Account;

// ============================================================================
// FONCTIONS
// ============================================================================

async function account(role: Role): Promise<Account> {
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

function json(path: string, body: unknown): Request {
	return new Request(`${ORIGIN}${path}`, { method: 'POST', body: JSON.stringify(body) });
}

function imageForm(path: string, confirm = 'RESTAURER', bank = 'questions'): Request {
	const form = new FormData();
	form.set('confirm', confirm);
	form.set('bank', bank);
	form.set('path', path);
	form.set('file', new File([PNG], 'figure.png'));
	return new Request(`${ORIGIN}/api/admin/backup/images`, { method: 'POST', body: form });
}

/** Les six appels, tels qu'un compte les ferait */
function calls(who: Account | null): Record<string, () => Promise<Response>> {
	const locals = localsOf(who);
	return {
		'lire une page de modèles': () =>
			(GET_PAGE as unknown as Handler)({
				url: new URL(`${ORIGIN}/api/admin/questions/backup`),
				locals
			}),
		'restaurer des modèles': () =>
			(POST_RESTORE as unknown as Handler)({
				request: json('/api/admin/questions/backup', {
					confirm: 'RESTAURER',
					backup: {},
					options: { conflict_strategy: 'replace' }
				}),
				locals
			}),
		'aperçu d’une restauration': () =>
			(POST_PREVIEW as unknown as Handler)({
				request: json('/api/admin/questions/backup/preview', { ids: [] }),
				locals
			}),
		'lister les images': () =>
			(GET_IMAGES as unknown as Handler)({
				url: new URL(`${ORIGIN}/api/admin/backup/images?bank=questions`),
				locals
			}),
		'remettre une image': () =>
			(POST_IMAGE as unknown as Handler)({
				request: imageForm(`${FOLDER}/refusee.png`),
				locals
			}),
		'lire une image': () =>
			(GET_IMAGE_FILE as unknown as Handler)({
				url: new URL(`${ORIGIN}/api/admin/backup/images/file?bank=questions&path=a.png`),
				locals
			})
	};
}

async function storedPaths(): Promise<string[]> {
	const { data } = await service.storage.from('question-images').list(FOLDER);
	return (data ?? []).map((entry) => entry.name);
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	mocks.createServiceRoleClient.mockReturnValue(service);
	await cleanupAllTestData();
	admin = await account('admin');
	teacher = await account('teacher');
	student = await account('student');
});

afterAll(async () => {
	const names = await storedPaths();
	if (names.length > 0) {
		await service.storage.from('question-images').remove(names.map((n) => `${FOLDER}/${n}`));
	}
	await cleanupAllTestData();
});

// ============================================================================
// TESTS
// ============================================================================

describe('refus avant toute lecture', () => {
	it.each([
		['un prof sans mode administration', (): Account | null => teacher, 403],
		['un élève', (): Account | null => student, 403],
		['un visiteur sans session', (): Account | null => null, 401]
	] as const)(
		'%s est refusé par les six routes, sans client service',
		async (_who, get, status) => {
			mocks.createServiceRoleClient.mockClear();

			for (const [name, call] of Object.entries(calls(get()))) {
				await expect(call(), name).rejects.toMatchObject({ status });
			}

			expect(mocks.createServiceRoleClient).not.toHaveBeenCalled();
			expect(await storedPaths()).toEqual([]);
		}
	);
});

describe('l’admin', () => {
	it('lit une page de modèles au format de la sauvegarde', async () => {
		const response = await calls(admin)['lire une page de modèles']();
		const page = await response.json();

		expect(response.status).toBe(200);
		expect(page).toMatchObject({ format: 'chiphre-backup-modeles', version: '1.0' });
		expect(Array.isArray(page.records)).toBe(true);
	});

	it('obtient l’aperçu et la liste des images', async () => {
		const preview = await calls(admin)['aperçu d’une restauration']();
		expect(await preview.json()).toEqual({ present: 0, present_published: 0, absent: 0 });

		const images = await calls(admin)['lister les images']();
		expect(Array.isArray((await images.json()).images)).toBe(true);
	});

	it('ne restaure rien sans le mot de confirmation', async () => {
		const locals = localsOf(admin);
		await expect(
			(POST_RESTORE as unknown as Handler)({
				request: json('/api/admin/questions/backup', {
					confirm: 'oui',
					backup: {},
					options: { conflict_strategy: 'skip' }
				}),
				locals
			})
		).rejects.toMatchObject({ status: 400 });
		await expect(
			(POST_IMAGE as unknown as Handler)({
				request: imageForm(`${FOLDER}/sans-mot.png`, 'oui'),
				locals
			})
		).rejects.toMatchObject({ status: 400 });
		expect(await storedPaths()).toEqual([]);
	});

	it('remet une image, puis la relit', async () => {
		const path = `${FOLDER}/figure.png`;
		const written = await (POST_IMAGE as unknown as Handler)({
			request: imageForm(path),
			locals: localsOf(admin)
		});
		expect(await written.json()).toEqual({ outcome: 'restored' });

		const read = await (GET_IMAGE_FILE as unknown as Handler)({
			url: new URL(
				`${ORIGIN}/api/admin/backup/images/file?bank=questions&path=${encodeURIComponent(path)}`
			),
			locals: localsOf(admin)
		});
		expect(read.headers.get('Content-Type')).toBe('image/png');
		expect(read.headers.get('X-Content-Type-Options')).toBe('nosniff');
		expect([...new Uint8Array(await read.arrayBuffer())]).toEqual([...PNG]);
	});

	it.each([
		['un chemin qui remonte', '../hors.png', 'questions'],
		['un autre compartiment', `${FOLDER}/a.png`, 'message-attachments'],
		['un fichier qui n’est pas une image', `${FOLDER}/page.html`, 'questions']
	])('refuse %s', async (_label, path, bank) => {
		await expect(
			(POST_IMAGE as unknown as Handler)({
				request: imageForm(path, 'RESTAURER', bank),
				locals: localsOf(admin)
			})
		).rejects.toMatchObject({ status: 400 });
	});
});
