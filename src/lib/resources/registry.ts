/**
 * Resource Registry
 * =================
 *
 * Single source of truth for **addressing** a resource: given a kind and an id,
 * where does that resource live for a given viewer?
 *
 * Before this registry every consumer rebuilt its own URLs (the internal-link
 * renderer had its own `switch`, the navigation had another one, `hooks.server.ts`
 * patched old paths case by case). Nothing tied those copies together, so when
 * the teacher content routes moved under `contenu/`, the internal links kept
 * pointing at paths that no longer existed — silently, because a URL string
 * cannot be type-checked.
 *
 * Three rules keep that from happening again:
 * 1. Every consumer resolves URLs through `resolveResource()`. No route literal
 *    for a resource lives anywhere else.
 * 2. Routes are built with SvelteKit's typed `resolve()`, so a route id that no
 *    longer exists is a **compile error**, not a 404 discovered in production.
 * 3. `__tests__/registry.test.ts` re-checks the built URLs against the routes on
 *    disk, which also catches a regression back to string concatenation.
 *
 * Scope: addressing only. Whether the viewer is *allowed* to open the page stays
 * with the route itself (layout guards + RLS). A non-null URL means "this is
 * where that kind lives for that role", not "you may read it".
 *
 * @module resources/registry
 */

import { resolve } from '$app/paths';
import {
	Blocks,
	BookOpen,
	ClipboardCheck,
	ClipboardList,
	Compass,
	FileText,
	HelpCircle,
	Layers,
	NotebookPen,
	PencilRuler,
	Terminal
} from '@lucide/svelte';
import type { LucideIcon } from '@lucide/svelte';
import { lore } from '#lib/config/lore.ts';
import { RESOURCE_KINDS, isResourceKind, type ResourceKind } from './kinds';

export { RESOURCE_KINDS, isResourceKind };
export type { ResourceKind };

// ============================================================================
// TYPES
// ============================================================================

/**
 * Who is looking. Roles are strictly separated in this app: the
 * `/dashboard/teacher` layout rejects admins and vice versa, so an admin cannot
 * fall back to a teacher route.
 */
export type ViewerRole = 'teacher' | 'student' | 'admin' | 'public';

/**
 * Extra ids a route may need beyond the resource's own id.
 *
 * A reference like `[[chapter:<uuid>]]` only carries the chapter id, but the
 * teacher chapter page is nested under its class. Callers that know the class
 * (the cahier de texte, a class page) pass it; the others get `null` and render
 * the reference as plain text rather than a broken link.
 */
export interface ResourceRouteContext {
	/** Class the resource is being viewed from. */
	classId?: string;
	/** URL-friendly identifier, when the resource has one (exercises only). */
	slug?: string;
	/**
	 * Jeton de partage du cahier de texte, quand la lecture se fait par ce lien.
	 *
	 * Sans lui, une ressource n'a aucune adresse publique : c'est le jeton qui
	 * autorise, et la route en a besoin dans son chemin. Absent ailleurs, ce qui
	 * rend la référence inerte — le bon comportement hors du cahier partagé.
	 */
	shareToken?: string;
	/**
	 * Où mène chaque fiche citée, quand le lecteur le sait mieux que la route
	 * générique : la carte d'un travail à faire de « Mon travail » mène à la
	 * DISTRIBUTION que retient la ligne (ADR 0053), `null` quand la fiche n'est
	 * pas encore ouverte à l'élève (référence inerte). Clé : id de la fiche, en
	 * minuscules. Fiche absente de la table : route générique.
	 */
	worksheetLinks?: Readonly<Record<string, string | null>>;
	/**
	 * Exercices Blocs cités, pour la carte d'un travail à faire : `null` quand
	 * l'exercice n'est pas encore ouvert à l'élève (référence inerte, ADR 0053).
	 * Clé : id de l'exercice, en minuscules. Exercice absent : route générique.
	 */
	blocklyLinks?: Readonly<Record<string, string | null>>;
	/**
	 * Contrôles cités, pour la carte d'un travail à faire : où mène chacun pour l'élève
	 * (résultats ou passation, selon son assignation), `null` quand le contrôle ne lui est pas
	 * encore donné (référence inerte). Clé : id de l'ÉVALUATION, en minuscules. Sans table, un
	 * élève n'a aucune route : l'adresse d'un contrôle porte l'id de l'assignation, que la
	 * référence ne connaît pas.
	 */
	assessmentLinks?: Readonly<Record<string, string | null>>;
	/**
	 * Exercices cités, pour la carte d'un travail à faire : `null` quand l'exercice n'est pas
	 * encore ouvert à l'élève (référence inerte, mon-travail PR 8). Clé : id de l'exercice, en
	 * minuscules. Exercice absent : route générique.
	 */
	exerciseLinks?: Readonly<Record<string, string | null>>;
	/**
	 * Exercices Python cités, pour la carte d'un travail à faire : `null` quand l'exercice n'est
	 * pas ouvert à l'élève (référence inerte, mon-travail PR 9, Q40). Clé : id de l'exercice, en
	 * minuscules. Exercice absent : route générique.
	 */
	pythonLinks?: Readonly<Record<string, string | null>>;
	/**
	 * Constructions citées, pour la carte d'un travail à faire : `null` quand la construction n'est
	 * pas publiée (brouillon, effacée : titre sans lien, mon-travail PR 11). Clé : id de la
	 * construction, en minuscules. Construction absente : route générique.
	 */
	constructionLinks?: Readonly<Record<string, string | null>>;
}

