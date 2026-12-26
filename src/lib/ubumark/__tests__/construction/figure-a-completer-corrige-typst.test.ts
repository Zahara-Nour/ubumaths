/**
 * Corrigé PDF d'une figure à compléter (`solution: oui`, outil 112, PR 2)
 * ======================================================================
 *
 * Décision B de David (2026-12-01) : « une construction possible » — la réponse en vert
 * plein, les traits de construction en tirets fins, les codages en vert ; ce que l'écran
 * dessine en correction (mêmes fonctions `solution*`). Sans `solution: oui`, rien de vert.
 * Décision A : `vraie-grandeur: oui`, 1 unité = 1 cm si la figure tient.
 */
import { describe, it, expect } from 'vitest';
import { parseFigure } from '../../parser/figure-parser';
import { generateFigureTypst } from '../../generators/figure-typst';

const VERT = 'rgb("#018639")';
const REPONSE = `stroke: 1pt + ${VERT}`;
const TRAIT_FIN = `stroke: (paint: ${VERT}, thickness: 0.4pt, dash: "dashed")`;

function figure(entete: string[], script: string[], reglages = ['solution: oui']) {
	const lines = ['```figure-a-completer', ...entete, ...reglages, '---', ...script, '```'];
	const node = parseFigure(lines, 0, lines.length - 1);
	expect(node.errors).toEqual([]);
	return node;
}

const typstDe = (...args: Parameters<typeof figure>) => generateFigureTypst(figure(...args));

