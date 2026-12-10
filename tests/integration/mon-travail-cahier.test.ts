/**
 * « Mon travail » reçoit les travaux à faire du cahier de texte (base locale)
 * ==========================================================================
 *
 * Migration : 20261210150845_mon_travail_coches_cahier.sql
 * Décision : docs/adr/0053-mon-travail-le-cahier-de-texte-donne-le-travail-de-la-classe.md
 * Comportements validés : docs/wip/mon-travail-progress.md § 5 (PR 1).
 *
 * Question d'accès tranchée par David (2026-12-10) :
 *   - les élèves ACTIFS d'une classe lisent les travaux à faire des séances NON
 *     publiées de leur classe, du jour ou passées — pas le contenu de ces
 *     séances ;
 *   - chaque élève lit et écrit SA seule coche ;
 *   - le prof lit le NOMBRE de coches d'une ligne, sans les noms ;
 *   - personne d'autre (autre classe, lien de consultation, camarade).
 *
 * ⚠️ Aucun test de refus ne se contente d'un `error !== null` : un refus doit
 * être un 42501 (policy) ou une liste vide À CÔTÉ d'un témoin écrit par le
 * client service, sinon « la table n'existe pas » le rendrait vert.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll, beforeEach } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

// ============================================================================
// TYPES
// ============================================================================

type Erreur = { message: string; code?: string } | null;
type Reponse<T = unknown> = PromiseLike<{ data: T; error: Erreur }>;

/**
 * Accès non typé : les tests sont écrits AVANT la migration (et donc avant
 * `db:types`), pour être vérifiés rouges.
 */
interface Filtre extends Reponse<unknown[] | null> {
	eq: (c: string, v: string) => Filtre;
	in: (c: string, v: string[]) => Filtre;
	select: (c?: string) => Reponse<unknown[] | null>;
}
type Loose = {
	from: (t: string) => {
		insert: (
			rows: unknown
		) => Reponse<unknown> & { select: (c?: string) => Reponse<unknown[] | null> };
		update: (row: unknown) => Filtre;
		delete: () => Filtre;
		select: (c: string) => Filtre;
	};
	rpc: (fn: string, args?: Record<string, unknown>) => Reponse<unknown>;
};

const loose = (client: unknown) => client as unknown as Loose;

interface TravailVisible {
	homework_id: string;
	entry_id: string;
	class_id: string;
	class_name: string;
	entry_date: string;
	entry_published: boolean;
	content: string;
	due_date: string | null;
	done_at: string | null;
}

interface CompteCoches {
	homework_id: string;
	done_count: number;
	student_count: number;
}

// ============================================================================
// CONSTANTS
// ============================================================================

const PRIVILEGE_INSUFFISANT = '42501';
const SHARE_TOKEN = 'MtCahierCochesAa';

// Séances de la classe A (une par jour : `unique_class_entry_date`)
const PUBLIEE_ID = 'da41e400-0000-4000-8000-00000000e001';
const BROUILLON_ID = 'da41e400-0000-4000-8000-00000000e002';
const FUTURE_ID = 'da41e400-0000-4000-8000-00000000e003';
const DU_JOUR_ID = 'da41e400-0000-4000-8000-00000000e004';
// Séance de la classe B
const AUTRE_ID = 'da41e400-0000-4000-8000-00000000e005';
const SEANCES = [PUBLIEE_ID, BROUILLON_ID, FUTURE_ID, DU_JOUR_ID, AUTRE_ID];

// Lignes de travail posées par le client service avant chaque test
const L_PUBLIEE = 'da41e400-0000-4000-8000-00000000f001';
const L_BROUILLON = 'da41e400-0000-4000-8000-00000000f002';
const L_BROUILLON_ANCIENNE = 'da41e400-0000-4000-8000-00000000f003';
const L_FUTURE = 'da41e400-0000-4000-8000-00000000f004';
const L_DU_JOUR = 'da41e400-0000-4000-8000-00000000f005';
const L_AUTRE = 'da41e400-0000-4000-8000-00000000f006';

// ============================================================================
// FUNCTIONS
// ============================================================================

function jour(decalage: number): string {
	return new Date(Date.now() + decalage * 86_400_000).toISOString().slice(0, 10);
}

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

// ============================================================================
// TESTS
// ============================================================================

