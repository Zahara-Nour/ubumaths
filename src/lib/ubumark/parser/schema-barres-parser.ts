/**
 * Bloc ```schema-barres — analyse du texte
 * ========================================
 *
 * ```schema-barres
 * Or : ? (4) ; 70 (2)
 * Argent : ? (4)
 * Bronze : ? (2,5) ; -80 (1,5)
 * total : 320 €
 * ```
 *
 * - Une ligne `Nom : segments` = une barre, dans l'ordre du texte. Le nom (texte
 *   libre, peut être vide : `: ? ; ?`) est écrit à gauche.
 * - Segments séparés par `;`. Un segment = `étiquette (longueur)` ou `étiquette`
 *   seule (longueur 1). Longueur décimale à virgule ou à point, de 0,1 à 50.
 *   Une étiquette qui commence par `-` est une PARTIE MANQUANTE (pointillés).
 * - `= texte` en fin de ligne : accolade horizontale sous la barre.
 *   Segments entre crochets (`? ; [? ; ?] = 48`) : accolade sous eux seuls
 *   (outil n° 33) ; une paire de crochets par barre, toujours suivie de `= texte`.
 * - `total : texte` (casse indifférente) : accolade verticale à droite de toutes
 *   les barres. Une barre ne peut donc pas s'appeler « total ».
 * - Au plus 6 barres et 12 segments par barre.
 * - Nombres à écrire par l'élève (outil n° 32) : `?12` dans une part, une accolade ou le
 *   total = valeur cachée, une case de réponse ; `?` seul = l'inconnue (dessinée « ? ») ;
 *   `??` = valeur cachée masquée (énoncé d'évaluation). Au plus 8 par schéma.
 * - `case: N` (posée par le générateur) et `solution: oui | non` (corrigé imprimé).
 *
 * Les longueurs sont écrites par le prof, jamais calculées sur les nombres.
 * Dans un modèle de question, `{{a}}` est résolu AVANT : le bloc ne lit que du
 * texte résolu. Une erreur ne fait pas disparaître le bloc (le nœud porte ses
 * phrases « Ligne N : … »). Repérage et blocs non fermés : ceux de ```partage
 * (Q63, Q66).
 *
 * @module ubumark/parser/schema-barres-parser
 */

import { specialBlockEnd } from './unclosed-block';
import { unnestedLine } from './nested-line';
import { schemaBarresNumberText } from '../utils/schema-barres-number';
import {
	SCHEMA_BARRES_BARS,
	SCHEMA_BARRES_CASES,
	SCHEMA_BARRES_LENGTH,
	SCHEMA_BARRES_SEGMENTS,
	type SchemaBarresBar,
	type SchemaBarresBlockRange,
	type SchemaBarresCase,
	type SchemaBarresNode,
	type SchemaBarresSegment
} from '../types/schema-barres';

// ============================================================================
// CONSTANTES
// ============================================================================

const BLOCK_START_REGEX = /^```schema-barres\s*$/;
const BLOCK_END_REGEX = /^```\s*$/;

/** Les mots qui ouvrent une ligne du bloc pour le repérage (les autres lignes ont toutes un `:`) */
const BLOCK_KEYS = ['total', 'case', 'solution'] as const;

/**
 * Valeur cachée : `?` puis un nombre (milliers séparés par une espace, insécable ou fine
 * comprises ; décimal à virgule ou à point), ou `??`
 */
const CASE_NUMBER_REGEX = /^\?(\d{1,3}(?:[ \u00a0\u202f]\d{3})+(?:[.,]\d+)?|\d+(?:[.,]\d+)?|\?)/;

/**
 * `?` collé à autre chose qu'une espace ou un séparateur du bloc : une valeur cachée, ou
 * une faute que le parseur dira (`?abc`, `?-5` tiré). Sauf `?{{if:…}}` : des parts en
 * nombre variable (` ; ?` répété), jamais un nombre caché (modèles publiés de 6e).
 */
