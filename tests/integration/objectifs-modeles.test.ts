/**
 * Un objectif de chapitre porte ses modèles de questions (base locale requise)
 * ============================================================================
 *
 * Chantier `objectifs-chapitre`, étape 3. Deux listes sur l'objectif (« m'entraîner »,
 * « me tester ») et un groupe facultatif. Accès tranché par David le 2026-12-27 : l'élève
 * actif lit les listes des objectifs PUBLIÉS de ses chapitres VISIBLES ; le visiteur ne lit
 * que le texte. Tout passe par les droits réels ; le service ne pose que le décor.
 *
 * @vitest-environment node
 */
import { randomUUID } from 'node:crypto';
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const TABLE = 'chapter_checklist_items';
const LISTES = 'id, content, group_name, practice_template_ids, test_template_ids';
const PUBLIE = new Date(Date.now() - 3600_000).toISOString();

const service = createServiceRoleClient();

function client(): SupabaseClient {
	return createClient(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
}

async function signIn(email: string): Promise<SupabaseClient> {
	const c = client();
	const { error } = await c.auth.signInWithPassword({ email, password: DEFAULT_TEST_PASSWORD });
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return c;
}

async function insertAs(
	c: SupabaseClient,
	table: string,
	row: Record<string, unknown>
): Promise<string> {
	const { data, error } = await c.from(table).insert(row).select('id').single();
	if (error) throw new Error(`${table}: ${error.message}`);
	return (data as { id: string }).id;
}

describe('Objectif de chapitre et ses modèles de questions', () => {
	const [q1, q2, q3] = [randomUUID(), randomUUID(), randomUUID()];
	let prof: SupabaseClient;
	let eleve: SupabaseClient;
	let eleveAilleurs: SupabaseClient;
	let modele: string;
	let chapitre: string;
	let objectif: string;

	/** La ligne du chapitre reliée à l'objectif du modèle, lue par `c`. */
	async function lien(c: SupabaseClient) {
		const { data, error } = await c
			.from(TABLE)
			.select(LISTES)
			.eq('chapter_id', chapitre)
			.eq('source_id', objectif)
			.maybeSingle();
		expect(error).toBeNull();
		return data as Record<string, unknown> | null;
	}

	beforeAll(async () => {
		await cleanupAllTestData();
		const profil = await TestData.profile().withRole('teacher').create();
		prof = await signIn(profil.email);
		const ecole = await insertAs(service, 'schools', {
			name: 'Lycée objectifs YY',
			city: 'Testville',
			country: 'France'
		});
		const annee = await insertAs(service, 'school_years', {
			school_id: ecole,
			name: 'Année objectifs YY',
			start_date: new Date(Date.now() - 30 * 86_400_000).toISOString().slice(0, 10),
			end_date: new Date(Date.now() + 300 * 86_400_000).toISOString().slice(0, 10),
			is_active: true
		});
		const eleveDe = async (nom: string, code: string) => {
			const classe = await insertAs(service, 'classes', {
				name: nom,
				school_id: ecole,
				school_year_id: annee,
				join_code: code,
				is_active: true
			});
			const p = await TestData.profile().withRole('student').create();
			const { error } = await service
				.from('class_members')
				.insert({ class_id: classe, student_id: p.id, status: 'active' });
			expect(error).toBeNull();
			return { classe, client: await signIn(p.email) };
		};
		const a = await eleveDe('1SPE objectifs A YY', 'YYOBJ1');
		eleve = a.client;
		eleveAilleurs = (await eleveDe('1SPE objectifs B YY', 'YYOBJ2')).client;

		chapitre = await insertAs(service, 'class_chapters', {
			class_id: a.classe,
			title: 'Second degré YY',
			display_order: 1,
			is_visible: true
		});
		modele = await insertAs(prof, 'chapter_templates', {
			created_by: profil.id,
			title: 'Second degré YY',
			status: 'published'
		});
		objectif = await insertAs(prof, TABLE, {
			template_id: modele,
			content: 'Factoriser',
			group_name: 'Racines',
			practice_template_ids: [q1, q2],
			test_template_ids: [q2],
			display_order: 0
		});
		const { error } = await prof.rpc('link_chapter_to_template', {
			p_chapter_id: chapitre,
			p_template_id: modele
		});
		expect(error).toBeNull();
	});

	afterAll(async () => {
		await cleanupAllTestData();
	});

	it('relier un chapitre recopie les listes, leur ordre et le groupe', async () => {
		expect(await lien(prof)).toMatchObject({
			group_name: 'Racines',
			practice_template_ids: [q1, q2],
			test_template_ids: [q2]
		});
	});

	it('corriger les listes du modèle les corrige dans le chapitre', async () => {
		const { data, error } = await prof
			.from(TABLE)
			.update({ practice_template_ids: [q3, q1], test_template_ids: [q2, q3], group_name: null })
			.eq('id', objectif)
			.select('id');
		expect(error).toBeNull();
		expect(data).toHaveLength(1);
		expect(await lien(prof)).toMatchObject({
			group_name: null,
			practice_template_ids: [q3, q1],
			test_template_ids: [q2, q3]
		});
	});

	it.each([
		['practice_template_ids', []],
		['test_template_ids', []],
		['group_name', 'Autre']
	])('une ligne de lien ne se corrige pas dans le chapitre : %s', async (colonne, valeur) => {
		const { error } = await prof
			.from(TABLE)
			.update({ [colonne]: valeur })
			.eq('chapter_id', chapitre)
			.eq('source_id', objectif)
			.select('id');
		expect(error?.code).toBe('23514');
	});

	it('un objectif sans modèle a deux listes vides', async () => {
		const id = await insertAs(prof, TABLE, { chapter_id: chapitre, content: 'Rédiger' });
		const { data } = await prof.from(TABLE).select(LISTES).eq('id', id).single();
		expect(data).toMatchObject({
			group_name: null,
			practice_template_ids: [],
			test_template_ids: []
		});
	});

	it('refuse une liste trop longue, un trou dans une liste, un groupe vide', async () => {
		for (const mauvais of [
			{ practice_template_ids: Array.from({ length: 51 }, () => randomUUID()) },
			{ test_template_ids: Array.from({ length: 51 }, () => randomUUID()) },
			{ practice_template_ids: [q1, null] },
			{ test_template_ids: [null] },
			{ group_name: '  ' },
			{ group_name: '\n\t' },
			{ group_name: `A${' '.repeat(100)}` }
		]) {
			const { error } = await prof
				.from(TABLE)
				.insert({ chapter_id: chapitre, content: 'Refusé', ...mauvais })
				.select('id');
			expect(error?.code, JSON.stringify(Object.keys(mauvais))).toBe('23514');
		}
	});

	it('accepte 50 modèles et un groupe de 100 caractères', async () => {
		const liste = Array.from({ length: 50 }, () => randomUUID());
		const id = await insertAs(prof, TABLE, {
			chapter_id: chapitre,
			content: 'Aux limites',
			group_name: 'g'.repeat(100),
			practice_template_ids: liste,
			test_template_ids: liste
		});
		const { data } = await prof.from(TABLE).select(LISTES).eq('id', id).single();
		expect(data).toMatchObject({ practice_template_ids: liste, test_template_ids: liste });
	});

	it("l'élève ne lit la liste qu'une fois l'objectif publié, dans un chapitre visible", async () => {
		expect(await lien(eleve), 'préparé').toBeNull();

		const { data } = await prof
			.from(TABLE)
			.update({ published_at: PUBLIE })
			.eq('chapter_id', chapitre)
			.eq('source_id', objectif)
			.select('id');
		expect(data).toHaveLength(1);
		expect(await lien(eleve), 'publié').toMatchObject({ test_template_ids: [q2, q3] });
		expect(await lien(eleveAilleurs), 'autre classe').toBeNull();

		await service.from('class_chapters').update({ is_visible: false }).eq('id', chapitre);
		expect(await lien(eleve), 'chapitre masqué').toBeNull();
		await service.from('class_chapters').update({ is_visible: true }).eq('id', chapitre);
	});

	it("l'élève ne lit pas l'objectif du modèle et ne change aucune liste", async () => {
		const { data: source } = await eleve.from(TABLE).select(LISTES).eq('id', objectif);
		expect(source).toEqual([]);
		const { data } = await eleve
			.from(TABLE)
			.update({ test_template_ids: [] })
			.eq('chapter_id', chapitre)
			.select('id');
		expect(data ?? []).toEqual([]);
		expect(await lien(prof)).toMatchObject({ test_template_ids: [q2, q3] });
	});

	it('le visiteur sans compte ne lit rien', async () => {
		const { data, error } = await client().from(TABLE).select(LISTES);
		expect(error?.code).toBe('42501');
		expect(data).toBeNull();
	});
});
