/**
 * Question « grille à rayer » (bloc ```rayer + `rayer: oui`, chantier `comptes-mere-ubu` ;
 * journal `docs/archive/wip/comptes-mere-ubu-progress.md`)
 *
 * Une case par bloc ; le générateur pose une graine dans le bloc (chaque instance a sa grille) ;
 * réponse attendue = les nombres, les totaux et la solution (JSON), jamais écrite dans le
 * modèle ; les cases rayées de l'élève sont jugées sur les totaux.
 */

import { describe, it, expect } from 'vitest';
import { generateInstance } from '../instance-generator';
import { assignBlankIndices } from '../assign-blank-indices';
import { validateTemplate } from '../../validators/template-validator';
import type { QuestionTemplate, QuestionVariation } from '../../types';
import { templateMarkdown } from '#lib/ubumark/index.ts';
import { isBlankValueCorrect, validateAnswer } from '#lib/utils/answer-validator.ts';
import { buildSimpleCorrection, EMPTY_RAYER_TEXT } from '../../simple-correction';
import { toPublicQuestion } from '../../public-question';
import { findUnmaskedAnswers } from '../../masked-statement';
import { parseRayerContent } from '#lib/ubumark/parser/rayer-parser.ts';
import {
	casesRayees,
	ecrireRayees,
	readExpectedRayerAnswer
} from '#lib/ubumark/utils/rayer-answer.ts';

function template(variation: Omit<QuestionVariation, 'statement'> & { statement: string }) {
	return {
		id: 'test-rayer',
		title: 'Grille à rayer des relatifs',
		status: 'draft',
		variations: [{ ...variation, statement: templateMarkdown(variation.statement) }],
		grades: ['5'],
		level: 1
	} as QuestionTemplate;
}

const rayer = (...body: string[]) => ['```rayer', ...body, '```'].join('\n');
const GRILLE = ['grille: 4 x 4', 'nombres: relatifs de -9 à 9'];
const RAYER = [...GRILLE, 'rayer: oui'];
const ENONCE = `Raye des nombres pour que chaque ligne et chaque colonne donne son total.\n\n${rayer(...RAYER)}`;

function generate(t: QuestionTemplate, seed = 42) {
	const result = generateInstance(t, seed);
	if (!result.success) throw new Error(result.errors.join(' ; '));
	return result.instance;
}

function generationErrors(t: QuestionTemplate): string {
	const result = generateInstance(t, 42);
	expect(result.success).toBe(false);
	return result.success ? '' : result.errors.join(' ; ');
}

/** Le bloc de l'énoncé d'une instance, analysé */
function blocDe(statement: string) {
	return parseRayerContent(statement.split('```rayer\n')[1].split('\n```')[0]);
}

describe('assignBlankIndices — grille à rayer', () => {
	it('une case texte, `case:` posée dans le bloc', () => {
		const result = assignBlankIndices(rayer(...RAYER));
		expect(result.totalBlanks).toBe(1);
		expect(result.blankTypes).toEqual(['text']);
		expect(result.statement).toBe(rayer('case: 0', ...RAYER));
		expect(result.buildBlanks).toEqual({
			0: { kind: 'rayer', source: RAYER.join('\n') }
		});
	});

	it('grille d’affichage (sans rayer) : aucune case', () => {
		expect(assignBlankIndices(rayer(...GRILLE)).totalBlanks).toBe(0);
	});

	it('bloc dans une liste : pas de case, signalé', () => {
		const statement = [
			'- Raye des nombres :',
			'',
			'  ```rayer',
			...RAYER.map((l) => `  ${l}`),
			'  ```'
		].join('\n');
		const result = assignBlankIndices(statement);
		expect(result.totalBlanks).toBe(0);
		expect(result.buildErrors?.join(' ')).toMatch(/Une grille à rayer doit être au premier niveau/);
	});

	it('grille à rayer comme option d’un bloc choix : refusée', () => {
		const option = ['- ```rayer', ...RAYER.map((l) => `  ${l}`), '  ```'];
		const result = assignBlankIndices(['````choix', ...option, '- non', '````'].join('\n'));
		expect(result.choiceErrors?.join(' ')).toMatch(/premier niveau/);
	});
});

