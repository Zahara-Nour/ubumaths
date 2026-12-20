/**
 * Rendu des docs de l'admin (chantier page-documentation, PR 1) : liens résolus depuis
 * le dossier de la doc lue, en-tête YAML hors du rendu, paragraphes non hachés,
 * ancres des titres comme sur GitHub (les liens des docs sont écrits pour GitHub).
 */
import { describe, expect, it } from 'vitest';
import {
	githubSlug,
	parseMarkdown,
	resolveDocHref,
	splitFrontmatter
} from '#lib/server/markdown-parser.ts';

// Constantes

const DOCS = '/dashboard/admin/docs';
const REPO = 'https://github.com/Zahara-Nour/ubumaths/blob/main';
const REPO_TREE = 'https://github.com/Zahara-Nour/ubumaths/tree/main';

/** Docs publiées sur la page (PR 2) : un lien vers une autre doc mène sur GitHub. */
const PUBLIEES: ReadonlySet<string> = new Set([
	'README.md',
	'systeme/atelier.md',
	'systeme/auth.md',
	'systeme/a.md',
	'systeme/y.md',
	'systeme/python/README.md',
	'pratiques/tests.md'
]);

describe('resolveDocHref : liens relatifs, depuis le dossier de la doc lue', () => {
	it('une doc du même dossier', () => {
		expect(resolveDocHref('atelier.md', 'systeme/questions.md', PUBLIEES)).toBe(
			`${DOCS}/systeme/atelier`
		);
	});

	it('une doc d’un autre dossier, ancre gardée', () => {
		expect(resolveDocHref('../pratiques/tests.md#vérifier', 'systeme/questions.md', PUBLIEES)).toBe(
			`${DOCS}/pratiques/tests#vérifier`
		);
	});

	it('depuis la carte (racine de docs/)', () => {
		expect(resolveDocHref('systeme/auth.md', 'README.md', PUBLIEES)).toBe(`${DOCS}/systeme/auth`);
	});

	it('la carte elle-même', () => {
		expect(resolveDocHref('../README.md', 'systeme/auth.md', PUBLIEES)).toBe(DOCS);
	});

	it('un dossier : sa page (README ou liste)', () => {
		expect(resolveDocHref('systeme/', 'README.md', PUBLIEES)).toBe(`${DOCS}/systeme`);
		expect(resolveDocHref('python/', 'systeme/auth.md', PUBLIEES)).toBe(`${DOCS}/systeme/python`);
	});

	it('un dossier sans / final : sa page aussi', () => {
		expect(resolveDocHref('../pratiques', 'systeme/auth.md', PUBLIEES)).toBe(`${DOCS}/pratiques`);
	});

	it('une requête suit la cible résolue, comme une ancre', () => {
		expect(resolveDocHref('a.md?x=1', 'systeme/auth.md', PUBLIEES)).toBe(`${DOCS}/systeme/a?x=1`);
	});

	it('hors de docs/ : le fichier sur GitHub', () => {
		expect(resolveDocHref('../../CONTEXT.md', 'systeme/auth.md', PUBLIEES)).toBe(
			`${REPO}/CONTEXT.md`
		);
		expect(resolveDocHref('../src/lib/x.ts#L3', 'README.md', PUBLIEES)).toBe(
			`${REPO}/src/lib/x.ts#L3`
		);
	});

	it('un fichier de docs/ qui n’est pas un .md : sur GitHub', () => {
		expect(resolveDocHref('schema.json', 'systeme/auth.md', PUBLIEES)).toBe(
			`${REPO}/docs/systeme/schema.json`
		);
	});

	it('une doc qui n’est pas publiée (wip/, sans verifie:) : sur GitHub, ancre gardée', () => {
		expect(resolveDocHref('../wip/x-progress.md#suite', 'systeme/auth.md', PUBLIEES)).toBe(
			`${REPO}/docs/wip/x-progress.md#suite`
		);
		expect(resolveDocHref('programmes/2de.md', 'systeme/auth.md', PUBLIEES)).toBe(
			`${REPO}/docs/systeme/programmes/2de.md`
		);
	});

	it('un dossier sans doc publiée : sur GitHub', () => {
		expect(resolveDocHref('wip/', 'README.md', PUBLIEES)).toBe(`${REPO_TREE}/docs/wip`);
		expect(resolveDocHref('../archive', 'systeme/auth.md', PUBLIEES)).toBe(
			`${REPO_TREE}/docs/archive`
		);
	});

	it('adresses complètes, ancres seules et chemins absolus : inchangés', () => {
		expect(resolveDocHref('https://exemple.test/a.md', 'README.md', PUBLIEES)).toBe(
			'https://exemple.test/a.md'
		);
		expect(resolveDocHref('mailto:x@exemple.test', 'README.md', PUBLIEES)).toBe(
			'mailto:x@exemple.test'
		);
		expect(resolveDocHref('#plus-bas', 'systeme/auth.md', PUBLIEES)).toBe('#plus-bas');
		expect(resolveDocHref('/dashboard', 'systeme/auth.md', PUBLIEES)).toBe('/dashboard');
	});
});

