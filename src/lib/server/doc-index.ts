/**
 * Docs publiées sur la page Documentation de l'admin : lesquelles, sous quel titre, revérifiées
 * quand. Module SANS dépendance (ni alias `#lib`, ni `marked`) : le plugin Vite
 * `scripts/docs-index/plugin.ts` le lit au build pour produire `virtual:docs-index`.
 *
 * Règle (chantier page-documentation, décisions du 2026-12-08) : seules la carte (`README.md`),
 * `systeme/`, `pratiques/` et `adr/` sont embarquées ; une doc de `systeme/` ou de `pratiques/`
 * n'est publiée qu'une fois revérifiée contre le code (`verifie:` dans son en-tête) ; une ADR
 * l'est toujours (une décision a un statut, elle ne se revérifie pas). Une doc générée depuis le
 * code (`GENERATED_DOCS`) est publiée d'office : elle est juste par construction (décision du
 * 2026-12-13).
 *
 * Rangement (chantier accueil-doc, décisions du 2026-12-20) : chaque doc publiée de `systeme/` et
 * de `pratiques/` porte `rubrique: <slug>` dans son en-tête (`DOC_RUBRIQUES`) ; sans rubrique, ou
 * avec une rubrique inconnue, l'index échoue en nommant la doc (test et build rouges). Une ADR va
 * d'office dans « Décisions » ; la carte n'est dans aucune rubrique.
 */
import { posix } from 'node:path';

// Types

/** En-tête YAML d'une doc : le code qu'elle décrit, sa date de revérification, sa rubrique. */
export interface DocFrontmatter {
	couvre: string[];
	verifie: string | null;
	rubrique: string | null;
}

/** Une doc dont le code a changé depuis sa revérification (`pnpm docs:a-reverifier`). */
export interface DocReverifyLine {
	/** Chemin sous `docs/` (`systeme/atelier.md`). */
	doc: string;
	/** AAAA-MM-JJ */
	verifie: string;
	/** Nombre de fichiers de son `couvre:` modifiés depuis. */
	count: number;
}

/**
 * La liste « À revérifier » de la page : calculée sur l'historique complet (`historique`), ou lue
 * dans le fichier écrit au moment de la version (`version`) ; cf. `scripts/docs-index/a-reverifier.ts`.
 */
export interface DocReverifyState {
	source: 'historique' | 'version';
	/** AAAA-MM-JJ */
	calculeLe: string;
	docs: DocReverifyLine[];
}

/** Une rubrique de la page Documentation, dans l'ordre d'affichage. */
export interface DocRubrique {
	slug: string;
	name: string;
	/** Ce qu'on y trouve, en quelques mots (affiché sous le nom), ou `null`. */
	hint: string | null;
	icon: string;
}

export type DocRubriqueSlug = (typeof DOC_RUBRIQUES)[number]['slug'];

/** Une doc publiée : chemin sous `docs/`, titre, date de revérification (`null` : carte, ADR). */
export interface DocIndexEntry {
	key: string;
	title: string;
	verifie: string | null;
	/** Rubrique de la page ; `null` pour la carte seulement. */
	rubrique: DocRubriqueSlug | null;
	/** Une ligne tirée de « Ce que ça fait » (`docSummary`), ou `null`. */
	summary: string | null;
	/** Générée depuis le code (`GENERATED_DOCS`) : publiée sans `verifie:`. */
	generated?: true;
}

// Constantes

/**
 * Les rubriques, dans l'ordre de l'accueil et du menu (décision 5 du 2026-12-20 ; RGPD à part et
 * « Pour commencer » en tête, avec la carte des fonctionnalités seule, le 2026-12-21).
 */
