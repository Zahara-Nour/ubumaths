/**
 * « Tout publier » : une écriture qui rend moins de lignes que demandé.
 *
 * Un refus de la RLS à l'écriture rend zéro ligne, sans erreur ; une ligne publiée
 * entre-temps (autre onglet) aussi. Le premier cas se signale, pas le second.
 * Le reste est prouvé par `tests/integration/chapitre-publier-en-lot.test.ts`.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';

const setContentPublication = vi.fn();
vi.mock('../chapters-publication.ts', async (importOriginal) => ({
	...(await importOriginal<typeof import('../chapters-publication.ts')>()),
	setContentPublication
}));

const { publishChapterContents } = await import('../chapters-publication-bulk');

beforeEach(() => {
	vi.spyOn(console, 'error').mockImplementation(() => {});
	setContentPublication.mockReset().mockResolvedValue({ data: {}, error: null });
});

const ID = '11111111-1111-4111-8111-111111111111';
const CHAPITRE = '99999999-9999-4999-8999-999999999999';

/** Un client qui rend ces réponses, dans l'ordre des requêtes. */
function client(reponses: { data: unknown; error: { message: string } | null }[]) {
	const filtres: unknown[][] = [];
	const from = () => {
		const reponse = reponses.shift();
		const requete: Record<string, unknown> = {
			then: (ok: (r: unknown) => unknown) => Promise.resolve(reponse).then(ok)
		};
		for (const methode of ['select', 'update', 'eq', 'in', 'is']) {
			requete[methode] = (...args: unknown[]) => {
				filtres.push([methode, ...args]);
				return requete;
			};
		}
		return requete;
	};
	return { supabase: { from } as never, filtres };
}

const PREPARE = { data: [{ id: ID, hidden: false, published_at: null }], error: null };
const ENTREE = {
	chapterId: CHAPITRE,
	teacherId: 'prof',
	items: [{ contentType: 'checklist' as const, itemId: ID }]
};

describe('publishChapterContents — zéro ligne écrite', () => {
	it('refus silencieux de la RLS : refusé, jamais compté comme publié', async () => {
		const { supabase, filtres } = client([
			PREPARE,
			{ data: [], error: null },
			{ data: [{ id: ID, published_at: null }], error: null }
		]);
		const r = await publishChapterContents(ENTREE, supabase);
		expect(r.publishedCount).toBe(0);
		expect(r.refused.map((x) => x.itemId)).toEqual([ID]);
		expect(filtres).toContainEqual(['is', 'published_at', null]);
	});

	it('publié entre-temps : ni compté, ni refusé', async () => {
		const { supabase } = client([
			PREPARE,
			{ data: [], error: null },
			{ data: [{ id: ID, published_at: '2026-10-02T05:36:02Z' }], error: null }
		]);
		expect(await publishChapterContents(ENTREE, supabase)).toEqual({
			publishedCount: 0,
			refused: []
		});
	});
});

describe('publishChapterContents — un par un', () => {
	const AUTRE = '22222222-2222-4222-8222-222222222222';

	it('écriture groupée refusée : reprise un par un, seul le fautif est refusé', async () => {
		const { supabase } = client([
			{
				data: [ID, AUTRE].map((id) => ({ id, hidden: false, published_at: null })),
				error: null
			},
			{ data: null, error: { message: 'secret postgres' } }
		]);
		setContentPublication.mockResolvedValueOnce({
			data: null,
			error: new Error('secret postgres')
		});
		const r = await publishChapterContents(
			{ ...ENTREE, items: [ID, AUTRE].map((itemId) => ({ contentType: 'series', itemId })) },
			supabase
		);
		expect(r.publishedCount).toBe(1);
		expect(r.refused.map((x) => x.itemId)).toEqual([ID]);
		expect(r.refused[0].message).not.toContain('secret postgres');
	});

	// `setContentPublication` distribue, ouvre, et refuse un sujet d'évaluation pas encore passée.
	it.each(['worksheet', 'exercise', 'blockly'] as const)(
		'%s : toujours par la publication unitaire, jamais par l’écriture groupée',
		async (contentType) => {
			const { supabase, filtres } = client([PREPARE]);
			await publishChapterContents({ ...ENTREE, items: [{ contentType, itemId: ID }] }, supabase);
			expect(setContentPublication).toHaveBeenCalledTimes(1);
			expect(filtres.some(([methode]) => methode === 'update')).toBe(false);
		}
	);

	it('fiche masquée : refusée sans être distribuée', async () => {
		const { supabase } = client([
			{ data: [{ id: ID, hidden: true, published_at: null }], error: null }
		]);
		const r = await publishChapterContents(
			{ ...ENTREE, items: [{ contentType: 'worksheet', itemId: ID }] },
			supabase
		);
		expect(r.refused).toHaveLength(1);
		expect(setContentPublication).not.toHaveBeenCalled();
	});
});
