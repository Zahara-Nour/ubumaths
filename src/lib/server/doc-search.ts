/**
 * Recherche dans le texte des docs de la page Documentation de l'admin (chantier
 * page-documentation, Q3 du 2026-12-08) : côté serveur, sans accents ni majuscules ; chaque
 * résultat donne le titre de la doc et la phrase trouvée. Le titre et le chemin comptent aussi.
 *
 * Fonction pure (`searchDocs`) : le chargement des docs publiées est dans `docs-scanner.ts`.
 */
import { splitFrontmatter } from './doc-index.ts';

// Types

/** Une doc à fouiller : chemin sous `docs/`, titre, texte brut (en-tête YAML compris). */
export interface SearchableDoc {
	key: string;
	title: string;
	content: string;
}

/** La phrase trouvée, en trois morceaux pour surligner `match` sans HTML. */
export interface SearchExcerpt {
	before: string;
	match: string;
	after: string;
}

export interface SearchResult {
	key: string;
	title: string;
	/** Occurrences dans le texte. */
	hits: number;
	/** Première phrase trouvée dans le texte ; `null` si seuls le titre ou le chemin répondent. */
	excerpt: SearchExcerpt | null;
}

export interface SearchOutcome {
	results: SearchResult[];
	/** Docs trouvées, au-delà de `limit` compris. */
	total: number;
}

/** Texte replié (minuscules, sans accents) et, pour chaque caractère, sa place dans l'original. */
interface FoldedText {
	folded: string;
	origin: number[];
}

// Constantes

/** Au-dessous, le texte n'est pas fouillé (une lettre est partout) : titre et chemin seulement. */
const MIN_TEXT_QUERY = 2;
const DEFAULT_LIMIT = 30;
/** Phrase trouvée trop longue : on garde ces nombres de caractères avant et après le mot. */
const CONTEXT_BEFORE = 90;
const CONTEXT_AFTER = 140;
const TITLE_SCORE = 1_000;
const PATH_SCORE = 500;

// Functions

/** Minuscules, sans accents, en gardant la place de chaque caractère dans l'original. */
function fold(text: string): FoldedText {
	let folded = '';
	const origin: number[] = [];
	for (let i = 0; i < text.length; i++) {
		const part = text[i]
			.normalize('NFD')
			.replace(/\p{Diacritic}/gu, '')
			.toLowerCase();
		for (const char of part) {
			folded += char;
			origin.push(i);
		}
	}
	return { folded, origin };
}

function foldPlain(text: string): string {
	return fold(text.replace(/\s+/g, ' ')).folded;
}

/** Une ligne de markdown en texte lisible : liens, gras, code, titres, citations, tableaux. */
function plainLine(line: string): string {
	return line
		.replace(/!?\[([^\]]*)\]\([^)]*\)/g, '$1')
		.replace(/`([^`]*)`/g, '$1')
		.replace(/^\s{0,3}(#{1,6}|>)\s*/, '')
		.replace(/^\s*(?:[-*+]|\d+\.)\s+/, '')
		.replace(/\s*\|\s*/g, ' · ')
		.replace(/^ · | · $/g, '')
		.trim();
}

/** Gras et italique retirés ; un `**` resté seul aussi. */
function plainEmphasis(text: string): string {
	return text
		.replace(/(\*\*|__)(.+?)\1/g, '$2')
		.replace(/(^|[\s(])\*([^*\s][^*]*?)\*(?=[\s).,;:!?]|$)/g, '$1$2')
		.replace(/\*\*/g, '');
}

/**
 * Le texte d'une doc en paragraphes lisibles : lignes voisines jointes, blocs de code gardés
 * ligne à ligne, séparateurs de tableau et clôtures de code retirés.
 */
function paragraphs(content: string): string[] {
	const { body } = splitFrontmatter(content);
	const result: string[] = [];
	let current: string[] = [];
	let inCode = false;
	const flush = () => {
		// Gras ou italique coupé par un retour à la ligne : refermé une fois les lignes jointes
		if (current.length > 0) result.push(plainEmphasis(current.join(' ')).replace(/\s+/g, ' '));
		current = [];
	};
	for (const raw of body.split('\n')) {
		if (/^\s*(```|~~~)/.test(raw)) {
			flush();
			inCode = !inCode;
			continue;
		}
		if (inCode) {
			// Le code reste tel quel (astérisques comprises)
			if (raw.trim()) result.push(raw.trim());
			continue;
		}
		if (/^\s*\|?\s*:?-{3,}/.test(raw) || /^\s*(-{3,}|\*{3,})\s*$/.test(raw)) {
			flush();
			continue;
		}
		const line = plainLine(raw);
		// Titre, ligne de tableau, élément de liste : un paragraphe à lui seul
		const standalone = /^\s*(#|\||[-*+]\s|\d+\.\s)/.test(raw);
		if (!line || standalone) flush();
		if (line) current.push(line);
		if (standalone) flush();
	}
	flush();
	return result;
}

