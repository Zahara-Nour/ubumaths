/**
 * Bloc ```traverser dans l'éditeur riche : un bloc de code `traverser` porte le texte
 * source (comme ```robot), y compris un bloc en erreur — sinon le bloc disparaîtrait à
 * l'enregistrement.
 */
import { describe, expect, it } from 'vitest';
import { markdownToTipTap } from '../markdown-import';
import { tipTapToMarkdown } from '../markdown-export';

const BLOC = '```traverser\ngrille: 3 x 3\ncontrôles: multiple\ntraverser: oui\n```';

describe('bloc ```traverser — aller-retour de l’éditeur riche', () => {
	it('arrive en bloc de code `traverser` avec son texte', () => {
		expect(markdownToTipTap(BLOC).content?.[0]).toEqual({
			type: 'codeBlock',
			attrs: { language: 'traverser' },
			content: [{ type: 'text', text: 'grille: 3 x 3\ncontrôles: multiple\ntraverser: oui' }]
		});
	});

	it('repart en ```traverser identique', () => {
		expect(tipTapToMarkdown(markdownToTipTap(BLOC)).trim()).toBe(BLOC);
	});

	it('garde un bloc en erreur au lieu de le faire disparaître', () => {
		const json = markdownToTipTap('```traverser\ngrille: 99\n```');
		expect(json.content?.[0]?.attrs).toEqual({ language: 'traverser' });
	});

	it('garde un bloc ```traverser dans un item de liste', () => {
		const md = '1. Regarde :\n\n   ```traverser\n   grille: 4 x 3\n   contrôles: aucun\n   ```';
		const out = tipTapToMarkdown(markdownToTipTap(md));
		expect(out).toContain('```traverser');
		expect(out).toContain('contrôles: aucun');
	});
});
