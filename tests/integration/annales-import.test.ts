/**
 * Import des annales du bac (`scripts/annales/import.ts`) — base locale requise
 * ============================================================================
 *
 * Accès : une annale importée est PRIVÉE (ni public ni élève), visible de son auteur seul ;
 * aucune règle ne change. Prouvé ici en anonyme et en élève.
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
import { importerAnnales, preparerImport } from '../../scripts/annales/import';
import type { Annale } from '../../scripts/annales/lecture';

type LocalClient = SupabaseClient<Database>;

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const options = { auth: { persistSession: false, autoRefreshToken: false } };
const service: LocalClient = createClient<Database>(SUPABASE_URL, TEST_SERVICE_ROLE_KEY, options);

/** Année sans annale réelle : le décor ne croise aucun sujet existant */
const ANNEE = 2098;

const annale = (numero: number, change: Partial<Annale> = {}): Annale => ({
	base: `${ANNEE}-06-asie-j1-ex${numero}`,
	sujet: { year: ANNEE, month: 6, centre: 'Asie', day: 1, variant: null },
	numero,
	title: `Annale de test ${numero}`,
	category: 'application',
	format: 'classic',
	themes: ['suites', 'recurrence'],
	points: ['TSPE-386', 'TSPE-385'],
	tags: ['python'],
	official: null,
	notes: [],
	statement: 'Énoncé $u_0=2$.',
	solution: 'Correction.',
	...change
});

async function clientFor(email: string): Promise<LocalClient> {
	const client = createClient<Database>(SUPABASE_URL, ANON_KEY, options);
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible : ${error.message}`);
	return client;
}

async function retirerDecor() {
	const { data } = await service.from('exam_papers').select('id').eq('year', ANNEE);
	const ids = (data ?? []).map((p) => p.id);
	if (ids.length === 0) return;
	await service.from('exercises').delete().in('exam_paper_id', ids).select('id');
	await service.from('exam_papers').delete().in('id', ids).select('id');
}

const compter = async () => {
	const { data } = await service
		.from('exercises')
		.select('id, exam_papers!inner(year)')
		.eq('exam_papers.year', ANNEE);
	return data?.length ?? 0;
};

describe('import des annales', () => {
	let prof: { id: string; email: string };
	let eleve: { id: string; email: string };

	beforeAll(async () => {
		await retirerDecor();
		prof = await TestData.profile().withRole('teacher').create();
		eleve = await TestData.profile().withRole('student').create();
	}, 60_000);

	afterAll(async () => {
		await retirerDecor();
		await cleanupAllTestData();
	}, 60_000);

	it('crée l’exercice complet : source, version, tag, nœuds, points, thèmes, niveau', async () => {
		const plan = await preparerImport(service, [annale(1), annale(2, { format: 'true_false' })]);
		expect(plan.sujetsACreer).toHaveLength(1);
		const ids = await importerAnnales(service, plan, prof.id);
		expect(ids).toHaveLength(2);

		const { data: e } = await service
			.from('exercises')
			.select(
				'title, source, is_public, format, created_by, exam_exercise_number, exercise_versions(number, variations), exercise_theme_links(theme_id), exercise_curriculum_points(point_id), exercise_classifications(position)'
			)
			.eq('id', ids[0])
			.single();
		expect(e).toMatchObject({
			title: 'Annale de test 1',
			source: `Bac ${ANNEE} Asie juin J1 · exercice 1`,
			is_public: false,
			created_by: prof.id,
			exam_exercise_number: 1
		});
		expect(e?.exercise_versions).toHaveLength(1);
		expect(e?.exercise_versions[0].variations).toMatchObject([
			{ label: 'guided', statement_md: 'Énoncé $u_0=2$.', solution_md: 'Correction.' }
		]);
		expect(e?.exercise_theme_links).toHaveLength(2);
		expect(e?.exercise_curriculum_points).toHaveLength(2);
		expect(e?.exercise_classifications.filter((c) => c.position === 0)).toHaveLength(1);

		const { data: tags } = await service
			.from('resource_tags')
			.select('tags(name)')
			.eq('resource_kind', 'exercise')
			.eq('resource_id', ids[0]);
		expect(tags?.map((t) => t.tags?.name)).toEqual(['python']);

		const { data: niveau } = await service
			.from('exercise_levels')
			.select('computed_grades, basis')
			.eq('exercise_id', ids[0])
			.single();
		expect(niveau?.basis).toBe('points');
		expect(niveau?.computed_grades).toContain('T_SPE');
	}, 60_000);

	it('relancé, saute les annales déjà là', async () => {
		const plan = await preparerImport(service, [annale(1), annale(2), annale(3)]);
		expect(plan.dejaLa).toHaveLength(2);
		expect(plan.sujetsACreer).toEqual([]);
		expect(await importerAnnales(service, plan, prof.id)).toHaveLength(1);
		expect(await compter()).toBe(3);
	}, 60_000);

	it('signale une annale déjà en base mais sans classement (import coupé en route)', async () => {
		const avant = await preparerImport(service, [annale(3)]);
		expect(avant.incompletes).toEqual([]);
		const { data } = await service
			.from('exercises')
			.select('id')
			.eq('title', 'Annale de test 3')
			.single();
		await service.from('exercise_theme_links').delete().eq('exercise_id', data!.id).select();
		const apres = await preparerImport(service, [annale(3)]);
		expect(apres.aCreer).toEqual([]);
		expect(apres.incompletes).toEqual([`${annale(3).base} (${data!.id})`]);
	}, 60_000);

	it('une annale importée ne se lit ni sans compte, ni en élève ; son auteur la lit', async () => {
		const lire = async (client: LocalClient) => {
			const { data, error } = await client
				.from('exercises')
				.select('id')
				.eq('title', 'Annale de test 1');
			expect(error).toBeNull();
			return data?.length;
		};
		expect(await lire(createClient<Database>(SUPABASE_URL, ANON_KEY, options))).toBe(0);
		expect(await lire(await clientFor(eleve.email))).toBe(0);
		expect(await lire(await clientFor(prof.email))).toBe(1);
	}, 60_000);

	it('un point ou un thème inconnu arrête tout avant la première écriture', async () => {
		const avant = await compter();
		await expect(
			preparerImport(service, [annale(4), annale(5, { points: ['TSPE-999'] })])
		).rejects.toThrow('TSPE-999');
		await expect(preparerImport(service, [annale(4, { themes: ['inconnu'] })])).rejects.toThrow(
			'inconnu'
		);
		expect(await compter()).toBe(avant);
	}, 60_000);

	it('un échec en cours de route retire l’exercice commencé', async () => {
		const avant = await compter();
		const plan = await preparerImport(service, [annale(6)]);
		plan.aCreer[0].themeIds = [crypto.randomUUID()];
		await expect(importerAnnales(service, plan, prof.id)).rejects.toThrow('exercice retiré');
		expect(await compter()).toBe(avant);
	}, 60_000);
});
