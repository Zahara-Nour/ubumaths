/**
 * Compte, sur 300 tirages par variation, les réponses entières là où l'énoncé demande une fraction irréductible.
 *   pnpm exec tsx …/entiers.ts <dossier>…
 */
import { readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { generateInstance } from '../../../../src/lib/questions/generator/instance-generator';
import type { QuestionTemplate } from '../../../../src/lib/questions/types';

for (const dossier of process.argv.slice(2))
	for (const f of readdirSync(dossier).filter((n) => n.endsWith('.json'))) {
		const m = JSON.parse(readFileSync(join(dossier, f), 'utf8'));
		m.variations.forEach((v: { blanks?: { requiredForm?: unknown }[] }, i: number) => {
			if (v.blanks?.[0]?.requiredForm !== 'reducedFraction') return;
			let entiers = 0;
			let echecs = 0;
			for (let g = 1; g <= 300; g++) {
				const r = generateInstance(
					{ ...m, id: crypto.randomUUID(), variations: [v] } as QuestionTemplate,
					g
				);
				if (!r.success) echecs++;
				else if (/^-?\d+$/.test(String(r.instance.blanks?.[0].expectedAnswer))) entiers++;
			}
			console.log(`${f} v${i + 1} : ${entiers} entiers, ${echecs} échecs`);
		});
	}
