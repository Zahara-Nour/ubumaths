/**
 * La figure dans une ligne (registre-reference, étape C, PR C7b ; ADR 0048, 0049).
 *
 * Le registre ne lit ni point ni courbe : la géométrie est un calculateur à part.
 * Ce module conduit donc, pour tout outil qui tient une mémoire des objets, la
 * part d'une ligne qui parle de la figure :
 * - une construction nommée (`I = milieu(A, B)`, `A = (1 ; 2)`, `d : y = …`) → le
 *   geste de la mémoire (`constructionAnswer`, `storePoint`, `storeCurve`) ;
 * - une construction ou un nom de la figure tapés seuls → la réponse de la
 *   géométrie (`constructionAnswer`, `figureAnswer`) ;
 * - une mesure → remplacée par sa valeur, la ligne revient à l'outil qui la
 *   calcule (`measuredLine`, `measuredArgument` pour l'argument d'une commande) ;
 * - un point ou une courbe cités dans un calcul → le refus (`figureAnswer`).
 *
 * Sans écran : il rend une réponse sans carte. L'habillage (« ≈ », « Garder »,
 * étapes retirées) reste à l'outil, qui prête aussi son calcul d'une ligne
 * (`FigureDesk.calculate`) pour écrire un nombre comme il l'écrit partout.
 *
 * @module object-memory/figure-line
 */

import {
	astOf,
	individualEntries,
	parseDefinition,
	pointCoordinatesOf,
	readingMode,
	referencesOf,
	variablesOf,
	type Provenance
} from '#lib/atelier/parse.ts';
import {
	CURVE_IN_CALCULATION,
	POINT_TWO,
	POINT_UNIT,
	citesXOrY,
	figureCitedMessage,
	hasRelation,
	splitCoordinates
} from '#lib/atelier/geometry.ts';
import { ONLY_FUNCTIONS, splitInterval } from '#lib/atelier/interval.ts';
import { nameRejectionMessage, reciprocalOf, validateName } from '#lib/atelier/names.ts';
import { gridFunctionCalledIn } from '#lib/atelier/grid-functions.ts';
import { measureCallNames, measuredText, pairNames } from '#lib/atelier/measures.ts';
import {
	bareLineShortcut,
	readConstruction,
	type ReadOutcome
} from '#lib/atelier/construction-read.ts';
import { objectKindOf, partsOf, specOfCall } from '#lib/atelier/construction-spec.ts';
import {
	approximatePoint,
	circleEquation,
	constructionFromText,
	constructionLatex,
	constructionOf,
	isConstruction,
	kindsOf,
	lineEquation,
	nodeOf,
	plainLatex,
	segmentLength,
	type BuiltOutcome
} from '#lib/atelier/construction.ts';
import type { AtelierObject, ObjectKind } from '#lib/atelier/types.ts';
import { toCustom } from '#lib/mathAST/custom-generator.ts';
import { toLatex } from '#lib/mathAST/latex-generator.ts';
import type { MathNode } from '#lib/mathAST/types.ts';
import { KIND_NAMES } from './definition.ts';
import type { Created, CreateInput, ObjectMemory, Refused, Updated } from './object-memory.ts';

// =============================================================================
// Types
// =============================================================================

/** Ce qui range : la mémoire des objets, ou l'outil qui la tient (l'Atelier, pour son historique). */
export interface FigureHolder {
	readonly names: readonly string[];
	readonly functionNames: readonly string[];
	readonly objects: readonly AtelierObject[];
	get(name: string): AtelierObject | undefined;
	create(input: CreateInput, provenance?: Provenance): Created | Refused;
	update(name: string, definition: string, provenance?: Provenance): Updated | Refused;
	/** Ce qui dépend de `name` (une construction circulaire se refuse). */
	removalOf(name: string): readonly string[];
}

