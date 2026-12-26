/**
 * Case « figure » : compléter un pavé en perspective cavalière sur quadrillage
 * (`verifier: pave A ; B ; C ; D ; E`, outil n° 102, chantier `outil-perspective-tracer`,
 * phase 0 validée par David le 2026-11-30, `docs/wip/outil-perspective-tracer-progress.md`).
 *
 * La face de devant ABCD et la fuyante [AE] sont tracées ; l'élève trace les sept autres
 * arêtes au segment, les cachées en tirets.
 */
import { describe, it, expect } from 'vitest';
import '../positions-setup';
import { constructionExpected, constructionPositions, constructionShapes } from '../positions';
import { ConstructionAuthorError, assertConstructionChecks, judgeConstruction } from '../judge';
import {
	BACK_EDGE_MISSING_FEEDBACK,
	FUYANTE_FEEDBACK,
	HIDDEN_SOLID_FEEDBACK,
	NOT_AN_EDGE_FEEDBACK,
	PAVE_OVERSHOOT_FEEDBACK,
	paveSolution
} from '../pave';
import { parseConstructionAnswer, serializeConstructionAnswer, type DrawnLine } from '../answer';
import { readConstructionHeader } from '#lib/ubumark/parser/construction-parser.ts';
import type { PaveCheck } from '#lib/ubumark/types/construction.ts';

function header(source: string) {
	return readConstructionHeader(source);
}

function checksOf(source: string) {
	const { spec, errors } = header(source);
	expect(errors).toEqual([]);
	return spec.checks;
}

function judge(source: string, lines: DrawnLine[]) {
	return judgeConstruction(
		checksOf(source),
		constructionPositions(source),
		serializeConstructionAnswer(lines),
		constructionShapes(source),
		constructionExpected(source)
	);
}

function assertChecks(source: string) {
	assertConstructionChecks(
		checksOf(source),
		constructionPositions(source),
		constructionShapes(source),
		constructionExpected(source)
	);
}

function figure(
	verifier: string,
	body: string[],
	{ grid = 'grille: 1', tools = '', window = '0 ; 14 ; 0 ; 10' } = {}
): string {
	return [
		`fenetre: ${window}`,
		...(grid ? [grid] : []),
		...(tools ? [`outils: ${tools}`] : []),
		`verifier: ${verifier}`,
		'---',
		...body
	].join('\n');
}

const seg = (x1: number, y1: number, x2: number, y2: number, dashed = false): DrawnLine => ({
	kind: 'segment',
	x1,
	y1,
	x2,
	y2,
	...(dashed && { dashed: true as const })
});

// Fuyante vers le haut à droite : E (derrière A) est caché, [AE] en tirets
const UP_RIGHT_BODY = [
	'A = point(3, 2)',
	'B = point(8, 2)',
	'C = point(8, 6)',
	'D = point(3, 6)',
	'E = point(5, 4)',
	'polygone(A, B, C, D)',
	'segment(A, E, trait="tirets")'
];
const UP_RIGHT = figure('pave A ; B ; C ; D ; E ; F ; G ; H', UP_RIGHT_BODY);
// F (10 ; 4), G (10 ; 8), H (5 ; 8)
const BF = seg(8, 2, 10, 4);
const CG = seg(8, 6, 10, 8);
const DH = seg(3, 6, 5, 8);
const EF = seg(5, 4, 10, 4, true);
const FG = seg(10, 4, 10, 8);
const GH = seg(10, 8, 5, 8);
const HE = seg(5, 8, 5, 4, true);
const UP_RIGHT_ANSWER = [BF, CG, DH, EF, FG, GH, HE];

