/**
 * Question « motif à continuer » (bloc ```motif ; chantier `outil-motif-suivant`, journal
 * `docs/archive/wip/outil-motif-suivant-progress.md`)
 *
 * Une case par bloc ; réponse attendue = l'étape attendue (la dernière du bloc), jamais écrite
 * dans le modèle ; jugée à une translation près, avec ses messages.
 */

import { describe, it, expect } from 'vitest';
import { generateInstance } from '../instance-generator';
import { assignBlankIndices } from '../assign-blank-indices';
import { validateTemplate } from '../../validators/template-validator';
import type { QuestionTemplate, QuestionVariation } from '../../types';
import { templateMarkdown } from '#lib/ubumark/index.ts';
import { isBlankValueCorrect, validateAnswer } from '#lib/utils/answer-validator.ts';
import { buildSimpleCorrection, EMPTY_MOTIF_TEXT } from '../../simple-correction';
import { toPublicQuestion } from '../../public-question';
import { findUnmaskedAnswers } from '../../masked-statement';
import { parseMotifContent } from '#lib/ubumark/parser/motif-parser.ts';
import { MOTIF_TOURNE } from '#lib/ubumark/utils/motif-answer.ts';

function template(variation: Omit<QuestionVariation, 'statement'> & { statement: string }) {
	return {
		id: 'test-motif',
		title: 'Motif à continuer',
		status: 'draft',
		variations: [{ ...variation, statement: templateMarkdown(variation.statement) }],
		grades: ['6'],
		level: 1
	} as QuestionTemplate;
}

const motif = (...body: string[]) => ['```motif', ...body, '```'].join('\n');
/** Rangée de jetons : 2, 3, puis 4 */
const CORPS = ['pieces: jetons', 'etape:', '  o o', 'etape:', '  o o o', 'etape:', '  o o o o'];
const ENONCE = `Dessine l’étape 3.\n\n${motif(...CORPS)}`;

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

describe('assignBlankIndices — motif', () => {
	it('une case texte, `case:` posée dans le bloc', () => {
		const result = assignBlankIndices(motif(...CORPS));
		expect(result.totalBlanks).toBe(1);
		expect(result.blankTypes).toEqual(['text']);
		expect(result.statement).toBe(motif('case: 0', ...CORPS));
		expect(result.buildBlanks).toEqual({ 0: { kind: 'motif', source: CORPS.join('\n') } });
	});

	it('bloc dans une liste : pas de case, signalé', () => {
		const statement = [
			'- Continue :',
			'',
			'  ```motif',
			...CORPS.map((l) => `  ${l}`),
			'  ```'
		].join('\n');
		const result = assignBlankIndices(statement);
		expect(result.totalBlanks).toBe(0);
		expect(result.buildErrors?.join(' ')).toMatch(
			/Un motif à continuer doit être au premier niveau/
		);
	});
});

describe('motif : la case et sa réponse', () => {
	it('réponse attendue lisible, `expectedAnswerLatex` est une réponse juste', () => {
		const instance = generate(template({ statement: ENONCE }));
		const blank = instance.blanks![0];
		expect([blank.type, blank.construire]).toEqual(['text', 'motif']);
		expect(blank.expectedAnswer).toBe('jetons : 1111');
		// Contrat commun : la réponse juste donnée en exemple passe le juge
		expect(isBlankValueCorrect(blank.expectedAnswerLatex!, blank, instance)).toBe(true);
	});

	it('juste ailleurs dans la grille ; faux avec son message', () => {
		const instance = generate(template({ statement: ENONCE }));
		const juste = '000000/000000/011110';
		expect(validateAnswer([juste], instance, [juste]).isCorrect).toBe(true);
		const manque = '000000/011100/000000';
		expect(validateAnswer([manque], instance, [manque]).feedback).toBe('Il manque 1 jeton.');
		const tournee = '010000/010000/010000/010000';
		expect(validateAnswer([tournee], instance, [tournee]).feedback).toBe(MOTIF_TOURNE);
	});

	it('variables dans le bloc', () => {
		const t = template({
			// Tirage dans le bloc : `{{a|b}}` (ici, deux fois la même valeur)
			statement: motif('pieces: {{allumettes|allumettes}}', 'etape:', '  +-+', 'etape:', '  +-+-+')
		});
		const instance = generate(t);
		const blank = instance.blanks![0];
		expect(blank.expectedAnswer).toBe('allumettes : 01010');
		expect(isBlankValueCorrect(blank.expectedAnswerLatex!, blank, instance)).toBe(true);
	});

	it('bloc mal écrit : refusé au prof', () => {
		expect(
			generationErrors(template({ statement: motif('etape:', '  o', 'etape:', '  o o') }))
		).toMatch(/Case 1 \(motif à continuer\).*pieces/);
	});

	it('`etape: ?` écrite par le prof : refusée (réservée à l’énoncé masqué)', () => {
		expect(
			generationErrors(
				template({ statement: motif('pieces: jetons', 'etape:', '  o', 'etape: ? 1x2') })
			)
		).toMatch(/etape: \? est réservé à l’énoncé masqué : dessine la dernière étape/);
	});

	it('`case:` écrite par le prof : refusée', () => {
		expect(generationErrors(template({ statement: motif('case: 0', ...CORPS) }))).toMatch(
			/case: est posée automatiquement/
		);
	});

	it('réponse écrite dans blanks[] pour la case : refusée', () => {
		expect(
			generationErrors(template({ statement: motif(...CORPS), blanks: [{ expectedAnswer: 'x' }] }))
		).toMatch(/Case 1.*dernière étape du motif/);
	});

	it('le validateur de modèle accepte une question sans blanks[] à motif', () => {
		const errors = validateTemplate(template({ statement: motif(...CORPS) }));
		expect(errors.join(' ')).not.toMatch(/requires blanks/);
	});

	it('copie corrigée : une ligne pour le bloc ; rien posé, « rien posé »', () => {
		const instance = generate(template({ statement: ENONCE }));
		const builds = buildSimpleCorrection(instance, {
			values: ['000000/011110/000000']
		}).lines.filter((l) => l.kind === 'build');
		expect(builds).toHaveLength(1);
		expect(builds[0]).toMatchObject({ kind: 'build', buildKind: 'motif' });
		const { lines } = buildSimpleCorrection(instance, { values: [''] });
		expect(JSON.stringify(lines)).toContain(EMPTY_MOTIF_TEXT);
	});
});

