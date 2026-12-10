/**
 * Sonde des blocs ```operation d'un lot de modèles
 * =================================================
 *
 * Tire chaque modèle du dossier N fois (graines 1 à N), passe chaque bloc ```operation de l'énoncé
 * et du corrigé résolus à `parseOperationContent` (comme l'appli) et signale toute erreur (calcul
 * refusé, `alignement: droite` avec des entiers…). Les grilles d'un même énoncé (choix d'un QCM
 * « Quelle opération est bien posée ? ») doivent être deux à deux différentes : une grille mal
 * posée identique à la bonne (nombres d'autant de chiffres avant ou après la virgule) est signalée.
 * Un bloc `placer: oui` (outil 119) dont les nombres arrivent déjà bien placés (même forme : rien
 * à décaler) est signalé aussi.
 * À lancer avant la relecture d'un lot qui pose des opérations : 0 problème.
 * Démarche : docs/pratiques/couvrir-un-niveau.md § 5 (calquée sur sonde-horloges.ts).
 *
 *   pnpm tsx scripts/questions/sonde-operations.ts --dir scripts/questions/operation-bien-posee [--tirages 300]
 *
 * Ne lit ni n'écrit aucune base : seulement les fichiers.
 */

import { readdirSync, readFileSync } from 'node:fs';
import { basename, join } from 'node:path';
import { generateInstance } from '../../src/lib/questions/generator/instance-generator';
import { parseOperationContent } from '../../src/lib/ubumark/parser/operation-parser';
import {
	buildOperationScene,
	operationPlacement
} from '../../src/lib/ubumark/utils/operation-scene';
import type { QuestionTemplate } from '../../src/lib/questions/types';
import { readTemplateFile } from '../lib/template-file';
import { valeurArgument } from '../lib/lot-questions';

function lireModele(chemin: string): QuestionTemplate {
	const nom = basename(chemin);
	const lu = readTemplateFile(JSON.parse(readFileSync(chemin, 'utf8')) as unknown, nom);
	if (!lu.ok) throw new Error(`${nom} : ${lu.error}`);
	return { ...(lu.template as object), id: 'sonde' } as unknown as QuestionTemplate;
}

/** Corps des blocs ```operation d'un texte, retrait ôté (ceux d'un choix sont en retrait). */
function blocsDe(texte: string): string[] {
	const trouves: string[] = [];
	const re = /^[ \t]*(?:- )?```operation[ \t]*\n([\s\S]*?)^[ \t]*```[ \t]*$/gm;
	for (const m of texte.matchAll(re)) {
		const lignes = m[1].split('\n');
		const retraits = lignes
			.filter((l) => l.trim() !== '')
			.map((l) => l.length - l.trimStart().length);
		const retrait = retraits.length ? Math.min(...retraits) : 0;
		trouves.push(lignes.map((l) => l.slice(retrait)).join('\n'));
	}
	return trouves;
}

/** Problèmes d'un texte : erreurs de chaque bloc, puis grilles identiques (énoncé seulement). */
function problemesDuTexte(texte: string, grillesDistinctes: boolean): string[] {
	const problemes: string[] = [];
	const grilles = new Map<string, string>();
	for (const corps of blocsDe(texte)) {
		const noeud = parseOperationContent(corps);
		if (!noeud.spec) {
			problemes.push(...noeud.errors.map((e) => e.message));
			continue;
		}
		if (noeud.spec.placer) {
			const placement = operationPlacement(noeud.spec, buildOperationScene(noeud.spec));
			if (placement.start.every((debut, r) => debut === placement.correct[r])) {
				problemes.push(`nombres déjà bien placés au départ : « ${corps.replace(/\n/g, ' · ')} »`);
			}
		}
		if (!grillesDistinctes || noeud.spec.operator === '÷') continue;
		// L'opérateur compte : deux grilles aux mêmes chiffres, l'une + et l'autre −, diffèrent
		const dessin = `${noeud.spec.operator}|${JSON.stringify(buildOperationScene(noeud.spec).terms)}`;
		const deja = grilles.get(dessin);
		if (deja !== undefined) {
			problemes.push(`deux grilles identiques : « ${deja} » et « ${corps.replace(/\n/g, ' · ')} »`);
		}
		grilles.set(dessin, corps.replace(/\n/g, ' · '));
	}
	return problemes;
}

function sonder(dossier: string, tirages: number): number {
	let problemes = 0;
	for (const f of readdirSync(dossier)
		.filter((x) => x.endsWith('.json'))
		.sort()) {
		const modele = lireModele(join(dossier, f));
		const vus = new Set<string>();
		let blocs = 0;
		for (let graine = 1; graine <= tirages; graine++) {
			const r = generateInstance(modele, graine);
			if (!r.success || !r.instance) {
				console.log(`⛔ ${f} graine ${graine} : ${JSON.stringify(r.errors).slice(0, 300)}`);
				problemes++;
				continue;
			}
			const textes: [string, boolean][] = [
				[String(r.instance.statement), true],
				...(r.instance.correction?.steps ?? []).map((s): [string, boolean] => [String(s), false])
			];
			for (const [texte, distinctes] of textes) {
				blocs += blocsDe(texte).length;
				for (const message of problemesDuTexte(texte, distinctes)) {
					const cle = `${f} : ${message}`;
					if (vus.has(cle)) continue;
					vus.add(cle);
					console.log(`⚠️  ${cle} (graine ${graine})`);
					problemes++;
				}
			}
		}
		console.log(`✓ ${f} : ${tirages} tirages, ${blocs} blocs`);
	}
	console.log(problemes === 0 ? '0 problème' : `${problemes} problème(s)`);
	return problemes === 0 ? 0 : 1;
}

function main(): number {
	const dossier = valeurArgument(process.argv, '--dir');
	if (!dossier) {
		console.error(
			'Usage : pnpm tsx scripts/questions/sonde-operations.ts --dir <dossier> [--tirages N]'
		);
		return 2;
	}
	const tirages = Number(valeurArgument(process.argv, '--tirages') ?? 300);
	if (!Number.isInteger(tirages) || tirages <= 0) {
		console.error('--tirages : un entier positif');
		return 2;
	}
	if (!readdirSync(dossier).some((x) => x.endsWith('.json'))) {
		console.error(`${dossier} : aucun fichier .json`);
		return 2;
	}
	return sonder(dossier, tirages);
}

process.exit(main());
