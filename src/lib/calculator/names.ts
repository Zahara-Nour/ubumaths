/**
 * Les noms de la calculatrice (K7 du chantier calculatrice, décisions 13 révisée
 * et 32 ; phase 0 de K7 validée par David le 2026-12-03).
 *
 * La calculatrice a SA mémoire des objets (ADR 0048) : la classe commune
 * `ObjectMemory`, rangée par la conduite de l'Atelier (`calculs.ts`, depuis B1),
 * comme `pnpm math`. Elle n'y range que des valeurs et des fonctions : les
 * suites viennent avec K10, le reste (listes, ensembles après « sur »,
 * morceaux, points, grandeurs) n'est pas dans la calculatrice. Ce module dit ce
 * qu'elle refuse avant la conduite (`keepRefusal`), quand elle demande
 * (`confirmOf`) et ce qu'elle défait après (`undoUnready`).
 *
 * Deux règles propres à la calculatrice :
 * - décision 32 : `f(x) = …` sur une f qui existe demande avant de remplacer ;
 * - Q-K7-4 : un nom qui en cite un inconnu (`b = c + 1`) est refusé, rien
 *   n'est gardé (l'Atelier le garderait « en attente »).
 *
 * La mémoire se garde dans le navigateur (Q-K7-3) en lignes de texte, relues
 * par le même geste : une ligne forgée ou refusée tombe.
 *
 * @module calculator/names
 */

import { ObjectMemory } from '#lib/object-memory/object-memory.ts';
import {
	planDefinition,
	storeDefinition,
	type DefinitionPlan
} from '#lib/object-memory/definition.ts';
import { readDefinitionLine, type DefinitionLine } from '#lib/mathAST/cli/core/definition-line.ts';
import { SecurityError } from '#lib/mathAST/parser/security.ts';
import { calculationContextOf } from '#lib/atelier/engine.ts';
import { fieldLatexOf } from '#lib/atelier/mathfield.ts';
import { studentDefinitionOf, typedLetterOf } from '#lib/atelier/letter.ts';
import { readingMode } from '#lib/atelier/parse.ts';
import { piecesOf } from '#lib/atelier/piecewise.ts';
import { looksLikePoint } from '#lib/atelier/geometry.ts';
import { readNaturalQuantities } from '#lib/atelier/natural-quantities.ts';
import type { AtelierObject } from '#lib/atelier/types.ts';
import type { Preset } from './presets';

// Types

/** La mémoire des noms d'une calculatrice (un préréglage, ou une question). */
export type NameMemory = ObjectMemory;

/** Ce que fait une ligne qui définit. */
export type Definition =
	| { readonly kind: 'stored'; readonly replaced: boolean }
	/** Décision 32 : f existe déjà, l'élève choisit (`current` : f telle qu'elle est, en LaTeX) */
	| { readonly kind: 'confirm'; readonly name: string; readonly current: string }
	| { readonly kind: 'refusal'; readonly message: string };

/** Un nom de la bande « Mémoire » (Q-K7-2). */
export interface NameChip {
	readonly name: string;
	/** `a = 5`, `f\left(t\right) = t^2 + a` */
	readonly latex: string;
	/** Ce que le toucher insère dans la saisie */
	readonly insert: string;
}

// Constantes

/** Assez pour un exercice, borné pour le navigateur (relu à chaque ouverture). */
export const MAX_NAMES = 30;
/** Une ligne gardée plus longue : forgée, on ne la relit pas. */
export const MAX_NAME_LINE_LENGTH = 500;

/** `u_0 = 3`, `v_1 = 5` : un terme de suite, comme on l'écrit au lycée (pas une valeur `u_0`). */
const SEQUENCE_TERM = /^[uvw]_\d+$/;

/** Les points (et ce qui en construit ou en mesure) : pas dans la calculatrice. */
export const POINTS_REFUSAL = 'Les points ne sont pas dans cette calculatrice.';

const KINDS_KEPT: ReadonlySet<AtelierObject['kind']> = new Set(['value', 'function']);

// Fonctions

export function createNameMemory(): NameMemory {
	return new ObjectMemory();
}

