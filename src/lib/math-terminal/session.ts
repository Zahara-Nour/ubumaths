/**
 * La session de `pnpm math` (registre-reference, étape B ; ADR 0048, troisième
 * étage) : un outil sans écran, avec SA mémoire des objets et le registre.
 *
 * Une ligne tapée → un texte. Une ligne qui n'est pas une commande passe par
 * LA conduite de l'Atelier (`runInput`, `atelier/calcul.ts`, étape D, PR D1) :
 * mêmes contrôles, même rangement, même réponse, sans écran. Les commandes
 * passent par la porte du registre (`executeTyped`, ADR 0046).
 *
 * Chaque calcul reçoit le contexte de calcul de la mémoire (étape C, PR C1) :
 * le registre ne retient rien, aucun nom ne vit à côté de la mémoire (V166).
 *
 * La conduite lit et range les définitions elle-même (la lecture du registre,
 * le geste commun de la mémoire) ; ce fichier écrit seulement la réponse. Les
 * commandes de l'ancien sac du registre (retiré en C9b) répondent ici ce qu'on
 * tape à la place (`SACK_*`).
 */

import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { ObjectMemory } from '#lib/object-memory/object-memory.ts';
import { consoleContextOf } from '#lib/atelier/engine.ts';
import { plain, resolveCommand } from '#lib/atelier/commands.ts';
import { runInput, type CalcResult, type LineSession } from '#lib/atelier/calcul.ts';
import type { CalcHolder } from '#lib/atelier/calc-holder.ts';
import { DEFAULT_DOMAIN_MODE } from '#lib/atelier/domain-mode.ts';
import { studentDefinitionOf, typedLetterOf } from '#lib/atelier/letter.ts';
import type { AtelierObject } from '#lib/atelier/types.ts';
import { figureSeparatorOf } from '#lib/atelier/card-state.ts';
import { intervalLabelOf } from '#lib/atelier/interval.ts';

// =============================================================================
// Types
// =============================================================================

