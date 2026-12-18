/**
 * Question « échiquier à construire » (bloc ```echiquier, `construire: oui` ; chantier
 * `outil-echiquier`, journal `docs/archive/wip/outil-echiquier-progress.md`, outil n° 67)
 *
 * Une case par bloc ; réponse attendue = le tableau de l'auteur, jamais écrite dans le
 * modèle ; l'ordre des lignes et des colonnes de l'élève ne compte pas.
 */

import { describe, it, expect } from 'vitest';
import { generateInstance } from '../instance-generator';
import { assignBlankIndices } from '../assign-blank-indices';
import { validateTemplate } from '../../validators/template-validator';
import type { QuestionTemplate, QuestionVariation } from '../../types';
import { templateMarkdown } from '#lib/ubumark/index.ts';
import { isBlankValueCorrect, validateAnswer } from '#lib/utils/answer-validator.ts';
import { buildSimpleCorrection, EMPTY_TABLE_TEXT } from '../../simple-correction';
import { toPublicQuestion } from '../../public-question';
import { findUnmaskedAnswers } from '../../masked-statement';
import { parseEchiquierContent } from '#lib/ubumark/parser/echiquier-parser.ts';
import { ecrireTableau, ECHIQUIER_INCOMPLET } from '#lib/ubumark/utils/echiquier-answer.ts';

function template(variation: Omit<QuestionVariation, 'statement'> & { statement: string }) {
	return {
		id: 'test-echiquier',
		title: 'Échiquier',
		status: 'draft',
		variations: [{ ...variation, statement: templateMarkdown(variation.statement) }],
		grades: ['6'],
		level: 1
	} as QuestionTemplate;
}

const echiquier = (...body: string[]) => ['```echiquier', ...body, '```'].join('\n');
const CORPS = [
	'lignes: prix unitaire ; masse totale ; prix total',
	'colonnes: pommes',
	'cases: 3 €/kg ; 5 kg ; ?',
	'autres lignes: nombre de fruits ; durée',
	'autres colonnes: oranges ; total',
	'construire: oui'
];
const ENONCE = `Construis l'échiquier du problème.\n\n${echiquier(...CORPS)}`;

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

describe('assignBlankIndices — échiquier', () => {
	it('une case texte, `case:` posée dans le bloc', () => {
		const result = assignBlankIndices(echiquier(...CORPS));
		expect(result.totalBlanks).toBe(1);
		expect(result.blankTypes).toEqual(['text']);
		expect(result.statement).toBe(echiquier('case: 0', ...CORPS));
		expect(result.buildBlanks).toEqual({ 0: { kind: 'echiquier', source: CORPS.join('\n') } });
	});

	it('sans `construire: oui` : pas de case', () => {
		expect(assignBlankIndices(echiquier(...CORPS.slice(0, 3))).totalBlanks).toBe(0);
	});

	it('bloc dans une liste : pas de case, signalé', () => {
		const statement = [
			'- Construis :',
			'',
			'  ```echiquier',
			...CORPS.map((l) => `  ${l}`),
			'  ```'
		].join('\n');
		const result = assignBlankIndices(statement);
		expect(result.totalBlanks).toBe(0);
		expect(result.buildErrors?.join(' ')).toMatch(
			/Un échiquier à construire doit être au premier niveau/
		);
	});
});

describe('échiquier : la case et sa réponse', () => {
	it('`expectedAnswerLatex` est une réponse juste', () => {
		const instance = generate(template({ statement: ENONCE }));
		const blank = instance.blanks![0];
		expect([blank.type, blank.construire]).toEqual(['text', 'echiquier']);
		expect(isBlankValueCorrect(blank.expectedAnswerLatex!, blank, instance)).toBe(true);
	});

	it('autre ordre accepté ; ligne en trop refusée avec son message ; incomplet', () => {
		const instance = generate(template({ statement: ENONCE }));
		const juste = ecrireTableau({
			lignes: ['prix total', 'masse totale', 'prix unitaire'],
			colonnes: ['pommes'],
			cases: [['?'], ['5 kg'], ['3 €/kg']]
		});
		expect(validateAnswer([juste], instance, [juste]).isCorrect).toBe(true);
		const fausse = ecrireTableau({
			lignes: ['prix total', 'masse totale', 'prix unitaire', 'durée'],
			colonnes: ['pommes'],
			cases: [['?'], ['5 kg'], ['3 €/kg'], ['']]
		});
		const verdict = validateAnswer([fausse], instance, [fausse]);
		expect(verdict.isCorrect).toBe(false);
		expect(verdict.feedback).toBe('La ligne « durée » ne sert pas.');
		const incomplet = ecrireTableau({ lignes: [''], colonnes: ['pommes'], cases: [['']] });
		expect(validateAnswer([incomplet], instance, [incomplet]).feedback).toBe(ECHIQUIER_INCOMPLET);
	});

	it('variables dans le bloc', () => {
		const t = template({
			statement: echiquier(
				'lignes: prix unitaire ; masse ; prix total',
				'colonnes: {{fruit}}',
				'cases: {{p}} €/kg ; {{m}} kg ; ?',
				'construire: oui'
			),
			variables: [
				{ name: 'p', expression: '2..6' },
				{ name: 'm', expression: '2..9' },
				{ name: 'fruit', expression: "['pommes', 'poires']" }
			]
		});
		for (let seed = 0; seed < 5; seed++) {
			const instance = generate(t, seed);
			const blank = instance.blanks![0];
			expect(isBlankValueCorrect(blank.expectedAnswerLatex!, blank, instance)).toBe(true);
		}
	});

	it('bloc mal écrit : refusé au prof', () => {
		expect(
			generationErrors(
				template({ statement: echiquier('lignes: a', 'colonnes: x', 'construire: oui') })
			)
		).toMatch(/Case 1 \(échiquier à construire\).*cases:/);
	});

	it('`case:` écrite par le prof : refusée', () => {
		expect(generationErrors(template({ statement: echiquier('case: 0', ...CORPS) }))).toMatch(
			/case: est posée automatiquement/
		);
	});

	it('le validateur de modèle accepte une question sans blanks[] à échiquier', () => {
		const errors = validateTemplate(template({ statement: echiquier(...CORPS) }));
		expect(errors.join(' ')).not.toMatch(/requires blanks/);
	});

	it('copie corrigée : une ligne pour le bloc ; sans rien construit, « rien construit »', () => {
		const instance = generate(template({ statement: ENONCE }));
		const builds = buildSimpleCorrection(instance, {
			values: [instance.blanks![0].expectedAnswerLatex!]
		}).lines.filter((l) => l.kind === 'build');
		expect(builds).toHaveLength(1);
		expect(builds[0]).toMatchObject({ kind: 'build', buildKind: 'echiquier' });
		const { lines } = buildSimpleCorrection(instance, { values: [''] });
		expect(JSON.stringify(lines)).toContain(EMPTY_TABLE_TEXT);
	});
});

