/**
 * Bloc ```tableur dans l'éditeur riche : un bloc de code `tableur` porte le texte source
 * (comme ```yohaku), y compris un bloc en erreur — sinon le bloc disparaîtrait à
 * l'enregistrement.
 */
import { describe, expect, it } from 'vitest';
import { markdownToTipTap } from '../markdown-import';
import { tipTapToMarkdown } from '../markdown-export';

const CORPS = '  | A      | B\n1 | Nombre | Double\n2 | 7      | ?\nattendu B2: =A2*2';
const BLOC = `\`\`\`tableur\n${CORPS}\n\`\`\``;

describe('bloc ```tableur — aller-retour de l’éditeur riche', () => {
	it('arrive en bloc de code `tableur` avec son texte', () => {
		expect(markdownToTipTap(BLOC).content?.[0]).toEqual({
			type: 'codeBlock',
			attrs: { language: 'tableur' },
			content: [{ type: 'text', text: CORPS }]
		});
	});

	it('repart en ```tableur identique', () => {
		expect(tipTapToMarkdown(markdownToTipTap(BLOC)).trim()).toBe(BLOC);
	});

	it('garde un bloc en erreur au lieu de le faire disparaître', () => {
		const json = markdownToTipTap('```tableur\n  | A | B\n1 | 7 | 14\n```');
		expect(json.content?.[0]?.attrs).toEqual({ language: 'tableur' });
	});

	it('garde un bloc ```tableur dans un item de liste', () => {
		const md =
			'1. Formule :\n\n   ```tableur\n     | A | B\n   1 | 7 | ?\n   attendu B1: =A1*2\n   ```';
		const out = tipTapToMarkdown(markdownToTipTap(md));
		expect(out).toContain('```tableur');
		expect(out).toContain('attendu B1: =A1*2');
	});
});
