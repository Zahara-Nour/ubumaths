/**
 * Bloc ```tri — analyse du texte (outil n° 127, phase 0 : `docs/wip/outil-127-progress.md`)
 */
import { describe, expect, it } from 'vitest';
import { parseMarkdown } from '#lib/ubumark/index.ts';
import { parseTriContent } from '#lib/ubumark/parser/tri-parser.ts';

const messages = (source: string) =>
	parseTriContent(source)
		.errors.map((e) => e.message)
		.join('\n');

describe('```tri : réglages', () => {
	it('valeurs, méthode et légende', () => {
		const node = parseTriContent(
			'valeurs: 5 ; 2 ; 4\nméthode: bulles\nlégende: Chaque barre est un Palotin.'
		);
		expect(node).toMatchObject({
			type: 'tri',
			values: [5, 2, 4],
			method: 'bulles',
			caption: 'Chaque barre est un Palotin.',
			errors: []
		});
	});

	it('`valeurs:` suffit : tri à bulles, sans légende', () => {
		expect(parseTriContent('valeurs: 1 ; 100')).toMatchObject({
			values: [1, 100],
			method: 'bulles',
			caption: null,
			errors: []
		});
	});

	it('clés sans accent acceptées', () => {
		expect(parseTriContent('valeurs: 2 ; 1\nmethode: Bulles\nlegende: Ici')).toMatchObject({
			method: 'bulles',
			caption: 'Ici',
			errors: []
		});
	});

	it('12 valeurs admises, 13 refusées', () => {
		const list = (n: number) =>
			`valeurs: ${Array.from({ length: n }, (_, i) => i + 1).join(' ; ')}`;
		expect(parseTriContent(list(12)).errors).toEqual([]);
		expect(messages(list(13))).toMatch(/Ligne 1 : 13 valeurs : écris de 2 à 12 valeurs/);
	});
});

describe('```tri : erreurs de l’auteur', () => {
	it.each([
		['méthode: bulles', /valeurs: manquant/],
		['valeurs: 5', /1 valeur : écris de 2 à 12 valeurs/],
		['valeurs: 5 ; 2,5', /« 2,5 » : écris un nombre entier/],
		['valeurs: 5 ; {{a}}', /« \{\{a\}\} » : écris un nombre entier/],
		['valeurs: 5 ; -3', /« -3 » : écris un nombre entier/],
		['valeurs: 5 ; 0', /0 : choisis des nombres de 1 à 100/],
		['valeurs: 5 ; 101', /101 : choisis des nombres de 1 à 100/],
		['valeurs: 5 ;; 2', /valeur vide/],
		['valeurs: 5 ; 2\nméthode: fusion', /Ligne 2 : méthode « fusion » inconnue .*bulles/],
		['valeurs: 5 ; 2\ncouleur: bleu', /clé « couleur » inconnue/],
		['valeurs: 5 ; 2\nvaleurs: 3 ; 4', /« valeurs » déjà donnée ligne 1/],
		['valeurs: 5 ; 2\nlégende:', /légende vide/],
		[
			`valeurs: 5 ; 2\nlégende: ${'a'.repeat(121)}`,
			/légende trop longue \(120 caractères au plus\)/
		],
		['valeurs: 5 ; 2\n12 ; 3', /ligne « 12 ; 3 » non comprise/]
	])('%s', (source, expected) => {
		expect(messages(source)).toMatch(expected);
		expect(parseTriContent(source).values).toBeNull();
	});
});

describe('```tri dans un document', () => {
	const types = (md: string) => parseMarkdown(md).children.map((n) => n.type);

	it('entre deux paragraphes, sans avaler ```trig ni ```trous', () => {
		expect(types('Avant.\n\n```tri\nvaleurs: 3 ; 1\n```\n\nAprès.')).toEqual([
			'paragraph',
			'tri',
			'paragraph'
		]);
		expect(types('```trig\npreset: quarters\n```')).not.toContain('tri');
	});

	it('bloc non fermé : en erreur, et la suite est lue', () => {
		const ast = parseMarkdown('```tri\nvaleurs: 3 ; 1\n\nAprès.');
		expect(ast.children.map((n) => n.type)).toEqual(['tri', 'paragraph']);
		expect(JSON.stringify(ast.children[0])).toContain('bloc non fermé');
	});

	it('dans un item de liste', () => {
		const ast = parseMarkdown('1. Regarde :\n\n   ```tri\n   valeurs: 3 ; 1\n   ```');
		expect(JSON.stringify(ast)).toContain('"type":"tri"');
	});
});