/** Le refus des suites : K10 au lycée, jamais au collège (décision 11). */
export function sequencesRefusal(preset: Preset): string {
	return preset === 'college'
		? 'Les suites ne sont pas dans la calculatrice du collège.'
		: 'Les suites ne sont pas encore dans cette calculatrice.';
}

/** Ce que la calculatrice ne range pas, ou `null`. */
function shapeRefusal(line: DefinitionLine, preset: Preset): string | null {
	const { parameter } = line;
	const body = line.body.trim();
	if (parameter === 'n' || line.recurrence !== undefined || SEQUENCE_TERM.test(line.name)) {
		return sequencesRefusal(preset);
	}
	if (line.set !== undefined) return 'Un ensemble après « sur » n’est pas dans cette calculatrice.';
	if (piecesOf(body, readingMode('text')) !== null) {
		return 'Les fonctions par morceaux ne sont pas dans cette calculatrice.';
	}
	// Un point d'abord : `A = (0;0)` a un point-virgule, ce n'est pas une liste
	if (parameter === undefined && looksLikePoint(body)) return POINTS_REFUSAL;
	if (parameter === undefined && body.includes(';')) {
		return 'Les listes ne sont pas dans cette calculatrice.';
	}
	return null;
}

/** `d = 5 km` : une grandeur, que l'Atelier lirait ; pas dans les noms de la calculatrice. */
function isQuantity(memory: NameMemory, line: DefinitionLine): boolean {
	const body = line.body.trim();
	return line.parameter === undefined && readNaturalQuantities(body, memory.names).text !== body;
}

/** « « c » n'a pas de valeur : définis d'abord c. » — ce qu'attend un objet pas prêt. */
function notReadyMessage(object: AtelierObject): string {
	const missing = [...new Set((object.missing ?? []).map((reference) => reference.name))];
	if (missing.length === 1) {
		return `« ${missing[0]} » n’a pas de valeur : définis d’abord ${missing[0]}.`;
	}
	if (missing.length > 1) {
		return `${missing.map((name) => `« ${name} »`).join(', ')} n’ont pas de valeur : définis-les d’abord.`;
	}
	return object.message ?? 'Cette définition ne se lit pas.';
}

/** Le nom et sa définition, en LaTeX : `a = 5`, `f\left(t\right) = t^2`. */
function chipLatex(memory: NameMemory, object: AtelierObject): string {
	if (object.kind !== 'function') {
		return `${object.name} = ${fieldLatexOf(object, memory.functionNames)}`;
	}
	const letter = typedLetterOf(memory, object);
	return `${object.name}\\left(${letter}\\right) = ${fieldLatexOf(object, memory.functionNames, letter)}`;
}

/**
 * Ce que la calculatrice ne garde pas, avant la conduite (genres, grandeurs,
 * 30 noms), ou `null` : la ligne peut passer.
 */
export function keepRefusal(
	memory: NameMemory,
	line: DefinitionLine,
	preset: Preset
): string | null {
	const refused = shapeRefusal(line, preset);
	if (refused !== null) return refused;
	if (isQuantity(memory, line)) return 'Les grandeurs ne se gardent pas dans cette calculatrice.';
	if (memory.get(line.name) === undefined && memory.objects.length >= MAX_NAMES) {
		return `${MAX_NAMES} noms au plus : efface-en un dans la mémoire.`;
	}
	return null;
}

/**
 * Décision 32 : une fonction n'est jamais remplacée en silence. Ce que l'écran
 * demande, d'après l'aperçu de la conduite (`plan`), ou `null`. `replace` :
 * l'élève a choisi « Remplacer f » ; une valeur se remplace sans demander.
 */
export function confirmOf(
	memory: NameMemory,
	plan: DefinitionPlan,
	replace: boolean
): Extract<Definition, { kind: 'confirm' }> | null {
	const before = plan.existing;
	if (
		before?.kind === 'function' &&
		!replace &&
		(before.definition !== plan.definition || (before.letter ?? 'x') !== (plan.letter ?? 'x'))
	) {
		return { kind: 'confirm', name: plan.name, current: chipLatex(memory, before) };
	}
	return null;
}

/**
 * Q-K7-4, après que la conduite a rangé `name` : pas prêt (un nom inconnu
 * cité) → rien n'est gardé, l'objet d'avant (`before`) revient ; rend le
 * refus. Prêt : `null`.
 */
