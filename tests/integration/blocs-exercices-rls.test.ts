/**
 * Exercices Blocs : qui lit quoi (journal `blockly-playground`, § 6, Q1)
 * =====================================================================
 *
 * Décision de David (2026-12-09) :
 *   - un exercice PUBLIC se lit par tout le monde, même sans compte (titre, consigne,
 *     programme de départ) ;
 *   - un exercice non public, par son auteur seul ;
 *   - la solution et les cas (cachés compris), par l'auteur seul : ils vivent dans une table à
 *     part, `blockly_exercise_solutions`, que le serveur lit par le client service pour vérifier.
 *
 * Ce que le fichier prouve :
 *   1. anon lit l'exercice public, pas le non public, et rien de la table des solutions ;
 *   2. l'élève : pareil, et il n'écrit dans aucune des deux tables ;
 *   3. l'auteur (prof) crée, lit, modifie, supprime son exercice et sa solution ;
 *   4. l’admin (qui n’est pas l’auteur) ne lit pas le non public, ni la solution d'un exercice public, et ne
 *      modifie rien de ce qui n'est pas à lui ;
 *   5. personne ne crée un exercice au nom d'un autre ;
 *   6. supprimer l'exercice supprime sa solution.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';

// ============================================================================
// CONSTANTES
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const DEPART = { blocks: { languageVersion: 0, blocks: [] } };
const SOLUTION = { blocks: { languageVersion: 0, blocks: [{ type: 'text_print', id: 'a' }] } };
const CONFIGURATION = {
	mode: 'solution',
	cas: [{ valeurs: { n: 4 }, cache: false }],
	exigences: { boucle: false, condition: false, blocsMax: null, blocsInterdits: [] }
};

// ============================================================================
// HELPERS
// ============================================================================

function clientAnonyme(): SupabaseClient {
	return createClient(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
}

async function clientFor(email: string): Promise<SupabaseClient> {
	const client = clientAnonyme();
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

async function creerExercice(
	client: SupabaseClient,
	auteurId: string,
	titre: string,
	isPublic: boolean
): Promise<string> {
	const { data, error } = await client
		.from('blockly_exercises')
		.insert({
			author_id: auteurId,
			title: titre,
			instructions: 'zz-consigne',
			is_public: isPublic,
			starter: DEPART
		})
		.select('id')
		.single();
	if (error) throw new Error(`création impossible : ${error.message}`);
	const solution = await client
		.from('blockly_exercise_solutions')
		.insert({ exercise_id: data.id, solution: SOLUTION, configuration: CONFIGURATION })
		.select('exercise_id');
	if (solution.error || solution.data?.length !== 1) {
		throw new Error(`solution non écrite : ${solution.error?.message}`);
	}
	return data.id;
}

async function idsLus(client: SupabaseClient, ids: string[]): Promise<string[]> {
	const { data, error } = await client.from('blockly_exercises').select('id').in('id', ids);
	if (error) throw new Error(error.message);
	return (data ?? []).map((ligne) => ligne.id as string).sort();
}

async function solutionsLues(client: SupabaseClient, ids: string[]): Promise<number> {
	const { data, error } = await client
		.from('blockly_exercise_solutions')
		.select('exercise_id, solution, configuration')
		.in('exercise_id', ids);
	// Refus par les droits (42501) ou par la RLS (zéro ligne) : rien de lu dans les deux cas.
	if (error) {
		expect(error.code).toBe('42501');
		return 0;
	}
	return data?.length ?? 0;
}

// ============================================================================
// TESTS
// ============================================================================

describe('exercices Blocs : exercice public lisible par tous, solution par l’auteur seul', () => {
	let auteur: { id: string; email: string };
	let autre: { id: string; email: string };
	let eleve: { id: string; email: string };
	let publicId: string;
	let priveId: string;

	beforeAll(async () => {
		await cleanupAllTestData();
		auteur = await TestData.profile().withRole('teacher').create();
		autre = await TestData.profile().withRole('admin').create();
		eleve = await TestData.profile().withRole('student').create();
		const client = await clientFor(auteur.email);
		publicId = await creerExercice(client, auteur.id, 'zz-public', true);
		priveId = await creerExercice(client, auteur.id, 'zz-privé', false);
	});

	afterAll(async () => {
		const pg = await getPostgresClient();
		await pg.query('delete from blockly_exercises where author_id = any($1)', [
			[auteur.id, autre.id]
		]);
		await cleanupAllTestData();
	});

	// --- 1. anon -------------------------------------------------------------

	it('anon lit l’exercice public (titre, consigne, départ), pas le non public', async () => {
		const anon = clientAnonyme();
		expect(await idsLus(anon, [publicId, priveId])).toEqual([publicId]);
		const { data } = await anon
			.from('blockly_exercises')
			.select('title, instructions, starter')
			.eq('id', publicId)
			.single();
		expect(data).toEqual({ title: 'zz-public', instructions: 'zz-consigne', starter: DEPART });
	});

	it('anon ne lit aucune solution, même celle d’un exercice public', async () => {
		expect(await solutionsLues(clientAnonyme(), [publicId, priveId])).toBe(0);
	});

	it('anon ne crée pas d’exercice', async () => {
		const { data } = await clientAnonyme()
			.from('blockly_exercises')
			.insert({ author_id: auteur.id, title: 'zz-anon', is_public: true, starter: DEPART })
			.select('id');
		expect(data ?? []).toHaveLength(0);
	});

	// --- 2. élève ------------------------------------------------------------

	it('l’élève lit l’exercice public, pas le non public, ni aucune solution', async () => {
		const client = await clientFor(eleve.email);
		expect(await idsLus(client, [publicId, priveId])).toEqual([publicId]);
		expect(await solutionsLues(client, [publicId, priveId])).toBe(0);
	});

	it('l’élève ne crée pas d’exercice, même à son nom', async () => {
		const client = await clientFor(eleve.email);
		const { data } = await client
			.from('blockly_exercises')
			.insert({ author_id: eleve.id, title: 'zz-élève', is_public: true, starter: DEPART })
			.select('id');
		expect(data ?? []).toHaveLength(0);
	});

	it('l’élève ne touche ni à l’exercice ni à la solution', async () => {
		const client = await clientFor(eleve.email);
		const maj = await client
			.from('blockly_exercises')
			.update({ title: 'zz-piraté' })
			.eq('id', publicId)
			.select('id');
		expect(maj.data ?? []).toHaveLength(0);
		const sol = await client
			.from('blockly_exercise_solutions')
			.update({ solution: {} })
			.eq('exercise_id', publicId)
			.select('exercise_id');
		expect(sol.data ?? []).toHaveLength(0);
	});

	// --- 3. auteur -----------------------------------------------------------

	it('l’auteur lit ses deux exercices et leurs solutions', async () => {
		const client = await clientFor(auteur.email);
		expect(await idsLus(client, [publicId, priveId])).toEqual([publicId, priveId].sort());
		expect(await solutionsLues(client, [publicId, priveId])).toBe(2);
	});

	it('l’auteur modifie son exercice et sa solution', async () => {
		const client = await clientFor(auteur.email);
		const maj = await client
			.from('blockly_exercises')
			.update({ title: 'zz-public modifié' })
			.eq('id', publicId)
			.select('id');
		expect(maj.data).toHaveLength(1);
		const sol = await client
			.from('blockly_exercise_solutions')
			.update({ solution: SOLUTION })
			.eq('exercise_id', publicId)
			.select('exercise_id');
		expect(sol.data).toHaveLength(1);
	});

	it('l’auteur ne donne pas son exercice à un autre', async () => {
		const client = await clientFor(auteur.email);
		const { data, error } = await client
			.from('blockly_exercises')
			.update({ author_id: autre.id })
			.eq('id', priveId)
			.select('id');
		expect(error).not.toBeNull();
		expect(data ?? []).toHaveLength(0);
	});

	// --- 4. admin -------------------------------------------------------

	it('l’admin (qui n’est pas l’auteur) lit l’exercice public seulement, et aucune solution', async () => {
		const client = await clientFor(autre.email);
		expect(await idsLus(client, [publicId, priveId])).toEqual([publicId]);
		expect(await solutionsLues(client, [publicId, priveId])).toBe(0);
	});

	it('l’admin (qui n’est pas l’auteur) ne modifie ni ne supprime l’exercice d’un autre', async () => {
		const client = await clientFor(autre.email);
		const maj = await client
			.from('blockly_exercises')
			.update({ title: 'zz-piraté' })
			.eq('id', publicId)
			.select('id');
		expect(maj.data ?? []).toHaveLength(0);
		const sup = await client.from('blockly_exercises').delete().eq('id', publicId).select('id');
		expect(sup.data ?? []).toHaveLength(0);
	});

	it('l’admin (qui n’est pas l’auteur) n’écrit pas la solution d’un exercice qui n’est pas à lui', async () => {
		const client = await clientFor(autre.email);
		const pg = await getPostgresClient();
		const sansSolution = await pg.query<{ id: string }>(
			`insert into blockly_exercises (author_id, title, is_public, starter)
			 values ($1, 'zz-sans solution', true, '{}'::jsonb) returning id`,
			[auteur.id]
		);
		const { data } = await client
			.from('blockly_exercise_solutions')
			.insert({
				exercise_id: sansSolution.rows[0].id,
				solution: SOLUTION,
				configuration: CONFIGURATION
			})
			.select('exercise_id');
		expect(data ?? []).toHaveLength(0);
	});

	// --- 5. au nom d'un autre --------------------------------------------------

	it('l’admin ne crée pas d’exercice au nom d’un autre', async () => {
		const client = await clientFor(autre.email);
		const { data } = await client
			.from('blockly_exercises')
			.insert({ author_id: auteur.id, title: 'zz-usurpé', is_public: true, starter: DEPART })
			.select('id');
		expect(data ?? []).toHaveLength(0);
	});

	// --- 5 bis. fonction d'écriture (exercice + solution d'un coup) --------------

	function enregistrer(client: SupabaseClient, id: string | null, titre: string) {
		return client.rpc('save_blockly_exercise', {
			...(id !== null && { p_id: id }),
			p_title: titre,
			p_instructions: 'zz',
			p_level: 'college',
			p_is_public: true,
			p_starter: DEPART,
			p_solution: SOLUTION,
			p_configuration: CONFIGURATION
		});
	}

	it('la fonction : l’auteur crée puis modifie, exercice et solution ensemble', async () => {
		const client = await clientFor(auteur.email);
		const cree = await enregistrer(client, null, 'zz-par la fonction');
		expect(cree.error).toBeNull();
		const id = cree.data as string;
		const modifie = await enregistrer(client, id, 'zz-par la fonction, modifié');
		expect(modifie.error).toBeNull();
		expect(modifie.data).toBe(id);
		expect(await solutionsLues(client, [id])).toBe(1);
	});

	it('la fonction : ni anon, ni l’élève, ni l’admin n’écrivent (rien de changé)', async () => {
		const anon = await enregistrer(clientAnonyme(), null, 'zz-anon');
		expect(anon.error).not.toBeNull();
		const eleveCree = await enregistrer(await clientFor(eleve.email), null, 'zz-élève');
		expect(eleveCree.error?.code).toBe('42501');
		const adminModifie = await enregistrer(await clientFor(autre.email), publicId, 'zz-piraté');
		expect(adminModifie.error?.code).toBe('P0002');
		const pg = await getPostgresClient();
		const titre = await pg.query<{ title: string }>(
			'select title from blockly_exercises where id = $1',
			[publicId]
		);
		expect(titre.rows[0].title).not.toBe('zz-piraté');
	});

	// --- 6. suppression --------------------------------------------------------

	it('supprimer l’exercice supprime sa solution', async () => {
		const client = await clientFor(auteur.email);
		const sup = await client.from('blockly_exercises').delete().eq('id', priveId).select('id');
		expect(sup.data).toHaveLength(1);
		const pg = await getPostgresClient();
		const reste = await pg.query(
			'select 1 from blockly_exercise_solutions where exercise_id = $1',
			[priveId]
		);
		expect(reste.rowCount).toBe(0);
	});
});
