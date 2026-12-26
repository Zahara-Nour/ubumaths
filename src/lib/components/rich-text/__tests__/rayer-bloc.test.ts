/**
 * Bloc ```rayer dans l'éditeur riche : un bloc de code `rayer` porte le texte
 * source (comme ```robot), y compris un bloc en erreur — sinon le bloc disparaîtrait à
 * l'enregistrement.
 */
import { describe, expect, it } from 'vitest';
import { markdownToTipTap } from '../markdown-import';
import { tipTapToMarkdown } from '../markdown-export';

const BLOC = '```rayer\ngrille: 4 x 4\nnombres: relatifs\nrayer: oui\n```';

describe('bloc ```rayer — aller-retour de l’éditeur riche', () => {
	it('arrive en bloc de code `rayer` avec son texte', () => {
		expect(markdownToTipTap(BLOC).content?.[0]).toEqual({
			type: 'codeBlock',
			attrs: { language: 'rayer' },
			content: [{ type: 'text', text: 'grille: 4 x 4\nnombres: relatifs\nrayer: oui' }]
		});
	});

	it('repart en ```rayer identique', () => {
		expect(tipTapToMarkdown(markdownToTipTap(BLOC)).trim()).toBe(BLOC);
	});

	it('garde un bloc en erreur au lieu de le faire disparaître', () => {
		const json = markdownToTipTap('```rayer\ngrille: 99\n```');
		expect(json.content?.[0]?.attrs).toEqual({ language: 'rayer' });
	});

	it('garde un bloc ```rayer dans un item de liste', () => {
		const md = '1. Regarde :\n\n   ```rayer\n   grille: 4 x 3\n   nombres: entiers\n   ```';
		const out = tipTapToMarkdown(markdownToTipTap(md));
		expect(out).toContain('```rayer');
		expect(out).toContain('nombres: entiers');
	});
});
