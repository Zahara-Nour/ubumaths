/**
 * Atelier — une fonction définie sur un intervalle : `f(x) = x^2 sur [0;+∞[`.
 *
 * Phase 0 `docs/archive/wip/atelier-intervalle-phase0.md` (I1-I6, validée le
 * 2026-10-13), lot 1. L'ensemble s'écrit dans le même champ que la définition,
 * après le mot « sur » ; il est lu par `parseStudentDomain`, le parseur des
 * réponses d'élève (intervalles, réunions, `ℝ \ {0}`, `ℝ₊`…).
 *
 * L'objet range l'ÉCRITURE de l'élève (`FunctionObject.interval`), relue à la
 * demande : la même chaîne sert à réafficher le champ et à retrouver l'ensemble.
 *
 * ⚠️ Mesuré dans Chromium (`intervalle-champ.svelte.test.ts`) : MathLive écrit
 * « sur » en trois lettres collées à ce qui précède (`x^2sur[0;1]`) et retire les
 * espaces. Le mot se reconnaît donc à ce qui le SUIT (un ensemble), pas à un
 * blanc devant : `surface` ou `s·u·r·x` ne sont pas coupés.
 *
 * « pour » suivi d'une condition (`f(x) = x pour 2 < x < 4`, chantier
 * `fonctions-domaines`, phase 0 validée par David le 2026-11-28) vaut « sur »
 * suivi de l'ensemble. L'objet range la condition écrite, et la carte la
 * réaffiche après « pour » : c'est l'écriture qui dit le mot (`isConditionWritten`).
 * Plusieurs formules (`x pour x < 2, x² pour x ≥ 2`) font une fonction par
 * morceaux : `piecewise.ts`, chantier `fonctions-par-morceaux`.
 *
 * @module atelier/interval
 */

import type { AtelierObject } from './types';
import { MAX_INTERVAL_LENGTH } from './types';
import type { Domain, Interval } from '#lib/mathAST/domain/types.ts';
import type { MathNode } from '#lib/mathAST/types.ts';
import { parseStudentDomain } from '#lib/mathAST/domain/validation/parse-student-domain.ts';
import { expandExcludedPoints } from '#lib/mathAST/domain/validation/compare-domains.ts';
import { computeDomain } from '#lib/mathAST/domain/compute.ts';
import {
	complement,
	containsValue,
	difference,
	intersect,
	isEmpty,
	isUniversal,
	union
} from '#lib/mathAST/domain/algebra.ts';
import { formatEndpointValue, formatInterval } from '#lib/mathAST/domain/format.ts';
import { UNIVERSAL_DOMAIN } from '#lib/mathAST/domain/factory.ts';
import { endpointToNumber } from '#lib/math/intervals/index.ts';
import { number } from '#lib/mathAST/factory.ts';
import { computeNumericValue } from '#lib/mathAST/eval/numeric-value.ts';
import type { CurvePiece } from '#lib/grapheur/restriction.ts';
import { substitute } from '#lib/mathAST/eval/substitute.ts';
import { constantOf } from './constant';
import { toCustom } from '#lib/mathAST/custom-generator.ts';
import {
	astOf,
	parseDefinition,
	readingMode,
	readNumber,
	referencesOf,
	variablesOf,
	withIndexedNames,
	type ReadingMode
} from './parse';
import type { Provenance } from './parse';
import { INTERNAL_LETTER, renameVariableIn } from './letter';
import {
	domainText,
	intervalKeyword,
	intervalWord,
	isConditionWritten,
	JOIN_IN_TEXT,
	UNREADABLE_CONDITION
} from './interval-words';
import { piecesOf } from './piecewise';
import {
	isolatedPoints,
	POINTS_ONLY,
	readWrittenSet,
	UNREADABLE_INTERVAL
} from '#lib/mathAST/cli/core/written-set.ts';

export { intervalKeyword, intervalWord, isConditionWritten, UNREADABLE_CONDITION };
export { POINTS_ONLY, UNREADABLE_INTERVAL };
import { derivativeOf, displayName, reciprocalOf } from './names';
import {
	affinePreimage,
	citedSet,
	composedMessage,
	conditionText,
	intervalText,
	numericValue,
	outsideIntervalMessage,
	outsideSetRefusal,
	segmentRefusal,
	type CitedSet,
	type ComposedCondition,
	type SetLookup
} from '#lib/mathAST/cli/core/context-sets.ts';

export { affinePreimage, composedMessage, conditionText, intervalText, outsideIntervalMessage };

