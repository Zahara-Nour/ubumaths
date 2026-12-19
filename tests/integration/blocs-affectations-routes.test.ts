/**
 * Exercices Blocs donnés : les routes, sur la vraie base de test (journal § 11)
 * ============================================================================
 *
 * La RLS (blocs-affectations-rls.test.ts) garde les tables ; « Vérifier » écrit l'essai par le
 * client SERVICE. Ce fichier prouve que les routes n'élargissent rien et tiennent les règles :
 *   1. donner : le prof seul, une classe OU un élève inscrit, pas deux fois ;
 *   2. un essai : seulement pour l'élève à qui l'exercice est donné, numéroté, borné par le
 *      nombre d'essais, marqué en retard après la date limite ; sans affectation, rien ;
 *   3. relire : l'élève ses essais, le prof ceux d'un élève et le tableau des résultats ;
 *   4. supprimer : un exercice donné ou qui a des essais reste ; retirer garde les essais.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll, vi } from 'vitest';
import { createClient, type SupabaseClient, type User } from '@supabase/supabase-js';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';
import {
	GET as listerRoute,
	POST as creerRoute
} from '../../src/routes/api/blockly-exercises/+server';
import {
	DELETE as supprimerRoute,
	GET as lireRoute,
	PATCH as archiverRoute
} from '../../src/routes/api/blockly-exercises/[id]/+server';
import { POST as verifierRoute } from '../../src/routes/api/blockly-exercises/[id]/verifier/+server';
import {
	GET as affectationsRoute,
	POST as donnerRoute
} from '../../src/routes/api/blockly-exercises/[id]/affectations/+server';
import { DELETE as retirerRoute } from '../../src/routes/api/blockly-exercises/[id]/affectations/[affectationId]/+server';
import { GET as essaisRoute } from '../../src/routes/api/blockly-exercises/[id]/essais/+server';
import { GET as resultatsRoute } from '../../src/routes/api/blockly-exercises/[id]/resultats/+server';

// ============================================================================
// CONSTANTES
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

/** Valeur d'un cas CACHÉ, et ce que la solution y affiche : ne doivent jamais sortir. */
const N_CACHE = 7777;
const AFFICHE_CACHE = String(2 * N_CACHE);

const service = createServiceRoleClient();

// ============================================================================
// PROGRAMMES (état sérialisé Blockly)
// ============================================================================

type Bloc = Record<string, unknown>;

let prochainId = 0;

function bloc(type: string, reste: Bloc = {}): Bloc {
	prochainId++;
	return { type, id: `b${prochainId}`, ...reste };
}

/** « afficher n × facteur » */
function programme(facteur: number) {
	const calcul = bloc('math_arithmetic', {
		fields: { OP: 'MULTIPLY' },
		inputs: {
			A: { block: bloc('variables_get', { fields: { VAR: { id: 'vn' } } }) },
			B: { block: bloc('math_number', { fields: { NUM: facteur } }) }
		}
	});
	return {
		blocks: {
			languageVersion: 0,
			blocks: [bloc('text_print', { inputs: { TEXT: { block: calcul } } })]
		},
		variables: [{ name: 'n', id: 'vn' }]
	};
}

const DEPART = { blocks: { languageVersion: 0, blocks: [] }, variables: [{ name: 'n', id: 'vn' }] };

function exercice(titre: string, isPublic: boolean) {
	return {
		title: titre,
		instructions: 'Affiche le double de n.',
		level: 'college',
		is_public: isPublic,
		starter: DEPART,
		solution: programme(2),
		configuration: {
			mode: 'solution',
			cas: [
				{ valeurs: { n: 4 }, cache: false },
				{ valeurs: { n: N_CACHE }, cache: true }
			],
			exigences: { boucle: false, condition: false, blocsMax: null, blocsInterdits: [] }
		}
	};
}

// ============================================================================
// HELPERS
// ============================================================================

