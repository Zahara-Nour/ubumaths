import { Marked, type Token, type Tokens, type TokensList } from 'marked';
import hljs from 'highlight.js';
import { posix } from 'node:path';
import { resolveDocImageKey, splitFrontmatter, type DocFrontmatter } from './doc-index.ts';

export { splitFrontmatter, type DocFrontmatter };

// Types

export interface TableOfContentsItem {
	id: string;
	text: string;
	level: number;
}

export interface ParsedDocument {
	/** Tout le texte, sauf le titre et la section « En clair » (la partie technique). */
	html: string;
	/** Texte de la section `## En clair`, sans son titre ; `null` sans section, ou vide. */
	enClair: string | null;
	title: string;
	toc: TableOfContentsItem[];
	frontmatter: DocFrontmatter;
}

// Constantes

/** Adresse de la page Documentation de l'admin. */
export const DOCS_BASE_URL = '/dashboard/admin/docs';

/** Un lien vers un fichier hors des docs embarquées s'ouvre sur GitHub (dépôt public). */
const REPO_BLOB_URL = 'https://github.com/Zahara-Nour/ubumaths/blob/main';
const REPO_TREE_URL = 'https://github.com/Zahara-Nour/ubumaths/tree/main';

/** Titre de la section écrite pour David (chantier doc-en-clair). */
const EN_CLAIR_TITLE = 'En clair';

/** `https:`, `mailto:`… : une adresse complète, laissée telle quelle. */
const URL_SCHEME = /^[a-z][a-z0-9+.-]*:/i;

const HTML_ENTITIES: Record<string, string> = {
	'&amp;': '&',
	'&lt;': '<',
	'&gt;': '>',
	'&quot;': '"',
	'&#39;': "'"
};

// Functions

/**
 * Où mène un lien écrit dans la doc `docPath` (chemin sous `docs/`). Les liens des docs
 * sont relatifs à leur dossier, comme sur GitHub : `atelier.md` lu depuis `systeme/`
 * est `systeme/atelier.md`. Une doc publiée (`published`), ou un dossier qui en contient,
 * → la page Documentation ; tout autre fichier du dépôt (doc non publiée comprise) → GitHub.
 */
