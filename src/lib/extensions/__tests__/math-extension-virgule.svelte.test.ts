/**
 * Champ de formule de l'éditeur : virgule nue entre deux chiffres (ADR 0059).
 *
 * Un énoncé écrit `$-0,05x^2$` s'affiche « −0,05 » dans l'aperçu et au PDF ; le
 * champ MathLive de l'éditeur le montrait « −0, 05 » (virgule de ponctuation).
 * Le champ montre la virgule décimale `{,}` ; le nœud n'est réécrit qu'à la
 * prochaine modification (aucune transaction à l'ouverture).
 */

import { describe, it, expect, afterEach } from 'vitest';
import { Editor, type JSONContent } from '@tiptap/core';
import StarterKit from '@tiptap/starter-kit';
import 'mathlive';
import { MathInline, MathBlock } from '../math-extension';

// ============================================================================
// OUTILS
// ============================================================================

const pause = (ms: number) => new Promise((r) => setTimeout(r, ms));

let editor: Editor | null = null;

afterEach(() => {
	editor?.destroy();
	editor = null;
	document.body.innerHTML = '';
});

async function editeur(content: JSONContent[]): Promise<Editor> {
	const element = document.createElement('div');
	document.body.appendChild(element);
	editor = new Editor({
		element,
		extensions: [StarterKit, MathInline, MathBlock],
		content: { type: 'doc', content }
	});
	await pause(100);
	return editor;
}

function valeurDuChamp(selecteur: string): string {
	const champ = document.querySelector(`${selecteur} math-field`) as
		(HTMLElement & { value: string }) | null;
	if (!champ) throw new Error(`aucun champ dans ${selecteur}`);
	return champ.value;
}

function latexDuNoeud(e: Editor, type: string): string {
	let latex = '';
	e.state.doc.descendants((n) => {
		if (!latex && n.type.name === type) latex = String(n.attrs.latex);
	});
	return latex;
}

// ============================================================================
// TESTS
// ============================================================================

describe('champ de formule : virgule nue entre deux chiffres', () => {
	it('formule en ligne : le champ montre {,}, le nœud reste tel quel', async () => {
		const e = await editeur([
			{
				type: 'paragraph',
				content: [{ type: 'mathInline', attrs: { latex: 'h(x)=-0,05x^2+1,8x+2' } }]
			}
		]);
		expect(valeurDuChamp('.math-inline-wrapper').replace(/\s/g, '')).toBe(
			'h(x)=-0{,}05x^2+1{,}8x+2'
		);
		expect(latexDuNoeud(e, 'mathInline')).toBe('h(x)=-0,05x^2+1,8x+2');
	});

	it('formule centrée : le champ montre {,}', async () => {
		await editeur([{ type: 'mathBlock', attrs: { latex: '0,12345' } }]);
		expect(valeurDuChamp('.math-block-inner').replace(/\s/g, '')).toBe('0{,}12345');
	});

	it('ne touche ni « ; », ni une virgule entre lettres', async () => {
		await editeur([
			{
				type: 'paragraph',
				content: [{ type: 'mathInline', attrs: { latex: '\\{1;2\\}+f(x,y)' } }]
			}
		]);
		expect(valeurDuChamp('.math-inline-wrapper').replace(/\s/g, '')).toBe('\\{1;2\\}+f(x,y)');
	});
});
