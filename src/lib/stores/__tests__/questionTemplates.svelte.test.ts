/**
 * Cache des modèles publiés, côté navigateur
 * ==========================================
 *
 * Les pages Automaths (catalogue, panier, test) ne reçoivent plus les modèles
 * de leur serveur : elles lisent ce cache, rempli UNE fois par onglet.
 */
import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import { questionTemplatesCache } from '../questionTemplates.svelte';

const API = '/api/questions/templates/all';

const NODES = [{ id: 'b1', kind: 'branch', name: 'Nombres', parent_id: null, position: 0 }];
const POINTS = [
	{
		id: 'p1',
		name: 'Utiliser la double distributivité',
		grade: '3',
		rubrique: 'Nombres > Calcul littéral',
		display_order: 1,
		node_id: 'n1'
	},
	{
		id: 'p2',
		name: 'Réduire une expression',
		grade: '3',
		rubrique: 'Nombres > Calcul littéral',
		display_order: 2,
		node_id: 'n1'
	}
];
const TEMPLATE_POINTS = { m1: ['p1', 'p2'], m2: ['inconnu'] };

function reponse(templates: Array<{ id: string }>, ok = true) {
	return {
		ok,
		json: async () => ({ templates, nodes: NODES, points: POINTS, templatePoints: TEMPLATE_POINTS })
	} as Response;
}

