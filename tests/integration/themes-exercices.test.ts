/**
 * Thèmes d'exercice (ADR 0058, PR 2) — base locale requise
 * ============================================================================
 *
 * Question d'accès (tranchée par David le 2026-12-21) :
 * - groupes, thèmes, correspondance : lus par tous, même sans compte ; écrits par
 *   l'admin seul ;
 * - thèmes d'un exercice : lus quand on lit l'exercice, écrits par le prof auteur
 *   (comme ses nœuds) ; aucune donnée d'élève lue en plus.
 *
 * La RLS échoue en SILENCE : `.select()` sur chaque écriture, relecture par le service.
 * Doit échouer sans la migration 20261221130337 (tables absentes).
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	cleanupAllTestData,
	TEST_SERVICE_ROLE_KEY
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';
import { setExerciseThemes } from '#lib/server/exercise-themes.ts';

type LocalClient = SupabaseClient<Database>;

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const clientOptions = { auth: { persistSession: false, autoRefreshToken: false } };

/** Service : décor et relecture seulement, jamais pour une assertion d'accès. */
const service: LocalClient = createClient<Database>(
	SUPABASE_URL,
	TEST_SERVICE_ROLE_KEY,
	clientOptions
);
const anon: LocalClient = createClient<Database>(SUPABASE_URL, ANON_KEY, clientOptions);

