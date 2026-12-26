/**
 * Bloc ```associer, outil 27 — tout bloc d'affichage dans un élément
 * ===================================================================
 *
 * Chantier `docs/wip/outil-associer-blocs-progress.md` (phase 0 validée le 2026-11-30) :
 * les blocs qui montrent une image (figure, variation, droite graduée, diagrammes, solide,
 * horloge…) vont dans un élément comme ```courbe ; pas les blocs de programme ou de jeu ;
 * aucun bloc ne demande rien à l'élève ; à gauche seulement ; au PDF, 4,5 cm au plus
 * (7 cm pour les blocs larges).
 */
import { describe, it, expect } from 'vitest';
import { parseAssocierBody } from '#lib/ubumark/parser/associer-parser.ts';
import { parseMarkdown } from '#lib/ubumark/index.ts';
import { generateTypst } from '#lib/ubumark/generators/typst-generator.ts';
import { ASSOCIER_ITEM_BLOCKS, associerItemIsWide } from '#lib/ubumark/utils/associer.ts';
import type { AssocierNode } from '#lib/ubumark/types/associer.ts';

/** Un élément fait d'un bloc (corps en retrait), puis son lien */
const item = (language: string, body: string[], label: string) => [
	`- \`\`\`${language}`,
	...body.map((line) => (line === '' ? '' : `  ${line}`)),
	'  ```',
	`  -> ${label}`
];

const FIGURE = [
	'fenetre: -1 ; 8 ; -1 ; 6',
	'---',
	'A = point(0, 0)',
	'B = point(5, 0)',
	'C = point(0, 4)',
	'p = polygone(A, B, C)'
];
const FIGURE_BIS = FIGURE.map((line) => line.replace('point(0, 4)', 'point(2, 4)'));
const VARIATION = [
	'variable: x',
	'domain: -inf, 2, +inf',
	'',
	'sign: 2x-4',
	'  -inf,2: -',
	'  2: z',
	'  2,+inf: +'
];
const HORLOGE = ['heure: 9 h 30'];
const LINE = ['start: 0', 'end: 10', 'step: 1'];
const BARRES = ['Football = 12', 'Danse = 7', 'Basket = 9'];

const errorsOf = (...body: string[]) => parseAssocierBody(body).errors.join(' | ');
const block = (...body: string[]) => ['````associer', ...body, '````'].join('\n');

describe('blocs d’affichage dans un élément : lecture', () => {
	it('nominal : trois figures et leurs noms, un intrus', () => {
		const spec = parseAssocierBody([
			...item('figure', FIGURE, 'triangle rectangle'),
			...item('figure', FIGURE_BIS, 'triangle'),
			'- -> carré'
		]);
		expect(spec.errors).toEqual([]);
		expect(spec.items[0]).toBe(['```figure', ...FIGURE, '```'].join('\n'));
		expect(spec.answers).toEqual([0, 1]);
	});

	it('les sortes se mêlent : figure, tableau de signes, courbe et texte', () => {
		const spec = parseAssocierBody([
			...item('figure', FIGURE, 'a'),
			...item('variation', VARIATION, 'b'),
			...item('courbe', ['f(x) = x'], 'c'),
			'- $x^2$ -> d'
		]);
		expect(spec.errors).toEqual([]);
		expect(spec.items).toHaveLength(4);
	});

	it.each([
		'figure',
		'courbe',
		'variation',
		'line',
		'barres',
		'circulaire',
		'histogramme',
		'nuage',
		'boite-a-moustaches',
		'solide',
		'cubes',
		'patron',
		'horloge',
		'trig',
		'probtree',
		'partage',
		'collection',
		'monnaie',
		'schema-barres'
	])('```%s admis dans un élément', (language) => {
		expect(ASSOCIER_ITEM_BLOCKS).toContain(language);
		expect(errorsOf(...item(language, ['x'], 'a'), '- b -> b', '- -> c')).not.toMatch(
			/seul un bloc d’affichage/
		);
	});

	it.each([
		'python-a-ecrire',
		'scratch',
		'tableur',
		'robot',
		'tortue',
		'calcul',
		'labyrinthe',
		'yohaku',
		'echiquier',
		'engrenages',
		'tri',
		'operation',
		'qr',
		'simulation',
		'figure-a-completer',
		'choix',
		'ranger'
	])('```%s refusé : seul un bloc d’affichage', (language) => {
		expect(errorsOf(...item(language, ['x'], 'a'), '- b -> b', '- -> c')).toMatch(
			new RegExp(
				`seul un bloc d’affichage .* peut aller dans un élément \\(pas \`\`\`${language}\\)`
			)
		);
	});

	it('texte sur plusieurs lignes sans bloc : le message parle des blocs d’affichage', () => {
		expect(errorsOf('- a', '  b', '  -> 1', '- c -> 2', '- -> 3')).toMatch(
			/seul un bloc d’affichage peut suivre un élément/
		);
	});
});

