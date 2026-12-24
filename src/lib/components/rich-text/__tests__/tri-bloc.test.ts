/**
 * Bloc ```tri dans l'éditeur riche : un bloc de code `tri` porte le texte
 * source (comme ```qr), y compris un bloc en erreur — sinon le bloc disparaîtrait à
 * l'enregistrement.
 */
import { describe, expect, it } from 'vitest';
import { markdownToTipTap } from '../markdown-import';
import { tipTapToMarkdown } from '../markdown-export';

const BLOC = '```tri\nvaleurs: 5 ; 2 ; 4\nlégende: Trois barres\n```';

describe('bloc ```tri — aller-retour de l’éditeur riche', () => {
	it('arrive en bloc de code `tri` avec son texte', () => {
		expect(markdownToTipTap(BLOC).content?.[0]).toEqual({
			type: 'codeBlock',
			attrs: { language: 'tri' },
			content: [{ type: 'text', text: 'valeurs: 5 ; 2 ; 4\nlégende: Trois barres' }]
		});
	});

	it('repart en ```tri identique', () => {
		expect(tipTapToMarkdown(markdownToTipTap(BLOC)).trim()).toBe(BLOC);
	});

	it('garde un bloc en erreur au lieu de le faire disparaître', () => {
		const json = markdownToTipTap('```tri\nvaleurs: 12\n```');
		expect(json.content?.[0]?.attrs).toEqual({ language: 'tri' });
	});

	it('garde un bloc ```tri dans un item de liste', () => {
		const md = '1. Regarde :\n\n   ```tri\n   valeurs: 10 ; 15\n   légende: Deux barres\n   ```';
		const out = tipTapToMarkdown(markdownToTipTap(md));
		expect(out).toContain('```tri');
		expect(out).toContain('légende: Deux barres');
	});
});
