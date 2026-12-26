/**
 * L151 : une ligne de loi tapée au champ, avec une option à comparaison
 * (`binomiale X 10 0,3 ; P(X ⩽ 4)`, `seuil P(X > k) ⩽ 0,05`). Le champ écrit
 * `\le`, `\ge`, que `calcTextOf` laisse tels quels ; la probabilité tapée seule
 * les traduisait déjà, pas l'option d'une ligne de loi (refusée : « écrire
 * P(X = 3), P(X ⩽ 4)… »). La réponse doit être celle de la même ligne tapée en
 * texte.
 */

import { describe, it, expect } from 'vitest';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { runInput, type CalcResult } from '#lib/conduite/line.ts';
import { commandCatalog } from '#lib/atelier/commands.ts';
import { calcTextOf, commandWords } from '../natural-input';

const words = commandWords(commandCatalog(new WebReplEngine()));

function answer(result: CalcResult): string {
	if (result.kind === 'refus') return `REFUS: ${result.message}`;
	if (result.kind !== 'calcul' && result.kind !== 'commande') return result.kind;
	// Les probabilités et le seuil sont dans le dessin, pas dans le texte
	const chart = 'chart' in result ? result.chart : undefined;
	// `block` : les lignes du bloc telles qu'écrites (espaces compris), pour refaire le
	// dessin (L1h) — la source, pas la réponse
	const shown = chart?.kind === 'loi' ? { ...chart, block: undefined } : chart;
	return `${result.output}\n${JSON.stringify(shown ?? null)}`;
}

/** La ligne dans un Atelier neuf. */
function run(text: string): string {
	const atelier = new Atelier();
	return answer(runInput({ atelier, engine: new WebReplEngine(), seed: () => 1 }, text));
}

/** La ligne écrite au champ, passée par `calcTextOf` comme dans l'Atelier. */
function fromField(latex: string): string {
	const converted = calcTextOf(latex, words);
	if (!converted.ok) throw new Error(converted.message);
	return run(converted.text);
}

describe('L151 : option à comparaison tapée au champ', () => {
	it.each([
		[
			String.raw`\text{binomiale}\,X\,10\,0{,}3\,;\,P\left(X\le4\right)`,
			'.binomiale X 10 0,3 ; P(X ⩽ 4)'
		],
		[
			String.raw`\text{binomiale}\,X\,10\,0{,}3\,;\,P\left(X\geq4\right)`,
			'.binomiale X 10 0,3 ; P(X ⩾ 4)'
		],
		[
			String.raw`\text{binomiale}\,X\,10\,0{,}3\,;\,P\left(2\leqslant X\leqslant5\right)`,
			'.binomiale X 10 0,3 ; P(2 ⩽ X ⩽ 5)'
		],
		[
			String.raw`\text{binomiale}\,X\,10\,0{,}3\,;\,\text{seuil}\,P\left(X>k\right)\le0{,}05`,
			'.binomiale X 10 0,3 ; seuil P(X > k) ⩽ 0,05'
		],
		[
			String.raw`\text{géométrique}\,X\,0{,}2\,;\,P\left(X\le3\right)`,
			'.géométrique X 0,2 ; P(X ⩽ 3)'
		],
		[
			String.raw`\text{normale}\,Y\,0\,1\,;\,P\left(Y\le1{,}96\right)`,
			'.normale Y 0 1 ; P(Y ⩽ 1,96)'
		]
	])('%s', (latex, text) => {
		const typed = run(text);
		expect(typed).not.toMatch(/^REFUS/);
		expect(fromField(latex)).toBe(typed);
	});
});
