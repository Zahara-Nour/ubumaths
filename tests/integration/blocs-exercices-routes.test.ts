/**
 * Exercices Blocs : les routes, sur la vraie base de test
 * ======================================================
 *
 * La RLS (blocs-exercices-rls.test.ts) garde les tables ; ces routes lisent la solution par le
 * client SERVICE. Ce fichier prouve qu'elles n'élargissent rien :
 *   1. un exercice non public : 404 pour anon et l'élève, à la lecture comme à « Vérifier » ;
 *   2. un exercice public : anon lit consigne, départ et cas visibles, JAMAIS la solution ni
 *      un cas caché (ni ses valeurs, ni ce que la solution y affiche) ;
 *   3. « Vérifier » sans compte : verdict juste, et un cas caché ne rend que son verdict ;
 *   4. le prof : création refusée si la solution ne réussit pas ses cas, modification et
 *      suppression de ce qui est à lui ; l'élève : 403.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll, vi } from 'vitest';
import { createClient, type SupabaseClient, type User } from '@supabase/supabase-js';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';
import {
	GET as listerRoute,
	POST as creerRoute
} from '../../src/routes/api/blockly-exercises/+server';
import {
	GET as lireRoute,
	PUT as modifierRoute,
	DELETE as supprimerRoute
} from '../../src/routes/api/blockly-exercises/[id]/+server';
import { POST as verifierRoute } from '../../src/routes/api/blockly-exercises/[id]/verifier/+server';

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

function exercice(titre: string, isPublic: boolean, solution = programme(2)) {
	return {
		title: titre,
		instructions: 'Affiche le double de n.',
		level: 'college',
		is_public: isPublic,
		starter: DEPART,
		solution,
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
	options: { id?: string; corps?: unknown; brut?: string; recherche?: string } = {}
): Promise<Reponse> {
	const url = new URL(`http://localhost/api/blockly-exercises${options.recherche ?? ''}`);
	const body =
		options.brut ?? (options.corps === undefined ? undefined : JSON.stringify(options.corps));
	const request = new Request(url, {
		method: body === undefined ? 'GET' : 'POST',
		...(body !== undefined && { body })
	});
	try {
		const reponse = await route({
			locals: locals(personne),
			params: { id: options.id ?? '' },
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

function idDe(reponse: Reponse): string {
	return (reponse.corps as { exercice: { id: string } }).exercice.id;
}

// ============================================================================
// TESTS
// ============================================================================

describe('exercices Blocs : routes', () => {
	let prof: Personne;
	let eleve: Personne;
	let admin: Personne;
	const anon: Personne = { id: null, client: clientAnonyme() };
	let publicId: string;
	let priveId: string;
	let profId: string;

	beforeAll(async () => {
		await cleanupAllTestData();
		const p = await TestData.profile().withRole('teacher').create();
		const e = await TestData.profile().withRole('student').create();
		const a = await TestData.profile().withRole('admin').create();
		admin = { id: a.id, client: await clientFor(a.email) };
		profId = p.id;
		prof = { id: p.id, client: await clientFor(p.email) };
		eleve = { id: e.id, client: await clientFor(e.email) };

		const creePublic = await appeler(creerRoute, prof, { corps: exercice('zz-public', true) });
		expect(creePublic.status).toBe(201);
		publicId = idDe(creePublic);
		const creePrive = await appeler(creerRoute, prof, { corps: exercice('zz-privé', false) });
		expect(creePrive.status).toBe(201);
		priveId = idDe(creePrive);
	}, 60_000);

	afterAll(async () => {
		const pg = await getPostgresClient();
		await pg.query('delete from blockly_exercises where author_id = $1', [profId]);
		await cleanupAllTestData();
	});

	// --- 1. non public -------------------------------------------------------

	it('exercice non public : 404 pour anon et l’élève, en lecture et en vérification', async () => {
		for (const personne of [anon, eleve]) {
			expect((await appeler(lireRoute, personne, { id: priveId })).status).toBe(404);
			const verifie = await appeler(verifierRoute, personne, {
				id: priveId,
				corps: { programme: programme(2) }
			});
			expect(verifie.status).toBe(404);
		}
	});

	it('la liste publique montre le public, pas le non public', async () => {
		const liste = await appeler(listerRoute, anon);
		expect(liste.status).toBe(200);
		const ids = (liste.corps as { exercices: { id: string }[] }).exercices.map((e) => e.id);
		expect(ids).toContain(publicId);
		expect(ids).not.toContain(priveId);
		expect(liste.texte).not.toContain(profId);
	});

	it('liste : `?mine=true` sans compte → 401 ; au-delà du total → liste vide, pas 500', async () => {
		expect((await appeler(listerRoute, anon, { recherche: '?mine=true' })).status).toBe(401);
		const loin = await appeler(listerRoute, anon, { recherche: '?offset=5000' });
		expect(loin.status).toBe(200);
		expect((loin.corps as { exercices: unknown[] }).exercices).toEqual([]);
	});

	// --- 2. public, lu sans compte ---------------------------------------------

	it('anon lit l’exercice public, ses cas visibles, rien de la solution ni du cas caché', async () => {
		const lu = await appeler(lireRoute, anon, { id: publicId });
		expect(lu.status).toBe(200);
		const { exercice: ex } = lu.corps as { exercice: Record<string, unknown> };
		expect(ex.title).toBe('zz-public');
		expect(ex.starter).toEqual(DEPART);
		expect(ex.solution).toBeUndefined();
		expect(ex.author_id).toBeUndefined();
		expect(ex.configuration).toEqual({
			mode: 'solution',
			casVisibles: [{ valeurs: { n: 4 } }],
			casCaches: 1,
			exigences: {
				boucle: false,
				condition: false,
				fonction: false,
				blocsMax: null,
				blocsInterdits: []
			}
		});
		expect(lu.texte).not.toContain(String(N_CACHE));
		expect(lu.texte).not.toContain('MULTIPLY');
	});

	it('l’auteur lit sa solution et sa configuration complète', async () => {
		const lu = await appeler(lireRoute, prof, { id: priveId });
		expect(lu.status).toBe(200);
		const { exercice: ex } = lu.corps as { exercice: Record<string, unknown> };
		expect(ex.solution).toBeDefined();
		expect(lu.texte).toContain(String(N_CACHE));
	});

	// --- 3. « Vérifier » sans compte ------------------------------------------

	it('« Vérifier » sans compte : programme juste → réussi', async () => {
		const verifie = await appeler(verifierRoute, anon, {
			id: publicId,
			corps: { programme: programme(2) }
		});
		expect(verifie.status).toBe(200);
		expect((verifie.corps as { verdict: { reussi: boolean } }).verdict.reussi).toBe(true);
	});

	it('« Vérifier » : programme faux → pas encore, et le cas caché ne trahit rien', async () => {
		const verifie = await appeler(verifierRoute, anon, {
			id: publicId,
			corps: { programme: programme(3) }
		});
		expect(verifie.status).toBe(200);
		const { verdict } = verifie.corps as {
			verdict: { reussi: boolean; cas: Record<string, unknown>[] };
		};
		expect(verdict.reussi).toBe(false);
		expect(verdict.cas[1]).toEqual({ reussi: false, cache: true });
		expect(verifie.texte).not.toContain(String(N_CACHE));
		expect(verifie.texte).not.toContain(AFFICHE_CACHE);
		expect(verifie.texte).not.toContain(String(3 * N_CACHE));
	});

	it('« Vérifier » : corps sans programme → 400 ; bloc inconnu → verdict « programme »', async () => {
		expect((await appeler(verifierRoute, anon, { id: publicId, corps: {} })).status).toBe(400);
		const inconnu = await appeler(verifierRoute, anon, {
			id: publicId,
			corps: { programme: { blocks: { languageVersion: 0, blocks: [bloc('js_eval')] } } }
		});
		expect(inconnu.status).toBe(200);
		expect((inconnu.corps as { verdict: { etape: string } }).verdict.etape).toBe('programme');
	});

	it('« Vérifier » : envoi trop gros → 413 ; JSON très imbriqué → 400, pas 500', async () => {
		const gros = { programme: { blocks: { x: 'y'.repeat(300_000) } } };
		expect((await appeler(verifierRoute, anon, { id: publicId, corps: gros })).status).toBe(413);
		const profond = '{"programme":' + '{"a":'.repeat(20_000) + '1' + '}'.repeat(20_001);
		expect((await appeler(verifierRoute, anon, { id: publicId, brut: profond })).status).toBe(400);
	});

	it('« Vérifier » : une console énorme ne fait pas une réponse énorme', async () => {
		// « mettre n à (texte de 5 000 caractères) », puis l'afficher 1 000 fois
		const long = bloc('text', { fields: { TEXT: 'x'.repeat(5_000) } });
		const programmeLourd = {
			blocks: {
				languageVersion: 0,
				blocks: [
					bloc('variables_set', {
						fields: { VAR: { id: 'vn' } },
						inputs: { VALUE: { block: long } },
						next: {
							block: bloc('controls_repeat_ext', {
								inputs: {
									TIMES: { block: bloc('math_number', { fields: { NUM: 1_000 } }) },
									DO: {
										block: bloc('text_print', {
											inputs: {
												TEXT: { block: bloc('variables_get', { fields: { VAR: { id: 'vn' } } }) }
											}
										})
									}
								}
							})
						}
					})
				]
			},
			variables: [{ name: 'n', id: 'vn' }]
		};
		const verifie = await appeler(verifierRoute, anon, {
			id: publicId,
			corps: { programme: programmeLourd }
		});
		expect(verifie.status).toBe(200);
		expect(verifie.texte.length).toBeLessThan(50_000);
	});

	// --- 4. écriture -------------------------------------------------------------

	it('création refusée si la solution ne réussit pas ses propres cas', async () => {
		const corps = exercice('zz-faux', true);
		corps.configuration = {
			...corps.configuration,
			mode: 'affichages',
			cas: [{ valeurs: { n: 4 }, cache: false, affichages: ['9'] } as never]
		};
		const cree = await appeler(creerRoute, prof, { corps });
		expect(cree.status).toBe(400);
		expect((cree.corps as { problemes: string[] }).problemes.length).toBeGreaterThan(0);
	});

	it('l’admin ne crée pas d’exercice (contenu pédagogique = prof) : 403', async () => {
		expect((await appeler(creerRoute, admin, { corps: exercice('zz-admin', true) })).status).toBe(
			403
		);
	});

	it('l’élève ne crée, ne modifie ni ne supprime : 403', async () => {
		expect((await appeler(creerRoute, eleve, { corps: exercice('zz-élève', true) })).status).toBe(
			403
		);
		expect(
			(await appeler(modifierRoute, eleve, { id: publicId, corps: exercice('zz', true) })).status
		).toBe(403);
		expect((await appeler(supprimerRoute, eleve, { id: publicId })).status).toBe(403);
	});

	it('le prof modifie puis supprime son exercice', async () => {
		const modifie = await appeler(modifierRoute, prof, {
			id: priveId,
			corps: exercice('zz-privé modifié', false)
		});
		expect(modifie.status).toBe(200);
		expect((modifie.corps as { exercice: { title: string } }).exercice.title).toBe(
			'zz-privé modifié'
		);
		expect((await appeler(supprimerRoute, prof, { id: priveId })).status).toBe(204);
		expect((await appeler(lireRoute, prof, { id: priveId })).status).toBe(404);
	});
});
