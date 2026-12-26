#!/usr/bin/env node
/**
 * `pnpm math` (registre-reference, étape B).
 *
 *   pnpm math                          le terminal : une session, ligne après ligne
 *   pnpm math "f(x) = 2x+3" "f(2)"     rejoue les lignes dans une session, puis rend la main
 *   pnpm math tree "x^2"               une sous-commande à un coup de mathAST (inchangée
 *                                      jusqu'à l'étape D) : parse, tree, latex, custom,
 *                                      simplify, normal, hash, equiv, et leurs raccourcis
 */

import { replay, startTerminal } from './terminal.ts';

/** Les sous-commandes à un coup de `mathAST/cli/cli.ts`, raccourcis compris. */
export const ONE_SHOT: ReadonlySet<string> = new Set([
	'parse',
	'p',
	'tree',
	't',
	'latex',
	'l',
	'custom',
	'c',
	'simplify',
	's',
	'normal',
	'n',
	'hash',
	'h',
	'equiv',
	'eq',
	'help'
]);

const args = process.argv.slice(2);

if (args.length === 0) {
	startTerminal();
} else if (ONE_SHOT.has(args[0]) || args[0].startsWith('-')) {
	await import('#lib/mathAST/cli/cli.ts');
} else {
	replay(args, (text) => console.log(text));
}
