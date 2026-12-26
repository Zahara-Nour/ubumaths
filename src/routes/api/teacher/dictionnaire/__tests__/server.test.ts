/**
 * /api/teacher/dictionnaire (ADR 0022, comportements 2, 8 et refus 10 à 16 de
 * docs/wip/dictionnaire-en-base-spec.md) : le prof seul écrit, avec son propre
 * client, sans élévation (écart D43) ; un refus de cohérence rend ses messages
 * en français et n'écrit rien. La garde `requireRole` est la vraie : le client
 * factice rend le profil de l'appelant.
 */

import { beforeEach, describe, expect, it, vi } from 'vitest';
import type { RequestEvent } from '@sveltejs/kit';
import type { DictionaryEntryInput } from '#lib/dictionary/entry-schema.ts';

vi.mock('#lib/server/dictionary/load.ts', async (importOriginal) => ({
	...(await importOriginal<typeof import('#lib/server/dictionary/load.ts')>()),
	forgetDictionary: vi.fn()
}));

const { forgetDictionary } = await import('#lib/server/dictionary/load.ts');
const { POST } = await import('../+server');
const { PATCH } = await import('../[id]/+server');

const FRACTION_ID = '11111111-1111-4111-8111-111111111111';
const RENVOI_ID = '22222222-2222-4222-8222-222222222222';

function row(id: string, position: number, extra: Partial<DictionaryEntryInput>) {
	return {
		id,
		position,
		hidden: false,
		updated_at: '2026-10-10T00:00:00Z',
		term: 'fraction',
		sense: null,
		grade: '6',
		tags: ['nombres'],
		definitions: { items: [{ grade: '6', content: 'Un nombre.' }] },
		exemples: null,
		history: null,
		image: null,
		synonyms: [],
		forms: [],
		auto_link: true,
		derived_from: null,
		see_also: null,
		shared_with: [],
		...extra
	};
}

const ROWS = [
	row(FRACTION_ID, 0, {}),
	row(RENVOI_ID, 1, { term: 'fractionner', definitions: null, derived_from: 'fraction' })
];

/** Client Supabase factice : lit le profil et ROWS, garde la trace de chaque écriture. */
function fakeSupabase(role: string | null) {
	const writes: { op: string; payload: Record<string, unknown>; where?: unknown[] }[] = [];
	// Lecture du profil par `requireAuth` : select('*').eq('id', …).single()
	const profiles = {
		select: () => profiles,
		eq: () => profiles,
		single: () =>
			Promise.resolve(
				role
					? { data: { id: 'u1', role }, error: null }
					: { data: null, error: { code: 'PGRST116', message: 'aucune ligne' } }
			)
	};
	const client = {
		from: (table: string) => {
			if (table === 'profiles') return profiles;
			let payload: Record<string, unknown> = {};
			const builder = {
				select: () => builder,
				order: () => builder,
				// Le filtre d'une écriture : quelle ligne est visée
				eq: (...args: unknown[]) => {
					const last = writes.at(-1);
					if (last) last.where = args;
					return builder;
				},
				range: () => Promise.resolve({ data: ROWS, error: null }),
				insert: (p: Record<string, unknown>) => {
					payload = p;
					writes.push({ op: 'insert', payload: p });
					return builder;
				},
				update: (p: Record<string, unknown>) => {
					payload = p;
					writes.push({ op: 'update', payload: p });
					return builder;
				},
				single: () =>
					Promise.resolve({ data: { ...ROWS[0], ...payload, id: FRACTION_ID }, error: null })
			};
			return builder;
		}
	};
	return { client, writes };
}

type Who = 'visiteur' | 'élève' | 'prof' | 'admin' | 'prof élevé';

function event(who: Who, body: unknown, id?: string) {
	const role = {
		visiteur: null,
		élève: 'student',
		prof: 'teacher',
		admin: 'admin',
		'prof élevé': 'teacher'
	}[who];
	const own = fakeSupabase(role);
	const elevated = fakeSupabase('admin');
	const user = who === 'visiteur' ? null : { id: 'u1' };
	const locals = {
		supabase: own.client,
		safeGetSession: async () => ({ user, session: null }),
		user,
		profile: role ? { role } : null,
		adminElevation: who === 'prof élevé' ? { active: true, adminUserId: 'a1', expiresAt: 0 } : null,
		adminSupabase: who === 'prof élevé' ? elevated.client : undefined
	};
	const e = {
		locals,
		params: { id },
		request: new Request('http://localhost/api/teacher/dictionnaire', {
			method: id ? 'PATCH' : 'POST',
			body: JSON.stringify(body)
		})
	} as unknown as RequestEvent;
	return {
		e,
		writes: () => [...own.writes, ...elevated.writes],
		ownWrites: own.writes,
		elevatedWrites: elevated.writes
	};
}

const NEW_ENTRY: DictionaryEntryInput = {
	term: 'numérateur',
	sense: null,
	grade: '6',
	tags: ['nombres'],
	definitions: { items: [{ grade: '6', content: 'Le nombre du haut.' }] },
	exemples: null,
	history: null,
	image: null,
	synonyms: [],
	forms: [],
	auto_link: true,
	derived_from: null,
	see_also: null,
	shared_with: []
};