// Fuyante vers le bas à gauche : G (derrière C) est caché, [AE] en trait plein
const DOWN_LEFT_BODY = [
	'A = point(3, 2)',
	'B = point(8, 2)',
	'C = point(8, 6)',
	'D = point(3, 6)',
	'E = point(1, 0)',
	'polygone(A, B, C, D)',
	'segment(A, E)'
];
const DOWN_LEFT = figure('pave A ; B ; C ; D ; E ; F ; G ; H', DOWN_LEFT_BODY);
// F (6 ; 0), G (6 ; 4), H (1 ; 4)
const DOWN_LEFT_ANSWER = [
	seg(8, 2, 6, 0),
	seg(8, 6, 6, 4, true),
	seg(3, 6, 1, 4),
	seg(1, 0, 6, 0),
	seg(6, 0, 6, 4, true),
	seg(6, 4, 1, 4, true),
	seg(1, 4, 1, 0)
];

describe('réponse de l’élève : segment en tirets', () => {
	it('lit et écrit un segment en tirets', () => {
		expect(parseConstructionAnswer('segment(5;4;10;4;tirets)')).toEqual([
			{ kind: 'segment', x1: 5, y1: 4, x2: 10, y2: 4, dashed: true }
		]);
		expect(serializeConstructionAnswer([EF, FG])).toBe(
			'segment(5;4;10;4;tirets)|segment(10;4;10;8)'
		);
	});

	it('refuse une droite en tirets', () => {
		expect(parseConstructionAnswer('droite(5;4;10;4;tirets)')).toBeNull();
	});
});

describe('lecture de `verifier: pave`', () => {
	it('lit les cinq sommets donnés et les trois du fond', () => {
		const [check] = checksOf(UP_RIGHT) as PaveCheck[];
		expect(check).toMatchObject({
			kind: 'pave',
			points: ['A', 'B', 'C', 'D', 'E'],
			back: ['F', 'G', 'H']
		});
	});

	it('lit les cinq sommets seuls', () => {
		const [check] = checksOf(figure('pave A ; B ; C ; D ; E', UP_RIGHT_BODY)) as PaveCheck[];
		expect(check.points).toEqual(['A', 'B', 'C', 'D', 'E']);
		expect(check.back).toBeUndefined();
	});

	it('refuse un autre nombre de sommets', () => {
		const { errors } = header(figure('pave A ; B ; C ; D', UP_RIGHT_BODY));
		expect(errors.map((e) => e.message).join(' ')).toContain('pave A ; B ; C ; D ; E');
	});

	it('refuse le papier uni', () => {
		const { errors } = header(figure('pave A ; B ; C ; D ; E', UP_RIGHT_BODY, { grid: '' }));
		expect(errors.map((e) => e.message).join(' ')).toContain('quadrillage');
	});

	it('refuse un autre outil que le segment', () => {
		const { errors } = header(
			figure('pave A ; B ; C ; D ; E', UP_RIGHT_BODY, { tools: 'segment, compas' })
		);
		expect(errors.map((e) => e.message).join(' ')).toContain('segment');
	});

	it('refuse une autre vérification dans la même figure', () => {
		const { errors } = header(
			figure('pave A ; B ; C ; D ; E · carre A ; B', UP_RIGHT_BODY).replace(' · ', '\nverifier: ')
		);
		expect(errors.length).toBeGreaterThan(0);
	});
});

describe('pave — nominal', () => {
	it('fuyante vers le haut à droite, les sept arêtes, les cachées en tirets : juste', () => {
		expect(judge(UP_RIGHT, UP_RIGHT_ANSWER)).toEqual({ status: 'correct' });
	});

	it('dans un autre ordre, chaque arête tracée à l’envers : juste', () => {
		const reversed = [...UP_RIGHT_ANSWER]
			.reverse()
			.map((l) => ({ ...l, x1: l.x2, y1: l.y2, x2: l.x1, y2: l.y1 }));
		expect(judge(UP_RIGHT, reversed)).toEqual({ status: 'correct' });
	});

	it('fuyante vers le bas à gauche : G est caché ; juste', () => {
		expect(judge(DOWN_LEFT, DOWN_LEFT_ANSWER)).toEqual({ status: 'correct' });
	});

	it('un cube (face de devant carrée) : juste', () => {
		const cube = figure('pave A ; B ; C ; D ; E ; F ; G ; H', [
			'A = point(3, 2)',
			'B = point(7, 2)',
			'C = point(7, 6)',
			'D = point(3, 6)',
			'E = point(5, 4)',
			'polygone(A, B, C, D)',
			'segment(A, E, trait="tirets")'
		]);
		const answer = [
			seg(7, 2, 9, 4),
			seg(7, 6, 9, 8),
			seg(3, 6, 5, 8),
			seg(5, 4, 9, 4, true),
			seg(9, 4, 9, 8),
			seg(9, 8, 5, 8),
			seg(5, 8, 5, 4, true)
		];
		expect(judge(cube, answer)).toEqual({ status: 'correct' });
	});
});