/** Un nombre écrit par l'outil : le texte et le LaTeX d'une ligne de calcul. */
export type WrittenNumber =
	| { readonly ok: true; readonly text: string; readonly latex?: string }
	/** `message` : le refus de l'outil, ou `null` quand la ligne n'est pas un calcul. */
	| { readonly ok: false; readonly message: string | null };

/** L'outil devant la figure : qui range, qui calcule la géométrie, qui écrit un nombre. */
export interface FigureDesk {
	readonly holder: FigureHolder;
	readonly memory: ObjectMemory;
	/** Une ligne de calcul SANS figure, répondue comme l'outil répond partout (exact d'abord). */
	calculate(text: string, provenance: Provenance): WrittenNumber;
}

/** Ce que « Garder » créerait d'une construction tapée seule : la définition TELLE QU'ÉCRITE. */
export interface KeptConstruction {
	readonly kind: 'point' | 'curve';
	readonly definition: string;
	readonly provenance: Provenance;
}

/** Ce que la figure répond à une ligne, sans carte. */
export type FigureAnswer =
	| { readonly reads: 'refusal'; readonly message: string }
	/** La ligne a créé ou redéfini un point, une courbe. */
	| { readonly reads: 'defined'; readonly name: string; readonly object: AtelierObject }
	/** La ligne demandait un objet de la figure : ses coordonnées, son équation, sa longueur. */
	| {
			readonly reads: 'answer';
			readonly input: string;
			readonly output: string;
			readonly latex?: string;
			readonly keep?: KeptConstruction;
	  };

/** Une ligne où chaque mesure vaut sa valeur. */
export type MeasuredLine =
	| { readonly ok: false; readonly message: string }
	| {
			readonly ok: true;
			/** La ligne à calculer : `2AE + 1` → `2(sqrt(5)) + 1`. */
			readonly text: string;
			/** La ligne citait-elle une mesure ? */
			readonly changed: boolean;
			/** Une mesure n'a qu'une valeur approchée (un angle non remarquable) : « ≈ ». */
			readonly approximate: boolean;
	  };

// =============================================================================
// Constantes
// =============================================================================

/**
 * `d : y = 3x − 2` : un nom, « : » (`\colon` en LaTeX), puis le reste — qui
 * n'est une courbe que s'il porte une relation (`a : b` reste la division, C15).
 */
const CURVE_DEFINITION = /^\s*([A-Za-z](?:_\d+)?)\s*(?::|\\colon)\s*(.+)$/s;

/** `I = milieu(A, B)` : un nom, « = », puis la construction. */
// Tout mot avant « = » : un nom hors forme (`m2`) est refusé COMME nom, pas lu en calcul (revue)
const NAMED_CONSTRUCTION = /^\s*([A-Za-z][A-Za-z0-9_]*)\s*=(?!=)\s*([\s\S]+)$/;

/** `A(1 ; 2)` : la notation des manuels, qui n'est pas acceptée au lot 1 (G3, P5). */
const POINT_CALL = /^\s*([A-Za-z](?:_\d+)?)\s*\(([^()]*;[^()]*)\)\s*$/;

/**
 * Q-C7-1 (a), David, 2026-12-03 : dans une commande, une mesure vaut sa valeur ;
 * un angle qui n'a qu'une valeur approchée y est refusé.
 */
export const APPROXIMATE_IN_COMMAND =
	'Cet angle n’a qu’une valeur approchée : une commande demande une valeur exacte.';

// =============================================================================
// Refus communs
// =============================================================================

/** `I = 5` quand I est un point : un objet garde son genre (V62). */
export function kindKeptMessage(name: string, kind: ObjectKind): string {
	return `« ${name} » est déjà ${KIND_NAMES[kind]}.`;
}

function kindKept(name: string, kind: ObjectKind): FigureAnswer {
	return { reads: 'refusal', message: kindKeptMessage(name, kind) };
}

function refusal(message: string): FigureAnswer {
	return { reads: 'refusal', message };
}

