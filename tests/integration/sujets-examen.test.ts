/**
 * Sujets d'examen (ADR 0058, PR 3) — base locale requise
 * ============================================================================
 *
 * Question d'accès (tranchée par David le 2026-12-21) :
 * - sujets d'examen : liste de référence sans donnée personnelle, lue par tous,
 *   même sans compte ; CRÉÉS par le prof (depuis l'éditeur) ou l'admin ;
 *   modifiés et supprimés par l'admin seul ; un sujet qui a des exercices ne se
 *   supprime pas ;
 * - sujet et numéro d'un exercice : lus et écrits comme l'exercice ;
 * - aucune donnée d'élève lue en plus.
 *
 * Texte de la source ÉCRIT EN BASE (David, 2026-12-21) : choisir un sujet fait
 * écrire « Bac 2025 Métropole juin J1 · exercice 2 » dans `exercises.source`.
 *
 * La RLS échoue en SILENCE : `.select()` sur chaque écriture, relecture par le service.
 * Doit échouer sans la migration des sujets d'examen (table absente).
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll, afterEach } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	cleanupAllTestData,
	TEST_SERVICE_ROLE_KEY
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

type LocalClient = SupabaseClient<Database>;
type PaperInsert = Database['public']['Tables']['exam_papers']['Insert'];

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

describe('sujets d’examen', () => {
	let teacherId: string;
	let teacher: LocalClient;
	let student: LocalClient;
	let admin: LocalClient;
	let bac: string;

	/** Sujets créés par un test, retirés après lui (exercices d'abord). */
	const createdPapers: string[] = [];

	/** Sujet posé par le service (décor). */
	async function paper(fields: Partial<PaperInsert> = {}): Promise<string> {
		const { data, error } = await service
			.from('exam_papers')
			.insert({ source_type_id: bac, year: 2025, month: 6, centre: 'Métropole', day: 1, ...fields })
			.select('id')
			.single();
		if (error) throw new Error(`sujet impossible : ${error.message}`);
		createdPapers.push(data.id);
		return data.id;
	}

	async function exerciseOfTeacher(source: string | null = null): Promise<string> {
		const { data, error } = await service
			.from('exercises')
			.insert({
				created_by: teacherId,
				category: 'application',
				title: 'Exercice de test',
				is_public: false,
				source
			})
			.select('id')
			.single();
		if (error) throw new Error(`exercice impossible : ${error.message}`);
		return data.id;
	}

	async function storedSource(exerciseId: string): Promise<string | null> {
		const { data, error } = await service
			.from('exercises')
			.select('source')
			.eq('id', exerciseId)
			.single();
		if (error) throw new Error(`relecture impossible : ${error.message}`);
		return data.source;
	}

	beforeAll(async () => {
		await cleanupAllTestData();
		const teacherProfile = await TestData.profile().withRole('teacher').create();
		const studentProfile = await TestData.profile().withRole('student').create();
		const adminProfile = await TestData.profile().withRole('admin').create();
		teacherId = teacherProfile.id;
		teacher = await clientFor(teacherProfile.email);
		student = await clientFor(studentProfile.email);
		admin = await clientFor(adminProfile.email);
		const { data, error } = await service
			.from('source_types')
			.select('id')
			.eq('name', 'Bac')
			.single();
		if (error) throw new Error(`type « Bac » introuvable : ${error.message}`);
		bac = data.id;
	});

	afterEach(async () => {
		if (createdPapers.length === 0) return;
		await service.from('exercises').delete().in('exam_paper_id', createdPapers);
		await service.from('exam_papers').delete().in('id', createdPapers);
		createdPapers.length = 0;
	});

	afterAll(async () => {
		await cleanupAllTestData();
	});

	describe('la liste des sujets', () => {
		it('sans compte, on lit les sujets et leur nom', async () => {
			const id = await paper();
			const { data, error } = await anon
				.from('exam_papers')
				.select('id, exam_paper_label')
				.eq('id', id)
				.single();
			expect(error).toBeNull();
			expect(data?.exam_paper_label).toBe('Bac 2025 Métropole juin J1');
		});

		it('le nom dit la précision, et se passe du centre et du jour absents', async () => {
			const secours = await paper({
				centre: 'Amérique du Nord',
				month: 5,
				day: 2,
				variant: 'secours'
			});
			const zero = await paper({
				year: 2024,
				month: 1,
				centre: null,
				day: null,
				variant: 'sujet-zero'
			});
			const groupe = await paper({
				year: 2023,
				month: 3,
				centre: 'Centres étrangers',
				variant: 'groupe-1'
			});
			const { data } = await anon
				.from('exam_papers')
				.select('id, exam_paper_label')
				.in('id', [secours, zero, groupe]);
			const labels = new Map((data ?? []).map((p) => [p.id, p.exam_paper_label]));
			expect(labels.get(secours)).toBe('Bac 2025 Amérique du Nord mai J2 (secours)');
			expect(labels.get(zero)).toBe('Bac 2024 janvier (sujet zéro)');
			expect(labels.get(groupe)).toBe('Bac 2023 Centres étrangers mars J1 (groupe 1)');
		});

		it('le prof crée un sujet', async () => {
			const { data, error } = await teacher
				.from('exam_papers')
				.insert({ source_type_id: bac, year: 2025, month: 9, centre: 'Polynésie', day: 1 })
				.select('id');
			expect(error).toBeNull();
			expect(data).toHaveLength(1);
			createdPapers.push(data![0].id);
		});

		it('un élève ne crée pas de sujet', async () => {
			const { error } = await student
				.from('exam_papers')
				.insert({ source_type_id: bac, year: 2025, month: 6, centre: 'Asie', day: 1 })
				.select('id');
			expect(error?.code).toBe('42501');
		});

		it('sans compte, on ne crée pas de sujet', async () => {
			const { error } = await anon
				.from('exam_papers')
				.insert({ source_type_id: bac, year: 2025, month: 6, centre: 'Asie', day: 1 })
				.select('id');
			expect(error?.code).toBe('42501');
		});

		it('un sujet en double est refusé, centre écrit en minuscules compris', async () => {
			await paper();
			const { error } = await teacher
				.from('exam_papers')
				.insert({ source_type_id: bac, year: 2025, month: 6, centre: 'métropole', day: 1 })
				.select('id');
			expect(error?.code).toBe('23505');
		});

		it('sans centre ni jour, deux sujets identiques sont aussi en double', async () => {
			await paper({ year: 2021, month: 1, centre: null, day: null, variant: 'sujet-zero' });
			const { error } = await teacher
				.from('exam_papers')
				.insert({
					source_type_id: bac,
					year: 2021,
					month: 1,
					centre: null,
					day: null,
					variant: 'sujet-zero'
				})
				.select('id');
			expect(error?.code).toBe('23505');
		});

		it('le même sujet en septembre ou en secours n’est pas un double', async () => {
			await paper();
			await paper({ month: 9 });
			await paper({ variant: 'secours' });
			const { count } = await service
				.from('exam_papers')
				.select('id', { count: 'exact', head: true })
				.in('id', createdPapers);
			expect(count).toBe(3);
		});

		it('une valeur hors des bornes est refusée', async () => {
			const cases: Partial<PaperInsert>[] = [
				{ month: 13 },
				{ day: 0 },
				{ year: 1999 },
				{ variant: 'pirate' },
				{ centre: '   ' },
				{ centre: ' Métropole' },
				{ centre: 'Métro\npole' },
				{ centre: 'Métropole\u202e' }
			];
			for (const fields of cases) {
				const { error } = await teacher
					.from('exam_papers')
					.insert({ source_type_id: bac, year: 2025, month: 6, centre: 'Asie', day: 1, ...fields })
					.select('id');
				expect(error?.code, JSON.stringify(fields)).toBe('23514');
			}
		});

		it('le prof ne modifie ni ne supprime un sujet', async () => {
			const id = await paper();
			const updated = await teacher
				.from('exam_papers')
				.update({ centre: 'Asie' })
				.eq('id', id)
				.select('id');
			expect(updated.data ?? []).toHaveLength(0);
			const removed = await teacher.from('exam_papers').delete().eq('id', id).select('id');
			expect(removed.data ?? []).toHaveLength(0);
			const { data } = await service.from('exam_papers').select('centre').eq('id', id).single();
			expect(data?.centre).toBe('Métropole');
		});

		it('l’admin supprime un sujet sans exercice, pas un sujet qui en a', async () => {
			const empty = await paper({ centre: 'Asie' });
			const used = await paper();
			const exercise = await exerciseOfTeacher();
			await service
				.from('exercises')
				.update({ exam_paper_id: used, exam_exercise_number: 1 })
				.eq('id', exercise);

			const removed = await admin.from('exam_papers').delete().eq('id', empty).select('id');
			expect(removed.data).toHaveLength(1);
			const refused = await admin.from('exam_papers').delete().eq('id', used).select('id');
			expect(refused.error?.code).toBe('23503');
		});
	});

	describe('le sujet d’un exercice', () => {
		it('choisir un sujet et un numéro écrit le texte de la source', async () => {
			const id = await paper();
			const exercise = await exerciseOfTeacher('Manuel');
			const { data, error } = await teacher
				.from('exercises')
				.update({ exam_paper_id: id, exam_exercise_number: 2 })
				.eq('id', exercise)
				.select('source');
			expect(error).toBeNull();
			expect(data).toEqual([{ source: 'Bac 2025 Métropole juin J1 · exercice 2' }]);
		});

		it('avec un sujet, un texte libre envoyé est remplacé par le texte du sujet', async () => {
			const id = await paper();
			const exercise = await exerciseOfTeacher();
			await teacher
				.from('exercises')
				.update({ exam_paper_id: id, exam_exercise_number: 3, source: 'Texte libre' })
				.eq('id', exercise)
				.select('id');
			expect(await storedSource(exercise)).toBe('Bac 2025 Métropole juin J1 · exercice 3');
		});

		it('retirer le sujet garde le texte libre envoyé', async () => {
			const id = await paper();
			const exercise = await exerciseOfTeacher();
			await teacher
				.from('exercises')
				.update({ exam_paper_id: id, exam_exercise_number: 1 })
				.eq('id', exercise)
				.select('id');
			const { data } = await teacher
				.from('exercises')
				.update({ exam_paper_id: null, exam_exercise_number: null, source: 'Manuel, p. 12' })
				.eq('id', exercise)
				.select('source');
			expect(data).toEqual([{ source: 'Manuel, p. 12' }]);
		});

		it('deux exercices avec le même numéro dans un même sujet sont refusés', async () => {
			const id = await paper();
			const first = await exerciseOfTeacher();
			const second = await exerciseOfTeacher();
			await teacher
				.from('exercises')
				.update({ exam_paper_id: id, exam_exercise_number: 1 })
				.eq('id', first)
				.select('id');
			const { error } = await teacher
				.from('exercises')
				.update({ exam_paper_id: id, exam_exercise_number: 1 })
				.eq('id', second)
				.select('id');
			expect(error?.code).toBe('23505');
		});

		it('un sujet sans numéro, ou un numéro sans sujet, est refusé', async () => {
			const id = await paper();
			const exercise = await exerciseOfTeacher();
			const noNumber = await teacher
				.from('exercises')
				.update({ exam_paper_id: id })
				.eq('id', exercise)
				.select('id');
			expect(noNumber.error?.code).toBe('23514');
			const noPaper = await teacher
				.from('exercises')
				.update({ exam_exercise_number: 2 })
				.eq('id', exercise)
				.select('id');
			expect(noPaper.error?.code).toBe('23514');
		});

		it('l’admin qui corrige un sujet fait réécrire le texte de ses exercices', async () => {
			const id = await paper({ centre: 'Metropole' });
			const exercise = await exerciseOfTeacher();
			await teacher
				.from('exercises')
				.update({ exam_paper_id: id, exam_exercise_number: 4 })
				.eq('id', exercise)
				.select('id');
			const { data } = await admin
				.from('exam_papers')
				.update({ centre: 'Métropole' })
				.eq('id', id)
				.select('id');
			expect(data).toHaveLength(1);
			expect(await storedSource(exercise)).toBe('Bac 2025 Métropole juin J1 · exercice 4');
		});

		it('un élève ne lit pas le sujet d’un exercice privé', async () => {
			const id = await paper();
			const exercise = await exerciseOfTeacher();
			await service
				.from('exercises')
				.update({ exam_paper_id: id, exam_exercise_number: 1 })
				.eq('id', exercise);
			const { data } = await student.from('exercises').select('exam_paper_id').eq('id', exercise);
			expect(data ?? []).toHaveLength(0);
		});
	});
});
