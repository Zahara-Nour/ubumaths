/** Sonde jetable (calculatrice, 2026-12-05) : le LaTeX du vrai champ passé par calcTextOf puis la conduite. */
// Ce que donnerait la conduite de l'Atelier sur le LaTeX du vrai champ (calcTextOf puis runLine de pnpm math)
import { createSession, runLine } from '#lib/math-terminal/session.ts';
import { calcTextOf } from '#lib/atelier/natural-input.ts';
import { createCalculsEngine } from '#lib/calculator/calculs.ts';
const words = createCalculsEngine().allWords;
import { readFileSync } from 'node:fs';
const groups: [string, string][][] = JSON.parse(readFileSync(process.argv[2], 'utf8'));
for (const g of groups) {
	const t = createSession();
	for (const [, latex] of g) {
		const c = calcTextOf(latex, words);
		const out = c.ok
			? runLine(t, c.text).text.replace(/\n/g, ' ⏎ ')
			: 'REFUS DE LECTURE : ' + c.message;
		console.log(`${latex}\n   TEXTE : ${c.ok ? c.text : '—'}\n   CONDUITE : ${out}`);
	}
	console.log('--');
}
