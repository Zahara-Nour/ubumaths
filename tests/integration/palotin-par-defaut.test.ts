/**
 * Palotin tiré au hasard dès la création du compte (chantier `palotin-par-defaut`)
 * ================================================================================
 *
 * Décisions de David du 2026-12-08 :
 *   - un élève reçoit un Palotin tiré au hasard dès la création de son profil (plus de quiz
 *     qui l'arrête à l'arrivée) ; `chosen_at` vide = tiré, pas encore choisi ;
 *   - un bandeau du tableau de bord l'invite à choisir ; il peut le fermer (retenu en base) ;
 *   - choisir depuis le bandeau est gratuit et ne compte pas comme un changement ; derrière,
 *     la règle de toujours (1er changement gratuit, ensuite 50 gidouilles) ;
 *   - accès : l'élève et le prof lisent les deux dates comme le reste de la fiche ; seul le
 *     serveur les écrit.
 *
 * Vrais comptes, vraie RLS, vraies routes (client service branché sur la base locale).
 *
 * `pnpm test:integration tests/integration/palotin-par-defaut.test.ts`
 *
 * @vitest-environment node
 */

import { describe, it, expect, beforeAll, afterAll, vi } from 'vitest';
import { createClient, type SupabaseClient, type User } from '@supabase/supabase-js';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

// Les routes écrivent au client service : le brancher sur la base LOCALE.
vi.mock('#lib/server/serviceRoleClient.ts', async () => {
	const helpers = await import('../helpers/database/trigger-test-helpers');
	return { createServiceRoleClient: helpers.createServiceRoleClient };
});

import { POST as chooseBuddyRoute } from '../../src/routes/api/student/buddy/+server';
import { POST as changeBuddyRoute } from '../../src/routes/api/student/buddy/change/+server';
import { POST as dismissReminderRoute } from '../../src/routes/api/student/buddy/choice-reminder/+server';

// Types
type Person = { id: string; client: SupabaseClient<Database> };

// Constantes
const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const PALOTINS = ['giron', 'pile', 'cotice'];

// Variables
const service = createServiceRoleClient();
let teacher: Person;