describe('Mon travail : travaux du cahier de texte et coche « Fait »', () => {
	const service = createServiceRoleClient();
	let classeId: string;
	let autreClasseId: string;
	let prof: SupabaseClient<Database>;
	let eleve: SupabaseClient<Database>;
	let camarade: SupabaseClient<Database>;
	let eleveAutreClasse: SupabaseClient<Database>;
	let eleveArrive: SupabaseClient<Database>;
	let eleveArchive: SupabaseClient<Database>;
	let eleveId: string;
	let camaradeId: string;
	let archiveId: string;

	async function mesTravaux(client: SupabaseClient<Database>): Promise<TravailVisible[]> {
		const { data, error } = await loose(client).rpc('get_my_journal_homework', {
			p_since: jour(-60)
		});
		expect(error).toBeNull();
		return data as TravailVisible[];
	}

	async function cochesEnBase(homeworkId: string): Promise<{ student_id: string }[]> {
		const { data, error } = await loose(service)
			.from('journal_homework_completions')
			.select('student_id')
			.eq('homework_id', homeworkId);
		expect(error).toBeNull();
		return (data ?? []) as { student_id: string }[];
	}

	beforeAll(async () => {
		await cleanupAllTestData();

		const profilProf = await TestData.profile().withRole('teacher').create();
		prof = await clientFor(profilProf.email);

		const classe = await TestData.class().withName('3e Mon travail ZZ').create();
		classeId = classe.id;
		const autreClasse = await TestData.class().withName('4e Mon travail ZZ').create();
		autreClasseId = autreClasse.id;

		const [pEleve, pCamarade, pAutre, pArrive, pArchive] = await Promise.all([
			TestData.profile().withRole('student').create(),
			TestData.profile().withRole('student').create(),
			TestData.profile().withRole('student').create(),
			TestData.profile().withRole('student').create(),
			TestData.profile().withRole('student').create()
		]);
		eleveId = pEleve.id;
		camaradeId = pCamarade.id;
		archiveId = pArchive.id;

		const longtemps = new Date(Date.now() - 90 * 86_400_000).toISOString();
		// Mêmes colonnes sur chaque ligne : un insert groupé met NULL dans une
		// colonne absente d'une ligne (pas le défaut).
		const maintenant = new Date().toISOString();
		const { error: membreError } = await service.from('class_members').insert([
			{ class_id: classeId, student_id: pEleve.id, joined_at: longtemps, status: 'active' },
			{ class_id: classeId, student_id: pCamarade.id, joined_at: longtemps, status: 'active' },
			{ class_id: autreClasseId, student_id: pAutre.id, joined_at: longtemps, status: 'active' },
			// Arrivé AUJOURD'HUI : ne voit pas ce qui était dû avant
			{ class_id: classeId, student_id: pArrive.id, joined_at: maintenant, status: 'active' },
			{ class_id: classeId, student_id: pArchive.id, joined_at: longtemps, status: 'archived' }
		]);
		expect(membreError).toBeNull();

		[eleve, camarade, eleveAutreClasse, eleveArrive, eleveArchive] = await Promise.all([
			clientFor(pEleve.email),
			clientFor(pCamarade.email),
			clientFor(pAutre.email),
			clientFor(pArrive.email),
			clientFor(pArchive.email)
		]);

		const { error: seanceError } = await service.from('class_journal_entries').insert([
			{
				id: PUBLIEE_ID,
				class_id: classeId,
				entry_date: jour(-1),
				lesson_content: 'Séance publiée',
				is_published: true
			},
			{
				id: BROUILLON_ID,
				class_id: classeId,
				entry_date: jour(-2),
				lesson_content: 'Secret du brouillon',
				is_published: false
			},
			{
				id: FUTURE_ID,
				class_id: classeId,
				entry_date: jour(5),
				lesson_content: 'Séance préparée d’avance',
				is_published: false
			},
			{
				id: DU_JOUR_ID,
				class_id: classeId,
				entry_date: jour(0),
				lesson_content: 'Séance du jour, non publiée',
				is_published: false
			},
			{
				id: AUTRE_ID,
				class_id: autreClasseId,
				entry_date: jour(-1),
				lesson_content: 'Autre classe',
				is_published: true
			}
		]);
		expect(seanceError).toBeNull();

		const { error: tokenError } = await service
			.from('class_journal_share_tokens')
			.insert({ class_id: classeId, token: SHARE_TOKEN, is_active: true });
		expect(tokenError).toBeNull();
	});

	afterAll(async () => {
		await service.from('class_journal_share_tokens').delete().eq('token', SHARE_TOKEN);
		await service.from('class_journal_entries').delete().in('id', SEANCES);
		await cleanupAllTestData();
	});

	beforeEach(async () => {
		await loose(service).from('journal_entry_homework').delete().in('entry_id', SEANCES);
		const { error } = await loose(service)
			.from('journal_entry_homework')
			.insert([
				{
					id: L_PUBLIEE,
					entry_id: PUBLIEE_ID,
					content: 'Travail publié',
					due_date: jour(3),
					display_order: 0
				},
				{
					id: L_BROUILLON,
					entry_id: BROUILLON_ID,
					content: 'Travail du brouillon',
					due_date: jour(2),
					display_order: 0
				},
				{
					id: L_BROUILLON_ANCIENNE,
					entry_id: BROUILLON_ID,
					content: 'Dû hier',
					due_date: jour(-1),
					display_order: 1
				},
				{
					id: L_FUTURE,
					entry_id: FUTURE_ID,
					content: 'Travail futur',
					due_date: jour(8),
					display_order: 0
				},
				{
					id: L_DU_JOUR,
					entry_id: DU_JOUR_ID,
					content: 'Travail du jour',
					due_date: null,
					display_order: 0
				},
				{
					id: L_AUTRE,
					entry_id: AUTRE_ID,
					content: 'Travail de 4e',
					due_date: jour(3),
					display_order: 0
				}
			]);
		expect(error).toBeNull();
	});

	// ========================================================================
	// Lecture des travaux par l'élève
	// ========================================================================

	it('l’élève ne lit PAS en direct le travail d’une séance non publiée', async () => {
		// Le texte brut (PostgREST) n'est pas masqué des sujets cachés : la lecture
		// directe reste limitée aux séances publiées. Le travail d'une séance non
		// publiée ne passe que par `get_my_journal_homework`.
		const { data, error } = await loose(eleve)
			.from('journal_entry_homework')
			.select('id')
			.in('entry_id', [BROUILLON_ID, DU_JOUR_ID]);
		expect(error).toBeNull();
		expect(data).toEqual([]);

		// Témoin : la ligne de la séance publiée se lit, elle
		const { data: publiee } = await loose(eleve)
			.from('journal_entry_homework')
			.select('id')
			.eq('entry_id', PUBLIEE_ID);
		expect(publiee).toEqual([{ id: L_PUBLIEE }]);
	});

	it('par la fonction, le travail d’une séance non publiée arrive sans le sujet caché', async () => {
		const SUJET = 'da41e400-0000-4000-8000-00000000a001';
		// Le sujet est évalué dans la séance FUTURE : il reste caché jusqu'à elle.
		const { error: sujetError } = await loose(service)
			.from('class_journal_entries')
			.update({ assessment_worksheet_ids: [SUJET] })
			.eq('id', FUTURE_ID);
		expect(sujetError).toBeNull();
		const { error: texteError } = await loose(service)
			.from('journal_entry_homework')
			.update({ content: `Réviser [[worksheet:${SUJET}|Sujet du contrôle]] et ex. 4` })
			.eq('id', L_BROUILLON);
		expect(texteError).toBeNull();

		try {
			const ligne = (await mesTravaux(eleve)).find((t) => t.homework_id === L_BROUILLON);
			expect(ligne?.content).toMatch(/Réviser/);
			expect(ligne?.content).toMatch(/ex\. 4/);
			expect(ligne?.content).not.toMatch(/Sujet du contrôle|worksheet:/);
		} finally {
			await loose(service)
				.from('class_journal_entries')
				.update({ assessment_worksheet_ids: [] })
				.eq('id', FUTURE_ID);
		}
	});

	it('l’élève ne lit PAS le contenu de cette séance non publiée', async () => {
		const { data, error } = await loose(eleve)
			.from('class_journal_entries')
			.select('lesson_content')
			.eq('id', BROUILLON_ID);

		expect(error).toBeNull();
		expect(data).toEqual([]);
	});

	it('la liste de l’élève : séances du jour et passées, publiées ou non, de SA classe', async () => {
		const travaux = await mesTravaux(eleve);
		const ids = travaux.map((t) => t.homework_id).sort();

		expect(ids).toEqual([L_PUBLIEE, L_BROUILLON, L_BROUILLON_ANCIENNE, L_DU_JOUR].sort());

		const brouillon = travaux.find((t) => t.homework_id === L_BROUILLON);
		expect(brouillon).toMatchObject({
			entry_id: BROUILLON_ID,
			class_id: classeId,
			class_name: '3e Mon travail ZZ',
			entry_date: jour(-2),
			entry_published: false,
			content: 'Travail du brouillon',
			due_date: jour(2),
			done_at: null
		});
		expect(travaux.find((t) => t.homework_id === L_PUBLIEE)?.entry_published).toBe(true);
		// Le contenu de la séance ne voyage pas avec ses travaux
		expect(JSON.stringify(travaux)).not.toMatch(/Secret du brouillon/);
	});

	it('pas de travail d’une séance future, ni par la table ni par la liste', async () => {
		const { data, error } = await loose(eleve)
			.from('journal_entry_homework')
			.select('id')
			.eq('entry_id', FUTURE_ID);
		expect(error).toBeNull();
		expect(data).toEqual([]);

		const travaux = await mesTravaux(eleve);
		expect(travaux.map((t) => t.homework_id)).not.toContain(L_FUTURE);
	});

	it('un élève d’une autre classe ne lit rien de la classe A', async () => {
		const { data, error } = await loose(eleveAutreClasse)
			.from('journal_entry_homework')
			.select('id')
			.in('entry_id', [PUBLIEE_ID, BROUILLON_ID, DU_JOUR_ID]);
		expect(error).toBeNull();
		expect(data).toEqual([]);

		const travaux = await mesTravaux(eleveAutreClasse);
		// Témoin : il voit bien le travail de SA classe
		expect(travaux.map((t) => t.homework_id)).toEqual([L_AUTRE]);
	});

	it('arrivé après l’échéance d’une ligne, l’élève ne la voit pas', async () => {
		const travaux = await mesTravaux(eleveArrive);
		const ids = travaux.map((t) => t.homework_id);

		expect(ids).not.toContain(L_BROUILLON_ANCIENNE);
		// Témoin : les lignes dues après son arrivée lui arrivent
		expect(ids).toContain(L_BROUILLON);
		expect(ids).toContain(L_PUBLIEE);
	});

	it('élève archivé : plus rien de cette classe', async () => {
		expect(await mesTravaux(eleveArchive)).toEqual([]);

		const { data, error } = await loose(eleveArchive)
			.from('journal_entry_homework')
			.select('id')
			.in('entry_id', [PUBLIEE_ID, BROUILLON_ID, DU_JOUR_ID]);
		expect(error).toBeNull();
		expect(data).toEqual([]);
	});

	it('anon ne peut pas appeler la liste', async () => {
		const { error } = await loose(anonClient()).rpc('get_my_journal_homework', {
			p_since: jour(-60)
		});
		expect(error?.code).toBe(PRIVILEGE_INSUFFISANT);
	});

	// ========================================================================
	// La coche
	// ========================================================================

	it('l’élève pose SA coche, la relit, puis la retire', async () => {
		const { data: posee, error } = await loose(eleve)
			.from('journal_homework_completions')
			.insert({ homework_id: L_BROUILLON, student_id: eleveId })
			.select('homework_id');
		expect(error).toBeNull();
		expect(posee).toHaveLength(1);

		const travaux = await mesTravaux(eleve);
		expect(travaux.find((t) => t.homework_id === L_BROUILLON)?.done_at).not.toBeNull();

		const { data: retiree, error: delError } = await loose(eleve)
			.from('journal_homework_completions')
			.delete()
			.eq('homework_id', L_BROUILLON)
			.eq('student_id', eleveId)
			.select('homework_id');
		expect(delError).toBeNull();
		expect(retiree).toHaveLength(1);
		expect(await cochesEnBase(L_BROUILLON)).toEqual([]);
	});

	it('un camarade ne lit, ne pose ni ne retire la coche d’un autre', async () => {
		await loose(service)
			.from('journal_homework_completions')
			.insert({ homework_id: L_PUBLIEE, student_id: eleveId });

		const { data: lues, error: readError } = await loose(camarade)
			.from('journal_homework_completions')
			.select('student_id')
			.eq('homework_id', L_PUBLIEE);
		expect(readError).toBeNull();
		expect(lues).toEqual([]);

		const { error: insError } = await loose(camarade)
			.from('journal_homework_completions')
			.insert({ homework_id: L_BROUILLON, student_id: eleveId });
		expect(insError?.code).toBe(PRIVILEGE_INSUFFISANT);

		const { data: suppr } = await loose(camarade)
			.from('journal_homework_completions')
			.delete()
			.eq('homework_id', L_PUBLIEE)
			.select('homework_id');
		expect(suppr ?? []).toEqual([]);

		// La coche de l'élève est toujours là, et aucune n'a été posée en son nom
		expect(await cochesEnBase(L_PUBLIEE)).toEqual([{ student_id: eleveId }]);
		expect(await cochesEnBase(L_BROUILLON)).toEqual([]);
		await loose(service).from('journal_homework_completions').delete().eq('homework_id', L_PUBLIEE);
	});

	it('coche refusée sur une ligne d’une autre classe ou d’une séance future', async () => {
		const { error: autre } = await loose(eleve)
			.from('journal_homework_completions')
			.insert({ homework_id: L_AUTRE, student_id: eleveId });
		expect(autre?.code).toBe(PRIVILEGE_INSUFFISANT);

		const { error: future } = await loose(eleve)
			.from('journal_homework_completions')
			.insert({ homework_id: L_FUTURE, student_id: eleveId });
		expect(future?.code).toBe(PRIVILEGE_INSUFFISANT);

		expect(await cochesEnBase(L_AUTRE)).toEqual([]);
		expect(await cochesEnBase(L_FUTURE)).toEqual([]);
	});

	it('coche refusée à l’élève archivé', async () => {
		const { error } = await loose(eleveArchive)
			.from('journal_homework_completions')
			.insert({ homework_id: L_PUBLIEE, student_id: archiveId });
		expect(error?.code).toBe(PRIVILEGE_INSUFFISANT);
		expect(await cochesEnBase(L_PUBLIEE)).toEqual([]);
	});

	it('l’élève archivé retire encore sa coche (elle est à lui)', async () => {
		const { error: poseError } = await loose(service)
			.from('journal_homework_completions')
			.insert({ homework_id: L_PUBLIEE, student_id: archiveId });
		expect(poseError).toBeNull();

		const { data, error } = await loose(eleveArchive)
			.from('journal_homework_completions')
			.delete()
			.eq('homework_id', L_PUBLIEE)
			.select('homework_id');
		expect(error).toBeNull();
		expect(data).toEqual([{ homework_id: L_PUBLIEE }]);
		expect(await cochesEnBase(L_PUBLIEE)).toEqual([]);
	});

	// ========================================================================
	// Le prof : un nombre, pas des noms
	// ========================================================================

	it('le prof lit le nombre de coches par ligne, sans accès aux coches elles-mêmes', async () => {
		await loose(service)
			.from('journal_homework_completions')
			.insert([
				{ homework_id: L_BROUILLON, student_id: eleveId },
				{ homework_id: L_BROUILLON, student_id: camaradeId }
			]);

		const { data: lignes, error: readError } = await loose(prof)
			.from('journal_homework_completions')
			.select('student_id')
			.eq('homework_id', L_BROUILLON);
		expect(readError).toBeNull();
		expect(lignes).toEqual([]);

		const { data, error } = await loose(prof).rpc('get_journal_homework_completion_counts', {
			p_entry_id: BROUILLON_ID
		});
		expect(error).toBeNull();
		const comptes = data as CompteCoches[];
		// 3 élèves actifs dans la classe A (l'archivé ne compte pas) ; l'élève
		// arrivé aujourd'hui ne voit pas la ligne due hier : il n'y compte pas.
		expect(comptes.find((c) => c.homework_id === L_BROUILLON)).toEqual({
			homework_id: L_BROUILLON,
			done_count: 2,
			student_count: 3
		});
		expect(comptes.find((c) => c.homework_id === L_BROUILLON_ANCIENNE)).toEqual({
			homework_id: L_BROUILLON_ANCIENNE,
			done_count: 0,
			student_count: 2
		});
		expect(JSON.stringify(comptes)).not.toContain(eleveId);
		await loose(service)
			.from('journal_homework_completions')
			.delete()
			.eq('homework_id', L_BROUILLON);
	});

	it('un élève ne peut pas lire les comptes', async () => {
		const { error } = await loose(eleve).rpc('get_journal_homework_completion_counts', {
			p_entry_id: BROUILLON_ID
		});
		expect(error?.code).toBe(PRIVILEGE_INSUFFISANT);
	});

	// ========================================================================
	// Lien de consultation inchangé
	// ========================================================================

	it('le lien de consultation ne rend toujours que les séances publiées', async () => {
		const { data, error } = await loose(anonClient()).rpc('get_class_journal_by_share_token', {
			p_token: SHARE_TOKEN
		});
		expect(error).toBeNull();
		const texte = JSON.stringify(data);
		expect(texte).toMatch(/Travail publié/);
		expect(texte).not.toMatch(/Travail du brouillon|Travail du jour|Travail futur/);
	});

	// ========================================================================
	// Enregistrer la séance garde les coches
	// ========================================================================

	it('modifier le texte d’une ligne garde son identifiant et ses coches', async () => {
		await loose(service)
			.from('journal_homework_completions')
			.insert({ homework_id: L_BROUILLON, student_id: eleveId });

		const { data, error } = await loose(prof).rpc('set_journal_entry_homework', {
			p_entry_id: BROUILLON_ID,
			p_items: [
				{ id: L_BROUILLON, content: 'Travail du brouillon, corrigé', due_date: jour(4) },
				{ id: L_BROUILLON_ANCIENNE, content: 'Dû hier', due_date: jour(-1) },
				{ content: 'Ligne neuve', due_date: null }
			]
		});
		expect(error).toBeNull();
		const lignes = data as { id: string; content: string; display_order: number }[];
		expect(lignes).toHaveLength(3);
		expect(lignes.find((l) => l.id === L_BROUILLON)?.content).toBe('Travail du brouillon, corrigé');
		expect(lignes.find((l) => l.content === 'Ligne neuve')?.display_order).toBe(2);

		expect(await cochesEnBase(L_BROUILLON)).toEqual([{ student_id: eleveId }]);
	});

	it('réordonner les lignes (ordre inversé) garde les coches', async () => {
		await loose(service)
			.from('journal_homework_completions')
			.insert([
				{ homework_id: L_BROUILLON, student_id: eleveId },
				{ homework_id: L_BROUILLON_ANCIENNE, student_id: camaradeId }
			]);

		const { data, error } = await loose(prof).rpc('set_journal_entry_homework', {
			p_entry_id: BROUILLON_ID,
			p_items: [
				{ id: L_BROUILLON_ANCIENNE, content: 'Dû hier', due_date: jour(-1) },
				{ id: L_BROUILLON, content: 'Travail du brouillon', due_date: jour(2) }
			]
		});
		expect(error).toBeNull();
		const lignes = data as { id: string; display_order: number }[];
		expect(lignes.map((l) => [l.id, l.display_order])).toEqual([
			[L_BROUILLON_ANCIENNE, 0],
			[L_BROUILLON, 1]
		]);

		expect(await cochesEnBase(L_BROUILLON)).toEqual([{ student_id: eleveId }]);
		expect(await cochesEnBase(L_BROUILLON_ANCIENNE)).toEqual([{ student_id: camaradeId }]);
		await loose(service)
			.from('journal_homework_completions')
			.delete()
			.in('homework_id', [L_BROUILLON, L_BROUILLON_ANCIENNE]);
	});

	it('effacer une ligne supprime ses coches', async () => {
		await loose(service)
			.from('journal_homework_completions')
			.insert({ homework_id: L_BROUILLON, student_id: eleveId });

		const { error } = await loose(prof).rpc('set_journal_entry_homework', {
			p_entry_id: BROUILLON_ID,
			p_items: [{ id: L_BROUILLON_ANCIENNE, content: 'Dû hier', due_date: jour(-1) }]
		});
		expect(error).toBeNull();

		const { data } = await loose(service)
			.from('journal_entry_homework')
			.select('id')
			.eq('entry_id', BROUILLON_ID);
		expect((data as { id: string }[]).map((l) => l.id)).toEqual([L_BROUILLON_ANCIENNE]);
		expect(await cochesEnBase(L_BROUILLON)).toEqual([]);
	});

	it('l’identifiant d’une ligne d’une AUTRE séance ne la touche pas', async () => {
		const { error } = await loose(prof).rpc('set_journal_entry_homework', {
			p_entry_id: BROUILLON_ID,
			p_items: [{ id: L_PUBLIEE, content: 'Détournée', due_date: null }]
		});
		expect(error).toBeNull();

		const { data } = await loose(service)
			.from('journal_entry_homework')
			.select('id, entry_id, content')
			.eq('id', L_PUBLIEE);
		expect(data).toEqual([{ id: L_PUBLIEE, entry_id: PUBLIEE_ID, content: 'Travail publié' }]);

		// La ligne envoyée est arrivée dans le brouillon, sous un autre identifiant
		const { data: brouillon } = await loose(service)
			.from('journal_entry_homework')
			.select('id, content')
			.eq('entry_id', BROUILLON_ID);
		const lignes = brouillon as { id: string; content: string }[];
		expect(lignes.map((l) => l.content)).toEqual(['Détournée']);
		expect(lignes[0].id).not.toBe(L_PUBLIEE);
	});
});
