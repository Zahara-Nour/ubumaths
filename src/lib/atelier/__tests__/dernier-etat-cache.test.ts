/**
 * Le dernier état caché du registre (registre-reference, étape C, PR C9) — SONDE de la
 * phase 0 : imprime les réponses d'aujourd'hui, ne vérifie rien encore.
 */

import { describe, it } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput, type CalcSession } from '../calcul';
import { calculationContextOf } from '../engine';
import { resolveCommand } from '../commands';
import { createSession, runLine } from '#lib/math-terminal/session.ts';

function atelierSession(): CalcSession {
	return { atelier: new Atelier(), engine: new WebReplEngine(), seed: () => 1 };
}

function inAtelier(made: CalcSession, line: string): string {
	const result = runInput(made, line);
	if (result.kind === 'refus') return `REFUS: ${result.message}`;
	if (result.kind === 'commande') return result.output;
	if (result.kind === 'calcul') return `${result.output ?? ''} | ${result.latex ?? ''}`.trim();
	return `${result.kind}: ${JSON.stringify(result).slice(0, 160)}`;
}

function atelierRun(lines: string[]): string[] {
	const made = atelierSession();
	return lines.map((line) => `${line}  →  ${inAtelier(made, line)}`);
}

function terminalRun(lines: string[]): string[] {
	const made = createSession();
	return lines.map((line) => `${line}  →  ${JSON.stringify(runLine(made, line)).slice(0, 200)}`);
}

function registryRun(lines: string[], withContext: boolean): string[] {
	const engine = new WebReplEngine();
	const atelier = new Atelier();
	return lines.map((line) => {
		const result = withContext
			? engine.executeTyped(resolveCommand(line), calculationContextOf(atelier.memory))
			: engine.execute(resolveCommand(line));
		const text = result.success
			? result.output
			: `REFUS: ${result.error?.message ?? result.output}`;
		return `${line}  →  ${text.replace(/\n/g, ' ⏎ ').slice(0, 200)}`;
	});
}

const SCENARIOS: Record<string, string[]> = {
	mode: [
		'1/3',
		'.mode décimal',
		'1/3',
		'.mode',
		'sqrt(2)',
		'.mode exact',
		'1/3',
		'.exact',
		'.décimal',
		'2/3'
	],
	derniere: [
		'x^2 + 2x + 1',
		'.arbre',
		'.factoriser',
		'.simplifier',
		'.latex',
		'.équivalent (x+1)^2',
		'.dériver'
	],
	derniereApresDef: ['x^2 + 1', 'a = 3', '.arbre', 'f(x) = x^3', '.arbre'],
	grandeur: [
		'3 km',
		'.convertir m',
		'2',
		'.convertir m',
		'5 km + 300 m',
		'.convertir cm',
		'3 km en m',
		'.convertir hm',
		'2 h 30 min',
		'.convertir min'
	],
	nues: [
		'x^2 + 2x + 1',
		'.développer',
		'.normal',
		'.évaluer',
		'.hash',
		'.parse',
		'.texte',
		'.domaine',
		'.limite',
		'.taylor',
		'.décomposer',
		'.intégrer',
		'.variations',
		'.tangente',
		'.asymptotes',
		'.résoudre',
		'.réciproque',
		'.équivalent'
	],
	grandeurCrochets: ['3[km]', '.convertir m', '.mode decimal', '1/3', '3[km] en m'],
	sac: [
		'a := 2',
		'a + 1',
		'b <- 5',
		'.def f(x) = x^2',
		'f(3)',
		'.let c = 4',
		'c + 1',
		'.inv f g',
		".def' f",
		'.vars',
		'.fns',
		'.undef f',
		'.unset a',
		'.clear'
	]
};

describe('sonde C9', () => {
	for (const [name, lines] of Object.entries(SCENARIOS)) {
		it(name, () => {
			const out = [
				`### ${name}`,
				'— Atelier',
				...atelierRun(lines),
				'— pnpm math',
				...terminalRun(lines),
				'— registre avec contexte (vide)',
				...registryRun(lines, true),
				'— registre sans contexte (sac)',
				...registryRun(lines, false)
			];
			console.log(out.join('\n'));
		});
	}
});
