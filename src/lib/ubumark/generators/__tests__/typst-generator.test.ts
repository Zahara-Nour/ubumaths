/**
 * Typst Generator Tests
 * =====================
 *
 * Unit tests for the Typst generation module.
 */

import { describe, it, expect } from 'vitest';
import {
	escapeTypst,
	escapeTypstBrackets,
	resolveImagePath,
	generateTypst,
	transpileImage,
	markdownToTypst,
	convertLatexToTypstMath
} from '../typst-generator';
import type {
	DocumentNode,
	ImageNode,
	ResolvedTypstTranspilerOptions
} from '#lib/exercises/types.ts';

/** Corps du document, après l’en-tête de lisibilité (règles et fonctions d’items). */
const corps = (typst: string) => typst.split('// ubumark: fin de l’en-tête')[1] ?? typst;

describe('escapeTypst', () => {
	it('case à cocher ☐ : une vraie case dessinée, pas le caractère (trop petit sur papier)', () => {
		const typst = escapeTypst('☐ Oui');
		expect(typst).not.toContain('☐');
		expect(typst).toMatch(/^#box\(width: 0\.85em, height: 0\.85em, stroke: 0\.6pt[^)]*\) Oui$/);
		// Sans crochets : le corrigé repasse par un échappement des crochets
		expect(typst).not.toMatch(/[[\]]/);
	});

	it('case cochée ☑ : la même case, avec une coche', () => {
		const typst = escapeTypst('☑ Non');
		expect(typst).not.toContain('☑');
		expect(typst).toContain('#box(width: 0.85em, height: 0.85em, stroke: 0.6pt');
		expect(typst).toContain('✓');
		expect(typst.endsWith(')) Non')).toBe(true);
		expect(typst).not.toMatch(/[[\]]/);
	});

	it('should escape hash character', () => {
		expect(escapeTypst('#')).toBe('\\#');
	});

	it('should escape dollar sign', () => {
		expect(escapeTypst('$')).toBe('\\$');
	});

	it('should escape at sign', () => {
		expect(escapeTypst('@')).toBe('\\@');
	});

	it('should escape asterisk', () => {
		expect(escapeTypst('*')).toBe('\\*');
	});

	it('should escape underscore', () => {
		expect(escapeTypst('_')).toBe('\\_');
	});

	it('should escape backtick', () => {
		expect(escapeTypst('`')).toBe('\\`');
	});

	it('should escape angle brackets', () => {
		expect(escapeTypst('<')).toBe('\\<');
		expect(escapeTypst('>')).toBe('\\>');
	});

	it('should escape backslash', () => {
		expect(escapeTypst('\\')).toBe('\\\\');
	});

	it('should escape multiple characters', () => {
		const result = escapeTypst('Price: $10 @ 20% off #sale');
		expect(result).toContain('\\$');
		expect(result).toContain('\\@');
		expect(result).toContain('\\#');
	});

	it('should not escape regular text', () => {
		expect(escapeTypst('Hello World')).toBe('Hello World');
		expect(escapeTypst('abc123')).toBe('abc123');
	});

	it('should handle empty string', () => {
		expect(escapeTypst('')).toBe('');
	});
});

describe('escapeTypstBrackets', () => {
	it('should escape square brackets', () => {
		const result = escapeTypstBrackets('[test]');
		expect(result).toContain('\\[');
		expect(result).toContain('\\]');
	});

	it('should escape both standard chars and brackets', () => {
		const result = escapeTypstBrackets('Price: $10 [sale]');
		expect(result).toContain('\\$');
		expect(result).toContain('\\[');
		expect(result).toContain('\\]');
	});
});

describe('resolveImagePath', () => {
	it('should resolve relative path with base path', () => {
		const result = resolveImagePath('image.png', '/exercises');
		expect(result).toBe('/exercises/image.png');
	});

	it('should keep absolute path as-is', () => {
		const result = resolveImagePath('/abs/path/image.png', '/exercises');
		expect(result).toBe('/abs/path/image.png');
	});

	it('should keep URL as-is', () => {
		const result = resolveImagePath('https://example.com/path/image.png', '');
		expect(result).toBe('https://example.com/path/image.png');
	});

	it('should keep URL with base path as-is (URL takes precedence)', () => {
		const result = resolveImagePath('https://example.com/path/image.png', '/local');
		expect(result).toBe('https://example.com/path/image.png');
	});

	it('should handle relative path without base path', () => {
		const result = resolveImagePath('exercises/image.png', '');
		expect(result).toBe('exercises/image.png');
	});
});

describe('generateTypst', () => {
	it('should generate document with setup', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'paragraph',
					children: [{ type: 'text', content: 'Hello World' }]
				}
			]
		};

		const typst = generateTypst(ast);

		expect(typst).toContain('#set page');
		expect(typst).toContain('#set text');
		expect(typst).toContain('Hello World');
	});

	it('should generate document without setup when disabled', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'paragraph',
					children: [{ type: 'text', content: 'Content' }]
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).not.toContain('#set page');
		expect(typst).not.toContain('#set text');
		expect(typst).toContain('Content');
	});

	it('should generate paragraph with text', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'paragraph',
					children: [{ type: 'text', content: 'Simple paragraph' }]
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('Simple paragraph');
	});

	it('should generate inline math with proper baseline alignment', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'paragraph',
					children: [
						{ type: 'text', content: 'Calculate ' },
						{ type: 'math-inline', expression: 'x^2', syntax: 'latex' },
						{ type: 'text', content: ' please' }
					]
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('Calculate');
		// Inline math without box wrapper for proper baseline alignment
		expect(typst).toContain('$x^2$');
		expect(corps(typst)).not.toContain('#box');
		expect(typst).toContain('please');
	});

	it('should generate inline math with limits without box or display mode', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'paragraph',
					children: [
						{ type: 'text', content: 'Calculate ' },
						{ type: 'math-inline', expression: '\\lim_{n \\to +\\infty} u_n', syntax: 'latex' },
						{ type: 'text', content: ' please' }
					]
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// All inline math uses standard inline mode like LaTeX
		// No box wrapper for proper baseline alignment
		expect(corps(typst)).not.toContain('#box');
		expect(typst).not.toContain('display(');
		expect(typst).toContain('lim');
	});

	it('should not use display mode for simple inline math', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'paragraph',
					children: [{ type: 'math-inline', expression: 'x + y', syntax: 'latex' }]
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// Simple math should not use display()
		expect(typst).toContain('$x + y$');
		expect(typst).not.toContain('display');
	});

	it('should generate block math', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'math-block',
					expression: '\\int_0^\\pi \\sin(x) dx',
					syntax: 'latex'
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('$');
		// LaTeX is now converted to Typst syntax
		// Typst "dif" operator produces upright d for differentials
		expect(typst).toContain('integral_0^pi sin(x) dif x');
	});

	it('should generate ordered list', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'list',
					ordered: true,
					items: [
						{
							type: 'list-item',
							children: [
								{
									type: 'paragraph',
									children: [{ type: 'text', content: 'First' }]
								}
							]
						},
						{
							type: 'list-item',
							children: [
								{
									type: 'paragraph',
									children: [{ type: 'text', content: 'Second' }]
								}
							]
						}
					]
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// Numéro calculé par Typst, placé dans la première ligne de l'item (ubu-item)
		expect(typst).toContain('#ubu-item(numbering("1)", 1), w: "1)")[First]');
		expect(typst).toContain('[First]');
		expect(typst).toContain('[Second]');
	});

	it('numbers nested ordered lists 1) then a) then i)', async () => {
		const markdown = '1. Un\n   1. Deux\n      1. Trois';

		const typst = await markdownToTypst(markdown, { includeSetup: false });

		// Hiérarchie de l'établissement : chiffre, puis lettre, puis romain
		const patterns = [...typst.matchAll(/#ubu-item\(numbering\("([^"]+)", 1\), w:/g)].map(
			(m) => m[1]
		);
		expect(patterns).toEqual(['1)', 'a)', 'i)']);
	});

	it('should generate ordered list with custom start number', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'list',
					ordered: true,
					start: 3,
					items: [
						{
							type: 'list-item',
							children: [
								{
									type: 'paragraph',
									children: [{ type: 'text', content: 'Third item' }]
								}
							]
						},
						{
							type: 'list-item',
							children: [
								{
									type: 'paragraph',
									children: [{ type: 'text', content: 'Fourth item' }]
								}
							]
						}
					]
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// Le numéro de départ est celui du premier item
		expect(typst).toContain('#ubu-item(numbering("1)", 3), w: "3)")[Third item]');
		expect(typst).toContain('[Third item]');
		expect(typst).toContain('[Fourth item]');
	});

	it('should generate unordered list', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'list',
					ordered: false,
					items: [
						{
							type: 'list-item',
							children: [
								{
									type: 'paragraph',
									children: [{ type: 'text', content: 'Item' }]
								}
							]
						}
					]
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// Puce dans la première ligne de l'item (ubu-item)
		expect(typst).toContain('#ubu-item([•], w: "•")[Item]');
		expect(typst).toContain('[Item]');
	});

	it('should generate table', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'table',
					header: [
						{ content: 'x', align: 'left' },
						{ content: 'f(x)', align: 'left' }
					],
					rows: [
						[
							{ content: '0', align: 'left' },
							{ content: '0', align: 'left' }
						],
						[
							{ content: '1', align: 'left' },
							{ content: '2', align: 'left' }
						]
					],
					alignments: ['left', 'left']
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('#table');
		expect(typst).toContain('columns:');
		expect(typst).toContain('f(x)');
	});

	it('should generate basic image', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'image',
					src: 'image.png',
					alt: 'Test image'
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('#image');
		expect(typst).toContain('image.png');
		expect(typst).toContain('#align');
	});

	it('should include title and author when provided', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: []
		};

		const typst = generateTypst(ast, {
			title: 'Test Document',
			author: 'Test Author'
		});

		expect(typst).toContain('Test Document');
		expect(typst).toContain('Test Author');
		expect(typst).toContain('17pt');
		expect(typst).toContain('12pt');
	});

	it('should customize document options', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: []
		};

		const typst = generateTypst(ast, {
			paperSize: 'us-letter',
			fontSize: 12
		});

		expect(typst).toContain('us-letter');
		expect(typst).toContain('12pt');
	});

	it('should generate horizontal rule', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'horizontal-rule'
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('#line(length: 100%)');
	});
});

describe('markdownToTypst', () => {
	it('should convert simple markdown to Typst', async () => {
		const markdown = 'Calculate $x^2$ please';

		const typst = await markdownToTypst(markdown, { includeSetup: false });

		expect(typst).toContain('Calculate');
		expect(typst).toContain('$x^2$');
		expect(typst).toContain('please');
	});

	it('should handle markdown with lists', async () => {
		const markdown = '1. First\n2. Second\n3. Third';

		const typst = await markdownToTypst(markdown, { includeSetup: false });

		// Numéro calculé par Typst, dans la première ligne de l'item
		expect(typst).toContain('#ubu-item(numbering("1)", 1), w: "1)")[First]');
		expect(typst).toContain('[First]');
		expect(typst).toContain('[Second]');
		expect(typst).toContain('[Third]');
	});

	it('should generate complete document by default', async () => {
		const markdown = 'Simple text';

		const typst = await markdownToTypst(markdown);

		expect(typst).toContain('#set page');
		expect(typst).toContain('#set text');
	});

	it('should handle markdown with blockquotes', async () => {
		const markdown = '> This is a quoted text\n> with multiple lines';

		const typst = await markdownToTypst(markdown, { includeSetup: false });

		expect(typst).toContain('#quote');
		expect(typst).toContain('block: true');
	});

	it('should handle markdown with code blocks', async () => {
		const markdown = '```javascript\nconst x = 1;\n```';

		const typst = await markdownToTypst(markdown, { includeSetup: false });

		// Language is stripped to avoid syntax highlighting in PDF
		expect(typst).toContain('```\n');
		expect(typst).toContain('const x = 1;');
	});
});

describe('Blockquote Generation', () => {
	it('should generate simple blockquote', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'blockquote',
					children: [
						{
							type: 'paragraph',
							children: [{ type: 'text', content: 'Quoted text' }]
						}
					]
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('#quote(block: true)');
		expect(typst).toContain('Quoted text');
	});

	it('should generate blockquote with formatted content', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'blockquote',
					children: [
						{
							type: 'paragraph',
							children: [
								{ type: 'text', content: 'This is ', bold: false },
								{ type: 'text', content: 'important', bold: true },
								{ type: 'text', content: ' text' }
							]
						}
					]
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('#quote(block: true)');
		expect(typst).toContain('*important*');
	});
});

