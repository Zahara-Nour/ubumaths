/**
 * Bloc ```operation — analyse du texte
 * ====================================
 *
 * ```operation
 * calcul: 245 + 437
 * cases: résultat | aucune | termes
 * alignement: gauche | droite      (avec cases: termes seulement)
 * placer: oui | non                (outil 119 : l'élève place les nombres, + et − seulement)
 * retenues: oui | non
 * méthode: compensation | cassage
 * étapes: soustractions | restes
 * quotient: entier | décimal
 * ```
 *
 * - `calcul:` (obligatoire) : 2 ou 3 termes pour une addition, 2 pour une
 *   soustraction (`−`, `-` ou `–`), une multiplication (`×`, `x` ou `*`) ou
 *   une division (`÷`, `:` ou `/`) ; virgule ou point ; espaces de milliers
 *   acceptés.
 * - Multiplication : le facteur qui a le plus de chiffres est posé en haut
 *   (égalité : ordre écrit), `spec.terms` est dans l'ordre de pose.
 * - Division (§ 12) : diviseur entier de 1 ou 2 chiffres, non nul ; quotient
 *   `entier` (euclidienne) par défaut, `décimal` si le dividende est décimal ;
 *   un quotient décimal doit s'arrêter au plus tard au millième.
 * - Le reste est facultatif ; une clé inconnue ou une valeur hors liste est
 *   une erreur située, jamais un réglage ignoré.
 *
 * Dans un modèle de question, `{{a}}` est résolu AVANT : le bloc ne lit que
 * des nombres. Une erreur ne fait pas disparaître le bloc (le nœud porte ses
 * messages). Repérage et blocs non fermés : ceux de ```horloge.
 *
 * Phase 0 : `docs/archive/wip/operations-posees-progress.md`.
 *
 * @module ubumark/parser/operation-parser
 */

import { specialBlockEnd } from './unclosed-block';
import {
	OPERATION_ALIGNMENTS,
	OPERATION_CELLS,
	OPERATION_MAX_DIGITS,
	OPERATION_MAX_DIVISION,
	OPERATION_MAX_FACTOR_DIGITS,
	OPERATION_MAX_TERMS,
	OPERATION_METHODS,
	OPERATION_QUOTIENTS,
	OPERATION_STEPS,
	type OperationBlockRange,
	type OperationCells,
	type OperationIssue,
	type OperationMethod,
	type OperationNode,
	type OperationOperator,
	type OperationQuotient,
	type OperationAlignment,
	type OperationSpec,
	type OperationSteps,
	type OperationTerm
} from '../types/operation';
import { divisionAddedZeros } from '../utils/operation-division-scene';

// ============================================================================
// CONSTANTES
// ============================================================================

const OPERATION_BLOCK_START_REGEX = /^```operation\s*$/;
const BLOCK_END_REGEX = /^```\s*$/;

/** `clé: valeur` */
const KEY_LINE_REGEX = /^([A-Za-zÀ-ÿ]+)\s*:\s*(.*)$/;

/** Un terme sans ses espaces : `1234`, `56,75`, `12.5` */
const TERM_REGEX = /^(\d+)(?:[.,](\d+))?$/;

/** Signes reconnus, rangés par opérateur */
const SIGNS: Record<string, OperationOperator> = {
	'+': '+',
	'-': '-',
	'−': '-',
	'–': '-',
	'×': '×',
	x: '×',
	'*': '×',
	'÷': '÷',
	':': '÷',
	'/': '÷'
};

const SIGN_SPLIT_REGEX = /([+\-−–×x*÷:/])/;

/** Les clés du bloc : une ligne qui commence par l'une d'elles n'est jamais du texte (Q66) */
const BLOCK_KEYS = [
	'calcul',
	'cases',
	'retenues',
	'méthode',
	'methode',
	'étapes',
	'etapes',
	'quotient',
	'alignement',
	'placer',
	'case'
] as const;

type Key =
	| 'calcul'
	| 'cases'
	| 'retenues'
	| 'méthode'
	| 'étapes'
	| 'quotient'
	| 'alignement'
	| 'placer'
	| 'case';

/** Clés de l'auteur ; `case:` est posée par le générateur de questions, jamais écrite */
const KEY_NAMES: Key[] = [
	'calcul',
	'cases',
	'retenues',
	'méthode',
	'étapes',
	'quotient',
	'alignement',
	'placer'
];

/** `case: N` : numéro de la case de la question (0, 1, 2…) */
const CASE_INDEX_REGEX = /^\d{1,3}$/;

// ============================================================================
// DÉTECTION
// ============================================================================

export function isOperationBlockStart(line: string): boolean {
	return OPERATION_BLOCK_START_REGEX.test(line);
}

