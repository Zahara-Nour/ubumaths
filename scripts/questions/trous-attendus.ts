/**
 * Specs d'un texte à trous écrites par étiquette : chaque réponse « =la droite $(AB)$ » devient la
 * position de cette étiquette dans la réserve AFFICHÉE (ordre tiré pour les variables de la spec).
 * Un script Python de lot ne peut pas tirer cet ordre ; il écrit l'étiquette, ce script la place.
 *
 * Usage : pnpm tsx scripts/questions/trous-attendus.ts <modèle.json>
 */
import { readFileSync, writeFileSync } from 'node:fs';
import { generateInstanceWithFixedVariables } from '#lib/questions/generator/test-instance-builder.ts';
const path = process.argv[2];
const m = JSON.parse(readFileSync(path, 'utf8'));
for (const s of m.testSpecs) {
	if (!s.answers.some((a: string) => a.startsWith('='))) continue;
	const r = generateInstanceWithFixedVariables(m, s.variables, s.variationIndex);
	if (!r.success) throw new Error(s.description + ' ' + r.errors.join(' '));
	const st: string = r.instance.statement;
	const line = st.split('\n').find((l: string) => l.startsWith('étiquettes: '));
	if (!line) throw new Error('pas de réserve : ' + s.description);
	const norm = (x: string) => x.replace(/\\left|\\right|\s/g, '');
	const shown = line.slice('étiquettes: '.length).split(' ; ').map(norm);
	s.answers = s.answers.map((a: string) => {
		const i = shown.indexOf(norm(a.slice(1)));
		if (i < 0) throw new Error(`${s.description} : « ${a.slice(1)} » absent de ${line}`);
		return String(i);
	});
}
writeFileSync(path, JSON.stringify(m, null, 2) + '\n');
console.log('specs réécrites :', path);