describe('Code Block Generation', () => {
	it('should generate code block without language', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'code-block',
					code: 'const x = 1;'
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('```');
		expect(typst).toContain('const x = 1;');
	});

	it('should generate code block without language (no syntax highlighting)', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'code-block',
					code: 'function hello() {\n  console.log("Hello");\n}',
					language: 'javascript'
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// Language is stripped to avoid syntax highlighting in PDF
		expect(typst).toContain('```\n');
		expect(typst).not.toContain('```javascript');
		expect(typst).toContain('function hello()');
		expect(typst).toContain('console.log("Hello")');
	});

	it('should preserve code content exactly', () => {
		const code = '  indented\n    double indented\n\nwith empty line';
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'code-block',
					code: code
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain(code);
	});
});

describe('Image Generation - Basic', () => {
	const defaultOptions: ResolvedTypstTranspilerOptions = {
		paperSize: 'a4',
		fontSize: 11,
		language: 'fr',
		imageBasePath: '',
		includeSetup: false,
		title: '',
		author: ''
	};

	it('should generate basic image without attributes (default medium size, center)', () => {
		const node: ImageNode = {
			type: 'image',
			src: 'diagram.png'
		};

		const result = transpileImage(node, defaultOptions);

		expect(result).toContain('#image');
		expect(result).toContain('width: 50%');
		expect(result).toContain('diagram.png');
		expect(result).toContain('#align(center)');
	});
});

describe('Image Generation - Size Classes', () => {
	const defaultOptions: ResolvedTypstTranspilerOptions = {
		paperSize: 'a4',
		fontSize: 11,
		language: 'fr',
		imageBasePath: '',
		includeSetup: false,
		title: '',
		author: ''
	};

	it('should generate image with sizeClass small', () => {
		const node: ImageNode = {
			type: 'image',
			src: 'small-img.png',
			sizeClass: 'small'
		};

		const result = transpileImage(node, defaultOptions);

		expect(result).toContain('width: 25%');
	});

	it('should generate image with sizeClass medium', () => {
		const node: ImageNode = {
			type: 'image',
			src: 'medium-img.png',
			sizeClass: 'medium'
		};

		const result = transpileImage(node, defaultOptions);

		expect(result).toContain('width: 50%');
	});

	it('should generate image with sizeClass large', () => {
		const node: ImageNode = {
			type: 'image',
			src: 'large-img.png',
			sizeClass: 'large'
		};

		const result = transpileImage(node, defaultOptions);

		expect(result).toContain('width: 75%');
	});

	it('should generate image with sizeClass full', () => {
		const node: ImageNode = {
			type: 'image',
			src: 'full-img.png',
			sizeClass: 'full'
		};

		const result = transpileImage(node, defaultOptions);

		expect(result).toContain('width: 100%');
	});
});

describe('Image Generation - Width Percent', () => {
	const defaultOptions: ResolvedTypstTranspilerOptions = {
		paperSize: 'a4',
		fontSize: 11,
		language: 'fr',
		imageBasePath: '',
		includeSetup: false,
		title: '',
		author: ''
	};

	it('should generate image with widthPercent (overrides sizeClass)', () => {
		const node: ImageNode = {
			type: 'image',
			src: 'custom-width.png',
			sizeClass: 'small', // Should be ignored
			widthPercent: 60
		};

		const result = transpileImage(node, defaultOptions);

		expect(result).toContain('width: 60%');
		expect(result).not.toContain('width: 25%'); // small sizeClass width should NOT appear
	});

	it('should handle widthPercent at 100', () => {
		const node: ImageNode = {
			type: 'image',
			src: 'full-width.png',
			widthPercent: 100
		};

		const result = transpileImage(node, defaultOptions);

		expect(result).toContain('width: 100%');
	});

	it('should handle widthPercent at boundaries', () => {
		const node: ImageNode = {
			type: 'image',
			src: 'test.png',
			widthPercent: 0
		};

		const result = transpileImage(node, defaultOptions);

		expect(result).toContain('width: 0%');
	});
});

describe('Image Generation - Alignment', () => {
	const defaultOptions: ResolvedTypstTranspilerOptions = {
		paperSize: 'a4',
		fontSize: 11,
		language: 'fr',
		imageBasePath: '',
		includeSetup: false,
		title: '',
		author: ''
	};

	it('should generate image with left alignment', () => {
		const node: ImageNode = {
			type: 'image',
			src: 'left-img.png',
			alignment: 'left'
		};

		const result = transpileImage(node, defaultOptions);

		expect(result).toContain('#align(left)');
	});

	it('should generate image with center alignment (default)', () => {
		const node: ImageNode = {
			type: 'image',
			src: 'center-img.png',
			alignment: 'center'
		};

		const result = transpileImage(node, defaultOptions);

		expect(result).toContain('#align(center)');
	});

	it('should generate image with right alignment', () => {
		const node: ImageNode = {
			type: 'image',
			src: 'right-img.png',
			alignment: 'right'
		};

		const result = transpileImage(node, defaultOptions);

		expect(result).toContain('#align(right)');
	});
});

describe('Image Generation - Caption (Figure)', () => {
	const defaultOptions: ResolvedTypstTranspilerOptions = {
		paperSize: 'a4',
		fontSize: 11,
		language: 'fr',
		imageBasePath: '',
		includeSetup: false,
		title: '',
		author: ''
	};

	it('should generate image with caption in figure', () => {
		const node: ImageNode = {
			type: 'image',
			src: 'figure.png',
			caption: 'Figure 1: Test diagram'
		};

		const result = transpileImage(node, defaultOptions);

		expect(result).toContain('#figure(');
		expect(result).toContain('image("figure.png"');
		expect(result).toContain('caption: [Figure 1: Test diagram]');
	});

	it('should escape special characters in caption', () => {
		const node: ImageNode = {
			type: 'image',
			src: 'figure.png',
			caption: 'Price: $10 @ [store]'
		};

		const result = transpileImage(node, defaultOptions);

		expect(result).toContain('#figure(');
		expect(result).toContain('\\$');
		expect(result).toContain('\\@');
		expect(result).toContain('\\[');
		expect(result).toContain('\\]');
	});
});

describe('Image Generation - Inline', () => {
	const defaultOptions: ResolvedTypstTranspilerOptions = {
		paperSize: 'a4',
		fontSize: 11,
		language: 'fr',
		imageBasePath: '',
		includeSetup: false,
		title: '',
		author: ''
	};

	it('should generate inline image', () => {
		const node: ImageNode = {
			type: 'image',
			src: 'icon.png',
			sizeClass: 'inline'
		};

		const result = transpileImage(node, defaultOptions);

		expect(result).toContain('#box(height: 1em)');
		expect(result).toContain('#image("icon.png")');
		// Inline images should not have alignment or figure
		expect(result).not.toContain('#align');
		expect(result).not.toContain('#figure');
	});
});

describe('Image Generation - All Attributes Combined', () => {
	const defaultOptions: ResolvedTypstTranspilerOptions = {
		paperSize: 'a4',
		fontSize: 11,
		language: 'fr',
		imageBasePath: '',
		includeSetup: false,
		title: '',
		author: ''
	};

	it('should generate image with all attributes combined', () => {
		const node: ImageNode = {
			type: 'image',
			src: 'complex.png',
			widthPercent: 80,
			alignment: 'left',
			caption: 'A complex figure',
			alt: 'Complex diagram'
		};

		const result = transpileImage(node, defaultOptions);

		expect(result).toContain('#figure(');
		expect(result).toContain('width: 80%');
		expect(result).toContain('caption: [A complex figure]');
		// Note: alt text is not used in Typst output
	});

	it('should handle sizeClass with caption but no widthPercent', () => {
		const node: ImageNode = {
			type: 'image',
			src: 'sized-caption.png',
			sizeClass: 'large',
			caption: 'Large figure with caption'
		};

		const result = transpileImage(node, defaultOptions);

		expect(result).toContain('#figure(');
		expect(result).toContain('width: 75%');
		expect(result).toContain('caption: [Large figure with caption]');
	});
});

describe('Image Generation - Aspect Ratio Handling', () => {
	const defaultOptions: ResolvedTypstTranspilerOptions = {
		paperSize: 'a4',
		fontSize: 11,
		language: 'fr',
		imageBasePath: '',
		includeSetup: false,
		title: '',
		author: ''
	};

	it('should handle very wide images (panoramic)', () => {
		const node: ImageNode = {
			type: 'image',
			src: 'panorama.png',
			originalWidth: 1200,
			originalHeight: 300 // 4:1 ratio (> 3:1)
		};

		const result = transpileImage(node, defaultOptions);

		// Should add height constraint for very wide images
		expect(result).toContain('height: auto');
	});

	it('should handle very tall images', () => {
		const node: ImageNode = {
			type: 'image',
			src: 'tall.png',
			originalWidth: 200,
			originalHeight: 800 // 1:4 ratio (< 1:3)
		};

		const result = transpileImage(node, defaultOptions);

		// Should constrain width for very tall images
		expect(result).toContain('width: 50%');
	});

	it('should not add constraints for normal aspect ratio', () => {
		const node: ImageNode = {
			type: 'image',
			src: 'normal.png',
			originalWidth: 800,
			originalHeight: 600 // 4:3 ratio (normal)
		};

		const result = transpileImage(node, defaultOptions);

		expect(result).not.toContain('height: auto');
		// Should use default medium size
		expect(result).toContain('width: 50%');
	});
});

describe('Image Generation - Path Resolution', () => {
	it('should resolve image path with base path', () => {
		const options: ResolvedTypstTranspilerOptions = {
			paperSize: 'a4',
			fontSize: 11,
			language: 'fr',
			imageBasePath: '/images',
			includeSetup: false,
			title: '',
			author: ''
		};

		const node: ImageNode = {
			type: 'image',
			src: 'subdir/image.png'
		};

		const result = transpileImage(node, options);

		expect(result).toContain('/images/subdir/image.png');
	});

	it('should use virtual paths for external URL images', () => {
		// External images are mapped to virtual paths for Typst WASM compatibility
		// The caller must fetch the images and map them using mapShadow
		const options: ResolvedTypstTranspilerOptions = {
			paperSize: 'a4',
			fontSize: 11,
			language: 'fr',
			imageBasePath: '',
			includeSetup: false,
			title: '',
			author: ''
		};

		const node: ImageNode = {
			type: 'image',
			src: 'https://example.com/path/to/remote-image.png',
			caption: 'Remote Image'
		};

		const result = transpileImage(node, options);

		// Should use virtual path and generate figure with caption
		expect(result).toContain('/virtual/images/');
		expect(result).toContain('.png');
		expect(result).toContain('image(');
		expect(result).toContain('Remote Image');
	});

	it('should track external image URLs for later fetching', async () => {
		const { clearTrackedExternalImages, getTrackedExternalImages } =
			await import('../typst-generator');

		const options: ResolvedTypstTranspilerOptions = {
			paperSize: 'a4',
			fontSize: 11,
			language: 'fr',
			imageBasePath: '',
			includeSetup: false,
			title: '',
			author: ''
		};

		// Clear before test
		clearTrackedExternalImages();

		const node: ImageNode = {
			type: 'image',
			src: 'https://example.com/tracked-image.png'
		};

		transpileImage(node, options);

		// Should have tracked the URL
		const tracked = getTrackedExternalImages();
		expect(tracked).toContain('https://example.com/tracked-image.png');
	});

	it('should generate inline image with virtual path for external images', () => {
		const options: ResolvedTypstTranspilerOptions = {
			paperSize: 'a4',
			fontSize: 11,
			language: 'fr',
			imageBasePath: '',
			includeSetup: false,
			title: '',
			author: ''
		};

		const node: ImageNode = {
			type: 'image',
			src: 'https://example.com/icon.png',
			sizeClass: 'inline'
		};

		const result = transpileImage(node, options);

		// Inline images should use box with virtual path
		expect(result).toContain('#box');
		expect(result).toContain('/virtual/images/');
		expect(result).toContain('#image');
	});
});

describe('Image Generation - Block Without Caption', () => {
	const defaultOptions: ResolvedTypstTranspilerOptions = {
		paperSize: 'a4',
		fontSize: 11,
		language: 'fr',
		imageBasePath: '',
		includeSetup: false,
		title: '',
		author: ''
	};

	it('should handle image without caption but with sizeClass (block, no figure)', () => {
		const node: ImageNode = {
			type: 'image',
			src: 'block-img.png',
			sizeClass: 'large',
			alignment: 'center'
		};

		const result = transpileImage(node, defaultOptions);

		// Should use #align wrapper, not #figure
		expect(result).toContain('#align(center)');
		expect(result).toContain('#image');
		expect(result).not.toContain('#figure');
	});
});

describe('Heading Generation', () => {
	it('should generate h1 heading', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'heading',
					level: 1,
					children: [{ type: 'text', content: 'Main Title' }]
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('= Main Title');
	});

	it('should generate h2 heading', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'heading',
					level: 2,
					children: [{ type: 'text', content: 'Section' }]
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('== Section');
	});

	it('should generate h3 heading', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'heading',
					level: 3,
					children: [{ type: 'text', content: 'Subsection' }]
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('=== Subsection');
	});

	it('should generate heading with formatting', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'heading',
					level: 1,
					children: [
						{ type: 'text', content: 'Title with ' },
						{ type: 'text', content: 'bold', bold: true },
						{ type: 'text', content: ' text' }
					]
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('= Title with *bold* text');
	});
});

