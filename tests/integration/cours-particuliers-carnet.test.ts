/**
 * Prochains cours dans le carnet de liaison, fuseau de l'élève (`classes.time_zone`)
 * =================================================================================
 *
 * Phase 0 validée par David le 2026-12-27 (journal `horaires-cours-particuliers-progress.md`) :
 *   - le parent, par son lien, lit les prochains cours de la classe de son enfant : date, heures,
 *     annulé ou déplacé, rien d'autre (S3) ; nom et dates des vacances, jamais l'académie (D7) ;
 *   - ni cours sauté, ni cours passé, ni cours d'une autre classe ;
 *   - le fuseau est réglé par le prof, lu par l'élève et le parent (S8).
 *
 * DOIT échouer sans la migration `…_cours_particuliers_carnet_et_fuseau.sql`.
 *
 * @vitest-environment node
 */
import { createHash, randomBytes } from 'node:crypto';
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { createAuthenticatedClient } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';
import { parentCarnetSchema, type ParentCarnet } from '#lib/validation/carnet.ts';
import { loadStudentAgendas } from '#lib/server/lesson-agenda.ts';

// ============================================================================
// VARIABLES
// ============================================================================

const service = createServiceRoleClient();

let teacher: SupabaseClient<Database>;
let student: SupabaseClient<Database>;
let archived: SupabaseClient<Database>;
let studentId: string;
let archivedId: string;
let schoolId: string;
let privateClassId: string;
let otherClassId: string;
let lyceeClassId: string;
let token: string;

// ============================================================================
// HELPERS
// ============================================================================

/** Date (jour de Paris) décalée de `days` jours. */
function day(days: number): string {
	const today = new Intl.DateTimeFormat('en-CA', { timeZone: 'Europe/Paris' }).format(new Date());
	return new Date(Date.parse(`${today}T00:00:00Z`) + days * 86_400_000).toISOString().slice(0, 10);
}

function must<T>(result: { data: T; error: { message: string } | null }): NonNullable<T> {
	if (result.error || result.data === null || result.data === undefined)
		throw new Error(result.error?.message ?? 'vide');
	return result.data;
}

async function lesson(classId: string, date: string, extra: Record<string, unknown> = {}) {
	must(
		await service
			.from('class_lessons')
			.insert({
				class_id: classId,
				lesson_date: date,
				start_time: '17:20',
				end_time: '18:20',
				...extra
			})
			.select('id')
	);
}

async function privateClass(name: string): Promise<string> {
	const id = (await TestData.class().withName(name).create()).id;
	must(await service.from('classes').update({ school_id: schoolId }).eq('id', id).select('id'));
	return id;
}

/** Le carnet brut, tel que la base le rend au serveur. */
async function rawCarnet(): Promise<unknown> {
	return must(await service.rpc('get_carnet_by_token', { p_token: token }));
}

async function parentClass(name: string): Promise<ParentCarnet['classes'][number]> {
	const found = parentCarnetSchema.parse(await rawCarnet()).classes.find((c) => c.name === name);
	if (!found) throw new Error(`classe ${name} absente du carnet`);
	return found;
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	const prof = await TestData.profile().withRole('teacher').create();
	const [a, b] = await Promise.all(
		[0, 1].map(() => TestData.profile().withRole('student').create())
	);
	studentId = a.id;
	archivedId = b.id;
	schoolId = must(
		await service
			.from('schools')
			.insert({
				name: 'zz-AGENDA Cours particuliers',
				city: 'Testville',
				country: 'France',
				is_private_lessons: true
			})
			.select('id')
			.single()
	).id;
	privateClassId = await privateClass('ZZ agenda');
	otherClassId = await privateClass('ZZ agenda autre');
	lyceeClassId = (await TestData.class().withName('ZZ lycée').create()).id;

	must(
		await service
			.from('class_members')
			.insert([
				{ class_id: privateClassId, student_id: a.id, status: 'active' },
				{ class_id: lyceeClassId, student_id: a.id, status: 'active' },
				{
					class_id: privateClassId,
					student_id: b.id,
					status: 'archived',
					left_at: new Date().toISOString()
				}
			])
			.select('id')
	);
	must(
		await service
			.from('class_carnet_settings')
			.insert([
				{ class_id: privateClassId, enabled: true },
				{ class_id: lyceeClassId, enabled: true }
			])
			.select('class_id')
	);

	teacher = await createAuthenticatedClient(prof.email);
	student = await createAuthenticatedClient(a.email);
	archived = await createAuthenticatedClient(b.email);

	const contact = must(
		await service
			.from('parent_contacts')
			.insert({
				student_id: a.id,
				email: 'parent-agenda@example.test',
				email_hash: '', // recalculée par le trigger
				status: 'confirmed',
				confirmed_at: new Date().toISOString(),
				source: 'teacher'
			})
			.select('id')
			.single()
	);
	token = randomBytes(32).toString('base64url');
	const { error } = await service.rpc('issue_parent_carnet_link', {
		p_contact_id: contact.id,
		p_token_hash: createHash('sha256').update(token).digest('hex'),
		p_expires_at: new Date(Date.now() + 30 * 86_400_000).toISOString()
	});
	if (error) throw new Error(error.message);

	const { error: holidayError } = await teacher.rpc('set_class_holidays', {
		p_class_id: privateClassId,
		p_mode: 'academy',
		p_academy: 'Lyon',
		p_holidays: [
			{ period: 'x', name: 'Vacances ZZ', start_date: day(10), end_date: day(20) },
			{ period: 'y', name: 'Vacances finies', start_date: day(-20), end_date: day(-10) }
		]
	});
	if (holidayError) throw new Error(holidayError.message);

	await lesson(privateClassId, day(-3)); // passé
	await lesson(privateClassId, day(5));
	await lesson(privateClassId, day(3), {
		original_date: day(2),
		original_start_time: '10:00'
	});
	await lesson(privateClassId, day(6), { status: 'cancelled' });
	await lesson(privateClassId, day(12), { series_id: crypto.randomUUID() }); // sauté
	await lesson(otherClassId, day(4), { start_time: '08:00', end_time: '09:00' });
});