describe('blocs d’affichage dans un élément : rien à demander à l’élève', () => {
	const asks = 'un bloc dans un élément ne doit rien demander à l’élève (pas de case dedans)';

	it.each([
		['droite graduée à placer', 'line', [...LINE, 'placer: A=3']],
		['horloge à régler', 'horloge', ['heure: 9 h 30', 'placer: oui']],
		['barres à construire', 'barres', [...BARRES, 'placer: oui']],
		[
			'tableau de signes à compléter',
			'variation',
			[
				'variable: x',
				'domain: -inf, 2, +inf',
				'',
				'sign: 2x-4',
				'  -inf,2: ?',
				'  2: z',
				'  2,+inf: +'
			]
		]
	])('%s : refusé', (_name, language, body) => {
		expect(errorsOf(...item(language, body, 'a'), '- b -> b', '- -> c')).toContain(asks);
	});

	it('courbe à geste : son message (inchangé)', () => {
		expect(
			errorsOf('- ```courbe', '  placer: A=(1;2)', '  ```', '  -> a', '- b -> b', '- -> c')
		).toMatch(/pas de placer: ni de tracer:/);
	});

	it('bloc d’affichage sans geste : aucune erreur', () => {
		expect(errorsOf(...item('horloge', HORLOGE, 'a'), '- b -> b', '- -> c')).toBe('');
		expect(errorsOf(...item('line', LINE, 'a'), '- b -> b', '- -> c')).toBe('');
	});
});

describe('blocs larges', () => {
	it('tableau de variation, droite graduée, arbre, schéma en barres : larges', () => {
		for (const language of ['variation', 'line', 'probtree', 'schema-barres']) {
			expect(associerItemIsWide(`\`\`\`${language}\nx\n\`\`\``)).toBe(true);
		}
	});

	it('figure, courbe, horloge, texte : pas larges', () => {
		for (const language of ['figure', 'courbe', 'horloge']) {
			expect(associerItemIsWide(`\`\`\`${language}\nx\n\`\`\``)).toBe(false);
		}
		expect(associerItemIsWide('$x^2$')).toBe(false);
	});
});

describe('blocs d’affichage dans un élément : PDF', () => {
	it('la figure dessinée, numérotée, ramenée à 4,5 cm au plus', () => {
		const md = block(...item('figure', FIGURE, 'a'), ...item('horloge', HORLOGE, 'b'), '- -> c');
		const node = parseMarkdown(md).children.find((n) => n.type === 'associer') as AssocierNode;
		expect(node.errors).toEqual([]);
		const typst = generateTypst(parseMarkdown(md));
		expect(typst).toContain('*1.*');
		expect(typst).toContain('*2.*');
		expect(typst).not.toContain('```figure');
		expect(typst).not.toContain('```horloge');
		expect(typst.split('4.5cm').length - 1).toBeGreaterThanOrEqual(2);
	});

	it('un tableau de signes ramené à 7 cm au plus', () => {
		const md = block(...item('variation', VARIATION, 'a'), '- b -> b', '- -> c');
		const typst = generateTypst(parseMarkdown(md));
		expect(typst).not.toContain('```variation');
		expect(typst).toContain('7cm');
		// Le tableau prend la largeur qu'on lui donne (mesuré nul) : une boîte de 7 cm
		expect(typst).toContain('box(width: 7cm, body)');
	});
});
