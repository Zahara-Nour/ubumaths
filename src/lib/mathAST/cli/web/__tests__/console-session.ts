/**
 * Une console de test : des lignes enchaînées sur une mémoire des objets, comme
 * la console de l'Atelier et `pnpm math` (PR C9b du chantier `registre-reference`).
 *
 * Le registre ne retient rien d'un appel à l'autre : ce que la ligne définit
 * (`f(x) = x^2`, `a = 3`, `u(n+1) = …`), le mode qu'elle règle et la dernière
 * réponse qu'elle rend sont rangés dans la mémoire, puis redonnés par le
 * contexte de la ligne suivante. Avant C9b, ces tests enchaînaient les lignes
 * sur le sac du moteur (`.def`, `a := 3`, `.decimal`).
 */

import { WebReplEngine } from '../web-repl-engine';
import type { ReplExecutionResult } from '../types';
import { ObjectMemory } from '#lib/object-memory/object-memory.ts';
import { consoleContextOf } from '#lib/atelier/engine.ts';
import { planDefinition, storeDefinition, storeFirstTerm } from '#lib/object-memory/definition.ts';

// =============================================================================
// Types
// =============================================================================

export interface ConsoleSession {
	readonly memory: ObjectMemory;
	readonly engine: WebReplEngine;
	/** Une ligne, et ce qu'elle range : la réponse du registre. */
	readonly run: (line: string) => ReplExecutionResult;
	/** Pareil, par la porte des outils (`executeTyped` : virgule décimale, `π`…). */
	readonly runTyped: (line: string) => ReplExecutionResult;
}

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Une console neuve ; `lines` passées d'avance (`'f(x) = x^2'`, `'.mode décimal'`).
 * Une définition que le rangement refuse (`e(x) = 2x`, `f(x) = f(x)+1`) rend son
 * refus, comme la console de l'Atelier et `pnpm math` : rien n'est rangé.
 *
 * @example
 * const { run } = consoleSession('k(x) = x+1');
 * run('k(0)').output // 1
 */
export function consoleSession(...lines: readonly string[]): ConsoleSession {
	const memory = new ObjectMemory();
	const engine = new WebReplEngine();
	const stored = (result: ReplExecutionResult): ReplExecutionResult => {
		if (result.definition !== undefined) {
			const planned = planDefinition(memory, result.definition, 'text');
			if (!planned.ok) return refused(planned.message);
			const created = storeDefinition(memory, planned.plan);
			if (!created.ok) return refused(created.message);
			// `f(x) = 0` quand f existe : la note du rangement (« f est remplacée… »)
			if (created.note !== null) return { ...result, note: created.note };
		}
		if (result.firstTerm !== undefined) {
			const set = storeFirstTerm(memory, result.firstTerm.name, result.firstTerm);
			if (!set.ok) return refused(set.message);
		}
		if (result.mode !== undefined) memory.setCalcMode(result.mode);
		if (result.lastAnswer !== undefined) memory.setLastAnswer(result.lastAnswer);
		return result;
	};
	const run = (line: string) => stored(engine.execute(line, consoleContextOf(memory)));
	const runTyped = (line: string) => stored(engine.executeTyped(line, consoleContextOf(memory)));
	// Une ligne de préparation refusée fausserait le test qui suit : on le dit tout de suite
	for (const line of lines) {
		const prepared = run(line);
		if (!prepared.success) throw new Error(`Préparation refusée : ${line} → ${prepared.output}`);
	}
	return { memory, engine, run, runTyped };
}

/** Le refus du rangement, écrit comme un refus du registre. */
function refused(message: string): ReplExecutionResult {
	return { success: false, output: message, error: { code: 'INPUT_REFUSED', message } };
}
