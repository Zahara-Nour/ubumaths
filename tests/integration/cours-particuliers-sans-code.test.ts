/**
 * Cours particuliers : aucune inscription par code de classe (base locale)
 * ========================================================================
 *
 * Chantier `parcours-inscription`, décision D8 : on n'entre dans l'école de cours
 * particuliers que par l'invitation envoyée au parent. La garde est dans
 * `resolve_open_class_by_code`, par où passent toutes les inscriptions :
 *
 *  - une classe de cette école, même « inscriptions ouvertes », ne se trouve pas par son code ;
 *  - un compte créé en direct avec ce code (trigger `handle_new_user`) reste en attente, sans
 *    classe ;
 *  - une classe d'une autre école s'ouvre comme avant.
 *
 * ⚠️ Aucune assertion ne se contente d'un `error === null`.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { TestData } from '../helpers/database/test-data-factory';

// Constantes

const service = createServiceRoleClient();

// Variables

let ecoleParticuliers: string;
let lycee: string;
let codeParticulier: string;
let codeLycee: string;
let classeLycee: string;

// Functions

async function ecole(name: string, isPrivateLessons: boolean): Promise<string> {
	const { data, error } = await service
		.from('schools')
		.insert({ name, city: 'Testville', country: 'France', is_private_lessons: isPrivateLessons })
		.select('id')
		.single();
	if (error || !data) throw new Error(`schools : ${error?.message}`);
	return data.id;
}

async function classeOuverte(schoolId: string): Promise<{ id: string; code: string }> {
	const { data: code } = await service.rpc('generate_join_code');
	const { data, error } = await service
		.from('classes')
		.insert({
			name: 'zz-CODE',
			school_id: schoolId,
			grade: '2',
			join_code: code!,
			is_active: true,
			registration_open: true
		})
		.select('id')
		.single();
	if (error || !data) throw new Error(`classes : ${error?.message}`);
	return { id: data.id, code: code! };
}

async function classeDuCode(code: string): Promise<string | null> {
	const { data, error } = await service.rpc('resolve_open_class_by_code', { p_code: code });
	if (error) throw new Error(error.message);
	return data;
}

/** Compte créé avec un code dans ses métadonnées, comme un `signUp` direct. */
async function compteAvecCode(code: string) {
	const { data, error } = await service.auth.admin.createUser({
		email: `${crypto.randomUUID()}@test.com`,
		password: 'Zz-Code-2026!',
		email_confirm: true,
		user_metadata: { class_code: code, firstname: 'Test', lastname: 'Code' }
	});
	if (error || !data.user) throw new Error(`createUser : ${error?.message}`);
	const { data: profil } = await service
		.from('profiles')
		.select('status, school_id')
		.eq('id', data.user.id)
		.single();
	const { data: classes } = await service
		.from('class_members')
		.select('class_id')
		.eq('student_id', data.user.id);
	return { profil, classes: (classes ?? []).map((c) => c.class_id) };
}

// Tests

describe('cours particuliers : aucune inscription par code (base locale)', () => {
	beforeAll(async () => {
		await cleanupAllTestData();
		// L'insertion d'une classe crée sa conversation, qui exige le prof.
		await TestData.profile().withRole('teacher').create();
		ecoleParticuliers = await ecole('zz-CODE Cours particuliers', true);
		lycee = await ecole('zz-CODE Lycée', false);
		codeParticulier = (await classeOuverte(ecoleParticuliers)).code;
		({ id: classeLycee, code: codeLycee } = await classeOuverte(lycee));
	});

	afterAll(async () => {
		await service.from('classes').delete().eq('name', 'zz-CODE').select('id');
		await service.from('schools').delete().in('id', [ecoleParticuliers, lycee]).select('id');
		await cleanupAllTestData();
	});

	it('le code d’une classe de cours particuliers ne mène nulle part', async () => {
		expect(await classeDuCode(codeParticulier)).toBeNull();
	});

	it('le code d’une classe ouverte d’une autre école mène à elle', async () => {
		expect(await classeDuCode(` ${codeLycee.toLowerCase()} `)).toBe(classeLycee);
	});

	it('compte créé en direct avec le code : en attente, sans classe', async () => {
		expect(await compteAvecCode(codeParticulier)).toEqual({
			profil: { status: 'pending', school_id: null },
			classes: []
		});
	});

	it('compte créé avec le code du lycée : approuvé, dans la classe', async () => {
		expect(await compteAvecCode(codeLycee)).toEqual({
			profil: { status: 'approved', school_id: lycee },
			classes: [classeLycee]
		});
	});
});
