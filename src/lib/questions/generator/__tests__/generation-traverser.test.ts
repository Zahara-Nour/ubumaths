/**
 * Question « grille à traverser » (bloc ```traverser + `traverser: oui`, chantier `peages` ;
 * journal `docs/wip/peages-progress.md`)
 *
 * Une case par bloc ; le générateur pose une graine dans le bloc (chaque instance a sa grille) ;
 * réponse attendue = la grille et le bon chemin (JSON), jamais écrite dans le modèle ; le
 * calcul du chemin de l'élève est refait.
 */

import { describe, it, expect } from 'vitest';
import { generateInstance } from '../instance-generator';
import { assignBlankIndices } from '../assign-blank-indices';
import { validateTemplate } from '../../validators/template-validator';
import type { QuestionTemplate, QuestionVariation } from '../../types';
import { templateMarkdown } from '#lib/ubumark/index.ts';
import { isBlankValueCorrect, validateAnswer } from '#lib/utils/answer-validator.ts';
import { buildSimpleCorrection, EMPTY_PATH_TEXT } from '../../simple-correction';
import { toPublicQuestion } from '../../public-question';
import { findUnmaskedAnswers } from '../../masked-statement';
import { parseTraverserContent } from '#lib/ubumark/parser/traverser-parser.ts';
import { ecrireChemin } from '#lib/ubumark/utils/labyrinthe-answer.ts';
import { readExpectedTraverserAnswer } from '#lib/ubumark/utils/traverser-answer.ts';

function template(variation: Omit<QuestionVariation, 'statement'> & { statement: string }) {
	return {
		id: 'test-traverser',
		title: 'Grille à traverser',
		status: 'draft',
		variations: [{ ...variation, statement: templateMarkdown(variation.statement) }],
		grades: ['5'],
		level: 1
	} as QuestionTemplate;
}

const traverser = (...body: string[]) => ['```traverser', ...body, '```'].join('\n');
const GRILLE = ['grille: 3 x 3', 'contrôles: comparaison'];
const TRAVERSER = [...GRILLE, 'traverser: oui'];
const ENONCE = `Trouve le chemin.\n\n${traverser(...TRAVERSER)}`;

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
	return parseTraverserContent(statement.split('```traverser\n')[1].split('\n```')[0]);
}

describe('assignBlankIndices — grille à traverser', () => {
	it('une case texte, `case:` posée dans le bloc', () => {
		const result = assignBlankIndices(traverser(...TRAVERSER));
		expect(result.totalBlanks).toBe(1);
		expect(result.blankTypes).toEqual(['text']);
		expect(result.statement).toBe(traverser('case: 0', ...TRAVERSER));
		expect(result.buildBlanks).toEqual({
			0: { kind: 'traverser', source: TRAVERSER.join('\n') }
		});
	});

	it('grille d’affichage (sans traverser) : aucune case', () => {
		expect(assignBlankIndices(traverser(...GRILLE)).totalBlanks).toBe(0);
	});

	it('bloc dans une liste : pas de case, signalé', () => {
		const statement = [
			'- Trouve le chemin :',
			'',
			'  ```traverser',
			...TRAVERSER.map((l) => `  ${l}`),
			'  ```'
		].join('\n');
		const result = assignBlankIndices(statement);
		expect(result.totalBlanks).toBe(0);
		expect(result.buildErrors?.join(' ')).toMatch(
			/Une grille à traverser doit être au premier niveau/
		);
	});

	it('grille à traverser comme option d’un bloc choix : refusée', () => {
		const option = ['- ```traverser', ...TRAVERSER.map((l) => `  ${l}`), '  ```'];
		const result = assignBlankIndices(['````choix', ...option, '- non', '````'].join('\n'));
		expect(result.choiceErrors?.join(' ')).toMatch(/premier niveau/);
	});
});