describe('questionTemplatesCache', () => {
	let fetchMock: ReturnType<typeof vi.fn>;

	beforeEach(() => {
		questionTemplatesCache.clear();
		fetchMock = vi.fn(async () => reponse([{ id: 'm1' }, { id: 'm2' }]));
		vi.stubGlobal('fetch', fetchMock);
	});

	afterEach(() => {
		vi.unstubAllGlobals();
	});

	it('charge la liste une fois, puis la garde', async () => {
		await questionTemplatesCache.fetchTemplates();
		await questionTemplatesCache.fetchTemplates();

		expect(fetchMock).toHaveBeenCalledTimes(1);
		expect(fetchMock).toHaveBeenCalledWith(API);
		expect(questionTemplatesCache.templates.map((t) => t.id)).toEqual(['m1', 'm2']);
		expect(questionTemplatesCache.isLoaded).toBe(true);
	});

	it('garde l’arbre des notions reçu avec les modèles ; clear() l’oublie', async () => {
		await questionTemplatesCache.fetchTemplates();
		expect(questionTemplatesCache.nodes).toEqual(NODES);

		questionTemplatesCache.clear();
		expect(questionTemplatesCache.nodes).toEqual([]);
	});

	it('garde le programme reçu avec les modèles ; clear() l’oublie', async () => {
		await questionTemplatesCache.fetchTemplates();
		expect(questionTemplatesCache.points).toEqual(POINTS);
		expect(questionTemplatesCache.templatePoints).toEqual(TEMPLATE_POINTS);

		questionTemplatesCache.clear();
		expect(questionTemplatesCache.points).toEqual([]);
		expect(questionTemplatesCache.templatePoints).toEqual({});
	});

	it('intitulés des points de chaque modèle (recherche), tirés du programme ; point inconnu ignoré', async () => {
		await questionTemplatesCache.fetchTemplates();

		expect(questionTemplatesCache.pointNames).toEqual({
			m1: ['Utiliser la double distributivité', 'Réduire une expression']
		});
		questionTemplatesCache.clear();
		expect(questionTemplatesCache.pointNames).toEqual({});
	});

	it('réponse d’avant le déploiement (intitulés, sans programme) : intitulés gardés, programme vide', async () => {
		const pointNames = { m1: ['Utiliser la double distributivité'] };
		fetchMock.mockImplementationOnce(
			async () =>
				({
					ok: true,
					json: async () => ({ templates: [{ id: 'm1' }], nodes: NODES, pointNames })
				}) as Response
		);

		await questionTemplatesCache.fetchTemplates();

		expect(fetchMock).toHaveBeenCalledTimes(1);
		expect(questionTemplatesCache.pointNames).toEqual(pointNames);
		expect(questionTemplatesCache.points).toEqual([]);
	});

	it('réponse sans programme ni intitulés : aucun, sans relecture', async () => {
		fetchMock.mockImplementationOnce(
			async () =>
				({ ok: true, json: async () => ({ templates: [{ id: 'm1' }], nodes: NODES }) }) as Response
		);

		await questionTemplatesCache.fetchTemplates();

		expect(fetchMock).toHaveBeenCalledTimes(1);
		expect(questionTemplatesCache.pointNames).toEqual({});
		expect(questionTemplatesCache.points).toEqual([]);
	});

	it('réponse sans arbre (cache de Vercel d’avant le déploiement) : relue une fois en contournant le cache', async () => {
		fetchMock
			.mockImplementationOnce(
				async () => ({ ok: true, json: async () => ({ templates: [{ id: 'm1' }] }) }) as Response
			)
			.mockImplementationOnce(async () => reponse([{ id: 'm1' }]));

		await questionTemplatesCache.fetchTemplates();

		expect(fetchMock).toHaveBeenCalledTimes(2);
		expect(fetchMock.mock.calls[1][0]).toMatch(/^\/api\/questions\/templates\/all\?frais=\d+$/);
		expect(questionTemplatesCache.nodes).toEqual(NODES);
	});

	it('deux pages qui demandent en même temps partagent la même lecture, et attendent ses données', async () => {
		const premiere = questionTemplatesCache.fetchTemplates();
		const seconde = questionTemplatesCache.fetchTemplates();
		await seconde;

		// La seconde ne rend la main qu'avec les données (pas un retour à vide)
		expect(questionTemplatesCache.templates).toHaveLength(2);
		await premiere;
		expect(fetchMock).toHaveBeenCalledTimes(1);
	});

	it('après invalidate(), relit la liste en contournant le cache de Vercel', async () => {
		await questionTemplatesCache.fetchTemplates();
		questionTemplatesCache.invalidate();
		fetchMock.mockResolvedValueOnce(reponse([{ id: 'm3' }]));

		await questionTemplatesCache.fetchTemplates();

		expect(fetchMock).toHaveBeenCalledTimes(2);
		const url = String(fetchMock.mock.calls[1][0]);
		expect(url.startsWith(`${API}?`), 'adresse distincte pour ne pas lire la copie de Vercel').toBe(
			true
		);
		expect(questionTemplatesCache.templates.map((t) => t.id)).toEqual(['m3']);

		// Relue : la suivante reprend l'adresse commune
		await questionTemplatesCache.fetchTemplates();
		expect(fetchMock).toHaveBeenCalledTimes(2);
	});

	it('invalidate() pendant une lecture : la liste reçue ne la fait pas oublier', async () => {
		let terminer: (r: Response) => void = () => {};
		fetchMock.mockImplementationOnce(() => new Promise<Response>((r) => (terminer = r)));

		const enVol = questionTemplatesCache.fetchTemplates();
		questionTemplatesCache.invalidate(); // un modèle enregistré pendant la lecture
		terminer(reponse([{ id: 'ancien' }]));
		await enVol;

		fetchMock.mockResolvedValueOnce(reponse([{ id: 'nouveau' }]));
		await questionTemplatesCache.fetchTemplates();

		expect(fetchMock).toHaveBeenCalledTimes(2);
		expect(String(fetchMock.mock.calls[1][0]).startsWith(`${API}?`)).toBe(true);
		expect(questionTemplatesCache.templates.map((t) => t.id)).toEqual(['nouveau']);
	});

	it('échec de lecture : erreur exposée, liste non marquée comme chargée', async () => {
		fetchMock.mockResolvedValueOnce(reponse([], false));
		vi.spyOn(console, 'error').mockImplementation(() => {});

		await questionTemplatesCache.fetchTemplates();

		expect(questionTemplatesCache.error).not.toBeNull();
		expect(questionTemplatesCache.isLoaded).toBe(false);
	});

	it('le type de la liste refuse de lire les cas de test, sous leurs deux noms', async () => {
		await questionTemplatesCache.fetchTemplates();
		const modele = questionTemplatesCache.templates[0];
		expect(modele).toBeDefined();

		// La vraie protection est côté API (colonnes listées) ; le type empêche
		// seulement un lecteur du cache de compter sur ces champs.
		// @ts-expect-error — nom de l'éditeur, absent de `CatalogueTemplate`
		void modele?.testSpecs;
		// @ts-expect-error — nom de la colonne (lignes brutes), absent aussi
		void modele?.test_specs;
	});
	describe('fetchSeriesTemplates : les modèles d’une série seulement', () => {
		const A = '11111111-1111-4111-8111-111111111111';
		const B = '22222222-2222-4222-8222-222222222222';

		function reponseSerie(templates: Array<{ id: string }>, ok = true) {
			return { ok, json: async () => ({ templates }) } as Response;
		}

		it('liste complète pas encore lue : lit seulement ces modèles, ids triés sans doublon', async () => {
			fetchMock.mockResolvedValueOnce(reponseSerie([{ id: A }, { id: B }]));

			const modeles = await questionTemplatesCache.fetchSeriesTemplates([B, A, B]);

			expect(fetchMock).toHaveBeenCalledTimes(1);
			expect(fetchMock).toHaveBeenCalledWith(`/api/questions/templates/series?ids=${A},${B}`);
			expect(modeles.map((t) => t.id)).toEqual([A, B]);
			// La liste complète n'est pas pour autant marquée lue (catalogue intact)
			expect(questionTemplatesCache.isLoaded).toBe(false);
			expect(questionTemplatesCache.templates).toEqual([]);
		});

		it('convertit les lignes de la base comme la liste complète (consigne d’exercice)', async () => {
			fetchMock.mockResolvedValueOnce(
				reponseSerie([{ id: A, exercise_instruction: 'Calculer.' } as { id: string }])
			);
			const [modele] = await questionTemplatesCache.fetchSeriesTemplates([A]);
			expect(modele?.exerciseInstruction).toBe('Calculer.');
		});

		it('liste complète déjà lue (venue du panier) : aucune lecture, modèles pris dedans', async () => {
			fetchMock.mockResolvedValueOnce(reponse([{ id: A }, { id: B }, { id: 'autre' }]));
			await questionTemplatesCache.fetchTemplates();
			fetchMock.mockClear();

			const modeles = await questionTemplatesCache.fetchSeriesTemplates([B]);

			expect(fetchMock).not.toHaveBeenCalled();
			expect(modeles.map((t) => t.id)).toEqual([B]);
		});

		it('après invalidate() : relit en contournant le cache de Vercel', async () => {
			await questionTemplatesCache.fetchTemplates();
			questionTemplatesCache.invalidate();
			fetchMock.mockResolvedValueOnce(reponseSerie([{ id: A }]));

			await questionTemplatesCache.fetchSeriesTemplates([A]);

			expect(fetchMock).toHaveBeenLastCalledWith(
				expect.stringMatching(new RegExp(`^/api/questions/templates/series\\?ids=${A}&frais=\\d+$`))
			);
		});

		it('échec de lecture : rejette, pour que la page le dise', async () => {
			fetchMock.mockResolvedValueOnce(reponseSerie([], false));
			await expect(questionTemplatesCache.fetchSeriesTemplates([A])).rejects.toThrow(
				'Impossible de charger les modèles'
			);
		});

		it('série vide : aucune lecture', async () => {
			expect(await questionTemplatesCache.fetchSeriesTemplates([])).toEqual([]);
			expect(fetchMock).not.toHaveBeenCalled();
		});
	});
});