describe('Text Formatting', () => {
	it('should generate bold text', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'paragraph',
					children: [{ type: 'text', content: 'Bold', bold: true }]
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('*Bold*');
	});

	// L19 : sans `;` final, un `(`, `[` ou `.lettre` collé après l'appel est lu comme
	// sa suite (`#emph[mot](voir)` → appel de contenu) et toute la fiche échoue
	describe.each([
		['italic', 'emph'],
		['strikethrough', 'strike'],
		['highlight', 'highlight']
	] as const)('%s collé à un caractère spécial', (flag, fonction) => {
		it.each(['(voir)', '[voir]', '.suite'])("termine l'appel avant « %s »", (suite) => {
			const ast: DocumentNode = {
				type: 'document',
				children: [
					{
						type: 'paragraph',
						children: [
							{ type: 'text', content: 'mot', [flag]: true },
							{ type: 'text', content: suite }
						]
					}
				]
			};

			const typst = generateTypst(ast, { includeSetup: false });

			expect(typst).toContain(`#${fonction}[mot];`);
		});
	});

	it('should generate italic text', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'paragraph',
					children: [{ type: 'text', content: 'Italic', italic: true }]
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('#emph[Italic]');
	});

	it('should generate inline code', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'paragraph',
					children: [{ type: 'text', content: 'code', code: true }]
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('`code`');
	});

	it('should preserve special characters in inline code without escaping', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'paragraph',
					children: [{ type: 'text', content: '10**(-4)', code: true }]
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// Special characters like * should NOT be escaped in inline code
		expect(typst).toContain('`10**(-4)`');
		expect(typst).not.toContain('\\*');
	});

	it('should unescape markdown escape sequences in inline code', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'paragraph',
					children: [{ type: 'text', content: '10\\*\\*(-4)', code: true }]
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// Escaped \* should become literal * in inline code
		expect(typst).toContain('`10**(-4)`');
		expect(typst).not.toContain('\\*');
	});

	it('should generate strikethrough text with #strike', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'paragraph',
					children: [
						{ type: 'text', content: 'This is ' },
						{ type: 'text', content: 'deleted', strikethrough: true },
						{ type: 'text', content: ' text' }
					]
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('This is');
		expect(typst).toContain('#strike[deleted]');
		expect(typst).toContain('text');
	});

	it('should generate highlighted text with #highlight', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'paragraph',
					children: [
						{ type: 'text', content: 'This is ' },
						{ type: 'text', content: 'important', highlight: true },
						{ type: 'text', content: ' text' }
					]
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('This is');
		expect(typst).toContain('#highlight[important]');
		expect(typst).toContain('text');
	});
});

describe('Edge Cases', () => {
	it('should handle empty document', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: []
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toBe('');
	});

	it('should handle nested lists', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'list',
					ordered: true,
					items: [
						{
							type: 'list-item',
							children: [
								{
									type: 'paragraph',
									children: [{ type: 'text', content: 'Parent' }]
								},
								{
									type: 'list',
									ordered: false,
									items: [
										{
											type: 'list-item',
											children: [
												{
													type: 'paragraph',
													children: [{ type: 'text', content: 'Child' }]
												}
											]
										}
									]
								}
							]
						}
					]
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// Liste numérotée, avec une sous-liste à puces
		expect(typst).toContain('#ubu-item(numbering("1)", 1), w: "1)", tete: [Parent])');
		expect(typst).toContain('Parent');
		expect(typst).toContain('#ubu-item([•], w: "•")');
		expect(typst).toContain('[Child]');
	});

	it('should handle table with different alignments', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'table',
					header: [
						{ content: 'Left', align: 'left' },
						{ content: 'Center', align: 'center' },
						{ content: 'Right', align: 'right' }
					],
					rows: [],
					alignments: ['left', 'center', 'right']
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('align: (left, center, right)');
	});

	it('should escape special characters in text', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'paragraph',
					children: [{ type: 'text', content: 'Price: $10 @ #sale' }]
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('\\$');
		expect(typst).toContain('\\@');
		expect(typst).toContain('\\#');
	});

	it('should handle line breaks', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'paragraph',
					children: [
						{ type: 'text', content: 'Line 1' },
						{ type: 'line-break', hard: true },
						{ type: 'text', content: 'Line 2' }
					]
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('Line 1');
		expect(typst).toContain('\\');
		expect(typst).toContain('Line 2');
	});
});

// ============================================================================
// LATEX TO TYPST MATH CONVERSION TESTS
// ============================================================================

describe('convertLatexToTypstMath - Unités (\\unit)', () => {
	// Le générateur LaTeX de mathAST écrit « 2~\unit{cm} » pour ~2[cm]~ ;
	// avant ce correctif le PDF affichait « 2 unitcm ».
	it('convertit une unité simple en romain, précédée d’une espace fine', () => {
		expect(convertLatexToTypstMath('2~\\unit{cm}')).toBe('2 thin upright("cm")');
	});

	it('garde les exposants d’une unité', () => {
		expect(convertLatexToTypstMath('3{,}5~\\unit{m^2}')).toBe('3","5 thin upright("m")^(2)');
		expect(convertLatexToTypstMath('3~\\unit{m.s^-1}')).toBe(
			'3 thin upright("m") dot.op upright("s")^(-1)'
		);
	});

	it('rend la barre d’une unité composée comme un symbole, pas comme une fraction', () => {
		expect(convertLatexToTypstMath('90~\\unit{km/h}')).toBe('90 thin upright("km")"/"upright("h")');
	});

	it('ne laisse jamais passer le nom de commande « unit »', () => {
		expect(convertLatexToTypstMath('\\unit{cm^3}')).not.toMatch(/unit"|"unit/);
	});
});

describe('convertLatexToTypstMath - Vectors and Accents', () => {
	it('should convert \\vec{x} to arrow(x)', () => {
		expect(convertLatexToTypstMath('\\vec{x}')).toBe('arrow(x)');
	});

	it('should convert \\vec{AB} to arrow(A B)', () => {
		expect(convertLatexToTypstMath('\\vec{AB}')).toBe('arrow(A B)');
	});

	it('should convert \\overrightarrow{MA} to arrow(M A)', () => {
		expect(convertLatexToTypstMath('\\overrightarrow{MA}')).toBe('arrow(M A)');
	});

	it('should convert complex overrightarrow expression', () => {
		expect(
			convertLatexToTypstMath('\\overrightarrow{MA} = \\overrightarrow{MI} + \\overrightarrow{IA}')
		).toBe('arrow(M A) = arrow(M I) + arrow(I A)');
	});

	it('should convert \\widehat{A} to hat(A)', () => {
		expect(convertLatexToTypstMath('\\widehat{A}')).toBe('hat(A)');
	});

	it('should convert \\hat{x} to hat(x)', () => {
		expect(convertLatexToTypstMath('\\hat{x}')).toBe('hat(x)');
	});

	it('should convert \\bar{x} to macron(x)', () => {
		expect(convertLatexToTypstMath('\\bar{x}')).toBe('macron(x)');
	});

	it('should convert \\tilde{x} to tilde(x)', () => {
		expect(convertLatexToTypstMath('\\tilde{x}')).toBe('tilde(x)');
	});

	it('should convert \\dot{x} to dot(x)', () => {
		expect(convertLatexToTypstMath('\\dot{x}')).toBe('dot(x)');
	});

	it('should convert \\ddot{x} to diaer(x)', () => {
		expect(convertLatexToTypstMath('\\ddot{x}')).toBe('diaer(x)');
	});

	it('should convert \\overline{AB} to overline(A B)', () => {
		expect(convertLatexToTypstMath('\\overline{AB}')).toBe('overline(A B)');
	});

	it('should convert \\overline with nested braces like \\overline{R_{n}}', () => {
		expect(convertLatexToTypstMath('\\overline{R_{n}}')).toBe('overline(R_(n))');
	});

	it('should convert complex nested overline like P_{\\overline{R_{n}}}', () => {
		expect(convertLatexToTypstMath('P_{\\overline{R_{n}}}')).toBe('P_(overline(R_(n)))');
	});

	it('should convert \\underline{x} to underline(x)', () => {
		expect(convertLatexToTypstMath('\\underline{x}')).toBe('underline(x)');
	});

	it('should convert \\underline with nested braces', () => {
		expect(convertLatexToTypstMath('\\underline{x_{i}}')).toBe('underline(x_(i))');
	});
});

describe('convertLatexToTypstMath - Norm (double bar)', () => {
	it('should convert standalone \\| pairs to || for norm notation', () => {
		expect(convertLatexToTypstMath('\\|\\vec{u}\\|')).toBe('||arrow(u)||');
	});

	it('should convert \\left\\|...\\right\\| to lr(||...||)', () => {
		expect(convertLatexToTypstMath('\\left\\|\\vec{u}\\right\\|')).toBe('lr(||arrow(u)||)');
	});

	it('should handle norm of overrightarrow', () => {
		expect(convertLatexToTypstMath('\\|\\overrightarrow{BC}\\|')).toBe('||arrow(B C)||');
	});

	it('should handle norm in product expression', () => {
		expect(
			convertLatexToTypstMath('\\|\\overrightarrow{BC}\\| \\times \\|\\overrightarrow{BA}\\|')
		).toBe('||arrow(B C)|| times ||arrow(B A)||');
	});
});

describe('convertLatexToTypstMath - Underbrace/Overbrace', () => {
	it('should convert \\underbrace{content}_{label}', () => {
		expect(
			convertLatexToTypstMath('\\underbrace{\\overrightarrow{DC} \\cdot \\overrightarrow{CB}}_{0}')
		).toBe('underbrace(arrow(D C) dot.c arrow(C B), 0)');
	});

	it('should convert \\overbrace{content}^{label}', () => {
		expect(convertLatexToTypstMath('\\overbrace{a + b + c}^{n}')).toBe('overbrace(a + b + c, n)');
	});

	it('should handle underbrace without label', () => {
		expect(convertLatexToTypstMath('\\underbrace{x + y}')).toBe('underbrace(x + y)');
	});
});

describe('convertLatexToTypstMath - Matrix environments', () => {
	it('should convert \\begin{pmatrix} column vector to mat()', () => {
		expect(convertLatexToTypstMath('\\begin{pmatrix} -2 \\\\ t \\end{pmatrix}')).toBe(
			'mat(delim: "(", -2; t)'
		);
	});

	it('should convert \\begin{pmatrix} 2x2 matrix to mat()', () => {
		expect(convertLatexToTypstMath('\\begin{pmatrix} a & b \\\\ c & d \\end{pmatrix}')).toBe(
			'mat(delim: "(", a, b; c, d)'
		);
	});

	it('should convert \\begin{bmatrix} to mat() with bracket delimiter', () => {
		expect(convertLatexToTypstMath('\\begin{bmatrix} 1 \\\\ 2 \\end{bmatrix}')).toBe(
			'mat(delim: "[", 1; 2)'
		);
	});

	it('should convert \\begin{vmatrix} to mat() with bar delimiter', () => {
		expect(convertLatexToTypstMath('\\begin{vmatrix} a & b \\\\ c & d \\end{vmatrix}')).toBe(
			'mat(delim: "|", a, b; c, d)'
		);
	});

	// Typst n'accepte qu'UN caractère (ou none) pour `delim` : "none" et "||" faisaient
	// échouer toute la fiche (« expected exactly one character », compilé le 2026-10-13)
	it('\\begin{matrix} : mat() sans délimiteur (none, pas la chaîne "none")', () => {
		expect(convertLatexToTypstMath('\\begin{matrix} a & b \\\\ c & d \\end{matrix}')).toBe(
			'mat(delim: #none, a, b; c, d)'
		);
	});

	it('\\begin{Vmatrix} : mat() à doubles barres, en un seul caractère ‖', () => {
		expect(convertLatexToTypstMath('\\begin{Vmatrix} a & b \\\\ c & d \\end{Vmatrix}')).toBe(
			'mat(delim: "‖", a, b; c, d)'
		);
	});

	it('should handle vector coordinates with expressions', () => {
		expect(
			convertLatexToTypstMath('\\begin{pmatrix} t+6 \\\\ 2t - \\dfrac{1}{2} \\end{pmatrix}')
		).toBe('mat(delim: "(", t+6; 2t - frac(1, 2))');
	});
});

