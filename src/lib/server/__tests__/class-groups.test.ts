/**
 * Groupes de la classe : entrées validées, refus de la base traduits, écritures vérifiées.
 * ======================================================================================
 *
 * ⚠️ Une écriture refusée par la RLS touche zéro ligne sans erreur : zéro ligne n'est pas un
 * succès. Les règles elles-mêmes (12 groupes, un groupe par élève, élèves actifs) sont tenues en
 * base et testées par `tests/integration/groupes-de-la-classe.test.ts`.
 *
 * @module server/class-groups.test
 */

import { describe, it, expect } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import {
	createWriteVerdictSupabase,
	type FakeResult
} from '#tests/helpers/write-verdict-supabase.ts';
import {
	createGroupSchema,
	setGroupMembersSchema,
	createClassGroup,
	renameClassGroup,
	deleteClassGroup,
	setClassGroupMembers,
	loadClassGroups
} from '../class-groups.ts';

const CLASS_ID = '550e8400-e29b-41d4-a716-446655440020';
const OTHER_CLASS_ID = '550e8400-e29b-41d4-a716-446655440021';
const GROUP_ID = '550e8400-e29b-41d4-a716-446655440030';
const LEA = '550e8400-e29b-41d4-a716-446655440041';
const TOM = '550e8400-e29b-41d4-a716-446655440042';
const PARTI = '550e8400-e29b-41d4-a716-446655440043';

function client(tables: Record<string, FakeResult>, rpc?: FakeResult) {
	const fake = createWriteVerdictSupabase(
		Object.fromEntries(Object.entries(tables).map(([name, awaited]) => [name, { awaited }])),
		rpc
	);
	return fake.client as unknown as SupabaseClient<Database>;
}

describe('validation des entrées', () => {
	it('nom : espaces retirés, vide et 41 caractères refusés', () => {
		expect(createGroupSchema.parse({ classId: CLASS_ID, name: '  Autonomes ' }).name).toBe(
			'Autonomes'
		);
		expect(createGroupSchema.safeParse({ classId: CLASS_ID, name: '   ' }).success).toBe(false);
		expect(createGroupSchema.safeParse({ classId: CLASS_ID, name: 'x'.repeat(41) }).success).toBe(
			false
		);
		expect(createGroupSchema.safeParse({ classId: 'pas-un-uuid', name: 'A' }).success).toBe(false);
	});

	it('élèves : liste « id,id », vide = groupe vidé, identifiant invalide refusé', () => {
		expect(setGroupMembersSchema.parse({ groupId: GROUP_ID, studentIds: `${LEA},${TOM}` })).toEqual(
			{ groupId: GROUP_ID, studentIds: [LEA, TOM] }
		);
		expect(setGroupMembersSchema.parse({ groupId: GROUP_ID, studentIds: '' }).studentIds).toEqual(
			[]
		);
		expect(
			setGroupMembersSchema.safeParse({ groupId: GROUP_ID, studentIds: `${LEA},nimporte` }).success
		).toBe(false);
	});

	it('élèves : plus de 200 refusés', () => {
		const many = Array.from({ length: 201 }, () => LEA).join(',');
		expect(setGroupMembersSchema.safeParse({ groupId: GROUP_ID, studentIds: many }).success).toBe(
			false
		);
	});
});

describe('écritures', () => {
	it('créer : rend l’identifiant ; zéro ligne = 404', async () => {
		const ok = await createClassGroup(
			client({ class_groups: { data: [{ id: GROUP_ID }], error: null } }),
			{ classId: CLASS_ID, name: 'Autonomes' }
		);
		expect(ok).toEqual({ ok: true, data: { groupId: GROUP_ID } });

		const none = await createClassGroup(client({ class_groups: { data: [], error: null } }), {
			classId: CLASS_ID,
			name: 'Autonomes'
		});
		expect(none).toMatchObject({ ok: false, status: 404 });
	});

	it('créer : doublon et 13e groupe traduits en 400 lisibles', async () => {
		const doublon = await createClassGroup(
			client({ class_groups: { data: null, error: { code: '23505', message: 'dup' } } }),
			{ classId: CLASS_ID, name: 'Autonomes' }
		);
		expect(doublon).toEqual({
			ok: false,
			status: 400,
			message: 'Un groupe de ce nom existe déjà dans la classe.'
		});

		const treize = await createClassGroup(
			client({ class_groups: { data: null, error: { code: 'GR001', message: 'max' } } }),
			{ classId: CLASS_ID, name: 'Groupe 13' }
		);
		expect(treize).toMatchObject({ ok: false, status: 400 });
	});

	it('renommer et supprimer : zéro ligne = 404', async () => {
		const empty = client({ class_groups: { data: [], error: null } });
		expect(await renameClassGroup(empty, { groupId: GROUP_ID, name: 'B' })).toMatchObject({
			ok: false,
			status: 404
		});
		expect(await deleteClassGroup(empty, { groupId: GROUP_ID })).toMatchObject({
			ok: false,
			status: 404
		});
	});

	it('erreur inconnue : 500, sans le message de la base', async () => {
		const result = await deleteClassGroup(
			client({ class_groups: { data: null, error: { code: 'XX000', message: 'secret interne' } } }),
			{ groupId: GROUP_ID }
		);
		expect(result).toMatchObject({ ok: false, status: 500 });
		expect(JSON.stringify(result)).not.toContain('secret interne');
	});

	it('fixer les élèves : rend les déplacés ; élève hors classe = 400', async () => {
		const moved = await setClassGroupMembers(
			client(
				{},
				{ data: [{ moved_student_id: LEA, previous_group_name: 'Besoin d’aide' }], error: null }
			),
			{ groupId: GROUP_ID, studentIds: [LEA] }
		);
		expect(moved).toEqual({
			ok: true,
			data: { moved: [{ studentId: LEA, previousGroupName: 'Besoin d’aide' }] }
		});

		const horsClasse = await setClassGroupMembers(
			client({}, { data: null, error: { code: 'GR002', message: 'not active' } }),
			{ groupId: GROUP_ID, studentIds: [TOM] }
		);
		expect(horsClasse).toMatchObject({ ok: false, status: 400 });
	});
});

describe('lecture', () => {
	it('range les groupes par classe et par nom, avec leurs élèves actifs ; classe sans groupe = liste vide', async () => {
		const result = await loadClassGroups(
			client({
				class_groups: {
					data: [
						{ id: 'g2', class_id: CLASS_ID, name: 'Besoin d’aide' },
						{ id: 'g1', class_id: CLASS_ID, name: 'Autonomes' }
					],
					error: null
				},
				class_group_members: {
					data: [
						{ group_id: 'g1', class_id: CLASS_ID, student_id: LEA },
						{ group_id: 'g1', class_id: CLASS_ID, student_id: TOM },
						// Parti de la classe, resté dans le groupe (départ concurrent) : écarté
						{ group_id: 'g2', class_id: CLASS_ID, student_id: PARTI }
					],
					error: null
				},
				class_members: {
					data: [
						{ class_id: CLASS_ID, student_id: LEA },
						{ class_id: CLASS_ID, student_id: TOM }
					],
					error: null
				}
			}),
			[CLASS_ID, OTHER_CLASS_ID]
		);
		expect(result).toEqual({
			[CLASS_ID]: [
				{ id: 'g1', name: 'Autonomes', studentIds: [LEA, TOM] },
				{ id: 'g2', name: 'Besoin d’aide', studentIds: [] }
			],
			[OTHER_CLASS_ID]: []
		});
	});
});