describe('grille à rayer : la case et sa réponse', () => {
	it('graine posée dans le bloc, réponse = les nombres, les totaux et la solution', () => {
		const instance = generate(template({ statement: ENONCE }));
		const node = blocDe(instance.statement);
		expect(node.errors).toEqual([]);
		expect(node.source).toMatch(/^graine: \d+$/m);
		const blank = instance.blanks![0];
		expect([blank.type, blank.construire]).toEqual(['text', 'rayer']);
		const lu = readExpectedRayerAnswer(blank.expectedAnswer);
		// La grille du juge est celle que l'élève voit
		expect(lu?.valeurs).toEqual(node.spec?.valeurs);
		expect(lu?.lignes).toEqual(node.spec?.totauxLignes);
		// `expectedAnswerLatex` est une réponse juste (contrat commun, rejoué par check-template)
		expect(blank.expectedAnswerLatex).toBe(ecrireRayees(casesRayees(node.spec!.rayees)));
	});

	it('deux graines, deux grilles ; même graine, la même', () => {
		const t = template({ statement: ENONCE });
		expect(generate(t, 1).statement).not.toBe(generate(t, 2).statement);
		expect(generate(t, 1).statement).toBe(generate(t, 1).statement);
	});

	it('la solution est juste ; une case de trop, faux et dit quelles lignes', () => {
		const instance = generate(template({ statement: ENONCE }));
		const solution = casesRayees(blocDe(instance.statement).spec!.rayees);
		const juste = ecrireRayees(solution);
		expect(validateAnswer([juste], instance, [juste]).status).toBe('correct');
		expect(isBlankValueCorrect(juste, instance.blanks![0], instance)).toBe(true);
		const moins = ecrireRayees(solution.slice(1));
		expect(validateAnswer([moins], instance, [moins]).feedback).toMatch(
			/ne donnent pas leur total/
		);
		expect(validateAnswer([''], instance, ['']).isCorrect).toBe(false);
	});

	it('variables dans le bloc (taille tirée)', () => {
		const t = template({
			statement: rayer('grille: {{c}} x 4', 'nombres: entiers', 'rayer: oui'),
			variables: [{ name: 'c', expression: '3..6' }]
		});
		for (let seed = 0; seed < 5; seed++) {
			expect(blocDe(generate(t, seed).statement).errors).toEqual([]);
		}
	});

	it('bloc mal écrit : refusé au prof', () => {
		expect(
			generationErrors(template({ statement: rayer('nombres: entiers', 'rayer: oui') }))
		).toMatch(/Case 1 \(grille à rayer\).*il manque la ligne grille/);
	});

	it('`case:` écrite par le prof : refusée', () => {
		expect(generationErrors(template({ statement: rayer('case: 0', ...RAYER) }))).toMatch(
			/case: est posée automatiquement/
		);
	});

	it('réponse écrite dans blanks[] pour la case : refusée', () => {
		expect(
			generationErrors(template({ statement: rayer(...RAYER), blanks: [{ expectedAnswer: 'x' }] }))
		).toMatch(/Case 1.*cases à rayer/);
	});

	it('le validateur de modèle accepte une question sans blanks[] à grille à rayer', () => {
		const errors = validateTemplate(template({ statement: rayer(...RAYER) }));
		expect(errors.join(' ')).not.toMatch(/requires blanks/);
	});

	it('copie corrigée : une ligne pour le bloc ; rien de rayé, « aucune case rayée »', () => {
		const instance = generate(template({ statement: ENONCE }));
		const builds = buildSimpleCorrection(instance, { values: ['1,1'] }).lines.filter(
			(l) => l.kind === 'build'
		);
		expect(builds).toHaveLength(1);
		expect(builds[0]).toMatchObject({ kind: 'build', buildKind: 'rayer' });
		const { lines } = buildSimpleCorrection(instance, { values: [''] });
		expect(JSON.stringify(lines)).toContain(EMPTY_RAYER_TEXT);
	});
});

describe('évaluation notée', () => {
	it('l’énoncé envoyé garde la grille et sa graine (le juge et l’écran voient la même)', () => {
		const full = generate(template({ statement: ENONCE }));
		const { statement } = toPublicQuestion(full, { position: 0, delaySeconds: 20 });
		const node = blocDe(statement);
		expect(node.errors).toEqual([]);
		expect(node.caseIndex).toBe(0);
		expect(findUnmaskedAnswers(statement)).toEqual([]);
	});
});