/**
 * Builds a URL, or returns null when the route cannot be built (missing context).
 */
type RouteBuilder = (id: string, context: ResourceRouteContext) => string | null;

interface ResourceKindDefinition {
	/** French singular name, shown to users. */
	label: string;
	icon: LucideIcon;
	/**
	 * Route per viewer role. `null` means this kind has no page for that role —
	 * an honest "nowhere to go", not a fallback to somewhere wrong.
	 */
	routes: Record<ViewerRole, RouteBuilder | null>;
}

/**
 * A reference resolved into something renderable.
 */
export interface ResolvedResource {
	kind: ResourceKind;
	id: string;
	/** Display label (caller-provided, else the kind's French name). */
	label: string;
	/** French name of the kind, for tooltips and aria-labels. */
	kindLabel: string;
	icon: LucideIcon;
	/**
	 * Target URL, or null when this kind has no page for this viewer or a
	 * required context id is missing. Consumers must render null as inert text.
	 */
	url: string | null;
}

export interface ResolveResourceOptions {
	role: ViewerRole;
	label?: string;
	context?: ResourceRouteContext;
}

// ============================================================================
// ROUTE HELPERS
// ============================================================================

/**
 * Teacher chapter pages are nested under their class.
 *
 * Extracted rather than inlined so `resolve()` collapses to `string` before the
 * result is unioned with `null`: `ResolvedPathname` is a union over every route
 * in the app, and building `ResolvedPathname | null` inline overflows what
 * TypeScript can represent ("union type that is too complex").
 */
function teacherChapterPath(classId: string, chapterId: string): string {
	return resolve('/(protected)/dashboard/teacher/cours/[classId]/[chapterId]', {
		classId,
		chapterId
	});
}

/**
 * Fiche ouverte par le lien de consultation du cahier de texte.
 *
 * Extraite pour la même raison que `teacherChapterPath` : `resolve()` renvoie
 * une union sur toutes les routes de l'application, et la combiner à `null`
 * en ligne dépasse ce que TypeScript sait représenter.
 */
function publicWorksheetPath(token: string, worksheetId: string): string {
	return resolve('/(public)/cahier/[token]/fiche/[id]', { token, id: worksheetId });
}

/** Page d'un exercice Blocs, la même pour tous : la RLS décide de ce qu'elle montre. */
function blocklyExercisePath(exerciseId: string): string {
	return resolve('/(public)/blocs/exercices/[id]', { id: exerciseId });
}

/**
 * Lien d'une série : la page relit la série en base et lance la Saisie.
 * Extrait pour la même raison que `teacherChapterPath`.
 */
function seriesLaunchPath(seriesId: string): string {
	return resolve('/(public)/automaths/serie/[id]', { id: seriesId });
}

// ============================================================================
// REGISTRY
// ============================================================================

/**
 * Route map, verified against the filesystem by the registry test.
 *
 * Naming is inconsistent on purpose — it mirrors reality: teacher exercises live
 * under the French `contenu/exercices`, student ones under the English
 * `exercises`. The registry is where that inconsistency stops being everyone's
 * problem.
 */