/**
 * `L = (1 ; 2 ; 3)` : trois nombres entre parenthèses, c'est peut-être une liste
 * mal écrite — la forme à retaper, ou `null`.
 */
export function bracketedListRefusal(name: string, body: string): string | null {
	const inner = /^\s*\((.*)\)\s*$/s.exec(body);
	if (inner === null) return null;
	const read = individualEntries(inner[1], false);
	if (!('entries' in read) || read.entries.length < 3) return null;
	return `Pour créer une liste, écris les valeurs sans parenthèses : ${name} = ${read.entries.join(' ; ')}`;
}

// =============================================================================
// Définir : une courbe, un point, une construction
// =============================================================================

/** Créer ou redéfinir, et rendre l'objet tel que la mémoire le tient après le geste. */
function stored(
	holder: FigureHolder,
	existing: AtelierObject | undefined,
	input: CreateInput & { readonly name: string; readonly definition: string },
	provenance: Provenance
): FigureAnswer {
	const done =
		existing === undefined
			? holder.create(input, provenance)
			: holder.update(input.name, input.definition, provenance);
	if (!done.ok) return refusal(done.message);
	return { reads: 'defined', name: input.name, object: holder.get(input.name) ?? done.object };
}

/**
 * Créer — ou redéfinir — une courbe tapée sur une ligne (C1-C15), ou `null` si la
 * saisie n'en a pas la forme (elle suit alors le chemin d'un calcul).
 *
 * ⚠️ Un refus de forme (C8-C11) ne crée rien : l'élève corrige sa ligne.
 */
export function storeCurve(
	desk: FigureDesk,
	input: string,
	provenance: Provenance
): FigureAnswer | null {
	const match = CURVE_DEFINITION.exec(input);
	if (match === null) return null;
	const [, name, typedBody] = match;
	const body = typedBody.trim();
	if (!hasRelation(body)) return null;
	const { holder } = desk;
	const existing = holder.get(name);
	const cites = equationCitesXOrY(holder, body);
	if (existing !== undefined && existing.kind !== 'curve') {
		// `a : b = 2` avec deux valeurs reste une comparaison (C15) ; `d : y = 3x`
		// sur une valeur d ne la change pas en courbe (C12, V62)
		return cites ? kindKept(name, existing.kind) : null;
	}
	// `x : 2 = 4` : un nom réservé, sans x ni y — un calcul, comme avant la géométrie
	if (!cites && validateName(name, []) === 'reserved') return null;
	const rejection = validateName(
		name,
		holder.names.filter((n) => n !== name)
	);
	if (rejection !== null) return refusal(nameRejectionMessage(rejection, name));
	// Une courbe ne se restreint pas (seule une fonction se définit sur un intervalle)
	if (splitInterval(body, readingMode(provenance)).written !== null) return refusal(ONLY_FUNCTIONS);
	const read = parseDefinition('curve', body, provenance, holder.functionNames);
	if (read.error !== undefined) return refusal(read.error);
	return stored(holder, existing, { kind: 'curve', name, definition: body }, provenance);
}

/**
 * Le corps cite-t-il x ou y ? Lu sur l'ARBRE quand il se lit (`2xy`, `axy`),
 * sinon dans le texte (`y = 2x = 3`, que le parseur maison lit d'ailleurs).
 */
function equationCitesXOrY(holder: FigureHolder, body: string): boolean {
	const ast = astOf(body, 'text', holder.functionNames);
	if (ast === null) return citesXOrY(body);
	const variables = variablesOf(ast, holder.functionNames);
	return variables.has('x') || variables.has('y');
}

/**
 * Créer — ou redéfinir — un point tapé sur une ligne : `A = (1 ; 2)` (G3, P1-P8).
 *
 * Les refus de forme (P6, P7) et l'unité (P8) ne créent rien ; une coordonnée
 * illisible crée le point en erreur, comme toute définition (§2 E1).
 */
