/**
 * Liste blanche des réponses d'élève contre tout le corpus du dépôt — corps commun
 * ===============================================================================
 *
 * Aucune réponse attendue réelle ne doit être abîmée par `neutralizeStudentLatex` : chaque
 * variation de chaque modèle (relus, écrits et de référence), six tirages, plus les réponses
 * des specs de test.
 *
 * Le corpus est découpé en `PARTS` fichiers de test (`student-answer-safety.corpus-part<N>.test.ts`),
 * de `CHUNKS_PER_PART` paquets chacun. Dans un seul fichier, les 12 paquets se suivaient dans
 * un seul processus : 182 s sur la CI de la v0.168.0, 320 s sur celle de #4446, et un shard ne
 * peut pas finir avant son fichier le plus long. En fichiers séparés, vitest les lance en
 * parallèle et `scripts/lib/shards-equilibres.ts` les répartit entre les shards.
 * Chaque morceau écrit `scripts/questions` en clair : c'est ainsi que la CI d'une PR de
 * contenu le retrouve (scripts/ci-tests-contenu.sh).
 *
 * @module questions/__tests__/student-answer-safety-corpus
 */

import { readdirSync, readFileSync, statSync } from 'node:fs';
import { join, relative } from 'node:path';
import { describe, it, expect } from 'vitest';
import { draftTemplate, parseReviewFile } from '#lib/questions/review/review-file.ts';
import { REAL_TEMPLATES } from '#lib/server/validation/__tests__/fixtures/real-templates.ts';
import { generateInstance } from '../generator/instance-generator.ts';
import { parseResolutionAnswer } from '../resolution/resolution-lines.ts';
import { neutralizeStudentLatex } from '../student-answer-safety.ts';
import type { QuestionTemplate } from '../types.ts';

/** Fichiers de test du corpus */
export const PARTS = 4;
/**
 * Paquets par fichier, un test chacun (T51) : tirer six fois chaque variation des ~7 000
 * modèles prend ~50 s sur un poste, plus de 300 s sur une CI chargée en un seul test.
 */
const CHUNKS_PER_PART = 3;

const RELECTURE_DIR = join(process.cwd(), 'data/relecture');
const SEEDS = [0, 1, 2, 3, 4, 5];

function jsonFiles(dir: string): string[] {
	return readdirSync(dir).flatMap((name) => {
		const path = join(dir, name);
		if (statSync(path).isDirectory()) return jsonFiles(path);
		return name.endsWith('.json') ? [path] : [];
	});
}

function loadTemplates(scriptsDir: string): QuestionTemplate[] {
	const reviewed = jsonFiles(RELECTURE_DIR).flatMap((path) => {
		const source = relative(process.cwd(), path);
		const template = draftTemplate(
			parseReviewFile(JSON.parse(readFileSync(path, 'utf-8')), source)
		);
		return template ? [template] : [];
	});
	const written = jsonFiles(scriptsDir).map((path) => {
		const raw = JSON.parse(readFileSync(path, 'utf-8')) as QuestionTemplate;
		return { ...raw, id: raw.id ?? relative(process.cwd(), path) };
	});
	return [...reviewed, ...written, ...Object.values(REAL_TEMPLATES)];
}

/** Réponses attendues (modèle, instance, LaTeX) et réponses des specs */
function expectedAnswers(template: QuestionTemplate): string[] {
	const answers: string[] = [];
	for (const variation of template.variations ?? []) {
		for (const blank of variation.blanks ?? []) answers.push(String(blank.expectedAnswer ?? ''));
		const single: QuestionTemplate = { ...template, variations: [variation] };
		for (const seed of SEEDS) {
			const result = generateInstance(single, seed);
			if (!result.success) continue;
			for (const blank of result.instance.blanks ?? []) {
				// Programme Python : jamais lu comme du LaTeX (code affiché tel quel par le corrigé)
				if (blank.construire === 'python') continue;
				answers.push(blank.expectedAnswer, blank.expectedAnswerLatex ?? '');
			}
		}
	}
	// Case « résolution » : ses lignes, séparées par `\\`, sont neutralisées une à une
	// (`resolutionStudentLatex`, corrigé)
	for (const spec of template.testSpecs ?? []) {
		const blanks = template.variations?.[spec.variationIndex ?? 0]?.blanks ?? [];
		(spec.answers ?? []).forEach((answer, k) => {
			if (blanks[k]?.answerKind === 'resolution') answers.push(...parseResolutionAnswer(answer));
			else answers.push(answer);
		});
	}
	return answers.filter((answer) => answer.trim() !== '');
}

/** Seule transformation admise : un `%` nu devient `\%` (même affichage, plus de commentaire) */
export function changedByNeutralizing(answers: readonly string[]): string[] {
	const withEscapedPercent = (a: string) => a.replace(/(?<!\\)%/g, '\\%');
	return [...new Set(answers)].filter((a) => neutralizeStudentLatex(a) !== withEscapedPercent(a));
}

/**
 * Les tests du morceau `part` (1 à `PARTS`). `scriptsDir` : le dossier des modèles écrits,
 * passé en clair par chaque fichier de test.
 */
export function describeSafetyCorpusPart(part: number, scriptsDir: string): void {
	const templates = loadTemplates(join(process.cwd(), scriptsDir));
	const total = PARTS * CHUNKS_PER_PART;
	const chunks = Array.from({ length: CHUNKS_PER_PART }, (_, c) => {
		const k = (part - 1) * CHUNKS_PER_PART + c;
		return { k: k + 1, templates: templates.filter((_, i) => i % total === k) };
	});

	describe(`liste blanche : aucune écriture légitime abîmée (corpus ${part}/${PARTS})`, () => {
		it('le corpus est bien lu (modèles relus, écrits et de référence)', () => {
			// ~7 200 modèles le 2026-12-20 : une lecture qui en perdrait la moitié se voit
			expect(templates.length).toBeGreaterThan(6_000);
		});

		it.each(chunks)(
			`chaque réponse attendue réelle passe inchangée (paquet $k/${total})`,
			({ templates: chunk }) => {
				const answers = chunk.flatMap(expectedAnswers);
				expect(answers.length).toBeGreaterThan(1_000);
				expect(changedByNeutralizing(answers)).toEqual([]);
			},
			120_000
		);
	});
}
