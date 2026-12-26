/**
 * Garde de rédaction des énoncés (docs/pratiques/enonces-redaction.md, décisions du 2026-12-15)
 *
 * Comportements validés par David :
 *  - consigne commune écrite dans l'énoncé → la mettre en `exerciseInstruction` ;
 *  - `exerciseInstruction` hors de la liste fermée ;
 *  - consigne à l'infinitif ;
 *  - « Résous dans ℝ » (ℝ implicite) ;
 *  - équation à partir de la Seconde : une case `S = ?`, jamais `x = ?`.
 * Refus pour un modèle neuf, avertissement pour un modèle déjà en base (create-questions).
 */
import { describe, it, expect } from 'vitest';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import { COMMON_INSTRUCTIONS, statementStyleIssues } from '../statement-style';

function modele(
	statement: string,
	options: { grades?: string[]; exerciseInstruction?: string } = {}
): Omit<QuestionTemplate, 'id'> {
	return {
		title: 't',
		grades: options.grades ?? ['5'],
		level: 1,
		status: 'draft',
		...(options.exerciseInstruction ? { exerciseInstruction: options.exerciseInstruction } : {}),
		variations: [{ statement, variables: [], blanks: [] }]
	} as unknown as Omit<QuestionTemplate, 'id'>;
}

describe('statementStyleIssues : cas nominaux (rien à dire)', () => {
	it('consigne commune en exerciseInstruction, formule seule dans l’énoncé', () => {
		expect(statementStyleIssues(modele('$$3+5=?$$', { exerciseInstruction: 'Calcule.' }))).toEqual(
			[]
		);
	});

	it('phrase à trou d’un problème', () => {
		expect(
			statementStyleIssues(modele("La durée de cet épisode est $?$ (n'oublie pas l'unité)."))
		).toEqual([]);
	});

	it('équation au collège : x = ?', () => {
		expect(
			statementStyleIssues(
				modele('$$2x+3=7$$\n\n$x=?$', { grades: ['4'], exerciseInstruction: 'Résous.' })
			)
		).toEqual([]);
	});

	it('équation au lycée : S = ?', () => {
		expect(
			statementStyleIssues(
				modele('$$x^2-4=0$$\n\n$S=?$', { grades: ['1_SPE'], exerciseInstruction: 'Résous.' })
			)
		).toEqual([]);
	});

	it('ensemble qui n’est pas ℝ : la consigne reste dans l’énoncé', () => {
		expect(
			statementStyleIssues(
				modele('Résous dans $]0;+\\infty[$.\n$$\\ln x=2$$\n\n$S=?$', { grades: ['T_SPE'] })
			)
		).toEqual([]);
	});

	it('consigne qui porte une donnée : reste dans l’énoncé', () => {
		expect(statementStyleIssues(modele('Écris un nombre compris entre $3$ et $4$ : $?$'))).toEqual(
			[]
		);
	});

	it('la liste fermée est celle de la doc', () => {
		expect(COMMON_INSTRUCTIONS).toContain('Calcule.');
		expect(COMMON_INSTRUCTIONS).toContain('Résous.');
		expect(COMMON_INSTRUCTIONS).toContain(
			"Donne le résultat sous la forme d'une fraction irréductible."
		);
	});
});

describe('statementStyleIssues : consigne commune dans l’énoncé', () => {
	it.each([
		['Calcule :\n$$3+5=?$$', 'Calcule.'],
		['Calcule.\n$$3+5=?$$', 'Calcule.'],
		['Calcule $3+5=?$.', 'Calcule.'],
		['Complète : $3+?=5$', 'Complète.'],
		['Développe et réduis : $$A=(x+1)^2$$', 'Développe et réduis.'],
		['Calcule de manière astucieuse.\n$$25\\times 7\\times 4=?$$', 'Calcule astucieusement.'],
		['Résous cette équation.\n$$2x+3=7$$\n\n$x=?$', 'Résous.'],
		['Complète avec le symbole qui convient.\n$$3 ? 5$$', 'Complète avec le signe qui convient.']
	])('« %s » → exerciseInstruction « %s »', (statement, consigne) => {
		const issues = statementStyleIssues(modele(statement));
		expect(issues.some((issue) => issue.includes(`« ${consigne} »`))).toBe(true);
	});

	it('une consigne suivie d’une phrase (pas d’une formule seule) n’est pas signalée', () => {
		expect(statementStyleIssues(modele('Calcule le prix total : il paie $?$ €.'))).toEqual([]);
	});
});