// =============================================================================
// Types
// =============================================================================

/** Une saisie coupée au mot « sur » : la définition, et l'ensemble écrit après (`null` sans « sur »). */
export interface SplitDefinition {
	readonly body: string;
	readonly written: string | null;
}

/** L'ensemble lu : `null` pour ℝ (rien à retenir), ou le refus en français. */
export type ReadInterval =
	| { readonly ok: true; readonly domain: Domain | null }
	| { readonly ok: false; readonly message: string };

/**
 * Les valeurs d'un intervalle à paramètre (`[k;5]`, chantier fonctions-morceaux) :
 * l'arbre de chaque nom cité, déjà substitué (`k` → `6`). Le refus dit avec
 * quelles valeurs l'ensemble est impossible (« (k = 6) »).
 */
export type IntervalValues = ReadonlyMap<string, MathNode>;

/** L'écriture à ranger (`undefined` pour ℝ), ou le refus. */
export type CheckedInterval =
	| { readonly ok: true; readonly interval: string | undefined }
	| { readonly ok: false; readonly message: string };

// =============================================================================
// Constantes
// =============================================================================

export const ONLY_FUNCTIONS = 'Seule une fonction se définit sur un intervalle.';

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Couper une saisie au mot « sur » suivi d'un ensemble ; sinon la saisie reste
 * entière. Une écriture PAR MORCEAUX (`x pour x < 2, x² pour x ≥ 2`) reste
 * entière aussi : chaque morceau garde sa condition, la définition les lit
 * toutes (`piecewise.ts`).
 */
export function splitInterval(typed: string, mode: ReadingMode): SplitDefinition {
	if (piecesOf(typed, mode) !== null) return { body: typed, written: null };
	const word = intervalWord(typed, mode);
	if (word === null) return { body: typed, written: null };
	return { body: word.before.trim(), written: word.after.trim() };
}

/**
 * Les noms d'objets cités dans les BORNES d'un ensemble (`[k;5]` → `k`, `[-a;2b]`
 * → `a`, `b`), dans l'ordre ; vide pour un ensemble numérique. Ni la lettre de
 * la fonction (`[t;5]` dans `f(t)`) ni `x` : une borne ne dépend pas de
 * l'inconnue, l'ensemble reste illisible.
 */
export function intervalNamesOf(written: string, letter: string = INTERNAL_LETTER): string[] {
	if (written.trim() === '' || written.length > MAX_INTERVAL_LENGTH) return [];
	const names: string[] = [];
	// Chaque borne lue rend ses lettres, puis vaut 1 : la lecture va jusqu'au bout
	const collect = (node: MathNode): MathNode => {
		const indexed = withIndexedNames(node, undefined);
		const found = [...variablesOf(node, undefined)];
		for (const name of found) if (!names.includes(name)) names.push(name);
		return substitute(indexed, Object.fromEntries(found.map((name) => [name, number('1')])));
	};
	const read = parseStudentDomain(domainText(written, letter), letter, { bound: collect });
	if (!read.success) return [];
	return names.filter((name) => name !== letter && name !== INTERNAL_LETTER);
}

/**
 * L'ensemble écrit, la valeur `from` renommée en `to` dans ses bornes
 * (`[k;5]` → `[m;5]`) ; tel quel s'il ne la cite pas.
 */
export function renamedInInterval(
	written: string,
	from: string,
	to: string,
	letter: string = INTERNAL_LETTER
): string {
	if (!intervalNamesOf(written, letter).includes(from)) return written;
	const shape = /^([A-Za-z])(?:_(\d+))?$/.exec(from);
	if (shape === null) return written;
	const [, base, index] = shape;
	const pattern =
		index === undefined
			? new RegExp(`(?<![A-Za-z\\\\])${base}(?![A-Za-z_])`, 'g')
			: new RegExp(`(?<![A-Za-z\\\\])${base}_(?:\\{${index}\\}|${index})(?![0-9])`, 'g');
	const renamed = written.replace(pattern, to);
	return intervalNamesOf(renamed, letter).includes(to) ? renamed : written;
}

/**
 * Lire l'ensemble écrit après « sur », bornes à paramètre remplacées par `values`.
 *
 * @param points - Accepter un ensemble fait de points (`x = 0`) : la condition
 *   d'un morceau, que les autres morceaux complètent (`checkPieces`)
 */
