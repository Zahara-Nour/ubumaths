/**
 * Sonde jetable du chantier calculatrice (2026-12-05) : chaque ligne passée à
 * `pnpm math` (texte) et à la calculatrice (LaTeX), côte à côte.
 * Usage : pnpm exec tsx scripts/sondes/calculatrice/sonde-calc.ts tests/fixtures/calculatrice/sonde-cas.json
 */
import { readFileSync } from 'node:fs';
import { createSession, runLine } from '#lib/math-terminal/session.ts';
import { createCalculsEngine, runCalculsLine } from '#lib/calculator/calculs.ts';
import { createNameMemory } from '#lib/calculator/names.ts';

// [ligne texte (Atelier), LaTeX du champ (calculatrice)]
type Case = [string, string];
const groups: Case[][] = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const engine = createCalculsEngine();
for (const group of groups) {
	const terminal = createSession();
	const memory = createNameMemory();
	let ans: string | null = null;
	for (const [text, latex] of group) {
		const atelier = runLine(terminal, text).text.replace(/\n/g, ' ⏎ ');
		const outcome = runCalculsLine(latex, {
			engine,
			preset: 'lycee',
			memory,
			angleUnit: 'rad',
			ans
		});
		let calc: string;
		if (outcome.kind === 'answer') {
			ans = outcome.ans;
			calc = [outcome.exact, outcome.relation, outcome.approx, outcome.text, outcome.note]
				.filter(Boolean)
				.join(' ');
		} else if (outcome.kind === 'help') calc = 'aide';
		else calc = 'message' in outcome ? outcome.message : outcome.kind;
		console.log(
			`${JSON.stringify(text)}\n   ATELIER : ${atelier}\n   CALC    : ${calc.replace(/\n/g, ' ⏎ ')}`
		);
	}
	console.log('--');
}
