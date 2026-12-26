/**
 * La date d'une réponse est posée par la base
 * ===========================================
 *
 * Un acquis demande des réussites sur deux jours différents (ADR 0060) : la date d'une trace
 * ne peut pas venir de l'élève. Le client service garde le droit de dater (reprises, tests).
 *
 * DOIT échouer sans la migration `date_reponse_posee_par_la_base`.
 *
 * `pnpm test:integration tests/integration/date-reponse-posee-par-le-serveur.test.ts`
 */

import { afterAll, beforeAll, beforeEach, describe, expect, it } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';

import {
	createServiceRoleClient,
	createAuthenticatedClient,
	TestData,
	createFakeTemplate,
	cleanupCompetenceTestData
} from '../helpers/competence-referentiel.helpers';

const DAY_MS = 24 * 3600 * 1000;

let service: SupabaseClient<Database>;
let student: { id: string; client: SupabaseClient<Database>; templateId: string };

beforeAll(() => {
	service = createServiceRoleClient();
});

afterAll(async () => {
	await cleanupCompetenceTestData();
});

beforeEach(async () => {
	await cleanupCompetenceTestData();
	const profile = await TestData.profile().withRole('student').create();
	student = {
		id: profile.id,
		client: await createAuthenticatedClient(profile.email),
		templateId: await createFakeTemplate(service, profile.id)
	};
});

/** Insère une trace datée et rend la date réellement gardée */
async function storedDate(client: SupabaseClient<Database>, createdAt?: Date): Promise<number> {
	const { data, error } = await client
		.from('skill_attempts')
		.insert({
			student_id: student.id,
			template_id: student.templateId,
			success: true,
			source: 'auto',
			...(createdAt ? { created_at: createdAt.toISOString() } : {})
		})
		.select('created_at')
		.single();
	if (error) throw new Error(error.message);
	return new Date(data.created_at).getTime();
}

describe('date d’une réponse écrite avec le jeton de l’élève', () => {
	it.each([
		['hier', -DAY_MS],
		['demain', DAY_MS]
	])('datée de « %s » : gardée à la date du moment', async (_label, shift) => {
		const stored = await storedDate(student.client, new Date(Date.now() + shift));
		expect(Math.abs(stored - Date.now())).toBeLessThan(60_000);
	});

	it('sans date : écrite comme avant, à la date du moment', async () => {
		const stored = await storedDate(student.client);
		expect(Math.abs(stored - Date.now())).toBeLessThan(60_000);
	});
});

it('le client service garde la date donnée', async () => {
	const yesterday = new Date(Date.now() - DAY_MS);
	expect(await storedDate(service, yesterday)).toBe(yesterday.getTime());
});
