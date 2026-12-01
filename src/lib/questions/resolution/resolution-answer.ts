/**
 * Réponse « résolution » : une équation résolue ligne par ligne
 * ============================================================
 *
 * Case marquée `answerKind: 'resolution'` (outil 55, spécification validée par
 * David le 2026-11-28, journal `docs/wip/outil-equation-lignes-progress.md`).
 * L'élève écrit les équations successives (3x − 5 = 7, puis 3x = 12, puis x = 4) :
 *
 * - chaque ligne doit avoir LES MÊMES SOLUTIONS que la précédente, la première
 *   que l'équation de l'énoncé (`equation`) ; ensembles comparés par le solveur
 *   de mathAST (`solveEquation`), valeurs exactes ;
 * - la dernière ligne doit être « x = valeur », sans x à droite ; son écriture
 *   (fraction à simplifier…) est jugée ensuite par `answer-validator.ts`, comme
 *   une case ordinaire comparée à elle-même ;
 * - une seule ligne fausse rend la réponse fausse, même si la dernière est juste
 *   (deux erreurs qui se compensent) ;
 * - `minLines` (défaut 1) : nombre de lignes exigé ; `x = 4` seul est juste sinon ;
 * - outil 89 (phase 0 validée par David le 2026-12-01, journal
 *   `docs/wip/outil-resolution-lignes-progress.md`) : l'énoncé peut être une
 *   **inéquation** (lignes `<`, `⩽`, `>`, `⩾`, ensembles de `solveInequality`, dernière
 *   ligne `x ⩽ valeur`, x à gauche ; sens oublié → message à part) ou un **produit nul**
 *   (ligne « `x-1=0 ou x+2=0` » : solutions des morceaux réunies, dernière ligne
 *   `x = a ou x = b`, dans n'importe quel ordre ; « et » → message à part) ;
 * - ligne illisible, sans « = », avec une autre lettre → marquée illisible,
 *   réponse fausse ; rien d'écrit → `empty` ; jamais d'exception.
 *
 * Les lignes voyagent dans UNE valeur de case, séparées par `\\` (LaTeX) :
 * `formatResolutionAnswer` / `parseResolutionAnswer` (`resolution-lines.ts`).
 *
 * @module questions/resolution/resolution-answer
 */

import type { MathNode, RelationNode } from '#lib/mathAST/types.ts';
import { parseLatexSafe } from '#lib/mathAST/parser/index.ts';
import { solveEquation } from '#lib/mathAST/solve/solve.ts';
import { isSolverFailure } from '#lib/mathAST/solve/types.ts';
import { solveInequality } from '#lib/mathAST/solve/inequality/index.ts';
import type { Domain } from '#lib/mathAST/domain/types.ts';
import { difference, isEmpty, isUniversal } from '#lib/mathAST/domain/algebra.ts';
import { areEquivalent } from '#lib/mathAST/equivalence.ts';
import { getVariables } from '#lib/mathAST/eval/substitute.ts';
import { stripLatexSpacing } from '#lib/math/index.ts';
import { isAnswerTooComplex } from '#lib/questions/answer-complexity.ts';
import { parseResolutionAnswer, RESOLUTION_MAX_LINES } from './resolution-lines.ts';

export {
	formatResolutionAnswer,
	parseResolutionAnswer,
	RESOLUTION_MAX_LINES
} from './resolution-lines.ts';

// Types

/**
 * Verdict d'une ligne : juste, pas les mêmes solutions que la précédente, illisible.
 * Les lignes après la première fausse ou illisible n'ont pas de marque.
 */
export type ResolutionLineMark = 'ok' | 'not-equivalent' | 'unreadable';

export interface ResolutionVerdict {
	status: 'correct' | 'incorrect' | 'empty';
	/** Message montré à l'élève (première ligne fausse, conclusion manquante…) */
	feedback?: string;
	/** Une marque par ligne écrite, dans l'ordre */
	lines: ResolutionLineMark[];
	/**
	 * Valeurs de la dernière ligne (LaTeX), quand toutes les lignes sont justes :
	 * `x = 4` → `['4']`, `x ⩽ -3` → `['-3']`, `x = 1 ou x = -2` → `['1', '-2']`
	 */
	finalValues?: string[];
}