describe('pave — limites', () => {
	it('une arête en deux morceaux bout à bout : juste', () => {
		const answer = [BF, CG, DH, seg(5, 4, 7, 4, true), seg(7, 4, 10, 4, true), FG, GH, HE];
		expect(judge(UP_RIGHT, answer)).toEqual({ status: 'correct' });
	});

	it('une arête donnée repassée, même en trait plein : ne compte pas', () => {
		expect(judge(UP_RIGHT, [...UP_RIGHT_ANSWER, seg(3, 2, 8, 2), seg(3, 2, 5, 4)])).toEqual({
			status: 'correct'
		});
	});
});

describe('pave — erreurs', () => {
	it('rien de tracé : réponse vide', () => {
		expect(judge(UP_RIGHT, [])).toEqual({ status: 'empty' });
	});

	it('une seule arête : la première fuyante qui manque', () => {
		expect(judge(UP_RIGHT, [CG])).toEqual({
			status: 'incorrect',
			feedback: 'Il manque une arête : celle qui part de B.'
		});
	});

	it('une fuyante oubliée : dit d’où elle part', () => {
		expect(judge(UP_RIGHT, [BF, DH, EF, FG, GH, HE])).toEqual({
			status: 'incorrect',
			feedback: 'Il manque une arête : celle qui part de C.'
		});
	});

	it('une arête du fond oubliée : la nomme', () => {
		expect(judge(UP_RIGHT, [BF, CG, DH, EF, GH, HE])).toEqual({
			status: 'incorrect',
			feedback: 'Il manque l’arête [FG].'
		});
	});

	it('une arête cachée en trait plein', () => {
		const answer = [BF, CG, DH, { ...EF, dashed: undefined }, FG, GH, HE];
		expect(judge(UP_RIGHT, answer)).toEqual({
			status: 'incorrect',
			feedback: '[EF] est cachée : trace-la en tirets.'
		});
	});

	it('une arête qui se voit en tirets', () => {
		const answer = [BF, CG, DH, EF, { ...FG, dashed: true as const }, GH, HE];
		expect(judge(UP_RIGHT, answer)).toEqual({
			status: 'incorrect',
			feedback: '[FG] se voit : trace-la en trait plein.'
		});
	});

	it('une arête en deux morceaux, l’un plein, l’autre en tirets : style faux', () => {
		const answer = [BF, CG, DH, seg(5, 4, 7, 4, true), seg(7, 4, 10, 4), FG, GH, HE];
		expect(judge(UP_RIGHT, answer)).toEqual({
			status: 'incorrect',
			feedback: '[EF] est cachée : trace-la en tirets.'
		});
	});

	it('une fuyante pas parallèle à [AE]', () => {
		const answer = [BF, seg(8, 6, 11, 8), DH, EF, FG, GH, HE];
		expect(judge(UP_RIGHT, answer)).toEqual({
			status: 'incorrect',
			feedback: '[CG] doit être parallèle à [AE] et de la même longueur.'
		});
	});

	const CG_LENGTH = '[CG] doit être parallèle à [AE] et de la même longueur.';

	it('une fuyante trop courte (même direction) : sa longueur', () => {
		const answer = [BF, seg(8, 6, 9, 7), DH, EF, FG, GH, HE];
		expect(judge(UP_RIGHT, answer)).toEqual({ status: 'incorrect', feedback: CG_LENGTH });
	});

	it('une fuyante trop longue : sa longueur', () => {
		const answer = [BF, seg(8, 6, 11, 9), DH, EF, FG, GH, HE];
		expect(judge(UP_RIGHT, answer)).toEqual({ status: 'incorrect', feedback: CG_LENGTH });
	});

	it('une fuyante verticale, sur la droite de [BC] : sa direction', () => {
		const answer = [BF, seg(8, 6, 8, 8), DH, EF, FG, GH, HE];
		expect(judge(UP_RIGHT, answer)).toEqual({ status: 'incorrect', feedback: CG_LENGTH });
	});

	it('un côté de la face prolongé : dépasse du pavé', () => {
		expect(judge(UP_RIGHT, [...UP_RIGHT_ANSWER, seg(8, 2, 8, 9)])).toEqual({
			status: 'incorrect',
			feedback: PAVE_OVERSHOOT_FEEDBACK
		});
	});

	it('cube à fuyante (2 ; 2) : la diagonale [AC], sur la droite (AE), n’est pas une arête', () => {
		const cube = figure('pave A ; B ; C ; D ; E', [
			'A = point(3, 2)',
			'B = point(7, 2)',
			'C = point(7, 6)',
			'D = point(3, 6)',
			'E = point(5, 4)',
			'polygone(A, B, C, D)',
			'segment(A, E, trait="tirets")'
		]);
		expect(judge(cube, [seg(3, 2, 7, 6)]).feedback).toBe(NOT_AN_EDGE_FEEDBACK);
	});

	it('une diagonale de face : pas une arête', () => {
		expect(judge(UP_RIGHT, [...UP_RIGHT_ANSWER, seg(3, 2, 8, 6)])).toEqual({
			status: 'incorrect',
			feedback: NOT_AN_EDGE_FEEDBACK
		});
	});

	it('un trait ailleurs : pas une arête', () => {
		expect(judge(UP_RIGHT, [...UP_RIGHT_ANSWER, seg(12, 1, 13, 1)])).toEqual({
			status: 'incorrect',
			feedback: NOT_AN_EDGE_FEEDBACK
		});
	});

	it('une droite au lieu de segments : faux sans message', () => {
		expect(
			judgeConstruction(
				checksOf(UP_RIGHT),
				constructionPositions(UP_RIGHT),
				'droite(8;2;10;4)',
				constructionShapes(UP_RIGHT)
			)
		).toEqual({ status: 'incorrect' });
	});
});

