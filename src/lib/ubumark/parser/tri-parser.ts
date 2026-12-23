/**
 * Bloc ```tri — analyse du texte
 * ==============================
 *
 * ```tri
 * valeurs: 5 ; 2 ; 4 ; 1 ; 3
 * méthode: bulles
 * légende: Chaque barre est un Palotin.
 * ```
 *
 * - `valeurs:` (obligatoire) : 2 à 12 nombres entiers de 1 à 100, séparés par
 *   `;`, dans l'ordre de départ.
 * - `méthode:` (facultatif) : `bulles`, seule méthode pour l'instant.
 * - `légende:` (facultatif) : texte simple, 120 caractères au plus.
 *
 * Dans un modèle de question, `{{a}}` est résolu AVANT : le bloc ne lit que
 * des nombres. Une erreur ne fait pas disparaître le bloc : le nœud porte ses
 * messages situés et le renderer les montre au prof (Q48). Repérage et blocs
 * non fermés : ceux de ```qr (Q63, Q66).
 *
 * @module ubumark/parser/tri-parser
 */

import { specialBlockEnd } from './unclosed-block';
import { TRI_CAPTION_MAX, TRI_COUNT, TRI_METHODS, TRI_VALUE } from '../types/tri';
import type { TriBlockRange, TriIssue, TriMethod, TriNode } from '../types/tri';

// ============================================================================
// TYPES
// ============================================================================

type Key = 'valeurs' | 'méthode' | 'légende';

// ============================================================================
// CONSTANTES
// ============================================================================

const TRI_BLOCK_START_REGEX = /^```tri\s*$/;
const BLOCK_END_REGEX = /^```\s*$/;

/** `clé: valeur` */
const KEY_LINE_REGEX = /^([A-Za-zÀ-ÿ]+)\s*:\s*(.*)$/;

const INTEGER_REGEX = /^\d+$/;

/** Les clés du bloc : une ligne qui commence par l'une d'elles n'est jamais du texte (Q66) */
const BLOCK_KEYS = ['valeurs', 'méthode', 'methode', 'légende', 'legende'] as const;

// ============================================================================
// DÉTECTION
// ============================================================================

export function isTriBlockStart(line: string): boolean {
	return TRI_BLOCK_START_REGEX.test(line);
}

/**
 * Blocs ```tri d'une liste de lignes (indices inclusifs, clôtures comprises).
 * Fermé par un ``` qui ne fait pas lire du texte comme contenu (Q66), sinon
 * jusqu'à la première ligne vide (Q63).
 */
export function findTriBlocks(lines: string[]): TriBlockRange[] {
	const blocks: TriBlockRange[] = [];
	let i = 0;
	while (i < lines.length) {
		if (isTriBlockStart(lines[i])) {
			const { endIndex } = specialBlockEnd(
				lines,
				i,
				(line) => BLOCK_END_REGEX.test(line),
				BLOCK_KEYS
			);
			blocks.push({ startIndex: i, endIndex });
			i = endIndex;
		}
		i++;
	}
	return blocks;
}

// ============================================================================
// ANALYSE
// ============================================================================

function normalizeKey(key: string): Key | null {
	const lower = key.toLowerCase();
	if (lower === 'valeurs') return 'valeurs';
	if (lower === 'méthode' || lower === 'methode') return 'méthode';
	if (lower === 'légende' || lower === 'legende') return 'légende';
	return null;
}

/** Les valeurs de `valeurs:`, ou null après avoir signalé chaque erreur */
function readValues(text: string, fail: (message: string) => void): number[] | null {
	const parts = text.split(';').map((part) => part.trim());
	if (parts.length < TRI_COUNT.min || parts.length > TRI_COUNT.max) {
		fail(
			`${parts.length} valeur${parts.length > 1 ? 's' : ''} : écris de ${TRI_COUNT.min} à ${TRI_COUNT.max} valeurs, ex. valeurs: 5 ; 2 ; 4`
		);
		return null;
	}
	const values: number[] = [];
	for (const part of parts) {
		if (part === '') {
			fail('valeur vide (écris un nombre entre deux « ; »)');
			continue;
		}
		if (!INTEGER_REGEX.test(part)) {
			fail(`« ${part} » : écris un nombre entier, ex. 5`);
			continue;
		}
		const value = Number(part);
		if (value < TRI_VALUE.min || value > TRI_VALUE.max) {
			fail(`${part} : choisis des nombres de ${TRI_VALUE.min} à ${TRI_VALUE.max}`);
			continue;
		}
		values.push(value);
	}
	return values.length === parts.length ? values : null;
}

/**
 * Analyser le texte d'un bloc (sans les clôtures).
 * Ligne 1 = première ligne après ```tri.
 */
export function parseTriContent(source: string): TriNode {
	const lines = source.split('\n');
	const errors: TriIssue[] = [];
	const fail = (line: number, message: string) =>
		errors.push({ message: `Ligne ${line} : ${message}`, line });

	let values: number[] | null = null;
	let method: TriMethod = TRI_METHODS[0];
	let caption: string | null = null;
	const seen = new Map<Key, number>();

	for (let k = 0; k < lines.length; k++) {
		const text = lines[k].trim();
		if (text === '') continue;
		const lineNo = k + 1;
		const match = KEY_LINE_REGEX.exec(text);
		if (!match) {
			fail(
				lineNo,
				`ligne « ${text} » non comprise (attendu : valeurs: …, méthode: … ou légende: …)`
			);
			continue;
		}
		const key = normalizeKey(match[1]);
		const value = match[2].trim();
		if (key === null) {
			fail(lineNo, `clé « ${match[1]} » inconnue (clés possibles : valeurs, méthode, légende)`);
			continue;
		}
		const previous = seen.get(key);
		if (previous !== undefined) {
			fail(lineNo, `« ${key} » déjà donnée ligne ${previous}`);
			continue;
		}
		seen.set(key, lineNo);

		if (key === 'valeurs') {
			values = readValues(value, (message) => fail(lineNo, message));
		} else if (key === 'méthode') {
			const known = TRI_METHODS.find((m) => m === value.toLowerCase());
			if (known) method = known;
			else fail(lineNo, `méthode « ${value} » inconnue (possible : ${TRI_METHODS.join(', ')})`);
		} else if (value === '') {
			fail(lineNo, 'légende vide (écris un texte, ou retire la ligne)');
		} else if (value.length > TRI_CAPTION_MAX) {
			fail(lineNo, `légende trop longue (${TRI_CAPTION_MAX} caractères au plus)`);
		} else {
			caption = value;
		}
	}

	if (!seen.has('valeurs')) {
		errors.push({ message: 'valeurs: manquant (ex. valeurs: 5 ; 2 ; 4)', line: 1 });
	}
	return {
		type: 'tri',
		source,
		values: errors.length > 0 ? null : values,
		method,
		caption,
		errors
	};
}

/**
 * Analyser un bloc repéré dans les lignes d'un document : `end` EXCLU, la
 * fence de fin pour un bloc fermé, la ligne qui suit le bloc sinon.
 */
export function parseTri(lines: string[], startIndex: number, end: number): { node: TriNode } {
	const body = lines.slice(startIndex + 1, end);
	const node = parseTriContent(body.join('\n'));
	const closed = end > startIndex && BLOCK_END_REGEX.test(lines[end] ?? '');
	if (closed) return { node };
	return {
		node: {
			...node,
			values: null,
			errors: [
				...node.errors,
				{
					message: `Ligne ${body.length + 1} : bloc non fermé (\`\`\` manquant après la dernière ligne)`,
					line: body.length + 1
				}
			]
		}
	};
}
