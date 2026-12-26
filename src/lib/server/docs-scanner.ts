import { posix } from 'node:path';
import { DOC_A_REVERIFIER, DOC_IMAGES, DOC_INDEX, DOC_LOADERS } from 'virtual:docs-index';
import {
	DOC_RUBRIQUES,
	docImprovements,
	splitFrontmatter,
	type DocIndexEntry,
	type DocReverifyState,
	type DocRubriqueSlug
} from './doc-index.ts';
import { searchDocs, type SearchOutcome, type SearchableDoc } from './doc-search.ts';

// Types

/** Une doc de l'accueil et du menu : chemin sous `docs/`, titre, ligne de résumé. */
export interface DocEntry {
	key: string;
	title: string;
	summary: string | null;
}

/** Une rubrique de l'accueil et du menu (`DOC_RUBRIQUES`), avec ses docs publiées. */
export interface DocCategory {
	slug: DocRubriqueSlug;
	name: string;
	hint: string | null;
	icon: string;
	docs: DocEntry[];
}

/** La liste « Ce qu'on pourrait améliorer » d'une doc (markdown, sans son titre). */
export interface DocImprovement {
	key: string;
	title: string;
	markdown: string;
}

export interface DocImprovementCategory {
	slug: DocRubriqueSlug;
	name: string;
	icon: string;
	docs: DocImprovement[];
}

/** « À revérifier » avec le titre de chaque doc. */
export interface DocsToReverify {
	source: DocReverifyState['source'];
	calculeLe: string;
	docs: { key: string; title: string; verifie: string; count: number }[];
}

/** Ce qu'une adresse de la page désigne : une doc, ou un dossier sans README. */
export type ResolvedDocPath =
	{ kind: 'doc'; file: string } | { kind: 'dossier'; dir: string; files: string[] };

// Constantes

/**
 * Les docs publiées (chemins sous `docs/` : `systeme/atelier.md`), lues au build par
 * `scripts/docs-index/plugin.ts` : la carte, `systeme/`, `pratiques/` (revérifiées) et `adr/`.
 * Pas de lecture sur le disque : un chemin `join(process.cwd(), 'docs')` faisait embarquer
 * TOUT `docs/` dans la fonction Vercel (> 250 Mo à la v0.133.0, 2026-12-08).
 */
export const PUBLISHED_DOCS: ReadonlySet<string> = new Set(DOC_INDEX.map((entry) => entry.key));

/**
 * Adresse servie de chaque image citée par une doc publiée (chemin sous `docs/` → adresse
 * des assets du build ; chantier doc-en-clair).
 */
export const DOC_IMAGE_URLS: ReadonlyMap<string, string> = new Map(Object.entries(DOC_IMAGES));

/** Date de revérification de chaque doc publiée qui en porte une. */
const VERIFIED_ON: ReadonlyMap<string, string> = new Map(
	DOC_INDEX.flatMap((entry) => (entry.verifie ? [[entry.key, entry.verifie] as const] : []))
);

/** Docs générées depuis le code (« Générée depuis les migrations » sous le titre). */
const GENERATED: ReadonlySet<string> = new Set(
	DOC_INDEX.filter((entry) => entry.generated).map((entry) => entry.key)
);

// Variables

/** Texte de toutes les docs publiées, lu à la première demande puis gardé en mémoire. */
let publishedTexts: Promise<SearchableDoc[]> | null = null;

// Functions

/**
 * Le texte d'une doc publiée (`systeme/atelier.md`, `README.md`), ou `null`. Seules les docs
 * publiées se lisent : un chemin avec `..` n'en est pas une (finding M7, lecture hors de `docs/`).
 */
export async function readDocFile(relativePath: string): Promise<string | null> {
	const load = Object.hasOwn(DOC_LOADERS, relativePath) ? DOC_LOADERS[relativePath] : undefined;
	return load === undefined ? null : await load();
}

/** Date de revérification d'une doc publiée (`2026-12-08`), ou `null` (carte, ADR). */
export function docVerifiedOn(relativePath: string): string | null {
	return VERIFIED_ON.get(relativePath) ?? null;
}

/** Doc générée depuis le code (tables de la base) : publiée sans date de revérification. */
export function docIsGenerated(relativePath: string): boolean {
	return GENERATED.has(relativePath);
}

/**
 * Recherche dans le titre, le chemin et le texte des docs publiées (Q3 du 2026-12-08) : la carte
 * comprise. Les textes sont chargés une fois par instance du serveur.
 */
