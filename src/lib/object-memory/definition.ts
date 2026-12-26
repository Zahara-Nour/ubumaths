/**
 * Ranger ce qu'une ligne définit (registre-reference, étape C, PR C2 ; ADR 0048).
 *
 * Deux temps, que l'outil peut séparer :
 * 1. `planDefinition` — ce que la ligne lue par le registre (`readDefinitionLine`)
 *    ferait à la mémoire : quel objet, de quel genre, et lequel il remplacerait ;
 *    ou pourquoi elle est refusée. Rien n'est écrit.
 * 2. `storeDefinition` — le geste : créer ou redéfinir.
 *
 * L'Atelier et `pnpm math` enchaînent les deux (un objet redéfini est toujours
 * remplacé, David, 2026-12-01) ; la calculatrice demandera entre les deux.
 * Sans écran : l'habillage (cartes, tracé d'office, notes) reste à l'outil.
 *
 * Genres rangés ici : valeur, fonction, suite explicite ou récurrente (PR C5,
 * premier terme compris), liste de nombres. « sur » se lit dans `atelier/interval.ts`,
 * les points et les courbes dans `figure-line.ts` (ce dossier).
 */

import { astOf, individualEntries, variablesOf, type Provenance } from '#lib/atelier/parse.ts';
import { INTERNAL_LETTER, internalDefinition, letterRejection } from '#lib/atelier/letter.ts';
import { listCitedMessage } from '#lib/atelier/list-cited.ts';
import { ONLY_FUNCTIONS, outsideIntervalRefusal } from '#lib/atelier/interval.ts';
import {
	derivativeOf,
	displayName,
	nameRejectionMessage,
	validateName
} from '#lib/atelier/names.ts';
import type { AtelierObject, ObjectKind, SequenceObject } from '#lib/atelier/types.ts';
import type { DefinitionLine, FirstTerm } from '#lib/mathAST/cli/core/definition-line.ts';
import { redefinitionNote, type WrittenFunction } from '#lib/mathAST/cli/core/redefinition-note.ts';
import { substitute } from '#lib/mathAST/eval/substitute.ts';
import { variable } from '#lib/mathAST/factory.ts';
import type { Created, CreateInput, Refused, Updated } from './object-memory.ts';

// =============================================================================
// Types
// =============================================================================

/** Ce qui range : la mémoire des objets, ou l'outil qui la tient (l'Atelier, pour son historique). */
export interface DefinitionHolder {
	readonly names: readonly string[];
	readonly functionNames: readonly string[];
	readonly objects: readonly AtelierObject[];
	get(name: string): AtelierObject | undefined;
	create(input: CreateInput, provenance?: Provenance): Created | Refused;
	update(
		name: string,
		definition: string,
		provenance?: Provenance,
		letter?: string,
		interval?: string | null
	): Updated | Refused;
	/** Régler le mode, le premier rang, le premier terme d'une suite. */
	setSequence(name: string, patch: SequenceSettings): { ok: true } | Refused;
	/** Pourquoi ce premier terme n'a pas de valeur (`z`, une grandeur), ou `null`. */
	firstTermRefusal(term: string): string | null;
}

/** Les réglages d'une suite qu'une ligne peut poser. */
type SequenceSettings = Partial<Pick<SequenceObject, 'mode' | 'firstIndex' | 'firstTerm'>>;

/** Ce que la ligne ferait à la mémoire, avant de le faire. */
export interface DefinitionPlan {
	readonly name: string;
	/** Le genre de l'objet après le geste. */
	readonly kind: ObjectKind;
	/** La formule à ranger : en x pour une fonction, quelle que soit la lettre tapée. */
	readonly definition: string;
	/** Pour une fonction : la lettre de l'élève (`f(t) = …`), tapée ou héritée. */
	readonly letter?: string;
	/** Pour une fonction : l'ensemble écrit après « sur », ou `null`. */
	readonly interval: string | null;
	readonly provenance: Provenance;
	/** L'objet de ce nom qui existe déjà : la ligne le REDÉFINIT. Absent : elle crée. */
	readonly existing?: AtelierObject;
	/** « f est remplacée (elle valait x^2)… », ou `null` : rien à dire. */
	readonly replacementNote: string | null;
	/**
	 * Pour une suite, ce que la ligne règle en plus de la formule : `u(n+1) = …`
	 * la dit récurrente (et pose son premier terme écrit après « avec ») ;
	 * `u(n) = …` tapée sur une récurrence la rend explicite (S3).
	 */
	readonly sequence?: SequenceSettings;
}

export type Planned = { readonly ok: true; readonly plan: DefinitionPlan } | Refused;

