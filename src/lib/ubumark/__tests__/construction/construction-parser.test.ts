/**
 * Bloc ```figure-a-completer — lecture (phase 0 de CP-059 validée le 2026-10-25,
 * `docs/archive/wip/geometrie-validation-progress.md` § 3 et § 4)
 *
 * Le bloc est une figure de départ (même en-tête, même langage que ```figure)
 * plus ses lignes à lui : `outils:`, `verifier:` et `case:` (posée par le
 * générateur de questions). Il rend un nœud `figure` qui porte `construction` :
 * partout où une figure s'affiche (écran, PDF, listes), il s'affiche.
 */
import { describe, it, expect } from 'vitest';
import { parseMarkdown } from '../../parser';
import type { FigureNode } from '../../types/figure';

const block = (...body: string[]) => ['```figure-a-completer', ...body, '```'].join('\n');

const CP059 = block(
	'fenetre: 0 ; 10 ; 0 ; 6',
	'outils: droite',
	'verifier: droite_par A ; B',
	'---',
	'A = point(1, 2)',
	'B = point(7, 2)',
	'C = point(4, 5)'
);

function firstNode(markdown: string): FigureNode {
	const node = parseMarkdown(markdown).children[0];
	if (node?.type !== 'figure') throw new Error(`nœud figure attendu, reçu ${node?.type}`);
	return node;
}

describe('construction — lecture du bloc', () => {
	it('rend une figure qui porte ses outils et ses vérifications', () => {
		const node = firstNode(CP059);
		expect(node.errors).toEqual([]);
		expect(node.header.window).toEqual({ xMin: 0, xMax: 10, yMin: 0, yMax: 6 });
		expect(node.script).toBe('A = point(1, 2)\nB = point(7, 2)\nC = point(4, 5)');
		expect(node.construction).toEqual({
			tools: ['droite'],
			checks: [{ kind: 'droite_par', points: ['A', 'B'], line: 3 }]
		});
	});

	it('garde le texte du bloc tel qu’écrit (éditeur riche, aller-retour)', () => {
		expect(firstNode(CP059).source).toContain('verifier: droite_par A ; B');
	});

	it('`outils:` absent : la droite, seul outil', () => {
		const node = firstNode(
			block('fenetre: 0 ; 10 ; 0 ; 6', 'verifier: droite_par A ; B', '---', 'A = point(1, 2)')
		);
		expect(node.errors).toEqual([]);
		expect(node.construction?.tools).toEqual(['droite']);
	});

	it('`vérifier:` accentué accepté', () => {
		const node = firstNode(
			block('fenetre: 0 ; 10 ; 0 ; 6', 'vérifier: droite_par A ; B', '---', 'A = point(1, 2)')
		);
		expect(node.errors).toEqual([]);
		expect(node.construction?.checks).toHaveLength(1);
	});

	it('plusieurs vérifications, une par ligne', () => {
		const node = firstNode(
			block(
				'fenetre: 0 ; 10 ; 0 ; 6',
				'verifier: droite_par A ; B',
				'verifier: droite_par C ; D',
				'---',
				'A = point(1, 2)'
			)
		);
		expect(
			node.construction?.checks.map((c) =>
				c.kind === 'point' ||
				c.kind === 'droite' ||
				c.kind === 'cercle' ||
				c.kind === 'segment' ||
				c.kind === 'segment_somme' ||
				c.kind === 'colorier' ||
				c.kind === 'codes' ||
				c.kind === 'point_sur'
					? null
					: c.points
			)
		).toEqual([
			['A', 'B'],
			['C', 'D']
		]);
	});

	it('`case: N` (posée par le générateur) : numéro de la case', () => {
		const node = firstNode(
			block(
				'case: 2',
				'fenetre: 0 ; 10 ; 0 ; 6',
				'verifier: droite_par A ; B',
				'---',
				'A = point(1, 2)'
			)
		);
		expect(node.errors).toEqual([]);
		expect(node.construction?.caseIndex).toBe(2);
	});
});

