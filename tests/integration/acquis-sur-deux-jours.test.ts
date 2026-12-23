/**
 * Un acquis se prouve sur deux jours (ADR 0060)
 * =============================================
 *
 * Suivi d'un point du programme (`student_point_state`) : pour chaque modèle, seule la
 * dernière réponse de chaque jour (heure de Paris) est retenue, et un point n'est acquis
 * qu'avec des réussites sur deux jours différents. Les seuils restent ceux du régime.
 *
 * DOIVENT échouer sans la migration `acquis_sur_deux_jours`.
 *
 * `pnpm test:integration tests/integration/acquis-sur-deux-jours.test.ts`
 */

import { afterAll, beforeAll, beforeEach, describe, expect, it } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';

import {
	createServiceRoleClient,
	TestData,
	getKnowledgeSkill,
	setPointRegime,
	insertKnowledgeAttempt,
	createFakeTemplate,
	getSkillStateA,
	cleanupCompetenceTestData
} from '../helpers/competence-referentiel.helpers';

let service: SupabaseClient<Database>;
let studentId: string;
let skillId: string;

/** Instants fixes, en hiver (Paris = UTC + 1) */
const MONDAY = '2026-01-12';
const TUESDAY = '2026-01-13';
const THURSDAY = '2026-01-15';

beforeAll(() => {
	service = createServiceRoleClient();
});

afterAll(async () => {
	await cleanupCompetenceTestData();
});

beforeEach(async () => {
	await cleanupCompetenceTestData();
	studentId = (await TestData.profile().withRole('student').create()).id;
	skillId = (await getKnowledgeSkill(service, 'Nombres entiers', 1)).id;
	await setPointRegime(service, skillId, 'diversite');
});

async function answer(templateId: string, success: boolean, day: string, time = '17:00') {
	await insertKnowledgeAttempt(service, {
		studentId,
		skillId,
		templateId,
		success,
		createdAt: new Date(`${day}T${time}:00Z`)
	});
}

async function stateOf() {
	const state = await getSkillStateA(service, studentId, skillId);
	if (!state) throw new Error('aucun état pour ce point');
	return state;
}