describe('convertLatexToTypstMath - Ellipsis (Dots)', () => {
	it('\\dots comme \\ldots : points de suspension, pas le texte « dots »', () => {
		expect(convertLatexToTypstMath('1+2+\\dots+n')).toBe('1+2+...+n');
		expect(convertLatexToTypstMath('u_0, \\dots, u_n')).toBe(
			convertLatexToTypstMath('u_0, \\ldots, u_n')
		);
		// \dotsc, \dotsb (amsmath) : mêmes points
		expect(convertLatexToTypstMath('1+\\dotsb+n')).toBe('1+...+n');
	});

	it('should convert \\ldots to ...', () => {
		expect(convertLatexToTypstMath('\\ldots')).toBe('...');
	});

	it('should convert \\cdots to dots.c', () => {
		expect(convertLatexToTypstMath('\\cdots')).toBe('dots.c');
	});

	it('should convert \\vdots to dots.v', () => {
		expect(convertLatexToTypstMath('\\vdots')).toBe('dots.v');
	});

	it('should convert \\ddots to dots.down', () => {
		expect(convertLatexToTypstMath('\\ddots')).toBe('dots.down');
	});

	it('should convert 1, 2, \\ldots, n correctly', () => {
		expect(convertLatexToTypstMath('1, 2, \\ldots, n')).toBe('1, 2, ..., n');
	});
});

describe('convertLatexToTypstMath - Math Spaces', () => {
	it('should convert \\, to thin space with surrounding spaces', () => {
		expect(convertLatexToTypstMath('a\\,b')).toBe('a thin b');
	});

	it('should convert \\: to med space with surrounding spaces', () => {
		expect(convertLatexToTypstMath('a\\:b')).toBe('a med b');
	});

	it('should convert \\; to thick space with surrounding spaces', () => {
		expect(convertLatexToTypstMath('a\\;b')).toBe('a thick b');
	});

	it('converts the LaTeX control space \\  to a Typst space, not a line break', () => {
		// « au moins $400\ \text{m}^2$ » : en maths Typst, `\` suivi d'un espace
		// est un saut de ligne — « 400 » s'affichait au-dessus de « m² ».
		expect(convertLatexToTypstMath('400\\ \\text{m}^2')).toBe('400 space "m"^2');
		expect(convertLatexToTypstMath('5\\ x')).toBe('5 space x');
	});

	it('keeps the LaTeX line break \\\\ as a Typst line break', () => {
		expect(convertLatexToTypstMath('x \\\\ y')).toBe('x \\ y');
		expect(convertLatexToTypstMath('x\\\\ y')).toBe('x\\ y');
	});

	it('should convert \\! to negative thin space with surrounding spaces', () => {
		expect(convertLatexToTypstMath('a\\!b')).toBe('a negthin b');
	});

	it('should convert \\quad to quad with surrounding spaces', () => {
		expect(convertLatexToTypstMath('a\\quad b')).toBe('a quad  b');
	});

	it('should convert \\qquad to wide with surrounding spaces', () => {
		expect(convertLatexToTypstMath('a\\qquad b')).toBe('a wide  b');
	});

	it('should convert LaTeX tilde (~) to space', () => {
		// In LaTeX math, ~ is a non-breaking space
		// In Typst math, ~ would be interpreted as tilde symbol, so convert to space
		expect(convertLatexToTypstMath('a~b')).toBe('a b');
		// French intervals use symbol names to avoid delimiter matching
		expect(convertLatexToTypstMath(']-\\infty~;~1[')).toBe('bracket.r -infinity semi 1 bracket.l');
	});
});

describe('convertLatexToTypstMath - French Interval Notation', () => {
	it('should convert ]a;b[ open interval brackets to symbol names', () => {
		expect(convertLatexToTypstMath(']0~;~+\\infty[')).toBe('bracket.r 0 semi +infinity bracket.l');
	});

	it('should convert [a;b[ half-open interval brackets to symbol names', () => {
		expect(convertLatexToTypstMath('[1~;~+\\infty[')).toBe('bracket.l 1 semi +infinity bracket.l');
	});

	it('should convert ]a;b] half-open interval brackets to symbol names', () => {
		expect(convertLatexToTypstMath(']-\\infty~;~1]')).toBe('bracket.r -infinity semi 1 bracket.r');
	});

	it('should convert non-interval brackets to symbol names', () => {
		// Raw [ ] are replaced with bracket.l/bracket.r to avoid parser confusion
		// when math is inside content blocks (e.g., #enum items)
		expect(convertLatexToTypstMath('[a, b]')).toBe('bracket.l a, b bracket.r');
	});

	it('should separate a closing bracket from a following digit or letter', () => {
		// Régression : « ]0, +\infty[ » (intervalle à virgule) donnait « bracket.r0 »,
		// que Typst lit comme un modificateur inconnu → tout le PDF de la fiche échoue.
		const out = convertLatexToTypstMath(']0, +\\infty[');
		expect(out).not.toMatch(/bracket\.[lr][a-zA-Z0-9]/);
		expect(out).toContain('bracket.r 0');
		expect(convertLatexToTypstMath('[a]b')).not.toMatch(/bracket\.rb/);
	});

	it('should prevent variable fusion between letters and bracket symbols', () => {
		// Regression test: "x[" must NOT produce "xbracket.l" which Typst parses
		// as unknown variable "xbracket" with field access ".l"
		const result1 = convertLatexToTypstMath('x[a;b]');
		expect(result1).not.toMatch(/[a-zA-Z]bracket/);
		expect(result1).toContain('x bracket.l');

		const result2 = convertLatexToTypstMath('x[a, b]');
		expect(result2).not.toMatch(/[a-zA-Z]bracket/);
		expect(result2).toContain('x bracket.l');
	});
});

describe('convertLatexToTypstMath - Double Prime', () => {
	it('should convert " to prime.double for second derivative notation', () => {
		expect(convertLatexToTypstMath('f"(x)')).toBe('f prime.double (x)');
	});
});

describe('convertLatexToTypstMath - Number Sets (Blackboard Bold)', () => {
	it('should convert \\mathbb{R} to RR', () => {
		expect(convertLatexToTypstMath('\\mathbb{R}')).toBe('RR');
	});

	it('should convert \\mathbb{N} to NN', () => {
		expect(convertLatexToTypstMath('\\mathbb{N}')).toBe('NN');
	});

	it('should convert \\mathbb{Z} to ZZ', () => {
		expect(convertLatexToTypstMath('\\mathbb{Z}')).toBe('ZZ');
	});

	it('should convert \\mathbb{Q} to QQ', () => {
		expect(convertLatexToTypstMath('\\mathbb{Q}')).toBe('QQ');
	});

	it('should convert \\mathbb{C} to CC', () => {
		expect(convertLatexToTypstMath('\\mathbb{C}')).toBe('CC');
	});

	it('should convert x \\in \\mathbb{R} correctly', () => {
		expect(convertLatexToTypstMath('x \\in \\mathbb{R}')).toBe('x in RR');
	});
});

describe('convertLatexToTypstMath - Math Text Styles', () => {
	it('should convert \\mathbf{x} to bold(x)', () => {
		expect(convertLatexToTypstMath('\\mathbf{x}')).toBe('bold(x)');
	});

	it('should convert \\mathit{x} to italic(x)', () => {
		expect(convertLatexToTypstMath('\\mathit{x}')).toBe('italic(x)');
	});

	it('should convert \\mathrm{d} to upright(d)', () => {
		expect(convertLatexToTypstMath('\\mathrm{d}')).toBe('upright(d)');
	});

	it('should convert \\mathcal{L} to cal(L)', () => {
		expect(convertLatexToTypstMath('\\mathcal{L}')).toBe('cal(L)');
	});

	it('should convert \\mathfrak{g} to frak(g)', () => {
		expect(convertLatexToTypstMath('\\mathfrak{g}')).toBe('frak(g)');
	});
});

describe('convertLatexToTypstMath - Text with nested math', () => {
	it('should convert \\text{simple} to quoted string', () => {
		expect(convertLatexToTypstMath('\\text{simple}')).toBe('"simple"');
	});

	it('should convert \\text{car $x-1<0$} with nested math', () => {
		// Typst automatically handles spacing for operators in math mode
		expect(convertLatexToTypstMath('\\text{car $x-1<0$}')).toBe('"car " x-1<0');
	});

	it('should convert \\text{where $a > b$ and $c < d$} with multiple nested math', () => {
		expect(convertLatexToTypstMath('\\text{where $a > b$ and $c < d$}')).toBe(
			'"where " a > b " and " c < d'
		);
	});

	it('should convert \\text{$x$ is positive} with math at start', () => {
		expect(convertLatexToTypstMath('\\text{$x$ is positive}')).toBe('x " is positive"');
	});

	it('should convert \\text{car $\\frac{x}{y}$} with LaTeX commands', () => {
		// LaTeX commands inside nested math should be converted
		expect(convertLatexToTypstMath('\\text{car $\\frac{x}{y}$}')).toBe('"car " frac(x, y)');
	});
});

describe('convertLatexToTypstMath - Integrals and Big Operators', () => {
	it('should convert \\int to integral', () => {
		expect(convertLatexToTypstMath('\\int')).toBe('integral');
	});

	it('should convert \\iint to integral.double', () => {
		expect(convertLatexToTypstMath('\\iint')).toBe('integral.double');
	});

	it('should convert \\iiint to integral.triple', () => {
		expect(convertLatexToTypstMath('\\iiint')).toBe('integral.triple');
	});

	it('should convert \\oint to integral.cont', () => {
		expect(convertLatexToTypstMath('\\oint')).toBe('integral.cont');
	});

	it('should convert \\sum to sum', () => {
		expect(convertLatexToTypstMath('\\sum')).toBe('sum');
	});

	it('should convert \\prod to product', () => {
		expect(convertLatexToTypstMath('\\prod')).toBe('product');
	});

	it('should convert \\int_0^1 f(x) dx correctly', () => {
		const result = convertLatexToTypstMath('\\int_0^1 f(x) dx');
		expect(result).toContain('integral');
		expect(result).toContain('_0^1');
	});

	it('should convert \\sum_{i=1}^{n} correctly', () => {
		const result = convertLatexToTypstMath('\\sum_{i=1}^{n}');
		expect(result).toContain('sum');
		expect(result).toContain('_(i=1)^(n)');
	});
});

describe('convertLatexToTypstMath - Binomial Coefficients', () => {
	it('should convert \\binom{n}{k} to binom(n, k)', () => {
		expect(convertLatexToTypstMath('\\binom{n}{k}')).toBe('binom(n, k)');
	});

	it('should convert \\binom{10}{3} to binom(10, 3)', () => {
		expect(convertLatexToTypstMath('\\binom{10}{3}')).toBe('binom(10, 3)');
	});

	it('should convert nested binomials', () => {
		const result = convertLatexToTypstMath('\\binom{n}{k} + \\binom{n}{k+1}');
		expect(result).toBe('binom(n, k) + binom(n, k+1)');
	});
});

describe('convertLatexToTypstMath - Align Environment', () => {
	it('should remove \\begin{align} and \\end{align}', () => {
		const input = '\\begin{align} x &= 1 \\end{align}';
		const result = convertLatexToTypstMath(input);
		expect(result).not.toContain('\\begin{align}');
		expect(result).not.toContain('\\end{align}');
		expect(result).toContain('x &= 1');
	});

	it('should remove \\begin{align*} and \\end{align*}', () => {
		const input = '\\begin{align*} x &= 1 \\end{align*}';
		const result = convertLatexToTypstMath(input);
		expect(result).not.toContain('\\begin{align*}');
		expect(result).not.toContain('\\end{align*}');
	});

	it('should convert \\\\ to \\ (line break)', () => {
		const input = 'x &= 1 \\\\ y &= 2';
		const result = convertLatexToTypstMath(input);
		expect(result).toBe('x &= 1 \\ y &= 2');
	});

	it('should handle full align environment', () => {
		const input = `\\begin{align}
  x + y &= 5 \\\\
  2x - y &= 1
\\end{align}`;
		const result = convertLatexToTypstMath(input);
		expect(result).not.toContain('\\begin');
		expect(result).not.toContain('\\end');
		expect(result).toContain('x + y &= 5');
		expect(result).toContain('2x - y &= 1');
	});
});

describe('convertLatexToTypstMath - Slant Comparisons', () => {
	it('should convert \\leqslant to lt.eq.slant', () => {
		expect(convertLatexToTypstMath('\\leqslant')).toBe('lt.eq.slant');
	});

	it('should convert \\geqslant to gt.eq.slant', () => {
		expect(convertLatexToTypstMath('\\geqslant')).toBe('gt.eq.slant');
	});

	it('should convert \\nleqslant to lt.eq.slant.not', () => {
		expect(convertLatexToTypstMath('\\nleqslant')).toBe('lt.eq.slant.not');
	});

	it('should convert \\ngeqslant to gt.eq.slant.not', () => {
		expect(convertLatexToTypstMath('\\ngeqslant')).toBe('gt.eq.slant.not');
	});

	it('should handle slant comparison in expression', () => {
		expect(convertLatexToTypstMath('x \\leqslant 5')).toBe('x lt.eq.slant 5');
	});
});