describe('grille à traverser : la case et sa réponse', () => {
	it('graine posée dans le bloc, réponse = la grille et le bon chemin', () => {
		const instance = generate(template({ statement: ENONCE }));
		const node = blocDe(instance.statement);
		expect(node.errors).toEqual([]);
		expect(node.source).toMatch(/^graine: \d+$/m);
		const blank = instance.blanks![0];
		expect([blank.type, blank.construire]).toEqual(['text', 'traverser']);
		const lu = readExpectedTraverserAnswer(blank.expectedAnswer);
		// La grille du juge est celle que l'élève voit
		expect(lu?.cases).toEqual(node.spec?.cases);
		expect([lu?.depart, lu?.cible]).toEqual([node.spec?.depart, node.spec?.cible]);
		// `expectedAnswerLatex` est une réponse juste (contrat commun, rejoué par check-template)
		expect(blank.expectedAnswerLatex).toBe(ecrireChemin(node.spec!.chemin));
	});

	it('deux graines, deux grilles ; même graine, la même', () => {
		const t = template({ statement: ENONCE });
		expect(generate(t, 1).statement).not.toBe(generate(t, 2).statement);
		expect(generate(t, 1).statement).toBe(generate(t, 1).statement);
	});

	it('la solution est juste ; une case de moins, faux et dit pourquoi', () => {
		const instance = generate(template({ statement: ENONCE }));
		const solution = blocDe(instance.statement).spec!.chemin;
		const juste = ecrireChemin(solution);
		expect(validateAnswer([juste], instance, [juste]).status).toBe('correct');
		expect(isBlankValueCorrect(juste, instance.blanks![0], instance)).toBe(true);
		const moins = ecrireChemin(solution.slice(0, -1));
		expect(validateAnswer([moins], instance, [moins]).feedback).toMatch(/n’arrive pas à la sortie/);
		expect(validateAnswer([''], instance, ['']).isCorrect).toBe(false);
	});

	it('variables dans le bloc (taille tirée)', () => {
		const t = template({
			statement: traverser('grille: {{c}} x 3', 'opérations: +, −', 'traverser: oui'),
			variables: [{ name: 'c', expression: '2..4' }]
		});
		for (let seed = 0; seed < 5; seed++) {
			expect(blocDe(generate(t, seed).statement).errors).toEqual([]);
		}
	});

	it('bloc mal écrit : refusé au prof', () => {
		expect(
			generationErrors(template({ statement: traverser('opérations: +, −', 'traverser: oui') }))
		).toMatch(/Case 1 \(grille à traverser\).*il manque la ligne grille/);
	});

	it('`case:` écrite par le prof : refusée', () => {
		expect(generationErrors(template({ statement: traverser('case: 0', ...TRAVERSER) }))).toMatch(
			/case: est posée automatiquement/
		);
	});

	it('réponse écrite dans blanks[] pour la case : refusée', () => {
		expect(
			generationErrors(
				template({ statement: traverser(...TRAVERSER), blanks: [{ expectedAnswer: 'x' }] })
			)
		).toMatch(/Case 1.*chemin de la grille/);
	});

	it('le validateur de modèle accepte une question sans blanks[] à grille à traverser', () => {
		const errors = validateTemplate(template({ statement: traverser(...TRAVERSER) }));
		expect(errors.join(' ')).not.toMatch(/requires blanks/);
	});

	it('copie corrigée : une ligne pour le bloc ; rien de tracé, « aucun chemin »', () => {
		const instance = generate(template({ statement: ENONCE }));
		const builds = buildSimpleCorrection(instance, { values: ['1,1'] }).lines.filter(
			(l) => l.kind === 'build'
		);
		expect(builds).toHaveLength(1);
		expect(builds[0]).toMatchObject({ kind: 'build', buildKind: 'traverser' });
		const { lines } = buildSimpleCorrection(instance, { values: [''] });
		expect(JSON.stringify(lines)).toContain(EMPTY_PATH_TEXT);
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
