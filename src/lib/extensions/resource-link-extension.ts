/**
 * TipTap Extension — insertion of internal resource links
 * =======================================================
 *
 * Typing `[[` opens a resource search; picking a result inserts the ubumark
 * syntax `[[kind:uuid|label]]`, which the parser already understands
 * (`src/lib/ubumark/types/ast.ts`, `InternalLinkNode`).
 *
 * That syntax existed long before this extension and had never been used once:
 * writing it by hand means knowing a resource's uuid, which nobody does. This is
 * the missing half.
 *
 * NO CUSTOM NODE, unlike the hashtag extension. The editor stores markdown, and
 * `[[kind:uuid|label]]` is valid markdown text — inserting plain text is enough,
 * and it survives the markdown round-trip for free.
 *
 * `char: '[['` is a two-character trigger. TipTap's Suggestion supports it:
 * `char` is typed `string`, it goes through `escapeForRegEx(char)`, and the query
 * is computed with `match[0].slice(char.length)`. That last line only makes sense
 * for multi-character triggers.
 *
 * @see #lib/resources/registry for how the inserted link is later resolved
 */

import { Extension } from '@tiptap/core';
import Suggestion from '@tiptap/suggestion';
import { PluginKey } from '@tiptap/pm/state';
import {
	createSuggestionRenderer,
	type SuggestionItem
} from '#lib/extensions/suggestion-renderer.ts';
import { RESOURCE_KINDS, isResourceKind, type ResourceKind } from '#lib/resources/kinds.ts';
import {
	parseResourceQuery,
	prefixHint,
	matchingTypeChoices,
	withoutAccents
} from '#lib/resources/prefixes.ts';
import {
	citedChapterIds,
	referenceKey,
	type ResourceSuggestions
} from '#lib/resources/suggestions.ts';
import {
	POINT_QUERY_PREFIX,
	pointSuggestions,
	type PointCatalog
} from '#lib/curriculum/point-catalog.ts';
import {
	parseExerciseSelection,
	formatExerciseSelection,
	describeExerciseSelection
} from '#lib/resources/exercise-selection.ts';

// ============================================================================
// TYPES
// ============================================================================

export interface ResourceLinkOptions {
	/** Maximum number of suggestions to show */
	maxSuggestions: number;
	/** Minimum query length before hitting the network */
	minQueryLength: number;
	/** Pause de frappe avant d'interroger l'API, en millisecondes */
	debounceMs: number;
}

/** One row of `GET /api/search`, narrowed to what the popup needs. */
export interface SearchResult {
	kind: string;
	id: string;
	title: string;
	subtitle: string | null;
}

/** French kind labels, for the popup's secondary line. */
const KIND_LABELS: Record<ResourceKind, string> = {
	exercise: 'Exercice',
	worksheet: 'Fiche d’exercices',
	worksheet_exercise: 'Exercice de fiche',
	question: 'Question',
	assessment: 'Contrôle',
	series: 'Série',
	chapter: 'Chapitre',
	python_exercise: 'Exercice Python',
	python_notebook: 'Notebook Python',
	construction: 'Construction',
	document: 'Document',
	blockly_exercise: 'Exercice Blocs'
};

// ============================================================================
// SEARCH
// ============================================================================

/**
 * Ask the search API for resources matching the query.
 *
 * Failure-tolerant: a suggestion popup that throws would break typing. An empty
 * list simply shows "no result", which is also what an offline editor sees.
 */
/**
 * Résultat d'une recherche, échec compris.
 *
 * Renvoyer un tableau vide dans les deux cas revenait à afficher « aucune
 * ressource trouvée » alors que la requête n'avait jamais abouti — un message
 * faux, et impossible à diagnostiquer depuis l'éditeur.
 */
/**
 * Une suggestion et la ligne dont elle vient.
 *
 * La ligne est conservée parce que `SuggestionItem` ne porte que du texte
 * d'affichage : convertir « la fiche X » en « exercice 3 de la fiche X » exige
 * de retrouver le type et l'identifiant. Attachée à l'élément, et non dans un
 * tableau parallèle — `groupByKind` réordonne, donc des index alignés seraient
 * un piège silencieux.
 */
export interface SearchEntry {
	item: SuggestionItem;
	row: SearchResult;
}

export interface SearchOutcome {
	entries: SearchEntry[];
	failed: boolean;
}

