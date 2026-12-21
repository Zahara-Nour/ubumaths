/**
 * Texte coloré de l'éditeur riche (écart V322, ADR 0042)
 * =====================================================
 *
 * La couleur choisie dans la barre s'enregistre `[texte]{.nom}` (un des 12 noms
 * de la palette des figures) et se relit à la réouverture. Souligné, indice,
 * exposant : ubumark n'a pas d'écriture, ils sortent de l'éditeur.
 *
 * @module rich-text/__tests__/texte-colore.test
 */

import { describe, expect, it } from 'vitest';
import type { JSONContent } from '@tiptap/core';
import { tipTapToMarkdown } from '../markdown-export';
import { markdownToTipTap } from '../markdown-import';
import { TEXT_COLORS } from '../config';
import { resolveNamedColor } from '#lib/theme/named-colors.ts';
import { namedColorFromEditor } from '../text-color';

// ============================================================================
// Helpers
// ============================================================================

function paragraph(...content: JSONContent[]): JSONContent {
	return { type: 'doc', content: [{ type: 'paragraph', content }] };
}

function colored(text: string, color: string, extra: JSONContent['marks'] = []): JSONContent {
	return {
		type: 'text',
		text,
		marks: [...(extra ?? []), { type: 'textStyle', attrs: { color } }]
	};
}

function marksOf(json: JSONContent): JSONContent['marks'][] {
	const result: JSONContent['marks'][] = [];
	const walk = (node: JSONContent) => {
		if (node.type === 'text') result.push(node.marks);
		node.content?.forEach(walk);
	};
	walk(json);
	return result;
}

// ============================================================================
// Tests
// ============================================================================

describe('Texte coloré — enregistrement', () => {
	it('écrit une couleur de la barre avec son nom de la palette', () => {
		const md = tipTapToMarkdown(
			paragraph({ type: 'text', text: 'Lis ' }, colored('attention', 'var(--color-fig-rouge)'))
		);
		expect(md).toBe('Lis [attention]{.rouge}');
	});

	it('garde le gras à l’intérieur de la couleur', () => {
		const md = tipTapToMarkdown(
			paragraph(colored('attention', 'var(--color-fig-bleu)', [{ type: 'bold' }]))
		);
		expect(md).toBe('[**attention**]{.bleu}');
	});

	it('écrit le noir de la barre {.noir}', () => {
		const md = tipTapToMarkdown(paragraph(colored('mot', 'var(--color-foreground)')));
		expect(md).toBe('[mot]{.noir}');
	});

	it('enregistre sans couleur une teinte hors palette (collée depuis Word)', () => {
		expect(tipTapToMarkdown(paragraph(colored('mot', 'rgb(18, 52, 86)')))).toBe('mot');
		expect(tipTapToMarkdown(paragraph(colored('mot', '#123456')))).toBe('mot');
	});

	it('enregistre le texte, sans marque, d’un ancien souligné, indice ou exposant', () => {
		const md = tipTapToMarkdown(
			paragraph(
				{ type: 'text', text: 'H' },
				{ type: 'text', text: '2', marks: [{ type: 'subscript' }] },
				{ type: 'text', text: 'O ' },
				{ type: 'text', text: 'vu', marks: [{ type: 'underline' }] }
			)
		);
		expect(md).toBe('H2O vu');
	});
});

describe('Texte coloré — réouverture', () => {
	it('relit [texte]{.nom} en couleur de la palette', () => {
		const json = markdownToTipTap('Lis [attention]{.rouge}');
		expect(marksOf(json)).toContainEqual([
			{ type: 'textStyle', attrs: { color: 'var(--color-fig-rouge)' } }
		]);
	});

	it('fait l’aller-retour sans rien perdre', () => {
		for (const md of [
			'Lis [attention]{.rouge} bien',
			'[**attention**]{.vert}',
			'Un [mot]{.noir} et un [autre]{.violet}'
		]) {
			expect(tipTapToMarkdown(markdownToTipTap(md))).toBe(md);
		}
	});
});

describe('Texte coloré — cas que l’écriture ne sait pas relire', () => {
	it('n’écrit pas de couleur sur un texte qui contient un crochet (R1)', () => {
		// ubumark ne relit aucun crochet échappé : `[a]b]{.rouge}` serait relu en texte brut
		for (const text of ['a]b', 'a[b', ']0;1[', '[x]']) {
			expect(tipTapToMarkdown(paragraph(colored(text, 'var(--color-fig-rouge)')))).toBe(text);
		}
	});

	it('n’écrit pas de couleur sur un texte lié, que la relecture perdrait (R2)', () => {
		const md = tipTapToMarkdown(
			paragraph(
				colored('le site', 'var(--color-fig-rouge)', [
					{ type: 'link', attrs: { href: 'https://example.org' } }
				])
			)
		);
		expect(md).toBe('[le site](https://example.org)');
	});

	it('écrit et relit la couleur d’une formule en ligne (R3)', () => {
		const md = tipTapToMarkdown(
			paragraph(
				{ type: 'text', text: 'Soit ' },
				{
					type: 'mathInline',
					attrs: { latex: 'x', syntax: 'latex', originalExpression: 'x' },
					marks: [{ type: 'textStyle', attrs: { color: 'var(--color-fig-orange)' } }]
				}
			)
		);
		expect(md).toBe('Soit [$x$]{.orange}');
		expect(tipTapToMarkdown(markdownToTipTap(md))).toBe(md);
	});

	it('n’écrit pas de couleur sur une formule à crochet (R1)', () => {
		const md = tipTapToMarkdown(
			paragraph({
				type: 'mathInline',
				attrs: { latex: ']0;1[', syntax: 'latex', originalExpression: ']0;1[' },
				marks: [{ type: 'textStyle', attrs: { color: 'var(--color-fig-orange)' } }]
			})
		);
		expect(md).toBe('$]0;1[$');
	});
});

describe('Texte coloré — couleurs de la barre', () => {
	it('chaque couleur de la barre est un nom de la palette, relu tel quel', () => {
		for (const color of TEXT_COLORS) {
			const named = namedColorFromEditor(color.value);
			expect(named, color.name).not.toBeNull();
			expect(named).toBe(resolveNamedColor(color.name));
		}
	});
});
