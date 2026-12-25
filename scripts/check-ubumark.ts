/**
 * Vérificateur de rendu du contenu ubumark, à lancer AVANT d'écrire des énoncés ou
 * des corrigés en base : pour chaque fichier .md d'un dossier, passe chaque formule
 * `~…~` et `$…$` au rendu écran et signale : erreur rouge, lettres découpées (un
 * nom de fonction non déclaré, `CM` lu comme `C·M`), nom grec sans antislash,
 * `\unit` résiduel, factorielle suivie d'un égal lue « différent de » (`4!=24` entre tildes), commande inconnue de MathLive (affichée en code brut). Signale aussi les blocs ```courbe et ```figure en erreur ou hors fenêtre,
 * et les blocs ```horloge, ```operation, ```collection, ```monnaie, ```partage, ```cubes, ```solide, ```patron
 * et ```scratch en erreur (instructions non reconnues comprises), dans les choix d'un ```choix aussi,
 * les blocs refusés par leur parseur (source affichée en code brut) et les ```probtree douteux
 * (`lib/controle-ubumark.ts`).
 *
 * Les lettres de fonctions sont celles de `generic_functions` de l'exercice ; sans
 * elles, `C'(x)` s'affiche comme un produit.
 *
 * Usage : pnpm check:ubumark <dossier> [lettres de fonctions, ex. C,P]
 */
import { readdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { extractMath } from '#lib/ubumark/parser/math-extractor.ts';
import { expressionToLatex } from '#lib/components/markdown/utils/math-utils.ts';
import { findBareGreekNames } from '#lib/exercises/bare-greek-warnings.ts';
import { parseMarkdown } from '#lib/ubumark/index.ts';
import type { CourbeNode } from '#lib/ubumark/types/courbe.ts';
import { buildCourbeScene } from '#lib/ubumark/utils/courbe-scene.ts';
import type { FigureNode } from '#lib/ubumark/types/figure.ts';
import { buildFigureScene } from '#lib/ubumark/utils/figure-scene.ts';
import type { HorlogeNode } from '#lib/ubumark/types/horloge.ts';
import type { TortueNode } from '#lib/ubumark/types/tortue.ts';
import type { CalculNode } from '#lib/ubumark/types/calcul.ts';
import type { RobotNode } from '#lib/ubumark/types/robot.ts';
import type { OperationNode } from '#lib/ubumark/types/operation.ts';
import type { CollectionNode } from '#lib/ubumark/types/collection.ts';
import type { MonnaieNode } from '#lib/ubumark/types/monnaie.ts';
import type { PartageNode } from '#lib/ubumark/types/partage.ts';
import type { EspaceNode } from '#lib/ubumark/types/espace.ts';
import type { ScratchNode } from '#lib/ubumark/types/scratch.ts';
import { checkScratchProgram } from '#lib/ubumark/utils/scratch-check.ts';
import {
	commandesInconnues,
	factorielleLueDifferent,
	problemesDeBlocs
} from './lib/controle-ubumark.ts';

type BlocNode =
	| CourbeNode
	| FigureNode
	| HorlogeNode
	| OperationNode
	| CollectionNode
	| MonnaieNode
	| PartageNode
	| EspaceNode
	| ScratchNode
	| TortueNode
	| CalculNode
	| RobotNode;

/** Blocs ```courbe, ```figure, ```horloge, ```tortue, ```calcul, ```robot, ```operation, ```collection, ```monnaie, ```partage, ```cubes, ```solide, ```patron et ```scratch d'un arbre ubumark, listes et choix compris. */
function blocs(node: unknown, found: BlocNode[] = []): BlocNode[] {
	if (Array.isArray(node)) {
		for (const child of node) blocs(child, found);
	} else if (node !== null && typeof node === 'object') {
		const record = node as Record<string, unknown>;
		if (record.type === 'courbe') found.push(node as CourbeNode);
		else if (record.type === 'figure') found.push(node as FigureNode);
		else if (record.type === 'horloge') found.push(node as HorlogeNode);
		else if (record.type === 'tortue') found.push(node as TortueNode);
		else if (record.type === 'calcul') found.push(node as CalculNode);
		else if (record.type === 'robot') found.push(node as RobotNode);
		else if (record.type === 'operation') found.push(node as OperationNode);
		else if (record.type === 'collection') found.push(node as CollectionNode);
		else if (record.type === 'monnaie') found.push(node as MonnaieNode);
		else if (record.type === 'partage') found.push(node as PartageNode);
		else if (record.type === 'espace') found.push(node as EspaceNode);
		else if (record.type === 'scratch') found.push(node as ScratchNode);
		else if (record.type === 'choice' && Array.isArray(record.choices)) {
			// Chaque choix est du markdown : ses blocs sont lus à part
			for (const choice of record.choices) {
				if (typeof choice === 'string') blocs(parseMarkdown(choice).children, found);
			}
		} else {
			blocs(record.children, found);
			blocs(record.items, found);
		}
	}
	return found;
}

/** Messages d'auteur d'un bloc : erreurs et avertissements (scène comprise). */
function blocMessages(bloc: BlocNode): string[] {
	if (bloc.type === 'figure') {
		const { errors, warnings } = buildFigureScene(bloc);
		return [...errors, ...warnings].map((m) => m.message);
	}
	// ```scratch : erreurs du parseur, puis instructions vérifiées par `scratchblocks`
	if (bloc.type === 'scratch') {
		return [...bloc.errors, ...checkScratchProgram(bloc.source)].map((m) => m.message);
	}
	// Les phrases du bloc ```partage sont déjà des textes
	if (bloc.type === 'partage' || bloc.type === 'espace') return bloc.errors;
	if (
		bloc.type === 'horloge' ||
		bloc.type === 'tortue' ||
		bloc.type === 'calcul' ||
		bloc.type === 'robot' ||
		bloc.type === 'operation' ||
		bloc.type === 'collection' ||
		bloc.type === 'monnaie'
	) {
		return bloc.errors.map((m) => m.message);
	}
	return [
		...bloc.errors,
		...bloc.warnings,
		...(bloc.spec ? buildCourbeScene(bloc.spec).warnings : [])
	].map((m) => m.message);
}

const dir = process.argv[2];
if (!dir) {
	console.error('Usage : pnpm check:ubumark <dossier> [lettres de fonctions, ex. C,P]');
	process.exit(2);
}
const names = process.argv[3]?.split(',').filter(Boolean);
const cfg = names ? { names, allowDerivatives: true, allowInverse: true } : undefined;

function files(d: string): string[] {
	return readdirSync(d).flatMap((f) => {
		const p = join(d, f);
		return statSync(p).isDirectory() ? files(p) : p.endsWith('.md') ? [p] : [];
	});
}

let problems = 0;
let formulas = 0;
for (const f of files(dir)) {
	const md = readFileSync(f, 'utf8');
	for (const p of extractMath(md).placeholders) {
		formulas++;
		const latex = expressionToLatex(p.expression, p.syntax, cfg);
		const issues: string[] = [];
		if (latex.includes('textcolor{red}')) issues.push(`ERREUR ${latex.slice(0, 90)}`);
		if (/(?:^|[^\\a-zA-Z])([a-z] ){3,}[a-z](?![a-zA-Z])/.test(latex))
			issues.push(`LETTRES ${latex.slice(0, 70)}`);
		if (p.syntax === 'custom' && factorielleLueDifferent(p.expression))
			issues.push('LU « DIFFÉRENT DE » : espace avant le = d’une factorielle, ou avant != pour ≠');
		if (/\\unit\{/.test(latex)) issues.push('UNIT');
		else {
			const inconnues = commandesInconnues(latex);
			if (inconnues.length) issues.push(`COMMANDE INCONNUE ${inconnues.join(', ')}`);
		}
		if (issues.length) {
			problems++;
			console.log(
				`${f.replace(dir, '')}  ${JSON.stringify(p.expression).slice(0, 60)}  → ${issues.join(' | ')}`
			);
		}
	}
	const arbre = parseMarkdown(md).children;
	for (const message of problemesDeBlocs(arbre)) {
		problems++;
		console.log(`${f.replace(dir, '')}  ${message}`);
	}
	for (const bloc of blocs(arbre)) {
		const messages = blocMessages(bloc);
		if (messages.length) {
			problems++;
			console.log(`${f.replace(dir, '')}  ${bloc.type.toUpperCase()} : ${messages.join(' | ')}`);
		}
	}
	const greek = findBareGreekNames(md);
	if (greek.length) {
		problems++;
		console.log(`${f.replace(dir, '')}  GREC SANS ANTISLASH : ${greek.join(', ')}`);
	}
}
console.log(`\n${formulas} formules vérifiées, ${problems} problème(s).`);
if (problems > 0) process.exitCode = 1;