/**
 * Blocs ```operation d'une liste de lignes (indices inclusifs, clôtures comprises).
 * Fermé par un ``` qui ne fait pas lire du texte comme contenu (Q66), sinon
 * jusqu'à la première ligne vide (Q63).
 */
export function findOperationBlocks(lines: string[]): OperationBlockRange[] {
	const blocks: OperationBlockRange[] = [];
	let i = 0;
	while (i < lines.length) {
		if (isOperationBlockStart(lines[i])) {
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

/** Erreur d'une ligne, levée par les lecteurs de valeur */
class LineError extends Error {}

function normalizeKey(raw: string): Key | null {
	const lower = raw.toLowerCase();
	if (lower === 'methode') return 'méthode';
	if (lower === 'etapes') return 'étapes';
	if (lower === 'case') return 'case';
	return KEY_NAMES.find((k) => k === lower) ?? null;
}

/** Retire les accents d'une valeur (`résultat` = `resultat`) */
function plain(text: string): string {
	return text.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
}

function oneOf<T extends string>(raw: string, allowed: readonly T[], key: string): T {
	const found = allowed.find((value) => plain(value) === plain(raw));
	if (found === undefined) {
		throw new LineError(`${key} « ${raw} » : valeurs possibles ${allowed.join(', ')}`);
	}
	return found;
}

function parseTerm(raw: string): OperationTerm {
	const compact = raw.replace(/\s+/g, '');
	const match = TERM_REGEX.exec(compact);
	if (!match) throw new LineError(`« ${raw} » n’est pas un nombre (ex. 245 ou 56,75)`);
	const integer = match[1].replace(/^0+(?=\d)/, '');
	const decimal = match[2] ?? '';
	if (integer.length > OPERATION_MAX_DIGITS.integer) {
		throw new LineError(
			`« ${raw} » : ${OPERATION_MAX_DIGITS.integer} chiffres au plus avant la virgule`
		);
	}
	if (decimal.length > OPERATION_MAX_DIGITS.decimal) {
		throw new LineError(
			`« ${raw} » : ${OPERATION_MAX_DIGITS.decimal} chiffres au plus après la virgule`
		);
	}
	return { integer, decimal };
}

/** `a` ≥ `b`, termes comparés chiffre à chiffre (jamais en flottant) */
function isAtLeast(a: OperationTerm, b: OperationTerm): boolean {
	const decimals = Math.max(a.decimal.length, b.decimal.length);
	const scaled = (t: OperationTerm) => BigInt(t.integer + t.decimal.padEnd(decimals, '0'));
	return scaled(a) >= scaled(b);
}

/** Chiffres d'un facteur, zéros de tête non comptés : `0,05` en a 1, `208` 3 */
const digitCount = (t: OperationTerm) => (t.integer + t.decimal).replace(/^0+/, '').length;

/**
 * Facteurs d'une multiplication dans l'ordre de pose : le plus de chiffres en
 * haut (égalité : ordre écrit) ; bornes de chaque ligne vérifiées ensuite.
 * Les zéros de tête ne comptent pas : `0,5 × 12` pose 12 en haut, comme `12 × 0,5`.
 */
function factorsInPlace([a, b]: OperationTerm[]): OperationTerm[] {
	const [top, bottom] = digitCount(b) > digitCount(a) ? [b, a] : [a, b];
	if (digitCount(top) > OPERATION_MAX_FACTOR_DIGITS.top) {
		throw new LineError(
			`multiplication : ${OPERATION_MAX_FACTOR_DIGITS.top} chiffres au plus pour le nombre du haut`
		);
	}
	if (digitCount(bottom) > OPERATION_MAX_FACTOR_DIGITS.bottom) {
		throw new LineError(
			`multiplication : ${OPERATION_MAX_FACTOR_DIGITS.bottom} chiffres au plus pour le nombre du bas`
		);
	}
	return [top, bottom];
}

/** Bornes d'une division : diviseur entier de 1 ou 2 chiffres, non nul ; dividende ≤ 6 chiffres */
function checkDivision([dividend, divisor]: OperationTerm[]): void {
	if (divisor.decimal !== '') {
		throw new LineError('division : diviseur décimal non pris en charge (diviseur entier)');
	}
	if (/^0+$/.test(divisor.integer)) throw new LineError('division par 0');
	if (divisor.integer.length > OPERATION_MAX_DIVISION.divisor) {
		throw new LineError(
			`division : ${OPERATION_MAX_DIVISION.divisor} chiffres au plus pour le diviseur`
		);
	}
	if (digitCount(dividend) > OPERATION_MAX_DIVISION.dividend) {
		throw new LineError(
			`division : ${OPERATION_MAX_DIVISION.dividend} chiffres au plus pour le dividende, décimales comprises`
		);
	}
}

function parseCalcul(value: string): { operator: OperationOperator; terms: OperationTerm[] } {
	const parts = value.split(SIGN_SPLIT_REGEX).map((part) => part.trim());
	const signs = parts.filter((_, i) => i % 2 === 1);
	const rawTerms = parts.filter((_, i) => i % 2 === 0);
	if (signs.length === 0) {
		throw new LineError(`calcul « ${value} » : deux termes au moins, ex. calcul: 45 + 37`);
	}
	const operators = new Set(signs.map((sign) => SIGNS[sign]));
	if (operators.size > 1) {
		throw new LineError(`calcul « ${value} » : un seul signe par opération (+, −, × ou ÷)`);
	}
	const operator = SIGNS[signs[0]];
	const empty = rawTerms.find((term) => term === '');
	if (empty !== undefined) {
		throw new LineError(`calcul « ${value} » : un terme manque autour d’un signe`);
	}
	const terms = rawTerms.map(parseTerm);
	const max = OPERATION_MAX_TERMS[operator];
	if (terms.length > max) {
		throw new LineError(
			operator === '+'
				? `${terms.length} termes : trois termes au plus`
				: operator === '-'
					? `${terms.length} termes : une soustraction a deux termes`
					: operator === '×'
						? `${terms.length} facteurs : une multiplication posée a deux facteurs`
						: `${terms.length} termes : une division posée a deux termes`
		);
	}
	if (operator === '×') return { operator, terms: factorsInPlace(terms) };
	if (operator === '÷') checkDivision(terms);
	if (operator === '-' && !isAtLeast(terms[0], terms[1])) {
		throw new LineError(
			`calcul « ${value} » : résultat négatif (le premier nombre doit être le plus grand)`
		);
	}
	return { operator, terms };
}

/**
 * Analyser le texte d'un bloc (sans les clôtures).
 * Ligne 1 = première ligne après ```operation.
 */
export function parseOperationContent(source: string): OperationNode {
	const lines = source.split('\n');
	const errors: OperationIssue[] = [];
	const fail = (line: number, message: string) =>
		errors.push({ message: `Ligne ${line} : ${message}`, line });

	let calcul: { operator: OperationOperator; terms: OperationTerm[] } | null = null;
	let cells: OperationCells = 'résultat';
	let carries = true;
	let method: OperationMethod = 'compensation';
	let steps: OperationSteps = 'soustractions';
	let quotient: OperationQuotient | null = null;
	let alignment: OperationAlignment | null = null;
	let placer = false;
	let caseIndex: number | undefined;
	const seen = new Map<Key, number>();

	lines.forEach((line, index) => {
		const text = line.trim();
		if (text === '') return;
		const lineNo = index + 1;
		const match = KEY_LINE_REGEX.exec(text);
		if (!match) {
			fail(lineNo, `ligne « ${text} » non comprise (attendu : clé: valeur, ex. calcul: 45 + 37)`);
			return;
		}
		const key = normalizeKey(match[1]);
		const value = match[2].trim();
		if (key === null) {
			fail(lineNo, `clé « ${match[1]} » inconnue (clés possibles : ${KEY_NAMES.join(', ')})`);
			return;
		}
		const previous = seen.get(key);
		if (previous !== undefined) {
			fail(lineNo, `« ${key} » déjà donnée ligne ${previous}`);
			return;
		}
		seen.set(key, lineNo);

		try {
			switch (key) {
				case 'calcul':
					calcul = parseCalcul(value);
					break;
				case 'cases':
					cells = oneOf(value, OPERATION_CELLS, 'cases');
					break;
				case 'retenues':
					carries = oneOf(value, ['oui', 'non'] as const, 'retenues') === 'oui';
					break;
				case 'méthode':
					method = oneOf(value, OPERATION_METHODS, 'méthode');
					break;
				case 'étapes':
					steps = oneOf(value, OPERATION_STEPS, 'étapes');
					break;
				case 'quotient':
					quotient = oneOf(value, OPERATION_QUOTIENTS, 'quotient');
					break;
				case 'alignement':
					alignment = oneOf(value, OPERATION_ALIGNMENTS, 'alignement');
					break;
				case 'placer':
					placer = oneOf(value, ['oui', 'non'] as const, 'placer') === 'oui';
					break;
				case 'case':
					if (!CASE_INDEX_REGEX.test(value)) {
						throw new LineError('case: attend un numéro de case (0, 1, 2…)');
					}
					caseIndex = Number(value);
					break;
			}
		} catch (e) {
			if (!(e instanceof LineError)) throw e;
			fail(lineNo, e.message);
		}
	});

	// Les vérifications qui croisent deux lignes, une fois tout lu
	const read = calcul as { operator: OperationOperator; terms: OperationTerm[] } | null;
	if (read === null) {
		if (!seen.has('calcul')) fail(1, 'il manque la ligne calcul: (ex. calcul: 45 + 37)');
	} else {
		if (read.operator !== '-' && seen.has('méthode')) {
			fail(seen.get('méthode')!, 'méthode: seulement pour une soustraction');
		}
		for (const key of ['étapes', 'quotient'] as const) {
			if (read.operator !== '÷' && seen.has(key)) {
				fail(seen.get(key)!, `${key}: seulement pour une division`);
			}
		}
		if (read.operator === '÷' && seen.has('retenues')) {
			fail(seen.get('retenues')!, 'retenues: pas pour une division');
		}
	}
	// `cells` est réaffectée dans le forEach : TS la croit encore à sa valeur initiale
	if (caseIndex !== undefined && (cells as OperationCells) !== 'résultat') {
		fail(seen.get('case')!, `case: sans objet avec cases: ${cells}`);
	}
	// Les nombres seuls (QCM « bien posée ? ») : addition et soustraction, éventuellement mal alignés
	const termsOnly = (cells as OperationCells) === 'termes';
	if (termsOnly && (read?.operator === '×' || read?.operator === '÷')) {
		fail(seen.get('cases')!, 'cases: termes seulement pour une addition ou une soustraction');
	}
	const chosenAlignment = alignment as OperationAlignment | null;
	if (chosenAlignment !== null && !termsOnly) {
		fail(
			seen.get('alignement')!,
			'alignement: seulement avec cases: termes (une opération mal posée ne se calcule pas)'
		);
	} else if (chosenAlignment === 'droite' && read?.terms.every((t) => t.decimal === '')) {
		fail(
			seen.get('alignement')!,
			'alignement: droite avec des entiers donne une opération bien posée (utilise gauche)'
		);
	}

	// Outil 119 : l'élève place les nombres d'une addition ou d'une soustraction à calculer
	if (placer as boolean) {
		const line = seen.get('placer')!;
		if (read?.operator === '×' || read?.operator === '÷') {
			fail(line, 'placer: seulement pour une addition ou une soustraction');
		} else if ((cells as OperationCells) !== 'résultat') {
			fail(line, 'placer: seulement avec des cases à remplir (cases: résultat)');
		} else if (chosenAlignment !== null) {
			fail(
				line,
				'placer: et alignement: ne vont pas ensemble (l’élève place lui-même les nombres)'
			);
		}
	}

	if (errors.length > 0 || read === null) {
		return { type: 'operation', source, spec: null, errors };
	}
	// Division : quotient décimal par défaut quand le dividende est décimal (Q3)
	const dividendIsDecimal = read.operator === '÷' && read.terms[0].decimal !== '';
	const chosen =
		(quotient as OperationQuotient | null) ?? (dividendIsDecimal ? 'décimal' : 'entier');
	const spec: OperationSpec = {
		operator: read.operator,
		terms: read.terms,
		cells,
		carries: read.operator === '÷' || termsOnly ? false : carries,
		method,
		steps,
		quotient: read.operator === '÷' ? chosen : 'entier',
		...(chosenAlignment !== null && { alignment: chosenAlignment }),
		...((placer as boolean) && { placer: true as const })
	};
	if (read.operator === '÷') {
		const line = seen.get('quotient') ?? seen.get('calcul')!;
		if (dividendIsDecimal && chosen === 'entier') {
			fail(line, 'quotient: entier impossible avec un dividende décimal (quotient: décimal)');
		} else if (divisionAddedZeros(spec) === null) {
			fail(
				line,
				`le quotient ne s’arrête pas au millième : division décimale exacte seulement (ex. 785 ÷ 4)`
			);
		}
		if (errors.length > 0) return { type: 'operation', source, spec: null, errors };
	}
	return {
		type: 'operation',
		source,
		spec,
		errors,
		...(caseIndex !== undefined && { caseIndex })
	};
}

/**
 * Analyser un bloc repéré dans les lignes d'un document : `end` EXCLU, la
 * fence de fin pour un bloc fermé, la ligne qui suit le bloc sinon.
 */
export function parseOperation(
	lines: string[],
	startIndex: number,
	end: number
): { node: OperationNode } {
	const body = lines.slice(startIndex + 1, end);
	const node = parseOperationContent(body.join('\n'));
	const closed = end > startIndex && BLOCK_END_REGEX.test(lines[end] ?? '');
	if (closed) return { node };
	return {
		node: {
			...node,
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
