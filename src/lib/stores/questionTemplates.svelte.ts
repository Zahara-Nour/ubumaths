/**
 * Question Templates Cache Store
 * ================================
 *
 * Client-side cache for published question templates to avoid repeated API/DB calls.
 * Used by automaths pages (public access) for instant template lookups.
 *
 * Les pages Automaths (catalogue, panier, test) ne reçoivent PAS les modèles
 * de leur serveur : elles appellent `fetchTemplates()`, qui lit la liste une
 * fois par onglet ; naviguer entre elles ne la recharge pas.
 *
 * - Accès public (sans authentification)
 * - Lectures simultanées partagées (une seule requête)
 * - Invalidation manuelle (pas de durée de vie) ; la relecture contourne le
 *   cache de Vercel
 *
 * Usage:
 * ```typescript
 * import { questionTemplatesCache } from '#lib/stores/questionTemplates.svelte.ts';
 *
 * // Lire la liste (une fois par onglet)
 * await questionTemplatesCache.fetchTemplates();
 *
 * // Get all templates
 * const templates = questionTemplatesCache.templates;
 *
 * // Find by ID
 * const template = questionTemplatesCache.getTemplateById('abc-123');
 *
 * // Invalidate after admin creates/updates template
 * questionTemplatesCache.invalidate();
 * ```
 */

import { mapDbTemplateToForm, type CatalogueTemplate } from '#lib/questions/types.ts';
import type { CatalogueNode } from '#lib/questions/catalogue.ts';
import type { CatalogueProgrammePoint } from '#lib/questions/catalogue-programme.ts';

/** Liste publique des modèles publiés (gardée 5 min par Vercel) */
const TEMPLATES_URL = '/api/questions/templates/all';

/** Modèles publiés d'une série seulement (`?ids=…`, 50 au plus) */
const SERIES_TEMPLATES_URL = '/api/questions/templates/series';

/**
 * Cache storage structure
 */
interface TemplatesCache {
	templates: CatalogueTemplate[];
	/** Arbre des notions (nœuds non archivés), qui range le catalogue */
	nodes: CatalogueNode[];
	/** Points du programme, tous niveaux (vue « Programme » du catalogue) */
	points: CatalogueProgrammePoint[];
	/** Ids des points de chaque modèle */
	templatePoints: Record<string, string[]>;
	/** Intitulés des points du programme, par modèle : la recherche du catalogue y cherche */
	pointNames: Record<string, string[]>;
	lastFetched: number | null;
	isLoading: boolean;
	error: string | null;
}

/** Intitulés des points de chaque modèle (recherche) ; un point inconnu est ignoré */
function pointNamesOf(
	points: readonly CatalogueProgrammePoint[],
	templatePoints: Readonly<Record<string, string[]>>
): Record<string, string[]> {
	const nameById = new Map(points.map((p) => [p.id, p.name]));
	const names: Record<string, string[]> = {};
	for (const [templateId, pointIds] of Object.entries(templatePoints)) {
		const found = pointIds.flatMap((id) => nameById.get(id) ?? []);
		if (found.length > 0) names[templateId] = found;
	}
	return names;
}

class QuestionTemplatesStore {
	private cache = $state<TemplatesCache>({
		templates: [],
		nodes: [],
		points: [],
		templatePoints: {},
		pointNames: {},
		lastFetched: null,
		isLoading: false,
		error: null
	});

	/** Lecture en cours, partagée par toutes les pages qui la demandent */
	private pending: Promise<void> | null = null;

	/** Liste à relire en contournant le cache de Vercel (après `invalidate()`) */
	private stale = false;

	/** Nombre d'`invalidate()` : une invalidation pendant une lecture survit à celle-ci */
	private invalidations = 0;

	/**
	 * Get all cached templates
	 */
	get templates(): CatalogueTemplate[] {
		return this.cache.templates;
	}

	/** Arbre des notions (nœuds non archivés), reçu avec les modèles */
	get nodes(): CatalogueNode[] {
		return this.cache.nodes;
	}

	/** Points du programme, tous niveaux (vue « Programme » du catalogue) */
	get points(): CatalogueProgrammePoint[] {
		return this.cache.points;
	}

	/** Ids des points du programme, par id de modèle */
	get templatePoints(): Record<string, string[]> {
		return this.cache.templatePoints;
	}

	/** Intitulés des points du programme, par id de modèle (recherche du catalogue) */
	get pointNames(): Record<string, string[]> {
		return this.cache.pointNames;
	}

	/**
	 * Check if cache is currently loading
	 */
	get isLoading(): boolean {
		return this.cache.isLoading;
	}

	/**
	 * Get error message if any
	 */
	get error(): string | null {
		return this.cache.error;
	}

	/**
	 * Check if cache is empty
	 */
	get isEmpty(): boolean {
		return this.cache.templates.length === 0;
	}

	/** La liste a-t-elle été lue (même vide) ? Faux tant qu'elle charge ou après un échec */
	get isLoaded(): boolean {
		return this.cache.lastFetched !== null;
	}

