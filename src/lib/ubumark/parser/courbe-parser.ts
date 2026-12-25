/**
 * Bloc ```courbe — analyse du texte
 * =================================
 *
 * Lit un bloc ```courbe en `CourbeNode`. Toutes les expressions sont en syntaxe
 * maison mathAST (`parseCustom`) : `2*x+1`, `1/(x-2)`, `sqrt(2)`, `\pi`.
 *
 * ```courbe
 * x: -4 ; 6
 * y: -8 ; 12
 * grille: 1 ; 2
 * repere: orthonormé
 * f(x) = -(x+2)*(x-4)   bleu   nom=C_f
 * g(x) = 2*x+1 sur [-1 ; 4]   rouge pointillé
 * u(n) = 2*n+1 pour n de 0 à 8   bleu   nom=u
 * v(0) = 1 ; v(n+1) = 0.5*v(n)+2 pour n de 0 à 9   rouge
 * points: A(-2;0), B(4;0), M(2 ; f(2))
 * asymptotes: x=2 ; y=1
 * aire: f ; -2 ; 4
 * aire: f ; g ; 0 ; 3 hachures
 * taille: moyenne
 * description: Parabole tournée vers le bas.
 * ```
 *
 * Repère à points à placer (une question) : `placer: A=(2 ; 3) ; B=(-1 ; 2)`
 * (1 à 6 points nommés d'une majuscule, ou un point seul sans nom), chaque
 * point sur un nœud de la grille et dans la fenêtre ; `case: N` est posée par
 * le générateur. Titres des axes : `axes: x = Durée (min) ; y = Température (°C)`.
 *
 * Droite à tracer (une question) : `tracer: y = 2x - 1` (réduite, `x = 3`, ou
 * cartésienne `2x + 3y - 6 = 0`), jamais avec `placer:` ; la droite doit passer par
 * au moins deux nœuds de la grille dans la fenêtre.
 *
 * Vecteur à tracer (une question) : `tracer: vecteur (3 ; -2)`, nommé
 * `tracer: vecteur u = (3 ; -2)`, origine imposée `… depuis A` (A de `points:`) ;
 * coordonnées multiples du pas de la grille, vecteur non nul qui tient dans la
 * fenêtre.
 *
 * Courbe à tracer point par point (une question, outil 60) :
 * `tracer: courbe y = x^2 - 1 sur [-3 ; 3]`, nommée `tracer: courbe f(x) = …`,
 * `… avec 5 points` ; sans `sur`, la fenêtre en x. Les bornes de l'intervalle sont
 * des nœuds de la courbe ; par défaut, l'élève pose tous les nœuds d'abscisse
 * entière (au moins 3).
 *
 * Escalier à construire (une question) : `construire N` (1 à 6) à la place
 * d'`escalier` sur la ligne d'une suite récurrente (`u(0) = 0 ; u(n+1) =
 * sqrt(2*u(n)+3) pour n de 0 à 3 construire 3`) ; les rangs partent du premier
 * terme et couvrent N termes, chaque coin (u_{k−1} ; u_k) est dans la fenêtre, deux
 * termes consécutifs sont séparés d'au moins deux marges ; jamais avec `placer:`,
 * `tracer:` ni `données:`.
 *
 * Les variables de template (`{{a}}`) sont remplacées AVANT l'analyse : une
 * valeur négative produit donc `x--2` ou `+-3`, normalisés ici.
 *
 * Une erreur ne fait pas disparaître le bloc : le nœud est rendu avec ses
 * messages situés (n° de ligne) et sans figure (décision Q48).
 *
 * @module ubumark/parser/courbe-parser
 */

import { bodyOpensParagraph } from './block-closure';
import { unnestedLine } from './nested-line';
import type {
	CourbeArea,
	CourbeAsymptote,
	CourbeAxisTitles,
	CourbeBlockRange,
	CourbeData,
	CourbeRightAxis,
	CourbeColor,
	CourbeDomain,
	CourbeFunction,
	CourbeGrid,
	CourbeSequence,
	CourbeSequenceTerm,
	CourbeIssue,
	CourbeLabel,
	CourbeLineToTrace,
	CourbeVectorToTrace,
	CourbeCurveToTrace,
	CourbeGivenVector,
	CourbeNode,
	CourbePoint,
	CourbeSize,
	CourbeSpec,
	CourbeStaircaseToBuild,
	CourbeTangent,
	CourbeTarget,
	CourbeWindow
} from '../types/courbe';
import {
	COURBE_DATA_COLOR,
	COURBE_LIMITS,
	COURBE_RIGHT_DATA_COLOR,
	COURBE_SIZES,
	courbeRangeProblem
} from '../types/courbe';
import { rightAxisProblem } from '../utils/courbe-scene';
import { orthonormalProblem } from '../utils/courbe-frame';
import { resolveNamedColor } from '#lib/theme/named-colors.ts';
import type { MathNode } from '#lib/mathAST/types.ts';
import { parseCustom } from '#lib/mathAST/parser/custom/index.ts';
import { compile } from '#lib/mathAST/eval/compile.ts';
import { transformAST } from '#lib/mathAST/visitor.ts';
import { variable } from '#lib/mathAST/factory.ts';
import { differentiate } from '#lib/mathAST/differentiation/index.ts';
import { computeSequenceTerms, PREV_TERM_VARIABLE } from '#lib/grapheur/sequence.ts';
import {
	isGridNode,
	isInWindow,
	courbeGridSteps,
	type CourbeGridSpec,
	type CourbePlacedPoint
} from '../utils/courbe-placer';
import { lineCoefficients, lineNodes } from '../utils/courbe-tracer';
import { vectorProblem } from '../utils/courbe-vecteur';
import {
	curveEvaluator,
	curveExpressionText,
	curveNodes,
	curveProblem,
	integerCurveNodes
} from '../utils/courbe-tracee';
import { buildMargin, termName, twoDecimals } from '../utils/courbe-construire';
import {
	combinationCoords,
	isCombinationText,
	readCombination,
	readGivenVectors
} from '../utils/courbe-combinaison';

// ============================================================================
// CONSTANTES
// ============================================================================

const COURBE_BLOCK_START_REGEX = /^```courbe\s*$/;
const BLOCK_END_REGEX = /^```\s*$/;

/** `f(x) = …` — nom de fonction, variable, reste de la ligne */
const FUNCTION_LINE_REGEX =
	/^([A-Za-z][A-Za-z0-9]*)\s*\(\s*([A-Za-z][A-Za-z0-9]*)\s*\)\s*=\s*(.*)$/;

/**
 * `v(0) = …` ou `v(n+1) = …` : terme d'une suite, argument qui n'est pas un
 * simple nom (sinon c'est `FUNCTION_LINE_REGEX`).
 */
const SEQUENCE_TERM_LINE_REGEX = /^([A-Za-z][A-Za-z0-9]*)\s*\(\s*([^()]+?)\s*\)\s*=\s*(.*)$/;

/** Relation de récurrence, après le « ; » : `v(n+1) = …` */
const RECURRENCE_REGEX = /^([A-Za-z][A-Za-z0-9]*)\s*\(\s*n\s*\+\s*1\s*\)\s*=\s*(.*)$/;

/** Rangs dessinés, en fin de ligne : `pour n de 0 à 8` (`a` accepté pour `à`) */
const RANKS_REGEX = /\s+pour\s+n\s+de\s+(.+?)\s+(?:à|a)\s+(.+)$/;

/** `clé: valeur` */
const KEY_LINE_REGEX = /^([A-Za-zÀ-ÿ]+)\s*:\s*(.*)$/;