describe('construction — erreurs situées', () => {
	const messages = (markdown: string) => firstNode(markdown).errors.map((e) => e.message);

	it('vérification manquante', () => {
		expect(messages(block('fenetre: 0 ; 10 ; 0 ; 6', '---', 'A = point(1, 2)'))).toContain(
			'Vérification manquante : ajouter « verifier: droite_par A ; B »'
		);
	});

	it('outil inconnu', () => {
		expect(
			messages(
				block('fenetre: 0 ; 10 ; 0 ; 6', 'outils: crayon', 'verifier: droite_par A ; B', '---')
			)
		).toContain(
			'Ligne 2 : outil « crayon » inconnu (droite, segment, point, equerre, compas, report, rapporteur, regle, colorier, noms, codes, demidroite)'
		);
	});

	it('vérification inconnue', () => {
		expect(
			messages(block('fenetre: 0 ; 10 ; 0 ; 6', 'verifier: cercle_par A ; B', '---'))
		).toContain(
			'Ligne 2 : vérification « cercle_par » inconnue (droite_par, carre, rectangle, symetrique, point, droite, cercle, triangle, angle, mesure, segment, arc, colorier, codes, pave, losange, translation, regulier, demidroite)'
		);
	});

	it('droite_par attend deux points', () => {
		expect(messages(block('fenetre: 0 ; 10 ; 0 ; 6', 'verifier: droite_par A', '---'))).toContain(
			'Ligne 2 : droite_par attend deux points : « droite_par A ; B »'
		);
	});

	it('droite_par : deux points distincts', () => {
		expect(
			messages(block('fenetre: 0 ; 10 ; 0 ; 6', 'verifier: droite_par A ; A', '---'))
		).toContain('Ligne 2 : droite_par attend deux points différents');
	});

	it('`case:` qui n’est pas un numéro', () => {
		expect(
			messages(block('case: x', 'fenetre: 0 ; 10 ; 0 ; 6', 'verifier: droite_par A ; B', '---'))
		).toContain('Ligne 1 : case: attend un numéro de case (0, 1, 2…)');
	});

	it('les erreurs de la figure restent celles de ```figure (fenêtre manquante)', () => {
		expect(messages(block('verifier: droite_par A ; B', '---', 'A = point(1, 2)'))).toContain(
			'Fenêtre manquante : ajouter « fenetre: xmin ; xmax ; ymin ; ymax »'
		);
	});
});