export function undoUnready(
	memory: NameMemory,
	name: string,
	before: AtelierObject | undefined
): string | null {
	const object = memory.get(name);
	if (object === undefined || object.status === 'ok') return null;
	const message = notReadyMessage(object);
	if (before === undefined) {
		memory.remove(name);
	} else {
		memory.update(
			before.name,
			before.definition,
			before.provenance,
			before.kind === 'function' ? before.letter : undefined,
			before.kind === 'function' ? (before.interval ?? null) : undefined
		);
	}
	return message;
}

/** Les noms prêts, dans l'ordre où ils ont été créés. */
function keptObjects(memory: NameMemory): AtelierObject[] {
	return memory.objects.filter((object) => KINDS_KEPT.has(object.kind) && object.status === 'ok');
}

/** La bande « Mémoire » (Q-K7-2). */
export function nameChipsOf(memory: NameMemory): NameChip[] {
	return keptObjects(memory).map((object) => ({
		name: object.name,
		latex: chipLatex(memory, object),
		insert:
			object.kind === 'function' ? `${object.name}\\left(\\placeholder{}\\right)` : object.name
	}));
}

/**
 * ✕ : effacer un nom, et ce qui le cite (sinon ils resteraient en attente).
 * Rend les noms effacés, celui-ci en premier.
 */
export function removeName(memory: NameMemory, name: string): string[] {
	const removed = memory.removeWithDependents(name);
	return removed.ok ? [...removed.removed] : [];
}

/** Les noms en lignes de texte, à garder dans le navigateur (Q-K7-3). */
export function savedNamesOf(memory: NameMemory): string[] {
	const lines = keptObjects(memory).map((object) => {
		const head =
			object.kind === 'function' ? `${object.name}(${typedLetterOf(memory, object)})` : object.name;
		return `${head} = ${studentDefinitionOf(memory, object)}`;
	});
	// Une ligne trop longue n'est pas gardée : relue, elle ferait tomber toute la
	// mémoire (borne de Zod, revue de K7) ; ce qui la cite tombera à la relecture
	return lines.filter((line) => line.length <= MAX_NAME_LINE_LENGTH);
}

/** Une ligne gardée, relue par le geste d'une ligne tapée ; refusée, elle tombe. */
function restoreLine(memory: NameMemory, line: string): void {
	const reading = readDefinitionLine(line, calculationContextOf(memory));
	if (reading?.reads !== 'definition') return;
	if (shapeRefusal(reading.line, 'lycee') !== null || isQuantity(memory, reading.line)) return;
	const planned = planDefinition(
		memory,
		{ ...reading.line, body: reading.line.body.trim() },
		'text'
	);
	if (planned.ok) storeDefinition(memory, planned.plan);
}

/**
 * Relire les lignes gardées, par le même geste qu'une ligne tapée. ⚠️ Ce qui
 * revient du navigateur est NON FIABLE : une ligne trop longue, qui ne se lit
 * pas ou que le geste refuse tombe. L'ordre gardé est celui de création : un nom
 * redéfini d'après un plus récent (`a = b + 1`) attend b le temps de la relecture,
 * puis ce qui reste pas prêt tombe.
 */
export function restoreNames(lines: readonly string[]): NameMemory {
	const memory = createNameMemory();
	for (const line of lines.slice(0, MAX_NAMES)) {
		if (line.length > MAX_NAME_LINE_LENGTH) continue;
		try {
			restoreLine(memory, line);
		} catch (cause) {
			// Une ligne forgée trop imbriquée : le parseur refuse en levant, elle tombe
			// (sinon la calculatrice ne s'ouvrirait plus jamais sur ce navigateur)
			if (!(cause instanceof SecurityError)) throw cause;
		}
	}
	// Ce qui n'est pas prêt tombe (un nom cité qui n'a jamais été gardé)
	for (;;) {
		const unready = memory.objects.find(
			(object) => !KINDS_KEPT.has(object.kind) || object.status !== 'ok'
		);
		if (unready === undefined) break;
		if (!memory.remove(unready.name).ok) break;
	}
	return memory;
}