	/**
	 * Lit la liste des modèles publiés, UNE fois par onglet.
	 *
	 * - Déjà lue (et non invalidée) : rend la main aussitôt.
	 * - Lecture en cours : rend la MÊME promesse, résolue avec les données
	 *   (deux pages qui demandent ensemble ne lancent qu'une lecture).
	 * - Après `invalidate()` : relit avec une adresse distincte (`?frais=…`),
	 *   que le cache de Vercel (5 min, cf. l'API) ne connaît pas.
	 * - Échec : `error` renseigné, la liste n'est pas marquée lue ; un appel
	 *   suivant retentera.
	 *
	 * @param force - Relire même si la liste est déjà là
	 */
	fetchTemplates(force = false): Promise<void> {
		if (this.pending) return this.pending;
		if (!force && !this.stale && this.isLoaded) return Promise.resolve();

		this.pending = this.load(force || this.stale).finally(() => {
			this.pending = null;
		});
		return this.pending;
	}

	private async load(bypassSharedCache: boolean): Promise<void> {
		const invalidationsAtStart = this.invalidations;
		this.cache.isLoading = true;
		this.cache.error = null;

		try {
			const url = bypassSharedCache ? `${TEMPLATES_URL}?frais=${Date.now()}` : TEMPLATES_URL;
			const response = await fetch(url);

			if (!response.ok) {
				throw new Error('Impossible de charger les modèles');
			}

			const data = (await response.json()) as {
				templates?: Record<string, unknown>[];
				nodes?: CatalogueNode[];
				points?: CatalogueProgrammePoint[];
				templatePoints?: Record<string, string[]>;
				pointNames?: Record<string, string[]>;
			};

			// Réponse sans arbre : Vercel sert encore une liste d'avant le déploiement
			// (jusqu'à 10 min). Sans arbre, tout le catalogue serait « non classé » :
			// une relecture qui contourne le cache, une seule fois.
			if (!Array.isArray(data.nodes) && !bypassSharedCache) {
				return await this.load(true);
			}

			// L'API envoie les lignes de la base (`exercise_instruction`…) ; le
			// générateur lit les noms de l'éditeur (`exerciseInstruction`…) : sans
			// cette conversion, la consigne d'exercice disparaissait des cartes.
			this.cache.templates = (data.templates ?? []).map(mapDbTemplateToForm);
			this.cache.nodes = data.nodes ?? [];
			// Absents d'une liste servie avant le déploiement : la vue « Programme »
			// ne s'affiche pas ; la recherche lit les intitulés que cette liste portait
			this.cache.points = data.points ?? [];
			this.cache.templatePoints = data.templatePoints ?? {};
			this.cache.pointNames = data.points
				? pointNamesOf(data.points, this.cache.templatePoints)
				: (data.pointNames ?? {});
			this.cache.lastFetched = Date.now();
			// Invalidée pendant la lecture : la liste reçue peut être antérieure
			if (this.invalidations === invalidationsAtStart) this.stale = false;
		} catch (err) {
			this.cache.error = err instanceof Error ? err.message : 'Erreur inconnue';
			console.error('[Templates Cache] Fetch error:', this.cache.error);
		} finally {
			this.cache.isLoading = false;
		}
	}

	/**
	 * Modèles publiés d'une série (page de test), sans lire tout le catalogue :
	 *
	 * - Liste complète déjà lue (venue du catalogue ou du panier) : pris dedans,
	 *   aucune lecture.
	 * - Sinon (lien ouvert directement) : lit ces modèles seulement
	 *   (`/api/questions/templates/series`), identifiants triés sans doublon
	 *   (même série, même adresse, même entrée du cache de Vercel). La liste
	 *   complète n'est pas marquée lue : le catalogue la lira entière.
	 * - Après `invalidate()` : adresse distincte (`&frais=…`), comme `fetchTemplates`.
	 * - Échec : rejette (la page le dit).
	 *
	 * Un identifiant inconnu ou non publié est absent du résultat.
	 */
	async fetchSeriesTemplates(ids: readonly string[]): Promise<CatalogueTemplate[]> {
		const wanted = [...new Set(ids)].sort();
		if (wanted.length === 0) return [];

		if (this.isLoaded && !this.stale) {
			const set = new Set(wanted);
			return this.cache.templates.filter((template) => set.has(template.id));
		}

		const base = `${SERIES_TEMPLATES_URL}?ids=${wanted.join(',')}`;
		const response = await fetch(this.stale ? `${base}&frais=${Date.now()}` : base);
		if (!response.ok) {
			throw new Error('Impossible de charger les modèles');
		}
		const data = (await response.json()) as { templates?: Record<string, unknown>[] };
		return (data.templates ?? []).map(mapDbTemplateToForm);
	}

	/**
	 * Get template by ID
	 *
	 * @param id - Template ID to find
	 * @returns Template or undefined if not found
	 */
	getTemplateById(id: string): CatalogueTemplate | undefined {
		return this.cache.templates.find((t) => t.id === id);
	}

	/**
	 * Invalidate cache (force refresh on next fetch)
	 *
	 * Call this after admin creates/updates/deletes templates
	 * to ensure fresh data on next access.
	 */
	invalidate(): void {
		this.stale = true;
		this.invalidations += 1;
	}

	/**
	 * Clear cache entirely
	 *
	 * Removes all cached templates and resets state.
	 * Next access will trigger a fresh fetch.
	 */
	clear(): void {
		this.cache.templates = [];
		this.cache.nodes = [];
		this.cache.points = [];
		this.cache.templatePoints = {};
		this.cache.pointNames = {};
		this.cache.lastFetched = null;
		this.cache.error = null;
		this.stale = false;
	}
}

// Export singleton instance
export const questionTemplatesCache = new QuestionTemplatesStore();
