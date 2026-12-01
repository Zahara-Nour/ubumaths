/**
 * Série d'automatismes : figures à compléter et de travail (outil 112, PR 2)
 * =========================================================================
 *
 * Phase 0 validée par David le 2026-12-01 (`docs/wip/outil-serie-gestes-ecole-progress.md`) :
 * - figure à compléter : la figure de départ à l'énoncé, imprimée en vraie grandeur
 *   (1 unité = 1 cm, décision A) ; au corrigé, la construction attendue en vert,
 *   « une construction possible » (décision B) ;
 * - figure de travail : imprimée seule, à l'énoncé comme au corrigé (rien n'y est noté).
 * Refusé, message à l'appui : région à colorier, codes à poser (corrigé non dessiné). Une
 * figure en retrait ou citée, le générateur la refuse déjà.
 */
import { describe, it, expect } from 'vitest';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import { buildSerie } from '../serie-automatismes';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import { generateTypst } from '#lib/ubumark/generators/typst-generator.ts';
import { parseMarkdown } from '#lib/ubumark/index.ts';
import '#lib/ubumark/generators/figure-typst-setup.ts';

function modele(id: string, statement: string, blanks?: { expectedAnswer: string }[]) {
	return {
		id,
		title: 't',
		grades: ['6e'],
		level: 1,
		status: 'draft',
		variations: [{ statement, variables: [{ name: 'a', expression: '3' }], blanks }]
	} as unknown as QuestionTemplate;
}

const bloc = (type: string, ...lignes: string[]) => ['```' + type, ...lignes, '```'].join('\n');

const CERCLE = bloc(
	'figure-a-completer',
	'fenetre: 0 ; 12 ; 0 ; 10',
	'verifier: cercle c = cercle(O, passant=A)',
	'---',
	'O = point(5, 5)',
	'A = point(8, 5)'
);
const SEGMENT = bloc(
	'figure-a-completer',
	'fenetre: 0 ; 14 ; 0 ; 8',
	'verifier: segment AB = 7 cm sur [Ax)',
	'---',
	'A = point(1, 3)',
	'X = point(13, 3, visible=faux)',
	'x = demidroite(A, X)'
);
const TRAVAIL = bloc(
	'figure-de-travail',
	'fenetre: 0 ; 10 ; 0 ; 6',
	'outils: droite',
	'---',
	'A = point(1, 1)',
	'B = point(5, 3)',
	'C = point(9, 5)'
);

const modeles = new Map(
	[
		modele('cercle', `Trace le cercle de centre $O$ qui passe par $A$.\n\n${CERCLE}`),
		modele('segment', `Trace le segment $[AB]$ de 7 cm.\n\n${SEGMENT}`),
		modele(
			'travail',
			`Les points sont-ils alignés ?\n\n${TRAVAIL}\n\n${bloc('choix', 'melanger: non', '- Oui', '- Non')}`,
			// Comme le modèle publié : la figure de travail (jamais notée), puis le choix « Non »
			[{ expectedAnswer: '' }, { expectedAnswer: '1' }]
		),
		modele(
			'colorier',
			`Colorie.\n\n${bloc(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 10',
				'verifier: colorier disque(O, rayon=3 cm)',
				'---',
				'O = point(5, 5)',
				'c = cercle(O, 3)'
			)}`
		)
	].map((t) => [t.id, t])
);

const serieDe = (id: string) => buildSerie(modeles, [{ templateId: id, seed: 1 }]);

describe('buildSerie — figure à compléter', () => {
	it('énoncé : la figure de départ, sans case ni corrigé ; corrigé : `solution: oui` avant `---`', () => {
		const serie = serieDe('cercle');
		expect(serie.statement).toContain('```figure-a-completer');
		expect(serie.statement).not.toMatch(/case:|solution:/);
		const corrige = serie.solution.split('\n').map((l) => l.trim());
		const solution = corrige.indexOf('solution: oui');
		expect(solution).toBeGreaterThan(-1);
		// Dans l'en-tête : avant le script de la figure
		expect(solution).toBeLessThan(corrige.indexOf('---'));
		expect(serie.solution).not.toMatch(/case:/);
		// Vraie grandeur (décision A), à l'énoncé comme au corrigé
		expect(serie.statement).toContain('vraie-grandeur: oui');
		expect(serie.solution).toContain('vraie-grandeur: oui');
	});

	it('PDF : figure dessinée (jamais du code), en vraie grandeur ; le corrigé seul en vert', () => {
		const serie = serieDe('cercle');
		const enonce = generateTypst(parseMarkdown(serie.statement));
		const corrige = generateTypst(parseMarkdown(serie.solution));
		for (const typst of [enonce, corrige]) {
			expect(typst).toContain('cetz.canvas');
			expect(typst).not.toContain('verifier:');
			// 1 unité = 1 cm si la place le permet (`atRealScale`)
			expect(typst).toContain('figure-cm');
		}
		const vert = 'rgb("#018639")';
		expect(enonce).not.toContain(vert);
		// Le cercle attendu (centre O, rayon OA = 3) et son centre, en vert
		expect(corrige).toContain(`circle((5, 5), radius: 3, stroke: 1pt + ${vert}`);
	});

	it('segment le long d’une demi-droite : au corrigé, son bout B nommé et sa longueur', () => {
		const corrige = generateTypst(parseMarkdown(serieDe('segment').solution));
		expect(corrige).toContain('line((1, 3), (8, 3), stroke: 1pt + rgb("#018639"))');
		expect(corrige).toContain('"B"');
		expect(corrige).toContain('"7 cm"');
	});

	it('refus : région à colorier (corrigé non dessiné, message à l’appui)', () => {
		expect(() => serieDe('colorier')).toThrow(/région à colorier/);
	});
});

describe('buildSerie — figure de travail', () => {
	it('imprimée seule, sans case, à l’énoncé comme au corrigé ; la case choix compte à part', () => {
		const serie = serieDe('travail');
		for (const texte of [serie.statement, serie.solution]) {
			expect(texte).toContain('```figure-de-travail');
			expect(texte).not.toMatch(/case:|solution:/);
		}
		expect(serie.solution).toMatch(/Réponse : \*\*b\)\*\* Non/);
		expect(generateTypst(parseMarkdown(serie.statement))).toContain('cetz.canvas');
	});
});

describe('modèle : `solution:` et `vraie-grandeur:` réservées à la série', () => {
	it.each(['solution: oui', 'vraie-grandeur: oui'])(
		'« %s » écrite dans un modèle : refusée',
		(ligne) => {
			const source = CERCLE.replace('---', `${ligne}\n---`);
			const genere = generateInstance(modele('ecrit', `Trace le cercle.\n\n${source}`), 1);
			expect(genere.success).toBe(false);
			expect(JSON.stringify(genere)).toMatch(/posées par une série d’automatismes/);
		}
	);
});