async function searchResources(
	query: string,
	limit: number,
	grades: string[] | null,
	kind: ResourceKind | null
): Promise<SearchOutcome> {
	try {
		// PAS de `kinds` : demander TOUS les types revient à n'en filtrer aucun, et
		// l'omettre supprime un couplage qui a déjà mordu. La fonction SQL borne la
		// taille du tableau `p_kinds` ; ce plafond a valu un temps exactement la
		// taille du vocabulaire, si bien qu'ajouter un type rendait la recherche
		// vide — sans erreur, sans trace. Ne rien envoyer rend aussi le déploiement
		// insensible à l'ordre : le sélecteur continue de marcher tant que la
		// migration qui ajoute un type n'est pas encore appliquée.
		const params = new URLSearchParams({
			q: query,
			limit: String(limit)
		});
		// Le niveau de la classe dont on écrit la séance. Absent partout ailleurs
		// (éditeur d'exercices, chat…), où aucun contexte ne le justifierait.
		if (grades && grades.length > 0) params.set('grades', grades.join(','));
		// Un seul type quand le professeur l'a précisé par un préfixe. Sans
		// préfixe, aucun `kinds` : demander tous les types revient à n'en filtrer
		// aucun, et l'omettre garde le déploiement insensible à l'ordre.
		if (kind) params.set('kinds', kind);
		const response = await fetch(`/api/search?${params.toString()}`);
		if (!response.ok) return { entries: [], failed: true };

		const payload: unknown = await response.json();
		const results = (payload as { results?: SearchResult[] }).results ?? [];

		return {
			entries: groupByKind(results.filter((row) => isResourceKind(row.kind))),
			failed: false
		};
	} catch {
		return { entries: [], failed: true };
	}
}

/**
 * Anti-rebond : UNE requête par pause de frappe, pas une par touche.
 *
 * `/api/search` est limité à 30 appels par minute et par compte — une garde
 * légitime, la requête étant structurellement chère (UNION ALL sur six branches,
 * `unaccent` par ligne). Sans rebond, taper « integral » en consommait sept :
 * quelques recherches suffisaient à déclencher un 429, rendu en « aucune
 * ressource trouvée ». La popup mentait, et le prof n'avait aucun moyen de le
 * savoir.
 *
 * La dernière frappe gagne : une recherche supplantée voit son minuteur annulé
 * et ne se résout jamais, donc TipTap ne met pas à jour la popup avec un
 * résultat périmé.
 */
export function createDebouncedSearch(delayMs: number) {
	let timer: ReturnType<typeof setTimeout> | undefined;

	return (
		query: string,
		limit: number,
		grades: string[] | null,
		kind: ResourceKind | null
	): Promise<SearchOutcome> =>
		new Promise<SearchOutcome>((resolve) => {
			if (timer) clearTimeout(timer);
			timer = setTimeout(() => {
				searchResources(query, limit, grades, kind).then(resolve);
			}, delayMs);
		});
}

/**
 * `id` carries the whole markup to insert, so the command stays trivial and the
 * popup keeps a readable label.
 */
export function toSuggestionItem(row: SearchResult): SuggestionItem {
	const kind = row.kind as ResourceKind;
	// Les `]` casseraient la syntaxe : le libellé du parser est `[^\]]+`, donc un
	// crochet fermant tronquerait le lien. Les retirer laisse des espaces doubles,
	// qu'on ré-écrase — sinon le libellé affiché porte la trace de la réparation.
	const label = sanitiseLabel(insertedLabel(row, kind));

	return {
		id: `[[${kind}:${row.id}|${label}]]`,
		// Dans la liste, le titre seul suffit : la fiche est déjà sur la 2ᵉ ligne.
		label: sanitiseLabel(row.title),
		description: row.subtitle ? `${KIND_LABELS[kind]} · ${row.subtitle}` : KIND_LABELS[kind]
	};
}

/**
 * Regroupe les résultats par type, dans l'ordre du vocabulaire.
 *
 * C'est ce qui rend le préfixe FACULTATIF plutôt qu'obligatoire : la popup
 * répond déjà à « lequel de ces résultats est une fiche ? » sans rien exiger de
 * celui qui tape. Sans regroupement, 128 exercices noient les 12 fiches.
 *
 * L'ordre à l'intérieur d'un type est celui de la recherche — pertinence, puis
 * date de modification — qu'on ne réordonne pas.
 */
