/**
 * Série d'automatismes : case « choix » (chantier figure-et-choix § 2.1)
 * =====================================================================
 *
 * Comme un QCM : par défaut une case `☐ …` par choix à la place du bloc (ordre AFFICHÉ),
 * la bonne `☑ **…**` au corrigé ; option `lettres` : `**a)** …` et `Réponse : **b)** …`.
 * Le bloc compte pour une case.
 */
import { describe, it, expect } from 'vitest';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import { buildSerie, BLANK_TEXT } from '../serie-automatismes';

const base = {
	title: 't',
	grades: ['6'],
	level: 1,
	status: 'draft'
} as const;

const alignes = {
	...base,
	id: 'alignes',
	variations: [
		{
			statement: 'Les points sont-ils alignés ?\n\n```choix\nmelanger: non\n- Oui\n- Non\n```',
			blanks: [{ expectedAnswer: '1' }]
		}
	]
} as unknown as QuestionTemplate;

const mixte = {
	...base,
	id: 'mixte',
	variations: [
		{
			statement:
				'Calcule $2+{{a}}=?$.\n\nLe résultat est-il pair ?\n\n```choix\nplusieurs: oui\nmelanger: non\n- pair\n- impair\n- multiple de ${{a}}$\n```\n\nFin.',
			variables: [{ name: 'a', expression: '4' }],
			blanks: [{ expectedAnswer: '{{eval:2+a}}' }, { expectedAnswer: '0;2' }]
		}
	]
} as unknown as QuestionTemplate;

const melange = {
	...base,
	id: 'melange',
	variations: [
		{
			statement: 'Choisis.\n\n```choix\n- A\n- B\n- C\n- D\n```',
			blanks: [{ expectedAnswer: '3' }]
		}
	]
} as unknown as QuestionTemplate;

const gras = {
	...base,
	id: 'gras',
	variations: [
		{
			statement: 'Choisis.\n\n```choix\nmelanger: non\n- **un** et deux\n- trois\n```',
			blanks: [{ expectedAnswer: '0' }]
		}
	]
} as unknown as QuestionTemplate;

const modeles = new Map([alignes, mixte, melange, gras].map((t) => [t.id, t]));

describe('buildSerie — case choix en lettres (option `choix: lettres`)', () => {
	const enLettres = { choix: 'lettres' } as const;

	it('énoncé : la liste a) b) à la place du bloc ; corrigé : la bonne réponse', () => {
		const serie = buildSerie(modeles, [{ templateId: 'alignes', seed: 1 }], enLettres);
		expect(serie.statement).toContain('**a)** Oui');
		expect(serie.statement).toContain('**b)** Non');
		expect(serie.statement).not.toContain('```choix');
		expect(serie.solution).toContain('Réponse : **b)** Non');
		expect(serie.solution).not.toContain('```choix');
	});

	it('question mixte : chaque case à sa place, plusieurs bonnes réponses', () => {
		const serie = buildSerie(modeles, [{ templateId: 'mixte', seed: 1 }], enLettres);
		expect(serie.statement).toContain(`\\text{${BLANK_TEXT}}`);
		expect(serie.statement).toContain('**c)** multiple de $4$');
		expect(serie.solution).toContain('\\mathbf{6}');
		expect(serie.solution).toContain('Réponse : **a)** pair ; **c)** multiple de $4$');
		// La liste reste avant « Fin. » (à la place du bloc)
		expect(serie.solution.indexOf('Réponse :')).toBeLessThan(serie.solution.indexOf('Fin.'));
	});

	it('mélange : lettres dans l’ordre affiché, réponse en lettre affichée', () => {
		const serie = buildSerie(modeles, [{ templateId: 'melange', seed: 5 }], enLettres);
		const lettres = [...serie.statement.matchAll(/\*\*([a-d])\)\*\* ([A-D])/g)].map((m) => m[2]);
		expect([...lettres].sort()).toEqual(['A', 'B', 'C', 'D']);
		const lettreDeD = String.fromCharCode(97 + lettres.indexOf('D'));
		expect(serie.solution).toContain(`Réponse : **${lettreDeD})** D`);
	});
});

describe('buildSerie — case choix en cases à cocher (défaut)', () => {
	const cases = { choix: 'cases' } as const;

	it('énoncé : une case ☐ par choix, ni lettre ni bloc ; corrigé : la bonne cochée, en gras', () => {
		const serie = buildSerie(modeles, [{ templateId: 'alignes', seed: 1 }], cases);
		expect(serie.statement).toContain('☐ Oui');
		expect(serie.statement).toContain('☐ Non');
		expect(serie.statement).not.toMatch(/\*\*[a-z]\)\*\*/);
		expect(serie.statement).not.toContain('☑');
		expect(serie.statement).not.toContain('```choix');
		expect(serie.solution).toContain('☐ Oui');
		expect(serie.solution).toContain('☑ **Non**');
		expect(serie.solution).not.toContain('Réponse :');
	});

	it('plusieurs bonnes réponses : chacune cochée, à la place du bloc', () => {
		const serie = buildSerie(modeles, [{ templateId: 'mixte', seed: 1 }], cases);
		expect(serie.solution).toContain('☑ **pair**');
		expect(serie.solution).toContain('☐ impair');
		expect(serie.solution).toContain('☑ **multiple de $4$**');
		expect(serie.solution.indexOf('☑')).toBeLessThan(serie.solution.indexOf('Fin.'));
	});

	it('mélange : les cases suivent l’ordre affiché, la bonne est D', () => {
		const serie = buildSerie(modeles, [{ templateId: 'melange', seed: 5 }], cases);
		const affiches = [...serie.statement.matchAll(/☐ ([A-D])/g)].map((m) => m[1]);
		expect([...affiches].sort()).toEqual(['A', 'B', 'C', 'D']);
		const corriges = [...serie.solution.matchAll(/(☐|☑) \**([A-D])/g)].map((m) => m[2]);
		expect(corriges).toEqual(affiches);
		expect(serie.solution).toContain('☑ **D**');
	});

	it('choix déjà en gras : cochée, sans gras ajouté (pas de « **** »)', () => {
		const serie = buildSerie(modeles, [{ templateId: 'gras', seed: 1 }], cases);
		expect(serie.solution).toContain('☑ **un** et deux');
		expect(serie.solution).not.toContain('****');
		expect(serie.solution).toContain('☐ trois');
	});

	it('sans option : les cases à cocher (défaut depuis le 2026-12-17)', () => {
		const serie = buildSerie(modeles, [{ templateId: 'alignes', seed: 1 }]);
		expect(serie.statement).toContain('☐ Oui');
		expect(serie.statement).not.toMatch(/\*\*[a-z]\)\*\*/);
	});
});
