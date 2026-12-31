/**
 * Sonde : un modèle refuse-t-il une réponse juste écrite autrement ?
 * ==================================================================
 *
 * Pour chaque variation, tire des instances, écrit la réponse attendue autrement
 * (`scripts/lib/autres-ecritures.ts`), vérifie que la valeur est la même, et soumet le résultat au
 * vrai juge. Une ligne par modèle, variation et genre d'écriture refusée. Lit les FICHIERS du
 * dépôt, pas la base ; n'écrit rien.
 *
 *   pnpm tsx scripts/questions/sonde-ecritures.ts --dir scripts/questions/<lot>
 *   pnpm tsx scripts/questions/sonde-ecritures.ts --chapitre scripts/objectifs/chapitres/<f>.json
 *   … --chapitres                 # tous les fichiers d'objectifs
 *   … --part 1/4                  # un quart du travail, pour lancer quatre sondes à la fois
 *   … --json <fichier>            # le détail, à relire
 *
 * « énoncé à lire » : il parle de la forme (« fraction irréductible »), le refus est peut-être
 * voulu. Règle (David, 2026-12-31) : énoncé sans forme imposée → `acceptDecimal`.
 * Code de sortie : 0 si aucun refus, 1 sinon, 2 si la commande est mal écrite.
 */

import { globSync, readFileSync, writeFileSync } from 'node:fs';
import { parseLatex } from '#lib/mathAST/index.ts';
import { evaluateNodeToApproximatedNumber } from '#lib/mathAST/eval/evaluate.ts';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import { validateAnswer } from '#lib/utils/answer-validator.ts';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import { autresEcritures, nettoyer, parleDeForme } from '../lib/autres-ecritures';
import { valeurArgument } from '../lib/lot-questions';

const TIRAGES = 12;
const ECART_MAX = 1e-9;

interface Refus {
	id: string;
	titre: string;
	fichier: string;
	variation: number;
	genre: string;
	attendue: string;
	ecrite: string;
	statut: string;
	formeALire: boolean;
	enonce: string;
	/** Valeurs du tirage et réponses, pour en faire une spec */
	valeurs: Record<string, string>;
	reponses: string[];
}

type Modele = QuestionTemplate & { id: string; title: string };

const lireJson = (fichier: string): unknown => JSON.parse(readFileSync(fichier, 'utf8'));

/**
 * Les modèles du dépôt, par identifiant. Un modèle retouché a plusieurs copies : on garde celle
 * qui a le plus de variations (une variation publiée n'est jamais retirée), sans être sûr que
 * c'est l'état de la prod ; `migration-contenu.ts` le vérifie avant d'écrire.
 */
function lireModeles(motif: string): Map<string, { fichier: string; modele: Modele }> {
	const modeles = new Map<string, { fichier: string; modele: Modele }>();
	for (const fichier of globSync(motif)) {
		const lu = lireJson(fichier) as Partial<Modele> | null;
		if (lu && Array.isArray(lu.variations)) {
			const cle = lu.id ?? fichier;
			const connu = modeles.get(cle)?.modele.variations.length ?? 0;
			if (lu.variations.length >= connu) modeles.set(cle, { fichier, modele: lu as Modele });
		}
	}
	return modeles;
}

function idsDesChapitres(motif: string): Set<string> {
	const ids = new Set<string>();
	for (const fichier of globSync(motif)) {
		const { objectifs } = lireJson(fichier) as {
			objectifs: { entrainer: { templateId: string }[]; tester: { templateId: string }[] }[];
		};
		for (const o of objectifs) for (const m of [...o.entrainer, ...o.tester]) ids.add(m.templateId);
	}
	return ids;
}

function memeValeur(a: string, b: string): boolean {
	try {
		const [x, y] = [a, b].map((l) => evaluateNodeToApproximatedNumber(parseLatex(l)));
		return Math.abs(x - y) < ECART_MAX;
	} catch {
		return false;
	}
}

