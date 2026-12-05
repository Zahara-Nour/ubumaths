/**
 * La session de `pnpm math` (registre-reference, étape B ; ADR 0048, troisième
 * étage) : un outil sans écran, avec SA mémoire des objets et le registre.
 *
 * Une ligne tapée → un texte. Toute ligne passe par LA conduite de l'Atelier
 * (`runInput`, `atelier/calcul.ts`, étape D, PR D1 pour les lignes, PR D2 pour
 * les commandes) : mêmes contrôles, même rangement, même réponse, sans écran.
 * Restent ici les mots de la session (`.objets`, `.supprimer`, `.renommer`,
 * `.quit`), que l'Atelier tient par ses boutons.
 *
 * Chaque calcul reçoit le contexte de calcul de la mémoire (étape C, PR C1) :
 * le registre ne retient rien, aucun nom ne vit à côté de la mémoire (V166).
 *
 * La conduite lit et range les définitions elle-même (la lecture du registre,
 * le geste commun de la mémoire) ; ce fichier écrit seulement la réponse. Les
 * commandes de l'ancien sac du registre (retiré en C9b) répondent ici ce qu'on
 * tape à la place (`SACK_COMMANDS`).
 */

import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { ObjectMemory } from '#lib/object-memory/object-memory.ts';
import { plain, resolveCommand } from '#lib/atelier/commands.ts';
import {
	catalogCommandOf,
	runInput,
	type CalcResult,
	type LineSession
} from '#lib/atelier/calcul.ts';
import type { CalcHolder } from '#lib/atelier/calc-holder.ts';
import { DEFAULT_DOMAIN_MODE } from '#lib/atelier/domain-mode.ts';
import { studentDefinitionOf, typedLetterOf } from '#lib/atelier/letter.ts';
import type { AtelierObject } from '#lib/atelier/types.ts';
import { figureSeparatorOf } from '#lib/atelier/card-state.ts';
import { intervalLabelOf } from '#lib/atelier/interval.ts';
import { unitsWritten } from '#lib/atelier/listing.ts';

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

const DEFINE_INSTEAD =
	'Dans pnpm math, un objet se définit en l’écrivant : f(x) = 2x+3, u(n) = 2n+1, a = 2.';
const REMOVE_INSTEAD = 'Dans pnpm math, un objet se supprime par son nom : .supprimer f';

/**
 * Les commandes de l'ancien sac du registre (retirées en C9b), avec leurs
 * raccourcis, et ce qu'on tape à la place (Q-B5). Les listes (`.valeurs`,
 * `.fonctions`) sont celles de l'Atelier, servies par la conduite (PR D2).
 */
const SACK_COMMANDS: ReadonlyMap<string, string> = new Map([
	...['def', 'fn', "def'", "fn'", 'let', 'inv', 'inverse'].map((c) => [c, DEFINE_INSTEAD] as const),
	...['undef', 'delfn', 'rmfn', 'unset', 'del', 'delete', 'clear', 'clr'].map(
		(c) => [c, REMOVE_INSTEAD] as const
	)
]);

/** Ce que l'aide de l'Atelier ne dit pas : les mots de la session (Q-D5). */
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

/** `.objets`, `.supprimer f`, `.renommer f g`, la fin, ou une commande de la conduite. */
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
	const refused = SACK_COMMANDS.get(word);
	if (refused !== undefined) return { text: refused };

	// Toute autre commande : LA conduite de l'Atelier, sans écran (étape D, PR D2) —
	// le même catalogue, les mêmes refus ; `.aide` est celle de l'Atelier (Q-D5)
	const result = runInput(session.calc, line);
	const answer = written(memory, result);
	const command = catalogCommandOf(session.engine, resolveCommand(line).slice(1).split(/\s+/)[0]);
	if (command?.name === 'help' && rest.length === 0)
		return { text: `${SESSION_HELP}\n\n${answer}` };
	// `.simplifier x+x` : l'Atelier montre la réponse, pas les écritures pour d'autres
	// outils ; une réponse n'est jamais vidée de sa seule ligne
	const lighter = withoutOtherWritings(answer);
	const writing = command !== undefined && WRITING_TOOLS.has(command.name);
	return { text: writing || lighter === '' ? answer : lighter };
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
 * `u(n+1) = 2u(n) avec u(0) = 3`, `d : y = 3x - 2` ; un point donné par ses
 * coordonnées comme sa réponse, `A(0 ; 0)` (après D1) — suivi de son état s'il
 * n'est pas prêt.
 */
function describe(memory: ObjectMemory, object: AtelierObject): string {
	const coordinates = object.kind === 'point' ? coordinatesOf(object.definition) : null;
	const line =
		coordinates === null
			? `${headOf(memory, object)} ${writtenDefinitionOf(memory, object)}${tailOf(object)}`
			: `${object.name}(${coordinates[0]} ; ${coordinates[1]})`;
	return object.status === 'ok' || object.message === undefined
		? line
		: `${line} — ${object.message}`;
}

/**
 * Les deux coordonnées d'un point donné par elles (`(0;0)`, `(sqrt(2) ; 1)`),
 * coupées sur le « ; » hors parenthèses ; `null` pour une construction
 * (`milieu(A, B)`).
 */
function coordinatesOf(definition: string): readonly [string, string] | null {
	const text = definition.trim();
	if (!text.startsWith('(') || !text.endsWith(')')) return null;
	const inner = text.slice(1, -1);
	let depth = 0;
	let cut = -1;
	for (let i = 0; i < inner.length; i++) {
		const c = inner[i];
		if (c === '(' || c === '[' || c === '{') depth++;
		else if (c === ')' || c === ']' || c === '}') depth--;
		if (depth < 0) return null;
		if (c === ';' && depth === 0) {
			if (cut !== -1) return null;
			cut = i;
		}
	}
	if (depth !== 0 || cut === -1) return null;
	const [x, y] = [inner.slice(0, cut).trim(), inner.slice(cut + 1).trim()];
	return x === '' || y === '' ? null : [x, y];
}

/**
 * La formule comme la carte l'écrit ; une grandeur comme sa réponse (`5[km]` →
 * `5 km`, `90[°]` → `90°`), pas en écriture interne (après D1).
 */
function writtenDefinitionOf(memory: ObjectMemory, object: AtelierObject): string {
	const definition = studentDefinitionOf(memory, object);
	return object.kind === 'value' ? unitsWritten(definition) : definition;
}

/** Le nom et le signe : `f(x) =`, `u(n+1) =`, `d :`, `I =`. */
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
