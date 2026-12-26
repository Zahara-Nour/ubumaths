#!/usr/bin/env tsx

/**
 * Vérifier et prévisualiser une évaluation (data/evaluations/<nom>/) avant de l'écrire
 * =====================================================================================
 *
 * D'abord, rendu écran de chaque formule des énoncés et corrigés, français et anglais
 * (`pnpm check:ubumark`, avec les lettres de fonctions déclarées dans le plan). Puis, pour
 * chaque sujet : dispose ses exercices comme une fiche en rédaction (titles.txt, md/, sol/, en/,
 * sol-en/), puis lance `scripts/fiches/verifier-fiche.sh` : Typst du vrai générateur,
 * compilateur de prod, débords de colonne, pages en images. Les PDF du sujet et du corrigé, en
 * français et en anglais, sont rassemblés dans le dossier de sortie, avec les pages en PNG à
 * relire. Les PDF anglais gardent les titres français (titles.txt) : seul le contenu est à
 * relire en anglais.
 *
 * Usage :
 *   pnpm evaluation:verifier data/evaluations/<nom> [--sortie <dossier>]
 *   (sortie par défaut : un dossier temporaire, affiché à la fin)
 *
 * Guide : docs/pratiques/evaluations.md
 */

import { spawnSync } from 'node:child_process';
import { copyFileSync, existsSync, mkdirSync, mkdtempSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { basename, join, resolve } from 'node:path';
import { chargerEvaluation } from './plan';

const args = process.argv.slice(2);
const iSortie = args.indexOf('--sortie');
const sortieDemandee = iSortie >= 0 ? args[iSortie + 1] : undefined;
if (iSortie >= 0 && (!sortieDemandee || sortieDemandee.startsWith('--'))) {
	console.error('⛔ --sortie attend un dossier : --sortie <dossier>');
	process.exit(1);
}
const DOSSIER = args.find((a, i) => !a.startsWith('--') && (iSortie < 0 || i !== iSortie + 1));

function main() {
	if (!DOSSIER) throw new Error('Usage : pnpm evaluation:verifier <dossier> [--sortie <dossier>]');
	const dossier = resolve(DOSSIER);
	const { subjects } = chargerEvaluation(dossier);

	// Rendu écran des formules (énoncés puis corrigés)
	let echec = false;
	const lettres = [
		...new Set(subjects.flatMap((s) => s.exercises.flatMap((e) => e.generic_functions ?? [])))
	];
	for (const sous of ['md', 'sol', 'en', 'sol-en']) {
		console.log(`\n=== Formules à l'écran : ${sous}/`);
		const r = spawnSync(
			'pnpm',
			[
				'exec',
				'tsx',
				'scripts/check-ubumark.ts',
				join(dossier, sous),
				...(lettres.length ? [lettres.join(',')] : [])
			],
			{ stdio: 'inherit' }
		);
		if (r.status !== 0) echec = true;
	}

	const nom = basename(dossier);
	const sortie = sortieDemandee
		? resolve(sortieDemandee)
		: mkdtempSync(join(tmpdir(), `evaluation-${nom}-`));
	mkdirSync(sortie, { recursive: true });

	for (const s of subjects) {
		const travail = join(sortie, `travail-${s.label}`);
		for (const sous of ['md', 'sol', 'en', 'sol-en'])
			mkdirSync(join(travail, sous), { recursive: true });
		writeFileSync(join(travail, 'titles.txt'), s.exercises.map((e) => e.title).join('\n') + '\n');
		s.exercises.forEach((e, i) => {
			const f = `${String(i + 1).padStart(2, '0')}.md`;
			writeFileSync(join(travail, 'md', f), e.statement + '\n');
			writeFileSync(join(travail, 'sol', f), e.solution + '\n');
			writeFileSync(join(travail, 'en', f), e.statement_en + '\n');
			writeFileSync(join(travail, 'sol-en', f), e.solution_en + '\n');
		});

		console.log(`\n=== Sujet ${s.label} : ${s.title}`);
		const r = spawnSync('bash', ['scripts/fiches/verifier-fiche.sh', travail, s.title], {
			stdio: 'inherit'
		});
		if (r.status !== 0) echec = true;
		for (const [source, cible] of [
			['fiche', `sujet-${s.label}`],
			['corrige', `corrige-${s.label}`],
			['fiche-en', `sujet-${s.label}-en`],
			['corrige-en', `corrige-${s.label}-en`]
		]) {
			const pdf = join(travail, `${source}.pdf`);
			if (existsSync(pdf)) copyFileSync(pdf, join(sortie, `${cible}.pdf`));
			else echec = true;
		}
	}

	console.log(`\nPDF et pages à relire : ${sortie}`);
	console.log(`  (pages en PNG dans ${join(sortie, 'travail-<sujet>')})`);
	if (echec) {
		console.error('⛔ Une vérification a échoué : voir ci-dessus.');
		process.exit(1);
	}
	console.log('✅ Vérifications automatiques passées — relire les pages.');
}

try {
	main();
} catch (e) {
	console.error(`\n⛔ ${e instanceof Error ? e.message : String(e)}`);
	process.exit(1);
}
