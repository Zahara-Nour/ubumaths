/**
 * Résultat attendu (chantier `corrections-modeles`, étape 3b, R4)
 * ===============================================================
 *
 * Les réponses seules, sans la réponse de l'élève (dos d'une flash-card,
 * diapositive de correction d'En classe, bilan du prof) :
 * - une case → la valeur seule ;
 * - plusieurs cases → les lignes à case complétées ;
 * - QCM → le ou les bons choix, avec leur lettre affichée (« B. 12 ») ;
 * - figure, construction, point à placer, tableau de signes → l'objet rempli juste ;
 * - énoncé mêlant QCM et cases → lignes complétées, bons choix seuls dans le bloc ;
 * - figure de travail → absente (jamais une réponse).
 */
import { describe, it, expect } from 'vitest';
import '#lib/questions/construction/positions-setup.ts';
import { buildExpectedResult } from '../expected-result';
import { generateInstance } from '../generator/instance-generator';
import type { QuestionInstance, QuestionTemplate } from '../types';
import { templateMarkdown } from '#lib/ubumark/index.ts';

// Fixtures
function generate(statement: string, expected?: string[], type?: string): QuestionInstance {
	const result = generateInstance(
		{
			id: 'test-resultat-attendu',
			title: 'Résultat attendu',
			status: 'draft',
			type: 'fill_in_blanks',
			variations: [
				{
					statement: templateMarkdown(statement),
					...(expected && {
						blanks: expected.map((expectedAnswer) => ({
							expectedAnswer,
							...(type && { type })
						}))
					})
				}
			],
			grades: ['6'],
			level: 1
		} as unknown as QuestionTemplate,
		42
	);
	if (!result.success) throw new Error(result.errors.join(' ; '));
	return result.instance;
}

const FIGURE = [
	'Trace la droite qui passe par les points A et B.',
	'',
	'```figure-a-completer',
	'fenetre: 0 ; 10 ; 0 ; 6',
	'outils: droite',
	'verifier: droite_par A ; B',
	'---',
	'A = point(1, 2)',
	'B = point(7, 2)',
	'```'
].join('\n');

const WORK_FIGURE = [
	'Calcule $3+5=?$.',
	'',
	'```figure-de-travail',
	'fenetre: 0 ; 10 ; 0 ; 6',
	'outils: droite',
	'---',
	'A = point(1, 2)',
	'```'
].join('\n');

describe('une case : la valeur seule', () => {
	it('calcul `3 + 5 = ?` : « 8 », sans le calcul', () => {
		const { items } = buildExpectedResult(generate('Calcule.\n\n$$3+5=?$$', ['8']));
		expect(items).toEqual([{ kind: 'value', context: 'math', value: '8', possible: false }]);
	});

	it('phrase à trou : la valeur seule, sans la phrase', () => {
		const { items } = buildExpectedResult(
			generate("Léa achète 3 pizzas à 12 € l'une.\n\nElle paie $?$ €.", ['36'])
		);
		expect(items).toEqual([{ kind: 'value', context: 'math', value: '36', possible: false }]);
	});

	it('case de texte : le mot seul', () => {
		const { items } = buildExpectedResult(
			generate('Un triangle à trois côtés égaux est [_].', ['équilatéral'], 'text')
		);
		expect(items).toEqual([
			{ kind: 'value', context: 'text', value: 'équilatéral', possible: false }
		]);
	});
});

describe('plusieurs cases : les lignes à case complétées', () => {
	it('deux lignes à case, le contexte retiré', () => {
		const { items } = buildExpectedResult(
			generate(
				'Un rectangle mesure 4 cm sur 3 cm.\n\nSon périmètre vaut $?$ cm.\n\nSon aire vaut $?$ cm².',
				['14', '12']
			)
		);
		expect(items).toHaveLength(1);
		const [item] = items;
		expect(item.kind).toBe('filled-statement');
		if (item.kind !== 'filled-statement') return;
		expect(item.markdown).not.toContain('rectangle mesure');
		expect(item.fills.map((f) => [f.value, f.status])).toEqual([
			['14', 'solution'],
			['12', 'solution']
		]);
	});
});