// Functions
async function clientFor(email: string): Promise<SupabaseClient<Database>> {
	const client = createClient<Database>(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

async function person(role: 'student' | 'teacher'): Promise<Person> {
	const profile = await TestData.profile().withRole(role).create();
	return { id: profile.id, client: await clientFor(profile.email) };
}

function buildLocals(p: Person): App.Locals {
	const user = { id: p.id } as User;
	return {
		supabase: p.client as unknown as App.Locals['supabase'],
		safeGetSession: vi.fn().mockResolvedValue({ user, session: null }),
		user,
		requestId: crypto.randomUUID()
	} as unknown as App.Locals;
}

function postRequest(body: unknown): Request {
	return new Request('http://localhost/x', {
		method: 'POST',
		headers: { 'Content-Type': 'application/json' },
		body: JSON.stringify(body)
	});
}

/** La ligne Palotin relue HORS RLS. */
async function buddyRow(studentId: string) {
	const { data, error } = await service
		.from('student_buddies')
		.select('*')
		.eq('student_id', studentId)
		.maybeSingle();
	expect(error).toBeNull();
	return data;
}

async function gidouilles(studentId: string): Promise<number> {
	const { data, error } = await service
		.from('profiles')
		.select('gidouilles')
		.eq('id', studentId)
		.single();
	expect(error).toBeNull();
	return data?.gidouilles ?? 0;
}

/** Un Palotin différent de `type`. */
function another(type: string): 'giron' | 'pile' | 'cotice' {
	return type === 'giron' ? 'pile' : 'giron';
}

// Tests
describe('Palotin tiré au hasard dès la création du compte', () => {
	beforeAll(async () => {
		await cleanupAllTestData();
		teacher = await person('teacher');
	}, 120_000);

	afterAll(async () => {
		await cleanupAllTestData();
	});

	describe('création du profil', () => {
		it('un élève neuf a un Palotin tiré, pas encore choisi, rappel ouvert', async () => {
			const student = await person('student');
			const row = await buddyRow(student.id);

			expect(row).not.toBeNull();
			expect(PALOTINS).toContain(row?.palotin_type);
			expect(row).toMatchObject({
				chosen_at: null,
				choice_reminder_dismissed_at: null,
				change_count: 0,
				xp: 0,
				level: 1
			});
		});

		it('le tirage varie d’un élève à l’autre', async () => {
			const types = new Set<string>();
			for (let i = 0; i < 12; i++) {
				const { id } = await TestData.profile().withRole('student').create();
				types.add((await buddyRow(id))?.palotin_type ?? '');
			}
			// 12 tirages tous identiques : probabilité 3 × (1/3)^12, moins d'un sur 170 000
			expect(types.size).toBeGreaterThan(1);
		}, 60_000);
	});

	describe('choisir depuis le rappel (route du quiz)', () => {
		it('autre Palotin : gratuit, ne compte pas comme un changement, noté choisi', async () => {
			const student = await person('student');
			const before = await buddyRow(student.id);
			const target = another(before?.palotin_type ?? 'giron');

			const response = await chooseBuddyRoute({
				locals: buildLocals(student),
				request: postRequest({ palotinType: target })
			} as never);

			expect(response.ok).toBe(true);
			const after = await buddyRow(student.id);
			expect(after?.palotin_type).toBe(target);
			expect(after?.change_count).toBe(0);
			expect(after?.chosen_at).toEqual(expect.any(String));
		});

		it('même Palotin que le tiré : noté choisi, le rappel disparaît', async () => {
			const student = await person('student');
			const drawn = (await buddyRow(student.id))?.palotin_type;

			const response = await chooseBuddyRoute({
				locals: buildLocals(student),
				request: postRequest({ palotinType: drawn })
			} as never);

			expect(response.ok).toBe(true);
			const after = await buddyRow(student.id);
			expect(after?.palotin_type).toBe(drawn);
			expect(after?.chosen_at).toEqual(expect.any(String));
		});

		it('déjà choisi : 409, rien ne change', async () => {
			const student = await person('student');
			const first = another((await buddyRow(student.id))?.palotin_type ?? 'giron');
			await chooseBuddyRoute({
				locals: buildLocals(student),
				request: postRequest({ palotinType: first })
			} as never);

			await expect(
				chooseBuddyRoute({
					locals: buildLocals(student),
					request: postRequest({ palotinType: 'cotice' === first ? 'pile' : 'cotice' })
				} as never)
			).rejects.toMatchObject({ status: 409 });
			expect((await buddyRow(student.id))?.palotin_type).toBe(first);
		});

		it('après ce choix, le 1er changement reste gratuit et compte', async () => {
			const student = await person('student');
			const chosen = another((await buddyRow(student.id))?.palotin_type ?? 'giron');
			await chooseBuddyRoute({
				locals: buildLocals(student),
				request: postRequest({ palotinType: chosen })
			} as never);
			const coins = await gidouilles(student.id);

			const response = await changeBuddyRoute({
				locals: buildLocals(student),
				request: postRequest({ newPalotinType: another(chosen) })
			} as never);

			expect(response.status).toBe(200);
			const after = await buddyRow(student.id);
			expect(after?.palotin_type).toBe(another(chosen));
			expect(after?.change_count).toBe(1);
			expect(await gidouilles(student.id)).toBe(coins);
		});
	});

	describe('changer par le chemin habituel avant d’avoir choisi', () => {
		it('gratuit, ne compte pas, noté choisi', async () => {
			const student = await person('student');
			const target = another((await buddyRow(student.id))?.palotin_type ?? 'giron');

			const response = await changeBuddyRoute({
				locals: buildLocals(student),
				request: postRequest({ newPalotinType: target })
			} as never);

			expect(response.status).toBe(200);
			const after = await buddyRow(student.id);
			expect(after?.palotin_type).toBe(target);
			expect(after?.change_count).toBe(0);
			expect(after?.chosen_at).toEqual(expect.any(String));
		});
	});

	describe('fermer le rappel', () => {
		it('la route note la fermeture', async () => {
			const student = await person('student');

			const response = await dismissReminderRoute({
				locals: buildLocals(student)
			} as never);

			expect(response.status).toBe(200);
			const after = await buddyRow(student.id);
			expect(after?.choice_reminder_dismissed_at).toEqual(expect.any(String));
			expect(after?.chosen_at).toBeNull();
		});

		it('l’élève ne peut pas écrire lui-même les deux dates (0 ligne)', async () => {
			const student = await person('student');

			const { data, error } = await student.client
				.from('student_buddies')
				.update({
					chosen_at: new Date().toISOString(),
					choice_reminder_dismissed_at: new Date().toISOString()
				})
				.eq('student_id', student.id)
				.select('student_id');

			expect(error).toBeNull();
			expect(data).toEqual([]);
			expect(await buddyRow(student.id)).toMatchObject({
				chosen_at: null,
				choice_reminder_dismissed_at: null
			});
		});
	});

	describe('lectures', () => {
		it('l’élève lit ses deux dates', async () => {
			const student = await person('student');
			const { data, error } = await student.client
				.from('student_buddies')
				.select('chosen_at, choice_reminder_dismissed_at')
				.eq('student_id', student.id);

			expect(error).toBeNull();
			expect(data).toEqual([{ chosen_at: null, choice_reminder_dismissed_at: null }]);
		});

		it('un autre élève ne les lit pas', async () => {
			const student = await person('student');
			const other = await person('student');
			const { data, error } = await other.client
				.from('student_buddies')
				.select('chosen_at')
				.eq('student_id', student.id);

			expect(error).toBeNull();
			expect(data).toEqual([]);
		});

		it('le prof lit les dates de ses élèves', async () => {
			const student = await person('student');
			const classe = await TestData.class().create();
			const { error: membre } = await service
				.from('class_members')
				.insert({ class_id: classe.id, student_id: student.id, status: 'active' });
			if (membre) throw new Error(`décor : classe : ${membre.message}`);

			const { data, error } = await teacher.client
				.from('student_buddies')
				.select('student_id, chosen_at')
				.eq('student_id', student.id);

			expect(error).toBeNull();
			expect(data).toEqual([{ student_id: student.id, chosen_at: null }]);
		});
	});
});
