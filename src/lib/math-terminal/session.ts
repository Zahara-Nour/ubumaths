/**
 * La session de `pnpm math` (registre-reference, étape B ; ADR 0048, troisième
 * étage) : un outil sans écran, avec SA mémoire des objets et le registre.
 *
 * Une ligne tapée → un texte. Une ligne qui définit est un geste de la mémoire ;
 * tout le reste passe par la porte du registre (`executeTyped`, ADR 0046).
 *
 * ⚠️ Transitoire, jusqu'à l'étape C (le contexte de calcul) :
 * - la recopie `syncEngine` avant chaque calcul, comme dans l'Atelier ;
 * - la lecture d'une définition (`define`), version courte de `defineObject`
 *   (`atelier/calcul.ts`), qui deviendra un geste de la mémoire ;
 * - les lignes qui écriraient le sac du registre sont refusées ici (`SACK_*`), et
 *   le sac est remis en l'état après chaque calcul (`calculate`), pour qu'aucun
 *   nom ne vive à côté de la mémoire (la valeur fantôme, V166).
 */

import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { withCallNotation } from '#lib/mathAST/cli/core/session-sequences.ts';
import { ObjectMemory } from '#lib/object-memory/object-memory.ts';
import { syncEngine } from '#lib/atelier/engine.ts';
import { plain, resolveCommand } from '#lib/atelier/commands.ts';
import { astOf, readingMode, variablesOf } from '#lib/atelier/parse.ts';
import { splitInterval } from '#lib/atelier/interval.ts';
import { piecesOf } from '#lib/atelier/piecewise.ts';
import { looksLikePoint } from '#lib/atelier/geometry.ts';
import { readNaturalQuantities } from '#lib/atelier/natural-quantities.ts';
import {
	INTERNAL_LETTER,
	internalDefinition,
	letterRejection,
	studentDefinitionOf,
	typedLetterOf
} from '#lib/atelier/letter.ts';
import { nameRejectionMessage, validateName } from '#lib/atelier/names.ts';
import type { AtelierObject, ObjectKind } from '#lib/atelier/types.ts';

// =============================================================================
// Types
// =============================================================================

export interface TerminalSession {
	readonly memory: ObjectMemory;
	readonly engine: WebReplEngine;
}

export interface LineOutcome {
	/** Ce que le terminal écrit ; vide : rien à écrire. */
	readonly text: string;
	/** La ligne demande la fin de la session. */
	readonly quit?: true;
}

/** Les genres que `pnpm math` lit à l'étape B (Q-B2). */
type TerminalKind = Extract<ObjectKind, 'value' | 'function' | 'sequence'>;

// =============================================================================
// Constantes
// =============================================================================

const QUIT = new Set(['quit', 'exit', 'q', 'quitter']);

/** `f(x) = …`, `u(n) = …`, `a = …` : la forme lue par l'Atelier (`calcul.ts`). */
const DEFINITION = /^\s*([A-Za-z](?:_\d+)?)\s*(?:\(\s*([A-Za-z])\s*\))?\s*=(?!=)\s*(.+)$/s;

/** `u(n+1) = …` : une suite récurrente. */
const RECURRENCE = /^\s*[A-Za-z](?:_\d+)?\s*\(\s*n\s*\+\s*1\s*\)\s*=(?!=)/;

/** `f(x, y) = …` : une fonction de plusieurs variables, que le registre rangerait dans son sac. */
const SEVERAL_VARIABLES = /^\s*[A-Za-z](?:_\d+)?\s*\([^()=]*,[^()=]*\)\s*=(?!=)/;

/** `f'(x) = …` : une dérivée ne se définit pas à la main. */
const DERIVATIVE_DEFINITION = /^\s*([A-Za-z](?:_\d+)?)['’]+\s*(?:\(\s*[A-Za-z]\s*\))?\s*=(?!=)/;

/** `d : y = 3x − 2` : une courbe (`a : b`, sans relation, reste la division). */
const CURVE_DEFINITION = /^\s*[A-Za-z](?:_\d+)?\s*:(?!=)\s*.*[=<>≤≥]/s;

/** Les commandes d'écriture, dont la sortie EST l'arbre ou le LaTeX : rien n'en est retiré. */
const WRITING_TOOLS: ReadonlySet<string> = new Set([
	'parse',
	'tree',
	'latex',
	'custom',
	'normal',
	'hash'
]);

/** Les lignes que les commandes de calcul ajoutent pour d'autres outils que le terminal. */
const OTHER_WRITINGS = /^(?:LaTeX|Custom|Hash):\s/;

/** `a := 2`, `b <- 5`, `f(x) := …` : les affectations que le registre range dans son sac. */
const SACK_ASSIGNMENT = /^\s*[A-Za-z_][A-Za-z0-9_]*\s*(?:\([^)]*\))?\s*(?::=|<-)/;

