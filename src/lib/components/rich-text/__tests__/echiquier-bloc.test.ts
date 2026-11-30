/**
 * Bloc ```echiquier dans l'éditeur riche : un bloc de code `echiquier` porte le texte source
 * (comme ```yohaku), y compris un bloc en erreur — sinon le bloc disparaîtrait à
 * l'enregistrement.
 */
import { describe, expect, it } from 'vitest';
import { markdownToTipTap } from '../markdown-import';
import { tipTapToMarkdown } from '../markdown-export';

const CORPS = 'lignes: masse ; prix\ncolonnes: pommes\ncases: 5 kg ; ?\nconstruire: oui';
const BLOC = '```echiquier\n' + CORPS + '\n```';

describe('bloc ```echiquier — aller-retour de l’éditeur riche', () => {
	it('arrive en bloc de code `echiquier` avec son texte', () => {
		expect(markdownToTipTap(BLOC).content?.[0]).toEqual({
			type: 'codeBlock',
			attrs: { language: 'echiquier' },
			content: [{ type: 'text', text: CORPS }]
		});
	});

	it('repart en ```echiquier identique', () => {
		expect(tipTapToMarkdown(markdownToTipTap(BLOC)).trim()).toBe(BLOC);
	});

	it('garde un bloc en erreur au lieu de le faire disparaître', () => {
		const json = markdownToTipTap('```echiquier\nlignes: a\n```');
		expect(json.content?.[0]?.attrs).toEqual({ language: 'echiquier' });
	});

	it('garde un bloc ```echiquier dans un item de liste', () => {
		const md =
			'1. Construis :\n\n   ```echiquier\n   lignes: masse\n   colonnes: pommes\n   cases: 5 kg\n   ```';
		const out = tipTapToMarkdown(markdownToTipTap(md));
		expect(out).toContain('```echiquier');
		expect(out).toContain('colonnes: pommes');
	});
});
