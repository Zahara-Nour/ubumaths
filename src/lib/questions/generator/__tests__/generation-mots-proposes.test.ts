/**
 * Mots proposés (`pool`) au tirage : résolus, bonne réponse ajoutée, refus d'auteur ;
 * version publique d'une évaluation ; enregistrement (chantier `mots-proposes`).
 */

import { describe, it, expect } from 'vitest';
import { generateInstance } from '../instance-generator';
import type { InstanceBlank, QuestionTemplate, TemplateBlank } from '../../types';
import { templateMarkdown } from '#lib/ubumark/index.ts';
import { validateAnswer } from '#lib/utils/answer-validator.ts';
import { blankSchema, questionTemplateSchema } from '../../template-schema';
import { toDisplayInstance, toPublicQuestion } from '../../public-question';

function makeTemplate(
	statement: string,
	blanks: TemplateBlank[],
	variables?: QuestionTemplate['variations'][number]['variables']
): QuestionTemplate {
	return {
		id: 'test-mots-proposes',
		title: 'Mots proposés',
		status: 'draft',
		variations: [
			{ statement: templateMarkdown(statement), blanks, ...(variables && { variables }) }
		],
		grades: ['CM1'],
		level: 1
	};
}

function draw(template: QuestionTemplate, seed = 42) {
	const result = generateInstance(template, seed);
	if (!result.success) throw new Error(result.errors.join(' ; '));
	return result.instance;
}

function errorsOf(template: QuestionTemplate): string {
	const result = generateInstance(template, 42);
	return result.success ? '' : result.errors.join(' ; ');
}

const solid = makeTemplate('Nom du solide : [_]', [
	{ expectedAnswer: 'cylindre', pool: ['pyramide', 'cube', 'cône'] }
]);

describe('Mots proposés au tirage', () => {
	it('la bonne réponse rejoint la liste, par ordre alphabétique', () => {
		expect(draw(solid).blanks?.[0]?.pool).toEqual(['cône', 'cube', 'cylindre', 'pyramide']);
	});

	it('la réponse change d’un tirage à l’autre : toujours dans la liste', () => {
		const template = makeTemplate(
			'Nom du solide : [_]',
			[{ expectedAnswer: '{{if:s==1|cylindre|cône}}', pool: ['cube', '{{if:s==1|boule|sphère}}'] }],
			[{ name: 's', expression: '{{random:1..2}}' }]
		);
		const seen = new Set<string>();
		for (let seed = 1; seed <= 40; seed++) {
			const pool = draw(template, seed).blanks?.[0]?.pool ?? [];
			seen.add(pool.join(','));
		}
		expect([...seen].sort()).toEqual(['boule,cube,cylindre', 'cône,cube,sphère']);
	});

	it('ne restreint pas la correction : un mot hors liste est jugé comme avant', () => {
		const template = makeTemplate('Nom du solide : [_]', [
			{ expectedAnswer: 'pavé droit', alsoAccepted: ['pavé'], pool: ['cube', 'cône'] }
		]);
		expect(validateAnswer(['pavé'], draw(template)).isCorrect).toBe(true);
		expect(validateAnswer(['cube'], draw(template)).isCorrect).toBe(false);
	});

	it('un mot tiré au hasard ne déplace aucun autre tirage', () => {
		const withPool = (pool?: string[]) =>
			makeTemplate('Deux noms : [_] et [_]', [
				{ expectedAnswer: 'cube', ...(pool && { pool }) },
				{ expectedAnswer: 'boule', alsoAccepted: ['balle{{random:1..1000}}'] }
			]);
		const drawn = ['cône{{random:1..9}}', 'pyramide'];
		for (let seed = 1; seed <= 10; seed++) {
			expect(draw(withPool(drawn), seed).blanks?.[1]).toEqual(draw(withPool(), seed).blanks?.[1]);
		}
	});

	it('sans mots proposés, pas de liste', () => {
		const template = makeTemplate('Nom : [_]', [{ expectedAnswer: 'cube' }]);
		expect(draw(template).blanks?.[0]?.pool).toBeUndefined();
	});
});

describe('Mots proposés : erreurs de l’auteur', () => {
	it('moins de 3 mots différents après tirage : refusé', () => {
		const template = makeTemplate('Nom : [_]', [{ expectedAnswer: 'cube', pool: ['cône'] }]);
		expect(errorsOf(template)).toMatch(/au moins 3 mots différents/);
	});

	it.each([
		['une case mathématique', 'Calcule $2+3=?$', ['5']],
		['une case choix', '```choix\n- Oui\n- Non\n```', ['0']],
		['une case d’un bloc à ranger', '```ranger\n- 1\n- 2\n- 3\n```', ['', '', '']]
	])('refusé sur %s', (_, statement, answers) => {
		const blanks: TemplateBlank[] = answers.map((expectedAnswer) => ({ expectedAnswer }));
		blanks[0] = { ...blanks[0], pool: ['un', 'deux', 'trois'] };
		expect(errorsOf(makeTemplate(statement, blanks))).toMatch(
			/mots proposés .* que dans une case texte/
		);
	});
});

describe('Mots proposés : enregistrement', () => {
	it.each([
		[['cône', 'cube'], true],
		[['cône'], false],
		[['cône', 'Cylindre'], false],
		[[], true]
	])('pool %j pour « cylindre » : accepté = %s', (pool, ok) => {
		const blank = { expectedAnswer: 'cylindre', pool };
		expect(blankSchema.safeParse(blank).success).toBe(ok);
		const template = {
			title: 'Mots proposés',
			grades: ['CM1'],
			level: 1,
			status: 'draft',
			variations: [{ statement: 'Nom : [_]', blanks: [blank] }]
		};
		expect(questionTemplateSchema.safeParse(template).success).toBe(ok);
	});

	it('la raison est dite en français', () => {
		const result = blankSchema.safeParse({ expectedAnswer: 'cylindre', pool: ['cône'] });
		expect(result.error?.issues[0]?.message).toMatch(/au moins 3 mots différents/);
	});

	it('liste démesurée refusée', () => {
		const pool = Array.from({ length: 31 }, (_, i) => `mot${i}`);
		expect(blankSchema.safeParse({ expectedAnswer: 'x', pool }).success).toBe(false);
	});
});

describe('Mots proposés en évaluation (version publique)', () => {
	it('la liste part, sans rien qui dise la bonne réponse', () => {
		const publicQuestion = toPublicQuestion(draw(solid), { position: 0, delaySeconds: 0 });
		expect(publicQuestion.blanks).toEqual([
			{ type: 'text', pool: ['cône', 'cube', 'cylindre', 'pyramide'] }
		]);
		const shown: InstanceBlank | undefined = toDisplayInstance(publicQuestion).blanks?.[0];
		expect(shown?.pool).toEqual(['cône', 'cube', 'cylindre', 'pyramide']);
		expect(shown?.expectedAnswer).toBe('');
	});

	it('ni autres réponses justes, ni erreurs prévues : la liste seule', () => {
		const template = makeTemplate('Nom du solide : [_]', [
			{
				expectedAnswer: 'pavé droit',
				alsoAccepted: ['parallélépipède'],
				expectedErrors: [{ answer: 'prisme', message: 'Plus précis.' }],
				pool: ['cube', 'cône']
			}
		]);
		const { blanks } = toPublicQuestion(draw(template), { position: 0, delaySeconds: 0 });
		expect(blanks).toEqual([{ type: 'text', pool: ['cône', 'cube', 'pavé droit'] }]);
	});
});