describe('carré et rectangle sur quadrillage (CP-060, § 7 et § 9)', () => {
	const messages = (markdown: string) => firstNode(markdown).errors.map((e) => e.message);

	it('`carre A ; B` avec l’outil segment', () => {
		const node = firstNode(
			block(
				'fenetre: 0 ; 10 ; 0 ; 7',
				'grille: 1',
				'outils: segment',
				'verifier: carre A ; B',
				'---',
				'A = point(2, 3, visible=faux)',
				'B = point(5, 3, visible=faux)',
				's = segment(A, B)'
			)
		);
		expect(node.errors).toEqual([]);
		expect(node.header.grid).toEqual({ x: 1, y: 1 });
		expect(node.construction).toEqual({
			tools: ['segment'],
			checks: [{ kind: 'carre', points: ['A', 'B'], line: 4 }]
		});
	});

	it('`rectangle A ; B ; C`', () => {
		const node = firstNode(
			block('fenetre: 0 ; 10 ; 0 ; 7', 'outils: segment', 'verifier: rectangle A ; B ; C', '---')
		);
		expect(node.construction?.checks).toEqual([
			{ kind: 'rectangle', points: ['A', 'B', 'C'], line: 3 }
		]);
	});

	it('`outils:` absent : l’outil de la vérification (segment pour un carré)', () => {
		const node = firstNode(block('fenetre: 0 ; 10 ; 0 ; 7', 'verifier: carre A ; B', '---'));
		expect(node.errors).toEqual([]);
		expect(node.construction?.tools).toEqual(['segment']);
	});

	it('carre attend deux points, rectangle trois, tous différents', () => {
		expect(messages(block('fenetre: 0 ; 10 ; 0 ; 7', 'verifier: carre A', '---'))).toContain(
			'Ligne 2 : carre attend deux points : « carre A ; B » (sur papier uni : « carre A ; B ; C ; D »)'
		);
		expect(
			messages(block('fenetre: 0 ; 10 ; 0 ; 7', 'verifier: rectangle A ; B', '---'))
		).toContain(
			'Ligne 2 : rectangle attend trois points : « rectangle A ; B ; C » (sur papier uni : « rectangle A ; B ; C ; D : BC = 3 cm »)'
		);
		expect(
			messages(block('fenetre: 0 ; 10 ; 0 ; 7', 'verifier: rectangle A ; B ; A', '---'))
		).toContain('Ligne 2 : rectangle attend trois points différents');
	});

	it('un seul outil par bloc (plusieurs : seulement les instruments du point ou du symétrique)', () => {
		expect(
			messages(
				block('fenetre: 0 ; 10 ; 0 ; 7', 'outils: droite, segment', 'verifier: carre A ; B', '---')
			)
		).toContain('Ligne 3 : carre : un seul outil par figure (outils: segment)');
	});

	it('l’outil va avec la vérification', () => {
		expect(
			messages(block('fenetre: 0 ; 10 ; 0 ; 7', 'outils: droite', 'verifier: carre A ; B', '---'))
		).toContain('Ligne 3 : carre se trace avec l’outil segment (outils: segment)');
		expect(
			messages(
				block('fenetre: 0 ; 10 ; 0 ; 7', 'outils: segment', 'verifier: droite_par A ; B', '---')
			)
		).toContain('Ligne 3 : droite_par se trace avec l’outil droite (outils: droite)');
	});

	it('droites et polygones ne se mêlent pas', () => {
		expect(
			messages(
				block(
					'fenetre: 0 ; 10 ; 0 ; 7',
					'verifier: droite_par A ; B',
					'verifier: carre A ; B',
					'---'
				)
			)
		).toContain('Ligne 3 : carre se trace avec l’outil segment (outils: segment)');
	});

	it('un seul carré ou rectangle par figure', () => {
		expect(
			messages(
				block('fenetre: 0 ; 10 ; 0 ; 7', 'verifier: carre A ; B', 'verifier: carre C ; D', '---')
			)
		).toContain('Ligne 3 : un seul carré ou rectangle par figure');
	});
});