describe('QCM : le ou les bons choix, avec leur lettre', () => {
	it('un seul bon choix : « B » et son contenu', () => {
		const { items } = buildExpectedResult(
			generate('Quel nombre est pair ?\n\n```choix\nmelanger: non\n- 9\n- 12\n- 7\n```', ['1'])
		);
		expect(items).toEqual([
			{
				kind: 'choices',
				index: 0,
				multiple: false,
				choices: [{ letter: 'B', content: '12' }]
			}
		]);
	});

	it('plusieurs bons choix : tous, dans l’ordre affiché, lettres d’origine', () => {
		const { items } = buildExpectedResult(
			generate('Choisis.\n\n```choix\nplusieurs: oui\nmelanger: non\n- a\n- b\n- c\n```', ['0;2'])
		);
		expect(items).toEqual([
			{
				kind: 'choices',
				index: 0,
				multiple: true,
				choices: [
					{ letter: 'A', content: 'a' },
					{ letter: 'C', content: 'c' }
				]
			}
		]);
	});

	it('choix mélangés : la lettre est celle de la position AFFICHÉE', () => {
		const instance = generate('Quel nombre est pair ?\n\n```choix\n- 9\n- 12\n- 7\n```', ['1']);
		const blank = instance.blanks?.[0];
		if (blank?.type !== 'choice' || !blank.choice) throw new Error('case choix attendue');
		const position = blank.choice.order.indexOf(1);
		const { items } = buildExpectedResult(instance);
		expect(items[0]).toMatchObject({
			kind: 'choices',
			choices: [{ letter: String.fromCharCode(65 + position), content: '12' }]
		});
	});
});

describe('QCM et cases mêlés : lignes complétées, bons choix seuls dans le bloc', () => {
	it('le bloc du QCM ne garde que le bon choix', () => {
		const { items } = buildExpectedResult(
			generate('Calcule $2+3=?$.\n\n```choix\nmelanger: non\n- pair\n- impair\n```', ['5', '1'])
		);
		expect(items).toHaveLength(1);
		const [item] = items;
		if (item.kind !== 'filled-statement') throw new Error('énoncé rempli attendu');
		expect(item.fills.map((f) => f.value)).toEqual(['5']);
		expect(item.choiceCases).toHaveLength(1);
		const [choiceCase] = item.choiceCases ?? [];
		expect(choiceCase.onlyCorrect).toBe(true);
		expect(choiceCase.choices.filter((c) => c.isCorrect).map((c) => c.content)).toEqual(['impair']);
	});
});

describe('objets à compléter : l’objet rempli juste', () => {
	it('figure : la figure, bonne droite seule', () => {
		const { items } = buildExpectedResult(generate(FIGURE));
		expect(items).toHaveLength(1);
		expect(items[0]).toMatchObject({ kind: 'figure', index: 0, answer: null, status: 'solution' });
	});

	it('monnaie à construire : la construction juste', () => {
		const { items } = buildExpectedResult(
			generate('Paie le ballon à 35 €.\n\n```monnaie\nconstruire: 35\n```')
		);
		expect(items).toHaveLength(1);
		expect(items[0]).toMatchObject({ kind: 'build', buildKind: 'monnaie', answer: null });
	});
});

describe('figure de travail : absente', () => {
	it('calcul avec figure de travail : la valeur seule', () => {
		const { items } = buildExpectedResult(generate(WORK_FIGURE, ['8']));
		expect(items).toEqual([{ kind: 'value', context: 'math', value: '8', possible: false }]);
	});
});

describe('jamais d’exception', () => {
	it('carte de cours : rien', () => {
		const instance = { ...generate('Calcule.\n\n$$3+5=?$$', ['8']), options: { courseCard: true } };
		expect(buildExpectedResult(instance).items).toEqual([]);
	});
});
