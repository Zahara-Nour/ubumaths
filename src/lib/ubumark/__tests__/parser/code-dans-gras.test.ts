/**
 * Code en ligne dans du gras ou de l'italique (écart V368)
 *
 * `**réponse `nb_termes`**` gardait ses astérisques : le gras s'arrêtait au premier
 * `_` ou `*`, même à l'intérieur du code.
 */
import { describe, it, expect } from 'vitest';
import { parseMarkdown } from '#lib/ubumark/index.ts';

function inline(md: string) {
	const [block] = parseMarkdown(md).children;
	if (block.type !== 'paragraph') throw new Error(`paragraphe attendu, reçu ${block.type}`);
	return block.children;
}

describe('code en ligne dans une mise en forme', () => {
	it.each(['nb_termes', 'x**2', 'a*b', '__init__', 'x'])('gras autour de `%s`', (code) => {
		expect(inline(`**réponse \`${code}\` ici** fin`)).toEqual([
			{ type: 'text', content: 'réponse ', bold: true },
			{ type: 'text', content: code, code: true, bold: true },
			{ type: 'text', content: ' ici', bold: true },
			{ type: 'text', content: ' fin' }
		]);
	});

	it('italique autour d’un code à `_`', () => {
		expect(inline('*voir `nb_termes`*')).toEqual([
			{ type: 'text', content: 'voir ', italic: true },
			{ type: 'text', content: 'nb_termes', code: true, italic: true }
		]);
	});

	it('gras écrit avec `__`', () => {
		expect(inline('__voir `nb_termes`__')).toEqual([
			{ type: 'text', content: 'voir ', bold: true },
			{ type: 'text', content: 'nb_termes', code: true, bold: true }
		]);
	});

	it('accent grave jamais refermé : affiché tel quel dans le gras', () => {
		expect(inline('**un ` seul**')).toEqual([{ type: 'text', content: 'un ` seul', bold: true }]);
	});

	it('accent grave isolé dans un gras, code plus loin : le code l’emporte (CommonMark)', () => {
		expect(inline('**l`a** puis `x`').filter((n) => n.type === 'text' && n.code)).toEqual([
			{ type: 'text', content: 'a** puis ', code: true }
		]);
	});

	it('beaucoup de codes sans gras refermé : lecture rapide', () => {
		const start = performance.now();
		inline('**' + '`a` '.repeat(2000));
		expect(performance.now() - start).toBeLessThan(2000);
	});
});
