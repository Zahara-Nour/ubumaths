/**
 * Question « formule de tableur » (bloc ```tableur ; chantier `outil-formule-tableur`, journal
 * `docs/archive/wip/outil-formule-tableur-progress.md`)
 *
 * Une case par cellule `?` ; réponse attendue = la cellule, la grille et les formules de
 * l'auteur, jamais écrite dans le modèle ; la formule de l'élève est jugée en la recalculant.
 */

import { describe, it, expect } from 'vitest';
import { generateInstance } from '../instance-generator';
import { assignBlankIndices } from '../assign-blank-indices';
import { validateTemplate } from '../../validators/template-validator';
import type { QuestionTemplate, QuestionVariation } from '../../types';
import { templateMarkdown } from '#lib/ubumark/index.ts';
import { isBlankValueCorrect, validateAnswer } from '#lib/utils/answer-validator.ts';
import { buildSimpleCorrection } from '../../simple-correction';
import { toPublicQuestion } from '../../public-question';
import { findUnmaskedAnswers } from '../../masked-statement';
import { parseTableurContent } from '#lib/ubumark/parser/tableur-parser.ts';
import {
	readExpectedTableurAnswer,
	TABLEUR_AUCUNE_FORMULE
} from '#lib/ubumark/utils/tableur-answer.ts';

function template(variation: Omit<QuestionVariation, 'statement'> & { statement: string }) {
	return {
		id: 'test-tableur',
		title: 'Formule de tableur',
		status: 'draft',
		variations: [{ ...variation, statement: templateMarkdown(variation.statement) }],
		grades: ['5'],
		level: 1
	} as QuestionTemplate;
}

const tableur = (...body: string[]) => ['```tableur', ...body, '```'].join('\n');
const CORPS = ['  | A      | B', '1 | Nombre | Double', '2 | {{n}}  | ?', 'attendu B2: =A2*2'];
const CHAINE = ['  | A | B | C', '1 | 5 | ? | ?', 'attendu B1: =A1+4', 'attendu C1: =B1*3'];
const ENONCE = `Quelle formule taper en B2 ?\n\n${tableur(...CORPS)}`;
const VARIABLES = [{ name: 'n', expression: '3..12' }];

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

describe('assignBlankIndices — formule de tableur', () => {
	it('une case texte par cellule ?, `case:` posée dans le bloc', () => {
		const result = assignBlankIndices(tableur(...CHAINE));
		expect(result.totalBlanks).toBe(2);
		expect(result.blankTypes).toEqual(['text', 'text']);
		expect(result.statement).toBe(tableur('case: 0', ...CHAINE));
	});

	it('bloc dans une liste : pas de case, signalé', () => {
		const statement = [
			'- Formule :',
			'',
			'  ```tableur',
			...CHAINE.map((l) => `  ${l}`),
			'  ```'
		].join('\n');
		const result = assignBlankIndices(statement);
		expect(result.totalBlanks).toBe(0);
		expect(result.buildErrors?.join(' ')).toMatch(
			/Une formule de tableur doit être au premier niveau/
		);
	});
});