export function readInterval(
	written: string,
	letter: string = INTERNAL_LETTER,
	values?: IntervalValues,
	points = false
): ReadInterval {
	const bound =
		values === undefined || values.size === 0
			? undefined
			: (node: MathNode) =>
					substitute(withIndexedNames(node, undefined), Object.fromEntries(values));
	return readWrittenSet(written, letter, { ...(bound && { bound }), points });
}

/**
 * L'ensemble à ranger pour une définition (déjà en x), ou le refus : illisible,
 * vide, réduit à un point, ou qui déborde du domaine de la fonction (I3).
 *
 * La définition qui cite d'autres objets n'est pas jugée sur son domaine : il
 * dépend de leurs valeurs.
 */
export function checkInterval(
	written: string,
	definition: string,
	provenance: Provenance,
	functionNames: readonly string[],
	letter: string = INTERNAL_LETTER,
	values?: IntervalValues
): CheckedInterval {
	const checked = checkReadInterval(written, definition, provenance, functionNames, letter, values);
	if (checked.ok || values === undefined || values.size === 0) return checked;
	// Illisible avec des valeurs : la lettre n'est pas le souci, le refus reste celui d'avant
	if (checked.message === UNREADABLE_INTERVAL) return checked;
	return { ok: false, message: withValues(checked.message, values) };
}

/** « L'intervalle est vide. » → « L'intervalle est vide (k = 6). » */
function withValues(message: string, values: IntervalValues): string {
	const shown = [...values].map(([name, value]) => `${name} = ${valueText(value)}`).join(', ');
	return `${message.replace(/\.$/, '')} (${shown}).`;
}

/** La valeur d'un paramètre à l'écran : `6`, `5,5`, `−1` (au plus 4 décimales). */
function valueText(value: MathNode): string {
	const numeric = computeNumericValue(value);
	if (numeric === null || !Number.isFinite(numeric)) return toCustom(value).replace(/-/g, '−');
	return String(Number(numeric.toFixed(4)))
		.replace('.', ',')
		.replace(/-/g, '−');
}

function checkReadInterval(
	written: string,
	definition: string,
	provenance: Provenance,
	functionNames: readonly string[],
	letter: string,
	values: IntervalValues | undefined
): CheckedInterval {
	const read = readInterval(written, letter, values);
	if (!read.ok) return read;
	if (read.domain === null) return { ok: true, interval: undefined };
	const outside = formulaOutside(read.domain, definition, provenance, functionNames, letter);
	return outside === null
		? { ok: true, interval: written.trim() }
		: { ok: false, message: outside };
}

/**
 * I3 : « √x n'est pas défini sur tout ]−1 ; +∞[ (pas en −0,5). », ou `null`
 * quand la formule (en x) est définie sur tout l'ensemble. Une formule qui cite
 * d'autres objets n'est pas jugée : son domaine dépend de leurs valeurs.
 *
 * @param letter - La lettre de l'élève, pour écrire la formule dans le message
 */
function formulaOutside(
	domain: Domain,
	definition: string,
	provenance: Provenance,
	functionNames: readonly string[],
	letter: string
): string | null {
	const ast = astOf(definition, provenance, functionNames);
	const cites = referencesOf(definition, provenance, functionNames).some(
		(r) => r.name !== INTERNAL_LETTER
	);
	if (ast === null || cites) return null;

	const computed = computeDomain(ast, INTERNAL_LETTER);
	if (computed.unresolved !== undefined) return null;
	const outside = difference(expandExcludedPoints(domain), expandExcludedPoints(computed.domain));
	if (isEmpty(outside)) return null;

	const shown = letter === INTERNAL_LETTER ? ast : renameVariableIn(ast, INTERNAL_LETTER, letter);
	const point = faultyPoint(outside);
	// Un morceau en un point (`1/x pour x = 0`) : « n'est pas défini en 0 »
	if (isolatedPoints(domain) > 0 && point !== null) {
		return `${toCustom(shown)} n'est pas défini en ${point}.`;
	}
	return `${toCustom(shown)} n'est pas défini sur tout ${intervalText(domain)}${point === null ? '' : ` (pas en ${point})`}.`;
}

/** L'ensemble d'une fonction par morceaux (`null` pour ℝ), ou le refus. */
export type CheckedPieces =
	| { readonly ok: true; readonly domain: Domain | null }
	| { readonly ok: false; readonly message: string };