export const DOC_RUBRIQUES = [
	{ slug: 'pour-commencer', name: 'Pour commencer', hint: null, icon: '🧭' },
	{ slug: 'eleves', name: 'Élèves et classes', hint: null, icon: '🎓' },
	{
		slug: 'rgpd',
		name: 'Données personnelles (RGPD)',
		hint: 'registres, consentement, violations',
		icon: '🔒'
	},
	{
		slug: 'contenus',
		name: 'Contenus',
		hint: 'questions, exercices, cours, fiches',
		icon: '📚'
	},
	{ slug: 'jeux', name: 'Jeux et motivation', hint: null, icon: '🎲' },
	{
		slug: 'outils',
		name: 'Outils de maths',
		hint: 'calculatrice, géométrie, Python…',
		icon: '🧮'
	},
	{ slug: 'site-public', name: 'Le site public', hint: null, icon: '🌐' },
	{ slug: 'sous-le-capot', name: 'Sous le capot', hint: 'base, serveur, connexion', icon: '⚙️' },
	{ slug: 'claude', name: 'Comment Claude travaille', hint: null, icon: '🤖' },
	{ slug: 'decisions', name: 'Décisions', hint: 'ADR', icon: '📜' }
] as const satisfies readonly DocRubrique[];

const RUBRIQUE_SLUGS: readonly string[] = DOC_RUBRIQUES.map((rubrique) => rubrique.slug);

/** Une ligne de résumé au plus ainsi longue (points de suspension compris). */
const SUMMARY_MAX_LENGTH = 160;

/** Dossiers de `docs/` embarqués, en plus de la carte. */
export const EMBEDDED_DIRS = ['systeme', 'pratiques', 'adr'] as const;

/** Dossiers dont une doc n'est publiée qu'avec `verifie:`. */
const VERIFIED_ONLY_DIRS: readonly string[] = ['systeme', 'pratiques'];

/**
 * Docs produites par un script, jamais à la main : `base-de-donnees-tables.md` vient de
 * `scripts/generate-db-doc.ts` (`pnpm db:types`), et la CI vérifie qu'elle suit les migrations.
 */
const GENERATED_DOCS: readonly string[] = ['systeme/base-de-donnees-tables.md'];

/** Rubrique d'une doc générée : son en-tête est écrit par le script, pas à la main. */
const GENERATED_RUBRIQUES: Readonly<Record<string, DocRubriqueSlug>> = {
	'systeme/base-de-donnees-tables.md': 'sous-le-capot'
};

/**
 * Formats d'image embarqués (chantier doc-en-clair). Pas de SVG : ouvert seul à son adresse,
 * il peut porter du script sur l'origine du site.
 */
const IMAGE_EXTENSIONS: readonly string[] = ['.png', '.jpg', '.jpeg', '.webp', '.avif', '.gif'];

/** `https:`, `data:`… : une adresse complète, jamais embarquée. */
const URL_SCHEME = /^[a-z][a-z0-9+.-]*:/i;

const MAP_KEY = 'README.md';

const FRONTMATTER = /^---\n([\s\S]*?)\n---[ \t]*(?:\n|$)/;

// Functions

/** La carte, ou une doc de `systeme/`, `pratiques/` ou `adr/` (chemin sous `docs/`). */
export function isEmbeddedDoc(key: string): boolean {
	if (key === MAP_KEY) return true;
	const [dir, ...rest] = key.split('/');
	return (
		rest.length > 0 && key.endsWith('.md') && (EMBEDDED_DIRS as readonly string[]).includes(dir)
	);
}

/**
 * Chemin sous `docs/` de l'image `href` écrite dans la doc `docPath` (relatif à son dossier,
 * comme sur GitHub), si elle peut être embarquée : format d'image, dans `systeme/`,
 * `pratiques/` ou `adr/`. Sinon `null` (adresse externe ou absolue, SVG, ailleurs).
 */
