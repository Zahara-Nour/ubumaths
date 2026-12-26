/**
 * Case texte à plusieurs réponses justes (outil 101, lot `case-texte`) :
 * `alsoAccepted` à côté de `expectedAnswer`. Chaque réponse est jugée comme
 * l'attendu (casse, accents, une lettre d'écart dès 5 lettres) ; la correction
 * montre `expectedAnswer`. Refusé hors d'une case texte, et en doublon de l'attendu.
 */

import { describe, it, expect } from 'vitest';
import { generateInstance } from '../instance-generator';
import type { QuestionTemplate, TemplateBlank } from '../../types';
import { templateMarkdown } from '#lib/ubumark/index.ts';
import { validateAnswer } from '#lib/utils/answer-validator.ts';

function makeTemplate(
	statement: string,
	blanks: TemplateBlank[],
	variables?: QuestionTemplate['variations'][number]['variables']
): QuestionTemplate {
	return {
		id: 'test-case-texte-reponses',
		title: 'Case texte à plusieurs réponses',
		status: 'draft',
		variations: [
			{ statement: templateMarkdown(statement), blanks, ...(variables && { variables }) }
		],
		grades: ['6'],
		level: 1
	};
}

function judge(template: QuestionTemplate, answer: string, seed = 42): boolean {
	const result = generateInstance(template, seed);
	if (!result.success) throw new Error(result.errors.join(' ; '));
	return validateAnswer([answer], result.instance).isCorrect;
}

const pave = makeTemplate('Nom du solide : [_]', [
	{ expectedAnswer: 'pavé droit', alsoAccepted: ['pavé'] }
]);

describe('Case texte : réponses acceptées en plus de l’attendu', () => {
	it.each([['pavé droit'], ['pavé'], ['Pavé'], ['PAVE DROIT'], ['pavé drot'], ['pave']])(
		'« %s » est juste',
		(answer) => {
			expect(judge(pave, answer)).toBe(true);
		}
	);

	it.each([['prisme'], ['cube'], ['']])('« %s » reste faux', (answer) => {
		expect(judge(pave, answer)).toBe(false);
	});

	it('la case garde l’attendu complet pour la correction', () => {
		const result = generateInstance(pave, 42);
		expect(result.success).toBe(true);
		if (!result.success) return;
		expect(result.instance.blanks?.[0]?.expectedAnswer).toBe('pavé droit');
		expect(result.instance.blanks?.[0]?.alsoAccepted).toEqual(['pavé']);
	});

	it('sans `alsoAccepted`, une seule réponse juste, comme avant', () => {
		const seule = makeTemplate('Nom du solide : [_]', [{ expectedAnswer: 'pavé droit' }]);
		expect(judge(seule, 'pavé')).toBe(false);
	});
});

describe('Case texte : réponses acceptées tirées', () => {
	const tire = makeTemplate(
		'Nom du solide : [_]',
		[
			{
				expectedAnswer: '{{if:s==1|pavé droit|prisme droit}}',
				alsoAccepted: ['{{if:s==1|pavé|prisme}}']
			}
		],
		[{ name: 's', expression: '{{random:1..2}}' }]
	);

	it('chaque tirage accepte sa propre réponse courte', () => {
		const seen = new Set<string>();
		for (let seed = 1; seed <= 40; seed++) {
			const result = generateInstance(tire, seed);
			expect(result.success).toBe(true);
			if (!result.success) continue;
			const blank = result.instance.blanks?.[0];
			const court = blank?.expectedAnswer === 'pavé droit' ? 'pavé' : 'prisme';
			const autre = court === 'pavé' ? 'prisme' : 'pavé';
			expect(blank?.alsoAccepted).toEqual([court]);
			expect(validateAnswer([court], result.instance).isCorrect).toBe(true);
			expect(validateAnswer([autre], result.instance).isCorrect).toBe(false);
			seen.add(court);
		}
		expect(seen.size).toBe(2);
	});

	it('une entrée vide après tirage est retirée', () => {
		const vide = makeTemplate(
			'Nom du solide : [_]',
			[
				{
					expectedAnswer: '{{if:s==1|pavé droit|cube}}',
					alsoAccepted: ['{{if:s==1|pavé|}}']
				}
			],
			[{ name: 's', expression: '{{random:1..2}}' }]
		);
		for (let seed = 1; seed <= 40; seed++) {
			const result = generateInstance(vide, seed);
			expect(result.success).toBe(true);
			if (!result.success) continue;
			const blank = result.instance.blanks?.[0];
			if (blank?.expectedAnswer === 'cube') {
				expect(blank.alsoAccepted).toBeUndefined();
				expect(validateAnswer([''], result.instance).isCorrect).toBe(false);
			} else {
				expect(blank?.alsoAccepted).toEqual(['pavé']);
			}
		}
	});
});