function countHits(haystack: string, needle: string): number {
	let count = 0;
	for (
		let at = haystack.indexOf(needle);
		at !== -1;
		at = haystack.indexOf(needle, at + needle.length)
	) {
		count++;
	}
	return count;
}

/** La phrase de `paragraph` qui contient le texte trouvé (`start`, `end` : places dans l'original). */
function excerptOf(paragraph: string, start: number, end: number): SearchExcerpt {
	const head = paragraph.slice(0, start);
	let sentenceStart = 0;
	for (const mark of head.matchAll(/[.!?;:]\s+/g)) sentenceStart = mark.index + mark[0].length;
	const tail = paragraph.slice(end);
	const stop = tail.search(/[.!?;](\s|$)/);
	const sentenceEnd = stop === -1 ? paragraph.length : end + stop + 1;

	let before = paragraph.slice(sentenceStart, start);
	let after = paragraph.slice(end, sentenceEnd);
	if (before.length > CONTEXT_BEFORE) {
		before = `…${before.slice(-CONTEXT_BEFORE).replace(/^\S*\s/, '')}`;
	}
	if (after.length > CONTEXT_AFTER) {
		after = `${after.slice(0, CONTEXT_AFTER).replace(/\s\S*$/, '')}…`;
	}
	return { before, match: paragraph.slice(start, end), after };
}

/**
 * Les docs qui contiennent `query` dans leur titre, leur chemin ou leur texte (sans accents ni
 * majuscules). Rang : titre, puis chemin, puis nombre d'occurrences dans le texte, puis chemin.
 */
export function searchDocs(
	docs: readonly SearchableDoc[],
	query: string,
	limit = DEFAULT_LIMIT
): SearchOutcome {
	const needle = foldPlain(query.trim());
	if (!needle) return { results: [], total: 0 };
	const searchText = needle.length >= MIN_TEXT_QUERY;

	const scored: { result: SearchResult; score: number }[] = [];
	for (const doc of docs) {
		const inTitle = foldPlain(doc.title).includes(needle);
		const inPath = foldPlain(doc.key).includes(needle);
		let hits = 0;
		let excerpt: SearchExcerpt | null = null;
		if (searchText) {
			for (const paragraph of paragraphs(doc.content)) {
				const { folded, origin } = fold(paragraph);
				const count = countHits(folded, needle);
				if (count === 0) continue;
				if (excerpt === null) {
					const at = folded.indexOf(needle);
					const start = origin[at];
					const end = origin[at + needle.length - 1] + 1;
					excerpt = excerptOf(paragraph, start, end);
				}
				hits += count;
			}
		}
		if (!inTitle && !inPath && hits === 0) continue;
		const score = (inTitle ? TITLE_SCORE : 0) + (inPath ? PATH_SCORE : 0) + hits;
		scored.push({ result: { key: doc.key, title: doc.title, hits, excerpt }, score });
	}

	scored.sort((a, b) => b.score - a.score || a.result.key.localeCompare(b.result.key));
	return { results: scored.slice(0, limit).map((s) => s.result), total: scored.length };
}