export interface TerminalSession {
	readonly memory: ObjectMemory;
	readonly engine: WebReplEngine;
	/** La session de la conduite commune : la mémoire, tenue sans écran. */
	readonly calc: LineSession;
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

const UNREADABLE = 'Cette ligne ne se lit pas.';

const DEFINE_INSTEAD =
	'Dans pnpm math, un objet se définit en l’écrivant : f(x) = 2x+3, u(n) = 2n+1, a = 2.';
const REMOVE_INSTEAD = 'Dans pnpm math, un objet se supprime par son nom : .supprimer f';
const LIST_INSTEAD = 'Dans pnpm math, la liste des objets : .objets';

/**
 * Les commandes de l'ancien sac du registre (retirées en C9b), avec leurs
 * raccourcis, et ce qu'on tape à la place (Q-B5).
 */
const SACK_COMMANDS: ReadonlyMap<string, string> = new Map([
	...['def', 'fn', "def'", "fn'", 'let', 'inv', 'inverse'].map((c) => [c, DEFINE_INSTEAD] as const),
	...['undef', 'delfn', 'rmfn', 'unset', 'del', 'delete', 'clear', 'clr'].map(
		(c) => [c, REMOVE_INSTEAD] as const
	),
	...['fns', 'functions', 'funcs', 'vars', 'v', 'variables'].map((c) => [c, LIST_INSTEAD] as const)
]);

/** Ce que l'aide du registre ne dit pas : les mots de la session, et ceux qu'elle refuse. */
const SESSION_HELP = [
	'Dans pnpm math :',
	'  f(x) = 2x+3, u(n) = 2n+1, a = 2 — définir ou redéfinir un objet',
	'  .objets — la liste des objets, avec leur état',
	'  .supprimer f — supprimer f et ce qui en dépend',
	'  .renommer f g — renommer f en g',
	'  .quit — finir'
].join('\n');

// =============================================================================
// Functions
// =============================================================================

export function createSession(): TerminalSession {
	const memory = new ObjectMemory();
	const engine = new WebReplEngine();
	return { memory, engine, calc: { atelier: holderOf(memory), engine } };
}

/**
 * Ce que la conduite demande à l'outil (`CalcHolder`), sur la mémoire nue :
 * ranger, c'est la mémoire qui range ; ni tracé, ni carte dérivée (pas d'écran) ;
 * le réglage du domaine est celui de l'Atelier par défaut.
 */
function holderOf(memory: ObjectMemory): CalcHolder {
	return {
		memory,
		domainMode: DEFAULT_DOMAIN_MODE,
		get names() {
			return memory.names;
		},
		get functionNames() {
			return memory.functionNames;
		},
		get objects() {
			return memory.objects;
		},
		get: (name) => memory.get(name),
		create: (input, provenance) => memory.create(input, provenance),
		update: (name, definition, provenance, letter, interval) =>
			memory.update(name, definition, provenance, letter, interval),
		setSequence: (name, patch) => memory.setSequence(name, patch),
		firstTermRefusal: (term) => memory.firstTermRefusal(term),
		removalOf: (name) => memory.removalOf(name),
		rememberLaw: (variable, head) => memory.rememberLaw(variable, head),
		lawOf: (variable) => memory.lawOf(variable),
		approximateNames: () => memory.approximateNames(),
		angleQuantities: () => memory.angleQuantities()
	};
}

/** Traiter une ligne tapée dans `pnpm math`. */
export function runLine(session: TerminalSession, typed: string): LineOutcome {
	const line = typed.trim();
	if (line === '') return { text: '' };
	if (line.startsWith('.')) return runCommand(session, line);
	return { text: written(session.memory, runInput(session.calc, line)) };
}

/** Ce que le terminal écrit d'une réponse de la conduite : le texte de l'Atelier, sans écran. */
function written(memory: ObjectMemory, result: CalcResult): string {
	switch (result.kind) {
		case 'vide':
			return '';
		case 'definition':
			return withNote(describe(memory, memory.get(result.name) ?? result.object), result.note);
		case 'refus':
			return withNote(result.message, result.note);
		case 'calcul':
		case 'commande':
			return withNote(result.output, result.note);
	}
}

/** Le texte, suivi de sa note sur une ligne à elle. */
function withNote(text: string, note: string | undefined): string {
	return note === undefined ? text : `${text}\n${note}`;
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
 * seul ce que la mémoire porte existe — le mode exact / décimal et la dernière
 * réponse compris (PR C9a) : le registre les rend, la mémoire les range.
 */
function calculate(session: TerminalSession, line: string): string {
	// Un objet en attente ou en erreur cité : le registre le lit dans le contexte, et
	// répond avec la lettre attendue ou refuse comme l'Atelier (PR C3, C4)
	const result = session.engine.executeTyped(line, consoleContextOf(session.memory));
	// Une loi : la session la retient à côté de ses objets, `P(X ⩽ 3)` la relira (PR C8b)
	if (result.law !== undefined) session.memory.rememberLaw(result.law.variable, result.law.head);
	if (result.mode !== undefined) session.memory.setCalcMode(result.mode);
	if (result.lastAnswer !== undefined) session.memory.setLastAnswer(result.lastAnswer);
	// Un refus peut ne porter son message que dans `error` (`.résoudre 2+2`)
	const text = result.output || result.error?.message || (result.success ? '' : UNREADABLE);
	// Une formule remplacée dans une commande s'écrit en langue interne, où le quotient
	// en ligne est `:/` : le terminal montre `1/x`, comme l'Atelier (`render.ts`)
	return text.replace(/:\//g, '/');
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

/**
 * Un objet sur une ligne, comme sa carte l'écrit : `f(t) = t^2 sur [0 ; 5]`,
 * `u(n+1) = 2u(n) avec u(0) = 3`, `d : y = 3x - 2` — suivi de son état s'il n'est
 * pas prêt.
 */
function describe(memory: ObjectMemory, object: AtelierObject): string {
	const line = `${headOf(memory, object)} ${studentDefinitionOf(memory, object)}${tailOf(object)}`;
	return object.status === 'ok' || object.message === undefined
		? line
		: `${line} — ${object.message}`;
}

/** Le nom et le signe : `f(x) =`, `u(n+1) =`, `d :`, `A =`. */
function headOf(memory: ObjectMemory, object: AtelierObject): string {
	switch (object.kind) {
		case 'function':
			return `${object.name}(${typedLetterOf(memory, object)}) =`;
		case 'sequence': {
			const letter = typedLetterOf(memory, object);
			const rank = object.mode === 'recurrence' ? `${letter}+1` : letter;
			return `${object.name}(${rank}) =`;
		}
		case 'point':
		case 'curve':
			return `${object.name} ${figureSeparatorOf(object)}`;
		default:
			return `${object.name} =`;
	}
}

/** Ce que la carte écrit après la formule : l'ensemble « sur », le premier terme. */
function tailOf(object: AtelierObject): string {
	if (object.kind === 'function') {
		const interval = intervalLabelOf(object);
		return interval === null ? '' : ` sur ${interval}`;
	}
	if (object.kind === 'sequence' && object.mode === 'recurrence' && object.firstTerm !== '') {
		return ` avec ${object.name}(${object.firstIndex}) = ${object.firstTerm}`;
	}
	return '';
}