describe('évaluation notée', () => {
	it('l’énoncé envoyé cache la dernière étape (sa taille seule) : la réponse ne part pas', () => {
		const full = generate(template({ statement: ENONCE }));
		const { statement } = toPublicQuestion(full, { position: 0, delaySeconds: 20 });
		const marque = statement.split('```motif\n')[1].split('\n```')[0];
		expect(marque).not.toContain('o o o o');
		expect(marque).toContain('etape: ? 1x4');
		const masque = parseMotifContent(marque);
		expect(masque.errors).toEqual([]);
		expect(masque.caseIndex).toBe(0);
		expect(masque.spec?.attendue).toBeNull();
		// Même grille que le bloc de l'auteur : l'écran de l'élève ne change pas
		expect(masque.spec?.grille).toEqual(parseMotifContent(CORPS.join('\n')).spec?.grille);
		expect(masque.spec?.donnees).toHaveLength(2);
		expect(findUnmaskedAnswers(statement)).toEqual([]);
	});

	it('la garde voit un motif non masqué', () => {
		expect(findUnmaskedAnswers(ENONCE)).toEqual(['motif']);
	});
});

describe('motif de cubes (escalier 1, 1 2, puis 1 2 3)', () => {
	const CUBES = ['pieces: cubes', 'etape:', '  1', 'etape:', '  1 2', 'etape:', '  1 2 3'];
	const ENONCE_CUBES = `Construis l’étape 3.\n\n${motif(...CUBES)}`;

	it('la case : réponse attendue en hauteurs, l’exemple juste passe le juge', () => {
		const instance = generate(template({ statement: ENONCE_CUBES }));
		const blank = instance.blanks![0];
		expect([blank.type, blank.construire]).toEqual(['text', 'motif']);
		expect(blank.expectedAnswer).toBe('cubes : 1 2 3');
		expect(isBlankValueCorrect(blank.expectedAnswerLatex!, blank, instance)).toBe(true);
	});

	it('juste ailleurs dans la grille ; faux avec son message, « cubes » au lieu de « jetons »', () => {
		const instance = generate(template({ statement: ENONCE_CUBES }));
		const juste = '0 0 0 0 0 / 0 0 0 0 0 / 1 2 3 0 0';
		expect(validateAnswer([juste], instance, [juste]).isCorrect).toBe(true);
		const manque = '0 0 0 0 0 / 0 1 2 2 0 / 0 0 0 0 0';
		expect(validateAnswer([manque], instance, [manque]).feedback).toBe('Il manque 1 cube.');
		const tournee = '0 0 0 0 0 / 0 3 2 1 0 / 0 0 0 0 0';
		expect(validateAnswer([tournee], instance, [tournee]).feedback).toBe(MOTIF_TOURNE);
	});

	it('évaluation notée : la dernière étape cachée (sa taille en piles seule)', () => {
		const full = generate(template({ statement: ENONCE_CUBES }));
		const { statement } = toPublicQuestion(full, { position: 0, delaySeconds: 20 });
		const marque = statement.split('```motif\n')[1].split('\n```')[0];
		expect(marque).not.toContain('1 2 3');
		expect(marque).toContain('etape: ? 1x3');
		const masque = parseMotifContent(marque);
		expect(masque.errors).toEqual([]);
		expect(masque.spec?.grille).toEqual({ rows: 3, cols: 5 });
		expect(findUnmaskedAnswers(statement)).toEqual([]);
	});
});
