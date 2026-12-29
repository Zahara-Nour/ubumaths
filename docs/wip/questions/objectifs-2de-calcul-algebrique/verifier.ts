/**
 * Tout un lot en un seul processus : specs, tirages, garde du rendu (mêmes fonctions que `question-specs.ts`),
 * formules passées à `validateLatex`, et un exemple rendu par variation.
 *
 * Usage : pnpm tsx docs/wip/questions/objectifs-2de-calcul-algebrique/verifier.ts <dossier> <apercus.txt>
 *         … --sondes <dossier>   verdict de chaque réponse d'élève (fichiers de sondes.py), sans aperçu
 */
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { validateLatex } from 'mathlive/ssr';
import type { QuestionTemplate } from '../../../../src/lib/questions/types';
import {
	checkTemplate,
	formatCheckReport
} from '../../../../src/lib/questions/review/check-template';
import { findTextcolorOutsideMath } from '../../../../src/lib/questions/review/textcolor-hors-maths';
import { generateInstance } from '../../../../src/lib/questions/generator/instance-generator';
import { readTemplateFile } from '../../../../scripts/lib/template-file';

const sondes = process.argv[2] === '--sondes';
const [dossier, sortie] = process.argv.slice(sondes ? 3 : 2);
const fichiers = readdirSync(dossier)
	.filter((f) => f.endsWith('.json'))
	.sort();

/** Formules refusées par MathLive, accolades déséquilibrées, commande collée à une lettre */
function formulesFausses(texte: string): string[] {
	const formules = [...texte.matchAll(/\$\$([\s\S]+?)\$\$|\$([^$]+)\$/g)].map((m) => m[1] ?? m[2]);
	return formules.filter((f) => {
		const nue = f.replace(/\\unit\{[^}]*\}/g, '1').replace(/\\[{}]/g, '');
		const profondeur = [...nue].reduce((n, c) => n + (c === '{' ? 1 : c === '}' ? -1 : 0), 0);
		return profondeur !== 0 || validateLatex(nue).length > 0;
	});
}

let rouges = 0;
let apercus = '';
for (const fichier of fichiers) {
	const brut: unknown = JSON.parse(readFileSync(join(dossier, fichier), 'utf-8'));
	const lu = readTemplateFile(brut, fichier);
	if (!lu.ok) throw new Error(lu.error);
	const template = lu.template as unknown as QuestionTemplate;
	if (sondes) {
		console.log(fichier);
		for (const s of checkTemplate(template, { instances: 1 }).specs)
			console.log(`  ${s.spec.description} → ${s.actual.status}${s.error ? ` (${s.error})` : ''}`);
		continue;
	}
	const rapport = checkTemplate(template, { instances: 50 });
	const couleurs = findTextcolorOutsideMath(template, 50).findings.length;
	const fausses = new Set<string>();
	const vues = new Set<number>();
	apercus += `\n===== ${fichier} — ${template.title}\n`;
	for (let graine = 1; graine <= 60 * template.variations.length; graine++) {
		const r = generateInstance(template, graine);
		if (!r.success) continue;
		const { instance } = r;
		const etapes = instance.correction?.steps ?? [];
		for (const t of [instance.statement, ...etapes])
			formulesFausses(t).forEach((f) => fausses.add(f));
		if (vues.has(instance.selectedVariationIndex)) continue;
		vues.add(instance.selectedVariationIndex);
		apercus += `--- v${instance.selectedVariationIndex}\n${instance.statement.replace(/\n+/g, '\n')}\n=> ${(instance.blanks ?? []).map((b) => b.expectedAnswer).join(' | ')}\n${etapes.map((e) => `  · ${e}`).join('\n')}\n`;
	}
	const ok =
		rapport.passed &&
		couleurs === 0 &&
		fausses.size === 0 &&
		vues.size === template.variations.length;
	if (!ok) rouges++;
	console.log(
		`${ok ? '✅' : '❌'} ${fichier} : ${rapport.specs.length} specs, ${vues.size}/${template.variations.length} variations vues`
	);
	const lignes = formatCheckReport(rapport).split('\n');
	lignes
		.filter((l) => /❌|Avertissement|Structure|Schéma/.test(l))
		.forEach((l) => console.log(`   ${l.trim().slice(0, 330)}`));
	if (couleurs) console.log(`   ${couleurs} couleur(s) hors formule`);
	[...fausses].slice(0, 4).forEach((f) => console.log(`   formule : ${f}`));
}
if (!sondes) {
	writeFileSync(sortie, apercus);
	console.log(`${fichiers.length - rouges}/${fichiers.length} modèles verts`);
}
process.exit(rouges ? 1 : 0);
