/**
 * `!=` entre dollars dans une question (V392) : une factorielle suivie d'un égal, comme en
 * LaTeX (`\neq` écrit « différent de »). La formule est relue en syntaxe maison, où `!=` est
 * « ≠ » : `$4!=24$` s'affichait « 4 ≠ 24 ». Décision de David du 2026-12-25.
 */

import { describe, it, expect } from 'vitest';
import { resolveMarkdownContent } from '../content-resolver';
import { templateMarkdown } from '#lib/ubumark/index.ts';
import type { ResolvedVariable } from '../../types';

const afficher = (texte: string, variables: ResolvedVariable[] = [], nettoyer = false) =>
	String(
		resolveMarkdownContent(templateMarkdown(texte), variables, () => 0.5, undefined, nettoyer)
	);

describe('entre dollars, « != » est une factorielle suivie d’un égal', () => {
	it.each([
		['$4!=24$', '$4! = 24$'],
		['avec $3!=6$.', 'avec $3! = 6$.'],
		['$x!=2$', '$x! = 2$'],
		['$$4!=24$$', '$$4! = 24$$'],
		['$(n+1)!=5$', '$\\left( n + 1 \\right)! = 5$']
	])('%s', (texte, attendu) => {
		expect(afficher(texte)).toBe(attendu);
		expect(afficher(texte, [], true)).toBe(attendu);
	});

	it('avec des nombres tirés (modèle « Permutations en Python »)', () => {
		expect(afficher('${{eval:n}}!={{eval:factorial(n)}}$', [{ name: 'n', value: '4' }])).toBe(
			'$4! = 24$'
		);
	});

	it.each(['$6!=\\textcolor{red}{720}$', '$k!=(k-1)!\\times k$'])(
		'%s, illisible en syntaxe maison, reste à l’octet près',
		(texte) => {
			expect(afficher(texte)).toBe(texte);
		}
	);
});

describe('formule à lien logique, coefficients nettoyés morceau par morceau', () => {
	it('un morceau nettoyé garde sa factorielle', () => {
		expect(afficher('$0+4!=24 \\iff x=1$', [], true)).toBe('$4! = 24 \\iff x=1$');
		expect(afficher('$1n!=24 \\iff n=4$', [], true)).toBe('$n! = 24 \\iff n=4$');
	});

	it('rien à nettoyer : à l’octet près', () => {
		expect(afficher('$4!=24 \\iff x=1$', [], true)).toBe('$4!=24 \\iff x=1$');
	});
});

describe('ce qui ne change pas', () => {
	it.each(['$x\\neq 2$', '$x\\ne 2$'])('%s ne devient pas une factorielle', (texte) => {
		expect(afficher(texte)).toMatch(/\\neq?/);
		expect(afficher(texte)).not.toContain('!');
	});

	it('$x != 2$, avec une espace devant, reste « différent de »', () => {
		expect(afficher('$x != 2$')).toBe('$x \\neq 2$');
	});

	it('entre tildes, la formule n’est pas touchée', () => {
		expect(afficher('~x!=2~')).toBe('~x!=2~');
	});

	it('une condition garde son « différent de »', () => {
		const texte = '${{if:c!=2|{{c}}!=24|x}}$';
		expect(afficher(texte, [{ name: 'c', value: '4' }])).toBe('$4! = 24$');
		expect(afficher(texte, [{ name: 'c', value: '2' }])).toBe('$x$');
	});
});