describe('statementStyleIssues : erreurs de forme', () => {
	it('exerciseInstruction hors de la liste fermée', () => {
		const issues = statementStyleIssues(modele('$$3+5=?$$', { exerciseInstruction: 'Calcule :' }));
		expect(issues.join('\n')).toMatch(/hors de la liste/);
	});

	it('consigne à l’infinitif (énoncé ou consigne d’exercice)', () => {
		expect(statementStyleIssues(modele('Calculer $3+5$ : $?$')).join('\n')).toMatch(/infinitif/);
		expect(
			statementStyleIssues(modele('$$3+5=?$$', { exerciseInstruction: 'Calculer.' })).join('\n')
		).toMatch(/infinitif/);
	});

	it('Résous dans ℝ : ℝ implicite', () => {
		for (const statement of [
			'Résous dans $\\mathbb{R}$ :\n$$x^2=4$$\n\n$S=?$',
			'Résous dans $\\R$ l’équation $x^2=4$. $S=?$',
			'Résous dans ℝ : $x^2=4$. $S=?$'
		]) {
			expect(statementStyleIssues(modele(statement, { grades: ['2'] })).join('\n')).toMatch(
				/ℝ implicite/
			);
		}
	});

	it('équation au lycée avec x = ? ou x = ? → S = ?', () => {
		const issues = statementStyleIssues(
			modele('$$x^2-4=0$$\n\n$x=?$ ou $x=?$', { grades: ['2'], exerciseInstruction: 'Résous.' })
		);
		expect(issues.join('\n')).toMatch(/S = \?/);
	});

	it('équation au lycée avec une seule case x = ? → S = ?', () => {
		const issues = statementStyleIssues(
			modele('$$2x+3=7$$\n\n$x=?$', { grades: ['T_COMP'], exerciseInstruction: 'Résous.' })
		);
		expect(issues.join('\n')).toMatch(/S = \?/);
	});

	it('produit nul de 3e : x = ? ou x = ? reste permis', () => {
		expect(
			statementStyleIssues(
				modele('$$(x-1)(x+2)=0$$\n\n$x=?$ ou $x=?$', {
					grades: ['3'],
					exerciseInstruction: 'Résous.'
				})
			)
		).toEqual([]);
	});

	it('une valeur à lire « x = ? » hors résolution, au lycée, n’est pas signalée', () => {
		expect(
			statementStyleIssues(
				modele('Lis l’abscisse du point $A$ sur le graphique : $x_A=?$', { grades: ['2'] })
			)
		).toEqual([]);
	});

	it('chaque variation est lue, et la ligne dit laquelle', () => {
		const template = modele('$$3+5=?$$', { exerciseInstruction: 'Calcule.' });
		template.variations.push({
			statement: 'Calcule :\n$$4+5=?$$',
			variables: [],
			blanks: []
		} as unknown as QuestionTemplate['variations'][number]);
		const issues = statementStyleIssues(template);
		expect(issues).toHaveLength(1);
		expect(issues[0]).toMatch(/^variation 2 :/);
	});
});

describe('statementStyleIssues : infinitif qui n’est pas une consigne', () => {
	it('phrase de cours dont l’infinitif est le sujet', () => {
		expect(
			statementStyleIssues(
				modele('Calculer $\\frac{2}{3}$ de $12$, c’est calculer $\\frac{2}{3}\\times 12$.')
			).join('\n')
		).not.toMatch(/infinitif/);
	});

	it('question de carte de cours', () => {
		expect(
			statementStyleIssues(
				modele('Résoudre $ax^2+bx+c=0$ ($a\\neq0$) : le discriminant et les trois cas ?')
			).join('\n')
		).not.toMatch(/infinitif/);
	});
});

describe('statementStyleIssues : plusieurs cases au lycée qui ne sont pas des solutions', () => {
	it('paramètres d’une loi binomiale (« inférieur ou égal » dans le texte)', () => {
		expect(
			statementStyleIssues(
				modele(
					'On note $X$ le nombre de lancers donnant un résultat inférieur ou égal à $4$.\n\nDonne ses paramètres.\n\n$n=?$ et $p=?$',
					{ grades: ['T_SPE'] }
				)
			)
		).toEqual([]);
	});

	it('deux solutions écrites dans une même formule', () => {
		expect(
			statementStyleIssues(modele('$$x^2=9$$\n\n$x=? \\text{ ou } x=?$', { grades: ['2'] })).join(
				'\n'
			)
		).toMatch(/S = \?/);
	});
});

describe('statementStyleIssues : consigne qui porte une donnée hors des formules', () => {
	it.each([
		'Calcule $1~\\%$ de $40$.\n\n$1~\\%$ de $40$ est égal à $?$.',
		'Calcule $A$ pour $x = 3$.\n\n$$A = x^2$$\n\n$$A = ?$$',
		'Calcule.\n\n$3$ fois $4$, c’est $?$.',
		'Résous l’équation $10^x=5$. Donne la valeur exacte.\n\n$x=?$'
	])('« %s » : pas de consigne commune', (statement) => {
		expect(statementStyleIssues(modele(statement)).join('\n')).not.toMatch(/consigne commune/);
	});
});

describe('statementStyleIssues : retours de la revue', () => {
	it.each([
		'Résous dans $\\mathbb{R}^*$ :\n$$\\dfrac{1}{x}=2$$\n\n$S=?$',
		'Résous dans ℝ+ : $x^2=4$. $S=?$',
		'Résous dans $\\mathbb{R}^2$ le système $x+y=3$, $x-y=1$.',
		'Résous dans $\\mathbb{R}\\setminus\\{0\\}$ : $\\dfrac{1}{x}=2$. $S=?$'
	])('« %s » : autre ensemble que ℝ, pas signalé', (statement) => {
		expect(statementStyleIssues(modele(statement, { grades: ['2'] })).join('\n')).not.toMatch(
			/ℝ implicite/
		);
	});

	it('système au lycée : x = ? et y = ? ne sont pas signalés', () => {
		expect(
			statementStyleIssues(
				modele('$$\\begin{cases}x+y=3\\\\x-y=1\\end{cases}$$\n\n$x=?$ et $y=?$', {
					grades: ['2'],
					exerciseInstruction: 'Résous.'
				})
			)
		).toEqual([]);
	});

	it('« Calculer » : un seul écart, l’infinitif', () => {
		const issues = statementStyleIssues(modele('Calculer :\n$$3+5=?$$'));
		expect(issues).toHaveLength(1);
		expect(issues[0]).toMatch(/infinitif/);
	});
});