export interface ResolutionBlankFields {
	/** Équation de l'énoncé (`3x-5=7`), variables tirées déjà résolues */
	equation?: string;
	/** Inconnue (défaut `x`) */
	variable?: string;
	/** Nombre de lignes exigé (défaut 1) */
	minLines?: number;
}

/**
 * Ensemble des solutions d'une ligne, lu par les solveurs : nombre fini de valeurs
 * (aucune : ensemble vide), tous les réels, ou région d'une inéquation
 */
type SolutionSet =
	| { kind: 'finite'; values: readonly MathNode[] }
	| { kind: 'all' }
	| { kind: 'region'; domain: Domain };

type LineRelation = '=' | '<' | '<=' | '>' | '>=';

/** Ligne lue : ses morceaux séparés par « ou » (un seul pour une inéquation) */
type ReadLine =
	| { ok: true; parts: RelationNode[]; texts: string[] }
	| { ok: false; reason: 'and' | 'unreadable' };

// Constantes

const DEFAULT_VARIABLE = 'x';

/** Morceaux d'une ligne au plus (`x = a ou x = b ou x = c`) : chacun lance le solveur */
const MAX_LINE_PARTS = 4;

const INEQUALITIES: ReadonlySet<string> = new Set(['<', '<=', '>', '>=']);

/** Sens contraire (`x ⩾ -3` pour `x ⩽ -3`) */
const FLIPPED: Readonly<Record<LineRelation, LineRelation>> = {
	'=': '=',
	'<': '>',
	'<=': '>=',
	'>': '<',
	'>=': '<='
};

/** Symbole montré à l'élève */
const SYMBOL: Readonly<Record<LineRelation, string>> = {
	'=': '=',
	'<': '<',
	'<=': '⩽',
	'>': '>',
	'>=': '⩾'
};

/**
 * « ou » entre deux morceaux : écrit en texte (`\text{ ou }`, `\mathrm{ou}`…) ou tapé
 * au clavier (lettres o u, que MathLive colle aux voisines : `x=1oux=-2`) ; jamais
 * dans le nom d'une commande (`\sout`)
 */
const OR_SEPARATOR = /\\(?:text|textrm|mathrm|operatorname|mbox)\s*\{\s*ou\s*\}|(?<!\\[a-zA-Z]*)ou/;
/** « et » à la place de « ou » ; pas dans `\theta`, `\det`… */
const AND_SEPARATOR =
	/\\(?:text|textrm|mathrm|operatorname|mbox)\s*\{\s*et\s*\}|(?<!\\[a-zA-Z]*)et/;
/** Signe d'une inégalité écrite (pour lire la valeur à sa droite) */
const INEQUALITY_SIGN = /\\(?:leqslant|geqslant|leq|geq|le|ge|lt|gt)(?![a-zA-Z])|[<>⩽⩾≤≥]/;

/**
 * Gardes de coût du solveur (revue de l'outil 55) : `(x+1)^{999}=(x+2)^{999}` passe la
 * garde de complexité mais coûte des secondes, `((((x+1)^{10})^{10})^{10})^{10}=1`
 * épuise la mémoire. Une ligne est lue si chaque exposant est un entier écrit d'au plus
 * 10 et si son degré écrit (produit : somme, puissance : multiple) ne dépasse pas 20.
 * Au collège, une résolution reste au premier ou au second degré.
 */
const MAX_WRITTEN_EXPONENT = 10;
const MAX_WRITTEN_DEGREE = 20;

// Functions

