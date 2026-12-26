/**
 * Le terminal de `pnpm math` : il lit des lignes et écrit ce que la session
 * répond (`session.ts`). Rien d'autre — ni calcul, ni règle de nom.
 */

import * as readline from 'node:readline';
import { createSession, runLine } from './session.ts';

const WELCOME = [
	'pnpm math — définis (f(x) = 2x+3, a = 2), calcule (f(2), .dériver f).',
	'Objets : .objets, .supprimer f, .renommer f g. Aide : .aide. Fin : .quit'
].join('\n');

/** Rejouer des lignes dans une session neuve : chaque réponse est écrite, puis la main est rendue. */
export function replay(lines: readonly string[], write: (text: string) => void): void {
	const session = createSession();
	for (const line of lines) {
		const outcome = runLine(session, line);
		if (outcome.quit) return;
		if (outcome.text !== '') write(outcome.text);
	}
}

/** Le terminal interactif : une session, jusqu'à `.quit` ou Ctrl+D. */
export function startTerminal(): void {
	const session = createSession();
	const rl = readline.createInterface({
		input: process.stdin,
		output: process.stdout,
		prompt: 'math> '
	});
	console.log(WELCOME);
	rl.prompt();
	rl.on('line', (line) => {
		const outcome = runLine(session, line);
		if (outcome.quit) {
			rl.close();
			return;
		}
		if (outcome.text !== '') console.log(outcome.text);
		rl.prompt();
	});
	rl.on('close', () => process.exit(0));
}