function groupByKind(rows: SearchResult[]): SearchEntry[] {
	const byKind = new Map<ResourceKind, SearchResult[]>();
	for (const row of rows) {
		const kind = row.kind as ResourceKind;
		const bucket = byKind.get(kind);
		if (bucket) bucket.push(row);
		else byKind.set(kind, [row]);
	}

	const entries: SearchEntry[] = [];
	for (const kind of RESOURCE_KINDS) {
		for (const row of byKind.get(kind) ?? []) {
			entries.push({ item: { ...toSuggestionItem(row), group: KIND_LABELS[kind] }, row });
		}
	}
	return entries;
}

/**
 * Convertit « la fiche X » + un numéro en référence de l'EXERCICE.
 *
 * C'est là que se joue la distinction demandée : `[[exos:derivees]]` pointe la
 * FICHE — un lien pour la télécharger, qui n'apporte AUCUN point de programme,
 * puisque rien ne dit lesquels de ses exercices ont été faits. Suivi d'un
 * numéro, `[[exos:derivees#3]]` désigne l'EXERCICE, et lui apporte ses points.
 *
 * Le numéro est celui que l'élève lit sur sa fiche : c'est le serveur qui le
 * traduit, avec la règle partagée de `#lib/worksheets/exercise-numbering.ts`.
 *
 * En cas d'échec — numéro hors de la fiche, réseau — on retombe sur la
 * référence à la fiche. Un lien juste mais moins précis vaut mieux qu'un lien
 * inventé vers un exercice qui n'existe pas.
 */
/**
 * Convertit « la fiche X » + une sélection en référence portant les NUMÉROS.
 *
 * C'est là que se joue la distinction : `[[worksheet:W]]` pointe la fiche — un
 * lien pour l'ouvrir, et AUCUN point de programme, puisque rien ne dit lesquels
 * de ses exercices ont été faits. Suivi d'une sélection, `[[worksheet:W#3,5-7]]`
 * désigne ces exercices, et apporte leurs points.
 *
 * La référence porte des numéros, pas des identifiants d'exercices : elle reste
 * courte, lisible dans la vue markdown, et MODIFIABLE À LA MAIN. Contrepartie
 * assumée : réordonner la fiche change ce qu'elle désigne — « les exercices 3
 * et 4 de la fiche » parle du document que l'élève a sous les yeux.
 *
 * Aucun appel réseau : la résolution vers les points de programme a lieu à
 * l'enregistrement de la séance, pas à l'insertion.
 */
function withSelection(entry: SearchEntry, selection: string): SuggestionItem {
	const numeros = parseExerciseSelection(selection);
	if (numeros.length === 0) return entry.item;

	// Le libellé nomme les exercices ET la fiche : c'est ce que l'élève doit lire
	// pour savoir quoi faire, y compris quand le lien ne mène nulle part.
	const label = sanitiseLabel(`${entry.row.title} — ${describeExerciseSelection(numeros)}`);
	return {
		...entry.item,
		id: `[[worksheet:${entry.row.id}#${formatExerciseSelection(numeros)}|${label}]]`,
		label,
		description: `${KIND_LABELS.worksheet} · ${describeExerciseSelection(numeros)}`
	};
}

/**
 * La liste cliquable des types, filtrée par les lettres déjà tapées.
 *
 * L'`id` est le préfixe à écrire, SANS `]]` : l'insérer laisse `[[fiche:` dans
 * le texte, que TipTap reconnaît encore — la popup reste ouverte, restreinte à
 * ce type. Aucun cas particulier dans la commande, qui insère `id` tel quel.
 */
export function typeChoiceItems(typed: string, withPoints = false): SuggestionItem[] {
	// « Point » en tête, mais seulement là où la page fournit les points (séance
	// du cahier) : ailleurs, une pastille ne voudrait rien dire.
	const choices = [
		...(withPoints ? matchingPointChoice(typed) : []),
		...matchingTypeChoices(typed)
	];
	return choices.map((choice) => ({
		id: `[[${choice.prefix}:`,
		label: choice.label,
		description: `${choice.prefix}:`,
		group: 'Types'
	}));
}

/** Le type « Point » si les lettres tapées le désignent (`[[po` → Point). */
function matchingPointChoice(typed: string): { label: string; prefix: string }[] {
	const wanted = withoutAccents(typed.trim().toLowerCase());
	return 'point'.startsWith(wanted) ? [{ label: 'Point du programme', prefix: 'point' }] : [];
}

