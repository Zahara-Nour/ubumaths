/**
 * Garde de complexité (Q58) contre tout le corpus du dépôt — corps commun
 * =======================================================================
 *
 * Aucune réponse légitime ne doit être refusée par `isAnswerTooComplex` :
 * - réponses ATTENDUES : chaque variation de chaque modèle, plusieurs tirages ;
 * - réponses des SPECS de test (justes ou non : un élève peut les écrire).
 *
 * Sources : `data/relecture/<lot>/*.json` (632 questions relues, instantané de la
 * base) et les modèles écrits depuis (dossier passé par chaque morceau). Les cases
 * « intervalles » ont leur propre garde et ne passent pas par celle-ci.
 *
 * Le corpus est découpé en `PARTS` morceaux (`answer-complexity-corpus-part<N>.test.ts`),
 * un modèle sur `PARTS` chacun : un seul test sur tout le corpus dépassait sa limite de
 * 300 s sur la CI. La marge (×3) se vérifie dans chaque morceau, donc sur le maximum de
 * tout le corpus. Chaque morceau écrit `scripts/questions` en clair : c'est ainsi que la
 * CI d'une PR de contenu le retrouve (scripts/ci-tests-contenu.sh).
 *
 * Le test affiche le maximum observé de chaque mesure : les limites de
 * `ANSWER_COMPLEXITY_LIMITS` en gardent au moins trois fois la marge (pour
 * l'exposant, sur sa valeur : 4 chiffres admis, 2 observés).
 *
 * @module questions/__tests__/answer-complexity-corpus
 */

import { readdirSync, readFileSync, statSync } from 'node:fs';
import { join, relative } from 'node:path';
import { describe, it, expect } from 'vitest';
import { draftTemplate, parseReviewFile } from '#lib/questions/review/review-file.ts';
import { generateInstance } from '../generator/instance-generator.ts';
import {
	ANSWER_COMPLEXITY_LIMITS,
	isAnswerTooComplex,
	measureAnswerComplexity,
	type AnswerComplexity
} from '../answer-complexity.ts';
import type { QuestionTemplate } from '../types.ts';

// Constantes
const RELECTURE_DIR = join(process.cwd(), 'data/relecture');
/** Tirages par variation */
const SEEDS = [0, 1, 2, 3, 4, 5, 6, 7];
/** Garde contre un corpus vide ou déplacé */
export const MINIMUM_TEMPLATES = 650;
/**
 * Nombre de morceaux. Chaque morceau est un fichier de test, avec sa propre limite de
 * temps : le corpus entier dépassait 300 s sur la CI (3 385 modèles, 2026-12-01).
 */
export const PARTS = 8;
/** Réponses minimum mesurées par morceau (garde contre un morceau vide) */
const MINIMUM_ANSWERS_PER_PART = 600;
const MARGIN = 3;

// Functions
function jsonFiles(dir: string): string[] {
	return readdirSync(dir).flatMap((name) => {
		const path = join(dir, name);
		if (statSync(path).isDirectory()) return jsonFiles(path);
		return name.endsWith('.json') ? [path] : [];
	});
}

/** Tout le corpus, trié par chemin (le découpage en morceaux doit être stable). */
export function loadCorpus(scriptsDir: string): { source: string; template: QuestionTemplate }[] {
	const reviewed = jsonFiles(RELECTURE_DIR).flatMap((path) => {
		const source = relative(process.cwd(), path);
		const template = draftTemplate(
			parseReviewFile(JSON.parse(readFileSync(path, 'utf-8')), source)
		);
		return template ? [{ source, template }] : [];
	});
	const written = jsonFiles(join(process.cwd(), scriptsDir)).map((path) => {
		const source = relative(process.cwd(), path);
		// Modèle brut, comme le lit `pnpm question:specs --file`
		const raw = JSON.parse(readFileSync(path, 'utf-8')) as QuestionTemplate;
		return { source, template: { ...raw, id: raw.id ?? source } };
	});
	return [...reviewed, ...written].sort((a, b) =>
		a.source < b.source ? -1 : a.source > b.source ? 1 : 0
	);
}

/** Toutes les réponses écrites que la garde verra pour ce modèle */
function answersOf(template: QuestionTemplate): string[] {
	const answers: string[] = [];
	for (const variation of template.variations) {
		const single: QuestionTemplate = { ...template, variations: [variation] };
		for (const seed of SEEDS) {
			const result = generateInstance(single, seed);
			if (!result.success) continue;
			for (const blank of result.instance.blanks ?? []) {
				// Grille à rayer ou à traverser : l'attendu est le JSON de la grille (et sa solution),
				// que l'élève n'écrit jamais ; sa réponse (cases rayées, chemin) est mesurée par les specs
				if (
					blank.answerKind !== 'intervalles' &&
					!isProgramBlank(blank) &&
					blank.construire !== 'motif' &&
					blank.construire !== 'rayer' &&
					blank.construire !== 'traverser'
				) {
					answers.push(blank.expectedAnswer);
				}
			}
		}
	}
	for (const spec of template.testSpecs ?? []) {
		if (isJudgedBeforeGuard(template, spec.variationIndex)) continue;
		answers.push(...(spec.answers ?? []));
	}
	return answers.filter((answer) => answer.trim() !== '');
}

