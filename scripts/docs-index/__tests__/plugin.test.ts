/**
 * Module `virtual:docs-index` (chantier doc-en-clair) : les images citées par les docs
 * publiées sont importées (`?url`, émises par Vite) ; celles des docs non publiées, non.
 */
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { afterEach, describe, expect, it } from 'vitest';
import { docImageKeys, docsIndexModule } from '../plugin.ts';

// Variables

let dir = '';

// Functions

function write(path: string, content: string): void {
	const full = join(dir, path);
	mkdirSync(join(full, '..'), { recursive: true });
	writeFileSync(full, content);
}

afterEach(() => {
	if (dir) rmSync(dir, { recursive: true, force: true });
	dir = '';
});

describe('docsIndexModule : images', () => {
	it('les images des docs publiées seulement, une fois chacune', () => {
		dir = mkdtempSync(join(tmpdir(), 'docs-index-'));
		write(
			'systeme/a.md',
			"---\nrubrique: outils\nverifie: '2026-12-14'\n---\n# A\n\n![x](images/a.webp) ![y](images/a.webp)\n"
		);
		write(
			'systeme/b.md',
			"---\nrubrique: outils\nverifie: '2026-12-14'\n---\n# B\n\n![z](../pratiques/images/p.png)\n"
		);
		write('systeme/brouillon.md', '# Pas revérifiée\n\n![n](images/n.png)\n');
		write('systeme/images/a.webp', 'x');
		write('pratiques/images/p.png', 'x');
		write('systeme/images/n.png', 'x');

		const code = docsIndexModule(dir);
		expect(code).toContain('import __docImage0 from "/docs/pratiques/images/p.png?url";');
		expect(code).toContain('import __docImage1 from "/docs/systeme/images/a.webp?url";');
		expect(code).not.toContain('n.png');
		expect(code).toContain(
			'export const DOC_IMAGES = {\n\t"pratiques/images/p.png": __docImage0,\n\t"systeme/images/a.webp": __docImage1\n};'
		);
	});

	it('une image citée mais absente du disque : pas importée (la page ne tombe pas)', () => {
		dir = mkdtempSync(join(tmpdir(), 'docs-index-'));
		write(
			'systeme/a.md',
			"---\nrubrique: outils\nverifie: '2026-12-14'\n---\n# A\n\n![x](images/absente.png)\n"
		);
		const code = docsIndexModule(dir);
		expect(code).not.toContain('absente.png');
		expect(code).toContain('export const DOC_IMAGES = {};');
	});

	it('sans image : DOC_IMAGES vide', () => {
		dir = mkdtempSync(join(tmpdir(), 'docs-index-'));
		write('systeme/a.md', "---\nrubrique: outils\nverifie: '2026-12-14'\n---\n# A\n");
		expect(docsIndexModule(dir)).toContain('export const DOC_IMAGES = {};');
	});
});

describe('docsIndexModule : « À revérifier »', () => {
	it('la liste passée, ou null (« indisponible »)', () => {
		dir = mkdtempSync(join(tmpdir(), 'docs-index-'));
		write('systeme/a.md', "---\nrubrique: outils\nverifie: '2026-12-14'\n---\n# A\n");
		const state = {
			source: 'version' as const,
			calculeLe: '2026-12-18',
			docs: [{ doc: 'systeme/a.md', verifie: '2026-12-14', count: 2 }]
		};
		expect(docsIndexModule(dir, state)).toContain(
			`export const DOC_A_REVERIFIER = ${JSON.stringify(state)};`
		);
		expect(docsIndexModule(dir)).toContain('export const DOC_A_REVERIFIER = null;');
	});

	it('une doc publiée sans rubrique : le module ne se construit pas', () => {
		dir = mkdtempSync(join(tmpdir(), 'docs-index-'));
		write('systeme/a.md', "---\nverifie: '2026-12-14'\n---\n# A\n");
		expect(() => docsIndexModule(dir)).toThrow(/docs\/systeme\/a\.md/);
	});
});

describe('docImageKeys : images d’une doc à embarquer (chantier doc-en-clair)', () => {
	it('chemins relatifs à la doc, formats d’image seulement', () => {
		const body = [
			'![a](images/a.webp) ![b](../pratiques/b.png "titre")',
			'![c](<images/c d.jpg>) ![e](images/e.avif) ![f](images/f.gif) ![g](images/g.jpeg)'
		].join('\n');
		expect(docImageKeys('systeme/x.md', body)).toEqual([
			'pratiques/b.png',
			'systeme/images/a.webp',
			'systeme/images/c d.jpg',
			'systeme/images/e.avif',
			'systeme/images/f.gif',
			'systeme/images/g.jpeg'
		]);
	});

	it('ni svg, ni adresse externe, ni hors des dossiers embarqués, ni lien simple', () => {
		const body =
			'![s](images/s.svg) ![w](https://exemple.test/w.png) ![h](../wip/h.png) ![r](../../r.png) [l](images/l.png)';
		expect(docImageKeys('systeme/x.md', body)).toEqual([]);
	});

	it('une image dans un bloc de code ou du code en ligne n’en est pas une', () => {
		const body =
			'```md\n![a](images/a.png)\n```\n\n`![b](images/b.png)`\n\n    ![c](images/c.png)\n';
		expect(docImageKeys('systeme/x.md', body)).toEqual([]);
	});

	it('une image citée deux fois : une seule fois', () => {
		expect(docImageKeys('systeme/x.md', '![a](images/a.png) ![b](./images/a.png)')).toEqual([
			'systeme/images/a.png'
		]);
	});
});