export function storePoint(
	desk: FigureDesk,
	name: string,
	typedBody: string,
	provenance: Provenance
): FigureAnswer {
	const { holder } = desk;
	const body = typedBody.trim();
	const existing = holder.get(name);
	if (existing !== undefined && existing.kind !== 'point') return kindKept(name, existing.kind);
	const split = splitCoordinates(body);
	if (!split.ok) {
		// P7 : trois nombres entre parenthèses, c'est peut-être une liste mal écrite
		const list = bracketedListRefusal(name, body);
		return refusal(
			split.message === POINT_TWO && list !== null ? `${POINT_TWO} ${list}` : split.message
		);
	}
	// Une coordonnée qui mesure le point lui-même (`A = (AM ; 0)`) : circulaire (revue de la PR 2)
	const selfMeasured = split.coordinates.some(
		(c) =>
			measureCallNames(c, provenance).includes(name) ||
			pairNames(c, provenance, (n) => n === name || holder.get(n)?.kind === 'point').includes(name)
	);
	if (selfMeasured) {
		return refusal(
			`« ${name} » ne peut pas se mesurer à partir de lui-même : une coordonnée de ${name} cite ${name}.`
		);
	}
	if (parseDefinition('point', body, provenance, holder.functionNames).error === POINT_UNIT) {
		return refusal(POINT_UNIT);
	}
	if (existing === undefined) {
		const rejection = validateName(name, holder.names);
		if (rejection !== null) return refusal(nameRejectionMessage(rejection, name));
	}
	return stored(holder, existing, { kind: 'point', name, definition: body }, provenance);
}

/**
 * Une ligne de construction (géométrie, lot 2 : L2, L3) — nommée, elle crée ou
 * redéfinit l'objet ; tapée seule, la géométrie répond. `null` : ce n'en est pas
 * une, la ligne suit le chemin d'un calcul.
 */
export function constructionAnswer(
	desk: FigureDesk,
	input: string,
	provenance: Provenance
): FigureAnswer | null {
	const { holder, memory } = desk;
	const named = NAMED_CONSTRUCTION.exec(input);
	if (named !== null) {
		const [, name, body] = named;
		const read = readConstruction(body, provenance);
		if (read === null || !isConstructionLine(holder, read, body, name)) return null;
		return storeConstruction(desk, name, body.trim(), provenance, read);
	}
	const read = readConstruction(input, provenance);
	if (read === null || !isConstructionLine(holder, read, input)) return null;
	return builtAnswer(desk, null, constructionFromText(memory, input, provenance), {
		definition: input.trim(),
		provenance
	});
}

/**
 * Est-ce bien une construction ? Deux écritures ont un autre sens :
 * - `(ab)` est un PRODUIT, sauf entre deux points de la mémoire (L4 : la
 *   lecture ne change pas ailleurs) — ou pour redéfinir une construction ;
 * - une fonction de la grille (`médiane(L)`) a son propre refus.
 */
function isConstructionLine(
	holder: FigureHolder,
	read: ReadOutcome,
	text: string,
	target?: string
): boolean {
	if (gridFunctionCalledIn(text) !== null) return false;
	if (!read.ok) return true;
	const pair = bareLineShortcut(read.call);
	if (pair === null) return true;
	const existing = target === undefined ? undefined : holder.get(target);
	if (existing !== undefined && existing.kind === 'curve' && isConstruction(existing)) return true;
	// Décision de David (2026-10-18, option a) : le TYPE de A et B tranche. Deux
	// valeurs : le produit, comme avant ; un nom encore absent : la construction
	// attend (D9) et le type tranchera à l'arrivée (`#shortcutKinds`) ; un point
	// et une valeur : la construction refuse, avec la raison
	const kinds = pair.map((name) => holder.get(name)?.kind);
	if (kinds.every((kind) => kind === 'value')) return false;
	return kinds.every((kind) => kind === undefined || kind === 'point' || kind === 'value');
}