/** Nœuds enfants d'un nœud quelconque (champs qui sont des nœuds ou des listes de nœuds) */
function childNodes(node: MathNode): MathNode[] {
	const isNode = (value: unknown): value is MathNode =>
		typeof value === 'object' &&
		value !== null &&
		typeof (value as { type?: unknown }).type === 'string';
	return Object.values(node).flatMap((value: unknown) =>
		Array.isArray(value) ? value.filter(isNode) : isNode(value) ? [value] : []
	);
}

/**
 * Majorant du degré écrit d'une expression ; `Infinity` pour un exposant qui n'est pas un
 * entier écrit d'au plus MAX_WRITTEN_EXPONENT (`x^{999}`, `x^{x}`)
 */
function writtenDegree(node: MathNode): number {
	switch (node.type) {
		case 'number':
		case 'constant':
			return 0;
		case 'variable':
			return 1;
		case 'superscript': {
			let exponent = node.superscript;
			while (exponent.type === 'delimiter') exponent = exponent.content;
			const value = exponent.type === 'number' ? Number(exponent.value) : Number.NaN;
			if (!(Math.abs(value) <= MAX_WRITTEN_EXPONENT)) return Infinity;
			return writtenDegree(node.base) * Math.max(1, Math.abs(value));
		}
		case 'addition':
		case 'subtraction':
		case 'relation':
			return Math.max(writtenDegree(node.left), writtenDegree(node.right));
		default:
			// Produit, quotient, fonction… : la somme des degrés de ses parties
			return childNodes(node).reduce((sum, child) => sum + writtenDegree(child), 0);
	}
}

/** Lecture LaTeX tolérante, comme les autres cases (virgule décimale, espaces) */
function parseLine(text: string): MathNode | null {
	if (isAnswerTooComplex(text)) return null;
	try {
		const { ast } = parseLatexSafe(stripLatexSpacing(text.trim(), 'decimal'));
		return ast && writtenDegree(ast) <= MAX_WRITTEN_DEGREE ? ast : null;
	} catch {
		return null;
	}
}

/** Plusieurs égalités sur une ligne (`x=\frac{12}{3}=4`) */
function hasSeveralEquals(text: string): boolean {
	return text.split('=').length > 2;
}

/** Ligne écrite comme l'équation de l'énoncé (espaces ignorés) */
function sameWriting(a: string, b: string): boolean {
	const compact = (text: string) => stripLatexSpacing(text, 'decimal').replace(/\s+/g, '');
	return compact(a) === compact(b);
}

/** Relation `=`, `<`, `⩽`, `>`, `⩾` dont la seule lettre est l'inconnue, sinon null */
function readRelation(text: string, variable: string): RelationNode | null {
	const ast = parseLine(text);
	if (!ast || ast.type !== 'relation') return null;
	if (ast.relation !== '=' && !INEQUALITIES.has(ast.relation)) return null;
	for (const name of getVariables(ast)) if (name !== variable) return null;
	return ast;
}

/**
 * Ligne coupée sur « ou » : chaque morceau est une relation en l'inconnue ; plusieurs
 * morceaux seulement pour des égalités (« x = 1 ou x = -2 »)
 */
function readLine(text: string, variable: string): ReadLine {
	// Garde de complexité sur la ligne entière, comme pour une ligne sans « ou »
	if (isAnswerTooComplex(text)) return { ok: false, reason: 'unreadable' };
	const texts = text.split(OR_SEPARATOR).map((part) => part.trim());
	if (texts.length === 1 && AND_SEPARATOR.test(text)) return { ok: false, reason: 'and' };
	if (texts.length > MAX_LINE_PARTS) return { ok: false, reason: 'unreadable' };
	const parts: RelationNode[] = [];
	for (const part of texts) {
		const relation = part ? readRelation(part, variable) : null;
		if (!relation) return { ok: false, reason: 'unreadable' };
		parts.push(relation);
	}
	if (parts.length > 1 && parts.some((part) => part.relation !== '=')) {
		return { ok: false, reason: 'unreadable' };
	}
	return { ok: true, parts, texts };
}

