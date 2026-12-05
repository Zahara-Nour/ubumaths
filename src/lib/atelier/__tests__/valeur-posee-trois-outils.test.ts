/**
 * Une valeur posée lue dans une commande : le registre (par la mémoire des
 * objets), l'Atelier et `pnpm math` disent la même chose (PR C9b du chantier
 * `registre-reference`). Avant C9b, le sac du registre, sans contexte, gardait
 * l'expression tapée (`d/dx(a*x+1)`) et acceptait `; a` avec a posée ; les
 * outils, eux, lisent la valeur (`d/dx(2*x+1)`) et refusent `; a`. La réponse
 * de l'Atelier fait foi.
 */

import { describe, expect, it } from 'vitest';
import { consoleSession } from '#lib/mathAST/cli/web/__tests__/console-session.ts';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { createSession, runLine } from '#lib/math-terminal/session.ts';
import { Atelier } from '../atelier.svelte';
import { runInput } from '../calcul';
import { resolveCommand } from '../commands';

/** La première ligne de ce que dit chaque outil, `a = 2` et `f(x) = a*x+1` posées avant. */
function said(line: string): { registre: string; atelier: string; math: string } {
	const registre = consoleSession('a = 2', 'f(x) = a*x+1').run(resolveCommand(line));
	const session = { atelier: new Atelier(), engine: new WebReplEngine() };
	runInput(session, 'a = 2');
	runInput(session, 'f(x) = a*x+1');
	const shown = runInput(session, line);
	const terminal = createSession();
	runLine(terminal, 'a = 2');
	runLine(terminal, 'f(x) = a*x+1');
	const atelier = shown.kind === 'refus' ? shown.message : 'output' in shown ? shown.output : '';
	return {
		registre: (registre.output || registre.error?.message || '').split('\n')[0],
		atelier: atelier.split('\n')[0],
		math: runLine(terminal, line).text.split('\n')[0]
	};
}

describe('une valeur posée, lue pareil par les trois outils', () => {
	it.each([
		['.dériver a*x+1', 'd/dx(2*x+1) = 2'],
		['.variations a*x^2', 'Expression : 2*x^2'],
		['.dériver a*x+1 ; a', "a vaut déjà 2 dans l'atelier : efface a avant."],
		// La formule de f⁻¹ garde la lettre a, comme sa carte
		['.réciproque f', 'f⁻¹(x) = (x-1)/a, ℝ → ℝ']
	])('%s → %s', (line, attendu) => {
		expect(said(line)).toEqual({ registre: attendu, atelier: attendu, math: attendu });
	});
});