const HIDDEN_MARK_REGEX = /\?(?!\{\{if:)[^\s;[\]()=|]/;

const CASE_LINE_REGEX = /^case\s*:\s*(.*)$/i;
const SOLUTION_LINE_REGEX = /^solution\s*:\s*(.*)$/i;

const LENGTH_REGEX = /^\d+(?:\.\d+)?$/;

// ============================================================================
// DÉTECTION
// ============================================================================

export function isSchemaBarresBlockStart(line: string): boolean {
	return BLOCK_START_REGEX.test(line);
}

/**
 * Blocs ```schema-barres d'une liste de lignes (indices inclusifs, clôtures
 * comprises). Fermé par un ``` qui ne fait pas lire du texte comme contenu
 * (Q66), sinon jusqu'à la première ligne vide (Q63).
 */
export function findSchemaBarresBlocks(lines: string[]): SchemaBarresBlockRange[] {
	const blocks: SchemaBarresBlockRange[] = [];
	let i = 0;
	while (i < lines.length) {
		if (isSchemaBarresBlockStart(lines[i])) {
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

/**
 * Schémas à compléter d'un énoncé (au moins une valeur cachée `?12`), délimités comme
 * le parseur : corps sans clôtures, fermeture, et `nested` pour un bloc en retrait ou
 * cité (l'élève ne pourrait pas y répondre : ses cases ne sont pas créées)
 */
export function findSchemasBarresACompleter(markdown: string): {
	startIndex: number;
	body: string[];
	closed: boolean;
	nested: boolean;
}[] {
	const lines = markdown.split('\n');
	const plain = lines.map(unnestedLine);
	const found: { startIndex: number; body: string[]; closed: boolean; nested: boolean }[] = [];
	let i = 0;
	while (i < plain.length) {
		if (isSchemaBarresBlockStart(plain[i])) {
			const { endIndex, closed } = specialBlockEnd(
				plain,
				i,
				(line) => BLOCK_END_REGEX.test(line),
				BLOCK_KEYS
			);
			const body = plain.slice(i + 1, closed ? endIndex : endIndex + 1);
			if (hasHiddenValue(body)) {
				found.push({ startIndex: i, body, closed, nested: lines[i] !== plain[i] });
			}
			i = endIndex;
		}
		i++;
	}
	return found;
}

/** Nombre caché d'une ligne, où qu'il soit (énoncé masqué d'une évaluation) */
const HIDDEN_NUMBER_GLOBAL = /\?(?:\d{1,3}(?:[ \u00a0\u202f]\d{3})+(?:[.,]\d+)?|\d+(?:[.,]\d+)?)/g;

/**
 * Ligne d'un schéma à compléter, nombres cachés masqués (`?12 €` → `?? €`) ; `null` si
 * elle n'en a pas (lignes `case:` et `solution:` comprises)
 */
export function maskSchemaBarresLine(line: string): string | null {
	const text = line.trim();
	if (CASE_LINE_REGEX.test(text) || SOLUTION_LINE_REGEX.test(text)) return null;
	const masked = line.replace(HIDDEN_NUMBER_GLOBAL, '??');
	return masked === line ? null : masked;
}

/** L'énoncé a-t-il un schéma en barres à compléter ? */
export function hasSchemaBarresACompleter(markdown: string): boolean {
	return findSchemasBarresACompleter(markdown).length > 0;
}

/**
 * Un corps de bloc a-t-il une valeur cachée (`?` suivi d'un chiffre, d'un `?`, ou d'une
 * variable pas encore résolue, `?{{a}}`) ?
 */
function hasHiddenValue(body: string[]): boolean {
	return body.some(
		(line) =>
			!CASE_LINE_REGEX.test(line.trim()) &&
			!SOLUTION_LINE_REGEX.test(line.trim()) &&
			HIDDEN_MARK_REGEX.test(line)
	);
}

// ============================================================================
// ANALYSE
// ============================================================================

/** Erreur d'une ligne, levée par les lecteurs de valeur */
class LineError extends Error {}

const UNCLOSED_PARENTHESIS =
	'parenthèse non fermée : écris la longueur entre parenthèses, ex. ? (4)';

/** « 1,5 » ou « 1.5 » → 1,5 ; lève si illisible, nulle, négative ou hors bornes */
function parseLength(raw: string): number {
	const text = raw.trim().replace(',', '.');
	if (/^-\d/.test(text)) throw new LineError(`longueur « ${raw.trim()} » négative`);
	if (!LENGTH_REGEX.test(text)) {
		throw new LineError(`longueur « ${raw.trim()} » illisible : un nombre, ex. ? (4) ou ? (1,5)`);
	}
	const length = Number(text);
	if (length === 0) throw new LineError('longueur nulle : une longueur est au moins 0,1');
	if (length < SCHEMA_BARRES_LENGTH.min || length > SCHEMA_BARRES_LENGTH.max) {
		throw new LineError(
			`longueur « ${raw.trim()} » hors bornes : de ${String(SCHEMA_BARRES_LENGTH.min).replace('.', ',')} à ${SCHEMA_BARRES_LENGTH.max}`
		);
	}
	return length;
}

/**
 * Valeur cachée d'un texte (`?12 €`, `??`), rang à poser plus tard (-1) ; `null` pour un
 * texte ordinaire, `?` seul compris (l'inconnue). Lève pour `?` suivi d'autre chose.
 */
function readCase(text: string): SchemaBarresCase | null {
	if (!text.startsWith('?') || text === '?' || /^\?\s/.test(text)) return null;
	const match = CASE_NUMBER_REGEX.exec(text);
	if (match === null) {
		throw new LineError(
			`« ${text} » : après « ? », un nombre à trouver (ex. ?12), ou « ? » seul pour l’inconnue`
		);
	}
	return { rank: -1, value: match[1] === '?' ? '' : match[1], after: text.slice(match[0].length) };
}

/** Texte affiché d'une valeur cachée, rempli : le nombre à la française puis ce qui le suit */
const filledText = (c: SchemaBarresCase) =>
	`${c.value === '' ? '?' : schemaBarresNumberText(c.value)}${c.after}`;

function parseSegment(raw: string): SchemaBarresSegment {
	const text = raw.trim();
	if (text === '') {
		throw new LineError('segment vide : retire le « ; » en trop ou écris son étiquette');
	}
	const open = text.lastIndexOf('(');
	const close = text.lastIndexOf(')');
	let label = text;
	let length = 1;
	if (open !== -1 || close !== -1) {
		if (open === -1 || close < open || close !== text.length - 1) {
			throw new LineError(UNCLOSED_PARENTHESIS);
		}
		label = text.slice(0, open).trim();
		length = parseLength(text.slice(open + 1, close));
	}
	const missing = label.startsWith('-');
	if (missing) label = label.slice(1).trim();
	const hidden = readCase(label);
	if (hidden !== null) return { label: filledText(hidden), length, missing, case: hidden };
	return { label, length, missing };
}

const BRACKET_EXAMPLE = 'ex. ? ; [? ; ?] = 48';

/**
 * Segments d'une barre, crochets de l'accolade partielle retirés (outil n° 33) :
 * `? ; [? ; ?]` → trois segments, accolade sur les rangs 1 à 2. Seuls comptent
 * les crochets écrits AVANT le `=` : le texte de l'accolade peut en contenir
 * (`= 48 [€]`). `braceText` = ce qui suit le `=`, pour repérer un `=` écrit
 * dans les crochets (`[? ; ? = 48]`).
 */
function splitBracketedSegments(
	segmentsText: string,
	braceText: string | undefined
): { parts: string[]; braceSegments?: { from: number; to: number } } {
	const opens = (segmentsText.match(/\[/g) ?? []).length;
	const closes = (segmentsText.match(/\]/g) ?? []).length;
	if (opens === 0 && closes === 0) return { parts: segmentsText.split(';') };
	if (opens > 1 || closes > 1) {
		throw new LineError('une seule paire de crochets par barre (une seule accolade)');
	}
	const open = segmentsText.indexOf('[');
	const close = segmentsText.indexOf(']');
	if (opens === 1 && closes === 0 && braceText?.includes(']')) {
		throw new LineError(`« = » dans les crochets : écris-le après, ${BRACKET_EXAMPLE}`);
	}
	if (opens !== 1 || closes !== 1 || close < open) {
		throw new LineError(`crochet non fermé : entoure les parts de l’accolade, ${BRACKET_EXAMPLE}`);
	}
	if (segmentsText.slice(open + 1, close).trim() === '') {
		throw new LineError('crochets vides : mets entre crochets les parts de l’accolade');
	}
	const parts = segmentsText.split(';').map((part) => part.trim());
	const from = parts.findIndex((part) => part.includes('['));
	const to = parts.findIndex((part) => part.includes(']'));
	if (from === -1 || to === -1 || !parts[from].startsWith('[') || !parts[to].endsWith(']')) {
		throw new LineError(`les crochets entourent des parts entières, ${BRACKET_EXAMPLE}`);
	}
	parts[from] = parts[from].slice(1);
	parts[to] = parts[to].slice(0, -1);
	return { parts, braceSegments: { from, to } };
}

/**
 * Analyser le texte d'un bloc (sans les clôtures).
 * Ligne 1 = première ligne après ```schema-barres.
 */
export function parseSchemaBarresContent(source: string): SchemaBarresNode {
	const lines = source.split('\n');
	const errors: string[] = [];
	const bars: SchemaBarresBar[] = [];
	let total: string | undefined;
	let totalCase: SchemaBarresCase | undefined;
	let totalLine = 0;
	let tooManyBarsSaid = false;
	let caseIndex: number | undefined;
	let caseLine = 0;
	let solution: boolean | undefined;
	let caseCount = 0;
	let tooManyCasesSaid = false;
	const fail = (line: number, message: string) => errors.push(`Ligne ${line} : ${message}`);
	/** Compte les valeurs cachées d'une ligne ; la première ligne de trop le dit */
	const countCases = (lineNo: number, n: number) => {
		caseCount += n;
		if (caseCount > SCHEMA_BARRES_CASES.max && !tooManyCasesSaid) {
			tooManyCasesSaid = true;
			fail(lineNo, `au plus ${SCHEMA_BARRES_CASES.max} nombres à écrire par schéma`);
		}
	};

	lines.forEach((line, index) => {
		const text = line.trim();
		if (text === '') return;
		const lineNo = index + 1;
		const caseMatch = CASE_LINE_REGEX.exec(text);
		if (caseMatch) {
			if (!/^\d+$/.test(caseMatch[1].trim())) {
				fail(lineNo, `case « ${caseMatch[1].trim()} » : numéro de case entier`);
			} else {
				caseIndex = Number(caseMatch[1].trim());
				caseLine = lineNo;
			}
			return;
		}
		const solutionMatch = SOLUTION_LINE_REGEX.exec(text);
		if (solutionMatch) {
			const value = solutionMatch[1].trim();
			if (value.toLowerCase() !== 'oui' && value.toLowerCase() !== 'non') {
				fail(lineNo, `solution « ${value} » : choisis oui ou non`);
			} else {
				solution = value.toLowerCase() === 'oui';
			}
			return;
		}
		const colon = text.indexOf(':');
		if (colon === -1) {
			fail(lineNo, 'écris le nom de la barre, puis « : », puis ses segments.');
			return;
		}
		const name = text.slice(0, colon).trim();
		const rest = text.slice(colon + 1).trim();

		if (name.toLowerCase() === 'total') {
			if (total !== undefined || totalLine > 0) {
				fail(lineNo, `« total » est déjà écrit ligne ${totalLine} : une seule accolade de total`);
			} else if (rest === '') {
				totalLine = lineNo;
				fail(lineNo, 'écris le texte du total après « total : », ex. total : 320 €');
			} else {
				totalLine = lineNo;
				try {
					const hidden = readCase(rest);
					total = hidden === null ? rest : filledText(hidden);
					if (hidden !== null) {
						totalCase = hidden;
						countCases(lineNo, 1);
					}
				} catch (e) {
					if (!(e instanceof LineError)) throw e;
					fail(lineNo, e.message);
				}
			}
			return;
		}

		try {
			const equals = rest.indexOf('=');
			const segmentsText = equals === -1 ? rest : rest.slice(0, equals);
			const brace = equals === -1 ? undefined : rest.slice(equals + 1).trim();
			if (brace === '') {
				throw new LineError('« = » sans texte : écris le texte de l’accolade, ex. = 9 €');
			}
			const { parts, braceSegments } = splitBracketedSegments(segmentsText, brace);
			if (braceSegments !== undefined && brace === undefined) {
				throw new LineError(
					'crochets sans accolade : écris le texte après la barre, ex. ? ; [? ; ?] = 48'
				);
			}
			if (parts.length > SCHEMA_BARRES_SEGMENTS.max) {
				throw new LineError(`au plus ${SCHEMA_BARRES_SEGMENTS.max} segments par barre`);
			}
			const segments = parts.map(parseSegment);
			const braceCase = brace === undefined ? null : readCase(brace);
			if (segments.every((s) => s.missing)) {
				throw new LineError(
					`la barre ${name === '' ? `n° ${bars.length + 1}` : `« ${name} »`} n’a que des parties manquantes : écris au moins un segment plein`
				);
			}
			if (bars.length >= SCHEMA_BARRES_BARS.max) {
				if (!tooManyBarsSaid) {
					tooManyBarsSaid = true;
					throw new LineError(`au plus ${SCHEMA_BARRES_BARS.max} barres`);
				}
				return;
			}
			countCases(
				lineNo,
				segments.filter((segment) => segment.case !== undefined).length + (braceCase ? 1 : 0)
			);
			bars.push({
				name,
				segments,
				...(brace !== undefined && { brace: braceCase ? filledText(braceCase) : brace }),
				...(braceSegments !== undefined && { braceSegments }),
				...(braceCase && { braceCase })
			});
		} catch (e) {
			if (!(e instanceof LineError)) throw e;
			fail(lineNo, e.message);
		}
	});

	if (bars.length === 0 && errors.length === 0) {
		fail(1, 'écris au moins une barre, ex. Or : ? (4) ; 70 (2)');
	}
	if (caseIndex !== undefined && caseCount === 0) {
		fail(caseLine, '« case » sans nombre à écrire : cache un nombre, ex. ?12');
	}

	const extra = {
		...(caseIndex !== undefined && { caseIndex }),
		...(solution !== undefined && { solution })
	};
	if (errors.length > 0) return { type: 'schema-barres', source, spec: null, errors, ...extra };

	// Rangs des cases, dans l'ordre de lecture : parts, accolade de la barre, puis total
	const cases: string[] = [];
	const numbered = (hidden: SchemaBarresCase) => {
		hidden.rank = cases.length;
		cases.push(hidden.value);
	};
	for (const bar of bars) {
		for (const segment of bar.segments) if (segment.case) numbered(segment.case);
		if (bar.braceCase) numbered(bar.braceCase);
	}
	if (totalCase) numbered(totalCase);

	return {
		type: 'schema-barres',
		source,
		spec: {
			bars,
			...(total !== undefined && { total }),
			...(totalCase && { totalCase }),
			cases
		},
		errors,
		...extra
	};
}

/**
 * Analyser un bloc repéré dans les lignes d'un document : `end` EXCLU, la
 * fence de fin pour un bloc fermé, la ligne qui suit le bloc sinon.
 */
export function parseSchemaBarres(
	lines: string[],
	startIndex: number,
	end: number
): { node: SchemaBarresNode } {
	const body = lines.slice(startIndex + 1, end);
	const node = parseSchemaBarresContent(body.join('\n'));
	const closed = end > startIndex && BLOCK_END_REGEX.test(lines[end] ?? '');
	if (closed) return { node };
	return {
		node: {
			...node,
			errors: [
				...node.errors,
				`Ligne ${body.length + 1} : bloc non fermé (\`\`\` manquant après la dernière ligne)`
			]
		}
	};
}