/** Nom de courbe accepté : `C_f`, `C_{f}`, `\mathcal{C}_f`, `\mathcal{C}_{g}`, `C` */
const LABEL_REGEX =
	/^(?:\\mathcal\{([A-Za-z])\}|([A-Za-z]))(?:_(?:\{([A-Za-z0-9']{1,3})\}|([A-Za-z0-9])))?$/;

/** Nom de point : une lettre, éventuellement suivie de chiffres ou de primes */
const POINT_NAME_REGEX = /^[A-Za-z][A-Za-z0-9']*$/;

const KNOWN_KEYS = [
	'x',
	'y',
	'grille',
	'points',
	'asymptotes',
	'aire',
	'tangente',
	'taille',
	'repere',
	'description',
	'placer',
	'tracer',
	'axes',
	'case',
	'vecteurs',
	'données',
	'données droite',
	'droite',
	'solution'
] as const;

/** Autre orthographe d'une clé (accent en moins ou en plus) */
const KEY_ALIASES: Record<string, string> = { donnees: 'données', repère: 'repere' };

/** Seule valeur de `repere:`, avec ou sans accent */
const ORTHONORMAL_REGEX = /^orthonorm[ée]$/i;

/** `données droite: (…) ; (…)` : série lue sur l'axe de droite (outil 115), clé de deux mots */
const RIGHT_DATA_LINE_REGEX = /^(donn[ée]es\s+droite)\s*:\s*(.*)$/i;

/** `A=(2 ; 3)`, ou `(2 ; 3)` pour un point seul : nom éventuel, coordonnées */
const TARGET_REGEX = /^(?:([^=\s()]+)\s*=\s*)?\((.*)\)$/;

/** Point à placer masqué (`A=?`, ou `?` pour un point seul) : énoncé d'une évaluation notée */
const MASKED_TARGET_REGEX = /^(?:([A-Z])\s*=\s*)?\?$/;

/**
 * Points masqués (`masked-value.ts`) : leurs coordonnées sont de remplacement,
 * ni nœud ni fenêtre à vérifier. Un objet par point, jamais réutilisé.
 */
const maskedTargets = new WeakSet<CourbeTarget>();

/** Droite à tracer masquée (`tracer: ?`) : énoncé d'une évaluation notée */
const MASKED_EQUATION = '?';

/** `x = Durée (min)` : axe, titre */
const AXIS_TITLE_REGEX = /^([^=\s]+)\s*=\s*(.*)$/;

const DASHED_WORDS = new Set(['pointillé', 'pointille', 'pointillés', 'pointilles']);

/** Option d'une suite récurrente : escalier dans le repère (u_n ; u_{n+1}) */
const STAIRCASE_WORD = 'escalier';

/** Option de l'escalier : rappels et étiquettes u_0, u_1… sur l'axe des abscisses */
const TERMS_WORD = 'termes';

/** Option d'une suite récurrente, suivie d'un nombre : l'élève construit l'escalier (question) */
const BUILD_WORD = 'construire';

// ============================================================================
// DÉTECTION
// ============================================================================

export function isCourbeBlockStart(line: string): boolean {
	return COURBE_BLOCK_START_REGEX.test(line);
}

/** Blocs ```courbe d'une liste de lignes (indices inclusifs, clôtures comprises). */
/** Ligne qui a la forme d'une ligne de bloc courbe (clé connue ou `f(x) = …`) */
function looksLikeCourbeLine(line: string): boolean {
	const trimmed = line.trim();
	if (FUNCTION_LINE_REGEX.test(trimmed) || SEQUENCE_TERM_LINE_REGEX.test(trimmed)) return true;
	const right = RIGHT_DATA_LINE_REGEX.exec(trimmed);
	if (right !== null) return right[2].trim().startsWith('(');
	const kv = KEY_LINE_REGEX.exec(trimmed);
	if (kv === null) return false;
	const key = canonicalKey(kv[1]);
	// « Données : voir le tableau » est de la prose : la clé n'est reconnue que suivie d'un point
	if (key === 'données') return kv[2].trim().startsWith('(');
	// « Droite : voir la figure » est de la prose : `droite: 0 ; 1000` a toujours un point-virgule
	if (key === 'droite') return kv[2].includes(';');
	// « Repère : voir le livre » est de la prose
	if (key === 'repere') return ORTHONORMAL_REGEX.test(kv[2].trim());
	return (KNOWN_KEYS as readonly string[]).includes(key);
}

/**
 * Blocs ```courbe d'une liste de lignes (indices inclusifs, clôtures comprises).
 *
 * Bloc NON FERMÉ (fin du document, ou autre clôture d'ouverture ```python
 * avant toute clôture nue) : il s'arrête à sa dernière ligne qui a la forme
 * d'une ligne de courbe, pour ne pas avaler la suite du document.
 */
export function findCourbeBlocks(lines: string[]): CourbeBlockRange[] {
	const blocks: CourbeBlockRange[] = [];
	let i = 0;
	while (i < lines.length) {
		if (isCourbeBlockStart(lines[i])) {
			const startIndex = i;
			let j = i + 1;
			while (j < lines.length && !BLOCK_END_REGEX.test(lines[j]) && !lines[j].startsWith('```'))
				j++;
			// ⚠️ Un ``` plus loin ne ferme le bloc que si TOUT ce qui les sépare a
			// la forme d'une ligne de courbe : sinon il avalait le texte, et ouvrait
			// un bloc de code jamais refermé (Q25, revue du lot 2).
			const body = lines.slice(startIndex + 1, j);
			const closes = !bodyOpensParagraph(body, looksLikeCourbeLine);
			if (j < lines.length && BLOCK_END_REGEX.test(lines[j]) && closes) {
				blocks.push({ startIndex, endIndex: j, closed: true });
				i = j + 1;
				continue;
			}
			let end = startIndex;
			for (let k = startIndex + 1; k < j; k++) {
				if (lines[k].trim() === '') continue;
				if (!looksLikeCourbeLine(lines[k])) break;
				end = k;
			}
			blocks.push({ startIndex, endIndex: end, closed: false });
			i = end + 1;
			continue;
		}
		i++;
	}
	return blocks;
}

/** Ligne du geste d'un bloc : `placer:` (points) ou `tracer:` (droite) */
const GESTURE_LINE_REGEX = /^\s*(?:placer|tracer)\s*:/i;

/** Ligne d'une suite à escalier à construire (`… construire 3`) */
const BUILD_LINE_REGEX = /^\s*[A-Za-z][A-Za-z0-9]*\s*\(.*\)\s*=.*\sconstruire(?:\s|$)/i;

/** `solution: oui` : la réponse est dessinée, l'élève n'a rien à faire (pas de case) */
const SOLVED_LINE_REGEX = /^\s*solution\s*:\s*oui\s*$/i;

/**
 * Les repères à points à placer (`placer:`) ou à droite à tracer (`tracer:`)
 * d'un énoncé, délimités comme le
 * parseur : corps sans clôtures, fermeture, et `nested` pour un bloc en
 * retrait, cité ou ouvert sur la ligne d'un item (l'élève ne pourrait pas y
 * répondre : sa case n'est pas créée). Un repère `solution: oui` n'en est pas un :
 * sa réponse est dessinée.
 */
export function findCourbesToPlace(markdown: string): {
	startIndex: number;
	body: string[];
	closed: boolean;
	nested: boolean;
}[] {
	const lines = markdown.split('\n');
	const plain = lines.map(unnestedLine);
	return findCourbeBlocks(plain)
		.map((block) => {
			const closed = block.closed !== false;
			const body = plain.slice(block.startIndex + 1, closed ? block.endIndex : block.endIndex + 1);
			return {
				startIndex: block.startIndex,
				body,
				closed,
				nested: lines[block.startIndex] !== plain[block.startIndex]
			};
		})
		.filter(
			(block) =>
				block.body.some((line) => GESTURE_LINE_REGEX.test(line) || BUILD_LINE_REGEX.test(line)) &&
				!block.body.some((line) => SOLVED_LINE_REGEX.test(line))
		);
}

/** L'énoncé a-t-il un repère à points à placer ou à droite à tracer ? */
export function hasCourbeToPlace(markdown: string): boolean {
	return findCourbesToPlace(markdown).length > 0;
}

// ============================================================================
// EXPRESSIONS
// ============================================================================

/** Erreur située, levée pendant l'analyse d'une ligne puis convertie en `CourbeIssue`. */
class LineError extends Error {}

/**
 * Normaliser ce que la substitution des variables de template laisse derrière
 * elle : `x--2` → `x+2`, `+-3` → `-3`, décimal `0{,}5` → `0.5`, `π` → `\pi`.
 */
export function normalizeCourbeExpression(raw: string): string {
	let s = raw.trim().replace(/\{,\}/g, '.').replace(/π/g, '\\pi');
	s = s.replace(/(?<![\\A-Za-z])pi(?![A-Za-z])/g, '\\pi');
	let previous = '';
	while (previous !== s) {
		previous = s;
		s = s
			.replace(/-\s*-/g, '+')
			.replace(/\+\s*-/g, '-')
			.replace(/-\s*\+/g, '-')
			.replace(/\+\s*\+/g, '+');
	}
	// Un `+` laissé en tête (`+3` après `--3` en début d'expression) est superflu
	return s.replace(/^\+\s*/, '').replace(/([(=;,]\s*)\+/g, '$1');
}

/** Noms des variables libres d'un AST (parcours générique de l'arbre). */
function collectVariables(node: unknown, found: Set<string>): Set<string> {
	if (Array.isArray(node)) {
		for (const child of node) collectVariables(child, found);
		return found;
	}
	if (node === null || typeof node !== 'object') return found;
	const record = node as Record<string, unknown>;
	if (record.type === 'variable' && typeof record.name === 'string') {
		found.add(record.name);
		return found;
	}
	for (const value of Object.values(record)) collectVariables(value, found);
	return found;
}

function parseExpression(expression: string): MathNode {
	try {
		return parseCustom(expression);
	} catch (error) {
		const detail = error instanceof Error ? ` (${error.message})` : '';
		throw new LineError(`expression illisible « ${expression} »${detail}`);
	}
}

type FunctionTable = Map<string, { evaluate: (x: number) => number; domain: CourbeDomain | null }>;

/** x appartient-il au domaine (bornes ouvertes exclues) ? */
function inDomain(x: number, domain: CourbeDomain | null): boolean {
	if (domain === null) return true;
	const aboveMin = domain.minOpen ? x > domain.min : x >= domain.min;
	const belowMax = domain.maxOpen ? x < domain.max : x <= domain.max;
	return aboveMin && belowMax;
}

function formatDomain(d: CourbeDomain): string {
	return `${d.minOpen ? ']' : '['}${formatPlain(d.min)} ; ${formatPlain(d.max)}${d.maxOpen ? '[' : ']'}`;
}

/**
 * Remplacer chaque appel `f(…)` d'une fonction déclarée par sa valeur
 * numérique : `M(2 ; f(2))` place M sur la courbe (Q54).
 */
function substituteCalls(expression: string, functions: FunctionTable): string {
	let result = '';
	let i = 0;
	while (i < expression.length) {
		const match = /^[A-Za-z][A-Za-z0-9]*/.exec(expression.slice(i));
		const preceded = i > 0 && /[\\A-Za-z0-9]/.test(expression[i - 1]);
		if (match && !preceded && expression[i + match[0].length] === '(') {
			const name = match[0];
			const open = i + name.length;
			const close = matchingParen(expression, open);
			const fn = functions.get(name);
			if (fn && close !== -1) {
				const argument = evaluateConstant(expression.slice(open + 1, close), functions);
				if (!inDomain(argument, fn.domain) && fn.domain !== null) {
					throw new LineError(
						`${name}(${formatPlain(argument)}) : ${formatPlain(argument)} n'est pas dans le domaine ${formatDomain(fn.domain)} de ${name}`
					);
				}
				const value = fn.evaluate(argument);
				if (!Number.isFinite(value)) {
					throw new LineError(`${name}(${formatPlain(argument)}) n'est pas défini`);
				}
				result += `(${value})`;
				i = close + 1;
				continue;
			}
		}
		result += expression[i];
		i++;
	}
	return result;
}

function matchingParen(text: string, open: number): number {
	let depth = 0;
	for (let i = open; i < text.length; i++) {
		if (text[i] === '(') depth++;
		else if (text[i] === ')') {
			depth--;
			if (depth === 0) return i;
		}
	}
	return -1;
}

/** Valeur numérique d'une expression sans variable (`3/2`, `\pi`, `f(2)+1`). */
function evaluateConstant(raw: string, functions: FunctionTable = new Map()): number {
	const normalized = normalizeCourbeExpression(raw);
	if (normalized === '') throw new LineError('valeur manquante');
	const substituted = substituteCalls(normalized, functions);
	const ast = parseExpression(substituted);
	const free = [...collectVariables(ast, new Set())];
	if (free.length > 0) {
		const call = /^([A-Za-z][A-Za-z0-9]*)\(/.exec(normalized);
		if (call && !functions.has(call[1])) {
			throw new LineError(`fonction inconnue « ${call[1]} »`);
		}
		throw new LineError(`« ${raw.trim()} » n'est pas un nombre (variable ${free.join(', ')})`);
	}
	let value: number;
	try {
		value = compile(ast)({});
	} catch {
		throw new LineError(`« ${raw.trim()} » ne se calcule pas`);
	}
	if (!Number.isFinite(value)) throw new LineError(`« ${raw.trim()} » n'est pas un nombre fini`);
	return value;
}

function formatPlain(value: number): string {
	return String(Number(value.toPrecision(12)));
}

/** Séparer sur un séparateur hors parenthèses et crochets. */
function splitTopLevel(text: string, separator: string): string[] {
	const parts: string[] = [];
	let depth = 0;
	let current = '';
	for (const char of text) {
		if (char === '(' || char === '[' || char === '{') depth++;
		if (char === ')' || char === ']' || char === '}') depth--;
		if (char === separator && depth === 0) {
			parts.push(current);
			current = '';
		} else {
			current += char;
		}
	}
	parts.push(current);
	return parts.map((p) => p.trim());
}

function parsePair(value: string, what: string): [number, number] {
	// Le point-virgule sépare les bornes : la virgule y est décimale (`x: -2,5 ; 3`, D40)
	const parts = splitTopLevel(decimalPoint(value), ';');
	if (parts.length !== 2 || parts.some((p) => p === '')) {
		throw new LineError(`${what} attend deux valeurs séparées par « ; » (ex. -4 ; 6)`);
	}
	return [evaluateConstant(parts[0]), evaluateConstant(parts[1])];
}

/** Virgule décimale (`1,5`) lue comme un point (`1.5`) : `x:`, `y:`, `grille:` et `placer:` */
function decimalPoint(raw: string): string {
	return raw.replace(/(\d),(\d)/g, '$1.$2');
}

// ============================================================================
// LIGNES
// ============================================================================

function parseLabel(raw: string): CourbeLabel {
	const match = LABEL_REGEX.exec(raw);
	if (!match) {
		throw new LineError(
			`nom de courbe « ${raw} » non pris en charge (écrire par exemple C_f ou \\mathcal{C}_f)`
		);
	}
	return {
		latex: raw,
		base: match[1] ?? match[2],
		sub: match[3] ?? match[4] ?? null,
		calligraphic: match[1] !== undefined
	};
}

function parseDomain(raw: string): CourbeDomain {
	const match = /^([[\]])\s*(.+?)\s*;\s*(.+?)\s*([[\]])$/.exec(raw.trim());
	if (!match) {
		throw new LineError(`intervalle « ${raw.trim()} » mal écrit (ex. [0 ; 6] ou ]0 ; 6])`);
	}
	const min = evaluateConstant(match[2]);
	const max = evaluateConstant(match[3]);
	if (!(min < max))
		throw new LineError(
			`intervalle « ${raw.trim()} » vide : la borne de gauche doit être la plus petite`
		);
	return { min, max, minOpen: match[1] === ']', maxOpen: match[4] === '[' };
}

function isOption(token: string): boolean {
	return (
		resolveNamedColor(token) !== null ||
		DASHED_WORDS.has(token.toLowerCase()) ||
		token.toLowerCase() === STAIRCASE_WORD ||
		token.toLowerCase() === TERMS_WORD ||
		token.startsWith('nom=')
	);
}

interface LineOptions {
	body: string;
	color: CourbeColor;
	dashed: boolean;
	label: CourbeLabel | null;
	staircase: boolean;
	terms: boolean;
	/** `construire N` : nombre de termes à construire, null sans le mot */
	build: number | null;
}

/** Les options sont les derniers mots de la ligne : on les retire par la droite. */
function splitOptions(rest: string): LineOptions {
	const tokens = rest.trim().split(/\s+/);
	let color: CourbeColor = 'bleu';
	let dashed = false;
	let label: CourbeLabel | null = null;
	let staircase = false;
	let terms = false;
	let build: number | null = null;
	while (tokens.length > 1) {
		const last = tokens[tokens.length - 1];
		// `construire N` : deux mots, le nombre en dernier
		if (tokens.length > 2 && tokens[tokens.length - 2].toLowerCase() === BUILD_WORD) {
			if (build !== null) throw new LineError(`« ${BUILD_WORD} » écrit deux fois`);
			tokens.splice(-2);
			build = parseBuildCount(last);
			continue;
		}
		if (last.toLowerCase() === BUILD_WORD) {
			throw new LineError(
				`${BUILD_WORD} attend le nombre de termes à construire (ex. ${BUILD_WORD} 4)`
			);
		}
		if (!isOption(last)) break;
		const token = tokens.pop() as string;
		const lower = token.toLowerCase();
		if (token.startsWith('nom=')) label = parseLabel(token.slice(4));
		else if (DASHED_WORDS.has(lower)) dashed = true;
		else if (lower === STAIRCASE_WORD) staircase = true;
		else if (lower === TERMS_WORD) terms = true;
		else color = resolveNamedColor(lower) ?? color;
	}
	return { body: tokens.join(' '), color, dashed, label, staircase, terms, build };
}

/** `construire N` : N entier de 1 à `COURBE_LIMITS.buildTerms` */
function parseBuildCount(raw: string): number {
	const max = COURBE_LIMITS.buildTerms;
	const count = /^\d+$/.test(raw) ? Number(raw) : Number.NaN;
	if (!(count >= 1 && count <= max)) {
		throw new LineError(
			`${BUILD_WORD} ${raw} : un nombre entier de termes à construire, de 1 à ${max}`
		);
	}
	return count;
}

function parseFunctionLine(
	name: string,
	variable: string,
	rest: string,
	line: number
): CourbeFunction {
	if (variable !== 'x') {
		throw new LineError(`la fonction ${name} doit être écrite en x, pas en ${variable}`);
	}
	if (name === 'x' || name === 'y')
		throw new LineError(`« ${name} » ne peut pas nommer une fonction`);

	const { body: withDomain, color, dashed, label, staircase, terms, build } = splitOptions(rest);
	if (staircase || terms || build !== null) {
		const word = build !== null ? BUILD_WORD : staircase ? STAIRCASE_WORD : TERMS_WORD;
		throw new LineError(
			`« ${word} » s'emploie avec une suite récurrente, pas avec la fonction ${name}`
		);
	}
	let body = withDomain;
	let domain: CourbeDomain | null = null;
	const sur = /\s+sur\s+([[\]].*)$/.exec(body);
	if (sur) {
		domain = parseDomain(sur[1]);
		body = body.slice(0, sur.index);
	}

	const expression = normalizeCourbeExpression(body);
	if (expression === '') throw new LineError(`expression de ${name} manquante`);
	const ast = parseExpression(expression);
	const others = [...collectVariables(ast, new Set())].filter((v) => v !== 'x');
	if (others.length > 0) {
		throw new LineError(
			`la fonction ${name} doit être écrite en x seulement (« ${others.join(', ')} » inconnu)`
		);
	}
	try {
		compile(ast);
	} catch (error) {
		const detail = error instanceof Error ? ` (${error.message})` : '';
		throw new LineError(`expression de ${name} illisible${detail}`);
	}
	return { name, expression, ast, domain, color, dashed, label, line };
}

function parsePoints(value: string, functions: FunctionTable, line: number): CourbePoint[] {
	const points: CourbePoint[] = [];
	const items = splitTopLevel(value, ',');
	if (items.length > COURBE_LIMITS.points) {
		throw new LineError(`au plus ${COURBE_LIMITS.points} points par figure`);
	}
	for (const item of items) {
		if (item === '') continue;
		const open = item.indexOf('(');
		const name = open === -1 ? item : item.slice(0, open).trim();
		if (open === -1 || !item.endsWith(')') || !POINT_NAME_REGEX.test(name)) {
			throw new LineError(`point « ${item} » mal écrit (ex. A(1 ; 2))`);
		}
		const coords = splitTopLevel(item.slice(open + 1, -1), ';');
		if (coords.length !== 2) {
			throw new LineError(`point ${name} : deux coordonnées séparées par « ; » attendues`);
		}
		points.push({
			name,
			x: evaluateConstant(coords[0], functions),
			y: evaluateConstant(coords[1], functions),
			line
		});
	}
	return points;
}

/** Clé en minuscules, alias sans accent ramené à la clé accentuée */
function canonicalKey(raw: string): string {
	const lower = raw.toLowerCase();
	return KEY_ALIASES[lower] ?? lower;
}

/**
 * `données: (6 ; 8) ; (8 ; 11) ; …` : 2 à `COURBE_LIMITS.dataPoints` points, abscisses
 * distinctes, rendus triés par abscisse (une courbe de données se lit de gauche à droite).
 */
function parseData(raw: string, line: number, key = 'données'): CourbeData {
	const { body: value, color } = splitDataColor(raw, key);
	const items = splitTopLevel(decimalPoint(value), ';').filter((item) => item !== '');
	if (items.length > COURBE_LIMITS.dataPoints) {
		throw new LineError(`${key} : au plus ${COURBE_LIMITS.dataPoints} points`);
	}
	const points = items.map((item) => {
		if (!item.startsWith('(') || !item.endsWith(')')) {
			throw new LineError(`${key} : point « ${item} » mal écrit (ex. (6 ; 8))`);
		}
		const coords = splitTopLevel(item.slice(1, -1), ';');
		if (coords.length !== 2 || coords.some((c) => c === '')) {
			throw new LineError(`${key} : point « ${item} » : deux coordonnées séparées par « ; »`);
		}
		// Arrondi à 12 chiffres : `0,1+0,2` et `0,3` sont la même abscisse
		return {
			x: Number(evaluateConstant(coords[0]).toPrecision(12)),
			y: Number(evaluateConstant(coords[1]).toPrecision(12))
		};
	});
	if (points.length < 2) {
		throw new LineError(`${key} : au moins deux points à relier (ex. (6 ; 8) ; (8 ; 11))`);
	}
	points.sort((a, b) => a.x - b.x);
	for (let i = 1; i < points.length; i++) {
		if (points[i].x === points[i - 1].x) {
			throw new LineError(
				`${key} : deux points de même abscisse (${formatPlain(points[i].x)}) : une courbe de données n'en a qu'un par abscisse`
			);
		}
	}
	return { points, line, ...(color !== undefined && { color }) };
}

/** Couleur en fin de ligne de données (`… ; (2024 ; 45)   rouge`), seul mot permis après les points */
function splitDataColor(value: string, key: string): { body: string; color?: CourbeColor } {
	const match = /^(.*\))\s+([^\s()]+)$/.exec(value.trim());
	if (match === null) return { body: value };
	const color = resolveNamedColor(match[2]);
	if (color === null) {
		throw new LineError(
			`${key} : « ${match[2]} » n'est pas une couleur (bleu, rouge, vert…), seul mot permis après les points`
		);
	}
	return { body: match[1], color };
}

function parseAsymptotes(value: string, line: number): CourbeAsymptote[] {
	return splitTopLevel(value, ';')
		.filter((p) => p !== '')
		.map((part) => {
			const match = /^([xy])\s*=\s*(.+)$/.exec(part);
			if (!match) throw new LineError(`asymptote « ${part} » mal écrite (ex. x=2 ou y=1)`);
			return {
				kind: match[1] === 'x' ? ('vertical' as const) : ('horizontal' as const),
				value: evaluateConstant(match[2]),
				line
			};
		});
}

/** `aire: … hachures` : motif hachuré au lieu du fond uni */
const AREA_HATCH_REGEX = /\s+hachures$/;

function parseArea(value: string, functionNames: Set<string>, line: number): CourbeArea {
	const body = value.replace(AREA_HATCH_REGEX, '');
	const parts = splitTopLevel(body, ';');
	if (parts.length !== 3 && parts.length !== 4) {
		throw new LineError(
			'aire attend « fonction ; a ; b » (ex. f ; 0 ; 2) ou « fonction ; fonction ; a ; b »'
		);
	}
	const names = parts.slice(0, -2);
	const [a, b] = parts.slice(-2);
	const unknown = names.find((name) => !functionNames.has(name));
	if (unknown !== undefined) throw new LineError(`aire : fonction « ${unknown} » inconnue`);
	const [functionName, secondName] = names;
	if (secondName === functionName) {
		throw new LineError(
			`aire : deux courbes différentes attendues (« ${functionName} » deux fois)`
		);
	}
	const from = evaluateConstant(a);
	const to = evaluateConstant(b);
	if (!(from < to)) throw new LineError(`aire : la borne a (${a}) doit être inférieure à b (${b})`);
	return {
		functionName,
		...(secondName === undefined ? {} : { secondName }),
		...(body === value ? {} : { hatched: true }),
		from,
		to,
		line
	};
}

/**
 * `tangente: f ; 1` : point de contact et pente. Dérivée exacte (mathAST), sinon
 * différence centrée ; une valeur non finie (f non définie, non dérivable) est une
 * erreur située, pas une droite fausse.
 */
function parseTangent(
	value: string,
	functions: CourbeFunction[],
	table: FunctionTable,
	line: number
): CourbeTangent {
	const parts = splitTopLevel(value, ';');
	if (parts.length !== 2 || parts.some((p) => p === '')) {
		throw new LineError('tangente attend « fonction ; abscisse » (ex. f ; 1)');
	}
	const [functionName, abscissa] = parts;
	const fn = functions.find((f) => f.name === functionName);
	const entry = table.get(functionName);
	if (!fn || !entry) throw new LineError(`tangente : fonction « ${functionName} » inconnue`);
	const x = evaluateConstant(abscissa, table);
	if (!inDomain(x, entry.domain)) {
		throw new LineError(
			`tangente : ${formatPlain(x)} n'est pas dans le domaine ${formatDomain(entry.domain!)} de ${functionName}`
		);
	}
	const y = entry.evaluate(x);
	if (!Number.isFinite(y)) {
		throw new LineError(`tangente : ${functionName}(${formatPlain(x)}) n'est pas défini`);
	}
	let slope = Number.NaN;
	try {
		slope = compile(differentiate(fn.ast))({ x });
	} catch {
		// Dérivée symbolique indisponible : différence centrée ci-dessous
	}
	if (!Number.isFinite(slope)) {
		const h = 1e-6 * Math.max(1, Math.abs(x));
		const left = entry.evaluate(x - h);
		const right = entry.evaluate(x + h);
		slope = (right - left) / (2 * h);
		const oneSided = [(right - y) / h, (y - left) / h];
		const agree = oneSided.every((s) => Math.abs(s - slope) <= 1e-3 * Math.max(1, Math.abs(slope)));
		if (!Number.isFinite(slope) || !agree) {
			throw new LineError(`tangente : ${functionName} n'est pas dérivable en ${formatPlain(x)}`);
		}
	}
	return { functionName, x, y, slope, line };
}

// ============================================================================
// SUITES
// ============================================================================

/** Rang : entier, représentable exactement (au-delà de 2^53, `n++` n'avance plus). */
function parseRank(raw: string, what: string): number {
	const value = evaluateConstant(raw);
	if (!Number.isSafeInteger(value)) {
		throw new LineError(`${what} « ${raw.trim()} » doit être un entier`);
	}
	return value;
}

/** `pour n de 0 à 8` retiré de la fin du corps ; rangs vérifiés. */
function splitRanks(body: string, name: string): { body: string; from: number; to: number } {
	const match = RANKS_REGEX.exec(body);
	if (!match) {
		throw new LineError(
			`suite ${name} : préciser les rangs à la fin, par exemple « pour n de 0 à 8 »`
		);
	}
	const from = parseRank(match[1], 'le premier rang');
	const to = parseRank(match[2], 'le dernier rang');
	if (from > to) {
		throw new LineError(
			`suite ${name} : le premier rang (${from}) doit être inférieur ou égal au dernier (${to})`
		);
	}
	return { body: body.slice(0, match.index), from, to };
}

/**
 * Lire l'expression d'une suite : en n, et pour une récurrence en `v(n)`,
 * réécrit en variable (`computeSequenceTerms` du grapheur).
 *
 * `parseCustom` ne lit `x(n)` comme un appel que pour f, g, h, u, v, w (`t(n)`
 * y devient `t*n`) : `v(n)` est donc réécrit en `(v_n)` AVANT l'analyse, puis
 * l'indice `v_n` en variable. Les parenthèses gardent `v(n)^v(n)` correct.
 */
function parseSequenceExpression(raw: string, name: string, recurrence: boolean): MathNode {
	const expression = normalizeCourbeExpression(raw);
	if (expression === '') throw new LineError(`expression de ${name} manquante`);
	const call = (args: string) => new RegExp(`(?<![A-Za-z0-9_\\\\])${name}\\s*\\(${args}`, 'g');
	const rewritten = recurrence
		? expression.replace(call('\\s*n\\s*\\)'), `(${name}_n)`)
		: expression;
	if (call('').test(rewritten)) {
		throw new LineError(
			recurrence
				? `dans la relation, seul ${name}(n) est accepté (récurrence d'ordre 1)`
				: `une suite explicite ${name}(n) ne peut pas utiliser ses propres termes : écrire ${name}(0) = … ; ${name}(n+1) = …`
		);
	}
	const parsed = parseExpression(rewritten);
	const ast = transformAST(parsed, {
		enterSubscript: (node) => {
			const isPrevious =
				recurrence &&
				node.base.type === 'variable' &&
				node.base.name === name &&
				node.subscript.type === 'variable' &&
				node.subscript.name === 'n';
			if (isPrevious) return variable(PREV_TERM_VARIABLE);
			throw new LineError(`indice non accepté dans l'expression de ${name}`);
		}
	});
	const unknown = [...collectVariables(ast, new Set())].filter(
		(v) => v !== 'n' && v !== PREV_TERM_VARIABLE
	);
	if (unknown.length > 0) {
		throw new LineError(
			`la suite ${name} doit être écrite en n${recurrence ? ` et ${name}(n)` : ''} seulement (« ${unknown.join(', ')} » inconnu)`
		);
	}
	try {
		compile(ast);
	} catch (error) {
		const detail = error instanceof Error ? ` (${error.message})` : '';
		throw new LineError(`expression de ${name} illisible${detail}`);
	}
	return ast;
}

/** Rangs cités dans un avertissement : les trois premiers, puis « … » */
function formatRanks(ranks: number[]): string {
	const shown = ranks.slice(0, 3).join(', ');
	return ranks.length > 3 ? `${shown}…` : shown;
}

/** Escalier à construire lu sur la ligne d'une suite, avant la fenêtre (marge) */
type ParsedBuild = Omit<CourbeStaircaseToBuild, 'margin'>;

interface ParsedSequence {
	sequence: CourbeSequence;
	/** `construire N` */
	build: ParsedBuild | null;
	/** Termes calculés, imputés au budget de la figure */
	computed: number;
	warnings: string[];
}

/**
 * Ligne de suite : `u(n) = 2*n+1 pour n de 0 à 8` (explicite, `arg` = n) ou
 * `v(0) = 1 ; v(n+1) = 0.5*v(n)+2 pour n de 0 à 9` (récurrente).
 *
 * Budget : au plus `sequenceTerms` termes calculés, `budgetLeft` pour la
 * figure ; un terme non fini ou démesuré ARRÊTE la récurrence.
 */
function parseSequenceLine(
	name: string,
	arg: string,
	rest: string,
	line: number,
	budgetLeft: number
): ParsedSequence {
	if (!/^[a-zA-Z]$/.test(name)) {
		throw new LineError(`nom de suite « ${name} » : une seule lettre (u, v, w…)`);
	}
	if (name === 'x' || name === 'y' || name === 'n') {
		throw new LineError(`« ${name} » ne peut pas nommer une suite`);
	}
	const options = splitOptions(rest);
	if (options.dashed) throw new LineError(`suite ${name} : pas de pointillé pour une suite`);
	const head = arg.replace(/\s+/g, '');
	const recurrence = head !== 'n';
	if (options.terms && !options.staircase) {
		throw new LineError(`suite ${name} : « ${TERMS_WORD} » s'emploie avec « ${STAIRCASE_WORD} »`);
	}
	if (options.staircase && !recurrence) {
		throw new LineError(
			`suite ${name} : l'escalier demande une suite récurrente (${name}(0) = … ; ${name}(n+1) = …)`
		);
	}
	const build = options.build;
	if (build !== null && options.staircase) {
		throw new LineError(
			`suite ${name} : « ${BUILD_WORD} » et « ${STAIRCASE_WORD} » ne vont pas ensemble (avec ${BUILD_WORD}, l'élève fait l'escalier lui-même)`
		);
	}
	if (build !== null && !recurrence) {
		throw new LineError(
			`suite ${name} : ${BUILD_WORD} demande une suite récurrente (${name}(0) = … ; ${name}(n+1) = …)`
		);
	}

	let firstTerm: CourbeSequenceTerm | null = null;
	let ranksBody: string;
	if (!recurrence) {
		ranksBody = options.body;
	} else {
		if (head === 'n+1') {
			throw new LineError(
				`récurrence sans premier terme : écrire ${name}(0) = … ; ${name}(n+1) = …`
			);
		}
		const parts = splitTopLevel(options.body, ';');
		if (parts.length < 2) {
			throw new LineError(
				`premier terme ${name}(${arg}) sans relation de récurrence : ajouter « ; ${name}(n+1) = … »`
			);
		}
		if (parts.length > 2) throw new LineError(`suite ${name} : un seul « ; » attendu`);
		const relation = RECURRENCE_REGEX.exec(parts[1]);
		if (!relation) {
			throw new LineError(`relation de récurrence mal écrite : attendu « ${name}(n+1) = … »`);
		}
		if (relation[1] !== name) {
			throw new LineError(
				`le premier terme est celui de ${name}, la relation porte sur ${relation[1]} : même nom attendu`
			);
		}
		firstTerm = {
			n: parseRank(arg, 'le rang du premier terme'),
			value: evaluateConstant(parts[0])
		};
		ranksBody = relation[2];
	}

	const ranks = splitRanks(ranksBody, name);
	const expressionText = ranks.body;
	const start = firstTerm ? firstTerm.n : ranks.from;
	if (firstTerm && firstTerm.n > ranks.from) {
		throw new LineError(
			`le premier terme ${name}(${firstTerm.n}) vient après le premier rang dessiné (${ranks.from})`
		);
	}
	if (build !== null && firstTerm) {
		const wanted = `pour n de ${firstTerm.n} à ${firstTerm.n + build}`;
		if (ranks.from !== firstTerm.n) {
			throw new LineError(
				`suite ${name} : ${BUILD_WORD} part du premier terme ${name}(${firstTerm.n}) : écrire « ${wanted} »`
			);
		}
		if (ranks.to - ranks.from < build) {
			throw new LineError(
				`suite ${name} : ${BUILD_WORD} ${build} demande ${build} termes après ${name}(${firstTerm.n}) : écrire « ${wanted} »`
			);
		}
	}
	const count = ranks.to - start + 1;
	if (count > COURBE_LIMITS.sequenceTerms) {
		throw new LineError(
			`suite ${name} : au plus ${COURBE_LIMITS.sequenceTerms} termes calculés (ici ${count})`
		);
	}
	if (count > budgetLeft) {
		throw new LineError(`au plus ${COURBE_LIMITS.totalSequenceTerms} termes de suites par figure`);
	}

	const ast = parseSequenceExpression(expressionText, name, recurrence);
	if ((options.staircase || build !== null) && collectVariables(ast, new Set()).has('n')) {
		throw new LineError(
			`suite ${name} : l'escalier demande une relation ${name}(n+1) = f(${name}(n)) sans n`
		);
	}
	const computedTerms = computeSequenceTerms(
		{
			mode: recurrence ? 'recurrence' : 'explicit',
			ast,
			firstIndex: start,
			firstTerm: firstTerm?.value ?? null
		},
		ranks.to
	);

	const warnings: string[] = [];
	let terms = computedTerms;
	if (recurrence) {
		const huge = terms.findIndex((t) => Math.abs(t.value) > COURBE_LIMITS.sequenceValue);
		if (huge !== -1) {
			warnings.push(
				`${name}(${terms[huge].n}) dépasse 10^12 en valeur absolue : calcul arrêté au rang ${terms[huge].n - 1}`
			);
			terms = terms.slice(0, huge);
		} else if (terms.length < count) {
			const next = start + terms.length;
			warnings.push(`${name}(${next}) n'est pas défini : calcul arrêté au rang ${next - 1}`);
		}
	} else if (terms.length < count) {
		const present = new Set(terms.map((t) => t.n));
		const missing: number[] = [];
		for (let n = start; n <= ranks.to; n++) if (!present.has(n)) missing.push(n);
		warnings.push(
			`${name} n'est pas définie au${missing.length > 1 ? 'x' : ''} rang${missing.length > 1 ? 's' : ''} ${formatRanks(missing)}`
		);
	}

	const expression = normalizeCourbeExpression(expressionText);
	let parsedBuild: ParsedBuild | null = null;
	if (build !== null && firstTerm) {
		if (terms.length < build + 1) {
			throw new LineError(
				`suite ${name} : ${name}(${firstTerm.n + terms.length}) ne se calcule pas, impossible de construire ${build} termes`
			);
		}
		parsedBuild = {
			sequenceName: name,
			firstIndex: firstTerm.n,
			start: firstTerm.value,
			terms: terms.slice(1, build + 1).map((t) => t.value),
			relation: relationInX(expression, name),
			line
		};
	}

	return {
		build: parsedBuild,
		sequence: {
			name,
			kind: recurrence ? 'recurrence' : 'explicite',
			expression,
			firstIndex: ranks.from,
			lastIndex: build !== null ? ranks.from : ranks.to,
			firstTerm,
			// Escalier à construire : le premier terme seul, les suivants sont les réponses
			terms: build !== null ? terms.slice(0, 1) : terms.filter((t) => t.n >= ranks.from),
			staircase:
				options.staircase || build !== null
					? {
							showTerms: options.terms || build !== null,
							relation: ast,
							...(build !== null && { build: true as const })
						}
					: null,
			color: options.color,
			label: options.label,
			line
		},
		computed: count,
		// Escalier à construire : les termes calculés ne sont pas dessinés, rien à signaler
		warnings: build !== null ? [] : warnings
	};
}

/**
 * La relation écrite en x, pour le juge : `sqrt(2*u(n)+3)` → `sqrt(2*(x)+3)` (même
 * réécriture que `parseSequenceExpression`, la relation est déjà vérifiée sans n)
 */
function relationInX(expression: string, name: string): string {
	const call = new RegExp(`(?<![A-Za-z0-9_\\\\])${name}\\s*\\(\\s*n\\s*\\)`, 'g');
	return expression.replace(call, '(x)');
}

// ============================================================================
// POINTS À PLACER, TITRES D'AXES
// ============================================================================

/**
 * Les points de `placer:` (`A=(2 ; 3) ; B=(-1 ; 2)`, ou `(2 ; 3)` pour un point
 * seul) : noms, coordonnées. Le nœud et la fenêtre se vérifient une fois la
 * figure lue (`targetProblem`).
 */
function parseTargets(value: string, functions: FunctionTable, line: number): CourbeTarget[] {
	if (value === '') throw new LineError('placer: attend au moins un point (ex. A=(2 ; 3))');
	const parts = splitTopLevel(value, ';');
	if (parts.some((part) => part === '')) {
		throw new LineError(`placer : ${value} — point vide (un « ; » en trop ?)`);
	}
	if (parts.length > COURBE_LIMITS.targets) {
		throw new LineError(`placer : ${COURBE_LIMITS.targets} points au plus dans un repère`);
	}
	const targets: CourbeTarget[] = [];
	for (const part of parts) {
		const hidden = MASKED_TARGET_REGEX.exec(part);
		if (hidden) {
			// Énoncé d'une évaluation notée : le nom seul, coordonnées de remplacement
			const name = hidden[1] ?? '';
			if (name === '' && parts.length > 1) {
				throw new LineError(`placer : ${part} — chaque point porte un nom (A=? ; B=?)`);
			}
			const target = { name, x: 0, y: 0, line };
			maskedTargets.add(target);
			targets.push(target);
			continue;
		}
		const match = TARGET_REGEX.exec(part);
		if (!match) throw new LineError(`placer : « ${part} » mal écrit (ex. A=(2 ; 3))`);
		const name = match[1] ?? '';
		if (match[1] !== undefined && !/^[A-Z]$/.test(name)) {
			throw new LineError(`placer : nom « ${name} » — une lettre majuscule (A, B, C…)`);
		}
		if (name === '' && parts.length > 1) {
			throw new LineError(`placer : ${part} — chaque point porte un nom (A=(2 ; 3) ; B=(-1 ; 2))`);
		}
		if (name !== '' && targets.some((t) => t.name === name)) {
			throw new LineError(`placer : le point ${name} est nommé deux fois`);
		}
		const coords = splitTopLevel(decimalPoint(match[2]), ';');
		if (coords.length !== 2 || coords.some((c) => c === '')) {
			throw new LineError(
				`placer : ${name || 'le point'} — deux coordonnées séparées par « ; » attendues`
			);
		}
		const coordinate = (raw: string): number => {
			try {
				return evaluateConstant(raw, functions);
			} catch (error) {
				const message = error instanceof Error ? error.message : String(error);
				throw new LineError(`placer : ${name || 'le point'} — ${message}`);
			}
		};
		targets.push({ name, x: coordinate(coords[0]), y: coordinate(coords[1]), line });
	}
	return targets;
}

/** Ce qui empêche l'élève de placer ce point : nom pris, hors de la fenêtre, hors d'un nœud */
function targetProblem(
	target: CourbeTarget,
	points: CourbePoint[],
	spec: CourbeGridSpec
): string | null {
	const french = (value: number) => formatPlain(value).replace('.', ',');
	const label = target.name === '' ? 'le point' : target.name;
	const shown = `${label} (${french(target.x)} ; ${french(target.y)})`;
	if (target.name !== '' && points.some((p) => p.name === target.name)) {
		return `${target.name} est déjà un point donné (points:) ; choisis un autre nom`;
	}
	const w = spec.window;
	if (!isInWindow(spec, target.x, target.y)) {
		return `${shown} est hors de la fenêtre (x de ${french(w.xMin)} à ${french(w.xMax)}, y de ${french(w.yMin)} à ${french(w.yMax)})`;
	}
	if (!isGridNode(spec, target.x, target.y)) {
		const steps = courbeGridSteps(spec);
		return `${label} n'est pas sur un nœud de la grille : (${french(target.x)} ; ${french(target.y)}) avec un pas de ${french(steps.x)} en x et ${french(steps.y)} en y (régler grille:)`;
	}
	return null;
}

/**
 * `tracer: y = 2x - 1` : l'équation normalisée (variables substituées, virgule
 * décimale) ; `tracer: ?` (énoncé masqué d'une évaluation notée) est gardé tel quel
 */
function parseLineToTrace(value: string, line: number): CourbeLineToTrace {
	if (value === '') {
		throw new LineError('tracer: attend l’équation d’une droite (ex. tracer: y = 2x - 1)');
	}
	if (value === MASKED_EQUATION) return { equation: MASKED_EQUATION, line };
	if (value.length > COURBE_LIMITS.equation) {
		throw new LineError(
			`tracer : équation trop longue (${COURBE_LIMITS.equation} caractères au plus)`
		);
	}
	const equation = spacedEquation(normalizeCourbeExpression(decimalPoint(value)));
	const coefficients = lineCoefficients(equation);
	if (typeof coefficients === 'string') throw new LineError(`tracer : ${coefficients}`);
	return { equation, line };
}

/**
 * Une espace de part et d'autre de `=`, `+` et `-` binaires, aucune après un
 * signe : `y=-2x-3` → `y = -2x - 3`
 */
function spacedEquation(equation: string): string {
	return equation
		.replace(/\s*([=+-])\s*/g, ' $1 ')
		.trim()
		.replace(/(^|[=(*/^])\s*([+-])\s+/g, (_, before: string, sign: string) =>
			before === '' ? sign : before === '=' ? `= ${sign}` : `${before}${sign}`
		);
}

/**
 * `tracer: vecteur u = (3 ; -2) depuis A` (origine imposée) ou `… vers B`
 * (extrémité imposée, outil 93) ; coordonnées `?` dans l'énoncé masqué
 */
const VECTOR_REGEX =
	/^vecteur\s*(?:([a-z])\s*=\s*)?(?:\(\s*(-?\d+(?:[.,]\d+)?)\s*;\s*(-?\d+(?:[.,]\d+)?)\s*\)|(\?))(?:\s+(depuis|vers)\s+([A-Z]))?$/;

/** Le tracer: est-il celui d'un vecteur ? */
function isVectorLine(value: string): boolean {
	return /^vecteur\b/i.test(value);
}

/**
 * `vecteur u + v depuis A` → ce qui suit « vecteur », et l'origine imposée ;
 * `depuis` et `vers` ensemble : refusés (il ne resterait rien à poser)
 */
function splitVectorLine(value: string): { text: string; from?: string } {
	const body = value.replace(/^vecteur\b/i, '').trim();
	if (/\sdepuis\s/.test(` ${body} `) && /\svers\s/.test(` ${body} `)) {
		throw new LineError(
			'tracer : depuis et vers ne vont pas ensemble : l’élève n’aurait rien à poser (garder l’un des deux)'
		);
	}
	const depuis = /\s+depuis\s+([A-Za-z][A-Za-z0-9']*)$/.exec(body);
	if (depuis === null) return { text: body };
	return { text: body.slice(0, depuis.index).trim(), from: depuis[1] };
}

/** `tracer: vecteur …` : nom, coordonnées (null si masquées), origine imposée (nom) */
function parseVectorToTrace(value: string, line: number): CourbeVectorToTrace {
	const match = VECTOR_REGEX.exec(value);
	if (!match) {
		throw new LineError(
			`tracer : vecteur « ${value} » illisible (ex. tracer: vecteur (3 ; -2), tracer: vecteur u = (3 ; -2) depuis A, tracer: vecteur u = (3 ; -2) vers B ; des nombres seulement)`
		);
	}
	const [, name = '', x, y, masked, side, point] = match;
	const coords =
		masked !== undefined ? null : { x: Number(decimalPoint(x)), y: Number(decimalPoint(y)) };
	const imposed = point === undefined ? {} : side === 'vers' ? { to: point } : { from: point };
	return { name, coords, ...imposed, line };
}

/** `tracer: courbe y = x^2 - 1 sur [-3 ; 3] avec 5 points` */
const CURVE_REGEX =
	/^courbe\s+(?:y|([a-z])\s*\(\s*x\s*\))\s*=\s*(.+?)(?:\s+sur\s+\[\s*([^;\]]+?)\s*;\s*([^;\]]+?)\s*\])?(?:\s*,?\s+avec\s+(\d+)\s+points?)?$/;

/** Le tracer: est-il celui d'une courbe point par point ? */
function isCurveLine(value: string): boolean {
	return /^courbe\b/i.test(value);
}

/** Courbe lue, avant la fenêtre : intervalle et nombre de points peuvent manquer */
interface ParsedCurve {
	name: string;
	expression: string;
	from?: number;
	to?: number;
	minPoints?: number;
	line: number;
}

/** `tracer: courbe …` : nom, expression en x, intervalle et nombre de points écrits */
function parseCurveToTrace(value: string, line: number): ParsedCurve {
	const match = CURVE_REGEX.exec(value.replace(/^courbe\b/i, 'courbe'));
	if (!match) {
		throw new LineError(
			`tracer : courbe « ${value} » illisible (ex. tracer: courbe y = x^2 - 1 sur [-3 ; 3], tracer: courbe f(x) = 2x + 1 avec 5 points)`
		);
	}
	const [, name = '', body, a, b, count] = match;
	if (name === 'x' || name === 'y')
		throw new LineError(`« ${name} » ne peut pas nommer une fonction`);
	const expression = normalizeCourbeExpression(curveExpressionText(body));
	const ast = parseExpression(expression);
	const others = [...collectVariables(ast, new Set())].filter((v) => v !== 'x');
	if (others.length > 0) {
		throw new LineError(
			`tracer : la courbe doit être écrite en x seulement (« ${others.join(', ')} » inconnu)`
		);
	}
	if (curveEvaluator(expression) === null) {
		throw new LineError(`tracer : expression de la courbe illisible « ${expression} »`);
	}
	const parsed: ParsedCurve = { name, expression, line };
	if (a !== undefined && b !== undefined) {
		const from = evaluateConstant(a);
		const to = evaluateConstant(b);
		if (!(from < to)) {
			throw new LineError('tracer : intervalle vide : la borne de gauche doit être la plus petite');
		}
		parsed.from = from;
		parsed.to = to;
	}
	if (count !== undefined) parsed.minPoints = Number(count);
	return parsed;
}

/**
 * La fonction dessinée qui passe par tous les nœuds de la courbe à tracer : elle
 * montrerait la réponse (même expression ou expression équivalente)
 */
function drawnCurveAnswer(
	functions: CourbeFunction[],
	table: FunctionTable,
	nodes: CourbePlacedPoint[]
): CourbeFunction | undefined {
	if (nodes.length === 0) return undefined;
	return functions.find((fn) => {
		const entry = table.get(fn.name);
		if (entry === undefined) return false;
		return nodes.every((p) => {
			if (!inDomain(p.x, entry.domain)) return false;
			const y = entry.evaluate(p.x);
			return Number.isFinite(y) && Math.abs(y - p.y) <= 1e-9 * Math.max(1, Math.abs(p.y));
		});
	});
}

/** Ce qui empêche l'élève de tracer la droite : moins de deux nœuds dans la fenêtre */
function traceProblem(tracer: CourbeLineToTrace, spec: CourbeGridSpec): string | null {
	if (tracer.equation === MASKED_EQUATION) return null;
	const coefficients = lineCoefficients(tracer.equation);
	if (typeof coefficients === 'string') return coefficients;
	if (lineNodes(spec, coefficients).length >= 2) return null;
	return `la droite ${tracer.equation} passe par moins de deux nœuds de la grille dans la fenêtre : l'élève ne peut pas la tracer (régler x:, y: ou grille:)`;
}

/**
 * Ce qui empêche l'élève de construire l'escalier (message sans « construire : ») :
 * un coin (u_{k−1} ; u_k) hors de la fenêtre, deux termes consécutifs à moins de deux
 * marges (indiscernables au toucher) ; null s'il peut le construire
 */
function buildProblem(build: ParsedBuild, w: CourbeWindow, margin: number): string | null {
	const french = (value: number) => formatPlain(value).replace('.', ',');
	const where = `x de ${french(w.xMin)} à ${french(w.xMax)}, y de ${french(w.yMin)} à ${french(w.yMax)}`;
	const name = (k: number) => termName(build.sequenceName, build.firstIndex + k);
	const inX = (v: number) => v >= w.xMin && v <= w.xMax;
	const inY = (v: number) => v >= w.yMin && v <= w.yMax;
	if (!inX(build.start)) {
		return `${name(0)} (${french(build.start)}) est hors de la fenêtre (${where}) : régler x:`;
	}
	const values = [build.start, ...build.terms];
	for (let k = 1; k < values.length; k++) {
		const v = values[k];
		if (!inX(v) || !inY(v)) {
			return `${name(k)} (≈ ${twoDecimals(v)}) est hors de la fenêtre (${where}) : régler x: ou y:`;
		}
	}
	for (let k = 1; k < values.length; k++) {
		const gap = Math.abs(values[k] - values[k - 1]);
		if (gap < 2 * margin) {
			return `${name(k - 1)} et ${name(k)} sont trop proches (écart ≈ ${twoDecimals(gap)}, moins de deux marges de ${french(margin)}) : l'élève ne peut pas les distinguer ; construire moins de termes ou resserrer x:`;
		}
	}
	return null;
}

/** `axes: x = Durée (min) ; y = Température (°C)` : un titre par axe, un ou deux axes */
function parseAxisTitles(value: string): CourbeAxisTitles {
	const example = 'ex. axes: x = Durée (min) ; y = Température (°C)';
	const titles: CourbeAxisTitles = { x: null, y: null };
	const parts = splitTopLevel(value, ';');
	if (value === '' || parts.length > 3) throw new LineError(`axes : un titre par axe (${example})`);
	for (const part of parts) {
		const match = AXIS_TITLE_REGEX.exec(part);
		const axis = match?.[1].toLowerCase();
		if (!match || (axis !== 'x' && axis !== 'y' && axis !== 'droite')) {
			throw new LineError(`axes : « ${part} » mal écrit (${example})`);
		}
		const title = match[2].trim();
		if (title === '') throw new LineError(`axes : titre de l'axe ${axis} vide`);
		if (title.length > COURBE_LIMITS.axisTitle) {
			throw new LineError(
				`axes : titre de l'axe ${axis} trop long (${COURBE_LIMITS.axisTitle} caractères au plus)`
			);
		}
		if ((titles[axis] ?? null) !== null) throw new LineError(`axes : axe ${axis} nommé deux fois`);
		titles[axis] = title;
	}
	return titles;
}

/**
 * Axe de droite incomplet (outil 115) : `droite:` sans sa série, la série sans
 * `droite:` ou sans série à gauche, deux séries de la même couleur, titre de
 * droite sans axe de droite. null : rien à redire.
 */
function rightAxisError(
	droite: CourbeRightAxis | undefined,
	right: CourbeData | undefined,
	left: CourbeData | undefined,
	titles: CourbeAxisTitles | undefined,
	axesLine: number
): { line: number; message: string } | null {
	if (right !== undefined && droite === undefined) {
		return {
			line: right.line,
			message:
				"données droite: se lit sur l'axe de droite : ajoute sa fenêtre (ex. droite: 0 ; 1000)"
		};
	}
	if (droite !== undefined && right === undefined) {
		return {
			line: droite.line,
			message: 'droite: sans série à lire : ajoute données droite: (…) ; (…)'
		};
	}
	if (right !== undefined && left === undefined) {
		return {
			line: right.line,
			message: 'données droite: va avec une série lue à gauche (données: …)'
		};
	}
	if (right !== undefined && left !== undefined) {
		const leftColor = left.color ?? COURBE_DATA_COLOR;
		const rightColor = right.color ?? COURBE_RIGHT_DATA_COLOR;
		if (leftColor === rightColor) {
			return {
				line: right.line,
				message: `les deux séries sont de la même couleur (${rightColor}) : chaque axe prend la couleur de sa série, choisis-en une autre`
			};
		}
	}
	if ((titles?.droite ?? null) !== null && droite === undefined) {
		return {
			line: axesLine,
			message: 'axes : titre droite sans axe de droite (ajoute droite: et données droite:)'
		};
	}
	return null;
}

// ============================================================================
// BLOC
// ============================================================================

/**
 * Analyser le contenu d'un bloc (sans les clôtures).
 *
 * Toujours un nœud : sans erreur, `spec` décrit la figure ; sinon `spec` est
 * null et `errors` dit pourquoi, ligne à l'appui.
 */
export function parseCourbeContent(source: string): CourbeNode {
	const errors: CourbeIssue[] = [];
	const warnings: CourbeIssue[] = [];
	const lines = source.split('\n');

	let window: Partial<CourbeWindow> = {};
	let windowLines: { x?: number; y?: number } = {};
	let grid: CourbeGrid | null = null;
	let size: CourbeSize = 'moyenne';
	/** Ligne de `repere: orthonormé` ; 0 sans elle */
	let orthonormalLine = 0;
	let description: string | null = null;
	const functions: CourbeFunction[] = [];
	const functionTable: FunctionTable = new Map();
	const sequences: CourbeSequence[] = [];
	let sequenceTermsLeft: number = COURBE_LIMITS.totalSequenceTerms;
	const deferred: {
		key: 'points' | 'aire' | 'asymptotes' | 'tangente' | 'placer';
		value: string;
		line: number;
		content: string;
	}[] = [];
	const seenKeys = new Set<string>();
	let axisTitles: CourbeAxisTitles | undefined;
	let tracer: CourbeLineToTrace | undefined;
	let vecteur: CourbeVectorToTrace | undefined;
	/** Courbe à tracer point par point, complétée une fois la fenêtre lue */
	let curve: ParsedCurve | undefined;
	/** Combinaison à tracer (`tracer: vecteur u + v`), lue après points: et vecteurs: */
	let combination: string | undefined;
	/** `vecteurs:`, lu après points: */
	let givenLine: { value: string; line: number } | undefined;
	let donnees: CourbeData | undefined;
	/** Axe de droite (outil 115) : fenêtre et série, vérifiées ensemble une fois tout lu */
	let droite: CourbeRightAxis | undefined;
	let donneesDroite: CourbeData | undefined;
	let axesLine = 0;
	/** `construire N` : la marge se calcule une fois la fenêtre lue */
	let build: ParsedBuild | undefined;
	let caseIndex: number | undefined;
	let caseLine = 0;
	/** `solution: oui` : la réponse du geste dessinée (corrigé imprimé d'une série) */
	let solution: boolean = false;
	let solutionLine = 0;

	const fail = (line: number, content: string, error: unknown) => {
		const message = error instanceof Error ? error.message : String(error);
		errors.push({ message: `Ligne ${line} : ${message}`, line, content });
	};

	lines.forEach((rawLine, index) => {
		const line = index + 1;
		const content = rawLine.trim();
		if (content === '') return;
		try {
			const fn = FUNCTION_LINE_REGEX.exec(content);
			const term = fn ? null : SEQUENCE_TERM_LINE_REGEX.exec(content);
			if ((fn && fn[2] === 'n') || term) {
				const [, name, arg, rest] = (fn ?? term) as RegExpExecArray;
				const taken = functionTable.has(name) || sequences.some((s) => s.name === name);
				if (taken) throw new LineError(`nom ${name} déjà utilisé`);
				if (sequences.length >= COURBE_LIMITS.sequences) {
					throw new LineError(`au plus ${COURBE_LIMITS.sequences} suites par figure`);
				}
				const parsed = parseSequenceLine(name, arg, rest, line, sequenceTermsLeft);
				if (parsed.build !== null && build !== undefined) {
					throw new LineError(
						`une seule suite à construire par repère (déjà ${build.sequenceName}, ligne ${build.line})`
					);
				}
				if (parsed.build !== null) build = parsed.build;
				sequences.push(parsed.sequence);
				sequenceTermsLeft -= parsed.computed;
				for (const message of parsed.warnings) {
					warnings.push({ message: `Ligne ${line} : ${message}`, line, content });
				}
				return;
			}
			if (fn) {
				const [, name, variable, rest] = fn;
				const taken = functionTable.has(name) || sequences.some((s) => s.name === name);
				if (taken) throw new LineError(`nom ${name} déjà utilisé`);
				if (functions.length >= COURBE_LIMITS.functions) {
					throw new LineError(`au plus ${COURBE_LIMITS.functions} fonctions par figure`);
				}
				const parsed = parseFunctionLine(name, variable, rest, line);
				functions.push(parsed);
				const compiled = compile(parsed.ast);
				functionTable.set(name, {
					evaluate: (x: number) => compiled({ x }),
					domain: parsed.domain
				});
				return;
			}

			const rightData = RIGHT_DATA_LINE_REGEX.exec(content);
			const kv = rightData ?? KEY_LINE_REGEX.exec(content);
			if (!kv) throw new LineError(`ligne incomprise « ${content} »`);
			const key = rightData ? 'données droite' : canonicalKey(kv[1]);
			const value = kv[2].trim();
			if (!(KNOWN_KEYS as readonly string[]).includes(key)) {
				throw new LineError(
					`clé inconnue « ${kv[1]} » (clés possibles : ${KNOWN_KEYS.join(', ')}, ou f(x) = …)`
				);
			}
			if (key !== 'aire' && key !== 'tangente' && seenKeys.has(key)) {
				throw new LineError(`clé « ${key} » répétée`);
			}
			seenKeys.add(key);

			switch (key) {
				case 'x': {
					const [min, max] = parsePair(value, 'x');
					if (!(min < max))
						throw new LineError(
							`x : la borne de gauche (${formatPlain(min)}) doit être inférieure à celle de droite (${formatPlain(max)})`
						);
					const problem = courbeRangeProblem(min, max);
					if (problem) throw new LineError(`x : ${problem}`);
					window = { ...window, xMin: min, xMax: max };
					windowLines = { ...windowLines, x: line };
					break;
				}
				case 'y': {
					const [min, max] = parsePair(value, 'y');
					if (!(min < max))
						throw new LineError(
							`y : la borne du bas (${formatPlain(min)}) doit être inférieure à celle du haut (${formatPlain(max)})`
						);
					const problem = courbeRangeProblem(min, max);
					if (problem) throw new LineError(`y : ${problem}`);
					window = { ...window, yMin: min, yMax: max };
					windowLines = { ...windowLines, y: line };
					break;
				}
				case 'grille': {
					const parts = splitTopLevel(decimalPoint(value), ';');
					if (parts.length > 2 || parts.some((p) => p === '')) {
						throw new LineError('grille attend un pas, ou deux pas « x ; y » (ex. 1 ; 2)');
					}
					const gx = evaluateConstant(parts[0]);
					const gy = parts.length === 2 ? evaluateConstant(parts[1]) : gx;
					if (!(gx > 0) || !(gy > 0)) throw new LineError('grille : les pas doivent être positifs');
					grid = { x: gx, y: gy };
					break;
				}
				case 'taille': {
					const s = value.toLowerCase();
					if (!(COURBE_SIZES as readonly string[]).includes(s)) {
						throw new LineError(`taille « ${value} » inconnue (${COURBE_SIZES.join(', ')})`);
					}
					size = s as CourbeSize;
					break;
				}
				case 'repere':
					if (!ORTHONORMAL_REGEX.test(value)) {
						throw new LineError(`repere « ${value} » inconnu (seule valeur possible : orthonormé)`);
					}
					orthonormalLine = line;
					break;
				case 'description':
					description = value === '' ? null : value;
					break;
				case 'axes':
					axisTitles = parseAxisTitles(value);
					axesLine = line;
					break;
				case 'tracer':
					if (isCurveLine(value)) curve = parseCurveToTrace(value, line);
					else if (isVectorLine(value)) {
						const written = splitVectorLine(value);
						if (isCombinationText(written.text.replace(/\s+vers\s+\S+$/, ''))) {
							if (/\s+vers\s+\S+$/.test(written.text)) {
								throw new LineError(
									'tracer : vers (extrémité imposée) seulement avec un vecteur donné par ses coordonnées, pas avec une combinaison (ex. tracer: vecteur u = (3 ; -2) vers B)'
								);
							}
							combination = written.text;
							vecteur = {
								name: '',
								coords: null,
								...(written.from !== undefined && { from: written.from }),
								line
							};
						} else vecteur = parseVectorToTrace(value, line);
					} else tracer = parseLineToTrace(value, line);
					break;
				case 'vecteurs':
					givenLine = { value, line };
					break;
				case 'données':
					donnees = parseData(value, line);
					break;
				case 'données droite':
					donneesDroite = parseData(value, line, 'données droite');
					break;
				case 'droite': {
					const [min, max] = parsePair(value, 'droite');
					if (!(min < max))
						throw new LineError(
							`droite : la borne du bas (${formatPlain(min)}) doit être inférieure à celle du haut (${formatPlain(max)})`
						);
					const problem = courbeRangeProblem(min, max);
					if (problem) throw new LineError(`droite : ${problem}`);
					droite = { min, max, line };
					break;
				}
				case 'solution': {
					const answer = value.toLowerCase();
					if (answer !== 'oui' && answer !== 'non') {
						throw new LineError(`solution « ${value} » : oui ou non`);
					}
					solution = answer === 'oui';
					solutionLine = line;
					break;
				}
				case 'case':
					if (!/^\d+$/.test(value)) {
						throw new LineError(`case « ${value} » : numéro de case entier`);
					}
					caseIndex = Number(value);
					caseLine = line;
					break;
				case 'placer':
				case 'points':
				case 'asymptotes':
				case 'aire':
				case 'tangente':
					// Après toutes les fonctions : `M(2 ; f(2))` peut précéder la ligne de f.
					deferred.push({ key, value, line, content });
					break;
			}
		} catch (error) {
			fail(line, content, error);
		}
	});

	// Escalier (repère u_n ; u_{n+1}) et nuage (repère n ; u_n) : axes incompatibles
	const cloud = sequences.find((s) => s.staircase === null);
	if (cloud && sequences.some((s) => s.staircase !== null)) {
		errors.push({
			message: `Ligne ${cloud.line} : une figure ne peut pas mêler un escalier (repère uₙ ; uₙ₊₁) et le nuage de points de ${cloud.name} (repère n ; uₙ)`,
			line: cloud.line,
			content: lines[cloud.line - 1].trim()
		});
	}

	const points: CourbePoint[] = [];
	const asymptotes: CourbeAsymptote[] = [];
	const areas: CourbeArea[] = [];
	const tangents: CourbeTangent[] = [];
	let placer: CourbeTarget[] | undefined;
	const names = new Set(functions.map((f) => f.name));
	for (const item of deferred) {
		try {
			if (item.key === 'placer') placer = parseTargets(item.value, functionTable, item.line);
			else if (item.key === 'points')
				points.push(...parsePoints(item.value, functionTable, item.line));
			else if (item.key === 'asymptotes')
				asymptotes.push(...parseAsymptotes(item.value, item.line));
			else if (item.key === 'tangente') {
				tangents.push(parseTangent(item.value, functions, functionTable, item.line));
			} else areas.push(parseArea(item.value, names, item.line));
			const over =
				points.length > COURBE_LIMITS.points
					? `au plus ${COURBE_LIMITS.points} points par figure`
					: asymptotes.length > COURBE_LIMITS.asymptotes
						? `au plus ${COURBE_LIMITS.asymptotes} asymptotes par figure`
						: areas.length > COURBE_LIMITS.areas
							? `au plus ${COURBE_LIMITS.areas} aires par figure`
							: tangents.length > COURBE_LIMITS.tangents
								? `au plus ${COURBE_LIMITS.tangents} tangentes par figure`
								: null;
			if (over) throw new LineError(over);
		} catch (error) {
			fail(item.line, item.content, error);
		}
	}
	errors.sort((a, b) => (a.line ?? 0) - (b.line ?? 0));

	if (windowLines.x === undefined && !errors.some((e) => /^Ligne \d+ : x/.test(e.message))) {
		errors.push({ message: 'Fenêtre manquante : ajouter une ligne « x: min ; max »' });
	}
	if (windowLines.y === undefined && !errors.some((e) => /^Ligne \d+ : y/.test(e.message))) {
		errors.push({ message: 'Fenêtre manquante : ajouter une ligne « y: min ; max »' });
	}

	if (errors.length === 0 && orthonormalLine > 0) {
		const problem = orthonormalProblem(window as CourbeWindow);
		if (problem !== null) {
			errors.push({
				message: `Ligne ${orthonormalLine} : repere : ${problem}`,
				line: orthonormalLine,
				content: lines[orthonormalLine - 1].trim()
			});
		}
	}

	/** Le repère où se vérifient les réponses : les nœuds de la grille dépendent du cadre */
	const gridSpec: CourbeGridSpec = {
		window: window as CourbeWindow,
		grid,
		size,
		...(orthonormalLine > 0 && { orthonormal: true as const })
	};

	if (errors.length === 0 && grid !== null) {
		const g: CourbeGrid = grid;
		const w = window as CourbeWindow;
		if (
			(w.xMax - w.xMin) / g.x > COURBE_LIMITS.gridLines ||
			(w.yMax - w.yMin) / g.y > COURBE_LIMITS.gridLines
		) {
			const gridLine = lines.findIndex((l) => /^\s*grille\s*:/i.test(l)) + 1;
			errors.push({
				message: `Ligne ${gridLine} : pas de grille trop petit pour la fenêtre (plus de ${COURBE_LIMITS.gridLines} lignes)`,
				line: gridLine
			});
		}
	}

	if (
		caseIndex !== undefined &&
		!seenKeys.has('placer') &&
		!seenKeys.has('tracer') &&
		build === undefined
	) {
		errors.push({
			message: `Ligne ${caseLine} : case: sans objet sans placer:, tracer: ni construire`,
			line: caseLine,
			content: lines[caseLine - 1].trim()
		});
	}
	// Points à placer : noms libres, sur un nœud de la grille, dans la fenêtre
	if (errors.length === 0 && placer !== undefined) {
		for (const target of placer) {
			if (maskedTargets.has(target)) continue;
			const problem = targetProblem(target, points, gridSpec);
			if (problem === null) continue;
			errors.push({
				message: `Ligne ${target.line} : placer : ${problem}`,
				line: target.line,
				content: lines[target.line - 1].trim()
			});
			break;
		}
	}

	// Droite à tracer : seule sur son repère, au moins deux nœuds dans la fenêtre
	if (errors.length === 0 && tracer !== undefined) {
		const problem =
			placer !== undefined
				? 'tracer: et placer: ne vont pas ensemble : un seul geste par repère'
				: traceProblem(tracer, gridSpec);
		if (problem !== null) {
			errors.push({
				message: `Ligne ${tracer.line} : tracer : ${problem}`,
				line: tracer.line,
				content: lines[tracer.line - 1].trim()
			});
		}
	}

	// Courbe à tracer : seule sur son repère, bornes sur des nœuds, assez de nœuds
	let courbeTracee: CourbeCurveToTrace | undefined;
	if (errors.length === 0 && curve !== undefined) {
		const from = curve.from ?? gridSpec.window.xMin;
		const to = curve.to ?? gridSpec.window.xMax;
		const f = curveEvaluator(curve.expression)!;
		const named = curve.name;
		const drawn = drawnCurveAnswer(functions, functionTable, curveNodes(gridSpec, f, from, to));
		const problem =
			placer !== undefined
				? 'tracer: et placer: ne vont pas ensemble : un seul geste par repère'
				: named !== '' && (functionTable.has(named) || sequences.some((q) => q.name === named))
					? `nom ${named} déjà utilisé`
					: drawn !== undefined
						? `la fonction ${drawn.name} passe par les points de la courbe à tracer : elle dessinerait la réponse`
						: curveProblem(gridSpec, f, from, to, curve.minPoints);
		if (problem !== null) {
			errors.push({
				message: `Ligne ${curve.line} : tracer : ${problem}`,
				line: curve.line,
				content: lines[curve.line - 1].trim()
			});
		} else {
			courbeTracee = {
				name: curve.name,
				expression: curve.expression,
				from,
				to,
				minPoints: curve.minPoints ?? integerCurveNodes(gridSpec, f, from, to).length,
				line: curve.line
			};
		}
	}

	// Courbe de données : toute faite, jamais avec un geste (Q2 de `relier-points`)
	if (errors.length === 0 && donnees !== undefined) {
		const gesture = placer !== undefined ? 'placer:' : seenKeys.has('tracer') ? 'tracer:' : null;
		if (gesture !== null) {
			errors.push({
				message: `Ligne ${donnees.line} : données: et ${gesture} ne vont pas ensemble : la courbe de données se lit, elle ne se construit pas`,
				line: donnees.line,
				content: lines[donnees.line - 1].trim()
			});
		}
	}

	// Axe de droite (outil 115) : la fenêtre, sa série et une série à gauche vont ensemble
	if (errors.length === 0) {
		const problem = rightAxisError(droite, donneesDroite, donnees, axisTitles, axesLine);
		if (problem !== null) {
			errors.push({
				message: `Ligne ${problem.line} : ${problem.message}`,
				line: problem.line,
				content: lines[problem.line - 1].trim()
			});
		}
	}
	if (
		errors.length === 0 &&
		droite !== undefined &&
		window.xMin !== undefined &&
		window.yMin !== undefined
	) {
		const message = rightAxisProblem({ ...gridSpec, droite });
		if (message !== null) {
			errors.push({
				message: `Ligne ${droite.line} : droite : ${message}`,
				line: droite.line,
				content: lines[droite.line - 1].trim()
			});
		}
	}

	// Vecteurs donnés : entre points de points:
	let vecteurs: CourbeGivenVector[] | undefined;
	if (errors.length === 0 && givenLine !== undefined) {
		try {
			vecteurs = readGivenVectors(givenLine.value, givenLine.line, points);
		} catch (error) {
			fail(givenLine.line, lines[givenLine.line - 1].trim(), error);
		}
	}

	// Combinaison à tracer : ses coordonnées, calculées des vecteurs donnés et des points
	if (errors.length === 0 && vecteur !== undefined && combination !== undefined) {
		try {
			const terms = readCombination(combination, vecteurs ?? [], points);
			vecteur = { ...vecteur, coords: combinationCoords(terms), terms };
		} catch (error) {
			const message = error instanceof Error ? error.message : String(error);
			fail(vecteur.line, lines[vecteur.line - 1].trim(), new Error(`tracer : ${message}`));
		}
	}

	// Vecteur à tracer : seul sur son repère, origine ou extrémité imposée prise dans points:
	if (errors.length === 0 && vecteur !== undefined) {
		const origin =
			vecteur.from === undefined ? undefined : points.find((p) => p.name === vecteur!.from);
		if (origin !== undefined) vecteur = { ...vecteur, origin: { x: origin.x, y: origin.y } };
		const end = vecteur.to === undefined ? undefined : points.find((p) => p.name === vecteur!.to);
		if (end !== undefined) vecteur = { ...vecteur, end: { x: end.x, y: end.y } };
		const problem =
			placer !== undefined
				? 'tracer: et placer: ne vont pas ensemble : un seul geste par repère'
				: vecteur.from !== undefined && origin === undefined
					? `origine ${vecteur.from} absente : la donner dans points: (ex. points: ${vecteur.from}(1;2))`
					: vecteur.to !== undefined && end === undefined
						? `extrémité ${vecteur.to} absente : la donner dans points: (ex. points: ${vecteur.to}(1;2))`
						: vecteur.coords === null
							? null
							: vectorProblem(gridSpec, vecteur.coords, origin, end);
		if (problem !== null) {
			errors.push({
				message: `Ligne ${vecteur.line} : tracer : ${problem}`,
				line: vecteur.line,
				content: lines[vecteur.line - 1].trim()
			});
		}
	}

	// Escalier à construire : aucune autre suite en escalier, elle dessinerait la réponse
	const drawnStaircase =
		build === undefined ? undefined : sequences.find((q) => q.staircase && !q.staircase.build);
	if (errors.length === 0 && drawnStaircase !== undefined) {
		errors.push({
			message: `Ligne ${drawnStaircase.line} : suite ${drawnStaircase.name} : pas d'${STAIRCASE_WORD} (ni de ${TERMS_WORD}) dans un repère où l'élève doit ${BUILD_WORD} un escalier : il dessinerait la réponse`,
			line: drawnStaircase.line,
			content: lines[drawnStaircase.line - 1].trim()
		});
	}

	// Escalier à construire : seul geste du repère, coins visibles, termes discernables
	let construire: CourbeStaircaseToBuild | undefined;
	if (errors.length === 0 && build !== undefined) {
		const gesture =
			placer !== undefined
				? 'placer:'
				: seenKeys.has('tracer')
					? 'tracer:'
					: donnees !== undefined
						? 'données:'
						: null;
		const margin = buildMargin(window as CourbeWindow);
		const problem =
			gesture !== null
				? `pas avec ${gesture} (un seul geste par repère)`
				: buildProblem(build, window as CourbeWindow, margin);
		if (problem !== null) {
			errors.push({
				message: `Ligne ${build.line} : ${BUILD_WORD} : ${problem}`,
				line: build.line,
				content: lines[build.line - 1].trim()
			});
		} else construire = { ...build, margin };
	}

	// `solution: oui` : il faut une réponse à dessiner, et pas de case (c'est un corrigé)
	if (solution) {
		const problem =
			placer === undefined &&
			tracer === undefined &&
			vecteur === undefined &&
			curve === undefined &&
			build === undefined
				? 's’emploie avec placer:, tracer: ou construire'
				: caseIndex !== undefined
					? 'pas avec case: (le corrigé ne se remplit pas)'
					: null;
		if (problem !== null) {
			errors.push({
				message: `Ligne ${solutionLine} : solution : ${problem}`,
				line: solutionLine,
				content: lines[solutionLine - 1].trim()
			});
		}
	}

	const spec: CourbeSpec | null =
		errors.length === 0
			? {
					window: window as CourbeWindow,
					grid,
					functions,
					sequences,
					points,
					asymptotes,
					areas,
					tangents,
					size,
					...(orthonormalLine > 0 && { orthonormal: true as const }),
					description,
					...(placer !== undefined && { placer }),
					...(tracer !== undefined && { tracer }),
					...(vecteur !== undefined && { vecteur }),
					...(courbeTracee !== undefined && { courbeTracee }),
					...(vecteurs !== undefined && { vecteurs }),
					...(construire !== undefined && { construire }),
					...(axisTitles !== undefined && { axisTitles }),
					...(donnees !== undefined && { donnees }),
					...(droite !== undefined && { droite }),
					...(donneesDroite !== undefined && { donneesDroite }),
					...(solution ? { solution: true as const } : {})
				}
			: null;

	return {
		type: 'courbe',
		source,
		spec,
		errors,
		warnings,
		...(caseIndex !== undefined && { caseIndex })
	};
}

/**
 * Analyser un bloc repéré dans les lignes d'un document (clôtures comprises).
 */
export function parseCourbe(lines: string[], startIndex: number, endIndex: number): CourbeNode {
	const closed = endIndex > startIndex && BLOCK_END_REGEX.test(lines[endIndex]);
	const body = lines.slice(startIndex + 1, closed ? endIndex : endIndex + 1);
	const node = parseCourbeContent(body.join('\n'));
	if (closed) return node;
	// Non fermé : la figure n'est pas dessinée, l'auteur sait pourquoi (Q48).
	return {
		...node,
		spec: null,
		errors: [
			...node.errors,
			{
				message: `Ligne ${body.length + 1} : bloc non fermé (\`\`\` manquant après la dernière ligne)`,
				line: body.length + 1
			}
		]
	};
}