/** Créer — ou redéfinir — une construction nommée (L2, L8). Un refus ne crée rien. */
function storeConstruction(
	desk: FigureDesk,
	name: string,
	body: string,
	provenance: Provenance,
	read: ReadOutcome
): FigureAnswer {
	const { holder, memory } = desk;
	// Le nom d'abord : `m2 = milieu(A, B)` doit dire ce qui ne va pas dans `m2`
	const existing = holder.get(name);
	if (existing === undefined) {
		const rejection = validateName(name, holder.names);
		if (rejection !== null) return refusal(nameRejectionMessage(rejection, name));
	}
	if (!read.ok) return refusal(read.message);
	const typed = specOfCall(read.call, kindsOf(memory));
	if (!typed.ok) return refusal(typed.message);
	const kind = objectKindOf(typed.spec);
	if (existing !== undefined && existing.kind !== kind) return kindKept(name, existing.kind);
	// L8 : une construction circulaire est refusée
	const { names, scalars } = partsOf(typed.spec);
	const cited = new Set([
		...names,
		...scalars.flatMap((scalar) =>
			referencesOf(scalar, 'text', holder.functionNames).map((r) => r.name)
		)
	]);
	if (cited.has(name)) {
		return refusal(`« ${name} » ne peut pas se construire à partir de lui-même.`);
	}
	if (existing !== undefined) {
		const dependents = holder.removalOf(name);
		const loop = [...cited].find((c) => dependents.includes(c));
		if (loop !== undefined) {
			return refusal(`Construction circulaire : « ${loop} » dépend déjà de « ${name} ».`);
		}
	}
	const shape = parseDefinition(kind, body, provenance, holder.functionNames).error;
	if (shape !== undefined) return refusal(shape);
	// PR 3 (L5) : plusieurs points sans k, une infinité de points communs, un couple
	// pas encore coupé — rien n'est créé, la réponse dit quoi écrire (une ATTENTE,
	// elle, crée l'objet)
	const trial = constructionFromText(memory, body, provenance);
	if (
		!trial.ok &&
		(trial.reason === 'ambiguous' || trial.reason === 'infinite' || trial.reason === 'unsupported')
	) {
		return refusal(trial.message);
	}
	return stored(holder, existing, { kind, name, definition: body }, provenance);
}

// =============================================================================
// Répondre : une construction, un point, une courbe
// =============================================================================

/** Le nom tel qu'il s'écrit en LaTeX (`f⁻¹` → `f^{-1}`, comme partout dans l'outil). */
function latexName(name: string): string {
	const base = reciprocalOf(name);
	return base === null ? name : `${base}^{-1}`;
}

/** Un nombre de la figure, écrit comme l'outil écrit une ligne de calcul (exact d'abord). */
function shownNumber(
	desk: FigureDesk,
	node: MathNode
): { readonly text: string; readonly latex: string } {
	const line = desk.calculate(toCustom(node), 'text');
	if (line.ok) return { text: line.text, latex: line.latex ?? line.text };
	return { text: toCustom(node), latex: plainLatex(node) };
}

/** Une équation en texte : `y=2x+1`, les fractions entre parenthèses (`(1/2)x`). */
function equationText(node: MathNode): string {
	return toCustom(node).replace(/\{([^{}]*)\}/g, '($1)');
}

/**
 * Ce que répond une construction (L2) : ses coordonnées, son équation réduite,
 * sa longueur. `name` : l'objet nommé (`d : y=2x+1`), sinon la construction
 * tapée seule (`(AB) : y=2x+1`), que « Garder » peut nommer.
 */