/**
 * Une définition par morceaux (`x pour x < k, x^2 pour x ≥ k`, rangée en x) :
 * son ensemble — la réunion des conditions, ℝ avec « sinon » —, ou le refus.
 * Refus : un morceau qui ne s'écrit pas (`piecesOf`), une condition illisible,
 * des conditions qui se chevauchent (Q1), une formule hors de son domaine sur
 * sa condition (`ln(x) pour x < 1`). Les valeurs des conditions (`k`)
 * remplacées par `values`, comme les bornes de `[k;5]`.
 *
 * @param letter - La lettre de l'élève, pour écrire les formules dans les messages
 */
export function checkPieces(
	definition: string,
	provenance: Provenance,
	functionNames: readonly string[],
	letter: string = INTERNAL_LETTER,
	values?: IntervalValues
): CheckedPieces {
	const checked = checkReadPieces(definition, provenance, functionNames, letter, values);
	if (checked.ok || values === undefined || values.size === 0) return checked;
	if (checked.message === UNREADABLE_CONDITION) return checked;
	return { ok: false, message: withValues(checked.message, values) };
}

function checkReadPieces(
	definition: string,
	provenance: Provenance,
	functionNames: readonly string[],
	letter: string,
	values: IntervalValues | undefined
): CheckedPieces {
	const pieces = piecesOf(definition, readingMode(provenance));
	if (pieces === null) return { ok: true, domain: null };
	if (!pieces.ok) return pieces;
	const parsed = parseDefinition('function', definition, provenance, functionNames);
	if (parsed.error !== undefined) return { ok: false, message: parsed.error };

	const domains: Domain[] = [];
	for (const piece of pieces.pieces) {
		const read = readInterval(piece.condition, INTERNAL_LETTER, values, true);
		if (!read.ok) return read;
		const domain = read.domain ?? UNIVERSAL_DOMAIN;
		for (const other of domains) {
			const common = intersect(expandExcludedPoints(domain), expandExcludedPoints(other));
			if (!isEmpty(common)) return { ok: false, message: overlapMessage(common) };
		}
		domains.push(domain);
		const outside = formulaOutside(domain, piece.body, provenance, functionNames, letter);
		if (outside !== null) return { ok: false, message: outside };
	}
	const covered = domains.reduce(union);
	if (pieces.otherwise === null) {
		if (isolatedPoints(covered) > 0) return { ok: false, message: POINTS_ONLY };
		return { ok: true, domain: isUniversal(covered) ? null : covered };
	}
	const rest = complement(expandExcludedPoints(covered));
	if (!isEmpty(rest)) {
		const outside = formulaOutside(rest, pieces.otherwise, provenance, functionNames, letter);
		if (outside !== null) return { ok: false, message: outside };
	}
	return { ok: true, domain: null };
}

/**
 * L'ensemble de chaque morceau d'une définition par morceaux, dans l'ordre
 * écrit, puis celui de « sinon » (les nombres qu'aucun autre morceau ne prend,
 * `null` sans « sinon » ou quand il ne reste rien), comme `checkReadPieces`
 * les lit. `null` : pas une définition par morceaux, ou une condition illisible.
 * Chantier morceaux-etude, PR 2 (`piecewise-solve.ts`).
 */
export function pieceDomainsOf(
	definition: string,
	provenance: Provenance,
	values: IntervalValues | undefined
): { readonly pieces: readonly Domain[]; readonly otherwise: Domain | null } | null {
	const written = piecesOf(definition, readingMode(provenance));
	if (written === null || !written.ok) return null;
	const pieces: Domain[] = [];
	for (const piece of written.pieces) {
		const read = readInterval(piece.condition, INTERNAL_LETTER, values, true);
		if (!read.ok) return null;
		pieces.push(read.domain ?? UNIVERSAL_DOMAIN);
	}
	if (written.otherwise === null) return { pieces, otherwise: null };
	const covered = pieces.reduce(union);
	const rest = complement(expandExcludedPoints(covered));
	return { pieces, otherwise: isEmpty(rest) ? null : rest };
}

/** Q1 : « Les conditions se chevauchent sur ]2 ; 3[ : … » */
function overlapMessage(common: Domain): string {
	return `Les conditions se chevauchent sur ${intervalText(common)} : chaque nombre doit appartenir à un seul morceau.`;
}

/**
 * Les noms d'objets cités par les conditions d'une définition par morceaux
 * (`x pour x < k, …` → `k`), dans l'ordre ; vide sans morceaux.
 */
export function piecesNamesOf(definition: string, provenance: Provenance): string[] {
	const pieces = piecesOf(definition, readingMode(provenance));
	if (pieces === null || !pieces.ok) return [];
	const names: string[] = [];
	for (const piece of pieces.pieces) {
		for (const name of intervalNamesOf(piece.condition)) {
			if (!names.includes(name)) names.push(name);
		}
	}
	return names;
}