/** Au-delà, un chapitre noierait les autres groupes : le reste se cherche. */
const MAX_PER_CHAPTER = 10;

/**
 * Ce que la popup propose AVANT toute recherche, sous la liste des types.
 *
 * - Aucun chapitre cité dans le texte → les chapitres de la classe : la séance
 *   commence par citer le sien (David, 2026-12-08).
 * - Des chapitres cités → le contenu de chacun, sous son titre, dans l'ordre
 *   du texte.
 * - Puis les ressources citées dans les dernières séances, sans répéter ce qui
 *   est déjà proposé au-dessus. Une fiche citée avec une sélection garde sa
 *   sélection : c'est une autre référence que la fiche seule.
 *
 * `kind` (préfixe tapé) ne garde que ce type ; `[[chapitre:` liste toujours les
 * chapitres de la classe. `typed` filtre sur le titre, accents ignorés.
 * `suggestions` vaut `null` hors d'une séance (éditeur d'exercices, chat…).
 */
export function suggestionItemsBeforeTyping(
	suggestions: ResourceSuggestions | null,
	editorText: string,
	kind: ResourceKind | null,
	typed: string
): SuggestionItem[] {
	if (!suggestions) return [];

	const wanted = withoutAccents(typed.trim().toLowerCase());
	const matches = (title: string) => withoutAccents(title.toLowerCase()).includes(wanted);
	const keeps = (itemKind: ResourceKind, title: string) =>
		(kind === null || itemKind === kind) && matches(title);

	const items: SuggestionItem[] = [];
	const shown = new Set<string>();

	const cited = new Set(citedChapterIds(editorText));
	const citedChapters = suggestions.chapters.filter((chapter) => cited.has(chapter.chapterId));

	if (citedChapters.length === 0 || kind === 'chapter') {
		for (const chapter of suggestions.chapters) {
			if (!keeps('chapter', chapter.title)) continue;
			shown.add(`chapter:${chapter.chapterId}`);
			items.push({
				...toSuggestionItem({
					kind: 'chapter',
					id: chapter.chapterId,
					title: chapter.title,
					subtitle: null
				}),
				group: 'Chapitres de la classe'
			});
		}
	}

	if (kind !== 'chapter') {
		// Ordre du texte, pas celui du cours : le premier chapitre cité est celui
		// de la séance.
		const ordered = citedChapterIds(editorText)
			.map((id) => citedChapters.find((chapter) => chapter.chapterId === id))
			.filter((chapter) => chapter !== undefined);
		for (const chapter of ordered) {
			const own = chapter.items.filter((row) => keeps(row.kind, row.title));
			for (const row of own.slice(0, MAX_PER_CHAPTER)) {
				shown.add(`${row.kind}:${row.id}`);
				items.push({ ...toSuggestionItem(row), group: `Chapitre : ${chapter.title}` });
			}
		}
	}

	for (const reference of suggestions.recent) {
		const key = referenceKey(reference);
		if (shown.has(key) || !keeps(reference.kind, reference.label)) continue;
		shown.add(key);
		const label = sanitiseLabel(reference.label);
		const selection = reference.selection ? `#${reference.selection}` : '';
		items.push({
			id: `[[${reference.kind}:${reference.id}${selection}|${label}]]`,
			label,
			description: KIND_LABELS[reference.kind],
			group: 'Cités récemment'
		});
	}

	return items;
}

function sanitiseLabel(raw: string): string {
	return raw.replaceAll(']', '').replace(/\s+/g, ' ').trim() || 'Sans titre';
}

/**
 * Libellé écrit DANS le texte.
 *
 * Un exercice de fiche emporte le nom de sa fiche : c'est la seule information
 * dont l'élève a besoin pour savoir quoi ouvrir, et elle doit rester lisible même
 * quand le lien ne mène nulle part (l'élève n'atteint une fiche que si elle lui a
 * été distribuée). Le sous-titre de la vue est déjà « Fiche : … ».
 */
function insertedLabel(row: SearchResult, kind: ResourceKind): string {
	if (kind === 'worksheet_exercise' && row.subtitle) {
		return `${row.title} — ${row.subtitle}`;
	}
	return row.title;
}

