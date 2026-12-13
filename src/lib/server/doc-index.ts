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
 */
import { posix } from 'node:path';

// Types

/** En-tête YAML d'une doc : le code qu'elle décrit et sa date de revérification complète. */
export interface DocFrontmatter {
	couvre: string[];
	verifie: string | null;
}

/** Une doc publiée : chemin sous `docs/`, titre, date de revérification (`null` : carte, ADR). */
export interface DocIndexEntry {
	key: string;
	title: string;
	verifie: string | null;
	/** Générée depuis le code (`GENERATED_DOCS`) : publiée sans `verifie:`. */
	generated?: true;
}

// Constantes

/** Dossiers de `docs/` embarqués, en plus de la carte. */
export const EMBEDDED_DIRS = ['systeme', 'pratiques', 'adr'] as const;

/** Dossiers dont une doc n'est publiée qu'avec `verifie:`. */
const VERIFIED_ONLY_DIRS: readonly string[] = ['systeme', 'pratiques'];

/**
 * Docs produites par un script, jamais à la main : `base-de-donnees-tables.md` vient de
 * `scripts/generate-db-doc.ts` (`pnpm db:types`), et la CI vérifie qu'elle suit les migrations.
 */
const GENERATED_DOCS: readonly string[] = ['systeme/base-de-donnees-tables.md'];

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

/** Titre d'une doc : son premier titre de niveau 1 sans pictogramme, sinon le nom du fichier. */
export function docTitle(body: string, key: string): string {
	const h1 = body.match(/^#\s+(.+)$/m);
	const title = h1?.[1].replace(/[\p{Extended_Pictographic}\u{FE0F}\u{200D}]/gu, '').trim();
	return title || posix.basename(key, '.md');
}

/** L'index des docs publiées parmi `files` (chemins sous `docs/`), trié par chemin. */
export function buildDocIndex(files: Iterable<{ key: string; content: string }>): DocIndexEntry[] {
	const index: DocIndexEntry[] = [];
	for (const { key, content } of files) {
		const { frontmatter, body } = splitFrontmatter(content);
		if (!isPublished(key, frontmatter)) continue;
		const entry: DocIndexEntry = { key, title: docTitle(body, key), verifie: frontmatter.verifie };
		if (GENERATED_DOCS.includes(key)) entry.generated = true;
		index.push(entry);
	}
	return index.sort((a, b) => (a.key < b.key ? -1 : a.key > b.key ? 1 : 0));
}