function builtAnswer(
	desk: FigureDesk,
	name: string | null,
	outcome: BuiltOutcome,
	typed: { readonly definition: string; readonly provenance: Provenance } | null
): FigureAnswer {
	if (!outcome.ok) return refusal(outcome.message);
	const { built, call } = outcome;
	const label = name ?? call.text;
	const labelLatex = name === null ? constructionLatex(call) : latexName(name);
	const keep =
		typed === null
			? {}
			: {
					keep: {
						kind: built.shape === 'point' ? ('point' as const) : ('curve' as const),
						...typed
					}
				};
	if (built.shape === 'point') {
		// PR 3 : une coordonnée seulement approchée (conique, fonction sans racine
		// exacte, angle non remarquable) se dit « ≈ », 4 décimales — jamais en fraction
		const approximate = approximatePoint(built.at);
		if (approximate !== null) {
			const prefix = name === null ? '' : `${name} `;
			return {
				reads: 'answer',
				input: label,
				output: `${prefix}≈ (${approximate.text})`,
				latex: `${name === null ? '' : latexName(name)}\\approx\\left(${approximate.latex}\\right)`,
				...keep
			};
		}
		const [x, y] = [built.at.x, built.at.y].map((v) => shownNumber(desk, nodeOf(v)));
		return {
			reads: 'answer',
			input: label,
			output: `${name ?? ''}(${x.text} ; ${y.text})`,
			latex: `${name === null ? '' : latexName(name)}\\left(${x.latex};${y.latex}\\right)`,
			...keep
		};
	}
	if (built.shape === 'segment') {
		const length = shownNumber(desk, nodeOf(segmentLength(built.from, built.to)));
		return {
			reads: 'answer',
			input: label,
			output: `${label} : segment de longueur ${length.text}`,
			latex: `${labelLatex} : \\text{segment de longueur } ${length.latex}`,
			...keep
		};
	}
	const equation =
		built.shape === 'circle'
			? circleEquation(built.center, built.radius)
			: lineEquation(built.from, built.to);
	const ray = built.shape === 'ray';
	return {
		reads: 'answer',
		input: label,
		output: `${label} : ${ray ? 'demi-droite portée par ' : ''}${equationText(equation)}`,
		latex: `${labelLatex} : ${ray ? '\\text{demi-droite portée par } ' : ''}${plainLatex(equation)}`,
		...keep
	};
}

/** `A(1 ; 2)` tapé seul : la phrase qui dit comment définir un point, ou `null`. */
export function pointNotationRefusal(holder: FigureHolder, input: string): string | null {
	// `A\left(1;2\right)` : la même écriture, tapée dans le champ de maths (V183)
	const match = POINT_CALL.exec(input.replace(/\\(?:left|right)(?=[()])/g, ''));
	if (match === null) return null;
	const called = holder.get(match[1]);
	if (called?.kind === 'function' || called?.kind === 'sequence') return null;
	const coordinates = match[2]
		.split(';')
		.map((part) => part.trim())
		.join(' ; ');
	const sentence = `Pour définir un point, écris ${match[1]} = (${coordinates}).`;
	// `C(10 ; 3)` : peut-être une combinaison (V185, David, 2026-12-04)
	const choose = /^\s*(\d+)\s*;\s*(\d+)\s*$/.exec(match[2]);
	// `C(3 ; 10)` : « 10 parmi 3 » vaudrait 0, rien à proposer
	if (match[1] !== 'C' || choose === null || Number(choose[2]) > Number(choose[1])) return sentence;
	return `${sentence.slice(0, -1)} ; pour une combinaison, écris ${choose[2]} parmi ${choose[1]}.`;
}

/**
 * Une ligne qui nomme un point ou une courbe : `A` répond `A(1 ; 2)` (P4), `d`
 * répond son équation ; un calcul qui en cite un est refusé (P9). `null` sinon.
 */