describe('symétrique (chantier `controles-figure`, lot 1, 2026-11-02)', () => {
	const messages = (markdown: string) => firstNode(markdown).errors.map((e) => e.message);

	it('`symetrique par d` : tout le tracé sauf l’axe, outil segment', () => {
		const node = firstNode(
			block('fenetre: 0 ; 12 ; 0 ; 8', 'grille: 1', 'verifier: symetrique par d', '---')
		);
		expect(node.errors).toEqual([]);
		expect(node.construction).toEqual({
			tools: ['segment'],
			checks: [{ kind: 'symetrique', by: 'd', line: 3 }]
		});
	});

	it('`symétrique A ; B ; C par O` : accent admis, points listés', () => {
		const node = firstNode(
			block('fenetre: 0 ; 12 ; 0 ; 8', 'verifier: symétrique A ; B ; C par O', '---')
		);
		expect(node.errors).toEqual([]);
		expect(node.construction?.checks).toEqual([
			{ kind: 'symetrique', by: 'O', points: ['A', 'B', 'C'], line: 2 }
		]);
	});

	it('`par` manquant, ou sans nom', () => {
		const expected = 'Ligne 2 : symetrique attend un axe ou un centre : « symetrique par d »';
		expect(messages(block('fenetre: 0 ; 12 ; 0 ; 8', 'verifier: symetrique d', '---'))).toContain(
			expected
		);
		expect(messages(block('fenetre: 0 ; 12 ; 0 ; 8', 'verifier: symetrique par', '---'))).toContain(
			expected
		);
	});

	it('points listés : deux au moins, tous différents', () => {
		expect(
			messages(block('fenetre: 0 ; 12 ; 0 ; 8', 'verifier: symetrique A par d', '---'))
		).toContain('Ligne 2 : symetrique attend deux points au moins : « symetrique A ; B par d »');
		expect(
			messages(block('fenetre: 0 ; 12 ; 0 ; 8', 'verifier: symetrique A ; A par d', '---'))
		).toContain('Ligne 2 : symetrique attend des points différents');
	});

	it('un seul symétrique par figure, jamais mêlé à un carré', () => {
		expect(
			messages(
				block(
					'fenetre: 0 ; 12 ; 0 ; 8',
					'verifier: symetrique par d',
					'verifier: carre A ; B',
					'---'
				)
			)
		).toContain('Ligne 3 : un seul carré, rectangle ou symétrique par figure');
	});
});

describe('```figure inchangé', () => {
	it('une ligne `verifier:` dans un bloc ```figure reste refusée', () => {
		const node = firstNode(
			['```figure', 'fenetre: 0 ; 10 ; 0 ; 6', 'verifier: droite_par A ; B', '---', '```'].join(
				'\n'
			)
		);
		expect(node.construction).toBeUndefined();
		expect(node.errors.map((e) => e.message).join(' ')).toContain('verifier: droite_par A ; B');
	});
});

describe('nom du bloc (décision de David du 2026-10-25)', () => {
	it('```construction n’ouvre pas le bloc (le mot désigne les constructions animées)', () => {
		const node = parseMarkdown(
			[
				'```construction',
				'fenetre: 0 ; 10 ; 0 ; 6',
				'verifier: droite_par A ; B',
				'---',
				'```'
			].join('\n')
		).children[0];
		expect(node?.type).not.toBe('figure');
	});
});