describe('convertLatexToTypstMath - Combined Expressions', () => {
	it('should handle complex expression with vectors and fractions', () => {
		const input = '\\vec{v} = \\frac{\\vec{AB}}{|\\vec{AB}|}';
		const result = convertLatexToTypstMath(input);
		expect(result).toContain('arrow');
		expect(result).toContain('frac');
	});

	it('should handle integral with number set', () => {
		const input = '\\int_{\\mathbb{R}} f(x) dx';
		const result = convertLatexToTypstMath(input);
		expect(result).toContain('integral');
		expect(result).toContain('RR');
	});

	it('should handle sum with binomial', () => {
		const input = '\\sum_{k=0}^{n} \\binom{n}{k}';
		const result = convertLatexToTypstMath(input);
		expect(result).toContain('sum');
		expect(result).toContain('binom');
	});

	it('should handle probability expression', () => {
		const input = 'P(X = k) = \\binom{n}{k} p^k (1-p)^{n-k}';
		const result = convertLatexToTypstMath(input);
		expect(result).toContain('binom(n, k)');
	});
});

describe('convertLatexToTypstMath - French Decimal Comma', () => {
	it('should convert {,} to string comma for French notation', () => {
		// {,} -> "," (string comma in Typst, displays as comma without spacing)
		expect(convertLatexToTypstMath('3{,}14')).toBe('3","14');
	});

	it('should handle pi approximation with French comma', () => {
		expect(convertLatexToTypstMath('3{,}14159')).toBe('3","14159');
	});

	it('should handle multiple decimal numbers with French commas', () => {
		expect(convertLatexToTypstMath('x = 1{,}5 + 2{,}3')).toBe('x = 1","5 + 2","3');
	});

	it('should handle decimal in fraction with string comma', () => {
		// String comma is not treated as argument separator
		expect(convertLatexToTypstMath('\\frac{1{,}5}{2}')).toBe('frac(1","5, 2)');
	});

	it('should not affect regular commas (argument separators)', () => {
		expect(convertLatexToTypstMath('(a, b, c)')).toBe('(a, b, c)');
	});
});

describe('convertLatexToTypstMath - French Number Formatting with Digit Grouping', () => {
	it('should convert thin space \\, to Typst thin space for digit grouping', () => {
		// Input: 1\,234 (LaTeX thin space)
		const result = convertLatexToTypstMath('1\\,234');
		expect(result).toBe('1 thin 234');
	});

	it('should handle French decimal with thin spaces in integer part', () => {
		// Input: 1\,234{,}56
		const result = convertLatexToTypstMath('1\\,234{,}56');
		// LaTeX \, -> thin, {,} -> "," (string comma)
		expect(result).toContain('thin');
		expect(result).toBe('1 thin 234","56');
	});

	it('should handle French decimal with thin spaces in decimal part', () => {
		// Input: 3{,}141\,59
		const result = convertLatexToTypstMath('3{,}141\\,59');
		// {,} -> "," (string comma), \, -> thin
		expect(result).toBe('3","141 thin 59');
	});

	it('should handle full French number with thin spaces in both parts', () => {
		// Input: 1\,234\,567{,}890\,123\,45
		const result = convertLatexToTypstMath('1\\,234\\,567{,}890\\,123\\,45');
		// LaTeX \, -> thin, {,} -> "," (string comma)
		expect(result).toBe('1 thin 234 thin 567","890 thin 123 thin 45');
	});

	it('should preserve French comma with thin spaces', () => {
		const result = convertLatexToTypstMath('1\\,234{,}5');
		// LaTeX \, -> thin (Typst thin space)
		// {,} -> "," (Typst string comma)
		expect(result).toBe('1 thin 234","5');
	});
});

describe('convertLatexToTypstMath - Subscripts and Superscripts', () => {
	it('should convert superscript braces to parentheses', () => {
		expect(convertLatexToTypstMath('x^{2}')).toBe('x^(2)');
	});

	it('should convert subscript braces to parentheses', () => {
		expect(convertLatexToTypstMath('x_{i}')).toBe('x_(i)');
	});

	it('should handle multi-character exponents', () => {
		expect(convertLatexToTypstMath('x^{2n}')).toBe('x^(2n)');
	});

	it('should handle multi-character subscripts', () => {
		// In Typst, 'ij' becomes 'i j' for implicit multiplication (i times j)
		expect(convertLatexToTypstMath('a_{ij}')).toBe('a_(i j)');
	});

	it('should handle both subscript and superscript', () => {
		expect(convertLatexToTypstMath('x_{i}^{2}')).toBe('x_(i)^(2)');
	});

	it('should keep simple exponents without braces unchanged', () => {
		expect(convertLatexToTypstMath('x^2')).toBe('x^2');
	});

	it('should handle expression with n-1 exponent', () => {
		expect(convertLatexToTypstMath('2^{n-1}')).toBe('2^(n-1)');
	});

	it('should handle sum with limits', () => {
		expect(convertLatexToTypstMath('\\sum_{i=1}^{n}')).toBe('sum_(i=1)^(n)');
	});
});

describe('convertLatexToTypstMath - Operators with spacing', () => {
	it('should add space before times when preceded by letter', () => {
		expect(convertLatexToTypstMath('x\\times y')).toBe('x times y');
	});

	it('should add space after times when followed by digit', () => {
		expect(convertLatexToTypstMath('\\times0.6')).toBe('times 0.6');
	});

	it('should add spaces both before and after times', () => {
		expect(convertLatexToTypstMath('x\\times0')).toBe('x times 0');
	});

	it('should handle complex expression with times', () => {
		expect(convertLatexToTypstMath('0.75x\\times0.15')).toBe('0.75x times 0.15');
	});

	it('should handle times followed by dfrac without fusion', () => {
		// Bug fix: \times\dfrac was becoming timesfrac instead of times frac(...)
		expect(convertLatexToTypstMath('8\\times\\dfrac{1}{2}')).toBe('8 times frac(1, 2)');
		expect(convertLatexToTypstMath('a\\times\\frac{b}{c}')).toBe('a times frac(b, c)');
	});

	it('should add space before approx when preceded by letter', () => {
		expect(convertLatexToTypstMath('x\\approx0')).toBe('x approx 0');
	});

	it('should add space before div when preceded by letter', () => {
		expect(convertLatexToTypstMath('x\\div2')).toBe('x div 2');
	});

	it('should handle prime symbol', () => {
		expect(convertLatexToTypstMath('f\\prime')).toBe('f prime');
	});

	it('should handle u_n times expression correctly', () => {
		const result = convertLatexToTypstMath('u_n\\times(1-0.15u_n)');
		expect(result).toBe('u_n times (1-0.15u_n)');
	});

	it('should add space after operator before open paren', () => {
		expect(convertLatexToTypstMath('\\times(x)')).toBe('times (x)');
		expect(convertLatexToTypstMath('\\div(x)')).toBe('div (x)');
		expect(convertLatexToTypstMath('\\approx(x)')).toBe('approx (x)');
	});

	it('should handle subscript followed by paren (no times)', () => {
		const result = convertLatexToTypstMath('u_n(1-0.15u_n)');
		// In Typst, u_n(x) would be parsed as u with subscript n(x)
		// We need space after single-letter subscript: u_n (x)
		expect(result).toBe('u_n (1-0.15u_n)');
	});

	it('should add space after single-letter subscript followed by paren', () => {
		expect(convertLatexToTypstMath('a_i(x)')).toBe('a_i (x)');
		expect(convertLatexToTypstMath('x_0(y)')).toBe('x_0 (y)');
	});

	it('should handle multiple subscripts followed by parens', () => {
		const result = convertLatexToTypstMath('u_n(1-0.15u_n)');
		// Both u_n should have space before their following parens
		expect(result).toBe('u_n (1-0.15u_n)');
	});

	it('should not convert "< -" (less than negative) to left arrow', () => {
		// Bug fix: "< -x" was being converted to "← x" (left arrow)
		// In Typst, "<-" is the left arrow symbol, but "< -x" means "less than negative x"
		expect(convertLatexToTypstMath('x < -8')).toBe('x < -8');
		expect(convertLatexToTypstMath('n < -\\ln(8)')).toBe('n < -ln(8)');
	});

	it('should preserve intentional left arrow from LaTeX command', () => {
		expect(convertLatexToTypstMath('x \\leftarrow y')).toBe('x <- y');
		expect(convertLatexToTypstMath('x \\rightarrow y')).toBe('x -> y');
		expect(convertLatexToTypstMath('x \\Leftrightarrow y')).toBe('x <=> y');
	});

	it('should convert Long double arrows', () => {
		// Long versions should produce the same output as short versions in Typst
		expect(convertLatexToTypstMath('x \\Longleftrightarrow y')).toBe('x <=> y');
		expect(convertLatexToTypstMath('x \\Longrightarrow y')).toBe('x => y');
		expect(convertLatexToTypstMath('x \\Longleftarrow y')).toBe('x <= y');
	});
});

describe('convertLatexToTypstMath - Brace handling', () => {
	it('should convert standalone \\{ and \\} to visible Typst brace symbols', () => {
		expect(convertLatexToTypstMath('\\{ x \\}')).toBe('brace.l  x  brace.r');
	});

	it('should handle \\{,\\} (escaped braces around comma) as French decimal', () => {
		// If source has \{,\}, after \{ -> { conversion, it becomes {,}
		// which should then be converted to decimal comma
		const result = convertLatexToTypstMath('0\\{,\\}25');
		expect(result).toBe('0","25');
	});

	it('should handle fraction without extra braces', () => {
		const result = convertLatexToTypstMath('\\frac{0{,}25}{0{,}1125}');
		expect(result).toBe('frac(0","25, 0","1125)');
	});

	it('should handle fraction with French decimal and thin spaces', () => {
		// Simulates what toFrenchDecimal produces for numbers with >= 4 decimal digits
		const result = convertLatexToTypstMath('\\frac{-0{,}25}{0{,}112\\,5}');
		expect(result).toBe('frac(-0","25, 0","112 thin 5)');
	});
});

describe('convertLatexToTypstMath - Multi-character subscripts with parentheses', () => {
	it('should add space after multi-char subscript followed by paren', () => {
		// u_{n+1}(x) -> u_(n+1) (x)
		expect(convertLatexToTypstMath('u_{n+1}(x)')).toBe('u_(n+1) (x)');
	});

	it('should handle subscripts with comma', () => {
		// f_{i,j}(x) -> f_(i,j) (x)
		expect(convertLatexToTypstMath('f_{i,j}(x)')).toBe('f_(i,j) (x)');
	});

	it('should handle subscripts with numbers and letters', () => {
		// a_{2n}(0) -> a_(2n) (0)
		expect(convertLatexToTypstMath('a_{2n}(0)')).toBe('a_(2n) (0)');
	});

	it('should handle subscripts with subtraction', () => {
		// P_{n-1}(x) -> P_(n-1) (x)
		expect(convertLatexToTypstMath('P_{n-1}(x)')).toBe('P_(n-1) (x)');
	});

	it('should still handle single-char subscripts', () => {
		// Existing behavior should still work
		expect(convertLatexToTypstMath('u_n(x)')).toBe('u_n (x)');
	});

	it('should handle complex expression with multiple multi-char subscripts', () => {
		// u_{n+1} = u_n(1 - 0.15u_{n-1})
		const result = convertLatexToTypstMath('u_{n+1} = u_n(1 - 0.15u_{n-1})');
		expect(result).toContain('u_(n+1)');
		expect(result).toContain('u_n (1');
	});

	it('should handle subscripts without parentheses following', () => {
		// No space needed when subscript is not followed by (
		expect(convertLatexToTypstMath('x_{n+1} + y')).toBe('x_(n+1) + y');
	});

	it('should handle nested parentheses in subscripts like P_{\\overline{R_n}}(...)', () => {
		// P_{\overline{R_n}}(x) -> P_(overline(R_n)) (x)
		// The subscript contains nested parens from overline(), must still add space
		const result = convertLatexToTypstMath('P_{\\overline{R_n}}(x)');
		expect(result).toBe('P_(overline(R_n)) (x)');
	});

	it('should handle deeply nested subscripts', () => {
		// P_{\overline{R_{n+1}}}(y) -> P_(overline(R_(n+1))) (y)
		const result = convertLatexToTypstMath('P_{\\overline{R_{n+1}}}(y)');
		expect(result).toBe('P_(overline(R_(n+1))) (y)');
	});
});

