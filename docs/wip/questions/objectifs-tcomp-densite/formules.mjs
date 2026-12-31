// Contrôle des formules des aperçus (journaux de specs.sh) et des indices et messages des modèles.
// Usage : LOGS=<dossier> node docs/wip/questions/objectifs-tcomp-densite/formules.mjs
import { validateLatex } from 'mathlive/ssr';
import { readdirSync, readFileSync } from 'node:fs';
const L = process.env.LOGS;
const vus = new Map();
const note = (f, ou) => vus.has(f) || vus.set(f, ou);
for (const n of readdirSync(L)) {
	const t = readFileSync(`${L}/${n}`, 'utf8');
	for (const m of t.matchAll(/\$([^$\n]+)\$/g)) note(m[1], n);
	for (const m of t.matchAll(/^Réponses attendues : (.*)$/gm))
		for (const r of m[1].split(' | ')) if (r.includes('\\')) note(r, n + ' (réponse)');
}
let ko = 0;
const dire = (q, f, ou) => {
	ko++;
	if (ko <= 40) console.log(`${q} : ${f}   [${ou}]`);
};
for (const [f, ou] of vus) {
	const g = f.replace(/\\unit\{€\}/g, '€').replace(/\\placeholder\[\d+\]\{\}/g, ' x');
	const e = validateLatex(g);
	if (e.length) dire('LaTeX ' + e[0].code, f, ou);
	let p = 0,
		bas = false;
	for (const c of g.replace(/\\[{}]/g, '')) {
		if (c === '{') p++;
		if (c === '}') p--;
		if (p < 0) bas = true;
	}
	if (p || bas) dire('accolades', f, ou);
	const pgcd = (a, b) => (b ? pgcd(b, a % b) : a);
	// Dans une réponse affichée seulement : une correction peut montrer 6/4 avant de simplifier
	if (ou.includes('(réponse)'))
		for (const m of g.matchAll(/\\dfrac\{\s*(\d+)x?\s*\}\{\s*(\d+)\s*\}/g))
			if (pgcd(+m[1], +m[2]) > 1) dire('fraction non réduite', f, ou);
	// Bornes d'intégrale ou de crochet : un « ^{ 1 } » y est normal
	const h = g
		.replace(/(\\int|\\right\])_\{[^{}]*\}\^\{[^{}]*\}/g, '$1')
		.replace(/\\right\]_0\^1/g, '\\right]');
	if (
		/[+-]\s*\\dfrac\{\s*-|(?<![\d.,])1(x|t|\\mathrm|\\left\()|\+\s*-|-\s*-|\+\s*\+|\^\{\s*1\s*\}|\^1(?!\d)|\{\{|eval|undefined|NaN|\\dfrac\{\s*[^{}]*\}\{\s*1\s*\}|(?<!\d)0x/.test(
			h
		)
	)
		dire('écriture', f, ou);
}
console.log(`${vus.size} formules distinctes, ${ko} problème(s)`);