/** Valeurs distinctes (une racine double n'est comptée qu'une fois) */
function distinct(values: readonly MathNode[]): MathNode[] {
	const kept: MathNode[] = [];
	for (const value of values) {
		if (!kept.some((other) => areEquivalent(other, value))) kept.push(value);
	}
	return kept;
}

/** Solutions d'une égalité ; null quand le solveur ne sait pas conclure */
function equationSolutions(equation: RelationNode, variable: string): SolutionSet | null {
	try {
		const result = solveEquation(equation, { variable });
		if (isSolverFailure(result) || result.status === 'approximate') return null;
		if (result.status === 'infinite') return { kind: 'all' };
		return { kind: 'finite', values: distinct(result.solutions.map((s) => s.value)) };
	} catch {
		return null;
	}
}

/** Solutions d'une inéquation ; null quand le solveur ne sait pas conclure */
function inequalitySolutions(inequality: RelationNode, variable: string): SolutionSet | null {
	try {
		const result = solveInequality(inequality, { variable });
		if (result.status === 'partial' || result.status === 'empty-domain') return null;
		if (isEmpty(result.solution)) return { kind: 'finite', values: [] };
		if (isUniversal(result.solution)) return { kind: 'all' };
		return { kind: 'region', domain: result.solution };
	} catch {
		return null;
	}
}

/** Solutions d'une ligne lue : celles de ses morceaux réunies */
function solutionSet(parts: readonly RelationNode[], variable: string): SolutionSet | null {
	if (parts.length === 1 && parts[0].relation !== '=') {
		return inequalitySolutions(parts[0], variable);
	}
	const values: MathNode[] = [];
	for (const part of parts) {
		const set = equationSolutions(part, variable);
		if (!set) return null;
		if (set.kind !== 'finite') return set;
		values.push(...set.values);
	}
	return { kind: 'finite', values: distinct(values) };
}

/** Mêmes solutions : même nature, mêmes valeurs ou même région */
function sameSolutions(a: SolutionSet, b: SolutionSet): boolean {
	if (a.kind === 'all' || b.kind === 'all') return a.kind === b.kind;
	if (a.kind === 'region' || b.kind === 'region') {
		if (a.kind !== 'region' || b.kind !== 'region') return false;
		try {
			return isEmpty(difference(a.domain, b.domain)) && isEmpty(difference(b.domain, a.domain));
		} catch {
			return false;
		}
	}
	const contains = (set: readonly MathNode[], value: MathNode) =>
		set.some((other) => areEquivalent(other, value));
	return (
		a.values.length === b.values.length &&
		a.values.every((v) => contains(b.values, v)) &&
		b.values.every((v) => contains(a.values, v))
	);
}

/** Inéquation au sens contraire (`x ⩾ -3` → `x ⩽ -3`) */
function flipped(inequality: RelationNode): RelationNode {
	return { ...inequality, relation: FLIPPED[inequality.relation as LineRelation] };
}

/** Texte à droite du signe d'une relation écrite */
function rightText(text: string, relation: RelationNode['relation']): string | null {
	if (relation === '=') {
		const sign = text.indexOf('=');
		return sign < 0 ? null : text.slice(sign + 1).trim();
	}
	const match = INEQUALITY_SIGN.exec(text);
	return match ? text.slice(match.index + match[0].length).trim() : null;
}

/** Morceau « x … valeur », x seul à gauche, sans x à droite */
function isConclusion(part: RelationNode, variable: string): boolean {
	return (
		part.left.type === 'variable' &&
		part.left.name === variable &&
		!getVariables(part.right).has(variable)
	);
}

/** Valeurs d'une conclusion (`x = 1 ou x = -2`, `x ⩽ -3`), sinon null */
function conclusionValues(text: string, variable: string): string[] | null {
	const line = readLine(text, variable);
	if (!line.ok || !line.parts.every((part) => isConclusion(part, variable))) return null;
	const values: string[] = [];
	for (const [k, part] of line.parts.entries()) {
		const value = rightText(line.texts[k], part.relation);
		if (!value) return null;
		values.push(value);
	}
	return values;
}