async function status(promise: Response | Promise<Response>): Promise<number> {
	try {
		return (await promise).status;
	} catch (thrown) {
		return (thrown as { status: number }).status;
	}
}

beforeEach(() => {
	vi.mocked(forgetDictionary).mockClear();
});

describe('POST /api/teacher/dictionnaire', () => {
	it.each<[Who, number]>([
		['visiteur', 401],
		['élève', 403],
		['admin', 403]
	])('2. refuse %s (%i) et n’écrit rien', async (who, expected) => {
		const { e, writes } = event(who, NEW_ENTRY);
		expect(await status(POST(e as Parameters<typeof POST>[0]))).toBe(expected);
		expect(writes()).toEqual([]);
		expect(forgetDictionary).not.toHaveBeenCalled();
	});

	it('8. ajoute une entrée à la fin du dictionnaire', async () => {
		const { e, writes } = event('prof', NEW_ENTRY);
		const response = await POST(e as Parameters<typeof POST>[0]);
		expect(response.status).toBe(201);
		expect(writes()).toEqual([
			{ op: 'insert', payload: expect.objectContaining({ term: 'numérateur', position: 2 }) }
		]);
		// Le site relit la base : la nouvelle entrée n'attend pas la fin de la mémoire du serveur
		expect(forgetDictionary).toHaveBeenCalledTimes(1);
	});

	it('10. refuse une première définition hors du niveau du mot, avec le message, sans rien écrire', async () => {
		const { e, writes } = event('prof', {
			...NEW_ENTRY,
			definitions: { items: [{ grade: '5', content: 'Le nombre du haut.' }] }
		});
		const response = await POST(e as Parameters<typeof POST>[0]);
		expect(response.status).toBe(400);
		const body = await response.json();
		expect(body.problems).toEqual([
			'« numérateur » : la première définition doit être au niveau du mot (6e), pas en 5e.'
		]);
		expect(writes()).toEqual([]);
		expect(forgetDictionary).not.toHaveBeenCalled();
	});

	it('15. refuse un nom déjà pris (accents et majuscules ignorés)', async () => {
		const { e, writes } = event('prof', { ...NEW_ENTRY, term: 'Fraction' });
		const response = await POST(e as Parameters<typeof POST>[0]);
		expect(response.status).toBe(400);
		expect((await response.json()).message).toContain('existe déjà');
		expect(writes()).toEqual([]);
		expect(forgetDictionary).not.toHaveBeenCalled();
	});

	it('refuse une saisie invalide (Zod) : image externe', async () => {
		const { e, writes } = event('prof', { ...NEW_ENTRY, image: '//pisteur.example/x.png' });
		expect(await status(POST(e as Parameters<typeof POST>[0]))).toBe(400);
		expect(writes()).toEqual([]);
		expect(forgetDictionary).not.toHaveBeenCalled();
	});
});

describe('PATCH /api/teacher/dictionnaire/[id]', () => {
	it('16. refuse de masquer un mot visé par un renvoi visible', async () => {
		const { e, writes } = event('prof', { hidden: true }, FRACTION_ID);
		const response = await PATCH(e as Parameters<typeof PATCH>[0]);
		expect(response.status).toBe(400);
		expect((await response.json()).problems).toEqual([
			"Le renvoi « fractionner » vise « fraction », qui est masqué : masquer ou modifier d'abord le renvoi."
		]);
		expect(writes()).toEqual([]);
		expect(forgetDictionary).not.toHaveBeenCalled();
	});

	it('8. masque un renvoi, avec le client du prof (jamais celui de l’élévation)', async () => {
		const { e, ownWrites, elevatedWrites } = event('prof élevé', { hidden: true }, RENVOI_ID);
		const response = await PATCH(e as Parameters<typeof PATCH>[0]);
		expect(response.status).toBe(200);
		expect(ownWrites).toEqual([
			{ op: 'update', payload: { hidden: true }, where: ['id', RENVOI_ID] }
		]);
		expect(elevatedWrites).toEqual([]);
		expect(forgetDictionary).toHaveBeenCalledTimes(1);
	});

	it('refuse un corps vide et un identifiant invalide', async () => {
		expect(
			await status(PATCH(event('prof', {}, FRACTION_ID).e as Parameters<typeof PATCH>[0]))
		).toBe(400);
		expect(
			await status(
				PATCH(event('prof', { hidden: true }, 'pas-un-uuid').e as Parameters<typeof PATCH>[0])
			)
		).toBe(400);
	});

	it('2. refuse l’admin', async () => {
		const { e, writes } = event('admin', { hidden: true }, RENVOI_ID);
		expect(await status(PATCH(e as Parameters<typeof PATCH>[0]))).toBe(403);
		expect(writes()).toEqual([]);
		expect(forgetDictionary).not.toHaveBeenCalled();
	});
});
