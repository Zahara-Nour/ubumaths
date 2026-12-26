/**
 * Constructions : écriture réservée au prof, qui lit tout (décision de David du
 * 2026-10-24 ; mono-professeur, la propriété `author_id` ne compte plus). La RLS tient
 * la même règle (tests/integration/constructions-ecriture-reservee.test.ts) ; ici,
 * l'API et les pages répondent 403 à l'admin et à l'élève sans toucher à la table, et
 * 404 sur un brouillon qu'ils ne doivent pas voir.
 */
import { describe, it, expect } from 'vitest';
import { isHttpError } from '@sveltejs/kit';
import { GET as getList, POST } from '../+server';
import { GET, PUT, DELETE } from '../[id]/+server';
import { load as loadNew } from '../../../(protected)/constructions/new/+page.server';
import { load as loadEdit } from '../../../(protected)/constructions/[id]/edit/+page.server';
import { load as loadDetail } from '../../../(public)/constructions/[id]/+page.server';
import { load as loadList } from '../../../(public)/constructions/+page.server';

// ============================================================================
// TYPES
// ============================================================================

type Role = 'student' | 'teacher' | 'admin';

// ============================================================================
// CONSTANTES
// ============================================================================

const USER_ID = '11111111-1111-4111-8111-111111111111';
const CONSTRUCTION_ID = '22222222-2222-4222-8222-222222222222';
const READERS: Role[] = ['student', 'admin'];

// ============================================================================
// HELPERS
// ============================================================================

/**
 * Faux `locals` : session et profil du rôle donné ; toute requête sur `constructions`
 * est notée (table, appels de filtre, ligne insérée) et renvoie une construction sans
 * auteur, comme en prod. `writeRefused` : la liste rendue est vide, comme après un
 * refus RLS silencieux ; `isPublic` : la construction rendue est publiée ou non.
 */
function fakeLocals(role: Role | null, { writeRefused = false, isPublic = false } = {}) {
	const tablesTouched: string[] = [];
	const calls: string[] = [];
	const inserted: unknown[] = [];
	const row = {
		id: CONSTRUCTION_ID,
		title: 'zz',
		format: 'dsl',
		dsl_script: 'A = point(0, 0)',
		is_public: isPublic
	};
	// Requête awaitable (une promesse) qui renvoie elle-même à chaque maillon.
	const chain = Object.assign(Promise.resolve({ data: writeRefused ? [] : [row], error: null }), {
		single: async () => ({ data: row, error: null }),
		maybeSingle: async () => ({ data: row, error: null })
	});
	for (const method of ['select', 'update', 'delete', 'eq', 'or', 'order', 'range']) {
		Object.assign(chain, {
			[method]: (...args: unknown[]) => {
				calls.push(`${method}(${args.map((a) => JSON.stringify(a)).join(',')})`);
				return chain;
			}
		});
	}
	Object.assign(chain, {
		insert: (payload: unknown) => {
			inserted.push(payload);
			return chain;
		}
	});

	const rpcs: string[] = [];
	const supabase = {
		// Fonctions de lecture publique : brouillon → aucune ligne, comme en base.
		rpc: async (name: string, args?: { p_id?: string }) => {
			rpcs.push(name);
			if (name === 'get_public_constructions') return { data: [row], error: null };
			// La ligne n'est rendue que pour SON identifiant : un loader qui passerait un autre
			// `p_id` tomberait sur 404.
			const found = isPublic && args?.p_id === CONSTRUCTION_ID;
			return { data: found ? [row] : [], error: null };
		},
		from(table: string) {
			if (table === 'profiles') {
				return {
					select: () => ({
						eq: () => ({ single: async () => ({ data: { id: USER_ID, role }, error: null }) })
					})
				};
			}
			tablesTouched.push(table);
			return chain;
		}
	};
	// `role` null : visiteur sans compte (pages ouvertes à tous).
	const user = role ? { id: USER_ID } : null;
	const profile = role ? { id: USER_ID, role, status: 'approved' } : null;
	const locals = {
		safeGetSession: async () => ({ user, session: role ? {} : null }),
		supabase,
		user,
		profile
	};
	const parent = async () => ({ user, profile });
	return { locals, parent, tablesTouched, calls, inserted, rpcs };
}

function jsonRequest(body: unknown): Request {
	return new Request('http://localhost/api/constructions', {
		method: 'POST',
		headers: { 'content-type': 'application/json' },
		body: JSON.stringify(body)
	});
}