export async function searchPublishedDocs(query: string): Promise<SearchOutcome> {
	return searchDocs(await loadPublishedTexts(), query);
}

/** Le texte de toutes les docs publiées, chargé une fois par instance du serveur. */
function loadPublishedTexts(): Promise<SearchableDoc[]> {
	publishedTexts ??= Promise.all(
		DOC_INDEX.map(async ({ key, title }) => ({ key, title, content: await DOC_LOADERS[key]() }))
	).catch((cause: unknown) => {
		publishedTexts = null;
		throw cause;
	});
	return publishedTexts;
}

/** Les listes « Ce qu'on pourrait améliorer » des docs publiées, par rubrique. */
export async function publishedImprovements(): Promise<DocImprovementCategory[]> {
	const texts = new Map((await loadPublishedTexts()).map(({ key, content }) => [key, content]));
	return improvementsByCategory(DOC_INDEX, texts);
}

/**
 * Les listes « Ce qu'on pourrait améliorer » des docs de `index` dont le texte (`texts`) en a une,
 * par rubrique puis par doc, dans l'ordre de l'accueil ; rubriques sans liste absentes.
 */
export function improvementsByCategory(
	index: readonly DocIndexEntry[],
	texts: ReadonlyMap<string, string>
): DocImprovementCategory[] {
	return docCategories(index).flatMap(({ slug, name, icon, docs }) => {
		const improvements = docs.flatMap(({ key, title }) => {
			const text = texts.get(key);
			const markdown = text === undefined ? null : docImprovements(splitFrontmatter(text).body);
			return markdown === null ? [] : [{ key, title, markdown }];
		});
		return improvements.length === 0 ? [] : [{ slug, name, icon, docs: improvements }];
	});
}

/**
 * « À revérifier » (`DOC_A_REVERIFIER`) avec le titre de chaque doc ; une doc qui n'est plus
 * publiée est écartée. `null` : indisponible.
 */
export function docsToReverify(
	state: DocReverifyState | null = DOC_A_REVERIFIER,
	index: readonly DocIndexEntry[] = DOC_INDEX
): DocsToReverify | null {
	if (state === null) return null;
	const titles = new Map(index.map(({ key, title }) => [key, title]));
	return {
		source: state.source,
		calculeLe: state.calculeLe,
		docs: state.docs.flatMap(({ doc, verifie, count }) => {
			const title = titles.get(doc);
			return title === undefined ? [] : [{ key: doc, title, verifie, count }];
		})
	};
}

/**
 * Ce que désigne une adresse de la page (`systeme/auth`, `systeme/python/`) parmi les
 * docs `keys` : la doc (`.md` ajouté), le README d'un dossier, ou la liste d'un dossier
 * qui n'en a pas. La racine (`''`) est l'accueil de la page, pas une doc.
 */
export function resolveDocPath(path: string, keys: readonly string[]): ResolvedDocPath | null {
	const clean = posix.normalize(path).replace(/\/$/, '');
	if (clean === '' || clean === '.' || clean.startsWith('..')) return null;

	const asDoc = clean.endsWith('.md') ? clean : `${clean}.md`;
	if (keys.includes(asDoc)) return { kind: 'doc', file: asDoc };
	const readme = `${clean}/README.md`;
	if (keys.includes(readme)) return { kind: 'doc', file: readme };

	const files = keys.filter((key) => key.startsWith(`${clean}/`)).sort();
	return files.length > 0 ? { kind: 'dossier', dir: clean, files } : null;
}

/**
 * Les docs publiées `index`, rangées par rubrique (`rubrique:` de leur en-tête), dans l'ordre de
 * `DOC_RUBRIQUES` ; une rubrique sans doc est absente. La carte n'est dans aucune : elle est
 * jointe par un lien de l'accueil. Dans une rubrique, les docs suivent leur chemin : celles d'un
 * même dossier restent ensemble, son README en tête (`R` majuscule avant les minuscules).
 */
export function docCategories(index: readonly DocIndexEntry[] = DOC_INDEX): DocCategory[] {
	return DOC_RUBRIQUES.flatMap(({ slug, name, hint, icon }) => {
		const docs = index
			.filter((entry) => entry.rubrique === slug)
			.map(({ key, title, summary }) => ({ key, title, summary }))
			.sort((a, b) => (a.key < b.key ? -1 : a.key > b.key ? 1 : 0));
		return docs.length === 0 ? [] : [{ slug, name, hint, icon, docs }];
	});
}