describe('pave — sans noms', () => {
	const hidden = UP_RIGHT_BODY.map((line) =>
		/^[A-E] = point\(/.test(line) ? line.replace(')', ', visible=faux)') : line
	);
	const anonymous = figure('pave A ; B ; C ; D ; E', hidden);

	it('juste comme avec les noms', () => {
		expect(judge(anonymous, UP_RIGHT_ANSWER)).toEqual({ status: 'correct' });
	});

	it('fuyante oubliée : dit le coin', () => {
		expect(judge(anonymous, [BF, DH, EF, FG, GH, HE])).toEqual({
			status: 'incorrect',
			feedback:
				'Il manque une arête : celle qui part du coin en haut à droite de la face de devant.'
		});
	});

	it('arête du fond oubliée, arête cachée en trait plein, fuyante de travers', () => {
		expect(judge(anonymous, [BF, CG, DH, EF, GH, HE]).feedback).toBe(BACK_EDGE_MISSING_FEEDBACK);
		expect(judge(anonymous, [BF, CG, DH, { ...EF, dashed: undefined }, FG, GH, HE]).feedback).toBe(
			HIDDEN_SOLID_FEEDBACK
		);
		expect(judge(anonymous, [BF, seg(8, 6, 11, 8), DH, EF, FG, GH, HE]).feedback).toBe(
			FUYANTE_FEEDBACK
		);
	});

	it('sommets nommés mais pas F, G, H : les fuyantes par leur départ, le fond sans nom', () => {
		const fiveNames = figure('pave A ; B ; C ; D ; E', UP_RIGHT_BODY);
		expect(judge(fiveNames, [BF, CG, DH, EF, GH, HE]).feedback).toBe(BACK_EDGE_MISSING_FEEDBACK);
		expect(judge(fiveNames, [BF, DH, EF, FG, GH, HE]).feedback).toBe(
			'Il manque une arête : celle qui part de C.'
		);
	});
});

describe('pave — correction', () => {
	it('les sept arêtes, les cachées en tirets', () => {
		const [check] = checksOf(UP_RIGHT) as PaveCheck[];
		const solution = paveSolution(check, constructionPositions(UP_RIGHT));
		expect(solution).toHaveLength(7);
		expect(solution.filter((l) => l.dashed)).toEqual([EF, HE]);
	});
});

describe('pave — refus à l’écriture', () => {
	const refused =
		(body: string[], verifier = 'pave A ; B ; C ; D ; E', window?: string) =>
		() =>
			assertChecks(figure(verifier, body, window ? { window } : {}));

	it('la figure juste passe', () => {
		expect(() => assertChecks(UP_RIGHT)).not.toThrow();
		expect(() => assertChecks(DOWN_LEFT)).not.toThrow();
	});

	it('ABCD pas un rectangle aux bords du quadrillage', () => {
		const body = UP_RIGHT_BODY.map((l) => (l.startsWith('C =') ? 'C = point(9, 6)' : l));
		expect(refused(body)).toThrow(ConstructionAuthorError);
		expect(refused(body)).toThrow('rectangle aux bords du quadrillage');
	});

	it('fuyante horizontale', () => {
		const body = UP_RIGHT_BODY.map((l) => (l.startsWith('E =') ? 'E = point(1, 2)' : l));
		expect(refused(body)).toThrow('oblique');
	});

	it('sommet du fond hors des nœuds', () => {
		const body = UP_RIGHT_BODY.map((l) => (l.startsWith('E =') ? 'E = point(4.5, 3.5)' : l));
		expect(refused(body)).toThrow('nœuds');
	});

	it('fuyante aussi large que la face : deux arêtes se chevauchent', () => {
		const body = UP_RIGHT_BODY.map((l) => (l.startsWith('E =') ? 'E = point(8, 4)' : l));
		expect(refused(body)).toThrow('se chevaucher');
	});

	it('pavé qui sort de la fenêtre', () => {
		expect(refused(UP_RIGHT_BODY, undefined, '0 ; 9 ; 0 ; 10')).toThrow('fenêtre');
	});

	it('fuyante cachée tracée en trait plein : le dit, avec la ligne à écrire', () => {
		const body = UP_RIGHT_BODY.map((l) => (l.startsWith('segment(A') ? 'segment(A, E)' : l));
		expect(refused(body)).toThrow('segment(A, E, trait="tirets")');
	});

	it('fuyante qui se voit tracée en tirets', () => {
		const body = DOWN_LEFT_BODY.map((l) =>
			l.startsWith('segment(A') ? 'segment(A, E, trait="tirets")' : l
		);
		expect(refused(body)).toThrow('trait plein');
	});

	it('face de devant non tracée', () => {
		const body = UP_RIGHT_BODY.filter((l) => !l.startsWith('polygone'));
		expect(refused(body)).toThrow('[AB] doit être tracé');
	});

	it('F, G ou H dans la figure', () => {
		const body = [...UP_RIGHT_BODY, 'G = point(10, 8, visible=faux)'];
		expect(refused(body, 'pave A ; B ; C ; D ; E ; F ; G ; H')).toThrow(
			'G est un sommet à trouver'
		);
	});
});