describe('arc de cercle (outil n° 84, chantier `outil-compas-arcs`, 2026-11-29)', () => {
	const messages = (markdown: string) => firstNode(markdown).errors.map((e) => e.message);
	const BODY = ['---', 'O = point(4, 4)', 'A = point(6, 4)', 'B = point(4, 6)', 'C = point(2, 4)'];

	it('`verifier: arc(A, O, B)` : les trois points, l’auteur dans son ordre', () => {
		const node = firstNode(
			block('fenetre: 0 ; 10 ; 0 ; 8', 'grille: 1', 'verifier: arc(A, O, B)', ...BODY)
		);
		expect(node.errors).toEqual([]);
		expect(node.construction).toEqual({
			tools: ['compas'],
			checks: [{ kind: 'arc', points: ['A', 'O', 'B'], line: 3 }]
		});
	});

	it('papier uni : le compas aussi, déduit', () => {
		const node = firstNode(block('fenetre: 0 ; 10 ; 0 ; 8', 'verifier: arc(A, O, B)', ...BODY));
		expect(node.errors).toEqual([]);
		expect(node.construction?.tools).toEqual(['compas']);
	});

	it('`outils: compas` écrit, deux arcs : une forme', () => {
		const node = firstNode(
			block(
				'fenetre: 0 ; 10 ; 0 ; 8',
				'grille: 1',
				'outils: compas',
				'verifier: arc(A, O, B)',
				'verifier: arc( B ,O,C )',
				...BODY
			)
		);
		expect(node.errors).toEqual([]);
		expect(node.construction?.checks).toEqual([
			{ kind: 'arc', points: ['A', 'O', 'B'], line: 4 },
			{ kind: 'arc', points: ['B', 'O', 'C'], line: 5 }
		]);
	});

	it('erreur : pas trois points', () => {
		expect(messages(block('fenetre: 0 ; 10 ; 0 ; 8', 'verifier: arc(A, O)', ...BODY))).toContain(
			'Ligne 2 : arc attend trois points, le centre au milieu : « arc(A, O, B) » (centre O, de A à B dans le sens inverse des aiguilles d’une montre)'
		);
	});

	it('erreur : les deux extrémités sont le même point', () => {
		expect(messages(block('fenetre: 0 ; 10 ; 0 ; 8', 'verifier: arc(A, O, A)', ...BODY))).toContain(
			'Ligne 2 : arc(A, O, A) : les deux extrémités doivent être différentes (le cercle entier : « verifier: cercle c = cercle(O, passant=A) »)'
		);
	});

	it('erreur : le centre est une extrémité', () => {
		expect(messages(block('fenetre: 0 ; 10 ; 0 ; 8', 'verifier: arc(O, O, B)', ...BODY))).toContain(
			'Ligne 2 : arc(O, O, B) : le centre O doit être différent des extrémités'
		);
	});

	it('erreur : deux fois le même arc', () => {
		expect(
			messages(
				block(
					'fenetre: 0 ; 10 ; 0 ; 8',
					'verifier: arc(A, O, B)',
					'verifier: arc(A, O, B)',
					...BODY
				)
			)
		).toContain('Ligne 3 : deux fois le même arc arc(A, O, B)');
	});

	it('erreur : un arc ne se mêle pas à d’autres vérifications', () => {
		expect(
			messages(
				block(
					'fenetre: 0 ; 10 ; 0 ; 8',
					'grille: 1',
					'outils: compas',
					'verifier: arc(A, O, B)',
					'verifier: cercle c = cercle(O, passant=A)',
					...BODY
				)
			)
		).toContain(
			'Ligne 4 : arc(A, O, B) : un arc de cercle ne se mêle pas à d’autres vérifications'
		);
	});

	it('erreur : un outil hors de la palette', () => {
		expect(
			messages(
				block(
					'fenetre: 0 ; 10 ; 0 ; 8',
					'outils: compas, droite',
					'verifier: arc(A, O, B)',
					...BODY
				)
			)
		).toContain('Ligne 3 : arc(A, O, B) : outil droite hors de la palette (compas)');
	});

	it('erreur : sans le compas', () => {
		expect(
			messages(
				block('fenetre: 0 ; 10 ; 0 ; 8', 'outils: segment', 'verifier: arc(A, O, B)', ...BODY)
			)
		).toContain('Ligne 3 : arc se trace avec l’outil compas (outils: compas)');
	});

	it('erreur : pas dans une figure composée', () => {
		expect(
			messages(
				block(
					'fenetre: 0 ; 10 ; 0 ; 8',
					'outils: compas, segment',
					'verifier: arc(A, O, B)',
					'verifier: segment [AB]',
					...BODY
				)
			)
		).toContain(
			'Ligne 3 : arc ne se mêle pas à une figure composée (segment de longueur donnée, carré ou rectangle coté, triangle à construire, segment [AC], droite (AB), droite à construire, demi-droite [CD), cercle, point)'
		);
	});
});