describe('splitFrontmatter : en-tête YAML', () => {
	it('lit rubrique, couvre (liste en bloc, guillemets ou non) et verifie', () => {
		const { frontmatter, body } = splitFrontmatter(
			"---\nrubrique: outils\ncouvre:\n  - 'src/lib/a/**'\n  - src/lib/b.ts\nverifie: 2026-12-08\n---\n\n# Titre\n"
		);
		expect(frontmatter).toEqual({
			couvre: ['src/lib/a/**', 'src/lib/b.ts'],
			verifie: '2026-12-08',
			rubrique: 'outils'
		});
		expect(body.trim()).toBe('# Titre');
	});

	it('lit couvre en ligne', () => {
		const { frontmatter } = splitFrontmatter("---\ncouvre: ['a.ts', b.ts]\n---\n# T\n");
		expect(frontmatter.couvre).toEqual(['a.ts', 'b.ts']);
	});

	it('un chemin écrit deux fois ne compte qu’une (L197)', () => {
		const { frontmatter } = splitFrontmatter(
			"---\ncouvre:\n  - 'src/a/**'\n  - src/b.ts\n  - 'src/a/**'\n---\n# T\n"
		);
		expect(frontmatter.couvre).toEqual(['src/a/**', 'src/b.ts']);
	});

	it('sans en-tête : rien, texte intact', () => {
		const { frontmatter, body } = splitFrontmatter('# Titre\n\n---\n\nsuite\n');
		expect(frontmatter).toEqual({ couvre: [], verifie: null, rubrique: null });
		expect(body).toBe('# Titre\n\n---\n\nsuite\n');
	});
});

describe('githubSlug : ancres comme GitHub', () => {
	it('garde les accents, retire la ponctuation, un tiret par espace', () => {
		expect(githubSlug('Doc revérifiée : verifie:')).toBe('doc-revérifiée--verifie');
		expect(githubSlug('BackLink — bouton retour (obligatoire)')).toBe(
			'backlink--bouton-retour-obligatoire'
		);
	});
});