describe('évaluation notée', () => {
	it('l’énoncé envoyé n’a que les choix triés : le tableau attendu ne part pas', () => {
		const full = generate(template({ statement: ENONCE }));
		const { statement } = toPublicQuestion(full, { position: 0, delaySeconds: 20 });
		const corps = statement.split('```echiquier\n')[1].split('\n```')[0];
		expect(corps).not.toMatch(/^(lignes|colonnes|cases|autres)/m);
		expect(corps).toContain(
			'choix lignes: durée ; masse totale ; nombre de fruits ; prix total ; prix unitaire'
		);
		const masque = parseEchiquierContent(corps);
		expect(masque.errors).toEqual([]);
		expect(masque.caseIndex).toBe(0);
		expect(masque.spec?.masque).toBe(true);
		// Mêmes listes que l'énoncé complet : l'écran de l'élève ne change pas
		const complet = parseEchiquierContent(CORPS.join('\n')).spec;
		expect(masque.spec?.choixLignes).toEqual(complet?.choixLignes);
		expect(masque.spec?.donnees).toEqual(complet?.donnees);
		expect(findUnmaskedAnswers(statement)).toEqual([]);
	});

	it('la garde voit un échiquier non masqué', () => {
		expect(findUnmaskedAnswers(ENONCE)).toEqual(['echiquier']);
	});
});

describe('griser (PR 2)', () => {
	const GRISER = [
		'lignes: prix unitaire ; masse ; prix total',
		'colonnes: pommes ; poires',
		'cases: 3 €/kg | 4 €/kg ; 5 kg | 2 kg ; ? | ',
		'construire: oui',
		'griser: poires'
	];
	const ENONCE_GRISER = `Construis l'échiquier, puis grise ce qui ne sert pas.\n\n${echiquier(...GRISER)}`;

	it('réponse attendue : le tableau et sa colonne à griser ; juste seulement grisée', () => {
		const instance = generate(template({ statement: ENONCE_GRISER }));
		const attendu = instance.blanks![0].expectedAnswerLatex!;
		expect(JSON.parse(attendu).colonnesGrises).toEqual([1]);
		const tableau = {
			lignes: ['prix unitaire', 'masse', 'prix total'],
			colonnes: ['pommes', 'poires'],
			cases: [
				['3 €/kg', '4 €/kg'],
				['5 kg', '2 kg'],
				['?', '']
			]
		};
		expect(isBlankValueCorrect(ecrireTableau(tableau), instance.blanks![0], instance)).toBe(false);
		expect(
			isBlankValueCorrect(
				ecrireTableau({ ...tableau, colonnesGrises: [1] }),
				instance.blanks![0],
				instance
			)
		).toBe(true);
	});

	it('évaluation notée : `griser: ?`, les colonnes à griser ne partent pas', () => {
		const full = generate(template({ statement: ENONCE_GRISER }));
		const { statement } = toPublicQuestion(full, { position: 0, delaySeconds: 20 });
		const corps = statement.split('```echiquier\n')[1].split('\n```')[0];
		expect(corps).toMatch(/^griser: \?$/m);
		expect(corps).not.toMatch(/griser: poires/);
		const masque = parseEchiquierContent(corps);
		expect(masque.errors).toEqual([]);
		expect(masque.spec?.griser).toBe(true);
		expect(findUnmaskedAnswers(statement)).toEqual([]);
	});

	it('`Griser :` écrit en tête du bloc, en majuscules : masqué aussi', () => {
		const enTete = `Grise ce qui ne sert pas.\n\n${echiquier('Griser : poires', ...GRISER.slice(0, -1))}`;
		const full = generate(template({ statement: enTete }));
		const { statement } = toPublicQuestion(full, { position: 0, delaySeconds: 20 });
		expect(statement).not.toMatch(/poires\s*$/m);
		expect(statement).not.toMatch(/griser\s*:\s*poires/i);
		expect(statement).toMatch(/^griser: \?$/m);
		expect(findUnmaskedAnswers(statement)).toEqual([]);
	});

	it('la garde voit une ligne `griser:` restée en clair', () => {
		const fuite = [
			'```echiquier',
			'case: 0',
			'choix lignes: masse ; prix',
			'choix colonnes: pommes ; poires',
			'données: 2 kg ; ?',
			'construire: oui',
			'griser: poires',
			'```'
		].join('\n');
		expect(findUnmaskedAnswers(fuite)).toEqual(['echiquier']);
	});
});
