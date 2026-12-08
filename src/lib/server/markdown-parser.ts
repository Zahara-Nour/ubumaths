import { Marked, type Tokens } from 'marked';
import hljs from 'highlight.js';
import { posix } from 'node:path';

// Types

/** En-tête YAML d'une doc : le code qu'elle décrit et sa date de revérification complète. */
export interface DocFrontmatter {
	couvre: string[];
	verifie: string | null;
}

export interface TableOfContentsItem {
	id: string;
	text: string;
	level: number;
}

export interface ParsedDocument {
	html: string;
	title: string;
	toc: TableOfContentsItem[];
	frontmatter: DocFrontmatter;
}

// Constantes

/** Adresse de la page Documentation de l'admin. */
export const DOCS_BASE_URL = '/dashboard/admin/docs';

/** Un lien vers un fichier hors des docs embarquées s'ouvre sur GitHub (dépôt public). */
const REPO_BLOB_URL = 'https://github.com/Zahara-Nour/ubumaths/blob/main';

const FRONTMATTER = /^---\n([\s\S]*?)\n---[ \t]*(?:\n|$)/;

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

/** Sépare l'en-tête YAML (`couvre:`, `verifie:`) du texte de la doc. */
export function splitFrontmatter(content: string): { frontmatter: DocFrontmatter; body: string } {
	const frontmatter: DocFrontmatter = { couvre: [], verifie: null };
	const match = content.match(FRONTMATTER);
	if (!match) return { frontmatter, body: content };

	let inCouvre = false;
	for (const line of match[1].split('\n')) {
		const key = line.match(/^(\w+):\s*(.*)$/);
		if (key) {
			const [, name, value] = key;
			inCouvre = name === 'couvre' && value === '';
			if (name === 'couvre' && value.startsWith('[')) {
				frontmatter.couvre = value
					.replace(/^\[|\]$/g, '')
					.split(',')
					.map(unquote)
					.filter((item) => item.length > 0);
			}
			if (name === 'verifie') frontmatter.verifie = unquote(value) || null;
			continue;
		}
		const item = line.match(/^\s+-\s+(.+)$/);
		if (inCouvre && item) frontmatter.couvre.push(unquote(item[1]));
	}
	return { frontmatter, body: content.slice(match[0].length) };
}

function unquote(text: string): string {
	return text.trim().replace(/^(['"])(.*)\1$/, '$2');
}

/**
 * Où mène un lien écrit dans la doc `docPath` (chemin sous `docs/`). Les liens des docs
 * sont relatifs à leur dossier, comme sur GitHub : `atelier.md` lu depuis `systeme/`
 * est `systeme/atelier.md`. Un `.md` ou un dossier de `docs/` → la page Documentation ;
 * tout autre fichier du dépôt → GitHub.
 */
export function resolveDocHref(href: string, docPath: string): string {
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
	if (isFolder || inDocs === '') {
		return `${DOCS_BASE_URL}${inDocs ? `/${inDocs}` : ''}${anchor}`;
	}
	if (!inDocs.endsWith('.md')) return `${REPO_BLOB_URL}/docs/${inDocs}${anchor}`;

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
 * Rend une doc de `docs/` (`docPath` : chemin sous `docs/`) : HTML sans son titre, titre,
 * sommaire et en-tête YAML à part. Une instance de `marked` par appel : les liens se résolvent
 * depuis le dossier de CETTE doc.
 */
export async function parseMarkdown(content: string, docPath: string): Promise<ParsedDocument> {
	const { frontmatter, body } = splitFrontmatter(content);
	const toc: TableOfContentsItem[] = [];
	const usedIds = new Set<string>();
	let title: string | null = null;

	const marked = new Marked({
		gfm: true,
		// Les docs sont coupées à ~110 colonnes par prettier : un retour à la ligne
		// ne coupe pas le paragraphe
		breaks: false,
		walkTokens(token) {
			if (token.type === 'link') token.href = resolveDocHref(token.href, docPath);
		},
		renderer: {
			heading({ tokens, depth }: Tokens.Heading) {
				const inner = this.parser.parseInline(tokens);
				const text = htmlToText(inner)
					.replace(/\p{Extended_Pictographic}/gu, '')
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
				if (depth >= 2) toc.push({ id, text, level: depth });

				return `<h${depth} id="${escapeHtml(id)}">${inner}</h${depth}>\n`;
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

	const html = await marked.parse(body);
	return {
		html,
		title: title ?? posix.basename(docPath, '.md'),
		toc,
		frontmatter
	};
}