describe('convertLatexToTypstMath - Unknown LaTeX commands', () => {
	it('should convert truly unknown LaTeX command to text', () => {
		// \unknowncmd is not mapped -> "unknowncmd"
		expect(convertLatexToTypstMath('\\unknowncmd')).toBe('"unknowncmd"');
	});

	it('should handle mathbb correctly (already mapped)', () => {
		// \mathbb{R} is mapped to RR (Typst blackboard bold)
		expect(convertLatexToTypstMath('\\mathbb{R}')).toBe('RR');
		expect(convertLatexToTypstMath('\\mathbb{N}')).toBe('NN');
	});

	it('should convert \\textcolor{color}{content} to Typst colored text', () => {
		// Contenu en MATH (`[$…$]`) : en `[…]` seul, Typst l'imprimerait comme du texte
		expect(convertLatexToTypstMath('\\textcolor{red}{x}')).toBe('#text(fill: red)[$x$];');
		expect(convertLatexToTypstMath('\\textcolor{blue}{a + b}')).toBe('#text(fill: blue)[$a + b$];');
		expect(convertLatexToTypstMath('f(x) = \\textcolor{red}{3}')).toBe(
			'f(x) = #text(fill: red)[$3$];'
		);
	});

	it('\\textcolor : le contenu est composé en math (fraction, lettres séparées)', () => {
		// Vu dans un corrigé compilé : « display(frac(1, 2)) » imprimé tel quel
		expect(convertLatexToTypstMath('\\textcolor{red}{\\dfrac{1}{2}}')).toBe(
			'#text(fill: red)[$frac(1, 2)$];'
		);
		// `ab` resté collé serait une variable inconnue en math : PDF en échec
		expect(convertLatexToTypstMath('\\textcolor{red}{ab}')).toBe('#text(fill: red)[$a b$];');
	});

	it('\\textcolor avec une couleur hexadécimale : rgb("…"), seule forme valide en Typst', () => {
		// `{{color:primary.0}}` des corrigés se résout en `#FF5722` ; `fill: #FF5722` ne compile pas
		expect(convertLatexToTypstMath('\\textcolor{#FF5722}{4}')).toBe(
			'#text(fill: rgb("#FF5722"))[$4$];'
		);
		expect(convertLatexToTypstMath('\\textcolor{#2196f3}{x}')).toBe(
			'#text(fill: rgb("#2196f3"))[$x$];'
		);
		expect(convertLatexToTypstMath('\\textcolor{#F00}{x}')).toBe('#text(fill: rgb("#F00"))[$x$];');
	});

	it('\\textcolor suivi d’une parenthèse : `;` ferme le bloc (sinon « invalid number suffix »)', () => {
		// Corrigé de dcaabf69 (factoriser) : `(4x-2)` collé au bloc était lu comme les
		// arguments de l'appel `#text(…)[…]`, et tout le PDF du corrigé échouait
		expect(convertLatexToTypstMath('\\textcolor{red}{(x+3)}(4x-2)')).toBe(
			'#text(fill: red)[$(x+3)$];(4x-2)'
		);
		expect(convertLatexToTypstMath('\\boxed{x}(y)')).toBe(
			'#box(stroke: 0.5pt, inset: 2pt)[$x$];(y)'
		);
		// En fin de ligne de matrice, le `;` du bloc précède le `;` qui sépare les lignes
		expect(
			convertLatexToTypstMath('\\begin{pmatrix}\\textcolor{red}{1}\\\\3\\end{pmatrix}')
		).toContain('[$1$];;');
	});

	it('should preserve known Typst spacing keywords', () => {
		// \, is converted to thin earlier in the pipeline
		const result = convertLatexToTypstMath('a\\,b');
		expect(result).toBe('a thin b');
	});

	it('should handle Greek letters correctly (already mapped)', () => {
		// Greek letters are already converted to Typst equivalents
		expect(convertLatexToTypstMath('\\delta x')).toBe('delta x');
		expect(convertLatexToTypstMath('\\sigma + \\delta')).toBe('sigma + delta');
	});

	it('should handle partial derivative correctly (already mapped)', () => {
		// \partial is mapped to diff in Typst
		expect(convertLatexToTypstMath('\\partial x')).toBe('diff x');
	});

	it('should not affect known LaTeX commands that were already converted', () => {
		// \sin is converted to sin (no backslash)
		expect(convertLatexToTypstMath('\\sin(x)')).toBe('sin(x)');
		// \frac is converted to frac(...)
		expect(convertLatexToTypstMath('\\frac{a}{b}')).toBe('frac(a, b)');
	});

	it('should remove \\big, \\Big, \\bigg, \\Bigg sizing commands', () => {
		// These are delimiter sizing commands - Typst handles this automatically
		expect(convertLatexToTypstMath('P\\big(A\\big)')).toBe('P(A)');
		expect(convertLatexToTypstMath('P\\Big(A\\Big)')).toBe('P(A)');
		expect(convertLatexToTypstMath('P\\bigg(A\\bigg)')).toBe('P(A)');
		expect(convertLatexToTypstMath('P\\Bigg(A\\Bigg)')).toBe('P(A)');
	});

	it('should handle French number set shortcuts \\N, \\R, \\Z, \\Q, \\C', () => {
		// Common French shortcuts for blackboard bold letters
		expect(convertLatexToTypstMath('n \\in \\N')).toBe('n in NN');
		expect(convertLatexToTypstMath('x \\in \\R')).toBe('x in RR');
		expect(convertLatexToTypstMath('n \\in \\Z')).toBe('n in ZZ');
		expect(convertLatexToTypstMath('r \\in \\Q')).toBe('r in QQ');
		expect(convertLatexToTypstMath('z \\in \\C')).toBe('z in CC');
	});

	it('should handle \\N with superscript like \\N^{*}', () => {
		expect(convertLatexToTypstMath('n \\in \\N^{*}')).toBe('n in NN^(*)');
	});
});

// ============================================================================
// ALIGN ENVIRONMENT GRID GENERATION TESTS
// ============================================================================

describe('Align Environment - Implication Chain Grid', () => {
	it('should generate 4-column grid for implication chain', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'math-block',
					expression: `\\begin{align}
x^2+x-2 > 0 &\\Rightarrow (x+2)(x-1) > 0 \\\\
&\\Rightarrow x < -2 \\text{ ou } x > 1
\\end{align}`,
					syntax: 'latex'
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// Should use 4-column grid structure
		expect(typst).toContain('#grid(');
		expect(typst).toContain('columns: (auto, auto, auto, auto)');
		expect(typst).toContain(
			'align: (right + horizon, center + horizon, left + horizon, left + horizon)'
		);
		// First row should have the initial expression
		expect(typst).toContain('x^2+x-2 > 0');
		// Should have the implication symbol converted to Typst shorthand (inline math)
		expect(typst).toContain('[$=>$]');
	});

	it('should generate 4-column grid for equivalence chain', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'math-block',
					expression: `\\begin{align}
2x + 3 &\\Leftrightarrow x = 5 \\\\
&\\Leftrightarrow x = \\frac{5}{2}
\\end{align}`,
					syntax: 'latex'
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// Should use grid structure
		expect(typst).toContain('#grid(');
		// Should have the equivalence symbol converted to Typst shorthand (inline math)
		expect(typst).toContain('[$<=>$]');
	});

	it('should extract explanatory text after \\quad', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'math-block',
					expression: `\\begin{align}
x^2 > 0 &\\Rightarrow x \\neq 0 \\quad \\text{car } x \\in \\mathbb{R}
\\end{align}`,
					syntax: 'latex'
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// Should have 4 columns
		expect(typst).toContain('columns: (auto, auto, auto, auto)');
		// Should have the explanatory text in column 4
		expect(typst).toContain('car');
	});
});

describe('Align Environment - Equation Grid', () => {
	it('should generate 4-column grid for system of equations with = alignment', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'math-block',
					expression: `\\begin{align}
x + y &= 5 \\\\
2x - y &= 1
\\end{align}`,
					syntax: 'latex'
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// Should use 4-column grid structure with = as alignment symbol
		expect(typst).toContain('#grid(');
		expect(typst).toContain('columns: (auto, auto, auto, auto)');
		expect(typst).toContain(
			'align: (right + horizon, center + horizon, left + horizon, left + horizon)'
		);
		// The = symbol should be in column 2 (inline math)
		expect(typst).toContain('[$=$]');
	});

	it('should generate 4-column grid for inequation with < alignment', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'math-block',
					expression: `\\begin{align}
x &< 5 \\\\
y &< 10
\\end{align}`,
					syntax: 'latex'
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// Should use 4-column grid with < as alignment symbol (inline math)
		expect(typst).toContain('#grid(');
		expect(typst).toContain('columns: (auto, auto, auto, auto)');
		expect(typst).toContain('[$<$]');
	});

	it('should generate 4-column grid for inequation with \\leq alignment', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'math-block',
					expression: `\\begin{align}
x &\\leq 5 \\\\
y &\\geq 0
\\end{align}`,
					syntax: 'latex'
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// Should use 4-column grid with comparison symbols (inline math)
		expect(typst).toContain('#grid(');
		expect(typst).toContain('columns: (auto, auto, auto, auto)');
		// \leq is converted to <= (Typst shorthand)
		expect(typst).toContain('[$<=$]');
		expect(typst).toContain('[$>=$]');
	});

	it('should handle nested cases environment inside align', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'math-block',
					expression: `\\begin{align}
x^2 = 0 &\\Leftrightarrow \\begin{cases} x = 0 \\\\ \\text{ou} \\\\ x = 1 \\end{cases}
\\end{align}`,
					syntax: 'latex'
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// Should have the grid structure
		expect(typst).toContain('#grid(');
		// Should have the cases() function (not literal begin{cases})
		expect(typst).toContain('cases(');
		// Should NOT have literal begin{cases} text
		expect(typst).not.toContain('begin{cases}');
		expect(typst).not.toContain('end{cases}');
	});
});

// ============================================================================
// TRANSPOSED TABLES
// ============================================================================
describe('Transposed Tables', () => {
	it('should generate transposed table with bold first column', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'table',
					header: [
						{ content: 'Nom', align: 'left' },
						{ content: 'Age', align: 'left' }
					],
					rows: [
						[
							{ content: 'Alice', align: 'left' },
							{ content: '25', align: 'left' }
						],
						[
							{ content: 'Bob', align: 'left' },
							{ content: '30', align: 'left' }
						]
					],
					alignments: ['left', 'left'],
					transpose: true
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// Should have bold headers in first column
		expect(typst).toContain('[*Nom*]');
		expect(typst).toContain('[*Age*]');
		// Should have data cells
		expect(typst).toContain('[Alice]');
		expect(typst).toContain('[Bob]');
		expect(typst).toContain('[25]');
		expect(typst).toContain('[30]');
		// Should use table function
		expect(typst).toContain('#table(');
	});

	it('should transpose data correctly for transposed table', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'table',
					header: [
						{ content: 'A', align: 'left' },
						{ content: 'B', align: 'left' }
					],
					rows: [
						[
							{ content: '1', align: 'left' },
							{ content: '2', align: 'left' }
						],
						[
							{ content: '3', align: 'left' },
							{ content: '4', align: 'left' }
						]
					],
					alignments: ['left', 'left'],
					transpose: true
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// Row 1: A, 1, 3 (transposed)
		expect(typst).toContain('[*A*], [1], [3]');
		// Row 2: B, 2, 4
		expect(typst).toContain('[*B*], [2], [4]');
	});

	it('should set correct alignment for transposed table', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'table',
					header: [{ content: 'X', align: 'left' }],
					rows: [[{ content: '1', align: 'left' }], [{ content: '2', align: 'left' }]],
					alignments: ['left'],
					transpose: true
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// First column left, rest centered
		expect(typst).toContain('align: (left, center, center)');
		// 3 columns: 1 header + 2 data rows
		expect(typst).toContain('columns: 3');
	});

	it('should handle normal table without transpose property', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'table',
					header: [
						{ content: 'X', align: 'left' },
						{ content: 'Y', align: 'left' }
					],
					rows: [
						[
							{ content: '1', align: 'left' },
							{ content: '2', align: 'left' }
						]
					],
					alignments: ['left', 'left']
					// No transpose property = normal table
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// Standard vertical format uses table.header()
		expect(typst).toContain('table.header(');
		expect(typst).toContain('[*X*]');
		expect(typst).toContain('[*Y*]');
	});
});

