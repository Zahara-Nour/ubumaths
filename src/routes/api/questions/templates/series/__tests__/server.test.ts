/**
 * GET /api/questions/templates/series?ids=… — les modèles publiés d'une série
 * ===========================================================================
 *
 * La page de test ouverte par un lien ne lit plus TOUS les modèles publiés
 * (15 Mo) : seulement ceux de sa série. Même règles que la liste complète : un
 * client anonyme (réponse gardée par Vercel, servie à tous), publiés seulement,
 * un échec jamais mis en cache.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { isHttpError } from '@sveltejs/kit';

const ID_1 = '11111111-1111-4111-8111-111111111111';
const ID_2 = '22222222-2222-4222-8222-222222222222';

let lignes: unknown[] = [];
let enEchec = false;
const filtres: Array<[string, unknown]> = [];

const query = {
	select: (colonnes: string) => (filtres.push(['select', colonnes]), query),
	eq: (colonne: string, valeur: unknown) => (filtres.push([`eq:${colonne}`, valeur]), query),
	in: async (colonne: string, valeurs: unknown) => {
		filtres.push([`in:${colonne}`, valeurs]);
		return enEchec
			? { data: null, error: { message: 'base indisponible' } }
			: { data: lignes, error: null };
	}
};
const anonFrom = vi.fn((_table: string) => query);

vi.mock('#lib/server/anonymous-supabase.ts', () => ({
	createAnonymousSupabase: () => ({ from: anonFrom })
}));

const { GET } = await import('../+server.ts');

/** Appelle la route avec la chaîne de requête donnée */
async function appel(recherche: string) {
	const headers: Record<string, string> = {};
	const response = await GET({
		url: new URL(`http://localhost/api/questions/templates/series${recherche}`),
		setHeaders: (h: Record<string, string>) => Object.assign(headers, h)
	} as never);
	return { response, headers };
}

/** Statut de l'erreur HTTP levée par la route */
async function statutDeRefus(recherche: string): Promise<number | null> {
	try {
		await appel(recherche);
		return null;
	} catch (e) {
		return isHttpError(e) ? e.status : -1;
	}
}

beforeEach(() => {
	lignes = [];
	enEchec = false;
	filtres.length = 0;
	anonFrom.mockClear();
});

describe('GET /api/questions/templates/series', () => {
	it('rend les modèles PUBLIÉS des identifiants demandés, par un client anonyme', async () => {
		lignes = [{ id: ID_1 }, { id: ID_2 }];
		const { response } = await appel(`?ids=${ID_1},${ID_2}`);

		expect(await response.json()).toEqual({ templates: [{ id: ID_1 }, { id: ID_2 }] });
		expect(anonFrom).toHaveBeenCalledWith('question_templates');
		expect(filtres).toContainEqual(['eq:status', 'published']);
		expect(filtres).toContainEqual(['in:id', [ID_1, ID_2]]);
	});

	it('ne lit pas les cas de test (test_specs), comme la liste complète', async () => {
		await appel(`?ids=${ID_1}`);
		const colonnes = filtres.find(([nom]) => nom === 'select')?.[1];
		expect(colonnes).not.toContain('test_specs');
		expect(colonnes).toContain('variations');
	});

	it('un identifiant répété est lu une fois', async () => {
		await appel(`?ids=${ID_1},${ID_1}`);
		expect(filtres).toContainEqual(['in:id', [ID_1]]);
	});

	it('se garde chez Vercel comme la liste complète, et jamais dans le navigateur', async () => {
		const { headers } = await appel(`?ids=${ID_1}`);
		expect(headers['cache-control']).toBe('public, max-age=0');
		expect(headers['vercel-cdn-cache-control']).toBe(
			'max-age=300, stale-while-revalidate=300, stale-if-error=86400'
		);
	});

	it('refuse une liste absente, vide, ou un identifiant qui n’est pas un UUID (400)', async () => {
		expect(await statutDeRefus('')).toBe(400);
		expect(await statutDeRefus('?ids=')).toBe(400);
		expect(await statutDeRefus(`?ids=${ID_1},pas-un-uuid`)).toBe(400);
		expect(anonFrom).not.toHaveBeenCalled();
	});

	it('refuse plus de 50 modèles (une série en a 50 au plus)', async () => {
		const ids = Array.from(
			{ length: 51 },
			(_, i) => `00000000-0000-4000-8000-${String(i).padStart(12, '0')}`
		);
		expect(await statutDeRefus(`?ids=${ids.join(',')}`)).toBe(400);
		expect(await statutDeRefus(`?ids=${ids.slice(0, 50).join(',')}`)).toBeNull();
	});

	it('un échec de lecture répond 500, sans en-tête de cache', async () => {
		enEchec = true;
		const headers: Record<string, string> = {};
		let statut: number | null = null;
		try {
			await GET({
				url: new URL(`http://localhost/api/questions/templates/series?ids=${ID_1}`),
				setHeaders: (h: Record<string, string>) => Object.assign(headers, h)
			} as never);
		} catch (e) {
			statut = isHttpError(e) ? e.status : -1;
		}
		expect(statut).toBe(500);
		expect(headers).toEqual({});
	});
});
