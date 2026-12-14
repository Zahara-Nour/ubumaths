/**
 * Docs publiées sur la page de l'admin (chantier page-documentation, PR 2) : seules `systeme/`,
 * `pratiques/`, `adr/` et la carte sont embarquées ; une doc de `systeme/` ou de `pratiques/`
 * ne paraît qu'une fois revérifiée (`verifie:`) ; les ADR paraissent toutes. Titres et dates
 * lus au build (`virtual:docs-index`), pas à chaque visite.
 */
import { describe, expect, it } from 'vitest';
import { DOC_INDEX } from 'virtual:docs-index';
import { buildDocIndex, isEmbeddedDoc, resolveDocImageKey } from '#lib/server/doc-index.ts';

// Constantes

const VERIFIEE = "---\ncouvre:\n  - 'src/x/**'\nverifie: 2026-12-08\n---\n\n# 🏗️ Titre vérifié\n";
const NON_VERIFIEE = "---\ncouvre:\n  - 'src/x/**'\n---\n\n# Titre ancien\n";

describe('isEmbeddedDoc : ce qui part dans le build', () => {
	it('la carte, systeme/, pratiques/ et adr/', () => {
		for (const key of [
			'README.md',
			'systeme/auth.md',
			'systeme/python/worker.md',
			'pratiques/tests.md',
			'adr/0001-x.md'
		]) {
			expect(isEmbeddedDoc(key), key).toBe(true);
		}
	});

	it('ni wip/, ni archive/, ni le lore, le registre, ref/ ou les transcriptions', () => {
		for (const key of [
			'wip/x-progress.md',
			'archive/2025/y.md',
			'Chiphres/z.md',
			'ecarts/registre.md',
			'ref/a.md',
			'session-transcripts/b.md',
			'autre.md'
		]) {
			expect(isEmbeddedDoc(key), key).toBe(false);
		}
	});
});

describe('buildDocIndex : docs publiées, titre et date', () => {
	it('une doc revérifiée : publiée, titre sans pictogramme, date', () => {
		expect(buildDocIndex([{ key: 'systeme/a.md', content: VERIFIEE }])).toEqual([
			{ key: 'systeme/a.md', title: 'Titre vérifié', verifie: '2026-12-08' }
		]);
	});

	it('une doc de systeme/ ou pratiques/ sans verifie: : absente', () => {
		expect(
			buildDocIndex([
				{ key: 'systeme/a.md', content: NON_VERIFIEE },
				{ key: 'pratiques/b.md', content: '# Sans en-tête\n' }
			])
		).toEqual([]);
	});

	it('une ADR et la carte : publiées sans verifie:', () => {
		expect(
			buildDocIndex([
				{ key: 'adr/0001-x.md', content: '# 0001 — Décision\n' },
				{ key: 'README.md', content: '# Carte\n' }
			])
		).toEqual([
			{ key: 'README.md', title: 'Carte', verifie: null },
			{ key: 'adr/0001-x.md', title: '0001 — Décision', verifie: null }
		]);
	});

	it('hors des dossiers embarqués : absente, même revérifiée', () => {
		expect(buildDocIndex([{ key: 'wip/a.md', content: VERIFIEE }])).toEqual([]);
	});

	it('une doc générée (tables de la base) : publiée sans verifie:, marquée générée', () => {
		expect(
			buildDocIndex([{ key: 'systeme/base-de-donnees-tables.md', content: '# Tables\n' }])
		).toEqual([
			{
				key: 'systeme/base-de-donnees-tables.md',
				title: 'Tables',
				verifie: null,
				generated: true
			}
		]);
	});

	it('sans titre de niveau 1 : le nom du fichier', () => {
		expect(buildDocIndex([{ key: 'adr/sans-titre.md', content: 'texte\n' }])).toEqual([
			{ key: 'adr/sans-titre.md', title: 'sans-titre', verifie: null }
		]);
	});
});

describe('virtual:docs-index : l’index lu sur les vraies docs', () => {
	const keys = DOC_INDEX.map((entry) => entry.key);

	it('contient la carte, des docs de systeme/, pratiques/ et adr/', () => {
		expect(keys).toContain('README.md');
		for (const dir of ['systeme/', 'pratiques/', 'adr/']) {
			expect(
				keys.some((key) => key.startsWith(dir)),
				dir
			).toBe(true);
		}
	});

	it('la doc des tables de la base, générée, est publiée', () => {
		expect(keys).toContain('systeme/base-de-donnees-tables.md');
	});

	it('rien d’autre que ce qui est embarqué', () => {
		expect(keys.filter((key) => !isEmbeddedDoc(key))).toEqual([]);
	});
});

describe('resolveDocImageKey', () => {
	it('chemin sous docs/ d’une image embarquable, ou null', () => {
		expect(resolveDocImageKey('images/a.webp', 'systeme/x.md')).toBe('systeme/images/a.webp');
		expect(resolveDocImageKey('images/a.webp?v=2', 'systeme/x.md')).toBe('systeme/images/a.webp');
		expect(resolveDocImageKey('images/c%20d.png', 'systeme/x.md')).toBe('systeme/images/c d.png');
		expect(resolveDocImageKey('images/100%.png', 'systeme/x.md')).toBeNull();
		expect(resolveDocImageKey('images/a.svg', 'systeme/x.md')).toBeNull();
		expect(resolveDocImageKey('/images/a.png', 'systeme/x.md')).toBeNull();
		expect(resolveDocImageKey('images/a.png', 'README.md')).toBeNull();
	});
});
