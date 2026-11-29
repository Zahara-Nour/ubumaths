/**
 * Bloc ```motif dans l'éditeur riche : un bloc de code `motif` porte le texte source, retraits
 * du dessin compris (comme ```yohaku), y compris un bloc en erreur — sinon le bloc
 * disparaîtrait à l'enregistrement.
 */
import { describe, expect, it } from 'vitest';
import { markdownToTipTap } from '../markdown-import';
import { tipTapToMarkdown } from '../markdown-export';

const CORPS = 'pieces: allumettes\netape:\n  +-+\n  | |\n  +-+\netape:\n  +-+-+\n  | | |\n  +-+-+';
const BLOC = '```motif\n' + CORPS + '\n```';

describe('bloc ```motif — aller-retour de l’éditeur riche', () => {
	it('arrive en bloc de code `motif` avec son texte, retraits compris', () => {
		expect(markdownToTipTap(BLOC).content?.[0]).toEqual({
			type: 'codeBlock',
			attrs: { language: 'motif' },
			content: [{ type: 'text', text: CORPS }]
		});
	});

	it('repart en ```motif identique', () => {
		expect(tipTapToMarkdown(markdownToTipTap(BLOC)).trim()).toBe(BLOC);
	});

	it('garde un bloc en erreur au lieu de le faire disparaître', () => {
		const json = markdownToTipTap('```motif\npieces: billes\n```');
		expect(json.content?.[0]?.attrs).toEqual({ language: 'motif' });
	});

	it('garde un bloc ```motif dans un item de liste', () => {
		const md =
			'1. Continue :\n\n   ```motif\n   pieces: jetons\n   etape:\n     o\n   etape:\n     o o\n   ```';
		const out = tipTapToMarkdown(markdownToTipTap(md));
		expect(out).toContain('```motif');
		expect(out).toContain('pieces: jetons');
		expect(out).toContain('  o o');
	});
});