/** Ce dont la popup a besoin pour répondre à une requête, hors de TipTap. */
export interface ResourceQueryContext {
	search: (
		query: string,
		limit: number,
		grades: string[] | null,
		kind: ResourceKind | null
	) => Promise<SearchOutcome>;
	maxSuggestions: number;
	minQueryLength: number;
	grades: string[] | null;
	suggestions: ResourceSuggestions | null;
	/** Texte où chercher les chapitres cités. */
	editorText: string;
	/** Points du programme de la séance (pastilles `[[point:`), `null` ailleurs. */
	points?: PointCatalog | null;
}

/**
 * Les lignes de la popup pour la requête tapée après `[[`.
 *
 * - Sous le seuil de recherche : avec un préfixe, les suggestions de ce type
 *   filtrées par les lettres tapées ; sans préfixe, les types dont le nom
 *   commence par ces lettres, et, pour `[[` seul, les suggestions sous les types.
 * - Au-delà : la recherche réseau ; sans préfixe, les TYPES qui commencent par
 *   le texte passent devant (`[[co` → Contrôle, Construction, puis les titres
 *   qui contiennent « co ») : taper le début d'un type doit le proposer, quel
 *   que soit le seuil de la recherche.
 */
export async function resourceItemsForQuery(
	query: string,
	context: ResourceQueryContext
): Promise<{ items: SuggestionItem[]; failed: boolean }> {
	// `exos:derivees#3` → type, texte, numéro. Le seuil porte sur le TEXTE :
	// `exos:` seul ne doit pas déclencher de requête.
	const { suggestions, editorText } = context;
	const points = context.points ?? null;

	// `[[point:tang` : pastille de point, cherchée dans le catalogue de la page,
	// sans réseau. Hors d'une séance (pas de catalogue), `point:` reste du texte.
	if (points && query.toLowerCase().startsWith(POINT_QUERY_PREFIX)) {
		const text = query.slice(POINT_QUERY_PREFIX.length);
		return {
			items: pointSuggestions(points, text, citedChapterIds(editorText)),
			failed: false
		};
	}

	const parsed = parseResourceQuery(query);

	if (parsed.text.length < context.minQueryLength) {
		if (parsed.kind) {
			return {
				items: suggestionItemsBeforeTyping(suggestions, editorText, parsed.kind, parsed.text),
				failed: false
			};
		}
		const types = typeChoiceItems(parsed.text, points !== null);
		if (parsed.text.length > 0) return { items: types, failed: false };
		return {
			items: [...types, ...suggestionItemsBeforeTyping(suggestions, editorText, null, '')],
			failed: false
		};
	}

	const outcome = await context.search(
		parsed.text,
		context.maxSuggestions,
		context.grades,
		parsed.kind
	);

	// Une sélection ne veut rien dire pour autre chose qu'une FICHE : les autres
	// résultats restent tels quels.
	const selection = parsed.selection;
	const found =
		selection === null
			? outcome.entries.map((entry) => entry.item)
			: outcome.entries.map((entry) =>
					entry.row.kind === 'worksheet' ? withSelection(entry, selection) : entry.item
				);
	const types = parsed.kind ? [] : typeChoiceItems(parsed.text, points !== null);
	return { items: [...types, ...found], failed: outcome.failed };
}

// ============================================================================
// EXTENSION
// ============================================================================

export interface ResourceLinkStorage {
	/**
	 * Niveaux auxquels restreindre la recherche, ou `null` pour ne pas filtrer.
	 *
	 * DANS LE STOCKAGE, PAS DANS LES OPTIONS. `createEditorExtensions()` met en
	 * cache un unique jeu d'extensions partagé par tous les éditeurs de la page —
	 * c'est délibéré, sans quoi ProseMirror refuse deux plugins de même clé. Une
	 * option figée à la configuration serait donc commune à tous les éditeurs, et
	 * survivrait à une navigation d'une classe vers une autre. Le stockage, lui,
	 * est propre à chaque instance d'éditeur.
	 */
	grades: string[] | null;
	/**
	 * Suggestions avant toute frappe (chapitres de la classe, ressources citées
	 * récemment), fournies par la page de la séance ; `null` ailleurs. Dans le
	 * stockage pour la même raison que `grades`.
	 */
	suggestions: ResourceSuggestions | null;
	/**
	 * Texte de CONTEXTE lu à chaque requête, ou `null` : pour un travail à faire,
	 * le contenu de la séance, où le chapitre est cité.
	 */
	context: (() => string) | null;
	/** Points du programme de la séance (pastilles `[[point:`), `null` ailleurs. */
	points: PointCatalog | null;
}

