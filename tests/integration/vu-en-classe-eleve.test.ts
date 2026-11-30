/**
 * « Vu en classe » : lecture élève des points du cahier de texte (base locale)
 * ===========================================================================
 *
 * Migration : 20261130*_vu_en_classe_lecture_eleve.sql (chantier `travail-libre`, PR 3)
 *
 * Décision 4 de David (2026-11-30) : un élève lit les points du programme
 * cochés sur les séances PUBLIÉES et PASSÉES de ses classes ACTIVES ; rien
 * d'une séance non publiée ou future, rien d'une autre classe, rien d'une
 * classe quittée.
 *
 * ⚠️ Chaque refus est adossé à une écriture vérifiée par le client `service` :
 * sans elle, « l'élève ne voit rien » serait vrai aussi quand rien n'est écrit.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import { getSeenInClassNodes } from '#lib/server/seen-in-class.ts';
import type { Database } from '#lib/types/database.ts';

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const TEST_GRADE = '5';

const PUBLIEE_ID = 'da41e400-0000-4000-8000-00000000e001';
const BROUILLON_ID = 'da41e400-0000-4000-8000-00000000e002';
const FUTURE_ID = 'da41e400-0000-4000-8000-00000000e003';
const AUTRE_CLASSE_ID = 'da41e400-0000-4000-8000-00000000e004';
const AUJOURDHUI_ID = 'da41e400-0000-4000-8000-00000000e005';
const ANCIENNE_ID = 'da41e400-0000-4000-8000-00000000e006';
const TOUTES_LES_SEANCES = [
	PUBLIEE_ID,
	BROUILLON_ID,
	FUTURE_ID,
	AUTRE_CLASSE_ID,
	AUJOURDHUI_ID,
	ANCIENNE_ID
];

function anonClient(): SupabaseClient<Database> {
	return createClient<Database>(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
}

async function clientFor(email: string): Promise<SupabaseClient<Database>> {
	const client = anonClient();
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

function jour(decalage: number): string {
	return new Date(Date.now() + decalage * 86_400_000).toISOString().slice(0, 10);
}

describe('« Vu en classe » : ce que l’élève lit du cahier de texte', () => {
	const service = createServiceRoleClient();
	const nodeIds: string[] = [];
	const pointIds: string[] = [];
	// Une notion par séance : la notion lue dit de quelle séance elle vient
	const notionDe: Record<string, string> = {};

	let eleve: SupabaseClient<Database>;
	let eleveAutreClasse: SupabaseClient<Database>;
	let eleveParti: SupabaseClient<Database>;
	let prof: SupabaseClient<Database>;

	async function creerNoeud(
		kind: 'branch' | 'notion',
		name: string,
		parentId: string | null
	): Promise<string> {
		const { data, error } = await service
			.from('classification_nodes')
			.insert({ kind, name, parent_id: parentId, position: 900 })
			.select('id')
			.single();
		if (error) throw new Error(`nœud ${name} : ${error.message}`);
		nodeIds.push(data.id);
		return data.id;
	}

	beforeAll(async () => {
		await cleanupAllTestData();

		const profilProf = await TestData.profile().withRole('teacher').create();
		prof = await clientFor(profilProf.email);

		const classe = await TestData.class().withName('5e Vu ZZ').create();
		const autreClasse = await TestData.class().withName('4e Vu ZZ').create();

		const profilEleve = await TestData.profile().withRole('student').create();
		const profilAutre = await TestData.profile().withRole('student').create();
		const profilParti = await TestData.profile().withRole('student').create();

		const { error: membresError } = await service.from('class_members').insert([
			{ class_id: classe.id, student_id: profilEleve.id },
			{ class_id: autreClasse.id, student_id: profilAutre.id },
			{ class_id: classe.id, student_id: profilParti.id }
		]);
		expect(membresError).toBeNull();
		// Retiré de la classe = adhésion archivée (depuis le 2026-09-13)
		const { error: sortieError } = await service
			.from('class_members')
			.update({ status: 'archived' })
			.eq('class_id', classe.id)
			.eq('student_id', profilParti.id);
		expect(sortieError).toBeNull();

		eleve = await clientFor(profilEleve.email);
		eleveAutreClasse = await clientFor(profilAutre.email);
		eleveParti = await clientFor(profilParti.email);

		const { error: seancesError } = await service.from('class_journal_entries').insert([
			{
				id: PUBLIEE_ID,
				class_id: classe.id,
				entry_date: jour(-3),
				lesson_content: 'Fractions',
				is_published: true
			},
			{
				id: ANCIENNE_ID,
				class_id: classe.id,
				entry_date: jour(-20),
				lesson_content: 'Angles',
				is_published: true
			},
			{
				id: AUJOURDHUI_ID,
				class_id: classe.id,
				entry_date: jour(0),
				lesson_content: 'Du jour',
				is_published: true
			},
			{
				id: BROUILLON_ID,
				class_id: classe.id,
				entry_date: jour(-2),
				lesson_content: 'Brouillon',
				is_published: false
			},
			{
				id: FUTURE_ID,
				class_id: classe.id,
				entry_date: jour(7),
				lesson_content: 'Contrôle',
				is_published: true
			},
			{
				id: AUTRE_CLASSE_ID,
				class_id: autreClasse.id,
				entry_date: jour(-1),
				lesson_content: 'Autre',
				is_published: true
			}
		]);
		expect(seancesError).toBeNull();

		const tag = crypto.randomUUID().slice(0, 8);
		const brancheId = await creerNoeud('branch', `TEST branche vu ${tag}`, null);
		for (const seance of TOUTES_LES_SEANCES) {
			const notionId = await creerNoeud(
				'notion',
				`TEST notion ${seance.slice(-4)} ${tag}`,
				brancheId
			);
			notionDe[seance] = notionId;
			const { data: point, error: pointError } = await service
				.from('curriculum_points')
				.insert({
					code: `TST-${crypto.randomUUID().slice(0, 8)}`,
					name: `Point ${seance.slice(-4)}`,
					kind: 'savoir_faire',
					grade: TEST_GRADE,
					display_order: 0,
					node_id: notionId
				})
				.select('id')
				.single();
			if (pointError) throw new Error(`point : ${pointError.message}`);
			pointIds.push(point.id);
			const { error: lienError } = await service
				.from('journal_entry_points')
				.insert({ entry_id: seance, point_id: point.id, source: 'manual' });
			expect(lienError).toBeNull();
		}

		// L'écriture est bien là : six séances, six points
		const { data: ecrits } = await service
			.from('journal_entry_points')
			.select('entry_id')
			.in('entry_id', TOUTES_LES_SEANCES);
		expect(ecrits).toHaveLength(TOUTES_LES_SEANCES.length);
	});

	afterAll(async () => {
		await service.from('journal_entry_points').delete().in('entry_id', TOUTES_LES_SEANCES);
		await service.from('class_journal_entries').delete().in('id', TOUTES_LES_SEANCES);
		if (pointIds.length > 0) await service.from('curriculum_points').delete().in('id', pointIds);
		for (const kind of ['notion', 'branch'] as const) {
			await service.from('classification_nodes').delete().in('id', nodeIds).eq('kind', kind);
		}
		await cleanupAllTestData();
	});

	async function seancesLues(client: SupabaseClient<Database>): Promise<string[]> {
		const { data, error } = await client
			.from('journal_entry_points')
			.select('entry_id')
			.in('entry_id', TOUTES_LES_SEANCES);
		expect(error).toBeNull();
		return (data ?? []).map((r) => r.entry_id).sort();
	}

	it('l’élève lit les points des séances publiées et passées de sa classe, aujourd’hui compris', async () => {
		expect(await seancesLues(eleve)).toEqual([PUBLIEE_ID, AUJOURDHUI_ID, ANCIENNE_ID].sort());
	});

	it('rien d’un brouillon, d’une séance future ni d’une autre classe', async () => {
		const lues = await seancesLues(eleve);
		expect(lues).not.toContain(BROUILLON_ID);
		expect(lues).not.toContain(FUTURE_ID);
		expect(lues).not.toContain(AUTRE_CLASSE_ID);
		expect(await seancesLues(eleveAutreClasse)).toEqual([AUTRE_CLASSE_ID]);
	});

	it('l’élève qui a quitté la classe ne lit plus rien', async () => {
		expect(await seancesLues(eleveParti)).toEqual([]);
	});

	it('un visiteur ne lit rien', async () => {
		const { data } = await anonClient()
			.from('journal_entry_points')
			.select('entry_id')
			.in('entry_id', TOUTES_LES_SEANCES);
		expect(data ?? []).toEqual([]);
	});

	it('l’élève n’écrit pas dans le cahier', async () => {
		const { data } = await eleve
			.from('journal_entry_points')
			.delete()
			.eq('entry_id', PUBLIEE_ID)
			.select('id');
		expect(data ?? []).toEqual([]);
		const { data: restants } = await service
			.from('journal_entry_points')
			.select('id')
			.eq('entry_id', PUBLIEE_ID);
		expect(restants).toHaveLength(1);
	});

	it('l’élève n’ajoute ni ne modifie aucun point', async () => {
		const { error: ajout } = await eleve
			.from('journal_entry_points')
			.insert({ entry_id: PUBLIEE_ID, point_id: pointIds[1], source: 'manual' });
		expect(ajout).not.toBeNull();
		const { data: modifies } = await eleve
			.from('journal_entry_points')
			.update({ source: 'auto' })
			.eq('entry_id', PUBLIEE_ID)
			.select('id');
		expect(modifies ?? []).toEqual([]);
		const { data: lignes } = await service
			.from('journal_entry_points')
			.select('point_id, source')
			.eq('entry_id', PUBLIEE_ID);
		expect(lignes).toEqual([{ point_id: pointIds[0], source: 'manual' }]);
	});

	it('le professeur lit toujours tout', async () => {
		expect(await seancesLues(prof)).toEqual([...TOUTES_LES_SEANCES].sort());
	});

	it('getSeenInClassNodes : les notions vues, avec la date de la séance', async () => {
		const vus = await getSeenInClassNodes(eleve);
		const mesNotions = vus.filter((v) => Object.values(notionDe).includes(v.nodeId));
		expect(mesNotions.sort((a, b) => a.lastDate.localeCompare(b.lastDate))).toEqual([
			{ nodeId: notionDe[ANCIENNE_ID], lastDate: jour(-20) },
			{ nodeId: notionDe[PUBLIEE_ID], lastDate: jour(-3) },
			{ nodeId: notionDe[AUJOURDHUI_ID], lastDate: jour(0) }
		]);
	});
});