export function figureAnswer(desk: FigureDesk, input: string): FigureAnswer | null {
	const { holder, memory } = desk;
	const object = holder.get(input.trim());
	if (object !== undefined && (object.kind === 'point' || object.kind === 'curve')) {
		if (object.status !== 'ok') {
			return refusal(object.message ?? `« ${object.name} » n’a pas encore de définition.`);
		}
		if (isConstruction(object)) {
			return builtAnswer(desk, object.name, constructionOf(memory, object.name), null);
		}
		return object.kind === 'point' ? pointAnswer(desk, object) : curveAnswer(holder, object);
	}
	const ast = astOf(input, 'text', holder.functionNames);
	if (ast === null) return null;
	const cited = figureCitedMessage(holder.objects, variablesOf(ast, holder.functionNames));
	return cited === null ? null : refusal(cited);
}

/** `A(1 ; 2)` : chaque coordonnée calculée comme une ligne de calcul, exacte d'abord (P3). */
function pointAnswer(desk: FigureDesk, point: AtelierObject): FigureAnswer {
	const shown = (pointCoordinatesOf(point.definition) ?? []).map((coordinate) =>
		desk.calculate(coordinate, 'text')
	);
	const [x, y] = shown;
	if (x?.ok !== true || y?.ok !== true) {
		const failed = shown.find((line) => !line.ok && line.message !== null);
		return refusal(
			failed !== undefined && !failed.ok && failed.message !== null
				? failed.message
				: `Les coordonnées de « ${point.name} » ne se calculent pas.`
		);
	}
	return {
		reads: 'answer',
		input: point.name,
		output: `${point.name}(${x.text} ; ${y.text})`,
		...(x.latex !== undefined &&
			y.latex !== undefined && {
				latex: `${latexName(point.name)}\\left(${x.latex};${y.latex}\\right)`
			})
	};
}

/** `d : y = 3x − 2` : l'équation telle qu'écrite (C7), jamais réécrite. */
function curveAnswer(holder: FigureHolder, curve: AtelierObject): FigureAnswer {
	const ast = astOf(curve.definition, curve.provenance, holder.functionNames);
	return {
		reads: 'answer',
		input: curve.name,
		output: `${curve.name} : ${curve.definition}`,
		...(ast !== null && { latex: `${latexName(curve.name)} : ${toLatex(ast)}` })
	};
}

// =============================================================================
// Mesurer
// =============================================================================

/**
 * Lot 2, L4 : une mesure dans un calcul (`AM`, `aire(A, B, C)`, `2AE + 1`) est
 * remplacée par sa valeur exacte ; l'outil calcule ensuite la ligne rendue.
 * Le refus d'une mesure qui ne se calcule pas (point absent, polygone croisé…).
 */
export function measuredLine(
	memory: ObjectMemory,
	input: string,
	provenance: Provenance
): MeasuredLine {
	const measured = measuredText(memory, input, provenance);
	if (!measured.ok) return { ok: false, message: measured.message };
	return measured;
}

/**
 * L'argument d'une commande, chaque mesure remplacée par sa valeur (Q-C7-1 (a)) :
 * `.résoudre AC x = 10` se résout comme `.résoudre (5) x = 10`. Un angle
 * seulement approché y est refusé : une commande calcule en valeurs exactes.
 */
export function measuredArgument(memory: ObjectMemory, argument: string): MeasuredLine {
	// `(AB)` seule est la droite, comme sur une ligne : une commande ne calcule pas avec
	// une courbe. Prise dans un calcul (`(AB) + 1`), la paire reste la longueur
	const read = readConstruction(argument, 'text');
	const pair = read !== null && read.ok ? bareLineShortcut(read.call) : null;
	if (pair !== null && pair.every((name) => memory.get(name)?.kind === 'point')) {
		return { ok: false, message: CURVE_IN_CALCULATION };
	}
	const measured = measuredText(memory, argument, 'text', { bare: true });
	if (!measured.ok) return { ok: false, message: measured.message };
	if (measured.approximate) return { ok: false, message: APPROXIMATE_IN_COMMAND };
	return measured;
}