describe('parseMarkdown : rendu d’une doc', () => {
	it('l’en-tête YAML n’est pas rendu ; il est rendu à part', async () => {
		const doc = await parseMarkdown(
			"---\ncouvre:\n  - 'src/x/**'\n---\n\n# Le titre\n\nTexte.\n",
			'systeme/x.md',
			PUBLIEES
		);
		expect(doc.html).not.toContain('couvre');
		expect(doc.html).not.toContain('<hr');
		expect(doc.title).toBe('Le titre');
		// Le titre est affiché par la page, pas une seconde fois dans le texte
		expect(doc.html).not.toContain('Le titre');
		expect(doc.frontmatter.couvre).toEqual(['src/x/**']);
	});

	it('un retour à la ligne du fichier ne coupe pas le paragraphe', async () => {
		const doc = await parseMarkdown('# T\n\nune ligne\nla suite\n', 'systeme/x.md', PUBLIEES);
		expect(doc.html).not.toContain('<br');
		expect(doc.html).toContain('une ligne\nla suite');
	});

	it('les liens sont résolus depuis le dossier de la doc', async () => {
		const doc = await parseMarkdown(
			'# T\n\nVoir [tests](../pratiques/tests.md).\n',
			'systeme/x.md',
			PUBLIEES
		);
		expect(doc.html).toContain(`href="${DOCS}/pratiques/tests"`);
	});

	it('le texte d’un lien garde sa mise en forme', async () => {
		const doc = await parseMarkdown('# T\n\n[`code` **gras**](y.md)\n', 'systeme/x.md', PUBLIEES);
		expect(doc.html).toContain('<code>code</code> <strong>gras</strong></a>');
	});

	it('titres : ancres GitHub, uniques, et sommaire des niveaux 2 et plus', async () => {
		const doc = await parseMarkdown(
			'# Titre\n\n## Doc revérifiée : `verifie:`\n\n### Détail\n\n## Détail\n',
			'systeme/x.md',
			PUBLIEES
		);
		expect(doc.html).toContain('<h2 id="doc-revérifiée--verifie">');
		expect(doc.html).toContain('<h3 id="détail">');
		expect(doc.html).toContain('<h2 id="détail-1">');
		expect(doc.toc).toEqual([
			{ id: 'doc-revérifiée--verifie', text: 'Doc revérifiée : verifie:', level: 2 },
			{ id: 'détail', text: 'Détail', level: 3 },
			{ id: 'détail-1', text: 'Détail', level: 2 }
		]);
	});

	it('l’ancre du titre de la page reste prise : un titre homonyme prend -1', async () => {
		const doc = await parseMarkdown('# Règles\n\n## Règles\n', 'systeme/x.md', PUBLIEES);
		expect(doc.html).toContain('<h2 id="règles-1">');
	});

	it('code : coloré si la langue est connue, sinon échappé tel quel', async () => {
		const doc = await parseMarkdown(
			'# T\n\n```ts\nconst a = 1;\n```\n\n```\n<b>brut</b>\n```\n',
			'systeme/x.md',
			PUBLIEES
		);
		expect(doc.html).toContain('<code class="hljs language-ts">');
		expect(doc.html).toContain('<span class="hljs-keyword">const</span>');
		expect(doc.html).toContain('&lt;b&gt;brut&lt;/b&gt;');
	});

	it('titres : pictogrammes retirés, sélecteur de variante compris', async () => {
		const doc = await parseMarkdown('# 🏗️ Système\n\n## 🛠️ Outils\n', 'systeme/x.md', PUBLIEES);
		expect(doc.title).toBe('Système');
		expect(doc.toc).toEqual([{ id: 'outils', text: 'Outils', level: 2 }]);
	});

	it('sans titre de niveau 1 : le nom du fichier', async () => {
		const doc = await parseMarkdown('Texte seul.\n', 'pratiques/mon-fichier.md', PUBLIEES);
		expect(doc.title).toBe('mon-fichier');
	});
});

