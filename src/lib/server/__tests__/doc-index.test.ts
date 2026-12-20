/**
 * Docs publiées sur la page de l'admin (chantier page-documentation, PR 2) : seules `systeme/`,
 * `pratiques/`, `adr/` et la carte sont embarquées ; une doc de `systeme/` ou de `pratiques/`
 * ne paraît qu'une fois revérifiée (`verifie:`) ; les ADR paraissent toutes. Titres et dates
 * lus au build (`virtual:docs-index`), pas à chaque visite.
 */
import { describe, expect, it } from 'vitest';
import { DOC_INDEX } from 'virtual:docs-index';
import {
	DOC_RUBRIQUES,
	buildDocIndex,
	docImprovements,
	docSummary,
	isEmbeddedDoc,
	resolveDocImageKey
} from '#lib/server/doc-index.ts';

// Constantes

const VERIFIEE =
	"---\nrubrique: outils\ncouvre:\n  - 'src/x/**'\nverifie: 2026-12-08\n---\n\n# 🏗️ Titre vérifié\n";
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
			{
				key: 'systeme/a.md',
				title: 'Titre vérifié',
				verifie: '2026-12-08',
				rubrique: 'outils',
				summary: null
			}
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
			{ key: 'README.md', title: 'Carte', verifie: null, rubrique: null, summary: null },
			{
				key: 'adr/0001-x.md',
				title: '0001 — Décision',
				verifie: null,
				rubrique: 'decisions',
				summary: null
			}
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
				rubrique: 'sous-le-capot',
				summary: null,
				generated: true
			}
		]);
	});

	it('sans titre de niveau 1 : le nom du fichier', () => {
		expect(buildDocIndex([{ key: 'adr/sans-titre.md', content: 'texte\n' }])).toEqual([
			{
				key: 'adr/sans-titre.md',
				title: 'sans-titre',
				verifie: null,
				rubrique: 'decisions',
				summary: null
			}
		]);
	});

	it('la ligne de résumé est tirée de « Ce que ça fait »', () => {
		const content =
			VERIFIEE + '\n## En clair\n\n### Ce que ça fait\n\nLa doc fait ceci. Puis cela.\n';
		expect(buildDocIndex([{ key: 'systeme/a.md', content }])[0].summary).toBe('La doc fait ceci.');
	});
});

describe('buildDocIndex : la rubrique, garde du rangement', () => {
	const sans = "---\ncouvre:\n  - 'src/x/**'\nverifie: 2026-12-08\n---\n\n# Sans rubrique\n";
	const inconnue = sans.replace('---\ncouvre', '---\nrubrique: cuisine\ncouvre');

	it('une doc publiée sans rubrique : erreur qui nomme la doc', () => {
		expect(() => buildDocIndex([{ key: 'pratiques/b.md', content: sans }])).toThrow(
			/docs\/pratiques\/b\.md.*sans rubrique/
		);
	});

	it('une rubrique inconnue : erreur qui nomme la doc et la rubrique', () => {
		expect(() => buildDocIndex([{ key: 'systeme/c.md', content: inconnue }])).toThrow(
			/docs\/systeme\/c\.md.*« cuisine »/
		);
	});

	it('toutes les docs fautives sont nommées d’un coup', () => {
		expect(() =>
			buildDocIndex([
				{ key: 'systeme/c.md', content: inconnue },
				{ key: 'pratiques/b.md', content: sans }
			])
		).toThrow(/pratiques\/b\.md[\s\S]*systeme\/c\.md/);
	});

	it('une doc non publiée (sans verifie:) n’a pas besoin de rubrique', () => {
		expect(buildDocIndex([{ key: 'systeme/a.md', content: NON_VERIFIEE }])).toEqual([]);
	});

	it('une ADR va dans « Décisions », quelle que soit son en-tête', () => {
		const adr = '---\nrubrique: outils\n---\n# 0002 — Autre\n';
		expect(buildDocIndex([{ key: 'adr/0002-y.md', content: adr }])[0].rubrique).toBe('decisions');
	});
});

