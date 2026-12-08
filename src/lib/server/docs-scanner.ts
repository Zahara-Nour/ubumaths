import { posix } from 'node:path';
import { splitFrontmatter } from './markdown-parser.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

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

const logger = createServerLogger('server/docs-scanner');

/** Navigation déjà lue (`scanDocumentation`). */
let scanned: Promise<DocCategory[]> | null = null;

/**
 * Les `.md` de `docs/`, embarqués dans le code serveur et chargés à la demande.
 * Pas de lecture sur le disque : un chemin `join(process.cwd(), 'docs')` faisait
 * embarquer TOUT `docs/` dans la fonction Vercel (images, JSON, scripts : ~135 Mo
 * inutiles), qui a dépassé 250 Mo à la v0.133.0 (2026-12-08).
 */
const DOC_FILES = import.meta.glob<string>('/docs/**/*.md', {
	query: '?raw',
	import: 'default'
});

const DOCS_PREFIX = '/docs/';

/** Les `.md` embarqués, en chemins sous `docs/` (`systeme/atelier.md`). */
export const DOC_KEYS: readonly string[] = Object.keys(DOC_FILES).map((key) =>
	key.slice(DOCS_PREFIX.length)
);

/**
 * Rubriques connues : les dossiers de `docs/` (README de `docs/`), dans
 * l'ordre de la barre de navigation. Un autre dossier vient après, sous son nom.
 */
const CATEGORY_CONFIG: Record<string, { name: string; icon: string; order: number }> = {
	systeme: { name: 'Système', icon: '🏗️', order: 1 },
	pratiques: { name: 'Pratiques', icon: '🛠️', order: 2 },
	adr: { name: 'Décisions (ADR)', icon: '📜', order: 3 },
	wip: { name: 'Chantiers en cours', icon: '🚧', order: 4 },
	archive: { name: 'Archives', icon: '📦', order: 5 }
};

const DEFAULT_CATEGORY_ORDER = 99;

// Functions

/**
 * Le texte d'un `.md` de `docs/` (`systeme/atelier.md`, `README.md`), ou `null`.
 * Seuls les fichiers embarqués se lisent : un chemin avec `..` n'en est pas un
 * (finding M7, lecture hors de `docs/`).
 */
export async function readDocFile(relativePath: string): Promise<string | null> {
	const load = DOC_FILES[DOCS_PREFIX + relativePath];
	return load === undefined ? null : await load();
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
 * Les docs embarquées, rangées par rubrique (premier dossier de `docs/`). Elles ne
 * changent pas pendant la vie du serveur : lues une fois, gardées en mémoire.
 */
export function scanDocumentation(): Promise<DocCategory[]> {
	scanned ??= scanAllDocs().catch((error: unknown) => {
		scanned = null;
		throw error;
	});
	return scanned;
}

async function scanAllDocs(): Promise<DocCategory[]> {
	const byCategory = new Map<string, DocEntry[]>();

	for (const key of DOC_KEYS) {
		const [categoryName, ...rest] = key.split('/');
		// Les fichiers à la racine de `docs/` (README.md) ne sont dans aucune rubrique.
		if (rest.length === 0) continue;
		const docPath = rest.join('/');
		try {
			const content = await DOC_FILES[DOCS_PREFIX + key]();
			const docs = byCategory.get(categoryName) ?? [];
			docs.push({ path: docPath, title: docTitle(content, docPath) });
			byCategory.set(categoryName, docs);
		} catch (error) {
			logger.error(`Error reading ${key}:`, error);
		}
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

/** Titre d'une doc : son premier titre de niveau 1, sinon le nom du fichier. */
function docTitle(content: string, path: string): string {
	const h1 = splitFrontmatter(content).body.match(/^#\s+(.+)$/m);
	const title = h1?.[1].replace(/\p{Extended_Pictographic}/gu, '').trim();
	return title || posix.basename(path, '.md');
}