export function resolveDocImageKey(href: string, docPath: string): string | null {
	if (URL_SCHEME.test(href) || href.startsWith('/') || href.startsWith('#')) return null;
	let target: string;
	try {
		// `c%20d.png` : le fichier s'appelle `c d.png`
		target = decodeURIComponent(href.replace(/[?#].*$/, ''));
	} catch {
		return null;
	}
	const key = posix.normalize(posix.join(posix.dirname(docPath), target));
	const [dir, ...rest] = key.split('/');
	const extension = posix.extname(key).toLowerCase();
	const inEmbeddedDir = rest.length > 0 && (EMBEDDED_DIRS as readonly string[]).includes(dir);
	return inEmbeddedDir && IMAGE_EXTENSIONS.includes(extension) ? key : null;
}

/** Embarquée, et revérifiée si son dossier l'exige. */
function isPublished(key: string, frontmatter: DocFrontmatter): boolean {
	if (!isEmbeddedDoc(key)) return false;
	const dir = key.split('/')[0];
	return (
		!VERIFIED_ONLY_DIRS.includes(dir) ||
		frontmatter.verifie !== null ||
		GENERATED_DOCS.includes(key)
	);
}

/** Sépare l'en-tête YAML (`couvre:`, `verifie:`) du texte de la doc. */
export function splitFrontmatter(content: string): { frontmatter: DocFrontmatter; body: string } {
	const frontmatter: DocFrontmatter = { couvre: [], verifie: null, rubrique: null };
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
			if (name === 'rubrique') frontmatter.rubrique = unquote(value) || null;
			continue;
		}
		const item = line.match(/^\s+-\s+(.+)$/);
		if (inCouvre && item) frontmatter.couvre.push(unquote(item[1]));
	}
	// Un chemin écrit deux fois ne compte qu'une : le doublon cassait la page de la doc (L197)
	frontmatter.couvre = [...new Set(frontmatter.couvre)];
	return { frontmatter, body: content.slice(match[0].length) };
}

function unquote(text: string): string {
	return text.trim().replace(/^(['"])(.*)\1$/, '$2');
}

/** Titre d'une doc : son premier titre de niveau 1 sans pictogramme, sinon le nom du fichier. */
export function docTitle(body: string, key: string): string {
	const h1 = body.match(/^#\s+(.+)$/m);
	const title = h1?.[1].replace(/[\p{Extended_Pictographic}\u{FE0F}\u{200D}]/gu, '').trim();
	return title || posix.basename(key, '.md');
}

const isRubriqueSlug = (value: string | null): value is DocRubriqueSlug =>
	value !== null && RUBRIQUE_SLUGS.includes(value);

/**
 * La rubrique d'une doc publiée : « Décisions » pour une ADR, aucune pour la carte, sinon celle de
 * son en-tête. Une doc de `systeme/` ou de `pratiques/` sans rubrique connue : un message d'erreur.
 */
function rubriqueOf(
	key: string,
	frontmatter: DocFrontmatter
): { rubrique: DocRubriqueSlug | null } | { error: string } {
	if (key === MAP_KEY) return { rubrique: null };
	if (key.startsWith('adr/')) return { rubrique: 'decisions' };
	if (Object.hasOwn(GENERATED_RUBRIQUES, key)) return { rubrique: GENERATED_RUBRIQUES[key] };
	const { rubrique } = frontmatter;
	if (isRubriqueSlug(rubrique)) return { rubrique };
	return {
		error:
			rubrique === null
				? `docs/${key} : publiée sans rubrique (ajouter « rubrique: » dans son en-tête)`
				: `docs/${key} : rubrique inconnue « ${rubrique} »`
	};
}

/**
 * L'index des docs publiées parmi `files` (chemins sous `docs/`), trié par chemin. Lève une erreur
 * qui nomme toutes les docs publiées sans rubrique connue.
 */
export function buildDocIndex(files: Iterable<{ key: string; content: string }>): DocIndexEntry[] {
	const index: DocIndexEntry[] = [];
	const errors: string[] = [];
	for (const { key, content } of files) {
		const { frontmatter, body } = splitFrontmatter(content);
		if (!isPublished(key, frontmatter)) continue;
		const placed = rubriqueOf(key, frontmatter);
		if ('error' in placed) {
			errors.push(placed.error);
			continue;
		}
		const entry: DocIndexEntry = {
			key,
			title: docTitle(body, key),
			verifie: frontmatter.verifie,
			rubrique: placed.rubrique,
			summary: docSummary(body)
		};
		if (GENERATED_DOCS.includes(key)) entry.generated = true;
		index.push(entry);
	}
	if (errors.length > 0) {
		throw new Error(
			`Docs publiées mal rangées (rubriques : ${RUBRIQUE_SLUGS.join(', ')}) :\n- ${errors.sort().join('\n- ')}`
		);
	}
	return index.sort((a, b) => (a.key < b.key ? -1 : a.key > b.key ? 1 : 0));
}

/**
 * Le texte d'une section (`### Ce que ça fait`), sans son titre, jusqu'au titre suivant de même
 * niveau ou de niveau supérieur ; `null` si elle manque ou est vide. Un titre dans un bloc de
 * code ne compte pas.
 */
function sectionText(body: string, title: RegExp): string | null {
	const lines = body.split('\n');
	let level = 0;
	let inCode = false;
	const kept: string[] = [];
	for (const line of lines) {
		if (/^\s*(```|~~~)/.test(line)) inCode = !inCode;
		const heading = inCode ? null : line.match(/^(#{1,6})\s+(.*?)\s*$/);
		if (level === 0) {
			if (heading && title.test(heading[2])) level = heading[1].length;
			continue;
		}
		if (heading && heading[1].length <= level) break;
		kept.push(line);
	}
	const text = kept.join('\n').trim();
	return text === '' ? null : text;
}

/** Du markdown d'une ligne en texte simple : liens, gras, italique et code sans leurs marques. */
function plainText(markdown: string): string {
	return markdown
		.replace(/!?\[([^\]]*)\]\([^)]*\)/g, '$1')
		.replace(/`([^`]*)`/g, '$1')
		.replace(/(\*\*|__)(.+?)\1/g, '$2')
		.replace(/(^|[\s(«'’])[*_](\S(?:.*?\S)?)[*_](?=[\s).,;:!?»]|$)/g, '$1$2')
		.replace(/\s+/g, ' ')
		.trim();
}

/** La première phrase de `text`, coupée au mot avec « … » au-delà de `SUMMARY_MAX_LENGTH`. */
function firstSentence(text: string): string {
	// Fin de phrase : « . », « ! », « ? » suivis d'une espace, ou « … » suivi d'une majuscule
	const end = text.search(/[.!?](?=\s|$)|…(?=\s+\p{Lu})/u);
	const sentence = end === -1 ? text : text.slice(0, end + 1);
	if (sentence.length <= SUMMARY_MAX_LENGTH) return sentence;
	const cut = sentence.slice(0, SUMMARY_MAX_LENGTH);
	const lastSpace = cut.lastIndexOf(' ');
	return `${(lastSpace > 0 ? cut.slice(0, lastSpace) : cut).replace(/[\s,;:–—«(-]+$/, '')}…`;
}

/**
 * Une ligne qui dit ce que fait la doc : la première phrase de « Ce que ça fait », à défaut du
 * premier paragraphe de « En clair », en texte simple ; `null` sans l'une ni l'autre.
 */
export function docSummary(body: string): string | null {
	for (const title of [/^Ce que (ça|ca) fait$/, /^En clair$/]) {
		const section = sectionText(body, title);
		const summary = section === null ? null : paragraphSummary(section);
		if (summary !== null) return summary;
	}
	return null;
}

/** La première phrase du premier paragraphe de `section`, ou `null` s'il commence par une liste. */
function paragraphSummary(section: string): string | null {
	// Le premier paragraphe, sans la liste qui le suit sans ligne vide
	const lines: string[] = [];
	for (const line of section.split('\n')) {
		if (line.trim() === '' || /^\s*(#|[-*+]\s|\d+[.)]\s|\||>|```|<)/.test(line)) break;
		lines.push(line);
	}
	const text = plainText(lines.join(' ')).replace(/\s*:$/, '…');
	return text === '' ? null : firstSentence(text);
}

/** Le markdown de la liste « Ce qu'on pourrait améliorer » d'une doc, sans son titre, ou `null`. */
export function docImprovements(body: string): string | null {
	return sectionText(body, /^Ce qu['’]on pourrait améliorer$/);
}