describe('formule de tableur : la case et sa réponse', () => {
	it('réponse attendue lisible ; `expectedAnswerLatex` est la formule de l’auteur, jugée juste', () => {
		const t = template({ statement: ENONCE, variables: VARIABLES });
		for (let seed = 0; seed < 5; seed++) {
			const instance = generate(t, seed);
			const blank = instance.blanks![0];
			expect([blank.type, blank.construire]).toEqual(['text', 'tableur']);
			const attendu = readExpectedTableurAnswer(blank.expectedAnswer);
			expect(attendu?.cible).toBe('B2');
			expect(Number(attendu?.cellules.A2)).toBeGreaterThanOrEqual(3);
			expect(blank.expectedAnswerLatex).toBe('=A2*2');
			expect(isBlankValueCorrect(blank.expectedAnswerLatex!, blank, instance)).toBe(true);
		}
	});

	it('une autre formule juste est acceptée ; =14 refusée avec son message', () => {
		const instance = generate(template({ statement: ENONCE, variables: VARIABLES }));
		expect(validateAnswer(['=A2+A2'], instance, ['=A2+A2']).isCorrect).toBe(true);
		const n = Number(readExpectedTableurAnswer(instance.blanks![0].expectedAnswer)?.cellules.A2);
		const constante = `=${2 * n}`;
		const verdict = validateAnswer([constante], instance, [constante]);
		expect(verdict.isCorrect).toBe(false);
		expect(verdict.feedback).toMatch(/Une formule doit utiliser les cellules\.$/);
		expect(validateAnswer([''], instance, ['']).isCorrect).toBe(false);
	});

	it('deux cellules ? : deux cases, chacune jugée seule', () => {
		const instance = generate(template({ statement: tableur(...CHAINE) }));
		expect(instance.blanks?.map((b) => b.expectedAnswerLatex)).toEqual(['=A1+4', '=B1*3']);
		const [b1, c1] = instance.blanks!;
		// B1 fausse ; C1 juste quand même (elle prend la valeur juste de B1)
		expect(isBlankValueCorrect('=A1+5', b1, instance)).toBe(false);
		expect(isBlankValueCorrect('=(A1+4)*3', c1, instance)).toBe(true);
		expect(isBlankValueCorrect('=B1*3', c1, instance)).toBe(true);
		expect(validateAnswer(['=A1+4', '=B1*3'], instance, ['=A1+4', '=B1*3']).isCorrect).toBe(true);
	});

	it('SI avec un seuil et {{n}} petit : jamais refusé, quelle que soit la graine', () => {
		const t = template({
			statement: tableur(
				'  | A    | B',
				'1 | Note | Décision',
				'2 | {{n}} | ?',
				'attendu B2: =SI(A2>=10;"admis";"refusé")'
			),
			variables: [{ name: 'n', expression: '1..9' }]
		});
		for (let seed = 0; seed < 30; seed++) {
			const result = generateInstance(t, seed);
			expect(result.success ? '' : result.errors.join(' ; ')).toBe('');
			if (!result.success) continue;
			const [blank] = result.instance.blanks!;
			expect(isBlankValueCorrect('=SI(A2>=10;"admis";"refusé")', blank, result.instance)).toBe(
				true
			);
			expect(isBlankValueCorrect('=SI(A2>10;"admis";"refusé")', blank, result.instance)).toBe(
				false
			);
		}
	});

	it('bloc mal écrit : refusé au prof', () => {
		expect(
			generationErrors(
				template({ statement: tableur('  | A | B', '1 | 7 | ?', 'attendu B1: =14') })
			)
		).toMatch(/formule de tableur.*donne toujours 14/);
	});

	it('`case:` écrite par le prof : refusée', () => {
		expect(generationErrors(template({ statement: tableur('case: 0', ...CHAINE) }))).toMatch(
			/case: est posée automatiquement/
		);
	});

	it('`attendu B1: ?` écrit dans le modèle : refusé', () => {
		expect(
			generationErrors(template({ statement: tableur('  | A | B', '1 | 7 | ?', 'attendu B1: ?') }))
		).toMatch(/réservé à l’énoncé envoyé pendant une évaluation/);
	});

	it('le validateur de modèle accepte une question sans blanks[] à tableur', () => {
		const errors = validateTemplate(template({ statement: tableur(...CHAINE) }));
		expect(errors.join(' ')).not.toMatch(/requires blanks/);
	});

	it('copie corrigée : une ligne pour le bloc, réponses et attendus des deux cases', () => {
		const instance = generate(template({ statement: tableur(...CHAINE) }));
		const builds = buildSimpleCorrection(instance, { values: ['=A1+4', '=B1*2'] }).lines.filter(
			(l) => l.kind === 'build'
		);
		expect(builds).toHaveLength(1);
		expect(builds[0]).toMatchObject({ kind: 'build', buildKind: 'tableur', status: 'incorrect' });
		const build = builds[0];
		if (build.kind !== 'build') throw new Error('ligne build attendue');
		expect(build.answers?.map((a) => a.status)).toEqual(['correct', 'incorrect']);
		expect(build.expected).toHaveLength(2);
		const { lines } = buildSimpleCorrection(instance, { values: ['', ''] });
		expect(JSON.stringify(lines)).toContain(TABLEUR_AUCUNE_FORMULE);
	});
});

describe('évaluation notée', () => {
	it('l’énoncé envoyé a `attendu B2: ?` : la formule de l’auteur ne part pas', () => {
		const full = generate(template({ statement: ENONCE, variables: VARIABLES }));
		const { statement } = toPublicQuestion(full, { position: 0, delaySeconds: 20 });
		expect(statement).not.toContain('=A2*2');
		const corps = statement.split('```tableur\n')[1].split('\n```')[0];
		expect(corps).toContain('attendu B2: ?');
		const masque = parseTableurContent(corps);
		expect(masque.errors).toEqual([]);
		expect(masque.caseIndex).toBe(0);
		expect(masque.spec?.attendus).toEqual({ B2: null });
		expect(findUnmaskedAnswers(statement)).toEqual([]);
	});

	it('la garde voit une feuille non masquée', () => {
		expect(findUnmaskedAnswers(tableur(...CHAINE))).toEqual(['tableur']);
	});
});
