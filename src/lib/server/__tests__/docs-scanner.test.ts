/**
 * Doc de l'admin : rubriques rangées d'après les vrais dossiers de `docs/`, lecture des docs
 * publiées, recherche dans leur texte (la recherche elle-même : `doc-search.test.ts`).
 */
import { describe, expect, it } from 'vitest';
import { DOC_INDEX } from 'virtual:docs-index';
import {
	docCategories,
	docCategoryName,
	docIsGenerated,
	docVerifiedOn,
	readDocFile,
	searchPublishedDocs,
	orderDocCategories,
	resolveDocPath,
	type DocCategory
} from '#lib/server/docs-scanner.ts';

// Functions

function category(path: string, docs: { path: string; title: string }[]): DocCategory {
	return {
		name: path,
		icon: '📄',
		path,
		docs
	};
}

describe('orderDocCategories : ordre des rubriques', () => {
	it('systeme, pratiques, adr en tête, dans cet ordre ; les autres après', () => {
		const paths = ['ref', 'adr', 'pratiques', 'systeme'];
		const ordered = orderDocCategories(paths.map((p) => category(p, [])));
		expect(ordered.map((c) => c.path)).toEqual(['systeme', 'pratiques', 'adr', 'ref']);
	});
});

describe('docCategories : rubriques tirées de l’index des docs publiées', () => {
	it('range par premier dossier ; la carte n’est dans aucune rubrique ; README d’abord', () => {
		const categories = docCategories([
			{ key: 'README.md', title: 'Carte', verifie: null },
			{ key: 'adr/0001-x.md', title: 'Décision', verifie: null },
			{ key: 'systeme/b.md', title: 'Bêta', verifie: '2026-12-08' },
			{ key: 'systeme/README.md', title: 'Système', verifie: '2026-12-08' },
			{ key: 'systeme/a.md', title: 'Alpha', verifie: '2026-12-08' }
		]);
		expect(categories.map((c) => [c.path, c.name])).toEqual([
			['systeme', 'Système'],
			['adr', 'Décisions (ADR)']
		]);
		expect(categories[0].docs.map((d) => d.path)).toEqual(['README.md', 'a.md', 'b.md']);
	});

	it('les vraies rubriques : systeme, pratiques, adr, rien d’autre', () => {
		expect(docCategories().map((c) => c.path)).toEqual(['systeme', 'pratiques', 'adr']);
	});
});

describe('docCategoryName', () => {
	it('nomme en français les rubriques connues', () => {
		expect(docCategoryName('systeme')).toBe('Système');
		expect(docCategoryName('adr')).toBe('Décisions (ADR)');
	});

	it('une rubrique inconnue garde le nom de son dossier, avec une capitale', () => {
		expect(docCategoryName('ref')).toBe('Ref');
	});
});

describe('lecture des docs embarquées (finding M7)', () => {
	it('un chemin qui sort de docs/ ne lit rien', async () => {
		expect(await readDocFile('../package.json')).toBeNull();
		expect(await readDocFile('systeme/../../.env')).toBeNull();
	});
	it('un fichier qui n’est pas un .md ne lit rien', async () => {
		expect(await readDocFile('ref/inexistant.json')).toBeNull();
	});
	it('hors des dossiers publiés (wip/, archive/) : rien', async () => {
		expect(await readDocFile('wip/x-progress.md')).toBeNull();
		expect(await readDocFile('archive/y.md')).toBeNull();
	});
	it('la carte se lit ; une doc publiée datée a sa date, la carte non', async () => {
		expect(await readDocFile('README.md')).toContain('# ');
		const datee = DOC_INDEX.find((entry) => entry.verifie !== null);
		expect(datee).toBeDefined();
		expect(docVerifiedOn(datee?.key ?? '')).toMatch(/^\d{4}-\d{2}-\d{2}$/);
		expect(docVerifiedOn('README.md')).toBeNull();
	});
	it('un nom hérité d’Object ne lit rien', async () => {
		expect(await readDocFile('constructor')).toBeNull();
	});
});

describe('resolveDocPath : une adresse de la page → une doc ou un dossier', () => {
	const keys = [
		'README.md',
		'systeme/auth.md',
		'systeme/python/README.md',
		'systeme/python/worker.md',
		'systeme/programmes/2de.md',
		'systeme/programmes/bornes/cycle3.md',
		'adr/README.md'
	];

	it('une doc, avec ou sans .md', () => {
		expect(resolveDocPath('systeme/auth', keys)).toEqual({ kind: 'doc', file: 'systeme/auth.md' });
		expect(resolveDocPath('systeme/auth.md', keys)).toEqual({
			kind: 'doc',
			file: 'systeme/auth.md'
		});
	});

	it('un dossier qui a un README : le README', () => {
		expect(resolveDocPath('adr', keys)).toEqual({ kind: 'doc', file: 'adr/README.md' });
		expect(resolveDocPath('systeme/python/', keys)).toEqual({
			kind: 'doc',
			file: 'systeme/python/README.md'
		});
		expect(resolveDocPath('systeme/python/README', keys)).toEqual({
			kind: 'doc',
			file: 'systeme/python/README.md'
		});
	});

	it('un dossier sans README : la liste de ce qu’il contient, sous-dossiers compris', () => {
		expect(resolveDocPath('systeme/programmes', keys)).toEqual({
			kind: 'dossier',
			dir: 'systeme/programmes',
			files: ['systeme/programmes/2de.md', 'systeme/programmes/bornes/cycle3.md']
		});
	});

	it('rien : null ; un chemin qui sort de docs/ : null', () => {
		expect(resolveDocPath('systeme/inconnu', keys)).toBeNull();
		expect(resolveDocPath('', keys)).toBeNull();
		expect(resolveDocPath('../package', keys)).toBeNull();
		expect(resolveDocPath('systeme/../../.env', keys)).toBeNull();
	});
});

describe('searchPublishedDocs : recherche dans les vraies docs publiées', () => {
	it('trouve un texte des docs, avec la phrase trouvée, et rien hors des docs publiées', async () => {
		const { results, total } = await searchPublishedDocs('pnpm db:types');
		expect(total).toBeGreaterThan(0);
		expect(results.some((result) => result.excerpt?.match === 'pnpm db:types')).toBe(true);
		const published = new Set(DOC_INDEX.map((entry) => entry.key));
		expect(results.filter((result) => !published.has(result.key))).toEqual([]);
	});
});

describe('docIsGenerated', () => {
	it('la doc des tables de la base, et elle seule parmi ces deux', () => {
		expect(docIsGenerated('systeme/base-de-donnees-tables.md')).toBe(true);
		expect(docIsGenerated('systeme/base-de-donnees.md')).toBe(false);
	});
});