/**
 * L'ensemble d'une fonction, ou `null` (pas une fonction, ou définie sur son
 * domaine) : le sien (`interval`) croisé avec celui qu'elle hérite des
 * fonctions qu'elle cite (`inheritedInterval`, décision d).
 */
export function intervalDomainOf(object: AtelierObject | undefined): Domain | null {
	if (object?.kind !== 'function') return null;
	const read =
		object.interval === undefined
			? null
			: readInterval(object.interval, object.letter ?? INTERNAL_LETTER);
	// Un ensemble à paramètre (`[k;5]`) : celui que le dernier recalcul a lu avec les valeurs
	const own = object.parameterInterval ?? (read?.ok ? read.domain : null);
	const inherited = object.inheritedInterval ?? null;
	if (own === null || inherited === null) return own ?? inherited;
	return intersect(own, inherited);
}

/**
 * Décision d (2026-10-13) : ce que chaque fonction hérite des fonctions qu'elle
 * cite (`g(x) = f(x) + 1` → l'ensemble de f ; plusieurs → l'intersection), en
 * chaîne (`h = 2g`), et pour une dérivée celui de sa fonction — plus le refus
 * des définitions qu'on ne sait pas restreindre (`g(x) = f(2x)`, décision c)
 * ou dont l'ensemble est vide. Points fixes : un passage par maillon de chaîne.
 *
 * @param functionNames - Les noms citables, pour relire les définitions
 */
export function citedIntervals(
	objects: readonly AtelierObject[],
	functionNames: readonly string[],
	/** `g(x) = f⁻¹(x)` : l'ensemble de départ de f⁻¹, pas celui de f (`citedReciprocalInterval`). */
	withReciprocals?: (
		text: string,
		others: (text: string) => CitedInterval | null
	) => CitedInterval | null
): {
	inherited: Map<string, Domain>;
	refused: Map<string, string>;
	/** Les conditions des composées (`g(x) = f(2x)` → « 2x doit être dans [0 ; +∞[ ») */
	conditions: Map<string, readonly string[]>;
} {
	const inherited = new Map<string, Domain>();
	const refused = new Map<string, string>();
	const conditions = new Map<string, readonly string[]>();
	const byName = new Map(objects.map((o) => [o.name, o]));
	const get = (name: string): AtelierObject | undefined => {
		const object = byName.get(name);
		if (object?.kind !== 'function') return object;
		const { inheritedInterval: _stale, ...rest } = object;
		const domain = inherited.get(name);
		return domain === undefined ? rest : { ...rest, inheritedInterval: domain };
	};
	// La définition en texte, appels compris (`f(x)+1`), relue une seule fois
	const texts = new Map<string, string>();
	for (const o of objects) {
		if (o.kind !== 'function' || derivativeOf(o.name) !== null || reciprocalOf(o.name) !== null) {
			continue;
		}
		const ast = astOf(o.definition, o.provenance, functionNames);
		if (ast !== null) texts.set(o.name, toCustom(ast));
	}
	for (let pass = 0; pass <= objects.length; pass++) {
		let changed = false;
		refused.clear();
		conditions.clear();
		for (const o of objects) {
			if (o.kind !== 'function') continue;
			let domain: Domain | null = null;
			const derivative = derivativeOf(o.name);
			if (derivative !== null) {
				domain = inherited.get(derivative.base) ?? null;
			} else {
				const text = texts.get(o.name);
				if (text === undefined) continue;
				const others = (typed: string) =>
					citedIntervalDomain((n) => (n === o.name ? undefined : get(n)), typed, INTERNAL_LETTER);
				const cited = withReciprocals === undefined ? others(text) : withReciprocals(text, others);
				if (cited?.kind === 'composed') refused.set(o.name, composedMessage(cited));
				else if (cited !== null) {
					domain = cited.domain;
					if (cited.conditions.length > 0) {
						// Relues dans la lettre interne : écrites dans celle de l'élève (`g(t) = f(2t)`)
						const letter = o.letter ?? INTERNAL_LETTER;
						const typed = cited.conditions.map((c) => ({
							...c,
							argument: inLetter(c.argument, letter)
						}));
						conditions.set(o.name, [...new Set(typed.map(conditionText))]);
					}
				}
			}
			const before = inherited.get(o.name);
			if (domain === null) {
				if (before !== undefined) {
					inherited.delete(o.name);
					changed = true;
				}
			} else if (before === undefined || JSON.stringify(before) !== JSON.stringify(domain)) {
				inherited.set(o.name, domain);
				changed = true;
			}
		}
		if (!changed) break;
	}
	for (const [name, domain] of inherited) {
		const effective = intervalDomainOf(get(name));
		if (refused.has(name) || effective === null || !isEmpty(effective)) continue;
		const why = isEmpty(domain)
			? "les ensembles des fonctions qu'elle cite n'ont aucun nombre en commun"
			: `les fonctions qu'elle cite ne le sont que sur ${intervalText(domain)}`;
		refused.set(name, `${displayName(name)} n'est définie nulle part : ${why}.`);
	}
	return { inherited, refused, conditions };
}

