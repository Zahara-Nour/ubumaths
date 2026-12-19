/**
 * Groupes d'élèves d'une classe (ADR 0054, points 1 à 3 ; nécessite une base locale)
 * ==================================================================================
 *
 * Question d'accès (David, 2026-12-11) : personne ne lit rien de nouveau. Le professeur et l'admin
 * gèrent les groupes ; un élève ne lit AUCUNE ligne de groupe, pas même la sienne ; `anon` rien.
 * Les règles (nom, 12 groupes, un groupe par élève, élèves actifs, départ) sont tenues en base.
 */

import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import {
	createAuthenticatedClient,
	DEFAULT_TEST_PASSWORD
} from '../helpers/database/supabase-client';
import {
	cleanupAllTestData,
	createServiceRoleClient,
	TEST_SUPABASE_URL
} from '../helpers/database/trigger-test-helpers';
import { TestData } from '../helpers/database/test-data-factory';

const service = createServiceRoleClient();

const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const CODE_TROP_DE_GROUPES = 'GR001';
const CODE_ELEVE_HORS_CLASSE = 'GR002';
const CODE_GROUPE_INTROUVABLE = 'GR003';
const CODE_UNIQUE = '23505';
const CODE_CHECK = '23514';
const CODE_CLE_ETRANGERE = '23503';

async function nouvelleAdhesion(classId: string, studentId: string): Promise<void> {
	const { error } = await service
		.from('class_members')
		.insert({ class_id: classId, student_id: studentId, status: 'active' });
	if (error) throw new Error(`adhésion : ${error.message}`);
}

async function nouvelEleve(classId: string): Promise<{ id: string; email: string }> {
	const profil = await TestData.profile().withRole('student').create();
	await nouvelleAdhesion(classId, profil.id);
	return { id: profil.id, email: profil.email };
}