function clientAnonyme(): SupabaseClient<Database> {
	return createClient<Database>(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
}

async function clientFor(email: string): Promise<SupabaseClient<Database>> {
	const client = clientAnonyme();
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

interface Personne {
	id: string | null;
	client: SupabaseClient<Database>;
}

function locals(personne: Personne): App.Locals {
	const user = personne.id ? ({ id: personne.id } as User) : null;
	return {
		supabase: personne.client as unknown as App.Locals['supabase'],
		safeGetSession: vi.fn().mockResolvedValue({ session: user ? {} : null, user }),
		user,
		requestId: crypto.randomUUID()
	} as unknown as App.Locals;
}

interface Reponse {
	status: number;
	corps: unknown;
	texte: string;
}

/** Appelle une route ; une `error()` de SvelteKit devient un statut. */
async function appeler(
	route: (event: never) => Promise<Response> | Response,
	personne: Personne,
	options: { id?: string; affectationId?: string; corps?: unknown; recherche?: string } = {}
): Promise<Reponse> {
	const url = new URL(`http://localhost/api/blockly-exercises${options.recherche ?? ''}`);
	const body = options.corps === undefined ? undefined : JSON.stringify(options.corps);
	const request = new Request(url, {
		method: body === undefined ? 'GET' : 'POST',
		...(body !== undefined && { body })
	});
	try {
		const reponse = await route({
			locals: locals(personne),
			params: { id: options.id ?? '', affectationId: options.affectationId ?? '' },
			request,
			url,
			getClientAddress: () => `198.51.100.${Math.floor(Math.random() * 250)}`
		} as never);
		const texte = reponse.status === 204 ? '' : await reponse.text();
		return { status: reponse.status, corps: texte ? JSON.parse(texte) : null, texte };
	} catch (lance) {
		const http = lance as { status?: number; body?: unknown };
		if (typeof http.status === 'number') {
			return { status: http.status, corps: http.body, texte: JSON.stringify(http.body) };
		}
		throw lance;
	}
}

async function personne(role: 'teacher' | 'student' | 'admin'): Promise<Personne> {
	const profil = await TestData.profile().withRole(role).create();
	return { id: profil.id, client: await clientFor(profil.email) };
}

async function inscrire(classeId: string, eleveId: string) {
	const { error } = await service
		.from('class_members')
		.insert({ class_id: classeId, student_id: eleveId, status: 'active' });
	if (error) throw new Error(`inscription impossible : ${error.message}`);
}

async function essaisEnBase(exerciceId: string, eleveId: string) {
	const { data, error } = await service
		.from('blockly_exercise_attempts')
		.select('attempt_number, is_correct, is_late, assignment_id, verdict')
		.eq('exercise_id', exerciceId)
		.eq('student_id', eleveId)
		.order('attempt_number');
	if (error) throw new Error(error.message);
	return data ?? [];
}

/**
 * Écrit `combien` essais (numéros 1 à `combien`) par le client service ; seul l'essai numéro
 * `reussiAu` est réussi (le dernier par défaut).
 */
async function ecrireEssais(
	exerciceId: string,
	affectationId: string,
	eleveId: string,
	combien: number,
	reussiAu = combien
) {
	const lignes = Array.from({ length: combien }, (_, i) => ({
		exercise_id: exerciceId,
		assignment_id: affectationId,
		student_id: eleveId,
		attempt_number: i + 1,
		program: DEPART,
		verdict: {},
		is_correct: i === reussiAu - 1,
		exercise_updated_at: new Date().toISOString(),
		// Dates croissantes : l'essai numéro 1 est le plus ancien
		created_at: new Date(Date.UTC(2026, 0, 1) + i * 1000).toISOString()
	}));
	const { error } = await service.from('blockly_exercise_attempts').insert(lignes);
	if (error) throw new Error(`essais non écrits : ${error.message}`);
}

/** Donne un exercice par la route, rend l'identifiant de l'affectation. */
async function donner(prof: Personne, exerciceId: string, corps: Record<string, unknown>) {
	const donne = await appeler(donnerRoute, prof, { id: exerciceId, corps });
	expect(donne.status).toBe(201);
	return (donne.corps as { affectation: { id: string } }).affectation.id;
}

/** Crée un exercice non public par la route, rend son identifiant. */
async function creerPrive(prof: Personne, titre: string) {
	const cree = await appeler(creerRoute, prof, { corps: exercice(titre, false) });
	expect(cree.status).toBe(201);
	return (cree.corps as { exercice: { id: string } }).exercice.id;
}

// ============================================================================
// TESTS
// ============================================================================

describe('exercices Blocs donnés : routes', () => {
	let prof: Personne;
	let eleve: Personne;
	let camarade: Personne;
	let horsClasse: Personne;
	let eleve2: Personne;
	let eleve3: Personne;
	let admin: Personne;
	let classeId: string;
	let autreClasseId: string;
	let priveId: string;
	let publicId: string;
	let affectationClasse: string;
	let affectationRetard: string;

	beforeAll(async () => {
		await cleanupAllTestData();
		prof = await personne('teacher');
		eleve = await personne('student');
		camarade = await personne('student');
		horsClasse = await personne('student');
		eleve2 = await personne('student');
		eleve3 = await personne('student');
		admin = await personne('admin');
		classeId = (await TestData.class().withName('zz-blocs-routes').create()).id;
		autreClasseId = (await TestData.class().withName('zz-blocs-routes-autre').create()).id;
		await inscrire(classeId, eleve.id as string);
		await inscrire(classeId, camarade.id as string);
		await inscrire(autreClasseId, horsClasse.id as string);
		await inscrire(classeId, eleve2.id as string);
		await inscrire(autreClasseId, eleve3.id as string);

		const prive = await appeler(creerRoute, prof, { corps: exercice('zz-privé', false) });
		expect(prive.status).toBe(201);
		priveId = (prive.corps as { exercice: { id: string } }).exercice.id;
		const pub = await appeler(creerRoute, prof, { corps: exercice('zz-public', true) });
		expect(pub.status).toBe(201);
		publicId = (pub.corps as { exercice: { id: string } }).exercice.id;
	}, 60_000);

	afterAll(async () => {
		const pg = await getPostgresClient();
		await pg.query(
			'delete from blockly_exercise_attempts where exercise_id in (select id from blockly_exercises where author_id = $1)',
			[prof.id]
		);
		await pg.query('delete from blockly_exercise_assignments where assigned_by = $1', [prof.id]);
		await pg.query('delete from blockly_exercises where author_id = $1', [prof.id]);
		await pg.query('delete from classes where id = any($1)', [[classeId, autreClasseId]]);
		await cleanupAllTestData();
	});

	// --- 1. Donner -----------------------------------------------------------

	it('le prof donne l’exercice non public à sa classe, avec 2 essais', async () => {
		const donne = await appeler(donnerRoute, prof, {
			id: priveId,
			corps: { classId: classeId, maxAttempts: 2 }
		});
		expect(donne.status).toBe(201);
		affectationClasse = (donne.corps as { affectation: { id: string } }).affectation.id;

		const liste = await appeler(affectationsRoute, prof, { id: priveId });
		expect(liste.status).toBe(200);
		expect(liste.corps).toMatchObject({
			affectations: [{ id: affectationClasse, classe: 'zz-blocs-routes', maxAttempts: 2 }]
		});
	});

	it('donner deux fois à la même classe : 409', async () => {
		const doublon = await appeler(donnerRoute, prof, { id: priveId, corps: { classId: classeId } });
		expect(doublon.status).toBe(409);
	});

	it('donner à une classe absente, ou à un compte qui n’est pas un élève inscrit : 404', async () => {
		const classe = await appeler(donnerRoute, prof, {
			id: priveId,
			corps: { classId: crypto.randomUUID() }
		});
		expect(classe.status).toBe(404);
		const pasEleve = await appeler(donnerRoute, prof, {
			id: priveId,
			corps: { studentId: admin.id }
		});
		expect(pasEleve.status).toBe(404);
	});

	it('une classe ET un élève, ou ni l’un ni l’autre : 400', async () => {
		for (const corps of [{ classId: classeId, studentId: eleve.id }, { maxAttempts: 3 }]) {
			expect((await appeler(donnerRoute, prof, { id: priveId, corps })).status).toBe(400);
		}
	});

	it('l’élève et l’admin ne donnent pas, ne lisent pas les affectations : 403', async () => {
		for (const qui of [eleve, admin]) {
			const donne = await appeler(donnerRoute, qui, { id: publicId, corps: { classId: classeId } });
			expect(donne.status).toBe(403);
			expect((await appeler(affectationsRoute, qui, { id: priveId })).status).toBe(403);
		}
	});

	// --- 2. Les essais ---------------------------------------------------------

	it('l’élève de la classe vérifie l’exercice donné : un essai enregistré, numéroté', async () => {
		const faux = await appeler(verifierRoute, eleve, {
			id: priveId,
			corps: { programme: programme(3), affectationId: affectationClasse }
		});
		expect(faux.status).toBe(200);
		expect(faux.corps).toMatchObject({
			verdict: { reussi: false },
			essai: { numero: 1, max: 2, enRetard: false }
		});

		const juste = await appeler(verifierRoute, eleve, {
			id: priveId,
			corps: { programme: programme(2), affectationId: affectationClasse }
		});
		expect(juste.status).toBe(200);
		expect(juste.corps).toMatchObject({ verdict: { reussi: true }, essai: { numero: 2 } });

		const enBase = await essaisEnBase(priveId, eleve.id as string);
		expect(enBase.map((e) => [e.attempt_number, e.is_correct])).toEqual([
			[1, false],
			[2, true]
		]);
		// Le verdict enregistré est celui de l'élève : rien du cas caché.
		expect(JSON.stringify(enBase)).not.toContain(String(N_CACHE));
		expect(JSON.stringify(enBase)).not.toContain(AFFICHE_CACHE);
	});

	it('essais épuisés : 409 « Tu as utilisé tes 2 essais », rien de plus en base', async () => {
		const encore = await appeler(verifierRoute, eleve, {
			id: priveId,
			corps: { programme: programme(2), affectationId: affectationClasse }
		});
		expect(encore.status).toBe(409);
		expect(encore.texte).toContain('Tu as utilisé tes 2 essais');
		expect(await essaisEnBase(priveId, eleve.id as string)).toHaveLength(2);
	});

	it('essais épuisés, « Vérifier » SANS affectation : 409 aussi, rien de plus en base', async () => {
		const sans = await appeler(verifierRoute, eleve, {
			id: priveId,
			corps: { programme: programme(2) }
		});
		expect(sans.status).toBe(409);
		expect(sans.texte).toContain('Tu as utilisé tes 2 essais');
		expect(await essaisEnBase(priveId, eleve.id as string)).toHaveLength(2);
	});

	it('sans affectation, sur un exercice donné : l’essai est compté d’office (à son nom d’abord)', async () => {
		const donneId = await creerPrive(prof, 'zz-d-office');
		const aLaClasse = await donner(prof, donneId, { classId: classeId, maxAttempts: 5 });
		const aSonNom = await donner(prof, donneId, { studentId: eleve2.id, maxAttempts: 3 });

		const nominal = await appeler(verifierRoute, eleve2, {
			id: donneId,
			corps: { programme: programme(3) }
		});
		expect(nominal.status).toBe(200);
		expect(nominal.corps).toMatchObject({ essai: { numero: 1, max: 3 } });
		expect((await essaisEnBase(donneId, eleve2.id as string)).map((e) => e.assignment_id)).toEqual([
			aSonNom
		]);

		const classe = await appeler(verifierRoute, camarade, {
			id: donneId,
			corps: { programme: programme(3) }
		});
		expect(classe.status).toBe(200);
		expect(classe.corps).toMatchObject({ essai: { numero: 1, max: 5 } });
		expect(
			(await essaisEnBase(donneId, camarade.id as string)).map((e) => e.assignment_id)
		).toEqual([aLaClasse]);
	});

	it('deux « Vérifier » simultanés pour 1 essai : un 200, un 409, un seul essai en base', async () => {
		const courseId = await creerPrive(prof, 'zz-course');
		const affectationId = await donner(prof, courseId, { studentId: eleve2.id, maxAttempts: 1 });
		const corps = { programme: programme(2), affectationId };
		const reponses = await Promise.all([
			appeler(verifierRoute, eleve2, { id: courseId, corps }),
			appeler(verifierRoute, eleve2, { id: courseId, corps })
		]);
		expect(reponses.map((r) => r.status).sort()).toEqual([200, 409]);
		expect(await essaisEnBase(courseId, eleve2.id as string)).toHaveLength(1);
	});

	it('sans nombre d’essais fixé : plafond caché de 200 (« Tu as utilisé tes 200 essais »)', async () => {
		const plafondId = await creerPrive(prof, 'zz-plafond');
		const affectationId = await donner(prof, plafondId, { studentId: eleve3.id });
		await ecrireEssais(plafondId, affectationId, eleve3.id as string, 199);
		const corps = { programme: programme(2), affectationId };

		const dernier = await appeler(verifierRoute, eleve3, { id: plafondId, corps });
		expect(dernier.status).toBe(200);
		expect(dernier.corps).toMatchObject({ essai: { numero: 200, max: null } });

		const deTrop = await appeler(verifierRoute, eleve3, { id: plafondId, corps });
		expect(deTrop.status).toBe(409);
		expect(deTrop.texte).toContain('Tu as utilisé tes 200 essais');
		expect(await essaisEnBase(plafondId, eleve3.id as string)).toHaveLength(200);
	});

	it('l’élève d’une autre classe : affectation introuvable (404), exercice non public 404', async () => {
		const avec = await appeler(verifierRoute, horsClasse, {
			id: priveId,
			corps: { programme: programme(2), affectationId: affectationClasse }
		});
		expect(avec.status).toBe(404);
		const sans = await appeler(verifierRoute, horsClasse, {
			id: priveId,
			corps: { programme: programme(2) }
		});
		expect(sans.status).toBe(404);
		expect(await essaisEnBase(priveId, horsClasse.id as string)).toHaveLength(0);
	});

	it('le prof et anon ne font pas d’essai : 403 / 401', async () => {
		const corps = { programme: programme(2), affectationId: affectationClasse };
		expect((await appeler(verifierRoute, prof, { id: priveId, corps })).status).toBe(403);
		const anon: Personne = { id: null, client: clientAnonyme() };
		expect((await appeler(verifierRoute, anon, { id: priveId, corps })).status).toBe(401);
	});

	it('sans affectation, sur un exercice public : un verdict, rien d’enregistré (Q5)', async () => {
		const libre = await appeler(verifierRoute, horsClasse, {
			id: publicId,
			corps: { programme: programme(2) }
		});
		expect(libre.status).toBe(200);
		expect((libre.corps as { essai?: unknown }).essai).toBeUndefined();
		expect(await essaisEnBase(publicId, horsClasse.id as string)).toHaveLength(0);
	});

	it('date limite passée : l’essai est permis, marqué en retard', async () => {
		const donne = await appeler(donnerRoute, prof, {
			id: publicId,
			corps: { studentId: horsClasse.id, dueDate: '2020-01-01T08:00:00Z' }
		});
		expect(donne.status).toBe(201);
		affectationRetard = (donne.corps as { affectation: { id: string } }).affectation.id;
		const essai = await appeler(verifierRoute, horsClasse, {
			id: publicId,
			corps: { programme: programme(2), affectationId: affectationRetard }
		});
		expect(essai.status).toBe(200);
		expect(essai.corps).toMatchObject({ essai: { numero: 1, max: null, enRetard: true } });
		expect((await essaisEnBase(publicId, horsClasse.id as string))[0]?.is_late).toBe(true);
	});

	// --- 3. Relire -------------------------------------------------------------

	it('l’élève relit ses essais (programme compris) et ses affectations', async () => {
		const lu = await appeler(essaisRoute, eleve, { id: priveId });
		expect(lu.status).toBe(200);
		const corps = lu.corps as {
			essais: { numero: number; reussi: boolean; programme: unknown }[];
			reussi: boolean;
			affectations: { id: string; maxAttempts: number; essaisFaits: number }[];
		};
		expect(corps.essais.map((e) => [e.numero, e.reussi])).toEqual([
			[2, true],
			[1, false]
		]);
		expect(corps.essais[0]?.programme).toMatchObject({ blocks: { languageVersion: 0 } });
		expect(corps.reussi).toBe(true);
		expect(corps.affectations).toEqual([
			{ id: affectationClasse, aSonNom: false, dueDate: null, maxAttempts: 2, essaisFaits: 2 }
		]);
	});

	it('l’élève ne lit pas les essais d’un autre : `?eleve=` lui est refusé (403)', async () => {
		const lu = await appeler(essaisRoute, camarade, {
			id: priveId,
			recherche: `?eleve=${eleve.id}`
		});
		expect(lu.status).toBe(403);
		const siens = await appeler(essaisRoute, camarade, { id: priveId });
		expect((siens.corps as { essais: unknown[] }).essais).toEqual([]);
	});

	it('le prof lit les essais d’un élève ; l’admin, non (403)', async () => {
		const lu = await appeler(essaisRoute, prof, { id: priveId, recherche: `?eleve=${eleve.id}` });
		expect(lu.status).toBe(200);
		expect((lu.corps as { essais: unknown[] }).essais).toHaveLength(2);
		const admin403 = await appeler(essaisRoute, admin, {
			id: priveId,
			recherche: `?eleve=${eleve.id}`
		});
		expect(admin403.status).toBe(403);
	});

	it('résultats : Réussi, Pas commencé, par élève de la classe ; élève 403', async () => {
		const lu = await appeler(resultatsRoute, prof, { id: priveId });
		expect(lu.status).toBe(200);
		const { eleves } = lu.corps as {
			eleves: { eleveId: string; statut: string; essais: number; classes: string[] }[];
		};
		const parId = new Map(eleves.map((ligne) => [ligne.eleveId, ligne]));
		expect(parId.get(eleve.id as string)).toMatchObject({
			statut: 'reussi',
			essais: 2,
			classes: ['zz-blocs-routes']
		});
		expect(parId.get(camarade.id as string)).toMatchObject({ statut: 'pas_commence', essais: 0 });
		expect(parId.has(horsClasse.id as string)).toBe(false);
		expect((await appeler(resultatsRoute, eleve, { id: priveId })).status).toBe(403);
	});

	it('plus de 1 000 essais : résultats et essais faits comptés en base, pas tronqués', async () => {
		const grosId = await creerPrive(prof, 'zz-gros');
		const affectationId = await donner(prof, grosId, { studentId: eleve3.id });
		await ecrireEssais(grosId, affectationId, eleve3.id as string, 1001);

		const resultats = await appeler(resultatsRoute, prof, { id: grosId });
		expect(resultats.status).toBe(200);
		expect(resultats.corps).toMatchObject({
			eleves: [{ eleveId: eleve3.id, statut: 'reussi', essais: 1001 }]
		});

		const lu = await appeler(essaisRoute, eleve3, { id: grosId });
		expect(lu.status).toBe(200);
		expect((lu.corps as { affectations: unknown[] }).affectations).toEqual([
			{ id: affectationId, aSonNom: true, dueDate: null, maxAttempts: null, essaisFaits: 1001 }
		]);
	});

	it('« Réussi » acquis même quand l’essai réussi n’est plus parmi les essais relus', async () => {
		const ancienId = await creerPrive(prof, 'zz-ancien');
		const affectationId = await donner(prof, ancienId, { studentId: eleve3.id });
		await ecrireEssais(ancienId, affectationId, eleve3.id as string, 150, 1);

		const lu = await appeler(essaisRoute, eleve3, { id: ancienId });
		expect(lu.status).toBe(200);
		const corps = lu.corps as { essais: { reussi: boolean }[]; reussi: boolean };
		expect(corps.essais).toHaveLength(100);
		expect(corps.essais.some((essai) => essai.reussi)).toBe(false);
		expect(corps.reussi).toBe(true);
	});

	// --- 4. Supprimer, retirer -------------------------------------------------

	it('un exercice donné ne se supprime pas : 409', async () => {
		const supprime = await appeler(supprimerRoute, prof, { id: priveId });
		expect(supprime.status).toBe(409);
	});

	it('retirer l’affectation : 204, les essais restent, l’exercice aussi (409)', async () => {
		expect(
			(await appeler(retirerRoute, eleve, { id: priveId, affectationId: affectationClasse })).status
		).toBe(403);
		const retire = await appeler(retirerRoute, prof, {
			id: priveId,
			affectationId: affectationClasse
		});
		expect(retire.status).toBe(204);
		const encore = await appeler(retirerRoute, prof, {
			id: priveId,
			affectationId: affectationClasse
		});
		expect(encore.status).toBe(404);

		const enBase = await essaisEnBase(priveId, eleve.id as string);
		expect(enBase).toHaveLength(2);
		expect(enBase.every((essai) => essai.assignment_id === null)).toBe(true);
		const lu = await appeler(essaisRoute, eleve, { id: priveId });
		expect((lu.corps as { essais: unknown[] }).essais).toHaveLength(2);
		expect((await appeler(supprimerRoute, prof, { id: priveId })).status).toBe(409);
	});
	// --- 4. Archiver (journal `blockly-suites` § 2, Q6 A, validé le 2026-12-10) --------------

	it('archiver : hors des listes, plus donnable (409), l’élève qui l’a reçu vérifie encore ; désarchiver le rend donnable', async () => {
		const cree = await appeler(creerRoute, prof, { corps: exercice('zz-à-archiver', true) });
		expect(cree.status).toBe(201);
		const id = (cree.corps as { exercice: { id: string } }).exercice.id;
		const affectation = await donner(prof, id, { classId: classeId });

		const archive = await appeler(archiverRoute, prof, { id, corps: { archive: true } });
		expect(archive.status).toBe(200);
		expect(
			(archive.corps as { exercice: { archived_at: string | null } }).exercice.archived_at
		).not.toBeNull();

		const idsDe = (reponse: Awaited<ReturnType<typeof appeler>>) =>
			(reponse.corps as { exercices: { id: string }[] }).exercices.map((e) => e.id);
		// Hors de la liste publique et de « Mes exercices », dans l'onglet « Archivés »
		expect(idsDe(await appeler(listerRoute, eleve))).not.toContain(id);
		expect(idsDe(await appeler(listerRoute, prof, { recherche: '?mine=true' }))).not.toContain(id);
		expect(
			idsDe(await appeler(listerRoute, prof, { recherche: '?mine=true&archived=true' }))
		).toEqual([id]);

		// Le lien direct reste ouvert ; l'élève qui l'a reçu vérifie encore (Q1, Q2)
		expect((await appeler(lireRoute, eleve, { id })).status).toBe(200);
		const verifie = await appeler(verifierRoute, eleve, {
			id,
			corps: { programme: programme(2), affectationId: affectation }
		});
		expect(verifie.status).toBe(200);
		expect(verifie.corps).toMatchObject({ verdict: { reussi: true }, essai: { numero: 1 } });

		// Plus donnable
		const redonne = await appeler(donnerRoute, prof, { id, corps: { classId: autreClasseId } });
		expect(redonne.status).toBe(409);
		expect(redonne.texte).toContain('archivé');

		// Désarchiver (Q3)
		const desarchive = await appeler(archiverRoute, prof, { id, corps: { archive: false } });
		expect(desarchive.status).toBe(200);
		expect(idsDe(await appeler(listerRoute, prof, { recherche: '?mine=true' }))).toContain(id);
		await donner(prof, id, { classId: autreClasseId });
	});

	it('archiver : l’élève et l’admin 403, exercice introuvable 404, corps invalide 400', async () => {
		expect(
			(await appeler(archiverRoute, eleve, { id: publicId, corps: { archive: true } })).status
		).toBe(403);
		expect(
			(await appeler(archiverRoute, admin, { id: publicId, corps: { archive: true } })).status
		).toBe(403);
		// Mono-professeur : « l'exercice d'un autre » est ici un exercice qu'il ne lit pas
		expect(
			(await appeler(archiverRoute, prof, { id: crypto.randomUUID(), corps: { archive: true } }))
				.status
		).toBe(404);
		expect(
			(await appeler(archiverRoute, prof, { id: publicId, corps: { archive: 'oui' } })).status
		).toBe(400);
		// Rien n'a bougé
		const lu = await appeler(lireRoute, prof, { id: publicId });
		expect(
			(lu.corps as { exercice: { archived_at: string | null } }).exercice.archived_at
		).toBeNull();
	});
});