const NEW_CONSTRUCTION = {
	title: 'zz',
	format: 'dsl',
	dsl_script: 'A = point(0, 0)',
	is_public: true
};

async function statusOf(run: () => unknown): Promise<number> {
	try {
		const result = await run();
		return result instanceof Response ? result.status : 200;
	} catch (thrown) {
		if (isHttpError(thrown)) return thrown.status;
		throw thrown;
	}
}

// ============================================================================
// TESTS
// ============================================================================

describe('API constructions : seul le prof écrit', () => {
	it.each(READERS)('POST par %s → 403, table non touchée', async (role) => {
		const { locals, tablesTouched } = fakeLocals(role);
		const status = await statusOf(() =>
			POST({ locals, request: jsonRequest(NEW_CONSTRUCTION) } as never)
		);
		expect(status).toBe(403);
		expect(tablesTouched).toEqual([]);
	});

	it.each(READERS)('PUT par %s → 403, table non touchée', async (role) => {
		const { locals, tablesTouched } = fakeLocals(role);
		const status = await statusOf(() =>
			PUT({
				locals,
				params: { id: CONSTRUCTION_ID },
				request: jsonRequest({ is_public: true })
			} as never)
		);
		expect(status).toBe(403);
		expect(tablesTouched).toEqual([]);
	});

	it.each(READERS)('DELETE par %s → 403, table non touchée', async (role) => {
		const { locals, tablesTouched } = fakeLocals(role);
		const status = await statusOf(() =>
			DELETE({ locals, params: { id: CONSTRUCTION_ID } } as never)
		);
		expect(status).toBe(403);
		expect(tablesTouched).toEqual([]);
	});

	it('POST par le prof → 201, sans author_id', async () => {
		const { locals, inserted } = fakeLocals('teacher');
		const status = await statusOf(() =>
			POST({ locals, request: jsonRequest(NEW_CONSTRUCTION) } as never)
		);
		expect(status).toBe(201);
		expect(inserted).toHaveLength(1);
		expect(inserted[0]).not.toHaveProperty('author_id');
	});

	// L165 : un script vide (ou fait d'espaces) n'est pas une construction.
	it('POST par le prof avec un script vide → 400, rien inséré', async () => {
		const { locals, inserted } = fakeLocals('teacher');
		const status = await statusOf(() =>
			POST({
				locals,
				request: jsonRequest({ ...NEW_CONSTRUCTION, dsl_script: '  \n ' })
			} as never)
		);
		expect(status).toBe(400);
		expect(inserted).toHaveLength(0);
	});

	it('PUT par le prof avec un script vide → 400', async () => {
		const { locals } = fakeLocals('teacher');
		const status = await statusOf(() =>
			PUT({
				locals,
				params: { id: CONSTRUCTION_ID },
				request: jsonRequest({ dsl_script: '' })
			} as never)
		);
		expect(status).toBe(400);
	});

	it('PUT par le prof sur une construction sans auteur → 200', async () => {
		const { locals } = fakeLocals('teacher');
		const status = await statusOf(() =>
			PUT({
				locals,
				params: { id: CONSTRUCTION_ID },
				request: jsonRequest({ is_public: true })
			} as never)
		);
		expect(status).toBe(200);
	});

	it('PUT par le prof : niveau, groupe et rang enregistrés', async () => {
		const { locals, calls } = fakeLocals('teacher');
		const status = await statusOf(() =>
			PUT({
				locals,
				params: { id: CONSTRUCTION_ID },
				request: jsonRequest({ grade: '6', group_label: '  Médiatrice ', rank: 120 })
			} as never)
		);
		expect(status).toBe(200);
		expect(calls).toContain('update({"grade":"6","group_label":"Médiatrice","rank":120})');
	});

	it('PUT par le prof : groupe vidé → null, niveau retiré → null', async () => {
		const { locals, calls } = fakeLocals('teacher');
		const status = await statusOf(() =>
			PUT({
				locals,
				params: { id: CONSTRUCTION_ID },
				request: jsonRequest({ grade: null, group_label: '', rank: null })
			} as never)
		);
		expect(status).toBe(200);
		expect(calls).toContain('update({"grade":null,"group_label":null,"rank":null})');
	});

	it.each([
		['niveau inconnu', { grade: 'zz' }],
		['niveau de lycée hors bibliothèque', { grade: 'T_SPE' }],
		['rang négatif', { rank: -1 }],
		['rang décimal', { rank: 1.5 }],
		['groupe trop long', { group_label: 'x'.repeat(81) }]
	])('PUT par le prof, %s → 400, table non touchée', async (_cas, body) => {
		const { locals, tablesTouched } = fakeLocals('teacher');
		const status = await statusOf(() =>
			PUT({
				locals,
				params: { id: CONSTRUCTION_ID },
				request: jsonRequest({ title: 'zz', ...body })
			} as never)
		);
		expect(status).toBe(400);
		expect(tablesTouched).toEqual([]);
	});

	it('POST par le prof : niveau, groupe et rang enregistrés', async () => {
		const { locals, inserted } = fakeLocals('teacher');
		const status = await statusOf(() =>
			POST({
				locals,
				request: jsonRequest({
					...NEW_CONSTRUCTION,
					grade: '5',
					group_label: 'Bissectrice',
					rank: 7
				})
			} as never)
		);
		expect(status).toBe(201);
		expect(inserted[0]).toMatchObject({ grade: '5', group_label: 'Bissectrice', rank: 7 });
	});

	it('DELETE par le prof sur une construction sans auteur → 200', async () => {
		const { locals } = fakeLocals('teacher');
		const status = await statusOf(() =>
			DELETE({ locals, params: { id: CONSTRUCTION_ID } } as never)
		);
		expect(status).toBe(200);
	});

	it('DELETE refusé en silence par la base (zéro ligne) → 404', async () => {
		const { locals } = fakeLocals('teacher', { writeRefused: true });
		const status = await statusOf(() =>
			DELETE({ locals, params: { id: CONSTRUCTION_ID } } as never)
		);
		expect(status).toBe(404);
	});
});

