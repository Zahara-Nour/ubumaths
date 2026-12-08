import { posix } from 'node:path';
import { DOC_INDEX, DOC_LOADERS } from 'virtual:docs-index';
import type { DocIndexEntry } from './doc-index.ts';

// Types

/** Une doc de la navigation : chemin dans sa rubrique, titre. */
export interface DocEntry {
	path: string;
	title: string;
}

export interface DocCategory {
	name: string;
	icon: string;
	path: string;
	docs: DocEntry[];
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

/** Date de revérification de chaque doc publiée qui en porte une. */
const VERIFIED_ON: ReadonlyMap<string, string> = new Map(
	DOC_INDEX.flatMap((entry) => (entry.verifie ? [[entry.key, entry.verifie] as const] : []))
);

/** Rubriques : les dossiers embarqués de `docs/`, dans l'ordre de la barre de navigation. */
const CATEGORY_CONFIG: Record<string, { name: string; icon: string; order: number }> = {
	systeme: { name: 'Système', icon: '🏗️', order: 1 },
	pratiques: { name: 'Pratiques', icon: '🛠️', order: 2 },
	adr: { name: 'Décisions (ADR)', icon: '📜', order: 3 }
};

const DEFAULT_CATEGORY_ORDER = 99;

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

/** Nom affiché d'une rubrique, d'après son dossier. */
export function docCategoryName(dirName: string): string {
	return CATEGORY_CONFIG[dirName]?.name ?? dirName.charAt(0).toUpperCase() + dirName.slice(1);
}

/** Rubriques connues d'abord, dans leur ordre ; les autres ensuite, par nom. */
export function orderDocCategories(categories: DocCategory[]): DocCategory[] {
	const order = (c: DocCategory) => CATEGORY_CONFIG[c.path]?.order ?? DEFAULT_CATEGORY_ORDER;
	return [...categories].sort((a, b) => order(a) - order(b) || a.path.localeCompare(b.path));
}

/** Minuscules, sans accents : « Données » et « donnees » se trouvent l'un l'autre. */
function normalizeForSearch(text: string): string {
	return text
		.normalize('NFD')
		.replace(/\p{Diacritic}/gu, '')
		.toLowerCase();
}

/**
 * Filtre de la recherche (V116) : garde les docs dont le titre ou le chemin
 * (`<rubrique>/<fichier>`) contient le texte cherché ; une rubrique sans doc
 * retenue disparaît. Sans texte, tout est gardé.
 */
export function filterDocCategories(
	categories: DocCategory[],
	query: string | null
): DocCategory[] {
	const needle = normalizeForSearch(query?.trim() ?? '');
	if (!needle) return categories;
	return categories
		.map((category) => ({
			...category,
			docs: category.docs.filter((doc) =>
				[doc.title, `${category.path}/${doc.path}`].some((text) =>
					normalizeForSearch(text).includes(needle)
				)
			)
		}))
		.filter((category) => category.docs.length > 0);
}

/**
 * Les docs publiées `index`, rangées par rubrique (premier dossier de `docs/`). La carte,
 * à la racine, n'est dans aucune rubrique : elle est l'accueil de la page.
 */
export function docCategories(index: readonly DocIndexEntry[] = DOC_INDEX): DocCategory[] {
	const byCategory = new Map<string, DocEntry[]>();
	for (const { key, title } of index) {
		const [categoryName, ...rest] = key.split('/');
		if (rest.length === 0) continue;
		const docs = byCategory.get(categoryName) ?? [];
		docs.push({ path: rest.join('/'), title });
		byCategory.set(categoryName, docs);
	}

	const categories = [...byCategory].map(([categoryName, docs]) => ({
		name: docCategoryName(categoryName),
		icon: CATEGORY_CONFIG[categoryName]?.icon ?? '📄',
		path: categoryName,
		docs: sortDocs(docs)
	}));
	return orderDocCategories(categories);
}

/** README d'abord, puis les moins profonds, puis par titre. */
function sortDocs(docs: DocEntry[]): DocEntry[] {
	return docs.sort((a, b) => {
		const aIsReadme = a.path.endsWith('README.md');
		const bIsReadme = b.path.endsWith('README.md');
		if (aIsReadme && !bIsReadme) return -1;
		if (!aIsReadme && bIsReadme) return 1;

		const aDepth = (a.path.match(/\//g) || []).length;
		const bDepth = (b.path.match(/\//g) || []).length;
		if (aDepth !== bDepth) return aDepth - bDepth;

		return a.title.localeCompare(b.title);
	});
}
