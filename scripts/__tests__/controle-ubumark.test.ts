import { describe, expect, it } from 'vitest';
import { parseMarkdown } from '#lib/ubumark/index.ts';
import {
	commandesInconnues,
	factorielleLueDifferent,
	problemesDeBlocs
} from '../lib/controle-ubumark.ts';

const problemes = (md: string) => problemesDeBlocs(parseMarkdown(md).children);
const arbre = (...lignes: string[]) => ['```probtree', 'root: U', '', ...lignes, '```'].join('\n');

describe('check:ubumark, blocs (L248)', () => {
	it('un arbre juste ne dit rien', () => {
		expect(problemes(arbre('A:0.25, P(A)=0,25', 'B:3/4'))).toEqual([]);
		expect(problemes(arbre('A:?', 'B:P(B)'))).toEqual([]);
	});

	it('une probabilité à virgule est signalée, une fois par branche', () => {
		const [message, ...autres] = problemes(arbre('A:0,25', '  C:1/2', '  D:1/2', 'B:0.75'));
		expect(autres).toEqual([]);
		expect(message).toContain('« A:0,25 »');
		expect(message).not.toContain('B:0.75');
	});

	it('un arbre refusé est signalé avec la ligne en cause', () => {
		const [message] = problemes(arbre('A 0.25', 'B:0.75'));
		expect(message).toContain('PROBTREE REFUSÉ');
		expect(message).toContain('« A 0.25 »');
	});

	it('une somme différente de 1 est signalée', () => {
		expect(problemes(arbre('A:0.25', 'B:0.5'))).toHaveLength(1);
	});

	it('un arbre refusé dans une liste est vu ; un bloc de code ordinaire ne dit rien', () => {
		const liste = '1. Voici\n\n   ```probtree\n   A 0.25\n   ```\n';
		expect(problemes(liste)).toHaveLength(1);
		expect(problemes('```python\nprint(1)\n```')).toEqual([]);
	});

	it('un arbre refusé est vu dans une citation et dans un encadré', () => {
		expect(problemes('> ```probtree\n> A 0.25\n> ```')).toHaveLength(1);
		expect(problemes('> [!méthode]\n> ```probtree\n> A 0.25\n> ```')).toHaveLength(1);
	});
});

describe('check:ubumark, commandes inconnues de MathLive', () => {
	it('nomme la commande une seule fois', () => {
		expect(commandesInconnues('\\foo+\\foo+\\ldots')).toEqual(['\\foo']);
	});

	it('ne dit rien des commandes courantes', () => {
		expect(
			commandesInconnues('\\dfrac{1}{2}\\times\\widehat{ABC}+\\placeholder[0]{}\\cdots\\vec{u}')
		).toEqual([]);
	});
});

describe('check:ubumark, factorielle collée à un égal entre tildes (V392)', () => {
	it.each([
		'4!=24',
		'0!=1',
		'2*3!=12',
		'(3+1)!=24',
		'2!*3!=12',
		'10!/8!=90',
		'n!=n*(n-1)!',
		'(n+1)!=(n+1)*n!'
	])('%s est signalée', (formule) => {
		expect(factorielleLueDifferent(formule)).toBe(true);
	});

	it.each([
		'x!=2',
		'x!=-1',
		'q^n!=0',
		'x^2!=1',
		'u_0!=0',
		'x+1!=0',
		'4! = 24',
		'3 != 0',
		'n! = n*(n-1)!',
		'n!'
	])('%s ne dit rien', (formule) => {
		expect(factorielleLueDifferent(formule)).toBe(false);
	});
});