describe('régime diversité (2 modèles)', () => {
	it('deux modèles réussis le même soir : pas acquis, ni à remédier', async () => {
		const [a, b] = [
			await createFakeTemplate(service, studentId),
			await createFakeTemplate(service, studentId)
		];
		await answer(a, true, MONDAY);
		await answer(b, true, MONDAY, '18:00');

		const state = await stateOf();
		expect(state).toMatchObject({
			is_acquired: false,
			needs_remediation: false,
			distinct_template_successes: 2,
			success_days: 1
		});
	});

	it('réussis sur deux jours : acquis', async () => {
		const [a, b] = [
			await createFakeTemplate(service, studentId),
			await createFakeTemplate(service, studentId)
		];
		await answer(a, true, MONDAY);
		await answer(b, true, THURSDAY);
		expect(await stateOf()).toMatchObject({ is_acquired: true, success_days: 2 });
	});

	it('raté trois fois puis réussi le même jour : la journée est réussie', async () => {
		const [a, b] = [
			await createFakeTemplate(service, studentId),
			await createFakeTemplate(service, studentId)
		];
		for (const time of ['15:00', '15:10', '15:20']) await answer(a, false, MONDAY, time);
		await answer(a, true, MONDAY, '15:30');
		expect(await stateOf()).toMatchObject({
			total_successes: 1,
			needs_remediation: false,
			is_acquired: false
		});

		await answer(b, true, THURSDAY);
		expect((await stateOf()).is_acquired).toBe(true);
	});

	it('réussi puis raté le même jour : la journée est ratée, la réussite reste datée', async () => {
		const a = await createFakeTemplate(service, studentId);
		await answer(a, true, MONDAY, '15:00');
		await answer(a, false, MONDAY, '16:00');
		const state = await stateOf();
		expect(state).toMatchObject({ total_successes: 0, success_days: 0 });
		// Un Mathou né d'une réussite ne redevient pas une silhouette
		expect(state.last_success_at).not.toBeNull();
	});

	it('une réponse ancienne insérée après coup ne devient pas la dernière du jour', async () => {
		const a = await createFakeTemplate(service, studentId);
		await answer(a, true, MONDAY, '16:00');
		await answer(a, false, MONDAY, '15:00');
		expect((await stateOf()).total_successes).toBe(1);
	});

	it('le jour est celui de Paris : 22 h 30 et 23 h 30 UTC sont deux jours', async () => {
		const [a, b] = [
			await createFakeTemplate(service, studentId),
			await createFakeTemplate(service, studentId)
		];
		await answer(a, true, MONDAY, '22:30');
		await answer(b, true, MONDAY, '23:30');
		expect(await stateOf()).toMatchObject({ is_acquired: true, success_days: 2 });
	});

	it('un modèle raté trois fois le même soir : à remédier', async () => {
		const a = await createFakeTemplate(service, studentId);
		await answer(a, false, MONDAY, '15:00');
		expect((await stateOf()).needs_remediation).toBe(false);
		await answer(a, false, MONDAY, '15:10');
		await answer(a, false, MONDAY, '15:20');
		expect((await stateOf()).needs_remediation).toBe(true);
	});

	it('deux échecs rattrapés le même jour : pas à remédier', async () => {
		const a = await createFakeTemplate(service, studentId);
		await answer(a, false, MONDAY, '15:00');
		await answer(a, false, MONDAY, '15:10');
		expect((await stateOf()).needs_remediation).toBe(true);
		await answer(a, true, MONDAY, '15:20');
		expect((await stateOf()).needs_remediation).toBe(false);
	});

	it('deux échecs suivis d’une réussite un AUTRE jour : toujours à remédier', async () => {
		const a = await createFakeTemplate(service, studentId);
		await answer(a, false, MONDAY, '15:00');
		await answer(a, false, MONDAY, '15:10');
		await answer(a, true, TUESDAY);
		expect((await stateOf()).needs_remediation).toBe(true);
	});

	it('deux échecs suivis d’une réussite sur un AUTRE modèle : toujours à remédier', async () => {
		const [a, b] = [
			await createFakeTemplate(service, studentId),
			await createFakeTemplate(service, studentId)
		];
		await answer(a, false, MONDAY, '15:00');
		await answer(a, false, MONDAY, '15:10');
		await answer(b, true, MONDAY, '15:20');
		expect((await stateOf()).needs_remediation).toBe(true);
	});

	it('deux modèles ratés, deux jours différents : à remédier', async () => {
		const [a, b] = [
			await createFakeTemplate(service, studentId),
			await createFakeTemplate(service, studentId)
		];
		await answer(a, false, MONDAY);
		await answer(b, false, TUESDAY);
		expect((await stateOf()).needs_remediation).toBe(true);
	});

	it('deux échecs sortis des trois dernières réponses : plus à remédier', async () => {
		const [a, b] = [
			await createFakeTemplate(service, studentId),
			await createFakeTemplate(service, studentId)
		];
		await answer(a, false, MONDAY, '15:00');
		await answer(a, false, MONDAY, '15:10');
		await answer(b, true, TUESDAY, '15:00');
		expect((await stateOf()).needs_remediation).toBe(true);
		await answer(b, true, TUESDAY, '15:10');
		expect((await stateOf()).needs_remediation).toBe(false);
	});

	it('en été aussi, le jour est celui de Paris (UTC + 2)', async () => {
		const [a, b] = [
			await createFakeTemplate(service, studentId),
			await createFakeTemplate(service, studentId)
		];
		await answer(a, true, '2026-06-15', '21:30');
		await answer(b, true, '2026-06-15', '22:30');
		expect(await stateOf()).toMatchObject({ is_acquired: true, success_days: 2 });
	});

	it('acquis puis raté un autre jour : plus acquis', async () => {
		const [a, b] = [
			await createFakeTemplate(service, studentId),
			await createFakeTemplate(service, studentId)
		];
		await answer(a, true, MONDAY);
		await answer(b, true, TUESDAY);
		expect((await stateOf()).is_acquired).toBe(true);
		await answer(a, false, THURSDAY);
		expect((await stateOf()).is_acquired).toBe(false);
	});
});

describe('régime répétition (5 réussites)', () => {
	it('le même modèle réussi dix fois en un soir compte pour une réussite', async () => {
		await setPointRegime(service, skillId, 'fluence');
		const a = await createFakeTemplate(service, studentId);
		for (let i = 0; i < 10; i += 1) await answer(a, true, MONDAY, `15:${10 + i}`);
		expect(await stateOf()).toMatchObject({
			total_successes: 1,
			success_days: 1,
			is_acquired: false
		});
	});

	it('cinq modèles le même soir : pas acquis ; un de plus un autre jour : acquis', async () => {
		await setPointRegime(service, skillId, 'fluence');
		const templates: string[] = [];
		for (let i = 0; i < 5; i += 1) templates.push(await createFakeTemplate(service, studentId));
		for (const [i, id] of templates.entries()) await answer(id, true, MONDAY, `15:${10 + i}`);
		expect(await stateOf()).toMatchObject({ total_successes: 5, is_acquired: false });
		await answer(templates[0], true, THURSDAY);
		expect((await stateOf()).is_acquired).toBe(true);
	});

	it('« à remédier » se lit sur les cinq dernières réponses', async () => {
		await setPointRegime(service, skillId, 'fluence');
		const [a, b] = [
			await createFakeTemplate(service, studentId),
			await createFakeTemplate(service, studentId)
		];
		await answer(a, false, MONDAY, '15:00');
		await answer(a, false, MONDAY, '15:10');
		for (const time of ['15:00', '15:10', '15:20']) await answer(b, true, TUESDAY, time);
		expect((await stateOf()).needs_remediation).toBe(true);
		await answer(b, true, TUESDAY, '15:30');
		expect((await stateOf()).needs_remediation).toBe(false);
	});
});
