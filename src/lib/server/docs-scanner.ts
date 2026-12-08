import type { DocumentMetadata } from './markdown-parser';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/docs-scanner');

export interface DocCategory {
	name: string;
	icon: string;
	path: string;
	docs: DocumentMetadata[];
}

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

/** Les docs embarquées, rangées par rubrique (premier dossier de `docs/`). */
export async function scanDocumentation(): Promise<DocCategory[]> {
	const byCategory = new Map<string, DocumentMetadata[]>();

	for (const [key, load] of Object.entries(DOC_FILES)) {
		const [categoryName, ...rest] = key.slice(DOCS_PREFIX.length).split('/');
		// Les fichiers à la racine de `docs/` (README.md) ne sont dans aucune rubrique.
		if (rest.length === 0) continue;
		const docPath = rest.join('/');
		try {
			const content = await load();
			const docs = byCategory.get(categoryName) ?? [];
			docs.push(extractQuickMetadata(content, categoryName, docPath));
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
function sortDocs(docs: DocumentMetadata[]): DocumentMetadata[] {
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

/**
 * Quick metadata extraction without full parsing
 */
function extractQuickMetadata(content: string, category: string, path: string): DocumentMetadata {
	// Extract title - prefer ## heading over # if first is a filename
	const h1Match = content.match(/^#\s+(.+)$/m);
	const h1Title = h1Match ? h1Match[1].replace(/\p{Emoji}/gu, '').trim() : null;

	// If H1 looks like a filename (contains .md or _), try to find a better H2
	let title = h1Title || path.replace('.md', '');
	if (h1Title && (h1Title.includes('.md') || h1Title.includes('_'))) {
		const h2Match = content.match(/^##\s+(.+)$/m);
		if (h2Match) {
			title = h2Match[1].replace(/\p{Emoji}/gu, '').trim();
		}
	}

	// Extract status
	const statusMatch = content.match(/\*\*Status\*\*\s*:\s*(.+)/);
	const status = statusMatch ? statusMatch[1].trim() : undefined;

	// Extract last updated
	const dateMatch = content.match(/\*\*(?:Last Updated|Dernière mise à jour)\*\*\s*:\s*(.+)/i);
	const lastUpdated = dateMatch ? dateMatch[1].trim() : undefined;

	return {
		path,
		title,
		category: category.charAt(0).toUpperCase() + category.slice(1),
		status,
		lastUpdated
	};
}

/** Le texte d'une doc d'une rubrique ; erreur si elle n'est pas embarquée. */
export async function getDocumentContent(categoryPath: string, docPath: string): Promise<string> {
	const content = await readDocFile(`${categoryPath}/${docPath}`);
	if (content === null) throw new Error(`Document not found: ${categoryPath}/${docPath}`);
	return content;
}
