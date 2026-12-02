/**
 * La session de `pnpm math` (registre-reference, étape B ; ADR 0048, troisième
 * étage) : un outil sans écran, avec SA mémoire des objets et le registre.
 *
 * Une ligne tapée → un texte. Une ligne qui définit est un geste de la mémoire ;
 * tout le reste passe par la porte du registre (`executeTyped`, ADR 0046).
 *
 * Chaque calcul reçoit le contexte de calcul de la mémoire (étape C, PR C1) :
 * le registre ne retient rien, aucun nom ne vit à côté de la mémoire (V166).
 *
 * Une ligne qui définit (PR C2) : lue par le registre (`readDefinitionLine`, la
 * même lecture que l'Atelier), rangée par le geste commun de la mémoire
 * (`object-memory/definition.ts`). Les lignes qui écriraient un sac sont
 * refusées ici (`SACK_*`).
 */

import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { withCallNotation } from '#lib/mathAST/cli/core/session-sequences.ts';
import { ObjectMemory } from '#lib/object-memory/object-memory.ts';
import { calculationContextOf } from '#lib/atelier/engine.ts';
import { plain, resolveCommand } from '#lib/atelier/commands.ts';
import { readingMode } from '#lib/atelier/parse.ts';
import { splitInterval } from '#lib/atelier/interval.ts';
import { piecesOf } from '#lib/atelier/piecewise.ts';
import { looksLikePoint } from '#lib/atelier/geometry.ts';
import { readNaturalQuantities } from '#lib/atelier/natural-quantities.ts';
import { studentDefinitionOf, typedLetterOf } from '#lib/atelier/letter.ts';
import type { AtelierObject } from '#lib/atelier/types.ts';
import { readDefinitionLine, type DefinitionLine } from '#lib/mathAST/cli/core/definition-line.ts';
import {
	derivativeDefinitionRefusal,
	planDefinition,
	storeDefinition
} from '#lib/object-memory/definition.ts';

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

// =============================================================================
// Constantes
// =============================================================================

const QUIT = new Set(['quit', 'exit', 'q', 'quitter']);

/** `u(n+1) = …` : une suite récurrente. */
const RECURRENCE = /^\s*[A-Za-z](?:_\d+)?\s*\(\s*n\s*\+\s*1\s*\)\s*=(?!=)/;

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
	const derivative = derivativeDefinitionRefusal(written);
	if (derivative !== null) return { text: derivative };

	// LA lecture du registre : la forme du membre de gauche décide, « == » demande
	const reading = readDefinitionLine(written, calculationContextOf(session.memory));
	if (reading?.reads === 'refusal') return { text: reading.message };
	if (reading?.reads === 'definition') return { text: defineStored(session, reading.line) };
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
 * Une ligne de calcul : le registre, par sa porte, avec le contexte de calcul de
 * la mémoire (ADR 0048 ; étape C, PR C1). Le registre ne retient rien : une
 * écriture que la session n'a pas reconnue et qu'il rangerait ne laisse rien —
 * seul ce que la mémoire porte existe. Le mode exact / décimal, lui, reste.
 */
function calculate(session: TerminalSession, line: string): string {
	// Un objet en attente ou en erreur n'est pas dans le contexte : le registre le
	// dirait « inconnu », ou le lirait comme une lettre (`.dériver g` → 0)
	const context = calculationContextOf(session.memory);
	// … sauf, sur une ligne de calcul, un objet en attente d'une VALEUR : le registre
	// répond avec la lettre attendue (`f(2)` → `2a`, PR C3). Les commandes : PR C4
	const answered = line.startsWith('.') ? undefined : context.pending?.awaited;
	const unready = unreadyCitedIn(session.memory, line, answered);
	if (unready !== null) return describe(session.memory, unready);
	const result = session.engine.executeTyped(line, context);
	// Un refus peut ne porter son message que dans `error` (`.résoudre 2+2`)
	return result.output || result.error?.message || (result.success ? '' : UNREADABLE);
}

/**
 * Le premier objet cité par la ligne qui n'est pas prêt, ou `null`. Lu sur le
 * texte, après le nom de la commande : le nom, seul entre deux caractères qui
 * ne sont pas des lettres (`2g(3)`, `g'(1)`, `a + 1` ; pas le s de `sin`).
 */
function unreadyCitedIn(
	memory: ObjectMemory,
	line: string,
	answered?: ReadonlyMap<string, unknown>
): AtelierObject | null {
	const text = line.replace(/^\.\S+/, '');
	for (const object of memory.objects) {
		if (object.status === 'ok') continue;
		const name = object.name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
		// Un objet auquel le registre répond (PR C3) : une fonction ou une suite l'est par
		// ses APPELS (`f(2)`, `f'(2)`) ou tapée seule ; `2f` la lirait comme une lettre
		const answers = answered?.has(object.name) === true;
		if (answers && (object.kind === 'value' || text.trim() === object.name)) continue;
		const after = answers ? `(?![A-Za-z_0-9'’]|\\s*(?:\\(|\\\\left))` : '(?![A-Za-z_0-9])';
		if (new RegExp(`(?<![A-Za-z_\\\\])${name}${after}`).test(text)) return object;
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

/**
 * Ranger ce que la ligne définit — les deux temps du geste commun, enchaînés :
 * un objet redéfini est toujours remplacé, et la note le dit. Rend ce que le
 * terminal écrit.
 */
function defineStored(session: TerminalSession, line: DefinitionLine): string {
	const { memory } = session;
	const { parameter } = line;
	const body = line.body.trim();
	const mode = readingMode('text');

	if (parameter === undefined && looksLikePoint(body)) return notYet('Les points');
	if (piecesOf(body, mode) !== null) return notYet('Les fonctions par morceaux');
	if (splitInterval(body, mode).written !== null) return notYet('Un ensemble après « sur »');
	if (parameter === undefined && body.includes(';')) return notYet('Les listes');
	// `d = 5 km` : l'Atelier y lit une grandeur, pas cinq fois k fois m
	if (parameter === undefined && readNaturalQuantities(body, memory.names).text !== body) {
		return notYet('Les grandeurs');
	}

	const planned = planDefinition(memory, { ...line, body }, 'text');
	if (!planned.ok) return planned.message;
	const stored = storeDefinition(memory, planned.plan);
	if (!stored.ok) return stored.message;
	const shown = describe(memory, stored.object);
	return stored.note === null ? shown : `${shown}\n${stored.note}`;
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