/**
 * `editor.storage` est une interface vide dans `@tiptap/core`, prévue pour être
 * augmentée : sans cette déclaration, `editor.storage.resourceLink` ne compile
 * pas. Même mécanisme que l'augmentation de `Commands` dans les extensions
 * voisines (math, blank, number-line).
 */
declare module '@tiptap/core' {
	interface Storage {
		resourceLink: ResourceLinkStorage;
	}
}

export const ResourceLink = Extension.create<ResourceLinkOptions, ResourceLinkStorage>({
	name: 'resourceLink',

	addStorage() {
		return { grades: null, suggestions: null, context: null, points: null };
	},

	addOptions() {
		return {
			maxSuggestions: 8,
			// Below two characters the API answers 400 anyway; not calling it at
			// all spares a round-trip on every opening bracket pair.
			minQueryLength: 2,
			// Assez court pour rester vif à la frappe, assez long pour qu'un mot
			// entier ne coûte qu'une seule requête.
			debounceMs: 250
		};
	},

	addProseMirrorPlugins() {
		const { maxSuggestions, minQueryLength, debounceMs } = this.options;
		const search = createDebouncedSearch(debounceMs);
		// Capturé ici, LU au moment de la requête : le niveau peut changer après la
		// création de l'éditeur (chargement de la classe, navigation).
		const editor = this.editor;

		// Mémorise POURQUOI la dernière liste était vide, pour que la popup le dise.
		// Une seule popup à la fois, donc une seule variable suffit.
		let lastSearchFailed = false;

		return [
			Suggestion<SuggestionItem>({
				editor: this.editor,
				char: '[[',
				pluginKey: new PluginKey('resourceLinkSuggestion'),
				// A resource title holds spaces, but allowing them here would keep
				// the popup open across a whole paragraph. Searching on one word is
				// enough to find a title, and it matches how hashtags behave.
				allowSpaces: false,
				// `null` disables the prefix check entirely (the guard is
				// `allowedPrefixes !== null`): `[[` must work mid-sentence, after a
				// parenthesis, after a math block — anywhere.
				allowedPrefixes: null,
				startOfLine: false,

				items: async ({ query }) => {
					const { grades, suggestions, context, points } = editor.storage.resourceLink;
					const outcome = await resourceItemsForQuery(query, {
						search,
						maxSuggestions,
						minQueryLength,
						grades,
						suggestions,
						// Le texte de l'éditeur, plus celui que la page désigne comme
						// contexte (la séance, pour un travail à faire) : c'est là que le
						// chapitre est cité.
						editorText: `${editor.getText()}\n${context?.() ?? ''}`,
						points
					});
					lastSearchFailed = outcome.failed;
					return outcome.items;
				},

				command: ({ editor, range, props }) => {
					// `props.id` is already the full `[[kind:uuid|label]]` markup — or a
					// type prefix (`[[fiche:`), which keeps the suggestion open.
					// Une pastille de point devient un nœud atomique (effacée d'un bloc).
					const point = /^\[\[point:([0-9a-f-]{36})\|([^\]]+)\]\]$/i.exec(props.id);
					if (point) {
						editor
							.chain()
							.focus()
							.deleteRange(range)
							.insertContent([
								{ type: 'curriculumPoint', attrs: { id: point[1].toLowerCase(), label: point[2] } },
								{ type: 'text', text: ' ' }
							])
							.run();
						return;
					}
					editor.chain().focus().deleteRange(range).insertContent(props.id).run();
				},

				render: () =>
					createSuggestionRenderer({
						type: 'resource',
						prefix: '',
						noResultsText: 'Aucune ressource trouvée',
						// Trois raisons distinctes d'être vide, trois messages.
						emptyText: (query) => {
							if (lastSearchFailed) return 'Recherche indisponible — réessayer dans un instant';
							const parsed = parseResourceQuery(query);
							if (parsed.text.length < minQueryLength) {
								return parsed.kind
									? `Tape au moins ${minQueryLength} lettres du titre`
									: `Tape au moins ${minQueryLength} lettres — ou un type : ${prefixHint()}`;
							}
							return 'Aucune ressource trouvée';
						}
					})
			})
		];
	}
});