function sonder(id: string, fichier: string, modele: Modele): { refus: Refus[]; essais: number } {
	const refus = new Map<string, Refus>();
	let essais = 0;
	modele.variations.forEach((variation, v) => {
		for (let graine = 1; graine <= TIRAGES; graine++) {
			const tirage = generateInstance({ ...modele, variations: [variation] }, graine);
			if (!tirage.success) continue;
			const cases = tirage.instance.blanks ?? [];
			const justes = cases.map((c) => c.expectedAnswer);
			cases.forEach((c, i) => {
				// Case à lecture propre (intervalles, vecteur…) ou à forme imposée : hors sujet
				if (c.answerKind !== undefined || c.requiredForm !== undefined) return;
				for (const { genre, latex } of autresEcritures(c.expectedAnswer)) {
					if (refus.has(`${v}|${genre}`) || !memeValeur(latex, nettoyer(c.expectedAnswer)))
						continue;
					const reponses = justes.map((juste, j) => (j === i ? latex : juste));
					essais++;
					const verdict = validateAnswer(reponses, tirage.instance, reponses);
					const statut = verdict.status ?? (verdict.isCorrect ? 'correct' : 'incorrect');
					if (statut === 'correct') continue;
					// Ce n'est l'écriture qui est refusée que si la réponse attendue, elle, passe
					if (!validateAnswer(justes, tirage.instance, justes).isCorrect) continue;
					refus.set(`${v}|${genre}`, {
						id: id.slice(0, 8),
						titre: modele.title,
						fichier,
						variation: v,
						genre,
						attendue: c.expectedAnswer,
						ecrite: latex,
						statut,
						formeALire: parleDeForme(variation.statement, modele.title),
						enonce: variation.statement.replace(/\s+/g, ' '),
						valeurs: Object.fromEntries(
							(tirage.instance.resolvedVariables ?? []).map((x) => [x.name, String(x.value)])
						),
						reponses
					});
				}
			});
		}
	});
	return { refus: [...refus.values()], essais };
}

function main(): number {
	const args = process.argv;
	const dossier = valeurArgument(args, '--dir');
	const chapitre = valeurArgument(args, '--chapitre');
	if (!dossier && !chapitre && !args.includes('--chapitres')) {
		console.error('Usage : sonde-ecritures.ts --dir <lot> | --chapitre <fichier> | --chapitres');
		return 2;
	}
	const modeles = lireModeles(dossier ? `${dossier}/*.json` : 'scripts/questions/**/*.json');
	const ids = dossier
		? [...modeles.keys()]
		: [...idsDesChapitres(chapitre ?? 'scripts/objectifs/chapitres/*.json')];
	const [part, parts] = (valeurArgument(args, '--part') ?? '1/1').split('/').map(Number);
	const miens = ids.sort().filter((_, i) => i % parts === part - 1);
	const refus: Refus[] = [];
	let essais = 0;
	let absents = 0;
	for (const id of miens) {
		const trouve = modeles.get(id);
		if (!trouve) {
			absents++;
			continue;
		}
		const r = sonder(id, trouve.fichier, trouve.modele);
		refus.push(...r.refus);
		essais += r.essais;
	}
	for (const r of refus) {
		console.log(
			`${r.id} v${r.variation} ${r.genre} ${r.statut}${r.formeALire ? ' (énoncé à lire)' : ''} : ${r.ecrite} pour ${r.attendue}`
		);
	}
	const json = valeurArgument(args, '--json');
	if (json) writeFileSync(json, JSON.stringify(refus, null, '\t'));
	const touches = new Set(refus.map((r) => r.id)).size;
	console.log(
		`\n${miens.length} modèles, ${absents} sans fichier dans le dépôt ; ${essais} écritures essayées, ${refus.length} refusées (${touches} modèles)`
	);
	return refus.length > 0 ? 1 : 0;
}

process.exit(main());
