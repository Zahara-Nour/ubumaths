/**
 * Recherche dans le texte des docs de l'admin (chantier page-documentation, Q3 du 2026-12-08) :
 * côté serveur, chaque résultat donne le titre et la phrase trouvée.
 */
import { describe, expect, it } from 'vitest';
import { searchDocs, type SearchableDoc } from '#lib/server/doc-search.ts';

// Constantes

const DOCS: SearchableDoc[] = [
	{
		key: 'systeme/atelier.md',
		title: 'Atelier',
		content: [
			'---',
			'couvre:',
			'  - src/lib/atelier/**',
			'verifie: 2026-12-08',
			'---',
			'',
			'# Atelier',
			'',
			"L'Atelier est la calculatrice formelle. Il lit une ligne, la range dans la mémoire",
			'et affiche le résultat. Les **données** de la ligne ne sont jamais écrites en base.',
			'',
			'```ts',
			'const memoire = new Map();',
			'```'
		].join('\n')
	},
	{
		key: 'pratiques/rls-echecs-silencieux.md',
		title: 'La RLS échoue en silence',
		content: [
			'# La RLS échoue en silence',
			'',
			'Un refus rend zéro ligne, sans erreur. Voir [les données](../systeme/base-de-donnees.md).',
			'Une autre phrase sur les données.'
		].join('\n')
	},
	{
		key: 'adr/0001-donnees-eu.md',
		title: 'Données en Europe',
		content: '# Données en Europe\n\nLa base est hébergée à Paris.'
	}
];

// Functions

function keys(query: string): string[] {
	return searchDocs(DOCS, query).results.map((result) => result.key);
}

describe('searchDocs : nominal', () => {
	it('trouve un mot du TEXTE, absent du titre et du chemin, et rend la phrase trouvée', () => {
		const { results } = searchDocs(DOCS, 'calculatrice formelle');
		expect(results.map((r) => r.key)).toEqual(['systeme/atelier.md']);
		const excerpt = results[0].excerpt;
		expect(excerpt?.match).toBe('calculatrice formelle');
		expect(`${excerpt?.before}${excerpt?.match}${excerpt?.after}`).toBe(
			"L'Atelier est la calculatrice formelle."
		);
	});

	it('sans accents ni majuscules : « DONNEES » trouve « données », la phrase garde ses accents', () => {
		const { results } = searchDocs(DOCS, 'DONNEES');
		expect(results.map((r) => r.key)).toEqual([
			'adr/0001-donnees-eu.md',
			'pratiques/rls-echecs-silencieux.md',
			'systeme/atelier.md'
		]);
		const atelier = results.find((r) => r.key === 'systeme/atelier.md');
		expect(atelier?.excerpt?.match).toBe('données');
	});

	it('titre trouvé d’abord, puis le plus d’occurrences dans le texte', () => {
		// « données » : titre de l'ADR ; 2 fois dans rls (lien compris) ; 1 fois dans l'atelier
		expect(keys('données')).toEqual([
			'adr/0001-donnees-eu.md',
			'pratiques/rls-echecs-silencieux.md',
			'systeme/atelier.md'
		]);
		expect(searchDocs(DOCS, 'données').results[1].hits).toBe(2);
	});

	it('la phrase trouvée est lisible : ni astérisques, ni lien en markdown', () => {
		const rls = searchDocs(DOCS, 'zéro ligne').results[0];
		expect(rls.excerpt?.before).toBe('Un refus rend ');
		const lien = searchDocs(DOCS, 'les données').results[0].excerpt;
		expect(`${lien?.before}${lien?.match}${lien?.after}`).toBe('Voir les données.');
		const gras = searchDocs(DOCS, 'ligne ne sont').results[0].excerpt;
		expect(gras?.before).toBe('Les données de la ');
	});

	it('gras coupé par un retour à la ligne : ni astérisques au début, ni à la fin', () => {
		const doc = {
			key: 'pratiques/y.md',
			title: 'Y',
			content:
				'Règle : **après un pnpm db:types qui amène\nune table, la classer** (dans le doute).'
		};
		const excerpt = searchDocs([doc], 'db:types').results[0].excerpt;
		expect(`${excerpt?.before}${excerpt?.match}${excerpt?.after}`).toBe(
			'après un pnpm db:types qui amène une table, la classer (dans le doute).'
		);
	});

	it('cherche aussi dans le code des docs', () => {
		expect(keys('new Map')).toEqual(['systeme/atelier.md']);
	});

	it('le chemin compte : « rls-echecs » trouve la doc par son nom de fichier', () => {
		const { results } = searchDocs(DOCS, 'rls-echecs');
		expect(results.map((r) => r.key)).toEqual(['pratiques/rls-echecs-silencieux.md']);
		expect(results[0].excerpt).toBeNull();
	});
});

describe('searchDocs : limites', () => {
	it('l’en-tête YAML ne se cherche pas', () => {
		expect(keys('src/lib/atelier')).toEqual([]);
		expect(keys('2026-12-08')).toEqual([]);
	});

	it('espaces multiples ou insécables dans la recherche : comme une espace simple', () => {
		expect(keys('calculatrice   formelle')).toEqual(['systeme/atelier.md']);
		expect(keys('calculatrice\u00a0formelle')).toEqual(['systeme/atelier.md']);
	});

	it('texte vide ou blanc : aucun résultat', () => {
		expect(searchDocs(DOCS, '   ')).toEqual({ results: [], total: 0 });
	});

	it('une seule lettre : titre et chemin seulement, pas le texte', () => {
		// « z » n'est dans aucun titre ni chemin, mais dans « zéro » (texte)
		expect(keys('z')).toEqual([]);
	});

	it('au plus `limit` résultats, `total` compte tout', () => {
		const { results, total } = searchDocs(DOCS, 'données', 2);
		expect(results).toHaveLength(2);
		expect(total).toBe(3);
	});

	it('phrase très longue : coupée autour du mot trouvé, avec des points de suspension', () => {
		const long = `${'mot '.repeat(80)}cible ${'suite '.repeat(80)}fin.`;
		const excerpt = searchDocs([{ key: 'pratiques/x.md', title: 'X', content: long }], 'cible')
			.results[0].excerpt;
		expect(excerpt?.match).toBe('cible');
		expect(excerpt?.before.startsWith('…')).toBe(true);
		expect(excerpt?.after.endsWith('…')).toBe(true);
		expect((excerpt?.before.length ?? 0) + (excerpt?.after.length ?? 0)).toBeLessThan(260);
	});
});

describe('searchDocs : aucun résultat', () => {
	it('un mot absent partout : liste vide', () => {
		expect(searchDocs(DOCS, 'introuvable')).toEqual({ results: [], total: 0 });
	});
});