describe('parseMarkdown : section « En clair » (chantier doc-en-clair)', () => {
	const DOC = [
		'# Carnet',
		'',
		'Intro technique.',
		'',
		'## En clair',
		'',
		'### Ce que ça fait',
		'',
		'Le parent suit son enfant.',
		'',
		'## Tables',
		'',
		'### Ce que ça fait',
		'',
		'Détail technique.',
		''
	].join('\n');

	it('le texte de « En clair » est rendu à part, sans son titre ; le reste est technique', async () => {
		const doc = await parseMarkdown(DOC, 'systeme/x.md', PUBLIEES);
		expect(doc.enClair).toContain('Le parent suit son enfant.');
		expect(doc.enClair).toContain('<h3 id="ce-que-ça-fait">');
		expect(doc.enClair).not.toContain('En clair');
		expect(doc.enClair).not.toContain('Détail technique');
		expect(doc.html).toContain('Intro technique.');
		expect(doc.html).toContain('Détail technique.');
		expect(doc.html).not.toContain('Le parent suit');
		expect(doc.html).not.toContain('En clair');
	});

	it('sommaire de la partie technique seule ; ancres uniques dans l’ordre du fichier', async () => {
		const doc = await parseMarkdown(DOC, 'systeme/x.md', PUBLIEES);
		expect(doc.html).toContain('<h3 id="ce-que-ça-fait-1">');
		expect(doc.toc).toEqual([
			{ id: 'tables', text: 'Tables', level: 2 },
			{ id: 'ce-que-ça-fait-1', text: 'Ce que ça fait', level: 3 }
		]);
	});

	it('la section va jusqu’au titre de niveau 2 suivant, même placée plus bas', async () => {
		const doc = await parseMarkdown(
			'# T\n\n## Avant\n\nA.\n\n## En clair\n\nB.\n\n#### Sous-détail\n\nC.\n\n## Après\n\nD.\n',
			'systeme/x.md',
			PUBLIEES
		);
		expect(doc.enClair).toContain('B.');
		expect(doc.enClair).toContain('C.');
		expect(doc.html).toContain('A.');
		expect(doc.html).toContain('D.');
		expect(doc.html).not.toContain('B.');
	});

	it('sans section « En clair », ou vide : null, tout est rendu comme avant', async () => {
		const sans = await parseMarkdown('# T\n\n## Clair\n\nTexte.\n', 'systeme/x.md', PUBLIEES);
		expect(sans.enClair).toBeNull();
		expect(sans.html).toContain('Texte.');
		const vide = await parseMarkdown(
			'# T\n\n## En clair\n\n## Suite\n\nX.\n',
			'systeme/x.md',
			PUBLIEES
		);
		expect(vide.enClair).toBeNull();
		expect(vide.toc).toEqual([{ id: 'suite', text: 'Suite', level: 2 }]);
	});

	it('les liens de « En clair » sont résolus comme les autres', async () => {
		const doc = await parseMarkdown(
			'# T\n\n## En clair\n\nVoir [a](a.md).\n',
			'systeme/x.md',
			PUBLIEES
		);
		expect(doc.enClair).toContain(`href="${DOCS}/systeme/a"`);
	});
});

describe('parseMarkdown : images', () => {
	const IMAGES: ReadonlyMap<string, string> = new Map([
		['systeme/images/carnet.webp', '/_app/immutable/assets/carnet.abc.webp']
	]);

	it('une image embarquée : son adresse du build, chargement différé', async () => {
		const doc = await parseMarkdown(
			'# T\n\n![La page du parent](images/carnet.webp)\n',
			'systeme/x.md',
			PUBLIEES,
			IMAGES
		);
		expect(doc.html).toContain('src="/_app/immutable/assets/carnet.abc.webp"');
		expect(doc.html).toContain('alt="La page du parent"');
		expect(doc.html).toContain('loading="lazy"');
	});

	it('une image embarquée est dans un bouton « Agrandir » (la page l’ouvre en grand)', async () => {
		const doc = await parseMarkdown(
			'# T\n\n![La page du parent](images/carnet.webp)\n',
			'systeme/x.md',
			PUBLIEES,
			IMAGES
		);
		expect(doc.html).toMatch(
			/<button type="button" class="doc-image-zoom" aria-label="Agrandir l’image : La page du parent"><img [^>]*><\/button>/
		);
	});

	it('une image non embarquée (externe, svg, inconnue) : un lien vers GitHub ou l’adresse, jamais <img>', async () => {
		const doc = await parseMarkdown(
			'# T\n\n![schéma](images/schema.svg) ![loin](https://exemple.test/a.png)\n',
			'systeme/x.md',
			PUBLIEES,
			IMAGES
		);
		expect(doc.html).not.toContain('<img');
		expect(doc.html).toContain(`<a href="${REPO}/docs/systeme/images/schema.svg">schéma</a>`);
		expect(doc.html).toContain('<a href="https://exemple.test/a.png">loin</a>');
	});

	it('lien de repli : adresse encodée', async () => {
		const doc = await parseMarkdown('# T\n\n![s](<images/a b.svg>)\n', 'systeme/x.md', PUBLIEES);
		expect(doc.html).toContain(`<a href="${REPO}/docs/systeme/images/a%20b.svg">s</a>`);
	});

	it('le texte d’une image est échappé', async () => {
		const doc = await parseMarkdown(
			'# T\n\n![a "b" <c>](images/carnet.webp)\n',
			'systeme/x.md',
			PUBLIEES,
			IMAGES
		);
		expect(doc.html).toContain('alt="a &quot;b&quot; &lt;c&gt;"');
	});
});