describe('docSummary : une ligne tirée de « Ce que ça fait »', () => {
	const doc = (section: string) =>
		`# T\n\n## En clair\n\n### Ce que ça fait\n\n${section}\n\n### Suite\n`;

	it('la première phrase du premier paragraphe', () => {
		expect(docSummary(doc('Le grapheur dessine\nles courbes. Il fait aussi ça.'))).toBe(
			'Le grapheur dessine les courbes.'
		);
	});

	it('gras, liens et code → texte simple', () => {
		expect(
			docSummary(doc('Le **moteur** lit [une ligne](a.md) comme `f(3)` et _rend_ un nombre.'))
		).toBe('Le moteur lit une ligne comme f(3) et rend un nombre.');
	});

	it('italique après une apostrophe ; phrase finie par « … »', () => {
		expect(docSummary(doc("Un compagnon d'_Ubu Roi_ : .a, .b… Cette doc dit tout."))).toBe(
			"Un compagnon d'Ubu Roi : .a, .b…"
		);
	});

	it('ligne longue : coupée au mot, avec « … »', () => {
		const long = 'abcdefg '.repeat(40).trim() + '.';
		const summary = docSummary(doc(long));
		expect(summary?.endsWith('…')).toBe(true);
		expect(summary?.length).toBeLessThanOrEqual(161);
		expect(summary?.slice(0, -1)).toMatch(/^abcdefg( abcdefg)*$/);
	});

	it('le paragraphe s’arrête à la liste qui le suit ; « : » final → « … »', () => {
		expect(docSummary(doc('Chaque nuit, le Mac rejoue :\n1. les preuves ;\n2. les tests.'))).toBe(
			'Chaque nuit, le Mac rejoue…'
		);
	});

	it('sans « Ce que ça fait » : le premier paragraphe de « En clair »', () => {
		expect(docSummary('## En clair\n\nLes règles de la mise au propre. Etc.\n\n# Titre\n')).toBe(
			'Les règles de la mise au propre.'
		);
	});

	it('« Ce que ça fait » qui commence par une liste : repli sur « En clair »', () => {
		expect(
			docSummary('## En clair\n\nLe texte clair. Suite.\n\n### Ce que ça fait\n\n- a\n- b\n')
		).toBe('Le texte clair.');
	});

	it('ni l’un ni l’autre : null', () => {
		expect(docSummary('# Titre\n\nTexte.\n')).toBeNull();
	});
});

describe('docImprovements : la liste « Ce qu’on pourrait améliorer »', () => {
	it('le texte de la section, sans son titre, jusqu’au titre suivant de même niveau', () => {
		const body =
			"## En clair\n\n### Ce qu'on pourrait améliorer\n\n- **A** : un.\n- B.\n\n#### détail\n\nx\n\n### Les décisions\n\ny\n";
		expect(docImprovements(body)).toBe('- **A** : un.\n- B.\n\n#### détail\n\nx');
	});

	it('jusqu’à un titre de niveau supérieur', () => {
		expect(docImprovements('### Ce qu’on pourrait améliorer\n\n- A.\n\n# Titre\n')).toBe('- A.');
	});

	it('absente ou vide : null', () => {
		expect(docImprovements('# T\n\ntexte\n')).toBeNull();
		expect(docImprovements("### Ce qu'on pourrait améliorer\n\n### Autre\n")).toBeNull();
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

	it('chaque doc publiée, la carte exceptée, a une rubrique connue', () => {
		const slugs: readonly string[] = DOC_RUBRIQUES.map((r) => r.slug);
		const sans = DOC_INDEX.filter(
			(entry) => entry.key !== 'README.md' && !slugs.includes(entry.rubrique ?? '')
		);
		expect(sans.map((entry) => entry.key)).toEqual([]);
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