async function clientFor(email: string): Promise<LocalClient> {
	const client = createClient<Database>(SUPABASE_URL, ANON_KEY, clientOptions);
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

async function themeId(key: string): Promise<string> {
	const { data, error } = await service
		.from('exercise_themes')
		.select('id')
		.eq('key', key)
		.single();
	if (error) throw new Error(`thème ${key} introuvable : ${error.message}`);
	return data.id;
}

async function storedLinks(exerciseId: string): Promise<string[]> {
	const { data, error } = await service
		.from('exercise_theme_links')
		.select('theme_id')
		.eq('exercise_id', exerciseId);
	if (error) throw new Error(`relecture impossible : ${error.message}`);
	return data.map((row) => row.theme_id);
}

/** Thèmes (clés) proposés par un nœud, retrouvé par son chemin. */
async function themesOfNode(path: string[]): Promise<string[]> {
	let parentId: string | null = null;
	for (const name of path) {
		let query = service.from('classification_nodes').select('id').eq('name', name);
		query = parentId ? query.eq('parent_id', parentId) : query.is('parent_id', null);
		const { data, error } = await query.single();
		if (error) throw new Error(`nœud « ${name} » introuvable : ${error.message}`);
		parentId = data.id;
	}
	const { data, error } = await service
		.from('exercise_theme_nodes')
		.select('exercise_themes!inner(key)')
		.eq('node_id', parentId!);
	if (error) throw new Error(`correspondance illisible : ${error.message}`);
	return data.map((row) => row.exercise_themes.key).sort();
}

describe('thèmes d’exercice', () => {
	let teacherId: string;
	let teacher: LocalClient;
	let adminId: string;
	let studentId: string;
	let student: LocalClient;
	let admin: LocalClient;
	let logarithm: string;
	let convexity: string;

	/** Exercice posé par le service ; auteur : le prof, ou l'admin (mono-professeur : pas de second prof). */
	async function exerciseOf(
		isPublic: boolean,
		owner: 'teacher' | 'admin' = 'teacher'
	): Promise<string> {
		const { data, error } = await service
			.from('exercises')
			.insert({
				created_by: owner === 'teacher' ? teacherId : adminId,
				category: 'application',
				title: 'Exercice de test',
				is_public: isPublic
			})
			.select('id')
			.single();
		if (error) throw new Error(`exercice impossible : ${error.message}`);
		return data.id;
	}

	beforeAll(async () => {
		await cleanupAllTestData();
		const teacherProfile = await TestData.profile().withRole('teacher').create();
		const studentProfile = await TestData.profile().withRole('student').create();
		const adminProfile = await TestData.profile().withRole('admin').create();
		teacherId = teacherProfile.id;
		studentId = studentProfile.id;
		teacher = await clientFor(teacherProfile.email);
		student = await clientFor(studentProfile.email);
		adminId = adminProfile.id;
		admin = await clientFor(adminProfile.email);
		logarithm = await themeId('logarithme');
		convexity = await themeId('convexite');
	});

	afterAll(async () => {
		await cleanupAllTestData();
	});

	describe('listes de référence', () => {
		it('sans compte, on lit les 10 groupes, les 59 thèmes et la correspondance', async () => {
			const groups = await anon.from('exercise_theme_groups').select('id');
			const themes = await anon.from('exercise_themes').select('id');
			const nodes = await anon
				.from('exercise_theme_nodes')
				.select('theme_id', { count: 'exact', head: true });
			expect(groups.data).toHaveLength(10);
			expect(themes.data).toHaveLength(59);
			// 585 lignes sur l'arbre de 2026-12-21 (même arbre en prod, vérifié),
			// + 8 « avec coordonnées » sur les complexes et les matrices (20261221162159)
			expect(nodes.count).toBe(593);
		});

		it('un prof ne crée ni ne modifie un thème', async () => {
			const group = await service
				.from('exercise_theme_groups')
				.select('id')
				.eq('key', 'analyse')
				.single();
			const inserted = await teacher
				.from('exercise_themes')
				.insert({
					key: 'theme-pirate',
					name: 'Thème pirate',
					group_id: group.data!.id,
					position: 99
				})
				.select('id');
			expect(inserted.error?.code).toBe('42501');

			const updated = await teacher
				.from('exercise_themes')
				.update({ name: 'Renommé' })
				.eq('id', logarithm)
				.select('id');
			expect(updated.data ?? []).toHaveLength(0);
			const { data } = await service
				.from('exercise_themes')
				.select('name')
				.eq('id', logarithm)
				.single();
			expect(data?.name).toBe('Logarithme');
		});

		it('un prof ne touche pas à la correspondance', async () => {
			const removed = await teacher
				.from('exercise_theme_nodes')
				.delete()
				.eq('theme_id', logarithm)
				.select('node_id');
			expect(removed.data ?? []).toHaveLength(0);
			const { count } = await service
				.from('exercise_theme_nodes')
				.select('node_id', { count: 'exact', head: true })
				.eq('theme_id', logarithm);
			expect(count).toBeGreaterThan(0);
		});

		it('l’admin modifie un thème', async () => {
			const before = await service
				.from('exercise_themes')
				.select('position')
				.eq('id', logarithm)
				.single();
			try {
				const updated = await admin
					.from('exercise_themes')
					.update({ position: 99 })
					.eq('id', logarithm)
					.select('position');
				expect(updated.data).toEqual([{ position: 99 }]);
			} finally {
				await service
					.from('exercise_themes')
					.update({ position: before.data!.position })
					.eq('id', logarithm);
			}
		});

		it('un prof n’ajoute ni groupe ni ligne de correspondance', async () => {
			const group = await teacher
				.from('exercise_theme_groups')
				.insert({ key: 'groupe-pirate', name: 'Groupe pirate', position: 99 })
				.select('id');
			expect(group.error?.code).toBe('42501');
			const { data: node } = await service
				.from('classification_nodes')
				.select('id')
				.eq('kind', 'notion')
				.limit(1)
				.single();
			const link = await teacher
				.from('exercise_theme_nodes')
				.insert({ theme_id: logarithm, node_id: node!.id })
				.select('theme_id');
			expect(link.error?.code).toBe('42501');
		});
	});

	describe('correspondance dépliée', () => {
		it('une sous-notion du cercle trigonométrique ne propose que « Cercle trigonométrique »', async () => {
			expect(
				await themesOfNode([
					'Fonctions',
					'Fonctions trigonométriques',
					"cosinus et sinus d'un réel"
				])
			).toEqual(['cercle-trigonometrique']);
			expect(await themesOfNode(['Fonctions', 'Fonctions trigonométriques', 'équations'])).toEqual([
				'fonctions-trigonometriques'
			]);
		});

		it('y′ = f propose « Équations différentielles », ses sous-notions « Primitives »', async () => {
			expect(await themesOfNode(['Équations différentielles', 'y′ = f'])).toEqual([
				'equations-differentielles'
			]);
			expect(
				await themesOfNode(['Équations différentielles', 'y′ = f', 'primitives : notion'])
			).toEqual(['primitives']);
		});

		it('un nœud peut proposer plusieurs thèmes', async () => {
			expect(await themesOfNode(['Géométrie', 'Géométrie repérée', 'milieu et distance'])).toEqual([
				'geometrie-avec-coordonnees',
				'geometrie-mesures',
				'geometrie-plane'
			]);
		});

		it('la géométrie des complexes et des matrices propose « Géométrie avec coordonnées »', async () => {
			expect(
				await themesOfNode([
					'Nombres complexes',
					'Interprétation géométrique',
					'affixes et distances'
				])
			).toEqual(['complexes-geometrie', 'geometrie-avec-coordonnees', 'geometrie-plane']);
			expect(
				await themesOfNode([
					'Nombres complexes',
					'Interprétation géométrique',
					"racines de l'unité"
				])
			).toEqual(['complexes-geometrie', 'geometrie-avec-coordonnees', 'geometrie-plane']);
			expect(await themesOfNode(['Matrices', 'Transformations du plan'])).toEqual([
				'calcul-matriciel',
				'geometrie-avec-coordonnees',
				'geometrie-transformations'
			]);
			expect(
				await themesOfNode(['Matrices', 'Transformations du plan', "matrice d'une transformation"])
			).toEqual(['calcul-matriciel', 'geometrie-avec-coordonnees', 'geometrie-transformations']);
		});

		it('« Géométrie sans coordonnées » n’a aucun nœud (règle du code)', async () => {
			const id = await themeId('geometrie-sans-coordonnees');
			const { count } = await service
				.from('exercise_theme_nodes')
				.select('node_id', { count: 'exact', head: true })
				.eq('theme_id', id);
			expect(count).toBe(0);
		});
	});

	describe('thèmes d’un exercice', () => {
		it('l’auteur coche et décoche des thèmes', async () => {
			const id = await exerciseOf(true);
			const inserted = await teacher
				.from('exercise_theme_links')
				.insert([
					{ exercise_id: id, theme_id: logarithm },
					{ exercise_id: id, theme_id: convexity }
				])
				.select('theme_id');
			expect(inserted.error).toBeNull();
			expect(inserted.data).toHaveLength(2);

			const removed = await teacher
				.from('exercise_theme_links')
				.delete()
				.eq('exercise_id', id)
				.eq('theme_id', convexity)
				.select('theme_id');
			expect(removed.data).toHaveLength(1);
			expect(await storedLinks(id)).toEqual([logarithm]);
		});

		it('le prof ne coche pas les thèmes d’un exercice dont il n’est pas l’auteur', async () => {
			const id = await exerciseOf(true, 'admin');
			const { error } = await teacher
				.from('exercise_theme_links')
				.insert({ exercise_id: id, theme_id: logarithm })
				.select('theme_id');
			expect(error?.code).toBe('42501');
			expect(await storedLinks(id)).toEqual([]);
		});

		it('un élève ne coche ni ne décoche rien', async () => {
			const id = await exerciseOf(true);
			await service.from('exercise_theme_links').insert({ exercise_id: id, theme_id: logarithm });

			const inserted = await student
				.from('exercise_theme_links')
				.insert({ exercise_id: id, theme_id: convexity })
				.select('theme_id');
			expect(inserted.error?.code).toBe('42501');

			const removed = await student
				.from('exercise_theme_links')
				.delete()
				.eq('exercise_id', id)
				.select('theme_id');
			expect(removed.data ?? []).toHaveLength(0);
			expect(await storedLinks(id)).toEqual([logarithm]);
		});

		it('l’admin ne coche ni ne décoche les thèmes de l’exercice du prof (comme ses nœuds)', async () => {
			const id = await exerciseOf(true);
			await service.from('exercise_theme_links').insert({ exercise_id: id, theme_id: logarithm });
			const inserted = await admin
				.from('exercise_theme_links')
				.insert({ exercise_id: id, theme_id: convexity })
				.select('theme_id');
			expect(inserted.error?.code).toBe('42501');
			const removed = await admin
				.from('exercise_theme_links')
				.delete()
				.eq('exercise_id', id)
				.select('theme_id');
			expect(removed.data ?? []).toHaveLength(0);
			expect(await storedLinks(id)).toEqual([logarithm]);
		});

		it('les thèmes d’un exercice public se lisent sans compte, ceux d’un exercice privé non', async () => {
			const publicId = await exerciseOf(true);
			const privateId = await exerciseOf(false);
			await service.from('exercise_theme_links').insert([
				{ exercise_id: publicId, theme_id: logarithm },
				{ exercise_id: privateId, theme_id: logarithm }
			]);
			const visible = await anon
				.from('exercise_theme_links')
				.select('theme_id')
				.eq('exercise_id', publicId);
			const hidden = await anon
				.from('exercise_theme_links')
				.select('theme_id')
				.eq('exercise_id', privateId);
			const hiddenToOther = await student
				.from('exercise_theme_links')
				.select('theme_id')
				.eq('exercise_id', privateId);
			expect(visible.data).toHaveLength(1);
			expect(hidden.data ?? []).toHaveLength(0);
			expect(hiddenToOther.data ?? []).toHaveLength(0);
		});

		it('un thème archivé ne se coche plus ; un lien déjà posé reste', async () => {
			const id = await exerciseOf(true);
			await service.from('exercise_theme_links').insert({ exercise_id: id, theme_id: convexity });
			await service
				.from('exercise_themes')
				.update({ archived_at: new Date().toISOString() })
				.eq('id', logarithm);
			try {
				const { error } = await teacher
					.from('exercise_theme_links')
					.insert({ exercise_id: id, theme_id: logarithm })
					.select('theme_id');
				expect(error?.code).toBe('23514');
			} finally {
				await service.from('exercise_themes').update({ archived_at: null }).eq('id', logarithm);
			}
			expect(await storedLinks(id)).toEqual([convexity]);
		});

		it('un thème inconnu est refusé', async () => {
			const id = await exerciseOf(true);
			const { error } = await teacher
				.from('exercise_theme_links')
				.insert({ exercise_id: id, theme_id: '00000000-0000-4000-8000-000000000000' })
				.select('theme_id');
			expect(error?.code).toBe('23503');
		});

		it('l’auteur pose ses thèmes par le chemin du serveur (upsert, doublon ignoré)', async () => {
			const id = await exerciseOf(true);
			await service.from('exercise_theme_links').insert({ exercise_id: id, theme_id: logarithm });
			const { error } = await teacher
				.from('exercise_theme_links')
				.upsert(
					[
						{ exercise_id: id, theme_id: logarithm },
						{ exercise_id: id, theme_id: convexity }
					],
					{ onConflict: 'exercise_id,theme_id', ignoreDuplicates: true }
				)
				.select('theme_id');
			expect(error).toBeNull();
			expect((await storedLinks(id)).sort()).toEqual([logarithm, convexity].sort());
		});

		it('un lien ne se modifie pas (aucun droit UPDATE), même par l’auteur', async () => {
			const id = await exerciseOf(true);
			await service.from('exercise_theme_links').insert({ exercise_id: id, theme_id: logarithm });
			const { error } = await teacher
				.from('exercise_theme_links')
				.update({ theme_id: convexity })
				.eq('exercise_id', id)
				.select('theme_id');
			expect(error?.code).toBe('42501');
			expect(await storedLinks(id)).toEqual([logarithm]);
		});

		it('le prof ne décoche pas les thèmes d’un exercice dont il n’est pas l’auteur', async () => {
			const id = await exerciseOf(true, 'admin');
			await service.from('exercise_theme_links').insert({ exercise_id: id, theme_id: logarithm });
			const removed = await teacher
				.from('exercise_theme_links')
				.delete()
				.eq('exercise_id', id)
				.select('theme_id');
			expect(removed.data ?? []).toHaveLength(0);
			expect(await storedLinks(id)).toEqual([logarithm]);
		});

		it('sans compte, on ne coche rien', async () => {
			const id = await exerciseOf(true);
			const { error } = await anon
				.from('exercise_theme_links')
				.insert({ exercise_id: id, theme_id: logarithm })
				.select('theme_id');
			expect(error?.code).toBe('42501');
			expect(await storedLinks(id)).toEqual([]);
		});

		it('l’auteur lit les thèmes de son exercice privé', async () => {
			const id = await exerciseOf(false);
			await service.from('exercise_theme_links').insert({ exercise_id: id, theme_id: logarithm });
			const { data } = await teacher
				.from('exercise_theme_links')
				.select('theme_id')
				.eq('exercise_id', id);
			expect(data).toEqual([{ theme_id: logarithm }]);
		});

		it('l’élève à qui l’exercice privé est donné en lit les thèmes', async () => {
			const id = await exerciseOf(false);
			await service.from('exercise_theme_links').insert({ exercise_id: id, theme_id: logarithm });
			const { error: assignError } = await service.from('exercise_assignments').insert({
				exercise_id: id,
				assigned_by: teacherId,
				assigned_to_type: 'student',
				student_id: studentId,
				is_active: true
			});
			expect(assignError).toBeNull();
			const { data } = await student
				.from('exercise_theme_links')
				.select('theme_id')
				.eq('exercise_id', id);
			expect(data).toEqual([{ theme_id: logarithm }]);
		});

		describe('par setExerciseThemes (chemin de la route)', () => {
			it('l’auteur remplace ses thèmes', async () => {
				const id = await exerciseOf(true);
				await service.from('exercise_theme_links').insert({ exercise_id: id, theme_id: logarithm });
				const change = await setExerciseThemes(teacher, id, [convexity]);
				expect(change).toEqual({ ok: true, themeIds: [convexity] });
				expect(await storedLinks(id)).toEqual([convexity]);
			});

			it('le prof sur l’exercice de l’admin : refusé, rien ne bouge', async () => {
				const id = await exerciseOf(true, 'admin');
				await service.from('exercise_theme_links').insert({ exercise_id: id, theme_id: logarithm });
				const removing = await setExerciseThemes(teacher, id, []);
				expect(removing).toMatchObject({ ok: false, status: 403 });
				const adding = await setExerciseThemes(teacher, id, [logarithm, convexity]);
				expect(adding).toMatchObject({ ok: false, status: 403 });
				expect(await storedLinks(id)).toEqual([logarithm]);
			});

			it('un thème archivé à ajouter : 400, rien ne bouge', async () => {
				const id = await exerciseOf(true);
				await service
					.from('exercise_themes')
					.update({ archived_at: new Date().toISOString() })
					.eq('id', convexity);
				try {
					const change = await setExerciseThemes(teacher, id, [convexity]);
					expect(change).toMatchObject({ ok: false, status: 400 });
				} finally {
					await service.from('exercise_themes').update({ archived_at: null }).eq('id', convexity);
				}
				expect(await storedLinks(id)).toEqual([]);
			});
		});

		it('supprimer l’exercice retire ses thèmes', async () => {
			const id = await exerciseOf(true);
			await service.from('exercise_theme_links').insert({ exercise_id: id, theme_id: logarithm });
			await service.from('exercises').delete().eq('id', id);
			expect(await storedLinks(id)).toEqual([]);
		});
	});
});