export interface Stored {
	readonly ok: true;
	readonly object: AtelierObject;
	/** L'objet vient d'être créé (sinon : redéfini). */
	readonly created: boolean;
	readonly note: string | null;
}

// =============================================================================
// Constantes
// =============================================================================

/** Ce qu'on dit d'un objet existant, pour refuser d'en changer le genre. */
const KIND_WORDS: Readonly<Record<ObjectKind, string>> = {
	value: 'un nombre : supprime-le',
	function: 'une fonction : supprime-la',
	sequence: 'une suite : supprime-la',
	list: 'une liste : supprime-la',
	point: 'un point : supprime-le',
	curve: 'une courbe : supprime-la'
};

/** Le genre d'un objet : « « d » est déjà une valeur. » */
export const KIND_NAMES: Readonly<Record<ObjectKind, string>> = {
	value: 'une valeur',
	function: 'une fonction',
	sequence: 'une suite',
	list: 'une liste',
	point: 'un point',
	curve: 'une courbe'
};

/** `f'(x) = …`, `f’ = …` : une dérivée au membre de gauche. */
const DERIVATIVE_DEFINITION = /^\s*([A-Za-z](?:_\d+)?['’]+)\s*(\(\s*[A-Za-z]\s*\))?\s*=(?!=)/;

// =============================================================================
// Fonctions
// =============================================================================

/**
 * `L = 1,5 ; 2 ; 3,5` : au moins deux nombres (ou fractions d'entiers), et
 * RIEN d'autre, séparés par « ; » (règle de #983 : la virgule entre deux
 * chiffres est décimale). Une seule valeur reste un nombre (`a = 1,5`), et un
 * membre de droite qui contient autre chose qu'un nombre n'est jamais une liste.
 */
function isNumberList(body: string): boolean {
	// Le découpage de la carte (`individualEntries`) : un « ; » final ne compte
	// pas, un trou (`1 ; ; 2`) ou un mot fait que ce n'est pas une liste
	const read = individualEntries(body, false);
	return 'entries' in read && read.entries.length >= 2;
}

/**
 * Le genre d'objet qu'annonce une définition.
 *
 * La FORME tranche quand elle le peut : `u(n) = …` est une suite, `f(x) = …`
 * une fonction. Sans paramètre, c'est le CONTENU qui décide — sans quoi
 * `g = f'` produisait une VALEUR nommée « f' », que l'atelier croyait saine et
 * à laquelle il proposait un curseur, comme à un nombre.
 */
export function definedKindOf(parameter: string | undefined, body: string): ObjectKind {
	if (parameter === 'n') return 'sequence';
	if (parameter !== undefined) return 'function';
	if (isNumberList(body)) return 'list';

	const ast = astOf(body);
	if (ast === null) return 'value';
	// `x_1` est un nom, pas la variable x (`variablesOf`)
	const variables = variablesOf(ast, undefined);
	if (variables.has('x')) return 'function';
	// `f'` n'a pas de variable libre, mais désigne bien une fonction : c'est le
	// nœud lui-même qui le dit (`derivativeOrder`).
	if (/[A-Za-z](?:_\d+)?['’]/.test(body)) return 'function';
	return 'value';
}

/**
 * §2 E1 : `f'(x) = 3x` ne définit rien — `f′` est la dérivée de `f`. Le refus,
 * ou `null` : la ligne n'a pas cette forme.
 *
 * Quand f est une fonction de l'atelier (`isFunction`), `f'(x) = 3x` est souvent
 * une équation : le refus dit aussi comment la résoudre (V218, David, 2026-12-06).
 */
export function derivativeDefinitionRefusal(
	line: string,
	isFunction: (name: string) => boolean = () => false
): string | null {
	const match = DERIVATIVE_DEFINITION.exec(line);
	if (match === null) return null;
	const typedName = match[1].replace(/’/g, "'");
	const base = derivativeOf(typedName)?.base ?? typedName;
	const refusal = `${displayName(typedName)} est la dérivée de ${base} : elle se calcule, elle ne se définit pas. Pour l'obtenir : .dériver ${base}`;
	const equation = match[2] !== undefined && isFunction(base);
	return equation
		? `${refusal}. Pour résoudre l'équation : .résoudre ${line.trim().replace(/’/g, "'")}`
		: refusal;
}

/**
 * La fonction (ou la suite explicite) d'avant, écrite dans SA lettre (`t^2`
 * pour f(t), rangée en x) : ce que dit la note de redéfinition (A-N1). `null`
 * quand le genre change, ou pour une récurrence — pas de note.
 */
function writtenBefore(
	holder: DefinitionHolder,
	existing: AtelierObject,
	wanted: ObjectKind
): WrittenFunction | null {
	if (existing.kind !== wanted || existing.status !== 'ok') return null;
	if (existing.kind === 'sequence') {
		if (existing.mode !== 'explicit') return null;
		const expression = astOf(existing.definition, existing.provenance, holder.functionNames);
		return expression === null ? null : { parameters: ['n'], expression };
	}
	if (existing.kind !== 'function') return null;
	const stored = astOf(existing.definition, existing.provenance, holder.functionNames);
	if (stored === null) return null;
	const letter = existing.letter ?? INTERNAL_LETTER;
	const expression =
		letter === INTERNAL_LETTER
			? stored
			: substitute(stored, { [INTERNAL_LETTER]: variable(letter) }, { maxIterations: 1 });
	return { parameters: [letter], expression };
}

/**
 * Premier temps : ce que la ligne ferait, sans rien écrire.
 *
 * L'ensemble écrit après « sur » (`f(x) = x^2 sur [0;+∞[`) vient avec la ligne
 * (`line.set`, lu par `readDefinitionLine`) ; une définition retapée sans « sur »
 * retire l'intervalle (I6).
 */
export function planDefinition(
	holder: DefinitionHolder,
	line: DefinitionLine,
	provenance: Provenance
): Planned {
	const { name, parameter, body } = line;
	const interval = line.set ?? null;
	const existing = holder.get(name);
	const wanted = definedKindOf(parameter, body);

	// Le type rangé ne change pas : `a = x^2 sur [0;1]` sur une valeur `a` perdait « sur » en silence
	if (
		interval !== null &&
		(wanted !== 'function' || (existing !== undefined && existing.kind !== 'function'))
	) {
		return { ok: false, message: ONLY_FUNCTIONS };
	}
	// I4 aussi dans une définition : `a = f(5)` avec f sur [0 ; 2]
	const outside = outsideIntervalRefusal((n) => holder.get(n), body);
	if (outside !== null) return { ok: false, message: outside };

	// Le premier terme écrit sur la ligne (`avec u(0) = 3`) est vérifié AVANT tout :
	// refusé, rien n'est créé
	const first = line.recurrence?.first;
	const firstRefused = first === undefined ? null : holder.firstTermRefusal(first.term);
	if (firstRefused !== null) return { ok: false, message: firstRefused };
	// `u(n+1) = …` dit « récurrente » ; `u(n) = …` dit « explicite » (S3) : le mode
	// d'une suite étant gardé à la modification, c'est la ligne qui le change — sinon
	// u(3) valait 5 au lieu de 7 (revue du lot 5a, B1)
	const sequence: SequenceSettings | undefined =
		line.recurrence !== undefined
			? {
					mode: 'recurrence',
					...(first !== undefined && { firstIndex: first.index, firstTerm: first.term })
				}
			: parameter === 'n' && existing?.kind === 'sequence' && existing.mode === 'recurrence'
				? { mode: 'explicit' }
				: undefined;

	// Le genre rangé ne change pas (règle de l'atelier) : une liste tapée sur le
	// nom d'un autre objet le laissait en erreur, sans un mot (revue)
	if (existing !== undefined && existing.kind !== 'list' && wanted === 'list') {
		return {
			ok: false,
			message: `« ${name} » est déjà ${KIND_WORDS[existing.kind]} ou choisis un autre nom pour créer une liste.`
		};
	}
	// V62 : même règle entre nombre, fonction et suite — `a = 3` puis
	// `a(x) = x^2` laissait une VALEUR de définition x², et `f(x) = a x`
	// échappait au refus de V58 (dérivée fausse). Sans parenthèses, `f = t + 1`
	// redéfinit la fonction dans SA lettre (#905) : seul l'écrit explicite compte.
	// V257 : une liste ne devient pas une fonction ni une suite (`w(x) = x`
	// gardait la liste w, de définition x) ; `w = 5` sur une liste reste à trancher
	if (
		existing !== undefined &&
		(existing.kind !== 'list' || parameter !== undefined) &&
		wanted !== existing.kind &&
		wanted !== 'list' &&
		!(parameter === undefined && (existing.kind === 'function' || existing.kind === 'sequence'))
	) {
		return {
			ok: false,
			message: `« ${name} » est déjà ${KIND_WORDS[existing.kind]} ou choisis un autre nom pour créer ${KIND_NAMES[wanted]}.`
		};
	}
	// `M = L`, `2L + 1` : une liste lue comme un nombre — la règle des cartes
	const read = astOf(body, 'text', holder.functionNames);
	const citedList =
		read === null
			? null
			: listCitedMessage(holder.objects, variablesOf(read, holder.functionNames));
	if (citedList !== null) return { ok: false, message: citedList };

	// `f(t) = t^2` : la carte garde t, la mémoire range en x (`letter.ts`). La
	// lettre est jugée AVANT le renommage : `f(a)` avec un objet `a`, ou x dans
	// une définition en t, changeraient le sens en silence.
	// Sans `(lettre)`, `f = …` redéfinit la fonction dans SA lettre : `f = t + 1`
	// après `f(t)` se range x + 1, et `f = x + 1` est refusé comme `f(t) = t + x`
	// (revue de #905 : x tapé était montré t, et t restait « en attente »).
	const inherited =
		parameter === undefined && existing?.kind === 'function' ? existing.letter : undefined;
	const explicit = parameter !== undefined && parameter !== 'n' ? parameter : undefined;
	const letter = explicit ?? inherited;
	let stored = body.trim();
	if (letter !== undefined && letter !== INTERNAL_LETTER) {
		const refused = letterRejection(
			letter,
			name,
			holder.names.filter((n) => n !== name)
		);
		if (refused !== null) return { ok: false, message: refused };
		const internal = internalDefinition(stored, letter, name, provenance, holder.functionNames);
		if (!internal.ok) return { ok: false, message: internal.message };
		stored = internal.definition;
	}

	if (existing === undefined) {
		const rejection = validateName(name, holder.names);
		if (rejection !== null) return { ok: false, message: nameRejectionMessage(rejection, name) };
		return {
			ok: true,
			plan: {
				name,
				kind: wanted,
				definition: stored,
				...(letter !== undefined && { letter }),
				interval,
				provenance,
				replacementNote: null,
				...(sequence !== undefined && { sequence })
			}
		};
	}

	// A-N1 : la formule d'avant, lue AVANT la mise à jour — la note du registre
	const before = writtenBefore(holder, existing, wanted);
	const typed = astOf(body.trim(), provenance, holder.functionNames);
	const replacementNote =
		before === null || typed === null
			? null
			: redefinitionNote(name, before, {
					parameters: [
						parameter ?? letter ?? (existing.kind === 'sequence' ? 'n' : INTERNAL_LETTER)
					],
					expression: typed
				});
	return {
		ok: true,
		plan: {
			name,
			kind: existing.kind,
			definition: stored,
			...(letter !== undefined && { letter }),
			interval,
			provenance,
			existing,
			replacementNote,
			...(sequence !== undefined && { sequence })
		}
	};
}

/** Second temps : créer l'objet, ou redéfinir celui qui existe. */
export function storeDefinition(holder: DefinitionHolder, plan: DefinitionPlan): Stored | Refused {
	const { name, existing, letter, interval, provenance } = plan;
	if (existing === undefined) {
		const created = holder.create(
			{
				kind: plan.kind,
				name,
				definition: plan.definition,
				...(letter && { letter }),
				...(interval !== null && { interval })
			},
			provenance
		);
		if (!created.ok) return created;
		const settled = settledSequence(holder, plan, created.object);
		return settled.ok ? { ok: true, object: settled.object, created: true, note: null } : settled;
	}
	// Seule une fonction a une lettre et un ensemble : `u(n) = …` ne les touche pas
	const updated = holder.update(
		name,
		plan.definition,
		provenance,
		existing.kind === 'function' ? letter : undefined,
		existing.kind === 'function' ? interval : undefined
	);
	if (!updated.ok) return updated;
	const settled = settledSequence(holder, plan, updated.object);
	return settled.ok
		? { ok: true, object: settled.object, created: false, note: plan.replacementNote }
		: settled;
}

/** Les réglages de suite de la ligne (mode, premier terme), posés sur l'objet rangé. */
function settledSequence(
	holder: DefinitionHolder,
	plan: DefinitionPlan,
	object: AtelierObject
): { readonly ok: true; readonly object: AtelierObject } | Refused {
	if (plan.sequence === undefined || object.kind !== 'sequence') return { ok: true, object };
	const set = holder.setSequence(plan.name, plan.sequence);
	return set.ok ? { ok: true, object: holder.get(plan.name) ?? object } : set;
}

/**
 * `u(0) = 3`, `u_1 = 5` tapé seul : poser le premier terme d'une récurrence qui
 * existe (`readDefinitionLine`, `first-term`). Toute expression qui a une
 * valeur (Q-C5-1) ; refusé, rien ne change.
 */
export function storeFirstTerm(
	holder: DefinitionHolder,
	name: string,
	first: FirstTerm
): { readonly ok: true; readonly object: AtelierObject } | Refused {
	const object = holder.get(name);
	if (object?.kind !== 'sequence')
		return { ok: false, message: `« ${name} » n'est pas une suite.` };
	const refused = holder.firstTermRefusal(first.term);
	if (refused !== null) return { ok: false, message: refused };
	const set = holder.setSequence(name, { firstIndex: first.index, firstTerm: first.term });
	return set.ok ? { ok: true, object: holder.get(name) ?? object } : set;
}