describe('segment bout à bout au compas (outil n° 83, chantier `outil-compas-arcs`, 2026-11-29)', () => {
	const messages = (markdown: string) => firstNode(markdown).errors.map((e) => e.message);
	const BODY = [
		'---',
		'D = point(1, 9)',
		'E = point(4, 9)',
		'F = point(4, 5)',
		'polygone(D, E, F)',
		'A = point(2, 2)',
		'X = point(19, 2, visible=faux)',
		'x = demidroite(A, X)'
	];
	const PERIMETER = 'verifier: segment AB = DE + EF + FD sur [Ax)';

	it('`segment AB = DE + EF + FD sur [Ax)` : les côtés dans l’ordre de l’auteur ; Report · Segment', () => {
		const node = firstNode(block('fenetre: 0 ; 20 ; 0 ; 10', PERIMETER, ...BODY));
		expect(node.errors).toEqual([]);
		expect(node.construction).toEqual({
			tools: ['report', 'segment'],
			checks: [
				{
					kind: 'segment_somme',
					point: 'A',
					end: 'B',
					sides: [
						['D', 'E'],
						['E', 'F'],
						['F', 'D']
					],
					ray: 'x',
					line: 2
				}
			]
		});
	});

	it('`outils: report, segment` écrit, espaces libres autour des +', () => {
		const node = firstNode(
			block(
				'fenetre: 0 ; 20 ; 0 ; 10',
				'outils: report, segment',
				'verifier: segment AB = DE+EF +  FD sur [Ax)',
				...BODY
			)
		);
		expect(node.errors).toEqual([]);
		expect(node.construction?.checks[0]).toMatchObject({ kind: 'segment_somme' });
	});

	it.each([
		['segment AB = DE + EF', 'la somme se reporte sur une demi-droite d’origine A'],
		['segment AB = DE sur [Ax)', 'au moins deux segments'],
		['segment AB = DE + E sur [Ax)', 'chaque segment s’écrit par ses deux bouts'],
		['segment AB = DE + 3 cm sur [Ax)', 'chaque segment s’écrit par ses deux bouts'],
		['segment AB = DD + EF sur [Ax)', 'DD : deux points différents'],
		['segment AB = DE + EB sur [Ax)', 'B est le bout à construire'],
		['segment AB = DE + EF sur [Bx)', 'part de A']
	])('« %s » refusé', (verifier, message) => {
		const errors = messages(block('fenetre: 0 ; 20 ; 0 ; 10', `verifier: ${verifier}`, ...BODY));
		expect(errors.join(' ; ')).toContain(message);
	});

	it('erreur : sur quadrillage (on compterait les carreaux)', () => {
		expect(messages(block('fenetre: 0 ; 20 ; 0 ; 10', 'grille: 1', PERIMETER, ...BODY))).toContain(
			'Ligne 3 : segment AB : les longueurs se reportent au compas sur papier uni (sur quadrillage, on compterait les carreaux) ; retirer « grille: » (ou écrire « grille: non »)'
		);
	});

	it.each(['report, segment, regle', 'report, segment, compas'])(
		'erreur : un outil hors de la palette (outils: %s)',
		(tools) => {
			const errors = messages(
				block('fenetre: 0 ; 20 ; 0 ; 10', `outils: ${tools}`, PERIMETER, ...BODY)
			);
			expect(errors.join(' ; ')).toMatch(
				/Ligne 3 : segment AB : outil \S+ hors de la palette \(report, segment\)/
			);
		}
	);

	it('erreur : sans le Report, ou sans le segment', () => {
		expect(
			messages(block('fenetre: 0 ; 20 ; 0 ; 10', 'outils: segment', PERIMETER, ...BODY))
		).toContain(
			'Ligne 3 : segment AB : les côtés se reportent au Report, puis [AB] se trace au segment (outils: report, segment)'
		);
		expect(
			messages(block('fenetre: 0 ; 20 ; 0 ; 10', 'outils: report', PERIMETER, ...BODY))
		).toContain(
			'Ligne 3 : segment AB : les côtés se reportent au Report, puis [AB] se trace au segment (outils: report, segment)'
		);
	});

	it('erreur : ne se mêle pas à d’autres vérifications', () => {
		expect(
			messages(
				block(
					'fenetre: 0 ; 20 ; 0 ; 10',
					PERIMETER,
					'verifier: segment AC = DE + FD sur [Ax)',
					...BODY
				)
			)
		).toContain(
			'Ligne 2 : segment AB : un segment bout à bout ne se mêle pas à d’autres vérifications'
		);
	});
});