const UNREADABLE = 'Cette ligne ne se lit pas.';

const DEFINE_INSTEAD =
	'Dans pnpm math, un objet se définit en l’écrivant : f(x) = 2x+3, u(n) = 2n+1, a = 2.';
const REMOVE_INSTEAD = 'Dans pnpm math, un objet se supprime par son nom : .supprimer f';
const LIST_INSTEAD = 'Dans pnpm math, la liste des objets : .objets';

/** Les commandes du registre qui écrivent ou lisent son sac, et ce qu'on tape à la place (Q-B5). */
const SACK_COMMANDS: ReadonlyMap<string, string> = new Map([
	['def', DEFINE_INSTEAD],
	["def'", DEFINE_INSTEAD],
	['let', DEFINE_INSTEAD],
	['inv', DEFINE_INSTEAD],
	['undef', REMOVE_INSTEAD],
	['unset', REMOVE_INSTEAD],
	['clear', REMOVE_INSTEAD],
	['fns', LIST_INSTEAD],
	['vars', LIST_INSTEAD]
]);

/** Ce que l'aide du registre ne dit pas : les mots de la session, et ceux qu'elle refuse. */
const SESSION_HELP = [
	'Dans pnpm math :',
	'  f(x) = 2x+3, u(n) = 2n+1, a = 2 — définir ou redéfinir un objet',
	'  .objets — la liste des objets, avec leur état',
	'  .supprimer f — supprimer f et ce qui en dépend',
	'  .renommer f g — renommer f en g',
	'  .quit — finir',
	'Les commandes let, def, vars, fns, unset, undef, clear et inv listées plus bas n’y servent pas.'
].join('\n');

const KIND_NAMES: Readonly<Record<ObjectKind, string>> = {
	value: 'une valeur',
	function: 'une fonction',
	sequence: 'une suite',
	list: 'une liste',
	point: 'un point',
	curve: 'une courbe'
};

// =============================================================================
// Functions
// =============================================================================

export function createSession(): TerminalSession {
	return { memory: new ObjectMemory(), engine: new WebReplEngine() };
}

/** Traiter une ligne tapée dans `pnpm math`. */
export function runLine(session: TerminalSession, typed: string): LineOutcome {
	const line = typed.trim();
	if (line === '') return { text: '' };
	if (line.startsWith('.')) return runCommand(session, line);

	// `u_n = …`, `u_{n+1} = …` : l'écriture du cours, lue comme `u(n) = …`
	const written = withCallNotation(line);
	if (RECURRENCE.test(written)) return { text: notYet('Les suites récurrentes') };
	if (SACK_ASSIGNMENT.test(written)) return { text: DEFINE_INSTEAD };
	if (CURVE_DEFINITION.test(written)) return { text: notYet('Les courbes') };
	if (SEVERAL_VARIABLES.test(written)) {
		return { text: notYet('Les fonctions de plusieurs variables') };
	}
	const derivative = DERIVATIVE_DEFINITION.exec(written);
	if (derivative !== null) {
		return {
			text: `Une dérivée ne se définit pas, elle se calcule : .dériver ${derivative[1]}`
		};
	}

	const definition = DEFINITION.exec(written);
	if (definition !== null) {
		return { text: define(session, definition[1], definition[2], definition[3]) };
	}
	return { text: calculate(session, written) };
}

