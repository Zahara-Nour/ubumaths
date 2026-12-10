/**
 * Exercices Blocs donnés : qui lit quoi (journal `blockly-playground`, § 11)
 * =========================================================================
 *
 * Décision de David (2026-12-09) :
 *   - le prof lit les affectations et les essais des élèves ;
 *   - l'élève lit ses affectations (classe où il est ACTIF, ou à son nom), ses essais, et
 *     l'exercice non public qu'on lui a donné — jamais la solution ;
 *   - l'élève archivé ne voit plus ce qui a été donné à la classe, garde ce qui est à son nom
 *     et relit ses essais ;
 *   - l'admin : rien de neuf ; anon : rien ;
 *   - un essai est écrit par le serveur seul (client service) : aucune personne connectée
 *     n'écrit, ne modifie ni n'efface un essai ;
 *   - un exercice donné, ou qui a des essais, ne se supprime pas ; retirer une affectation
 *     garde les essais.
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
const VERDICT = { reussi: true, etape: 'cas', cas: [{ reussi: true, cache: false }] };

const service = createServiceRoleClient();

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
		.insert({ author_id: auteurId, title: titre, is_public: isPublic, starter: DEPART })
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
	return data.id as string;
}

async function inscrire(classeId: string, eleveId: string) {
	const { error } = await service
		.from('class_members')
		.insert({ class_id: classeId, student_id: eleveId, status: 'active' });
	if (error) throw new Error(`inscription impossible : ${error.message}`);
}

/** Essai écrit comme le fera le serveur : par le client service. */
async function ecrireEssai(
	exerciceId: string,
	affectationId: string,
	eleveId: string,
	numero: number
): Promise<string> {
	const { data, error } = await service
		.from('blockly_exercise_attempts')
		.insert({
			exercise_id: exerciceId,
			assignment_id: affectationId,
			student_id: eleveId,
			attempt_number: numero,
			program: SOLUTION,
			verdict: VERDICT,
			is_correct: true,
			exercise_updated_at: new Date().toISOString()
		})
		.select('id')
		.single();
	if (error) throw new Error(`essai non écrit : ${error.message}`);
	return data.id as string;
}

async function idsLus(client: SupabaseClient, table: string, ids: string[]): Promise<string[]> {
	const { data, error } = await client.from(table).select('id').in('id', ids);
	// Refus par les droits (42501) ou par la RLS (zéro ligne) : rien de lu dans les deux cas.
	if (error) {
		expect(error.code).toBe('42501');
		return [];
	}
	return (data ?? []).map((ligne) => ligne.id as string).sort();
}

// ============================================================================
// TESTS
// ============================================================================