describe('API constructions : lecture', () => {
	it.each(READERS)('GET d’un brouillon par %s → 404', async (role) => {
		const { locals } = fakeLocals(role, { isPublic: false });
		const status = await statusOf(() => GET({ locals, params: { id: CONSTRUCTION_ID } } as never));
		expect(status).toBe(404);
	});

	it('GET d’un brouillon par le prof → 200, sans author_id demandé', async () => {
		const { locals, calls } = fakeLocals('teacher', { isPublic: false });
		const status = await statusOf(() => GET({ locals, params: { id: CONSTRUCTION_ID } } as never));
		expect(status).toBe(200);
		expect(calls.join(' ')).not.toMatch(/author_id|\*/);
	});

	it.each(READERS)('liste par %s : publiées seulement', async (role) => {
		const { locals, calls } = fakeLocals(role);
		await getList({ locals, url: new URL('http://localhost/api/constructions') } as never);
		expect(calls).toContain('eq("is_public",true)');
		expect(calls.join(' ')).not.toMatch(/author_id/);
	});

	it('liste par le prof : tout, brouillons compris', async () => {
		const { locals, calls } = fakeLocals('teacher');
		await getList({ locals, url: new URL('http://localhost/api/constructions') } as never);
		expect(calls.join(' ')).not.toMatch(/is_public",true|author_id/);
	});
});

describe('pages constructions', () => {
	it.each(READERS)('/constructions/new par %s → 403', async (role) => {
		const { locals } = fakeLocals(role);
		expect(await statusOf(() => loadNew({ locals } as never))).toBe(403);
	});

	it('/constructions/new par le prof → ouverte', async () => {
		const { locals } = fakeLocals('teacher');
		expect(await statusOf(() => loadNew({ locals } as never))).toBe(200);
	});

	it.each(READERS)('/constructions/[id]/edit par %s → 403, table non touchée', async (role) => {
		const { locals, tablesTouched } = fakeLocals(role);
		const status = await statusOf(() =>
			loadEdit({ locals, params: { id: CONSTRUCTION_ID } } as never)
		);
		expect(status).toBe(403);
		expect(tablesTouched).toEqual([]);
	});

	it('/constructions/[id]/edit par le prof, construction sans auteur → ouverte', async () => {
		const { locals } = fakeLocals('teacher');
		const status = await statusOf(() =>
			loadEdit({ locals, params: { id: CONSTRUCTION_ID } } as never)
		);
		expect(status).toBe(200);
	});

	// Pages ouvertes à tous (chantier constructions-publiques) : qui n'est pas le
	// prof, visiteur compris, lit par les fonctions publiques, jamais la table.
	const LECTEURS: (Role | null)[] = [...READERS, null];
	const nom = (role: Role | null) => role ?? 'visiteur';

	it.each(LECTEURS.map((r) => [nom(r), r]))(
		'/constructions/[id] d’un brouillon par %s → 404, table non touchée',
		async (_nom, role) => {
			const { locals, tablesTouched } = fakeLocals(role, { isPublic: false });
			const status = await statusOf(() =>
				loadDetail({ locals, params: { id: CONSTRUCTION_ID } } as never)
			);
			expect(status).toBe(404);
			expect(tablesTouched).toEqual([]);
		}
	);

	it.each(LECTEURS.map((r) => [nom(r), r]))(
		'/constructions/[id] d’une publiée par %s → lue par get_public_construction',
		async (_nom, role) => {
			const { locals, tablesTouched, rpcs } = fakeLocals(role, { isPublic: true });
			const data = (await loadDetail({
				locals,
				params: { id: CONSTRUCTION_ID }
			} as never)) as { canAuthor: boolean };
			expect(data.canAuthor).toBe(false);
			expect(rpcs).toEqual(['get_public_construction']);
			expect(tablesTouched).toEqual([]);
		}
	);

	it('/constructions/[id] d’un identifiant mal formé → 404', async () => {
		const { locals, rpcs } = fakeLocals(null);
		const status = await statusOf(() => loadDetail({ locals, params: { id: 'abc' } } as never));
		expect(status).toBe(404);
		expect(rpcs).toEqual([]);
	});

	it('/constructions/[id] par le prof : brouillon ouvert et modifiable', async () => {
		const { locals } = fakeLocals('teacher', { isPublic: false });
		const data = (await loadDetail({
			locals,
			params: { id: CONSTRUCTION_ID }
		} as never)) as { canAuthor: boolean };
		expect(data.canAuthor).toBe(true);
	});

	it('/constructions/[id] par un prof non approuvé : lecteur comme un autre', async () => {
		const { locals, tablesTouched } = fakeLocals('teacher', { isPublic: false });
		Object.assign(locals.profile ?? {}, { status: 'pending' });
		const status = await statusOf(() =>
			loadDetail({ locals, params: { id: CONSTRUCTION_ID } } as never)
		);
		expect(status).toBe(404);
		expect(tablesTouched).toEqual([]);
	});

	it.each(LECTEURS.map((r) => [nom(r), r]))(
		'/constructions par %s : publiées seulement, par get_public_constructions',
		async (_nom, role) => {
			const { locals, tablesTouched, rpcs } = fakeLocals(role);
			const data = (await loadList({ locals } as never)) as {
				canAuthor: boolean;
				constructions: { is_public: boolean | null }[];
			};
			expect(rpcs).toEqual(['get_public_constructions']);
			expect(tablesTouched).toEqual([]);
			expect(data.canAuthor).toBe(false);
			expect(data.constructions.every((c) => c.is_public === true)).toBe(true);
		}
	);

	it('/constructions par le prof : tout, brouillons compris', async () => {
		const { locals, calls, rpcs } = fakeLocals('teacher');
		await loadList({ locals } as never);
		expect(rpcs).toEqual([]);
		expect(calls.join(' ')).not.toMatch(/is_public",true|author_id/);
	});
});

describe('API constructions : le format DSL seul (M38)', () => {
	it('POST au format json → 400, table non touchée', async () => {
		const { locals, tablesTouched } = fakeLocals('teacher');
		const status = await statusOf(() =>
			POST({
				locals,
				request: jsonRequest({ title: 'zz', format: 'json', script: { steps: [] } })
			} as never)
		);
		expect(status).toBe(400);
		expect(tablesTouched).toEqual([]);
	});

	it('POST sans script DSL → 400', async () => {
		const { locals } = fakeLocals('teacher');
		const status = await statusOf(() =>
			POST({ locals, request: jsonRequest({ title: 'zz' }) } as never)
		);
		expect(status).toBe(400);
	});

	it('POST du prof : format dsl, ancien script vide', async () => {
		const { locals, inserted } = fakeLocals('teacher');
		const status = await statusOf(() =>
			POST({ locals, request: jsonRequest(NEW_CONSTRUCTION) } as never)
		);
		expect(status).toBe(201);
		expect(inserted).toEqual([
			expect.objectContaining({ format: 'dsl', script: {}, dsl_script: 'A = point(0, 0)' })
		]);
	});

	it('PUT du prof : un ancien script JSON envoyé n’est pas écrit', async () => {
		const { locals, calls } = fakeLocals('teacher');
		await statusOf(() =>
			PUT({
				locals,
				params: { id: CONSTRUCTION_ID },
				request: jsonRequest({ title: 'zz', script: { steps: [] } })
			} as never)
		);
		const update = calls.find((c) => c.startsWith('update('));
		expect(update).toBe('update({"title":"zz"})');
	});
});