export const RESOURCE_REGISTRY: Record<ResourceKind, ResourceKindDefinition> = {
	exercise: {
		label: lore.learning.exercise,
		icon: PencilRuler,
		routes: {
			teacher: (id) => resolve('/(protected)/dashboard/teacher/contenu/exercices/[id]', { id }),
			// Carte d'un travail à faire : référence inerte tant que l'exercice n'est pas ouvert
			student: (id, { exerciseLinks }) =>
				exerciseLinks && id.toLowerCase() in exerciseLinks
					? exerciseLinks[id.toLowerCase()]
					: resolve('/(protected)/dashboard/student/exercises/[id]', { id }),
			// The exercise UI lives under /dashboard/teacher, which the teacher layout
			// closes to admins.
			admin: null,
			// The public page resolves either a slug or a uuid; the slug is nicer when
			// the caller knows it. Being addressable is not being readable: the page
			// still requires `is_public` or a share token.
			public: (id, { slug }) => resolve('/(public)/exercice/[slug]', { slug: slug ?? id })
		}
	},
	question: {
		label: 'Question',
		icon: HelpCircle,
		routes: {
			// The question bank is authored under /dashboard/admin only.
			teacher: null,
			student: null,
			admin: (id) => resolve('/(protected)/dashboard/admin/questions/[id]/preview', { id }),
			public: null
		}
	},
	assessment: {
		label: 'Contrôle',
		icon: ClipboardCheck,
		routes: {
			// No read-only page exists; the edit page is the canonical entry point.
			// `id` : l'id de l'évaluation (la vue `resources` lit `evaluations`) ;
			// `getEvaluation` retombe sur `legacy_assessment_id` pour les anciens liens.
			teacher: (id) => resolve('/(protected)/dashboard/teacher/assessments/[id]/edit', { id }),
			// Les pages de l'élève portent l'id de l'ASSIGNATION, pas celui de l'évaluation
			// citée : la route ne peut pas se construire seule. Le lecteur qui connaît les
			// assignations de l'élève (carte d'un travail à faire) passe `assessmentLinks`.
			student: (id, { assessmentLinks }) => assessmentLinks?.[id.toLowerCase()] ?? null,
			admin: null,
			public: null
		}
	},
	series: {
		label: 'Série',
		icon: Layers,
		routes: {
			teacher: (id) => resolve('/(protected)/dashboard/teacher/series/[id]/edit', { id }),
			// Toute série se lance par son lien, d'où qu'elle vienne (décision 17
			// du chantier cahier-de-texte) : la page relit la série au clic et
			// lance l'entraînement en Saisie. Aucun jeton requis.
			student: (id) => seriesLaunchPath(id),
			admin: null,
			public: (id) => seriesLaunchPath(id)
		}
	},
	chapter: {
		label: 'Chapitre',
		icon: BookOpen,
		routes: {
			// Nested under its class: unresolvable without a classId.
			teacher: (id, { classId }) => (classId ? teacherChapterPath(classId, id) : null),
			student: (id) =>
				resolve('/(protected)/dashboard/student/cours/[chapterId]', { chapterId: id }),
			admin: null,
			public: null
		}
	},
	worksheet: {
		label: 'Fiche d’exercices',
		icon: FileText,
		routes: {
			teacher: (id) => resolve('/(protected)/dashboard/teacher/contenu/worksheets/[id]', { id }),
			// L'élève n'atteint pas une fiche mais la DISTRIBUTION qui le concerne :
			// cette route fait la traduction et redirige.
			student: (id, { worksheetLinks }) =>
				worksheetLinks && id.toLowerCase() in worksheetLinks
					? worksheetLinks[id.toLowerCase()]
					: resolve('/(protected)/dashboard/student/worksheets/fiche/[id]', { id }),
			admin: null,
			// Lisible SANS COMPTE, mais seulement par le lien de consultation du
			// cahier — et seulement si la fiche y est CITÉE, ce que la base vérifie.
			// Sans jeton, pas d'adresse : la référence reste du texte inerte.
			public: (id, { shareToken }) => (shareToken ? publicWorksheetPath(shareToken, id) : null)
		}
	},
	python_exercise: {
		label: 'Exercice Python',
		icon: Terminal,
		routes: {
			// La page vit dans le groupe (public) : elle est donc atteignable par
			// tous les rôles, la RLS décidant du contenu.
			teacher: (id) => resolve('/(public)/python-exercises/[id]', { id }),
			// Carte d'un travail à faire : référence inerte tant que l'exercice n'est pas ouvert
			student: (id, { pythonLinks }) =>
				pythonLinks && id.toLowerCase() in pythonLinks
					? pythonLinks[id.toLowerCase()]
					: resolve('/(public)/python-exercises/[id]', { id }),
			admin: (id) => resolve('/(public)/python-exercises/[id]', { id }),
			public: (id) => resolve('/(public)/python-exercises/[id]', { id })
		}
	},
	python_notebook: {
		label: 'Notebook Python',
		icon: NotebookPen,
		routes: {
			// Sous (protected) mais hors /dashboard : accessible aux trois rôles
			// connectés, jamais à un visiteur.
			teacher: (id) => resolve('/(protected)/python-notebook/[id]', { id }),
			student: (id) => resolve('/(protected)/python-notebook/[id]', { id }),
			admin: (id) => resolve('/(protected)/python-notebook/[id]', { id }),
			public: null
		}
	},
	construction: {
		label: 'Construction',
		icon: Compass,
		routes: {
			teacher: (id) => resolve('/(public)/constructions/[id]', { id }),
			student: (id, { constructionLinks }) =>
				constructionLinks && id.toLowerCase() in constructionLinks
					? constructionLinks[id.toLowerCase()]
					: resolve('/(public)/constructions/[id]', { id }),
			admin: (id) => resolve('/(public)/constructions/[id]', { id }),
			// Page ouverte à tous ; un brouillon y rend 404 (chantier constructions-publiques).
			public: (id) => resolve('/(public)/constructions/[id]', { id })
		}
	},
	worksheet_exercise: {
		label: 'Exercice de fiche',
		icon: ClipboardList,
		routes: {
			// Route de résolution : elle traduit l'identifiant de jonction en fiche
			// et redirige. Le registre est synchrone et ne peut pas interroger la
			// base ; c'est donc la route qui fait la traduction.
			teacher: (id) =>
				resolve('/(protected)/dashboard/teacher/contenu/worksheets/exercice/[id]', { id }),
			// Même mécanique côté élève, avec une traduction de plus : il n'atteint
			// pas une fiche mais la DISTRIBUTION de cette fiche qui le concerne.
			student: (id) => resolve('/(protected)/dashboard/student/worksheets/exercice/[id]', { id }),
			admin: null,
			public: null
		}
	},
	blockly_exercise: {
		label: 'Exercice Blocs',
		icon: Blocks,
		routes: {
			// La page vit dans le groupe (public) : la RLS décide (public, auteur, ou
			// exercice donné à l'élève). Pour l'élève, la carte d'un travail à faire
			// rend la référence inerte tant que l'exercice ne lui est pas ouvert.
			teacher: (id) => blocklyExercisePath(id),
			student: (id, { blocklyLinks }) =>
				blocklyLinks && id.toLowerCase() in blocklyLinks
					? blocklyLinks[id.toLowerCase()]
					: blocklyExercisePath(id),
			admin: (id) => blocklyExercisePath(id),
			public: (id) => blocklyExercisePath(id)
		}
	},
	document: {
		label: 'Document',
		icon: FileText,
		routes: {
			// No detail page exists for a document yet — only an index and an API
			// endpoint. Declared so references stay typed and countable; they render as
			// inert text until a page exists.
			teacher: null,
			student: null,
			admin: null,
			public: null
		}
	}
};

// ============================================================================
// FUNCTIONS
// ============================================================================

/**
 * Resolve a resource reference into a label, an icon and a URL.
 *
 * @example
 * const link = resolveResource('exercise', id, { role: 'student', label: 'Exercice 5' });
 * if (link.url) goto(link.url);
 */
export function resolveResource(
	kind: ResourceKind,
	id: string,
	options: ResolveResourceOptions
): ResolvedResource {
	const definition = RESOURCE_REGISTRY[kind];
	const buildRoute = definition.routes[options.role];

	return {
		kind,
		id,
		label: options.label ?? definition.label,
		kindLabel: definition.label,
		icon: definition.icon,
		url: buildRoute ? buildRoute(id, options.context ?? {}) : null
	};
}