afterAll(async () => {
	await service
		.from('classes')
		.delete()
		.in('id', [privateClassId, otherClassId, lyceeClassId])
		.select('id');
	await service.from('schools').delete().eq('id', schoolId).select('id');
	await cleanupAllTestData();
});

// ============================================================================
// TESTS
// ============================================================================

const EXPECTED_LESSONS = () => [
	{ date: day(3), start: '17:20', end: '18:20', status: 'planned', moved: true },
	{ date: day(5), start: '17:20', end: '18:20', status: 'planned', moved: false },
	{ date: day(6), start: '17:20', end: '18:20', status: 'cancelled', moved: false }
];
const EXPECTED_HOLIDAYS = () => [{ name: 'Vacances ZZ', start_date: day(10), end_date: day(20) }];

describe('le carnet du parent', () => {
	it('les prochains cours, sans cours passé, sauté ni d’une autre classe ; les vacances à venir', async () => {
		const { private_lessons: agenda } = await parentClass('ZZ agenda');
		expect(agenda).toEqual({
			time_zone: 'Europe/Paris',
			lessons: EXPECTED_LESSONS(),
			holidays: EXPECTED_HOLIDAYS()
		});
	});

	it('rien d’autre dans la réponse brute : ni académie, ni série, ni date d’origine', async () => {
		const raw = JSON.stringify(await rawCarnet());
		expect(raw).toContain('Vacances ZZ');
		for (const hidden of ['Lyon', 'academy', 'series_id', 'original_date', day(2), 'skipped']) {
			expect(raw).not.toContain(hidden);
		}
	});

	it('une classe du lycée n’a pas de cours datés', async () => {
		expect((await parentClass('ZZ lycée')).private_lessons).toBeNull();
	});
});

describe('l’élève', () => {
	it('lit les mêmes cours que son parent, par ses propres droits', async () => {
		expect(await loadStudentAgendas(student, studentId)).toEqual([
			{
				class_id: privateClassId,
				name: 'ZZ agenda',
				agenda: {
					time_zone: 'Europe/Paris',
					lessons: EXPECTED_LESSONS(),
					holidays: EXPECTED_HOLIDAYS()
				}
			}
		]);
	});

	it('archivé : plus rien', async () => {
		expect(await loadStudentAgendas(archived, archivedId)).toEqual([]);
	});
});

describe('le fuseau de la classe', () => {
	it('réglé par le prof, jamais par l’élève ; lu par le parent', async () => {
		const byStudent = await student
			.from('classes')
			.update({ time_zone: 'Asia/Tokyo' })
			.eq('id', privateClassId)
			.select('id');
		expect(byStudent.data ?? []).toEqual([]);
		expect((await parentClass('ZZ agenda')).private_lessons?.time_zone).toBe('Europe/Paris');

		const byTeacher = await teacher
			.from('classes')
			.update({ time_zone: 'Asia/Qatar' })
			.eq('id', privateClassId)
			.select('time_zone');
		expect(byTeacher.data).toEqual([{ time_zone: 'Asia/Qatar' }]);
		expect((await parentClass('ZZ agenda')).private_lessons?.time_zone).toBe('Asia/Qatar');
		expect((await loadStudentAgendas(student, studentId))[0].agenda?.time_zone).toBe('Asia/Qatar');
	});
});

describe('la porte interne', () => {
	it('carnet_payload reste fermée aux comptes connectés', async () => {
		const { error } = await student.rpc('carnet_payload', { p_student_id: studentId });
		expect(error?.code).toBe('42501');
	});
});