/** `.objets`, `.supprimer f`, `.renommer f g`, la fin, ou une commande du registre. */
function runCommand(session: TerminalSession, line: string): LineOutcome {
	const [head, ...rest] = line.slice(1).split(/\s+/);
	const word = plain(head).toLowerCase();
	const { memory } = session;

	if (QUIT.has(word)) return { text: '', quit: true };
	if (word === 'objets') {
		const lines = memory.objects.map((object) => describe(memory, object));
		return { text: lines.length === 0 ? 'Aucun objet.' : lines.join('\n') };
	}
	if (word === 'supprimer') {
		if (rest.length !== 1) return { text: 'Écris le nom de l’objet : .supprimer f' };
		const removed = memory.removeWithDependents(rest[0]);
		if (!removed.ok) return { text: removed.message };
		const [name, ...dependents] = removed.removed;
		return {
			text:
				dependents.length === 0
					? `« ${name} » supprimé.`
					: `« ${name} » supprimé, avec ce qui en dépendait : ${dependents.join(', ')}.`
		};
	}
	if (word === 'renommer') {
		if (rest.length !== 2) return { text: 'Écris l’ancien nom puis le nouveau : .renommer f g' };
		const renamed = memory.rename(rest[0], rest[1]);
		return {
			text: renamed.ok ? `« ${rest[0]} » s’appelle maintenant « ${rest[1]} ».` : renamed.message
		};
	}

	const resolved = resolveCommand(line);
	const command = engineCommandOf(session.engine, resolved);
	const refused = SACK_COMMANDS.get(command);
	if (refused !== undefined) return { text: refused };
	const answer = calculate(session, resolved);
	// `.h x+1` : le raccourci est celui de l'aide ET de l'empreinte, le registre choisit
	// l'empreinte — une réponse n'est jamais vidée de sa seule ligne
	const lighter = withoutOtherWritings(answer);
	const text = WRITING_TOOLS.has(command) || lighter === '' ? answer : lighter;
	return { text: command === 'help' && rest.length === 0 ? `${SESSION_HELP}\n\n${text}` : text };
}

/** Le nom, au registre, de la commande d'une ligne (`.define …` → `def`) ; le mot tapé sinon. */
function engineCommandOf(engine: WebReplEngine, line: string): string {
	const word = line.slice(1).split(/\s+/)[0].toLowerCase();
	const known = engine.getCommands().find((c) => c.name === word || c.aliases.includes(word));
	return known?.name ?? word;
}

/**
 * Une ligne de calcul : le registre, par sa porte, après la recopie des objets
 * prêts de la mémoire.
 *
 * ⚠️ Le sac du registre est remis tel qu'il était avant la ligne : une écriture
 * que la session n'a pas reconnue et que le registre rangerait (ou qui
 * RÉÉCRIRAIT un nom recopié, que `syncEngine` ne repousserait pas tant que la
 * mémoire ne change pas) ne laisse rien — seul ce que la mémoire porte existe.
 * Le mode exact / décimal, lui, reste.
 */
function calculate(session: TerminalSession, line: string): string {
	// Un objet en attente ou en erreur n'est pas recopié : le registre le dirait
	// « inconnu », ou le lirait comme une lettre (`.dériver g` → 0)
	const unready = unreadyCitedIn(session.memory, line);
	if (unready !== null) return describe(session.memory, unready);
	syncEngine(session.memory, session.engine);
	const state = session.engine.getState();
	const before = {
		bindings: new Map(state.bindings),
		functions: { ...state.functions },
		functionNames: new Set(state.functionNames),
		recurrences: new Map(state.recurrences)
	};
	const result = session.engine.executeTyped(line);

	state.bindings.clear();
	for (const [name, value] of before.bindings) state.bindings.set(name, value);
	for (const name of Object.keys(state.functions)) delete state.functions[name];
	Object.assign(state.functions, before.functions);
	state.functionNames.clear();
	for (const name of before.functionNames) state.functionNames.add(name);
	state.recurrences.clear();
	for (const [name, sequence] of before.recurrences) state.recurrences.set(name, sequence);

	// Un refus peut ne porter son message que dans `error` (`.résoudre 2+2`)
	return result.output || result.error?.message || (result.success ? '' : UNREADABLE);
}

/**
 * Le premier objet cité par la ligne qui n'est pas prêt, ou `null`. Lu sur le
 * texte, après le nom de la commande : le nom, seul entre deux caractères qui
 * ne sont pas des lettres (`2g(3)`, `g'(1)`, `a + 1` ; pas le s de `sin`).
 */
function unreadyCitedIn(memory: ObjectMemory, line: string): AtelierObject | null {
	const text = line.replace(/^\.\S+/, '');
	for (const object of memory.objects) {
		if (object.status === 'ok') continue;
		const name = object.name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
		if (new RegExp(`(?<![A-Za-z_\\\\])${name}(?![A-Za-z_0-9])`).test(text)) return object;
	}
	return null;
}