/** Inéquation conclue à l'envers (`-3 ⩾ x`) : la conclusion à écrire (`x ⩽ …`), sinon null */
function reversedConclusion(text: string, variable: string): string | null {
	const line = readLine(text, variable);
	if (!line.ok || line.parts.length !== 1) return null;
	const [part] = line.parts;
	if (part.relation === '=' || part.right.type !== 'variable' || part.right.name !== variable) {
		return null;
	}
	if (getVariables(part.left).has(variable)) return null;
	return `${variable} ${SYMBOL[FLIPPED[part.relation as LineRelation]]} …`;
}

/** Message d'une ligne illisible */
function unreadableFeedback(
	line: string,
	k: number,
	reason: 'and' | 'unreadable',
	variable: string,
	isInequality: boolean
) {
	if (reason === 'and') return `Ligne ${k} : écris « ou » entre les solutions.`;
	if (line.split(OR_SEPARATOR).some(hasSeveralEquals)) {
		return `Ligne ${k} : écris une seule égalité par ligne.`;
	}
	const kind = isInequality ? 'une inéquation' : 'une équation';
	return `Je ne peux pas lire la ligne ${k} : écris ${kind} en ${variable}.`;
}

/** Sens d'une inégalité : « plus petit » (`<`, `⩽`) ou « plus grand » (`>`, `⩾`) */
function direction(relation: RelationNode['relation']): 'less' | 'greater' | null {
	if (relation === '<' || relation === '<=') return 'less';
	if (relation === '>' || relation === '>=') return 'greater';
	return null;
}

/**
 * Juge les lignes d'une résolution. Le statut `correct` dit que les lignes sont
 * justes et que la dernière est une conclusion (`x = valeur`, `x ⩽ valeur`,
 * `x = a ou x = b`) : l'écriture des valeurs reste à juger (`finalValues`).
 */