// ============================================================================
// CROSS TABLES (DOUBLE-ENTRY)
// ============================================================================
describe('Cross Tables (Double-Entry)', () => {
	it('should generate cross table with bold first row and first column', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'table',
					header: [
						{ content: '×', align: 'center' },
						{ content: '1', align: 'center' },
						{ content: '2', align: 'center' }
					],
					rows: [
						[
							{ content: '1', align: 'center' },
							{ content: '1', align: 'center' },
							{ content: '2', align: 'center' }
						],
						[
							{ content: '2', align: 'center' },
							{ content: '2', align: 'center' },
							{ content: '4', align: 'center' }
						]
					],
					alignments: ['center', 'center', 'center'],
					cross: true
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// Header row should have bold cells
		expect(typst).toContain('[*×*]');
		expect(typst).toContain('[*1*]');
		expect(typst).toContain('[*2*]');
		// First column of data rows should be bold, rest not
		// Should use table function with fill for header background
		expect(typst).toContain('#table(');
		expect(typst).toContain('fill:');
	});

	it('should handle cross table with empty corner cell', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'table',
					header: [
						{ content: '', align: 'center' },
						{ content: 'A', align: 'center' },
						{ content: 'B', align: 'center' }
					],
					rows: [
						[
							{ content: '1', align: 'center' },
							{ content: 'x', align: 'center' },
							{ content: 'y', align: 'center' }
						]
					],
					alignments: ['center', 'center', 'center'],
					cross: true
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// Empty corner cell should NOT be wrapped in bold
		expect(typst).toContain('[]'); // Empty cell without bold
		// But other header cells should be bold
		expect(typst).toContain('[*A*]');
		expect(typst).toContain('[*B*]');
		// First column of data row should be bold
		expect(typst).toContain('[*1*]');
	});

	it('should handle cross table with non-empty corner cell', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'table',
					header: [
						{ content: '+', align: 'center' },
						{ content: 'a', align: 'center' },
						{ content: 'b', align: 'center' }
					],
					rows: [
						[
							{ content: 'a', align: 'center' },
							{ content: '2a', align: 'center' },
							{ content: 'ab', align: 'center' }
						]
					],
					alignments: ['center', 'center', 'center'],
					cross: true
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// Non-empty corner cell should be bold
		expect(typst).toContain('[*+*]');
		// Header cells should be bold
		expect(typst).toContain('[*a*]');
		expect(typst).toContain('[*b*]');
	});

	it('should include fill function for header background in cross tables', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'table',
					header: [
						{ content: 'L', align: 'left' },
						{ content: 'C', align: 'center' }
					],
					rows: [
						[
							{ content: '1', align: 'left' },
							{ content: '2', align: 'center' }
						]
					],
					alignments: ['left', 'center'],
					cross: true
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// Should have fill parameter for header background
		expect(typst).toContain('fill: (x, y) => if x == 0 or y == 0');
		expect(typst).toContain('luma(240)');
	});

	it('should handle cross table with whitespace-only corner cell', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'table',
					header: [
						{ content: '   ', align: 'center' },
						{ content: 'A', align: 'center' }
					],
					rows: [
						[
							{ content: '1', align: 'center' },
							{ content: 'x', align: 'center' }
						]
					],
					alignments: ['center', 'center'],
					cross: true
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// Whitespace-only corner cell should not be bold
		expect(typst).not.toContain('[*   *]');
		expect(typst).toContain('[*A*]');
	});

	it('should handle cross table with no data rows', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'table',
					header: [
						{ content: '×', align: 'center' },
						{ content: '1', align: 'center' },
						{ content: '2', align: 'center' }
					],
					rows: [],
					alignments: ['center', 'center', 'center'],
					cross: true
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('[*×*]');
		expect(typst).toContain('[*1*]');
		expect(typst).toContain('#table(');
	});

	it('should handle cross table with single column', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'table',
					header: [{ content: 'Header', align: 'center' }],
					rows: [[{ content: 'Row1', align: 'center' }], [{ content: 'Row2', align: 'center' }]],
					alignments: ['center'],
					cross: true
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('[*Header*]');
		expect(typst).toContain('[*Row1*]');
		expect(typst).toContain('[*Row2*]');
		expect(typst).toContain('columns: 1');
	});

	it('should handle cross table with many columns', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'table',
					header: Array.from({ length: 10 }, (_, i) => ({
						content: `H${i}`,
						align: 'center' as const
					})),
					rows: [
						Array.from({ length: 10 }, (_, i) => ({ content: `C${i}`, align: 'center' as const }))
					],
					alignments: Array(10).fill('center') as 'center'[],
					cross: true
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('[*H0*]');
		expect(typst).toContain('[*H9*]');
		expect(typst).toContain('[*C0*]');
		expect(typst).toContain('[C9]'); // Not bold (not first column)
		expect(typst).toContain('columns: 10');
	});

	it('should escape Typst special characters in cross table cells', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'table',
					header: [
						{ content: '#', align: 'center' },
						{ content: '@', align: 'center' }
					],
					rows: [
						[
							{ content: '*', align: 'center' },
							{ content: '_', align: 'center' }
						]
					],
					alignments: ['center', 'center'],
					cross: true
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('[*\\#*]');
		expect(typst).toContain('[*\\@*]');
		expect(typst).toContain('[*\\**]');
	});

	it('should handle cross table with empty body cells', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'table',
					header: [
						{ content: '×', align: 'center' },
						{ content: 'A', align: 'center' },
						{ content: 'B', align: 'center' }
					],
					rows: [
						[
							{ content: '1', align: 'center' },
							{ content: '', align: 'center' },
							{ content: 'x', align: 'center' }
						],
						[
							{ content: '2', align: 'center' },
							{ content: 'y', align: 'center' },
							{ content: '', align: 'center' }
						]
					],
					alignments: ['center', 'center', 'center'],
					cross: true
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('[*1*]');
		expect(typst).toContain('[*2*]');
		// Empty cells should be present as []
		expect(typst).toContain('[]');
	});

	it('should handle cross table with unicode characters', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'table',
					header: [
						{ content: '×', align: 'center' },
						{ content: 'α', align: 'center' },
						{ content: 'β', align: 'center' }
					],
					rows: [
						[
							{ content: 'γ', align: 'center' },
							{ content: 'δ', align: 'center' },
							{ content: 'ε', align: 'center' }
						]
					],
					alignments: ['center', 'center', 'center'],
					cross: true
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('[*×*]');
		expect(typst).toContain('[*α*]');
		expect(typst).toContain('[*γ*]');
	});

	it('should handle cross table with very long content', () => {
		const longText = 'LongHeader'.repeat(10);
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'table',
					header: [
						{ content: longText, align: 'center' },
						{ content: 'B', align: 'center' }
					],
					rows: [
						[
							{ content: 'row', align: 'center' },
							{ content: 'data', align: 'center' }
						]
					],
					alignments: ['center', 'center'],
					cross: true
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain(`[*${longText}*]`);
	});

	it('should handle cross table with multiple data rows correctly', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'table',
					header: [
						{ content: '×', align: 'center' },
						{ content: '1', align: 'center' },
						{ content: '2', align: 'center' }
					],
					rows: [
						[
							{ content: '1', align: 'center' },
							{ content: '1', align: 'center' },
							{ content: '2', align: 'center' }
						],
						[
							{ content: '2', align: 'center' },
							{ content: '2', align: 'center' },
							{ content: '4', align: 'center' }
						],
						[
							{ content: '3', align: 'center' },
							{ content: '3', align: 'center' },
							{ content: '6', align: 'center' }
						]
					],
					alignments: ['center', 'center', 'center'],
					cross: true
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// All first column cells should be bold
		expect(typst).toContain('[*1*], [1], [2]');
		expect(typst).toContain('[*2*], [2], [4]');
		expect(typst).toContain('[*3*], [3], [6]');
	});

	it('should not apply cross styling when cross is false', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'table',
					header: [
						{ content: 'A', align: 'center' },
						{ content: 'B', align: 'center' }
					],
					rows: [
						[
							{ content: '1', align: 'center' },
							{ content: '2', align: 'center' }
						]
					],
					alignments: ['center', 'center'],
					cross: false
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// Standard table uses table.header() but data cells are not bold
		expect(typst).toContain('table.header(');
		expect(typst).not.toContain('[*1*]'); // First column data not bold
	});

	it('should not apply cross styling when cross is undefined', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'table',
					header: [
						{ content: 'A', align: 'center' },
						{ content: 'B', align: 'center' }
					],
					rows: [
						[
							{ content: '1', align: 'center' },
							{ content: '2', align: 'center' }
						]
					],
					alignments: ['center', 'center']
					// cross not specified
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// Standard table - first column data not bold
		expect(typst).toContain('table.header(');
		expect(typst).not.toContain('[*1*]');
	});

	it('should use correct alignment for all columns in cross table', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'table',
					header: [
						{ content: 'L', align: 'left' },
						{ content: 'C', align: 'center' },
						{ content: 'R', align: 'right' }
					],
					rows: [
						[
							{ content: '1', align: 'left' },
							{ content: '2', align: 'center' },
							{ content: '3', align: 'right' }
						]
					],
					alignments: ['left', 'center', 'right'],
					cross: true
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		expect(typst).toContain('align: (left, center, right)');
	});

	it('should handle cross table with math content in cells', () => {
		const ast: DocumentNode = {
			type: 'document',
			children: [
				{
					type: 'table',
					header: [
						{ content: '$f$', align: 'center' },
						{ content: '$x$', align: 'center' }
					],
					rows: [
						[
							{ content: '$g$', align: 'center' },
							{ content: '$x^2$', align: 'center' }
						]
					],
					alignments: ['center', 'center'],
					cross: true
				}
			]
		};

		const typst = generateTypst(ast, { includeSetup: false });

		// Math should be converted to Typst format
		expect(typst).toContain('[*$f$*]');
		expect(typst).toContain('[*$g$*]');
	});
});

// ============================================================================
// MATHLIVE SPECIAL CONSTANTS (\\exponentialE, \\imaginaryI)
// ============================================================================
describe('convertLatexToTypstMath - MathLive Special Constants', () => {
	it('should convert \\exponentialE to e (Euler number)', () => {
		expect(convertLatexToTypstMath('\\exponentialE')).toBe('e');
	});

	it('should convert \\exponentialE^x to e^x', () => {
		expect(convertLatexToTypstMath('\\exponentialE^x')).toBe('e^x');
	});

	it('should convert \\exponentialE^{2x} to e^(2x)', () => {
		expect(convertLatexToTypstMath('\\exponentialE^{2x}')).toBe('e^(2x)');
	});

	it('should convert 2\\exponentialE to 2e', () => {
		expect(convertLatexToTypstMath('2\\exponentialE')).toBe('2e');
	});

	it('should convert \\frac{1}{\\exponentialE} to frac(1, e)', () => {
		expect(convertLatexToTypstMath('\\frac{1}{\\exponentialE}')).toBe('frac(1, e)');
	});

	it('should convert \\exponentialE^{-x} = \\exponentialE^{3} correctly', () => {
		expect(convertLatexToTypstMath('\\exponentialE^{-x}=\\exponentialE^{3}')).toBe('e^(-x)=e^(3)');
	});

	it('should convert \\imaginaryI to i (imaginary unit)', () => {
		expect(convertLatexToTypstMath('\\imaginaryI')).toBe('i');
	});

	it('should convert complex number z = a + b\\imaginaryI', () => {
		// Space IS needed before 'i' when preceded by letter to prevent
		// Typst from interpreting "bi" as an unknown variable instead of "b*i"
		expect(convertLatexToTypstMath('z = a + b\\imaginaryI')).toBe('z = a + b i');
	});

	it('should handle exponential equation from exercise', () => {
		// This is exactly the kind of input causing the bug
		const input = '\\exponentialE^{x^2}=\\exponentialE^9';
		expect(convertLatexToTypstMath(input)).toBe('e^(x^2)=e^9');
	});

	it('should handle exponential with product', () => {
		const input = '2x\\exponentialE^x-6\\exponentialE^x=0';
		// Space IS needed before 'e' when preceded by letter/digit to prevent
		// Typst from interpreting "xe" as an unknown variable instead of "x*e"
		expect(convertLatexToTypstMath(input)).toBe('2x e^x-6e^x=0');
	});
});

// ============================================================================
// N-TH ROOT CONVERSION (\\sqrt[n]{x})
// ============================================================================
describe('convertLatexToTypstMath - N-th Root', () => {
	it('should convert \\sqrt[3]{e} to root(3, e)', () => {
		expect(convertLatexToTypstMath('\\sqrt[3]{e}')).toBe('root(3, e)');
	});

	it('should convert \\sqrt[3]{e^4} to root(3, e^4)', () => {
		expect(convertLatexToTypstMath('\\sqrt[3]{e^4}')).toBe('root(3, e^4)');
	});

	it('should convert \\sqrt[n]{x} to root(n, x)', () => {
		expect(convertLatexToTypstMath('\\sqrt[n]{x}')).toBe('root(n, x)');
	});

	it('should handle expression with multiple n-th roots', () => {
		const input = '\\sqrt[3]{e^4}*(\\sqrt[3]{e})^2';
		const result = convertLatexToTypstMath(input);
		expect(result).toContain('root(3, e^4)');
		expect(result).toContain('root(3, e)');
	});

	it('should handle simple square root \\sqrt{x}', () => {
		expect(convertLatexToTypstMath('\\sqrt{x}')).toBe('sqrt(x)');
	});

	it('should handle mixed roots in expression', () => {
		const input = '\\frac{e\\sqrt{e}}{e^2\\sqrt[3]{e}}';
		const result = convertLatexToTypstMath(input);
		expect(result).toContain('sqrt(e)');
		expect(result).toContain('root(3, e)');
	});

	it('should handle n-th root with nested braces', () => {
		expect(convertLatexToTypstMath('\\sqrt[4]{x^{2n}}')).toBe('root(4, x^(2n))');
	});

	it('should add space before sqrt when preceded by letter', () => {
		// "esqrt" would be parsed as unknown variable - need space
		expect(convertLatexToTypstMath('e\\sqrt{e}')).toBe('e sqrt(e)');
	});

	it('should add space before root when preceded by letter', () => {
		expect(convertLatexToTypstMath('e\\sqrt[3]{e}')).toBe('e root(3, e)');
	});

	it('should add space before sqrt when preceded by closing paren', () => {
		expect(convertLatexToTypstMath('(x+1)\\sqrt{x}')).toBe('(x+1) sqrt(x)');
	});

	it('should handle the full fraction expression from exercise', () => {
		const input = '\\frac{e\\sqrt{e}}{e^2\\sqrt[3]{e}}';
		const result = convertLatexToTypstMath(input);
		// Should have space before sqrt and root to prevent "esqrt" fusion
		expect(result).toBe('frac(e sqrt(e), e^2 root(3, e))');
	});
});