/** La réponse sans ses lignes « LaTeX: », « Custom: », « Hash: », ni les blancs qu'elles laissent. */
function withoutOtherWritings(text: string): string {
	return text
		.split('\n')
		.filter((line) => !OTHER_WRITINGS.test(line))
		.join('\n')
		.replace(/\n{3,}/g, '\n\n')
		.trimEnd();
}

function notYet(subject: string): string {
	return `${subject} : pas encore dans pnpm math.`;
}

/** Le genre que la ligne demande : la forme d'abord (`u(n)`, `f(x)`), le contenu sinon. */
function kindOf(parameter: string | undefined, body: string): TerminalKind {
	if (parameter === 'n') return 'sequence';
	if (parameter !== undefined) return 'function';
	const ast = astOf(body, 'text');
	if (ast !== null && variablesOf(ast, undefined).has(INTERNAL_LETTER)) return 'function';
	// `g = f'` désigne une fonction sans porter de variable
	if (/[A-Za-z](?:_\d+)?['’]/.test(body)) return 'function';
	return 'value';
}

/** Créer ou redéfinir l'objet que la ligne décrit ; rend ce que le terminal écrit. */
function define(
	session: TerminalSession,
	name: string,
	parameter: string | undefined,
	typedBody: string
): string {
	const { memory } = session;
	const body = typedBody.trim();
	const mode = readingMode('text');

	if (parameter === undefined && looksLikePoint(body)) return notYet('Les points');
	if (piecesOf(body, mode) !== null) return notYet('Les fonctions par morceaux');
	if (splitInterval(body, mode).written !== null) return notYet('Un ensemble après « sur »');
	if (parameter === undefined && body.includes(';')) return notYet('Les listes');
	// `d = 5 km` : l'Atelier y lit une grandeur (`defineObject`), pas cinq fois k fois m
	if (parameter === undefined && readNaturalQuantities(body, memory.names).text !== body) {
		return notYet('Les grandeurs');
	}

	const existing = memory.get(name);
	const wanted = kindOf(parameter, body);
	// Sans parenthèses, `f = t + 1` redéfinit la fonction dans SA lettre
	const keepsKind =
		parameter === undefined && (existing?.kind === 'function' || existing?.kind === 'sequence');
	if (existing !== undefined && existing.kind !== wanted && !keepsKind) {
		return `« ${name} » est déjà ${KIND_NAMES[existing.kind]}.`;
	}

	// `f(t) = t^2` : la mémoire range en x et garde la lettre
	const inherited =
		parameter === undefined && existing?.kind === 'function' ? existing.letter : undefined;
	const explicit = parameter !== undefined && parameter !== 'n' ? parameter : undefined;
	const letter = explicit ?? inherited;
	let stored = body;
	if (letter !== undefined && letter !== INTERNAL_LETTER) {
		const others = memory.names.filter((n) => n !== name);
		const refused = letterRejection(letter, name, others);
		if (refused !== null) return refused;
		const internal = internalDefinition(stored, letter, name, 'text', memory.functionNames);
		if (!internal.ok) return internal.message;
		stored = internal.definition;
	}

	if (existing === undefined) {
		const rejection = validateName(name, memory.names);
		if (rejection !== null) return nameRejectionMessage(rejection, name);
		const created = memory.create(
			{ kind: wanted, name, definition: stored, ...(letter && { letter }) },
			'text'
		);
		return created.ok ? describe(memory, created.object) : created.message;
	}
	const updated = memory.update(
		name,
		stored,
		'text',
		existing.kind === 'function' ? letter : undefined
	);
	return updated.ok ? describe(memory, updated.object) : updated.message;
}

/** Un objet sur une ligne : `f(t) = t^2`, suivi de son état s'il n'est pas prêt. */
function describe(memory: ObjectMemory, object: AtelierObject): string {
	const head =
		object.kind === 'function' || object.kind === 'sequence'
			? `${object.name}(${typedLetterOf(memory, object)})`
			: object.name;
	const line = `${head} = ${studentDefinitionOf(memory, object)}`;
	return object.status === 'ok' || object.message === undefined
		? line
		: `${line} — ${object.message}`;
}