export function resolveDocHref(
	href: string,
	docPath: string,
	published: ReadonlySet<string>
): string {
	if (URL_SCHEME.test(href) || href.startsWith('#') || href.startsWith('/')) return href;

	// `chemin?requête#ancre` : la requête et l'ancre suivent la cible résolue
	const suffixIndex = href.search(/[?#]/);
	const target = suffixIndex === -1 ? href : href.slice(0, suffixIndex);
	const anchor = suffixIndex === -1 ? '' : href.slice(suffixIndex);
	if (target === '') return anchor;

	const fromRepo = posix.normalize(posix.join('docs', posix.dirname(docPath), target));
	// Hors du dépôt : rien à quoi mener
	if (fromRepo.startsWith('../')) return href;
	if (fromRepo !== 'docs' && !fromRepo.startsWith('docs/')) {
		return `${REPO_BLOB_URL}/${fromRepo}${anchor}`;
	}

	const inDocs = fromRepo.replace(/^docs\/?/, '').replace(/\/$/, '');
	// Sans extension (`../pratiques`, `python/`) : un dossier, montré par la page
	const isFolder = target.endsWith('/') || !posix.basename(inDocs).includes('.');
	if (inDocs === '') return `${DOCS_BASE_URL}${anchor}`;
	if (isFolder) {
		const hasPublished = [...published].some((key) => key.startsWith(`${inDocs}/`));
		return hasPublished
			? `${DOCS_BASE_URL}/${inDocs}${anchor}`
			: `${REPO_TREE_URL}/docs/${inDocs}${anchor}`;
	}
	if (!published.has(inDocs)) return `${REPO_BLOB_URL}/docs/${inDocs}${anchor}`;

	const page = inDocs.replace(/\.md$/, '');
	return page === 'README' ? `${DOCS_BASE_URL}${anchor}` : `${DOCS_BASE_URL}/${page}${anchor}`;
}

/**
 * Ancre d'un titre, comme GitHub la calcule : minuscules, ponctuation retirée (accents
 * gardés), un tiret par espace. Les liens `fichier.md#ancre` des docs sont écrits ainsi.
 */
export function githubSlug(text: string): string {
	return text
		.trim()
		.toLowerCase()
		.replace(/[^\p{L}\p{M}\p{N}\s_-]/gu, '')
		.replace(/\s/g, '-');
}

function htmlToText(html: string): string {
	return html
		.replace(/<[^>]*>/g, '')
		.replace(/&(amp|lt|gt|quot|#39);/g, (entity) => HTML_ENTITIES[entity] ?? entity);
}

function escapeHtml(text: string): string {
	return text
		.replace(/&/g, '&amp;')
		.replace(/</g, '&lt;')
		.replace(/>/g, '&gt;')
		.replace(/"/g, '&quot;');
}

/**
 * Les jetons de la section `## En clair` (sans son titre) et les autres, dans l'ordre du
 * fichier : avant, section, après. Sans section : tout est « avant ».
 */
function splitEnClair(tokens: TokensList): { before: Token[]; enClair: Token[]; after: Token[] } {
	const isH2 = (token: Token): token is Tokens.Heading =>
		token.type === 'heading' && token.depth <= 2;
	const start = tokens.findIndex(
		(token) => isH2(token) && token.depth === 2 && token.text.trim() === EN_CLAIR_TITLE
	);
	if (start === -1) return { before: [...tokens], enClair: [], after: [] };
	const next = tokens.findIndex((token, i) => i > start && isH2(token));
	const end = next === -1 ? tokens.length : next;
	return {
		before: tokens.slice(0, start),
		enClair: tokens.slice(start + 1, end),
		after: tokens.slice(end)
	};
}

/**
 * Rend une doc de `docs/` (`docPath` : chemin sous `docs/`) : HTML sans son titre, titre,
 * sommaire et en-tête YAML à part ; la section « En clair » rendue à part (chantier
 * doc-en-clair). Une instance de `marked` par appel : les liens et les images se résolvent
 * depuis le dossier de CETTE doc ; un lien vers la page si sa cible est publiée (`published`),
 * une image par son adresse servie (`images`, chemin sous `docs/` → adresse), sinon un lien.
 */
export async function parseMarkdown(
	content: string,
	docPath: string,
	published: ReadonlySet<string>,
	images: ReadonlyMap<string, string> = new Map()
): Promise<ParsedDocument> {
	const { frontmatter, body } = splitFrontmatter(content);
	const toc: TableOfContentsItem[] = [];
	const usedIds = new Set<string>();
	let title: string | null = null;
	// Le sommaire ne liste que la partie technique
	let collectToc = true;

	const marked = new Marked({
		gfm: true,
		// Les docs sont coupées à ~110 colonnes par prettier : un retour à la ligne
		// ne coupe pas le paragraphe
		breaks: false,
		renderer: {
			heading({ tokens, depth }: Tokens.Heading) {
				const inner = this.parser.parseInline(tokens);
				const text = htmlToText(inner)
					.replace(/[\p{Extended_Pictographic}\u{FE0F}\u{200D}]/gu, '')
					.trim();
				const base = githubSlug(text);
				// Le premier titre de niveau 1 est le titre de la page, affiché par elle ;
				// son ancre reste prise, comme sur GitHub
				if (depth === 1 && title === null) {
					title = text;
					usedIds.add(base);
					return '';
				}

				let id = base;
				for (let counter = 1; usedIds.has(id); counter++) id = `${base}-${counter}`;
				usedIds.add(id);
				if (depth >= 2 && collectToc) toc.push({ id, text, level: depth });

				return `<h${depth} id="${escapeHtml(id)}">${inner}</h${depth}>\n`;
			},
			image({ href, text }: Tokens.Image) {
				const key = resolveDocImageKey(href, docPath);
				const src = key === null ? undefined : images.get(key);
				if (src === undefined) {
					// Pas embarquée : un lien vers le fichier, jamais une image cassée ni externe
					const target = encodeURI(resolveDocHref(href, docPath, published));
					return `<a href="${escapeHtml(target)}">${escapeHtml(text)}</a>`;
				}
				// Dans un bouton : la page Documentation l'ouvre en grand (DocArticle.svelte)
				const label = escapeHtml(text ? `Agrandir l’image : ${text}` : 'Agrandir l’image');
				const img = `<img src="${escapeHtml(src)}" alt="${escapeHtml(text)}" loading="lazy" />`;
				return `<button type="button" class="doc-image-zoom" aria-label="${label}">${img}</button>`;
			},
			code({ text, lang }: Tokens.Code) {
				const language = lang?.trim().split(/\s+/)[0];
				if (language && hljs.getLanguage(language)) {
					const highlighted = hljs.highlight(text, { language }).value;
					return `<pre><code class="hljs language-${escapeHtml(language)}">${highlighted}</code></pre>\n`;
				}
				return `<pre><code class="hljs">${escapeHtml(text)}</code></pre>\n`;
			}
		}
	});

	const tokens = marked.lexer(body);
	marked.walkTokens(tokens, (token) => {
		if (token.type === 'link') token.href = resolveDocHref(token.href, docPath, published);
	});
	// Les liens de référence (`[a][1]`) sont rangés sur la liste entière : chaque morceau les garde
	const render = (part: Token[]) => marked.parser(Object.assign(part, { links: tokens.links }));

	const parts = splitEnClair(tokens);
	const before = render(parts.before);
	collectToc = false;
	const enClair = render(parts.enClair);
	collectToc = true;
	const after = render(parts.after);

	return {
		html: before + after,
		enClair: enClair.trim() === '' ? null : enClair,
		title: title ?? posix.basename(docPath, '.md'),
		toc,
		frontmatter
	};
}