export function judgeResolutionAnswer(
	answer: string,
	fields: ResolutionBlankFields
): ResolutionVerdict {
	const lines = parseResolutionAnswer(answer);
	if (lines.length === 0) return { status: 'empty', lines: [] };
	if (lines.length > RESOLUTION_MAX_LINES) {
		return {
			status: 'incorrect',
			feedback: `Écris ta résolution en ${RESOLUTION_MAX_LINES} lignes au plus.`,
			lines: lines.map(() => 'unreadable')
		};
	}

	const variable = fields.variable?.trim() || DEFAULT_VARIABLE;
	const start = fields.equation ? readLine(fields.equation, variable) : null;
	let previous = start?.ok ? solutionSet(start.parts, variable) : null;
	// Énoncé illisible : faute d'auteur, aucune ligne ne peut être jugée
	if (!previous) {
		return {
			status: 'incorrect',
			feedback: 'Cette question ne peut pas être corrigée.',
			lines: lines.map(() => 'unreadable')
		};
	}
	const isInequality = previous.kind === 'region';
	// Sens de la ligne précédente (l'énoncé d'abord) : le message « sens oublié » ne vaut que
	// pour une ligne écrite dans le même sens qu'elle
	let previousDirection =
		start?.ok && start.parts.length === 1 ? direction(start.parts[0].relation) : null;

	// Chaque ligne est comparée à la précédente. Le jugement s'arrête à la première ligne
	// fausse ou illisible (la réponse est déjà fausse ; le solveur ne tourne pas pour rien) :
	// les lignes suivantes restent sans marque
	const marks: ResolutionLineMark[] = [];
	for (const line of lines) {
		const read = readLine(line, variable);
		const solutions = read.ok ? solutionSet(read.parts, variable) : null;
		if (!read.ok || !solutions) {
			marks.push('unreadable');
			return {
				status: 'incorrect',
				feedback: unreadableFeedback(
					line,
					marks.length,
					read.ok ? 'unreadable' : read.reason,
					variable,
					isInequality
				),
				lines: marks
			};
		}
		if (!sameSolutions(previous, solutions)) {
			marks.push('not-equivalent');
			const k = marks.length;
			// Sens oublié : la ligne garde le sens de la précédente, et retournée elle aurait les
			// bonnes solutions (`-2x ⩾ 6` puis `x ⩾ -3`) ; pas pour un sens changé à tort
			// (`2x > 6` puis `x < 3`) ni hors d'une région
			const lineDirection = read.parts.length === 1 ? direction(read.parts[0].relation) : null;
			const flippedSet =
				previous.kind === 'region' && lineDirection !== null && lineDirection === previousDirection
					? inequalitySolutions(flipped(read.parts[0]), variable)
					: null;
			return {
				status: 'incorrect',
				feedback:
					flippedSet && sameSolutions(previous, flippedSet)
						? `Ligne ${k} : en multipliant ou en divisant par un nombre négatif, on change le sens.`
						: `La ligne ${k} n'a pas les mêmes solutions que la précédente.`,
				lines: marks
			};
		}
		marks.push('ok');
		previous = solutions;
		previousDirection = read.parts.length === 1 ? direction(read.parts[0].relation) : null;
	}

	// Lignes exigées : la conclusion, plus les étapes avant elle qui ne sont ni une autre
	// conclusion (recopiée) ni l'énoncé recopié
	const minLines = Math.max(1, Math.floor(fields.minLines ?? 1));
	const steps = lines
		.slice(0, -1)
		.filter(
			(line) =>
				conclusionValues(line, variable) === null &&
				!(fields.equation && sameWriting(line, fields.equation))
		).length;
	if (steps + 1 < minLines) {
		return {
			status: 'incorrect',
			feedback: `Écris les étapes de ta résolution : au moins ${minLines} lignes.`,
			lines: marks
		};
	}

	const last = lines[lines.length - 1];
	const finalValues = conclusionValues(last, variable);
	if (finalValues === null) {
		const reversed = isInequality ? reversedConclusion(last, variable) : null;
		return {
			status: 'incorrect',
			feedback: reversed
				? `Écris ${variable} à gauche : ${reversed}`
				: isInequality
					? `Termine ta résolution par « ${variable} ⩽ … » ou « ${variable} ⩾ … ».`
					: `Termine ta résolution par « ${variable} = … ».`,
			lines: marks
		};
	}
	return { status: 'correct', lines: marks, finalValues };
}

/**
 * Valeurs de la conclusion attendue (`x={{s}}` → `['{{s}}']`, `x\le -3` → `['-3']`,
 * `x=1\text{ ou }x=-2` → `['1', '-2']`), auxquelles les valeurs de l'élève sont comparées
 */
export function expectedResolutionValues(
	expected: string,
	fields: ResolutionBlankFields
): string[] {
	const variable = fields.variable?.trim() || DEFAULT_VARIABLE;
	const values = conclusionValues(expected, variable);
	if (values) return values;
	const sign = expected.indexOf('=');
	return [sign < 0 ? expected : expected.slice(sign + 1).trim()];
}

/**
 * Réponse attendue d'une case « résolution » (`x={{s}}`, `x\le {{k}}`,
 * `x={{a}}\text{ ou }x={{b}}`), vérifiée par le juge lui-même comme une résolution
 * d'UNE ligne : sinon toute réponse de l'élève serait fausse sans le dire (énoncé
 * illisible, attendue qui n'est pas sa solution).
 */
export function readExpectedResolution(
	expected: string,
	fields: ResolutionBlankFields
): { ok: true } | { ok: false; error: string } {
	const verdict = judgeResolutionAnswer(expected, { ...fields, minLines: 1 });
	if (verdict.status === 'correct') return { ok: true };
	return {
		ok: false,
		error: `pas la solution de « ${fields.equation ?? ''} » écrite « ${fields.variable?.trim() || DEFAULT_VARIABLE} = … » (${verdict.feedback ?? 'vide'})`
	};
}
