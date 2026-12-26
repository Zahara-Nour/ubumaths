/**
 * Doc de l'admin : rubriques rangées d'après l'en-tête des docs (`rubrique:`), lecture des docs
 * publiées, recherche dans leur texte (la recherche elle-même : `doc-search.test.ts`).
 */
import { describe, expect, it } from 'vitest';
import { DOC_INDEX } from 'virtual:docs-index';
import {
	docCategories,
	docIsGenerated,
	docVerifiedOn,
	docsToReverify,
	improvementsByCategory,
	readDocFile,
	searchPublishedDocs,
	resolveDocPath
} from '#lib/server/docs-scanner.ts';
import type { DocIndexEntry } from '#lib/server/doc-index.ts';

// Functions

function entry(key: string, title: string, rubrique: DocIndexEntry['rubrique']): DocIndexEntry {
	return { key, title, verifie: '2026-12-08', rubrique, summary: `Résumé de ${title}.` };
}

// Constantes

const INDEX: DocIndexEntry[] = [
	{ key: 'README.md', title: 'Carte', verifie: null, rubrique: null, summary: null },
	entry('adr/0001-x.md', 'Décision', 'decisions'),
	entry('systeme/b.md', 'Bêta', 'outils'),
	entry('systeme/python/README.md', 'Python', 'outils'),
	entry('systeme/python/a.md', 'Python : a', 'outils'),
	entry('pratiques/c.md', 'Gamma', 'claude'),
	entry('systeme/e.md', 'Élèves', 'eleves')
];

describe('docCategories : les rubriques de l’en-tête, dans l’ordre de la page', () => {
	it('ordre des rubriques ; rubrique sans doc absente ; la carte nulle part', () => {
		expect(docCategories(INDEX).map((c) => c.slug)).toEqual([
			'eleves',
			'outils',
			'claude',
			'decisions'
		]);
	});

	it('dans une rubrique : par chemin, le README d’un dossier avant ses docs ; résumé gardé', () => {
		const outils = docCategories(INDEX).find((c) => c.slug === 'outils');
		expect(outils?.name).toBe('Outils de maths');
		expect(outils?.docs).toEqual([
			{ key: 'systeme/b.md', title: 'Bêta', summary: 'Résumé de Bêta.' },
			{ key: 'systeme/python/README.md', title: 'Python', summary: 'Résumé de Python.' },
			{ key: 'systeme/python/a.md', title: 'Python : a', summary: 'Résumé de Python : a.' }
		]);
	});

	it('les vraies docs : chaque doc publiée, la carte exceptée, dans une rubrique', () => {
		const rangees = docCategories().flatMap((c) => c.docs.map((d) => d.key));
		expect(rangees.sort()).toEqual(
			DOC_INDEX.map((e) => e.key)
				.filter((k) => k !== 'README.md')
				.sort()
		);
	});
});

describe('improvementsByCategory : « Ce qu’on pourrait améliorer », par rubrique puis par doc', () => {
	it('seules les docs qui ont la liste ; rubriques et docs dans l’ordre de la page', () => {
		const texts = new Map([
			['systeme/b.md', "## En clair\n\n### Ce qu'on pourrait améliorer\n\n- Bêta mieux.\n"],
			['systeme/e.md', "### Ce qu'on pourrait améliorer\n\n- Élèves mieux.\n"],
			['pratiques/c.md', '# Gamma\n\nRien à améliorer.\n']
		]);
		expect(improvementsByCategory(INDEX, texts)).toEqual([
			{
				slug: 'eleves',
				name: 'Élèves et classes',
				icon: '🎓',
				docs: [{ key: 'systeme/e.md', title: 'Élèves', markdown: '- Élèves mieux.' }]
			},
			{
				slug: 'outils',
				name: 'Outils de maths',
				icon: '🧮',
				docs: [{ key: 'systeme/b.md', title: 'Bêta', markdown: '- Bêta mieux.' }]
			}
		]);
	});
});

describe('docsToReverify : la liste avec les titres', () => {
	it('titre de l’index ; une doc qui n’est plus publiée est écartée ; ordre gardé', () => {
		const state = {
			source: 'version' as const,
			calculeLe: '2026-12-18',
			docs: [
				{ doc: 'systeme/e.md', verifie: '2026-12-08', count: 9 },
				{ doc: 'systeme/retiree.md', verifie: '2026-12-08', count: 5 },
				{ doc: 'systeme/b.md', verifie: '2026-12-10', count: 1 }
			]
		};
		expect(docsToReverify(state, INDEX)).toEqual({
			source: 'version',
			calculeLe: '2026-12-18',
			docs: [
				{ key: 'systeme/e.md', title: 'Élèves', verifie: '2026-12-08', count: 9 },
				{ key: 'systeme/b.md', title: 'Bêta', verifie: '2026-12-10', count: 1 }
			]
		});
	});

	it('indisponible : null', () => {
		expect(docsToReverify(null, INDEX)).toBeNull();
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