describe('Case texte : erreurs de l’auteur', () => {
	it('refusé sur une case mathématique', () => {
		const math = makeTemplate('Calcule $2+3=?$', [{ expectedAnswer: '5', alsoAccepted: ['cinq'] }]);
		const result = generateInstance(math, 42);
		expect(result.success).toBe(false);
		if (result.success) return;
		expect(result.errors.join(' ')).toMatch(/ne vont que dans une case texte/);
	});

	it.each([
		['une case choix', '```choix\n- Oui\n- Non\n```', ['0']],
		['une case d’un bloc à ranger', '```ranger\n- 1\n- 2\n- 3\n```', ['', '', '']]
	])('refusé sur %s', (_, statement, answers) => {
		const blanks: TemplateBlank[] = answers.map((expectedAnswer) => ({ expectedAnswer }));
		blanks[0] = { ...blanks[0], alsoAccepted: ['zzz'] };
		const result = generateInstance(makeTemplate(statement, blanks), 42);
		expect(result.success).toBe(false);
		if (result.success) return;
		expect(result.errors.join(' ')).toMatch(/ne vont que dans une case texte/);
	});

	it.each([
		['accents seuls', ['pave droit'], /répète la réponse attendue/],
		['espaces seuls', ['pavédroit'], /répète la réponse attendue/],
		['deux entrées pareilles', ['pavé', 'Pave'], /« Pave » répète « pavé »/]
	])('doublon refusé (%s)', (_, alsoAccepted, message) => {
		const t = makeTemplate('Nom du solide : [_]', [{ expectedAnswer: 'pavé droit', alsoAccepted }]);
		const result = generateInstance(t, 42);
		expect(result.success).toBe(false);
		if (result.success) return;
		expect(result.errors.join(' ')).toMatch(message);
	});

	it('une lettre d’écart n’est pas un doublon', () => {
		const t = makeTemplate('Nom du solide : [_]', [
			{ expectedAnswer: 'pavé droit', alsoAccepted: ['pavé droite'] }
		]);
		expect(generateInstance(t, 42).success).toBe(true);
	});

	it('refusé quand une entrée répète l’attendu', () => {
		const doublon = makeTemplate('Nom du solide : [_]', [
			{ expectedAnswer: 'pavé droit', alsoAccepted: ['Pavé droit'] }
		]);
		const result = generateInstance(doublon, 42);
		expect(result.success).toBe(false);
		if (result.success) return;
		expect(result.errors.join(' ')).toMatch(/répète la réponse attendue/);
	});
});

describe('Case texte : réponses acceptées et hasard', () => {
	it('une entrée tirée ne déplace aucun tirage des autres cases', () => {
		const sans = makeTemplate('Nom : [_] puis $?$', [
			{ expectedAnswer: 'pavé droit' },
			{ expectedAnswer: '{{random:1..1000}}' }
		]);
		const avec = makeTemplate('Nom : [_] puis $?$', [
			{ expectedAnswer: 'pavé droit', alsoAccepted: ['{{random:1..1000}}'] },
			{ expectedAnswer: '{{random:1..1000}}' }
		]);
		for (let seed = 1; seed <= 20; seed++) {
			const a = generateInstance(sans, seed);
			const b = generateInstance(avec, seed);
			expect(a.success && b.success).toBe(true);
			if (!a.success || !b.success) continue;
			expect(b.instance.blanks?.[1]?.expectedAnswer).toBe(a.instance.blanks?.[1]?.expectedAnswer);
		}
	});
});