describe('figure à compléter, corrigé au PDF', () => {
	it('droite par deux points : la droite, découpée à la fenêtre, en vert plein', () => {
		const typst = typstDe(
			['fenetre: 0 ; 10 ; 0 ; 6', 'verifier: droite_par A ; B'],
			['A = point(1, 2)', 'B = point(7, 2)', 'C = point(4, 5)']
		);
		expect(typst).toContain(`line((0, 2), (10, 2), ${REPONSE})`);
	});

	it('sans `solution: oui` : la figure de départ seule, rien de vert', () => {
		const typst = typstDe(
			['fenetre: 0 ; 10 ; 0 ; 6', 'verifier: droite_par A ; B'],
			['A = point(1, 2)', 'B = point(7, 2)'],
			[]
		);
		expect(typst).not.toContain(VERT);
	});

	it('médiatrice : la droite, l’angle droit et les moitiés codés', () => {
		const typst = typstDe(
			['fenetre: 0 ; 10 ; 0 ; 8', 'verifier: droite m = mediatrice(A, B)'],
			['A = point(3, 4)', 'B = point(7, 4)', 'segment(A, B)']
		);
		// La médiatrice x = 5, d'un bord à l'autre
		expect(typst).toMatch(/line\(\((5, 0|5, 8)\), \((5, 8|5, 0)\), stroke: 1pt \+ rgb/);
		// Angle droit au milieu (petit carré en ligne brisée) et une marque par moitié
		expect(typst.match(/stroke: 0\.6pt \+ rgb\("#018639"\)/g)?.length).toBeGreaterThanOrEqual(3);
	});

	it('cercle circonscrit : le cercle, son centre, deux médiatrices en traits fins', () => {
		const typst = typstDe(
			['fenetre: 0 ; 12 ; 0 ; 9', 'verifier: cercle c = cercle_circonscrit(A, B, C)'],
			['A = point(2, 2)', 'B = point(8, 2)', 'C = point(5, 6)', 'polygone(A, B, C)']
		);
		expect(typst).toMatch(/circle\(\(5, [\d.]+\), radius: [\d.]+, stroke: 1pt \+ rgb\("#018639"\)/);
		expect(typst.split(TRAIT_FIN).length - 1).toBe(2);
	});

	it('triangle de côtés donnés (compas) : arcs de report en traits fins, côtés codés', () => {
		const typst = typstDe(
			['fenetre: 0 ; 15 ; 0 ; 9', 'verifier: triangle ABC : AC = u ; BC = v'],
			[
				'A = point(3, 2)',
				'B = point(9, 2)',
				'segment(A, B)',
				'R = point(1, 7)',
				'S = point(5, 7)',
				'u = segment(R, S)',
				'T = point(8, 7)',
				'W = point(13, 7)',
				'v = segment(T, W)'
			]
		);
		// Deux cercles de report (rayons 4 et 5) centrés en A et B
		expect(typst).toContain(`circle((3, 2), radius: 4, ${TRAIT_FIN}`);
		expect(typst).toContain(`circle((9, 2), radius: 5, ${TRAIT_FIN}`);
	});

	it('programme de construction : chaque étape corrigée, le point O nommé', () => {
		const typst = typstDe(
			[
				'fenetre: 0 ; 10 ; 0 ; 10',
				'outils: droite, compas, point',
				'verifier: droite m = mediatrice(A, B)',
				"verifier: droite m' = mediatrice(A, C)",
				"verifier: point O = intersection(m, m')"
			],
			['A = point(3, 3)', 'B = point(7, 3)', 'C = point(4, 7)', 'polygone(A, B, C)']
		);
		expect(typst).toMatch(/line\(\((5, 0|5, 10)\), \((5, 10|5, 0)\), stroke: 1pt \+ rgb/);
		expect(typst).toContain('"O"');
	});

	it('`vraie-grandeur: oui` : 1 unité = 1 cm si la figure tient (sinon réduite)', () => {
		const entete = ['fenetre: 0 ; 10 ; 0 ; 6', 'verifier: droite_par A ; B'];
		const script = ['A = point(1, 2)', 'B = point(7, 2)'];
		expect(typstDe(entete, script, ['vraie-grandeur: oui'])).toContain('figure-cm');
		expect(typstDe(entete, script, [])).not.toContain('figure-cm');
	});
});

describe('épure (`gestes:`), corrigé au PDF', () => {
	const traitsFins = (typst: string, forme: string) =>
		typst.split('\n').filter((l) => l.trim().startsWith(forme) && l.includes(TRAIT_FIN)).length;

	it('perpendiculaire : les traits de l’auteur, pas ceux de l’équerre', () => {
		const typst = typstDe(
			[
				'fenetre: 0 ; 10 ; 0 ; 8',
				'verifier: droite p = perpendiculaire(A, d)',
				'gestes: 3',
				'tracer: c = cercle(K, passant=A)',
				'tracer: k = cercle(L, passant=A)',
				'tracer: P = intersection(c, k, 1)',
				'tracer: Q = intersection(c, k, 2)',
				'tracer: p = droite(P, Q)'
			],
			['K = point(1, 4)', 'L = point(8, 4)', 'd = droite(K, L)', 'A = point(3, 6)']
		);
		expect(traitsFins(typst, 'circle(')).toBe(2);
		expect(traitsFins(typst, 'line(')).toBe(1);
		expect(typst.split(REPONSE).length - 1).toBe(1);
	});

	it('`nommer:` : le point du corrigé, nommé ; sans solution: oui, rien', () => {
		const entete = [
			'fenetre: 0 ; 10 ; 0 ; 8',
			'outils: droite, compas, report',
			'verifier: droite q = parallele(A, d)',
			'gestes: 3',
			'nommer: P',
			'tracer: c = cercle(A, rayon=distance(K, L))',
			'tracer: k = cercle(L, rayon=distance(K, A))',
			'tracer: P = intersection(c, k, 1)',
			'tracer: q = droite(A, P)'
		];
		const script = ['K = point(2, 2)', 'L = point(6, 3)', 'd = droite(K, L)', 'A = point(3, 5)'];
		const typst = typstDe(entete, script);
		expect(typst).toContain('"P"');
		expect(typst).toMatch(
			/circle\(\(7, 6\), radius: [\d.]+, fill: rgb\("#018639"\), stroke: none\)/
		);
		expect(typstDe(entete, script, [])).not.toContain('"P"');
	});

	it('triangle : un seul triangle, même si l’auteur a pris le C du dessous', () => {
		const typst = typstDe(
			[
				'fenetre: 0 ; 10 ; 0 ; 8',
				'verifier: triangle ABC : AC = AB ; BC = AB',
				'gestes: 4',
				'tracer: c = cercle(A, passant=B)',
				'tracer: k = cercle(B, passant=A)',
				'tracer: C = intersection(c, k, 2)',
				'tracer: a = segment(A, C)',
				'tracer: b = segment(B, C)'
			],
			['A = point(3, 4)', 'B = point(6, 4)', 'segment(A, B)']
		);
		expect(traitsFins(typst, 'circle(')).toBe(2);
		expect(traitsFins(typst, 'line(')).toBe(0);
		expect(typst.split(REPONSE).length - 1).toBe(2);
	});
});

describe('figure à compléter, réglages de la série', () => {
	const erreurs = (reglages: string[], type = 'figure-a-completer') => {
		const lines = [
			'```' + type,
			'fenetre: 0 ; 10 ; 0 ; 6',
			...(type === 'figure-a-completer' ? ['verifier: droite_par A ; B'] : []),
			...reglages,
			'---',
			'A = point(1, 2)',
			'B = point(7, 2)',
			'```'
		];
		return parseFigure(lines, 0, lines.length - 1).errors.map((e) => e.message);
	};

	it('`solution: oui`, `vraie-grandeur: oui` : lus sans erreur', () => {
		expect(erreurs(['solution: oui', 'vraie-grandeur: oui'])).toEqual([]);
	});

	it('une autre valeur, avec `case:`, ou un corrigé de figure de travail : refusés', () => {
		expect(erreurs(['solution: non']).join()).toMatch(/seulement « oui »/);
		expect(erreurs(['vraie-grandeur: 2']).join()).toMatch(/seulement « oui »/);
		expect(erreurs(['solution: oui', 'case: 0']).join()).toMatch(/ne se combine pas avec case:/);
		expect(erreurs(['solution: oui'], 'figure-de-travail').join()).toMatch(/pas de corrigé/);
	});
});