/** `.domaine f`, `.domaine f(x)`, `.domaine f'` : le nom visé. */
const DOMAIN_TARGET = /^([A-Za-z](?:_\d+)?)(['′]*)\s*(?:\(\s*[A-Za-z]\s*\))?$/;

/**
 * Décision a : `.domaine f` quand f a un ensemble — « f est définie sur
 * [0 ; +∞[ (ensemble choisi) ; sans ce choix, elle le serait sur ℝ. » La
 * seconde moitié se tait quand l'ensemble EST le domaine (ou qu'il ne se
 * calcule pas). `null` : pas une fonction à ensemble, la commande suit son cours.
 *
 * @param typed - L'argument tapé (`f`, `f(x)`)
 * @param expression - Son expression, noms remplacés (`(x^2)`)
 */
export function chosenDomainAnswer(
	get: (name: string) => AtelierObject | undefined,
	typed: string,
	expression: string
): string | null {
	const match = DOMAIN_TARGET.exec(typed.trim());
	if (match === null) return null;
	const name = match[1] + "'".repeat(match[2].length);
	const object = get(name);
	// Par morceaux : l'ensemble est la réunion des conditions, ℝ compris (sans trou, ou « sinon »)
	if (
		object?.kind === 'function' &&
		object.status === 'ok' &&
		piecesOf(object.definition, readingMode(object.provenance ?? 'url')) !== null
	) {
		const own = intervalDomainOf(object);
		return `${displayName(name)} est définie sur ${own === null ? 'ℝ' : intervalText(own)} (réunion des conditions de ses morceaux).`;
	}
	const domain = intervalDomainOf(object);
	// En erreur (`f(2x)`, ensemble vide) : la commande suit son cours, rien à affirmer
	if (domain === null || object?.status !== 'ok' || isEmpty(domain)) return null;
	// Sans « sur » à elle, l'ensemble vient des fonctions citées (décision d)
	const origin =
		object?.kind === 'function' && object.interval === undefined
			? 'ensemble hérité'
			: 'ensemble choisi';
	// Q2 du chantier composees : `g(x) = f(2x)` dit pourquoi
	const conditions = object?.kind === 'function' ? (object.inheritedConditions ?? []) : [];
	const why =
		origin === 'ensemble hérité' && conditions.length > 0
			? `${origin} : ${conditions.join(' et ')}`
			: origin;
	const chosen = `${displayName(name)} est définie sur ${intervalText(domain)} (${why})`;
	const ast = astOf(expression);
	const natural = ast === null ? null : computeDomain(ast, INTERNAL_LETTER);
	if (natural === null || natural.unresolved !== undefined) return `${chosen}.`;
	const a = expandExcludedPoints(domain);
	const b = expandExcludedPoints(natural.domain);
	const same = isEmpty(difference(a, b)) && isEmpty(difference(b, a));
	return same
		? `${chosen}.`
		: `${chosen} ; sans ${origin === 'ensemble hérité' ? 'cet héritage' : 'ce choix'}, elle le serait sur ${intervalText(natural.domain)}.`;
}

/** `2x` relu dans la lettre de l'élève (`2t`), tel quel s'il ne se relit pas. */
function inLetter(argument: string, letter: string): string {
	if (letter === INTERNAL_LETTER) return argument;
	const ast = astOf(argument, 'text');
	return ast === null ? argument : toCustom(renameVariableIn(ast, INTERNAL_LETTER, letter));
}

/**
 * L'ensemble d'une fonction en morceaux numériques, pour le tracé (lot 3, I5) :
 * `π` devient `3,14…`, `ℝ \ {0}` deux morceaux. `undefined` sans ensemble — et
 * aussi pour un ensemble que le grapheur ne saurait pas couper (borne non
 * numérique, ensemble par conditions) : la courbe se trace alors entière.
 */
export function plotRestrictionOf(object: AtelierObject | undefined): CurvePiece[] | undefined {
	const domain = intervalDomainOf(object);
	// `sur ℝ` équivaut à pas d'ensemble : rien à poser
	if (domain === null || isUniversal(domain)) return undefined;
	const expanded = expandExcludedPoints(domain);
	if (expanded.kind !== 'interval_set') return undefined;
	const pieces = expanded.intervals.map((interval) => ({
		from: endpointToNumber(interval.lower.value),
		to: endpointToNumber(interval.upper.value),
		fromClosed: interval.lower.type === 'closed',
		toClosed: interval.upper.type === 'closed'
	}));
	if (pieces.some((p) => Number.isNaN(p.from) || Number.isNaN(p.to))) return undefined;
	return pieces.sort((a, b) => a.from - b.from);
}

/** L'ensemble d'une fonction à l'écran, ou `null`. */
export function intervalLabelOf(object: AtelierObject): string | null {
	const domain = intervalDomainOf(object);
	return domain === null ? null : intervalText(domain);
}

/**
 * L'ensemble dans le champ MathLive de la carte. Venu d'un champ de maths, il
 * est rendu tel quel ; venu de Calcul (texte), il est réécrit en LaTeX depuis
 * sa lecture — l'écriture que `parseStudentDomain` relit.
 */
export function intervalFieldLatex(object: AtelierObject): string | null {
	if (object.kind !== 'function' || object.interval === undefined) return null;
	if (readingMode(object.provenance ?? 'url') === 'latex') return object.interval;
	// Une condition (`x > 2`) : réécrite telle quelle en LaTeX, jamais en intervalle
	if (isConditionWritten(object.interval)) return conditionFieldLatex(object.interval);
	// À paramètre (`[k;5]`) : l'écriture, jamais les valeurs du moment (le champ relu les figerait)
	if (intervalNamesOf(object.interval, object.letter ?? INTERNAL_LETTER).length > 0) {
		// Mêmes réécritures que l'ensemble numérique ci-dessous : `]0;k] \ {1}` se relit
		return object.interval
			.replace(/∞/g, '\\infty ')
			.replace(/−/g, '-')
			.replace(/ℝ/g, '\\R ')
			.replace(/∪/g, '\\cup ')
			.replace(/π/g, '\\pi ')
			.replace(/\s*\\(?=\s|\{)/g, '\\setminus ')
			.replace(/\{/g, '\\{')
			.replace(/\}/g, '\\}')
			.replace(/\s+/g, '');
	}
	// L'ensemble PROPRE, jamais l'héritage (décision d) : le champ relu le rangerait
	const read = readInterval(object.interval, object.letter ?? INTERNAL_LETTER);
	const domain = read.ok ? read.domain : null;
	if (domain === null) return null;
	return formatInterval(domain)
		.replace(/∞/g, '\\infty ')
		.replace(/ℝ/g, '\\R ')
		.replace(/∪/g, '\\cup ')
		.replace(/π/g, '\\pi ')
		.replace(/\s\\\s/g, '\\setminus ')
		.replace(/\{/g, '\\{')
		.replace(/\}/g, '\\}')
		.replace(/\s+/g, '');
}

/** Une condition tapée en texte (`2 ≤ x < 4 ou x ≠ 7`), en LaTeX que le champ relit. */
export function conditionFieldLatex(written: string): string {
	return written
		.split(JOIN_IN_TEXT)
		.map((part, i) =>
			i % 2 === 1
				? `\\text{ ${part} }`
				: part
						.replace(/[≤⩽]/g, '\\le ')
						.replace(/[≥⩾]/g, '\\ge ')
						.replace(/≠/g, '\\ne ')
						.replace(/−/g, '-')
						.replace(/∞/g, '\\infty ')
						.replace(/π/g, '\\pi ')
						// Les espaces tombent, sauf celle qui finit une commande (`\le x`)
						.replace(/(?<!\\[A-Za-z]+)\s+/g, '')
						.trim()
		)
		.join('');
}

/** La lecture des ensembles (`context-sets.ts`) d'après les objets de la mémoire. */
export function setLookupFrom(get: (name: string) => AtelierObject | undefined): SetLookup {
	return {
		domainOf: (name) => intervalDomainOf(get(name)),
		constant: (written) => constantValue(written, get),
		has: (name) => get(name) !== undefined,
		parse: (written) => astOf(written, 'text')
	};
}

/**
 * I4 : le refus d'un calcul qui évalue une fonction hors de son ensemble
 * (`f(5)` avec f sur [0 ; 2]), ou `null` — `outsideSetRefusal`, d'après les objets.
 */
export function outsideIntervalRefusal(
	get: (name: string) => AtelierObject | undefined,
	input: string
): string | null {
	return outsideSetRefusal(setLookupFrom(get), input);
}

/** Ce que l'étude d'une commande tire des fonctions qu'elle cite (`citedSet`). */
export type CitedInterval = CitedSet;
export type { ComposedCondition };

/**
 * Lot 2 : l'ensemble sur lequel une commande étudie les fonctions qu'elle cite —
 * `citedSet`, d'après les objets.
 */
export function citedIntervalDomain(
	get: (name: string) => AtelierObject | undefined,
	typed: string,
	variable: string
): CitedInterval | null {
	return citedSet(setLookupFrom(get), typed, variable);
}

/**
 * Décision f : la tangente en x₀ hors de l'ensemble de la fonction (une borne
 * fermée est dedans), ou `null`.
 */
export function tangentRefusal(object: AtelierObject | undefined, at: number): string | null {
	const domain = intervalDomainOf(object);
	if (object === undefined || domain === null || containsValue(domain, at)) return null;
	return outsideIntervalMessage(displayName(object.name), `x₀ = ${shownNumber(at)}`, domain);
}

/** Décision f : l'aire sous la courbe sur un [a ; b] qui sort de l'ensemble, ou `null`. */
export function areaRefusal(
	object: AtelierObject | undefined,
	from: number,
	to: number
): string | null {
	const domain = intervalDomainOf(object);
	if (object === undefined || domain === null) return null;
	return segmentRefusal({ domain, name: displayName(object.name) }, [
		{ written: shownNumber(from), value: from },
		{ written: shownNumber(to), value: to }
	]);
}

/** Les réglages à dessiner : sans la tangente ni l'aire refusées (décision f). */
export function allowedDisplay<
	D extends {
		readonly tangentAt: number | null;
		readonly integral: { readonly from: number; readonly to: number } | null;
	}
>(object: AtelierObject, display: D): D {
	const tangentOut =
		display.tangentAt !== null && tangentRefusal(object, display.tangentAt) !== null;
	const areaOut =
		display.integral !== null &&
		areaRefusal(object, display.integral.from, display.integral.to) !== null;
	if (!tangentOut && !areaOut) return display;
	return {
		...display,
		...(tangentOut && { tangentAt: null }),
		...(areaOut && { integral: null })
	};
}

/**
 * La valeur d'un argument, ou `null` s'il dépend d'une variable. Les VALEURS de
 * l'atelier y sont remplacées par la leur (`f(b)` avec b = 5, revue du lot 1).
 */
function constantValue(
	argument: string,
	get: (name: string) => AtelierObject | undefined
): number | null {
	const direct = readNumber(argument);
	if (direct !== null) return direct;
	const ast = astOf(argument);
	if (ast === null) return null;
	const bindings: Record<string, number> = {};
	// `a_1` sous son nom entier : la valeur de a_1, jamais celle de a (`variablesOf`)
	for (const variable of variablesOf(ast, undefined)) {
		const object = get(variable);
		const value =
			object?.kind === 'value' && object.status === 'ok' && object.unit === undefined
				? constantOf(object.definition, object.provenance, [])
				: null;
		if (value === null) return null;
		bindings[variable] = value;
	}
	return numericValue(substitute(ast, bindings));
}

/** Un nombre à l'écran : virgule décimale, signe moins typographique. */
function shownNumber(value: number): string {
	return String(Math.round(value * 1e4) / 1e4)
		.replace('.', ',')
		.replace('-', '−');
}

/** Un point de l'ensemble où la fonction n'est pas définie, à l'écran — une borne fermée d'abord. */
function faultyPoint(outside: Domain): string | null {
	if (outside.kind !== 'interval_set' || outside.intervals.length === 0) return null;
	const [first]: readonly Interval[] = outside.intervals;
	const lower = numericValue(first.lower.value);
	const upper = numericValue(first.upper.value);
	const shown = (node: MathNode) => formatEndpointValue(node).replace(/-/g, '−');
	if (first.lower.type === 'closed' && lower !== null) return shown(first.lower.value);
	if (first.upper.type === 'closed' && upper !== null) return shown(first.upper.value);
	if (lower !== null && upper !== null) {
		return String((lower + upper) / 2)
			.replace('.', ',')
			.replace('-', '−');
	}
	return null;
}