describe('convertLatexToTypstMath - Implicit Multiplication', () => {
	it('should add space between adjacent letters for implicit multiplication', () => {
		// In LaTeX, 'nr' means n × r (implicit multiplication)
		// In Typst, 'nr' is an unknown variable; 'n r' means n × r
		expect(convertLatexToTypstMath('e^{-nr}')).toBe('e^(-n r)');
	});

	it('should handle implicit multiplication in exponents', () => {
		expect(convertLatexToTypstMath('e^{-(n+1)r}')).toBe('e^(-(n+1)r)');
	});

	it('should split multiple adjacent letters', () => {
		expect(convertLatexToTypstMath('xyz')).toBe('x y z');
	});

	it('should preserve known function names', () => {
		expect(convertLatexToTypstMath('\\sin(x)')).toBe('sin(x)');
		expect(convertLatexToTypstMath('\\cos(x)')).toBe('cos(x)');
		expect(convertLatexToTypstMath('\\log(x)')).toBe('log(x)');
	});

	it('should preserve Greek letters', () => {
		expect(convertLatexToTypstMath('\\alpha + \\beta')).toBe('alpha + beta');
	});

	it('should preserve Typst symbols like dots.c', () => {
		expect(convertLatexToTypstMath('\\cdots')).toBe('dots.c');
	});

	it('should handle complex expression with implicit multiplication', () => {
		// From the actual exercise: e^{-u_0}e^{-nr}
		// Note: We only split multi-letter sequences like 'nr' -> 'n r'
		// Typst handles implicit multiplication between terms like e^(...)e^(...) natively
		const result = convertLatexToTypstMath('e^{-u_0}e^{-nr}');
		expect(result).toBe('e^(-u_0)e^(-n r)');
	});

	it('should handle subscripts with implicit multiplication', () => {
		expect(convertLatexToTypstMath('u_{nr}')).toBe('u_(n r)');
	});

	it('should convert differential notation (dx, dy, dt) to dif for Typst', () => {
		// Typst "dif" operator produces upright d with correct spacing for differentials
		// See: https://github.com/typst/typst/discussions/4165
		expect(convertLatexToTypstMath('dx')).toBe('dif x');
		expect(convertLatexToTypstMath('dy')).toBe('dif y');
		expect(convertLatexToTypstMath('dt')).toBe('dif t');
		expect(convertLatexToTypstMath('\\int f(x) dx')).toBe('integral f(x) dif x');
	});
});

describe('convertLatexToTypstMath - Lettre grecque collée à une lettre', () => {
	// 2026-09-24 : `2k\pi` donnait `2k p i` et `r\theta` donnait `r t h e t a` —
	// le nom grec, collé à la lettre qui précède, était ensuite découpé lettre à
	// lettre comme un produit implicite.
	it.each([
		['2k\\pi', '2k pi'],
		['r\\theta', 'r theta'],
		['\\ell=r\\theta', 'ell=r theta'],
		['a\\alpha', 'a alpha'],
		['\\frac{\\pi}{3}+2k\\pi', 'frac(pi, 3)+2k pi']
	])('%s → %s', (latex, typst) => {
		expect(convertLatexToTypstMath(latex)).toBe(typst);
	});

	it('après un chiffre ou seul, rien ne change', () => {
		expect(convertLatexToTypstMath('2\\pi')).toBe('2pi');
		expect(convertLatexToTypstMath('\\pi')).toBe('pi');
		expect(convertLatexToTypstMath('k \\pi')).toBe('k pi');
	});
});

describe('convertLatexToTypstMath - Vecteur collé derrière un nom', () => {
	// 2026-09-25 : `\lambda\vec{u}` donnait `lambdaarrow(u)`, variable inconnue qui
	// fait échouer TOUT le PDF (corrigé « Cauchy-Schwarz », fiche produit scalaire).
	it.each([
		['\\lambda\\vec{u}', 'lambda arrow(u)'],
		['\\lambda\\overrightarrow{AB}', 'lambda arrow(A B)'],
		['k\\vec{u}', 'k arrow(u)']
	])('%s → %s', (latex, typst) => {
		expect(convertLatexToTypstMath(latex)).toBe(typst);
	});

	it('après un chiffre, une parenthèse ou en début : inchangé', () => {
		expect(convertLatexToTypstMath('2\\vec{u}')).toBe('2arrow(u)');
		expect(convertLatexToTypstMath('\\vec{u}')).toBe('arrow(u)');
		expect(convertLatexToTypstMath('(\\vec{u})')).toBe('(arrow(u))');
	});
});

describe('convertLatexToTypstMath - Degrés et composition', () => {
	// 2026-09-25 : `60^{\circ}` s'affichait « 60 » suivi du mot « circ » en exposant.
	it.each([
		['60^{\\circ}', '60°'],
		['60^\\circ', '60°'],
		['99{,}59^{\\circ}', '99","59°'],
		['\\cos(30^{\\circ})', 'cos(30°)'],
		['g\\circ f', 'g compose f']
	])('%s → %s', (latex, typst) => {
		expect(convertLatexToTypstMath(latex)).toBe(typst);
	});
});

describe('align* : ligne qui commence par \\left', () => {
	// 2026-09-25 : `&\left(…` était découpé comme `\le` (≤) suivi de « ft(… » —
	// variable inconnue qui fait échouer tout le PDF (corrigé R1, produit scalaire).
	it('`\\left(` n’est pas pris pour `\\le`', async () => {
		const typst = await markdownToTypst(
			'$$\\begin{align*}&\\left(a+b\\right)^2\\\\&=a^2+2ab+b^2\\end{align*}$$',
			{ includeSetup: false }
		);
		expect(corps(typst)).not.toContain('<=');
		expect(typst).not.toMatch(/\bft\(/);
	});

	it('`\\leqslant` en entier, pas `\\leq` + « slant »', async () => {
		const typst = await markdownToTypst('$$\\begin{align*}x&\\leqslant 2\\\\y&=3\\end{align*}$$', {
			includeSetup: false
		});
		expect(typst).toContain('[$lt.eq.slant$]');
	});

	it('`\\le` en tête de ligne reste un symbole d’alignement', async () => {
		const typst = await markdownToTypst('$$\\begin{align*}x&\\le 2\\\\y&\\leq 3\\end{align*}$$', {
			includeSetup: false
		});
		expect(typst).toContain('[$<=$]');
	});
});

describe('convertLatexToTypstMath - Majuscules puis minuscule', () => {
	// 2026-12-01 : `\\widehat{AOy}` donnait `hat(A Oy)` — `Oy` variable inconnue, le PDF d'une
	// série d'automatismes (angle à construire) en échec
	it.each([
		['\\widehat{AOy}', 'hat(A O y)'],
		['AOy', 'A O y'],
		['ABCx', 'A B C x'],
		['AB', 'A B']
	])('%s → %s', (latex, typst) => {
		expect(convertLatexToTypstMath(latex)).toBe(typst);
	});
});

describe('convertLatexToTypstMath - Minuscule suivie d’une majuscule', () => {
	// 2026-09-25 : `kAD^2` donnait `kA D^2` — `kA` variable inconnue qui fait échouer
	// tout le PDF (corrigé de l'exercice de recherche 709bf53b, carré EFGH).
	it.each([
		['kAD^2', 'k A D^2'],
		['kAB', 'k A B'],
		['aB', 'a B'],
		['2kAB', '2k A B']
	])('%s → %s', (latex, typst) => {
		expect(convertLatexToTypstMath(latex)).toBe(typst);
	});

	it('fonction ou nom grec suivi d’une majuscule : préservé', () => {
		expect(convertLatexToTypstMath('\\sin A')).toBe('sin A');
		expect(convertLatexToTypstMath('\\Delta')).toBe('Delta');
		expect(convertLatexToTypstMath('\\cos\\widehat{A}')).toBe('cos hat(A)');
	});
});

describe('align* : membre de gauche des lignes suivantes', () => {
	// 2026-09-26 : seule la PREMIÈRE ligne d'un align* gardait son membre de gauche
	// dans le PDF. `0.2+p+2p+0.35&=1\\ 3p&=0.45\\ p&=0.15` s'affichait
	// « 0,2+p+2p+0,35 = 1 / = 0,45 / = 0,15 » : une chaîne d'égalités fausse.
	const lignes = (typst: string) =>
		typst.split('\n').filter((l) => l.trim().startsWith('[') && l.includes('[$'));

	it('chaque ligne garde son membre de gauche', async () => {
		const typst = await markdownToTypst('$$\\begin{align*}a+b&=1\\\\2x&=4\\\\y&=5\\end{align*}$$', {
			includeSetup: false
		});
		const [l1, l2, l3] = lignes(typst);
		expect(l1).toContain('[$a+b$], [$=$], [$1$]');
		expect(l2).toContain('[$2x$], [$=$], [$4$]');
		expect(l3).toContain('[$y$], [$=$], [$5$]');
	});

	it('ligne de continuation (&= en tête) : colonne de gauche vide, comme avant', async () => {
		const typst = await markdownToTypst('$$\\begin{align*}x&=1+1\\\\&=2\\end{align*}$$', {
			includeSetup: false
		});
		expect(lignes(typst)[1]).toMatch(/^\s*\[\], \[\$=\$\], \[\$2\$\]/);
	});

	it('ligne sans & : l’expression n’est écrite qu’une fois', async () => {
		const typst = await markdownToTypst('$$\\begin{align*}x+1\\\\y&=2\\end{align*}$$', {
			includeSetup: false
		});
		const premiere = lignes(typst)[0];
		expect(premiere.match(/x\s*\+\s*1/g)).toHaveLength(1);
	});
});

describe('espace de contrôle `\\ ` dans un align* ou un cases', () => {
	// 2026-10-03 : `x^2=4 \iff\ & x=2` — le découpage sur `&` puis `.trim()` ôtait
	// l'espace de `\ ` : la cellule finissait par `\`, qui échappait le `$` fermant
	// (`<=>\$`) → « unclosed delimiter », TOUTE la fiche PDF échouait.
	const sansEchappementOrphelin = (typst: string) => {
		// Aucun `\` juste avant le `$` fermant d'une cellule, ni avant `)`, ni `\&`
		expect(typst).not.toMatch(/\\\$/);
		expect(typst).not.toMatch(/\\\)/);
		expect(typst).not.toMatch(/\\&/);
	};

	it('`\\iff\\ &` : espace avant le `&` (membre de gauche)', async () => {
		const typst = await markdownToTypst('$$\\begin{align*}x^2 = 4 \\iff\\ & x = 2\\end{align*}$$', {
			includeSetup: false
		});
		sansEchappementOrphelin(typst);
		expect(typst).toContain('<=> space');
	});

	it('`&\\iff\\ &` : deux `&` autour du symbole', async () => {
		const typst = await markdownToTypst(
			'$$\\begin{align*}x^2 = 4 &\\iff\\ & x = 2 \\\\ &\\iff\\ & x = -2\\end{align*}$$',
			{ includeSetup: false }
		);
		sansEchappementOrphelin(typst);
		expect(typst).toContain('[$<=>$]');
		expect(typst).toMatch(/x = 2/);
	});

	it('`\\ ` en fin de ligne avant `\\\\`, et suivi d’un retour à la ligne', async () => {
		const typst = await markdownToTypst(
			'$$\\begin{align*}a &= b\\ \\\\ c &= d\\\n\\end{align*}$$',
			{ includeSetup: false }
		);
		sansEchappementOrphelin(typst);
	});

	it('`\\ ` en fin de ligne d’un cases', () => {
		const typst = convertLatexToTypstMath('\\begin{cases} x = 1\\ \\\\ y = 2 \\end{cases}');
		expect(typst).not.toMatch(/\\\)/);
	});

	it('`\\ ` hors environnement : espace (inchangé)', () => {
		expect(convertLatexToTypstMath('400\\ \\text{m}')).toMatch(/400 +space +/);
	});
});