/**
 * Variation dont la réponse ne passe pas par la garde en prod (`validateSingleBlank` la juge
 * avant), donc ses specs non plus :
 * - à colorier (```partage + `colorier:`) : rangs coloriés, `1, 2, …, 137` ; sinon 1,37 sur deux
 *   grilles (137 rangs) ne pourrait pas avoir de spec juste ;
 * - figure à compléter (```figure-a-completer, `blank.construction`) : tracé en coordonnées
 *   pleine précision, qu'une bissectrice construite (trois cercles et une droite) porte à
 *   plus de 250 caractères (lot 11a de la 6e) ;
 * - programme tortue ou de calcul (```tortue, ```calcul) : programme en notation texte, rejoué
 *   par son interpréteur et borné par `LONGUEUR_MAX_PROGRAMME` ; un programme de quatre étapes
 *   dépasse 150 caractères (lot 11 de la 5e) ;
 * - code de robot (```robot + `produire: oui`) : rejoué sur la scène, 15 instructions au plus
 *   (« avance de 9, » × 15 dépasse 150 caractères) ;
 * - programme Python (```python-a-ecrire) : jugé dans le navigateur, son verdict est lu avant
 *   la garde (`pythonAnswerVerdict`) ; une fonction de cinq lignes dépasse 80 caractères (lot 1
 *   des programmes de la 2de).
 * - formule de tableur (```tableur) : recalculée par le calculateur du bloc avant la garde
 *   (`isTableurAnswerCorrect`) ; l'attendu est le JSON de la feuille, en-têtes compris, qui
 *   dépasse 150 caractères dès quatre colonnes (premier modèle : idees-6e-informatique).
 * - motif à continuer (```motif) : grille fine de l'élève, `0`/`1`, jugée par
 *   `isMotifAnswerCorrect` ; une étape de 4 colonnes de carrés d'allumettes dans sa grille
 *   (13 × 13 places) dépasse 180 caractères (chantier motifs-construire).
 */
function isJudgedBeforeGuard(
	template: QuestionTemplate,
	variationIndex: number | undefined
): boolean {
	const variation = template.variations[variationIndex ?? 0];
	if (!variation) return false;
	const result = generateInstance({ ...template, variations: [variation] }, 0);
	return (
		result.success &&
		(result.instance.blanks ?? []).some(
			(b) =>
				b.construire === 'partage' ||
				b.construire === 'motif' ||
				b.construction ||
				isProgramBlank(b)
		)
	);
}

/** Case programme (tortue, calcul, robot, Python, tableur) : jugée par son interpréteur, avant la garde */
function isProgramBlank(blank: { construire?: string }): boolean {
	return (
		blank.construire === 'tortue' ||
		blank.construire === 'calcul' ||
		blank.construire === 'robot' ||
		blank.construire === 'python' ||
		blank.construire === 'tableur'
	);
}

/**
 * Un morceau du corpus : les modèles de rang `part - 1`, `part - 1 + PARTS`, … (1 ≤ part ≤ PARTS).
 */
export function describeCorpusPart(part: number, scriptsDir: string): void {
	describe(`garde de complexité — corpus du dépôt, morceau ${part}/${PARTS}`, () => {
		const corpus = loadCorpus(scriptsDir).filter((_, i) => i % PARTS === part - 1);

		it('ne refuse aucune réponse attendue ni aucune réponse de spec', () => {
			const refused: string[] = [];
			const max: AnswerComplexity = { length: 0, depth: 0, exponentDigits: 0 };
			const witness: Record<keyof AnswerComplexity, string> = {
				length: '',
				depth: '',
				exponentDigits: ''
			};
			let count = 0;
			for (const { source, template } of corpus) {
				for (const answer of answersOf(template)) {
					count++;
					const measure = measureAnswerComplexity(answer);
					for (const key of Object.keys(max) as (keyof AnswerComplexity)[]) {
						if (measure[key] > max[key]) {
							max[key] = measure[key];
							witness[key] = `${source} : ${answer}`;
						}
					}
					if (isAnswerTooComplex(answer)) refused.push(`${source} : ${answer}`);
				}
			}
			console.log(
				`morceau ${part}/${PARTS} : ${corpus.length} modèles, ${count} réponses mesurées ; maximum observé`,
				max,
				witness
			);

			expect(count).toBeGreaterThan(MINIMUM_ANSWERS_PER_PART);
			expect(refused).toEqual([]);
			// Marge ≥ ×3 sur chaque mesure
			expect(ANSWER_COMPLEXITY_LIMITS.length).toBeGreaterThanOrEqual(MARGIN * max.length);
			expect(ANSWER_COMPLEXITY_LIMITS.depth).toBeGreaterThanOrEqual(MARGIN * max.depth);
			// Exposant : marge prise sur sa VALEUR (×3 sur le nombre de chiffres laisserait
			// passer des exposants à 6 chiffres, de l'ordre de 500 ms chacun)
			expect(10 ** ANSWER_COMPLEXITY_LIMITS.exponentDigits).toBeGreaterThanOrEqual(
				MARGIN * 10 ** max.exponentDigits
			);
		}, 300_000);
	});
}