describe('exercices Blocs donnés : affectations et essais', () => {
	let prof: { id: string; email: string };
	let admin: { id: string; email: string };
	let actif: { id: string; email: string };
	let archive: { id: string; email: string };
	let horsClasse: { id: string; email: string };
	let classeId: string;
	let autreClasseId: string;
	let priveId: string;
	let priveAutreProfId: string;
	let publicAutreProfId: string;
	let aLaClasseId: string;
	let aArchiveId: string;
	let essaiActifId: string;
	let essaiArchiveId: string;

	beforeAll(async () => {
		await cleanupAllTestData();
		prof = await TestData.profile().withRole('teacher').create();
		admin = await TestData.profile().withRole('admin').create();
		actif = await TestData.profile().withRole('student').create();
		archive = await TestData.profile().withRole('student').create();
		horsClasse = await TestData.profile().withRole('student').create();
		classeId = (await TestData.class().withName('zz-blocs-classe').create()).id;
		autreClasseId = (await TestData.class().withName('zz-blocs-autre').create()).id;
		await inscrire(classeId, actif.id);
		await inscrire(classeId, archive.id);
		await inscrire(autreClasseId, horsClasse.id);

		const clientProf = await clientFor(prof.email);
		priveId = await creerExercice(clientProf, prof.id, 'zz-privé', false);
		// Mono-professeur : un seul compte prof. Les exercices « d'un autre » sont écrits par le
		// client service au nom de l'admin (aucune policy ne lui permet d'en écrire lui-même).
		priveAutreProfId = await creerExercice(service, admin.id, 'zz-privé-autre', false);
		publicAutreProfId = await creerExercice(service, admin.id, 'zz-public-autre', true);

		// Donné à la classe, et à l'élève qui sera archivé, à son nom.
		const aClasse = await clientProf
			.from('blockly_exercise_assignments')
			.insert({ exercise_id: priveId, class_id: classeId, assigned_by: prof.id })
			.select('id')
			.single();
		if (aClasse.error) throw new Error(`affectation impossible : ${aClasse.error.message}`);
		aLaClasseId = aClasse.data.id as string;
		const aNom = await clientProf
			.from('blockly_exercise_assignments')
			.insert({ exercise_id: publicAutreProfId, student_id: archive.id, assigned_by: prof.id })
			.select('id')
			.single();
		if (aNom.error) throw new Error(`affectation nominale impossible : ${aNom.error.message}`);
		aArchiveId = aNom.data.id as string;

		essaiActifId = await ecrireEssai(priveId, aLaClasseId, actif.id, 1);
		essaiArchiveId = await ecrireEssai(priveId, aLaClasseId, archive.id, 1);

		// Puis l'élève sort de la classe.
		const sortie = await service
			.from('class_members')
			.update({ status: 'archived' })
			.eq('class_id', classeId)
			.eq('student_id', archive.id)
			.select('id');
		if (sortie.error || sortie.data?.length !== 1) throw new Error('archivage impossible');
	});

	afterAll(async () => {
		const pg = await getPostgresClient();
		const auteurs = [prof.id, admin.id];
		await pg.query(
			'delete from blockly_exercise_attempts where exercise_id in (select id from blockly_exercises where author_id = any($1))',
			[auteurs]
		);
		await pg.query('delete from blockly_exercise_assignments where assigned_by = any($1)', [
			auteurs
		]);
		await pg.query('delete from blockly_exercises where author_id = any($1)', [auteurs]);
		await pg.query('delete from classes where id = any($1)', [[classeId, autreClasseId]]);
		await cleanupAllTestData();
	});

	// --- 1. Donner -----------------------------------------------------------

	it('le prof donne son exercice, ou un exercice public, à une classe ou à un élève', async () => {
		const client = await clientFor(prof.email);
		const { data, error } = await client
			.from('blockly_exercise_assignments')
			.insert({
				exercise_id: publicAutreProfId,
				class_id: autreClasseId,
				assigned_by: prof.id,
				max_attempts: 5
			})
			.select('id');
		expect(error).toBeNull();
		expect(data).toHaveLength(1);
	});

	it('le prof ne donne pas l’exercice non public d’un autre', async () => {
		const client = await clientFor(prof.email);
		const { data } = await client
			.from('blockly_exercise_assignments')
			.insert({ exercise_id: priveAutreProfId, class_id: classeId, assigned_by: prof.id })
			.select('id');
		expect(data ?? []).toHaveLength(0);
	});

	it('le prof ne donne pas au nom d’un autre, ni deux fois à la même classe', async () => {
		const client = await clientFor(prof.email);
		const auNomDunAutre = await client
			.from('blockly_exercise_assignments')
			.insert({ exercise_id: priveId, class_id: autreClasseId, assigned_by: admin.id })
			.select('id');
		expect(auNomDunAutre.data ?? []).toHaveLength(0);
		const doublon = await client
			.from('blockly_exercise_assignments')
			.insert({ exercise_id: priveId, class_id: classeId, assigned_by: prof.id })
			.select('id');
		expect(doublon.error?.code).toBe('23505');
	});

	it('une affectation vise une classe OU un élève', async () => {
		const client = await clientFor(prof.email);
		const lesDeux = await client
			.from('blockly_exercise_assignments')
			.insert({
				exercise_id: priveId,
				class_id: autreClasseId,
				student_id: horsClasse.id,
				assigned_by: prof.id
			})
			.select('id');
		expect(lesDeux.error?.code).toBe('23514');
	});

	it('le prof ne donne pas à un compte qui n’est pas un élève inscrit', async () => {
		const client = await clientFor(prof.email);
		const { data } = await client
			.from('blockly_exercise_assignments')
			.insert({ exercise_id: priveId, student_id: admin.id, assigned_by: prof.id })
			.select('id');
		expect(data ?? []).toHaveLength(0);
	});

	it('ni l’élève ni l’admin ne donnent un exercice', async () => {
		for (const qui of [actif, admin]) {
			const client = await clientFor(qui.email);
			const { data } = await client
				.from('blockly_exercise_assignments')
				.insert({ exercise_id: publicAutreProfId, class_id: classeId, assigned_by: qui.id })
				.select('id');
			expect(data ?? []).toHaveLength(0);
		}
	});

	// --- 2. Lire l'affectation et l'exercice ---------------------------------

	it('l’élève actif lit l’affectation de sa classe et l’exercice non public, pas la solution', async () => {
		const client = await clientFor(actif.email);
		expect(await idsLus(client, 'blockly_exercise_assignments', [aLaClasseId, aArchiveId])).toEqual(
			[aLaClasseId]
		);
		const { data } = await client
			.from('blockly_exercises')
			.select('title, starter')
			.eq('id', priveId)
			.single();
		expect(data).toEqual({ title: 'zz-privé', starter: DEPART });
		const solution = await client
			.from('blockly_exercise_solutions')
			.select('exercise_id')
			.eq('exercise_id', priveId);
		expect(solution.data ?? []).toHaveLength(0);
	});

	it('l’élève d’une autre classe ne lit ni l’affectation ni l’exercice non public', async () => {
		const client = await clientFor(horsClasse.email);
		expect(await idsLus(client, 'blockly_exercise_assignments', [aLaClasseId, aArchiveId])).toEqual(
			[]
		);
		expect(await idsLus(client, 'blockly_exercises', [priveId])).toEqual([]);
	});

	it('l’élève archivé perd ce qui a été donné à la classe, garde ce qui est à son nom', async () => {
		const client = await clientFor(archive.email);
		expect(await idsLus(client, 'blockly_exercise_assignments', [aLaClasseId, aArchiveId])).toEqual(
			[aArchiveId]
		);
		expect(await idsLus(client, 'blockly_exercises', [priveId])).toEqual([]);
	});

	it('le prof lit les affectations ; l’admin et anon, non', async () => {
		const ids = [aLaClasseId, aArchiveId].sort();
		expect(await idsLus(await clientFor(prof.email), 'blockly_exercise_assignments', ids)).toEqual(
			ids
		);
		expect(await idsLus(await clientFor(admin.email), 'blockly_exercise_assignments', ids)).toEqual(
			[]
		);
		expect(await idsLus(clientAnonyme(), 'blockly_exercise_assignments', ids)).toEqual([]);
	});

	it('l’admin ne lit toujours pas l’exercice non public donné', async () => {
		expect(await idsLus(await clientFor(admin.email), 'blockly_exercises', [priveId])).toEqual([]);
	});

	// --- 3. Les essais -------------------------------------------------------

	it('l’élève lit ses essais, pas ceux d’un autre ; l’archivé relit les siens', async () => {
		const ids = [essaiActifId, essaiArchiveId];
		expect(await idsLus(await clientFor(actif.email), 'blockly_exercise_attempts', ids)).toEqual([
			essaiActifId
		]);
		expect(await idsLus(await clientFor(archive.email), 'blockly_exercise_attempts', ids)).toEqual([
			essaiArchiveId
		]);
		expect(
			await idsLus(await clientFor(horsClasse.email), 'blockly_exercise_attempts', ids)
		).toEqual([]);
	});

	it('le prof lit les essais ; l’admin et anon, non', async () => {
		const ids = [essaiActifId, essaiArchiveId].sort();
		expect(await idsLus(await clientFor(prof.email), 'blockly_exercise_attempts', ids)).toEqual(
			ids
		);
		expect(await idsLus(await clientFor(admin.email), 'blockly_exercise_attempts', ids)).toEqual(
			[]
		);
		expect(await idsLus(clientAnonyme(), 'blockly_exercise_attempts', ids)).toEqual([]);
	});

	it('personne de connecté n’écrit, ne modifie ni n’efface un essai', async () => {
		for (const qui of [actif, prof]) {
			const client = await clientFor(qui.email);
			const ecrit = await client
				.from('blockly_exercise_attempts')
				.insert({
					exercise_id: priveId,
					assignment_id: aLaClasseId,
					student_id: actif.id,
					attempt_number: 99,
					program: SOLUTION,
					verdict: VERDICT,
					is_correct: true,
					exercise_updated_at: new Date().toISOString()
				})
				.select('id');
			expect(ecrit.error?.code).toBe('42501');
			const modifie = await client
				.from('blockly_exercise_attempts')
				.update({ is_correct: false })
				.eq('id', essaiActifId)
				.select('id');
			expect(modifie.error?.code).toBe('42501');
			const efface = await client
				.from('blockly_exercise_attempts')
				.delete()
				.eq('id', essaiActifId)
				.select('id');
			expect(efface.error?.code).toBe('42501');
		}
	});

	it('deux essais ne prennent pas le même numéro sur la même affectation', async () => {
		await expect(ecrireEssai(priveId, aLaClasseId, actif.id, 1)).rejects.toThrow(/duplicate/);
	});

	// --- 4. Supprimer --------------------------------------------------------

	it('un exercice donné ne se supprime pas', async () => {
		const client = await clientFor(prof.email);
		const { data, error } = await client
			.from('blockly_exercises')
			.delete()
			.eq('id', priveId)
			.select('id');
		expect(error?.code).toBe('23503');
		expect(data ?? []).toHaveLength(0);
	});

	it('retirer l’affectation garde les essais ; l’exercice qui a des essais reste', async () => {
		const client = await clientFor(prof.email);
		const retire = await client
			.from('blockly_exercise_assignments')
			.delete()
			.eq('id', aLaClasseId)
			.select('id');
		expect(retire.data).toHaveLength(1);

		const { data: essais } = await service
			.from('blockly_exercise_attempts')
			.select('id, assignment_id')
			.in('id', [essaiActifId, essaiArchiveId]);
		expect(essais).toHaveLength(2);
		expect((essais ?? []).every((essai) => essai.assignment_id === null)).toBe(true);
		// L'élève relit encore son essai.
		expect(
			await idsLus(await clientFor(actif.email), 'blockly_exercise_attempts', [essaiActifId])
		).toEqual([essaiActifId]);

		const supprime = await client.from('blockly_exercises').delete().eq('id', priveId).select('id');
		expect(supprime.error?.code).toBe('23503');
	});

	it('l’admin et l’élève ne retirent pas une affectation', async () => {
		for (const qui of [admin, archive]) {
			const client = await clientFor(qui.email);
			const { data } = await client
				.from('blockly_exercise_assignments')
				.delete()
				.eq('id', aArchiveId)
				.select('id');
			expect(data ?? []).toHaveLength(0);
		}
	});

	it('l’affectation à son nom reste lisible par l’élève archivé, avec son exercice', async () => {
		const client = await clientFor(archive.email);
		expect(await idsLus(client, 'blockly_exercise_assignments', [aArchiveId])).toEqual([
			aArchiveId
		]);
		expect(await idsLus(client, 'blockly_exercises', [publicAutreProfId])).toEqual([
			publicAutreProfId
		]);
	});

	it('un exercice NON public donné à son nom : lu par l’élève, actif ou archivé, et par lui seul', async () => {
		const clientProf = await clientFor(prof.email);
		const nominalId = await creerExercice(clientProf, prof.id, 'zz-privé-nominal', false);
		for (const eleve of [actif, archive]) {
			const donne = await clientProf
				.from('blockly_exercise_assignments')
				.insert({ exercise_id: nominalId, student_id: eleve.id, assigned_by: prof.id })
				.select('id');
			expect(donne.error).toBeNull();
			expect(donne.data).toHaveLength(1);
		}
		for (const eleve of [actif, archive]) {
			expect(await idsLus(await clientFor(eleve.email), 'blockly_exercises', [nominalId])).toEqual([
				nominalId
			]);
		}
		expect(
			await idsLus(await clientFor(horsClasse.email), 'blockly_exercises', [nominalId])
		).toEqual([]);
	});

	it('totaux des essais par la fonction : l’élève les siens seuls, l’admin rien, anon refusé', async () => {
		type Total = { student_id: string; attempts: number };
		const totaux = async (client: SupabaseClient) =>
			client.rpc('blockly_exercise_attempt_totals', { p_exercise_id: priveId });

		const duProf = await totaux(await clientFor(prof.email));
		expect(duProf.error).toBeNull();
		expect(((duProf.data ?? []) as Total[]).map((t) => t.student_id).sort()).toEqual(
			[actif.id, archive.id].sort()
		);

		const delEleve = await totaux(await clientFor(actif.email));
		expect(delEleve.error).toBeNull();
		expect((delEleve.data ?? []) as Total[]).toEqual([
			expect.objectContaining({ student_id: actif.id, attempts: 1 })
		]);

		const deLAdmin = await totaux(await clientFor(admin.email));
		expect(deLAdmin.error).toBeNull();
		expect(deLAdmin.data).toEqual([]);

		const anonyme = await totaux(clientAnonyme());
		expect(anonyme.error?.code).toBe('42501');
	});
	// --- Archiver (journal `blockly-suites` § 2, Q6 A, validé le 2026-12-10) -----------------

	it('un exercice archivé ne se donne plus, ni par son auteur ni, public, par un autre ; désarchivé, si', async () => {
		const client = await clientFor(prof.email);
		const aArchiver = await creerExercice(client, prof.id, 'zz-archivé', true);
		const archive = await client
			.from('blockly_exercises')
			.update({ archived_at: new Date().toISOString() })
			.eq('id', aArchiver)
			.select('id');
		expect(archive.data).toHaveLength(1);

		const donne = await client
			.from('blockly_exercise_assignments')
			.insert({ exercise_id: aArchiver, class_id: autreClasseId, assigned_by: prof.id })
			.select('id');
		expect(donne.data ?? []).toHaveLength(0);
		expect(donne.error?.code).toBe('42501');

		// Public d'un autre, archivé par son auteur : le prof ne le donne pas non plus
		const archivePublic = await service
			.from('blockly_exercises')
			.update({ archived_at: new Date().toISOString() })
			.eq('id', publicAutreProfId)
			.select('id');
		expect(archivePublic.data).toHaveLength(1);
		const donnePublic = await client
			.from('blockly_exercise_assignments')
			.insert({ exercise_id: publicAutreProfId, student_id: actif.id, assigned_by: prof.id })
			.select('id');
		expect(donnePublic.data ?? []).toHaveLength(0);

		// Désarchivé : il se donne de nouveau
		await client
			.from('blockly_exercises')
			.update({ archived_at: null })
			.eq('id', aArchiver)
			.select('id');
		const redonne = await client
			.from('blockly_exercise_assignments')
			.insert({ exercise_id: aArchiver, class_id: autreClasseId, assigned_by: prof.id })
			.select('id');
		expect(redonne.error).toBeNull();
		expect(redonne.data).toHaveLength(1);

		await service
			.from('blockly_exercises')
			.update({ archived_at: null })
			.eq('id', publicAutreProfId);
	});

	it('archivé, l’exercice déjà donné reste lu par l’élève ; public, par anon (lien direct)', async () => {
		// Exercice non public donné à la classe de l'élève actif, puis archivé
		const client = await clientFor(prof.email);
		const donneId = await creerExercice(client, prof.id, 'zz-donné-puis-archivé', false);
		const donne = await client
			.from('blockly_exercise_assignments')
			.insert({ exercise_id: donneId, class_id: classeId, assigned_by: prof.id })
			.select('id')
			.single();
		if (donne.error) throw new Error(`affectation impossible : ${donne.error.message}`);
		const archive = await client
			.from('blockly_exercises')
			.update({ archived_at: new Date().toISOString() })
			.eq('id', donneId)
			.select('id');
		expect(archive.data).toHaveLength(1);
		const eleveActif = await clientFor(actif.email);
		expect(await idsLus(eleveActif, 'blockly_exercises', [donneId])).toEqual([donneId]);
		expect(await idsLus(eleveActif, 'blockly_exercise_assignments', [donne.data.id])).toEqual([
			donne.data.id
		]);

		await service
			.from('blockly_exercises')
			.update({ archived_at: new Date().toISOString() })
			.eq('id', publicAutreProfId);
		try {
			expect(await idsLus(clientAnonyme(), 'blockly_exercises', [publicAutreProfId])).toEqual([
				publicAutreProfId
			]);
		} finally {
			await service
				.from('blockly_exercises')
				.update({ archived_at: null })
				.eq('id', publicAutreProfId);
		}
	});

	it('le prof n’archive pas l’exercice d’un autre ; l’élève n’archive rien', async () => {
		const parLeProf = await (
			await clientFor(prof.email)
		)
			.from('blockly_exercises')
			.update({ archived_at: new Date().toISOString() })
			.eq('id', publicAutreProfId)
			.select('id');
		expect(parLeProf.data ?? []).toHaveLength(0);
		const parLEleve = await (
			await clientFor(actif.email)
		)
			.from('blockly_exercises')
			.update({ archived_at: new Date().toISOString() })
			.eq('id', priveId)
			.select('id');
		expect(parLEleve.data ?? []).toHaveLength(0);
	});
});