describe('groupes de la classe', () => {
	let prof: SupabaseClient<Database>;
	let eleveClient: SupabaseClient<Database>;
	let classeA: string;
	let classeB: string;
	let lea: { id: string; email: string };
	let tom: { id: string; email: string };
	let zoe: { id: string; email: string };
	let horsClasse: { id: string; email: string };

	async function nouveauGroupe(classId: string, name: string): Promise<string> {
		const { data, error } = await prof
			.from('class_groups')
			.insert({ class_id: classId, name })
			.select('id')
			.single();
		if (error || !data) throw new Error(`groupe : ${error?.message}`);
		return data.id;
	}

	async function membresDe(groupId: string): Promise<string[]> {
		const { data, error } = await service
			.from('class_group_members')
			.select('student_id')
			.eq('group_id', groupId);
		if (error) throw new Error(error.message);
		return (data ?? []).map((m) => m.student_id).sort();
	}

	beforeAll(async () => {
		await cleanupAllTestData();
		const profilProf = await TestData.profile().withRole('teacher').create();
		prof = await createAuthenticatedClient(profilProf.email);
		classeA = (await TestData.class().withName('4e A groupes ZZ').create()).id;
		classeB = (await TestData.class().withName('4e B groupes ZZ').create()).id;
		lea = await nouvelEleve(classeA);
		tom = await nouvelEleve(classeA);
		zoe = await nouvelEleve(classeA);
		horsClasse = await nouvelEleve(classeB);
		eleveClient = await createAuthenticatedClient(lea.email, DEFAULT_TEST_PASSWORD);
	});

	afterAll(async () => {
		await cleanupAllTestData();
	});

	describe('le professeur', () => {
		it('crée, renomme et supprime un groupe', async () => {
			const id = await nouveauGroupe(classeA, 'Provisoire');

			const { data: renomme, error: renommeError } = await prof
				.from('class_groups')
				.update({ name: 'Renommé' })
				.eq('id', id)
				.select('name');
			expect(renommeError).toBeNull();
			expect(renomme).toEqual([{ name: 'Renommé' }]);

			const { data: supprime, error: supprimeError } = await prof
				.from('class_groups')
				.delete()
				.eq('id', id)
				.select('id');
			expect(supprimeError).toBeNull();
			expect(supprime).toHaveLength(1);
		});

		it('deux groupes du même nom dans une classe (casse ignorée) : refusé', async () => {
			await nouveauGroupe(classeA, 'Doublon');
			const { error } = await prof
				.from('class_groups')
				.insert({ class_id: classeA, name: 'doublon' });
			expect(error?.code).toBe(CODE_UNIQUE);
		});

		it('le même nom dans deux classes : accepté', async () => {
			await nouveauGroupe(classeA, 'Partagé');
			const { error } = await prof
				.from('class_groups')
				.insert({ class_id: classeB, name: 'Partagé' });
			expect(error).toBeNull();
		});

		it('nom vide, trop long (41) ou avec des espaces en bord : refusé', async () => {
			for (const name of ['', 'x'.repeat(41), ' Autonomes']) {
				const { error } = await prof.from('class_groups').insert({ class_id: classeA, name });
				expect(error?.code, JSON.stringify(name)).toBe(CODE_CHECK);
			}
			const { error } = await prof
				.from('class_groups')
				.insert({ class_id: classeA, name: 'x'.repeat(40) });
			expect(error).toBeNull();
		});

		it('un 13e groupe dans une classe : refusé', async () => {
			const classe = (await TestData.class().withName('5e douze groupes ZZ').create()).id;
			for (let i = 1; i <= 12; i++) await nouveauGroupe(classe, `Groupe ${i}`);
			const { error } = await prof
				.from('class_groups')
				.insert({ class_id: classe, name: 'Groupe 13' });
			expect(error?.code).toBe(CODE_TROP_DE_GROUPES);
		});
	});

	describe('les membres', () => {
		it('fixe les élèves d’un groupe, puis en retire un', async () => {
			const groupe = await nouveauGroupe(classeA, 'Fixés');
			const { data, error } = await prof.rpc('set_class_group_members', {
				p_group_id: groupe,
				p_student_ids: [lea.id, tom.id]
			});
			expect(error).toBeNull();
			expect(data).toEqual([]);
			expect(await membresDe(groupe)).toEqual([lea.id, tom.id].sort());

			const retrait = await prof.rpc('set_class_group_members', {
				p_group_id: groupe,
				p_student_ids: [tom.id]
			});
			expect(retrait.error).toBeNull();
			expect(await membresDe(groupe)).toEqual([tom.id]);

			await prof.from('class_groups').delete().eq('id', groupe).select('id');
		});

		it('un élève coché dans un autre groupe en change, et la fonction le dit', async () => {
			const aide = await nouveauGroupe(classeA, 'Besoin d’aide');
			const autonomes = await nouveauGroupe(classeA, 'Autonomes');
			await prof.rpc('set_class_group_members', {
				p_group_id: aide,
				p_student_ids: [lea.id, zoe.id]
			});

			const { data, error } = await prof.rpc('set_class_group_members', {
				p_group_id: autonomes,
				p_student_ids: [lea.id]
			});
			expect(error).toBeNull();
			expect(data).toEqual([{ moved_student_id: lea.id, previous_group_name: 'Besoin d’aide' }]);
			expect(await membresDe(autonomes)).toEqual([lea.id]);
			expect(await membresDe(aide)).toEqual([zoe.id]);

			await prof.from('class_groups').delete().in('id', [aide, autonomes]).select('id');
		});

		it('un élève dans deux groupes de la même classe, par écriture directe : refusé', async () => {
			const g1 = await nouveauGroupe(classeA, 'Direct 1');
			const g2 = await nouveauGroupe(classeA, 'Direct 2');
			const premier = await prof
				.from('class_group_members')
				.insert({ group_id: g1, class_id: classeA, student_id: tom.id });
			expect(premier.error).toBeNull();
			const { error } = await prof
				.from('class_group_members')
				.insert({ group_id: g2, class_id: classeA, student_id: tom.id });
			expect(error?.code).toBe(CODE_UNIQUE);
			await prof.from('class_groups').delete().in('id', [g1, g2]).select('id');
		});

		it('un élève d’une autre classe : refusé, et rien n’est écrit', async () => {
			const groupe = await nouveauGroupe(classeA, 'Hors classe');
			const { error } = await prof.rpc('set_class_group_members', {
				p_group_id: groupe,
				p_student_ids: [lea.id, horsClasse.id]
			});
			expect(error?.code).toBe(CODE_ELEVE_HORS_CLASSE);
			expect(await membresDe(groupe)).toEqual([]);
			await prof.from('class_groups').delete().eq('id', groupe).select('id');
		});

		it('un groupe d’une classe avec la classe d’une autre : refusé', async () => {
			const groupe = await nouveauGroupe(classeA, 'Incohérent');
			const { error } = await service
				.from('class_group_members')
				.insert({ group_id: groupe, class_id: classeB, student_id: horsClasse.id });
			expect(error?.code).toBe(CODE_CLE_ETRANGERE);
			await prof.from('class_groups').delete().eq('id', groupe).select('id');
		});

		it('supprimer un groupe en retire les élèves', async () => {
			const groupe = await nouveauGroupe(classeA, 'Supprimé');
			await prof.rpc('set_class_group_members', { p_group_id: groupe, p_student_ids: [zoe.id] });
			await prof.from('class_groups').delete().eq('id', groupe).select('id');
			expect(await membresDe(groupe)).toEqual([]);
		});
	});

	describe('un élève qui quitte la classe sort de ses groupes', () => {
		it('archivé', async () => {
			const eleve = await nouvelEleve(classeA);
			const groupe = await nouveauGroupe(classeA, 'Départ archivé');
			await prof.rpc('set_class_group_members', { p_group_id: groupe, p_student_ids: [eleve.id] });
			const { data: archive } = await prof
				.from('class_members')
				.update({ status: 'archived' })
				.eq('class_id', classeA)
				.eq('student_id', eleve.id)
				.select('id');
			expect(archive).toHaveLength(1);
			expect(await membresDe(groupe)).toEqual([]);

			// Revenu dans la classe : il n'est plus dans un groupe, et un archivé ne peut pas y entrer.
			await prof.from('class_members').update({ status: 'active' }).eq('student_id', eleve.id);
			expect(await membresDe(groupe)).toEqual([]);
		});

		it('archivé : ne peut plus entrer dans un groupe', async () => {
			const eleve = await nouvelEleve(classeA);
			await service.from('class_members').update({ status: 'archived' }).eq('student_id', eleve.id);
			const groupe = await nouveauGroupe(classeA, 'Archivé refusé');
			const { error } = await prof.rpc('set_class_group_members', {
				p_group_id: groupe,
				p_student_ids: [eleve.id]
			});
			expect(error?.code).toBe(CODE_ELEVE_HORS_CLASSE);
		});

		it('retiré de la classe', async () => {
			const eleve = await nouvelEleve(classeA);
			const groupe = await nouveauGroupe(classeA, 'Départ retiré');
			await prof.rpc('set_class_group_members', { p_group_id: groupe, p_student_ids: [eleve.id] });
			await service.from('class_members').delete().eq('student_id', eleve.id);
			expect(await membresDe(groupe)).toEqual([]);
		});

		it('compte supprimé (cascade depuis auth.users, rôle supabase_auth_admin)', async () => {
			const eleve = await nouvelEleve(classeA);
			const groupe = await nouveauGroupe(classeA, 'Départ compte supprimé');
			await prof.rpc('set_class_group_members', { p_group_id: groupe, p_student_ids: [eleve.id] });
			const { error } = await service.auth.admin.deleteUser(eleve.id);
			expect(error).toBeNull();
			expect(await membresDe(groupe)).toEqual([]);
		});

		it('archivé par l’admin, avec son propre client (chemin de remove-from-class)', async () => {
			const profilAdmin = await TestData.profile().withRole('admin').create();
			const admin = await createAuthenticatedClient(profilAdmin.email);
			const eleve = await nouvelEleve(classeA);
			const groupe = await nouveauGroupe(classeA, 'Départ admin');
			await prof.rpc('set_class_group_members', { p_group_id: groupe, p_student_ids: [eleve.id] });
			const { data: archive } = await admin
				.from('class_members')
				.update({ status: 'archived' })
				.eq('class_id', classeA)
				.eq('student_id', eleve.id)
				.select('id');
			expect(archive).toHaveLength(1);
			expect(await membresDe(groupe)).toEqual([]);
		});
	});

	describe('l’élève ne voit rien', () => {
		let groupe: string;

		beforeAll(async () => {
			groupe = await nouveauGroupe(classeA, 'Secret');
			await prof.rpc('set_class_group_members', { p_group_id: groupe, p_student_ids: [lea.id] });
		});

		it('ne lit aucun groupe, pas même le sien', async () => {
			const { data, error } = await eleveClient.from('class_groups').select('id, name');
			expect(error).toBeNull();
			expect(data).toEqual([]);
		});

		it('ne lit aucune ligne de membre, pas même la sienne', async () => {
			const { data, error } = await eleveClient.from('class_group_members').select('group_id');
			expect(error).toBeNull();
			expect(data).toEqual([]);
		});

		it('ne crée pas de groupe', async () => {
			const { error } = await eleveClient
				.from('class_groups')
				.insert({ class_id: classeA, name: 'Mon groupe' });
			expect(error).not.toBeNull();
		});

		it('ne change pas de groupe', async () => {
			const { error } = await eleveClient.rpc('set_class_group_members', {
				p_group_id: groupe,
				p_student_ids: []
			});
			expect(error?.code).toBe(CODE_GROUPE_INTROUVABLE);
			expect(await membresDe(groupe)).toEqual([lea.id]);
		});

		it('ne s’ajoute pas à un groupe par la fonction', async () => {
			const autre = await nouveauGroupe(classeA, 'Pas le sien');
			const { error } = await eleveClient.rpc('set_class_group_members', {
				p_group_id: autre,
				p_student_ids: [lea.id]
			});
			expect(error?.code).toBe(CODE_GROUPE_INTROUVABLE);
			expect(await membresDe(autre)).toEqual([]);
			expect(await membresDe(groupe)).toEqual([lea.id]);
		});

		it('ne s’écrit pas directement dans un groupe', async () => {
			const autre = await nouveauGroupe(classeA, 'Écriture directe');
			const { error } = await eleveClient
				.from('class_group_members')
				.upsert({ group_id: autre, class_id: classeA, student_id: lea.id });
			expect(error).not.toBeNull();
			expect(await membresDe(autre)).toEqual([]);
			expect(await membresDe(groupe)).toEqual([lea.id]);
		});

		it('anon : ni lecture, ni fonction', async () => {
			const anon = createClient<Database>(TEST_SUPABASE_URL, ANON_KEY, {
				auth: { persistSession: false, autoRefreshToken: false }
			});
			const lecture = await anon.from('class_groups').select('id');
			expect(lecture.data ?? []).toEqual([]);
			const appel = await anon.rpc('set_class_group_members', {
				p_group_id: groupe,
				p_student_ids: []
			});
			expect(appel.error).not.toBeNull();
			expect(await membresDe(groupe)).toEqual([lea.id]);
		});
	});
});
