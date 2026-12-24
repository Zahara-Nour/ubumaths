/**
 * Blocs ```figure-a-completer et ```figure-de-travail — lecture de leurs lignes propres
 * ================================================================================
 *
 * Le bloc est une figure de départ : en-tête et langage de ```figure, plus
 * trois lignes d'en-tête à lui (`verifier: carre A ; B` ou
 * `rectangle A ; B ; C` avec l'outil segment, CP-060 ; `symetrique par d`,
 * `symetrique A ; B ; C par d`, symétrique sur quadrillage ; `point A' = <expression>`
 * avec l'outil point, une ligne par point à placer) :
 *
 * ```figure-a-completer
 * fenetre: 0 ; 10 ; 0 ; 6
 * outils: droite
 * verifier: droite_par A ; B
 * ---
 * A = point(1, 2)
 * B = point(7, 2)
 * ```
 *
 * ```figure-de-travail : mêmes lignes, sans `verifier:` (refusé) — l'élève
 * trace pour vérifier, rien n'est noté.
 *
 * `verifier: ?` : énoncé masqué d'une évaluation (chantier `fuite-enonce`), écrit
 * par le serveur avec `outils:` ; refusé dans un modèle par le générateur.
 *
 * `solution: oui` : corrigé d'une série d'automatismes (outil 112), posé par la série,
 * jamais avec `case:` ; la construction attendue est dessinée en vert.
 * `vraie-grandeur: oui` : posé par la série aussi (décision A) ; au PDF, 1 unité = 1 cm
 * si la figure tient dans la place, sinon réduite.
 *
 * `gestes: 3` : une épure (chantier `epures-achras`), à la règle et au compas, avec la
 * solution de l'auteur, une ligne `tracer: c = cercle(A, passant=B)` par trait (et une par
 * croisement nommé, `tracer: P = intersection(c, d, 1)`, qui ne compte pas) ; `nommer: P, R`,
 * les points que le corrigé montre avec leur nom.
 *
 * `case: N` est posée par le générateur de questions, jamais écrite. Ces
 * lignes sont lues ici puis remplacées par des lignes vides : le reste passe
 * tel quel au parseur de ```figure (numéros de ligne inchangés). Aucun import
 * du parseur de figure ni de geometry-core (`figure-parser.ts` importe ce module).
 *
 * @module ubumark/parser/construction-parser
 */

import {
	CHECK_TOOL,
	EPURE_CHECK_KINDS,
	EPURE_MAX_GESTURES,
	EPURE_TOOLS,
	epureTraceOf,
	type EpureStep,
	CONSTRUCTION_CHECK_KINDS,
	CONSTRUCTION_TOOLS,
	INSTRUMENT_TOOLS,
	LINE_GRID_TOOLS,
	bissectriceOf,
	throughLineOf,
	centeredCircleOf,
	rulerMidpointOf,
	rotationOf,
	homothetyOf,
	translationOf,
	plainPaperPointTools,
	centeredCircleTools,
	PLAIN_PAPER_TOOLS,
	REGION_DISC_NAME,
	REGION_HOLE_NAME,
	regionCircles,
	regionTools,
	triangleTools,
	triangleMeasureTools,
	triangleMeasuresOf,
	isFigureMeasureCheck,
	measureText,
	TRIANGLE_MEASURES_MAX,
	type FigureMeasureCheck,
	hypotenuseOf,
	rightAngleOf,
	isRuledLength,
	isDiagonalRectangleCheck,
	isRuledPolygonCheck,
	isSquaresLength,
	DIAGONAL_RECTANGLE_TOOLS,
	losangeTools,
	REGULAR_SIDES,
	RULED_POLYGON_TOOLS,
	compositeBuiltNames,
	compositeFamilyOf,
	compositeStepPalette,
	compositeStepTools,
	isCompositeFigure,
	namedLinesIntersectionOf,
	arcText,
	codesText,
	type CodesCheck,
	type ConstructionCheck,
	type ConstructionCheckKind,
	type StraightRef,
	type ConstructionSpec,
	type ConstructionTool,
	readLengthText,
	type DiagonalRectangleCheck,
	type LosangeCheck,
	type RegionCheck,
	type PaveCheck,
	type CircleCheck,
	type CenteredCircle,
	type RegularCheck,
	type RuledPolygonCheck,
	type SegmentSumCheck,
	type TriangleAngle,
	type TriangleLength
} from '../types/construction';
import type { FigureIssue } from '../types/figure';
import { isMaskedValue } from '../utils/masked-value';

const CONSTRUCTION_BLOCK_START_REGEX = /^```figure-(?:a-completer|de-travail)\s*$/;
const WORK_FIGURE_BLOCK_START_REGEX = /^```figure-de-travail\s*$/;
const SEPARATOR_REGEX = /^\s*---\s*$/;
const KEY_LINE_REGEX =
	/^(outils|verifier|vérifier|case|solution|vraie-grandeur|gestes|tracer|nommer)\s*:\s*(.*)$/i;
/** `grille:` de l'en-tête de la figure (lue par le parseur de ```figure) : `non` = papier uni */
const GRID_LINE_REGEX = /^grille\s*:\s*(.*)$/i;
const POINT_NAME_REGEX = /^[A-Za-z][A-Za-z0-9_']*$/;
const CASE_INDEX_REGEX = /^\d{1,3}$/;
/** `point A' = <expression>` : le nom, puis l'expression du langage des figures */
const POINT_CHECK_REGEX = /^([A-Za-z][A-Za-z0-9_']*)\s*=\s*(\S.*)$/;
/** Expression d'un `point …` : au-delà, refusée (ligne d'en-tête, pas un script) */
export const POINT_EXPRESSION_MAX_LENGTH = 200;

export const CONSTRUCTION_MISSING_CHECK_MESSAGE =
	'Vérification manquante : ajouter « verifier: droite_par A ; B »';

class LineError extends Error {}

/** Question dont les seules cases sont des figures de travail : rien à noter */
export const WORK_FIGURE_ALONE_MESSAGE =
	'Une figure de travail n’est pas notée : il faut au moins une case notée (choix, texte, formule…)';

export const WORK_FIGURE_CHECK_MESSAGE = 'une figure de travail n’est pas notée : pas de verifier:';

/** ```figure-a-completer ou ```figure-de-travail */
export function isConstructionBlockStart(line: string): boolean {
	return CONSTRUCTION_BLOCK_START_REGEX.test(line);
}

/** ```figure-de-travail : l'élève trace pour vérifier, rien n'est noté */
export function isWorkFigureBlockStart(line: string): boolean {
	return WORK_FIGURE_BLOCK_START_REGEX.test(line);
}

function readTools(value: string): ConstructionTool[] {
	const words = value
		.split(/[,;]/)
		.map((word) => word.trim().toLowerCase())
		.filter((word) => word !== '');
	if (words.length === 0) throw new LineError(`outils: écrire ${CONSTRUCTION_TOOLS.join(', ')}`);
	for (const word of words) {
		if (!(CONSTRUCTION_TOOLS as readonly string[]).includes(word)) {
			throw new LineError(`outil « ${word} » inconnu (${CONSTRUCTION_TOOLS.join(', ')})`);
		}
	}
	return [...new Set(words)] as ConstructionTool[];
}

/** L'en-tête a-t-il un quadrillage (`grille:` autre que `non`) ? */
function hasGrid(lines: readonly string[], headerEnd: number): boolean {
	return lines.slice(0, headerEnd).some((line) => {
		const match = GRID_LINE_REGEX.exec(line.trim());
		return match !== null && match[1].trim().toLowerCase() !== 'non';
	});
}

/** Vérifications à forme propre (pas une liste de points) */
type NamedKind =
	| 'symetrique'
	| 'translation'
	| 'point'
	| 'droite'
	| 'cercle'
	| 'triangle'
	| 'angle'
	| 'mesure'
	| 'segment'
	| 'mesure_segment'
	| 'segment_par'
	| 'arc'
	| 'segment_somme'
	| 'colorier'
	| 'codes'
	| 'demidroite_par'
	| 'point_sur'
	| 'pave'
	| 'losange'
	| 'regulier';

/** Nombre de points de chaque vérification, et comment l'écrire */
const CHECK_ARITY: Record<
	Exclude<ConstructionCheckKind, NamedKind>,
	{ count: number; example: string; word: string }
> = {
	droite_par: { count: 2, example: 'droite_par A ; B', word: 'deux' },
	carre: { count: 2, example: 'carre A ; B', word: 'deux' },
	rectangle: { count: 3, example: 'rectangle A ; B ; C', word: 'trois' }
};

/** Points d'une liste `A ; B ; C` (noms vides retirés) */
function splitPoints(text: string): string[] {
	return text
		.split(';')
		.map((name) => name.trim())
		.filter((name) => name !== '');
}

/** `symetrique par d` ou `symetrique A ; B ; C par d` */
function readSymetrique(rest: string, line: number): ConstructionCheck {
	const match = /^(.*?)\s*\bpar\s+(\S+)\s*$/.exec(rest);
	if (!match || !POINT_NAME_REGEX.test(match[2])) {
		throw new LineError('symetrique attend un axe ou un centre : « symetrique par d »');
	}
	const by = match[2];
	if (match[1].trim() === '') return { kind: 'symetrique', by, line };
	const points = splitPoints(match[1]);
	if (points.length < 2 || !points.every((name) => POINT_NAME_REGEX.test(name))) {
		throw new LineError('symetrique attend deux points au moins : « symetrique A ; B par d »');
	}
	if (new Set(points).size !== points.length) {
		throw new LineError('symetrique attend des points différents');
	}
	return { kind: 'symetrique', by, points, line };
}

const TRANSLATION_EXAMPLE = 'translation de A vers B';

/**
 * `translation de A vers B` ou `translation E ; F ; G de A vers B` (outil n° 1, § 1b
 * du chantier `outil-figure-controles`)
 */
function readTranslation(rest: string, line: number): ConstructionCheck {
	const match = /^(.*?)\s*\bde\s+(\S+)\s+vers\s+(\S+)\s*$/.exec(rest);
	if (!match || !POINT_NAME_REGEX.test(match[2]) || !POINT_NAME_REGEX.test(match[3])) {
		throw new LineError(`translation attend deux points : « ${TRANSLATION_EXAMPLE} »`);
	}
	const [, listed, from, to] = match;
	if (from === to) throw new LineError('translation attend deux points différents (de A vers B)');
	if (listed.trim() === '') return { kind: 'translation', from, to, line };
	const points = splitPoints(listed);
	if (points.length < 2 || !points.every((name) => POINT_NAME_REGEX.test(name))) {
		throw new LineError(
			'translation attend deux points au moins avant « de » : « translation E ; F de A vers B »'
		);
	}
	if (new Set(points).size !== points.length) {
		throw new LineError('translation attend des points différents');
	}
	return { kind: 'translation', from, to, points, line };
}

/** Outil n° 1 (§ 1b) : seule dans la figure, sur quadrillage, au segment seul */
function translationError(spec: ConstructionSpec, grid: boolean): string | null {
	if (spec.checks.length > 1) {
		return 'translation : une image par translation ne se mêle pas à d’autres vérifications';
	}
	if (!grid) {
		return 'translation : l’image se trace sur quadrillage (ajouter « grille: 1 ») ; sur papier uni, l’image d’un point seulement : point M’ = translation(M, vecteur=(A, B))';
	}
	const other = spec.tools.find((t) => t !== 'segment');
	if (other) return `translation : outil ${other} hors de la palette (segment)`;
	return null;
}

/** Mesure d'un angle à construire (lots 5 et 7), en degrés entiers */
const ANGLE_MIN = 1;
const ANGLE_MAX = 179;

const TRIANGLE_EXAMPLE = 'triangle ABC : AC = u ; BC = v';
const TRIANGLE_ANGLES_EXAMPLE = 'triangle ABC : CAB = 40 ; ABC = 65';
const TRIANGLE_REGEX = /^([A-Z])([A-Z])([A-Z])\s*:\s*(.+)$/;
const TRIANGLE_LENGTH_REGEX = /^([A-Z])([A-Z])\s*=\s*(\S+)$/;
/** `CAB = 40` : un angle du triangle, le sommet au milieu, mesure entière (° permis) */
const TRIANGLE_ANGLE_REGEX = /^([A-Z])([A-Z])([A-Z])\s*=\s*(\d{1,3})\s*°?$/;
const POINT_PAIR_REGEX = /^([A-Z])([A-Z])$/;
const TRIANGLE_RIGHT_EXAMPLE = 'triangle ABC : CAB = 90 ; AC = u';
const TRIANGLE_COPY_EXAMPLE = 'triangle ABC : reproduit DEF';
/** Outil n° 47 : `reproduit DEF`, le modèle à reproduire sur quadrillage */
const TRIANGLE_COPY_REGEX = /^reproduit\b\s*(.*)$/;
const TRIANGLE_MODEL_REGEX = /^([A-Z])([A-Z])([A-Z])$/;
const RULER_TRIANGLE_EXAMPLE = 'triangle ABC : CAB = 90 ; AC = 4 cm';
/** Outil n° 97 : un triangle à construire, puis ses mesures, séparées par « · » */
const TRIANGLE_MEASURE_EXAMPLE = 'triangle ABC : AC = 4 cm ; BC = 5 cm · mesure MC';
/** `AC = 3 carreaux` (n° 20) : une longueur sur quadrillage, l'unité obligatoire */
const TRIANGLE_SQUARES_REGEX = /^([A-Z])([A-Z])\s*=\s*(\d{1,3})\s*carreaux?$/;
/** `AC = 4 cm`, `AC = 3 cm 5 mm`, `AC = 35 mm` (PR 4 de `regle-graduee`) : lue par `readLengthText` */
const TRIANGLE_RULED_REGEX = /^([A-Z])([A-Z])\s*=\s*(\d.*(?:cm|mm))$/;
/** Longueur en carreaux d'un triangle rectangle (n° 20) */
const SQUARES_MIN = 1;
const SQUARES_MAX = 50;

/**
 * `triangle ABC : AC = u ; BC = v` (lot 4) : [AB] est tracé ; les longueurs de
 * [AC] et [BC], par un segment nommé ou deux points (`AC = AB`), dans
 * n'importe quel ordre ; rendues [AC] puis [BC].
 * Lot 7 (§ 21) : un angle s'écrit par trois points, le sommet (A ou B) au milieu
 * (`CAB = 40`) ; deux angles (un côté et deux angles), ou une longueur et
 * l'angle qu'elle forme avec [AB] (deux côtés et l'angle compris).
 */
function readTriangle(rest: string, line: number): ConstructionCheck {
	const match = TRIANGLE_REGEX.exec(rest.trim());
	const parts = match ? match[4].split(';').map((part) => part.trim()) : [];
	const usage = `« ${TRIANGLE_EXAMPLE} », « ${TRIANGLE_ANGLES_EXAMPLE} », « triangle ABC : AC = u ; CAB = 40 » ou « ${TRIANGLE_RIGHT_EXAMPLE} »`;
	// Triangle rectangle (n° 20) : l'angle droit peut être la seule donnée
	const aloneRight = parts.length === 1 && Number(TRIANGLE_ANGLE_REGEX.exec(parts[0])?.[4]) === 90;
	const copy = parts.some((part) => TRIANGLE_COPY_REGEX.test(part));
	if (!match || (parts.length !== 2 && !aloneRight && !copy)) {
		throw new LineError(`triangle attend ses sommets et deux données : ${usage}`);
	}
	const [a, b, c] = [match[1], match[2], match[3]];
	if (new Set([a, b, c]).size !== 3)
		throw new LineError('triangle attend trois sommets différents');
	const name = `${a}${b}${c}`;
	// Outil n° 47 : `reproduit DEF`, seule donnée
	if (parts.some((part) => TRIANGLE_COPY_REGEX.test(part))) {
		const model = TRIANGLE_MODEL_REGEX.exec(TRIANGLE_COPY_REGEX.exec(parts[0])?.[1].trim() ?? '');
		if (parts.length !== 1 || !model) {
			throw new LineError(
				`triangle ${name} : le triangle à reproduire n’a qu’une donnée, son modèle : « ${TRIANGLE_COPY_EXAMPLE} »`
			);
		}
		const [d, e, f] = [model[1], model[2], model[3]];
		if (new Set([d, e, f]).size !== 3) {
			throw new LineError(`triangle ${name} : le modèle attend trois sommets différents`);
		}
		if ([d, e, f].some((p) => [a, b, c].includes(p))) {
			throw new LineError(
				`triangle ${name} : le modèle ${d}${e}${f} est un autre triangle, sans sommet commun avec ${name}`
			);
		}
		return { kind: 'triangle', points: [a, b, c], lengths: [], angles: [], model: [d, e, f], line };
	}
	/** Le sommet donné (A ou B) d'un côté qui va vers C ; null sinon */
	const sideEnd = (p: string, q: string): string | null => {
		const ends = [p, q];
		if (!ends.includes(c)) return null;
		const other = ends.find((end) => end !== c);
		return other === a || other === b ? other : null;
	};
	const readLength = (l: RegExpExecArray): TriangleLength | null => {
		const other = sideEnd(l[1], l[2]);
		if (!other) return null;
		const pair = POINT_PAIR_REGEX.exec(l[3]);
		if (!pair && !POINT_NAME_REGEX.test(l[3])) return null;
		return {
			side: [other, c],
			source: pair ? [pair[1], pair[2]] : [l[3]]
		};
	};
	const checkedMeasure = (measure: number): number => {
		if (measure < ANGLE_MIN || measure > ANGLE_MAX) {
			throw new LineError(
				`triangle ${name} : mesure d’angle en degrés entière, de ${ANGLE_MIN} à ${ANGLE_MAX}`
			);
		}
		return measure;
	};
	const readAngleOf = (l: RegExpExecArray): TriangleAngle => {
		const vertex = l[2];
		// Outil n° 1, § 1c : l'angle en C, entre [CA] et [CB] (`ACB = 75`), lu ici, calculé plus bas
		const outerOfC = [l[1], l[3]].sort().join('');
		if (vertex === c && outerOfC === [a, b].sort().join('')) {
			return { vertex, base: c, measure: checkedMeasure(Number(l[4])) };
		}
		const base = vertex === a ? b : vertex === b ? a : null;
		const outer = [l[1], l[3]].sort().join('');
		if (!base || outer !== [base, c].sort().join('')) {
			throw new LineError(
				`triangle ${name} : un angle donné a pour sommet ${a} ou ${b}, entre [${a}${b}] et le côté vers ${c} (« ${c}${a}${b} = 40 » ou « ${a}${b}${c} = 65 »)`
			);
		}
		return { vertex, base, measure: checkedMeasure(Number(l[4])) };
	};
	const lengths: TriangleLength[] = [];
	const angles: TriangleAngle[] = [];
	for (const part of parts) {
		const angle = TRIANGLE_ANGLE_REGEX.exec(part);
		if (angle) {
			angles.push(readAngleOf(angle));
			continue;
		}
		const squares = TRIANGLE_SQUARES_REGEX.exec(part);
		const squaresEnd = squares ? sideEnd(squares[1], squares[2]) : null;
		if (squares && squaresEnd) {
			const count = Number(squares[3]);
			if (count < SQUARES_MIN || count > SQUARES_MAX) {
				throw new LineError(
					`triangle ${name} : longueur en carreaux entière, de ${SQUARES_MIN} à ${SQUARES_MAX}`
				);
			}
			lengths.push({ side: [squaresEnd, c], squares: count });
			continue;
		}
		// À la règle graduée (PR 4 de `regle-graduee`) : en millimètres entiers
		const ruled = TRIANGLE_RULED_REGEX.exec(part);
		const ruledEnd = ruled ? sideEnd(ruled[1], ruled[2]) : null;
		const ruledText = ruled ? readLengthText(ruled[3].trim()) : null;
		if (ruledEnd && ruledText) {
			if (!Number.isInteger(ruledText.length) || ruledText.length <= 0) {
				throw new LineError(
					`triangle ${name} : « ${part} » : une longueur à la règle graduée se donne au millimètre près (« ${ruledEnd}${c} = 4 cm », « ${ruledEnd}${c} = 3 cm 5 mm »)`
				);
			}
			lengths.push({ side: [ruledEnd, c], ...ruledText });
			continue;
		}
		const length = TRIANGLE_LENGTH_REGEX.exec(part);
		const read = length ? readLength(length) : null;
		if (!read) {
			throw new LineError(
				`triangle ${name} : « ${part} » n’est ni la longueur d’un côté [${a}${c}] ou [${b}${c}] (un segment ou deux points), ni un angle en ${a} ou en ${b} : ${usage}`
			);
		}
		lengths.push(read);
	}
	// Outil n° 1, § 1c : l'angle en C avec un angle en A ou en B ; l'autre se calcule
	const third = angles.find((g) => g.vertex === c);
	if (third) {
		const given = angles.find((g) => g.vertex !== c);
		if (!given || lengths.length > 0) {
			throw new LineError(
				`triangle ${name} : l’angle en ${c} se donne avec un angle en ${a} ou en ${b} (« ${c}${a}${b} = 40 ; ${a}${c}${b} = 75 »)`
			);
		}
		const sum = given.measure + third.measure;
		if (sum >= 180) {
			throw new LineError(
				`triangle ${name} : ces deux angles ne font pas un triangle (${given.measure}° + ${third.measure}° = ${sum}°, il faut moins de 180°)`
			);
		}
		// Revue : un angle calculé droit serait pris pour un angle droit donné par l'auteur
		if (sum === 90) {
			throw new LineError(
				`triangle ${name} : l’angle en ${given.base} vaut 180 − ${given.measure} − ${third.measure} = 90° : un triangle rectangle se donne par son angle droit, construit à l’équerre (« ${given.base === a ? `${c}${a}${b}` : `${a}${b}${c}`} = 90 »)`
			);
		}
		const computed: TriangleAngle = {
			vertex: given.base,
			base: given.vertex,
			measure: 180 - sum,
			thirdAngle: third.measure
		};
		angles.splice(angles.indexOf(third), 1, computed);
	}
	// Triangle rectangle (n° 20) : l'angle droit, seul ou avec la longueur d'un côté vers C,
	// celui qui le porte ou l'hypoténuse (outil n° 96 : `CAB = 90 ; BC = 5 cm`)
	const right = angles.find((g) => g.measure === 90);
	if (right) {
		const vertex = right.vertex;
		const leg = `${vertex}${c}`;
		if (angles.length === 2) {
			throw new LineError(
				`triangle ${name} : l’angle droit en ${vertex} se construit à l’équerre ; il se donne seul, avec la longueur de [${leg}] ou avec celle de l’hypoténuse [${right.base}${c}], pas avec un autre angle`
			);
		}
		return { kind: 'triangle', points: [a, b, c], lengths, angles: [right], line };
	}
	if (lengths.length === 2) {
		const ac = lengths.find((l) => l.side[0] === a);
		const bc = lengths.find((l) => l.side[0] === b);
		if (!ac || !bc) {
			throw new LineError(
				`triangle ${name} : donner les longueurs des côtés [${a}${c}] et [${b}${c}] ([${a}${b}] est tracé), un segment ou deux points chacune : « ${TRIANGLE_EXAMPLE} »`
			);
		}
		return { kind: 'triangle', points: [a, b, c], lengths: [ac, bc], angles: [], line };
	}
	if (angles.length === 2) {
		const atA = angles.find((g) => g.vertex === a);
		const atB = angles.find((g) => g.vertex === b);
		if (!atA || !atB) {
			throw new LineError(
				`triangle ${name} : donner un angle en ${a} et un angle en ${b} : « ${TRIANGLE_ANGLES_EXAMPLE} »`
			);
		}
		if (atA.measure + atB.measure >= 180) {
			throw new LineError(
				`triangle ${name} : ces deux angles ne font pas un triangle (${atA.measure}° + ${atB.measure}° = ${atA.measure + atB.measure}°, il faut moins de 180°)`
			);
		}
		return { kind: 'triangle', points: [a, b, c], lengths: [], angles: [atA, atB], line };
	}
	// Deux côtés et l'angle compris : l'angle est au bout du côté donné ([AC] → l'angle en A)
	const [length] = lengths;
	const [angle] = angles;
	if (length.side[0] !== angle.vertex) {
		throw new LineError(
			`triangle ${name} : l’angle donné doit être compris entre [${a}${b}] et le côté [${length.side.join('')}] : l’angle en ${length.side[0]}`
		);
	}
	return { kind: 'triangle', points: [a, b, c], lengths: [length], angles: [angle], line };
}

const ANGLE_EXAMPLE = 'angle AOy = 50';
/** `AOy = 50` : point du côté donné, sommet, nom du côté à tracer ; mesure entière (° permis) */
const ANGLE_REGEX = /^([A-Z])([A-Z])([A-Za-z])\s*=\s*(\d{1,3})\s*°?$/;

/** `angle AOy = 50` (lot 5) : [OA) est donné, l'élève trace [Oy) */
function readAngle(rest: string, line: number): ConstructionCheck {
	const match = ANGLE_REGEX.exec(rest.trim());
	if (!match) {
		throw new LineError(
			`angle attend un point du côté donné, le sommet, le nom du côté à tracer et une mesure entière en degrés : « ${ANGLE_EXAMPLE} »`
		);
	}
	const [a, o, side] = [match[1], match[2], match[3]];
	if (new Set([a, o, side]).size !== 3) {
		throw new LineError(
			`angle ${a}${o}${side} : le point, le sommet et le côté doivent être différents`
		);
	}
	const measure = Number(match[4]);
	if (measure < ANGLE_MIN || measure > ANGLE_MAX) {
		throw new LineError(
			`angle ${a}${o}${side} : mesure en degrés entière, de ${ANGLE_MIN} à ${ANGLE_MAX}`
		);
	}
	return { kind: 'angle', points: [a, o], side, measure, line };
}

const MEASURE_EXAMPLE = 'mesure AOB';
/** `AOB` : un point d'un côté, le sommet, un point de l'autre côté */
const MEASURE_REGEX = /^([A-Z])([A-Z])([A-Z])$/;
/** `, rapporteur posé` (lot 8, § 23), accent facultatif */
const POSED_REGEX = /^rapporteur\s+pos[ée]$/;
/** Ce qui suit les trois lettres : la pose, ou autre chose (refusé) */
const MEASURE_SUFFIX_REGEX = /^([A-Z]{3})\s*(?:,\s*(.*)|\s+(.+))$/;

const SEGMENT_MEASURE_EXAMPLE = 'mesure AB';
/** `AB`, `AB en cm`, `AB en mm` (n° 26) : les deux bouts du segment, l'unité de la case */
const SEGMENT_MEASURE_REGEX = /^([A-Z])([A-Z])(?:\s*(.*))?$/;
const SEGMENT_MEASURE_UNIT_REGEX = /^en\s+(cm|mm)$/;

/**
 * `mesure AB` (n° 26) : le segment [AB] est tracé, l'élève le mesure à la règle
 * graduée et tape sa longueur, en cm entiers (`en mm` : en mm entiers)
 */
function readSegmentMeasure(match: RegExpExecArray, line: number): ConstructionCheck {
	const [a, b] = [match[1], match[2]];
	if (a === b) throw new LineError(`mesure ${a}${b} : deux points différents`);
	const suffix = match[3]?.trim() ?? '';
	if (suffix === '') return { kind: 'mesure_segment', points: [a, b], unit: 'cm', line };
	const unit = SEGMENT_MEASURE_UNIT_REGEX.exec(suffix);
	if (!unit) {
		throw new LineError(
			`mesure ${a}${b} : la longueur se tape en cm ou en mm : « mesure ${a}${b} » (cm) ou « mesure ${a}${b} en mm »`
		);
	}
	return { kind: 'mesure_segment', points: [a, b], unit: unit[1] as 'cm' | 'mm', line };
}

/**
 * `mesure AOB` (lot 6) : l'angle est tracé, l'élève tape sa mesure ;
 * `mesure AOB, rapporteur posé` (lot 8) : le rapporteur est déjà posé ;
 * `mesure AB` (n° 26) : le segment, à la règle graduée
 */
function readMeasure(rest: string, line: number): ConstructionCheck {
	const text = rest.trim();
	// Deux lettres (puis l'unité, ou autre chose) : un segment ; trois : un angle
	const segment = /^[A-Z]{2}(?![A-Z])/.test(text) ? SEGMENT_MEASURE_REGEX.exec(text) : null;
	if (segment) return readSegmentMeasure(segment, line);
	// Une suite qui vise la pose : une virgule, ou le mot rapporteur (`mesure AOB = 50` n'en est pas)
	const found = MEASURE_SUFFIX_REGEX.exec(text);
	const suffixed = found && (found[2] !== undefined || /rapporteur/i.test(found[3])) ? found : null;
	const letters = suffixed ? suffixed[1] : text;
	const suffix = suffixed ? (suffixed[2] ?? suffixed[3]).trim() : null;
	const match = MEASURE_REGEX.exec(letters);
	if (!match) {
		throw new LineError(
			`mesure attend un segment par ses deux bouts (« ${SEGMENT_MEASURE_EXAMPLE} ») ou un angle par trois points, le sommet au milieu (« ${MEASURE_EXAMPLE} »)`
		);
	}
	const [a, o, b] = [match[1], match[2], match[3]];
	if (new Set([a, o, b]).size !== 3) {
		throw new LineError(`mesure ${a}${o}${b} : trois points différents`);
	}
	if (suffix === null) return { kind: 'mesure', points: [a, o, b], line };
	// Une virgule, puis la pose : sans virgule ou autre mot, la forme est dite
	if (suffixed?.[2] === undefined || !POSED_REGEX.test(suffix)) {
		throw new LineError(
			`mesure ${a}${o}${b} : pour un rapporteur déjà posé, écrire « mesure ${a}${o}${b}, rapporteur posé »`
		);
	}
	return { kind: 'mesure', points: [a, o, b], posed: true, line };
}

const SEGMENT_EXAMPLE = 'segment AB = 6 cm';
/** `AB = …` : le point de départ (de la figure), le nom de l'autre bout, la longueur */
const SEGMENT_REGEX = /^([A-Z])([A-Z])\s*=\s*(.+)$/;
/** `… sur [Ax)` : la demi-droite x d'origine A (PR 2) */
const ON_RAY_REGEX = /^(.*?)\s+sur\s+(.*)$/;
const RAY_REGEX = /^\[([A-Z])([a-z][A-Za-z0-9]*)\)$/;

/**
 * `segment AB = 6 cm` (chantier `regle-graduee`, ADR 0036) : un segment de A, de
 * la longueur donnée (`5 cm 3 mm`, `5,3 cm`, `72 mm`), au millimètre près
 */
function readSegmentLength(rest: string, line: number): ConstructionCheck {
	const usage = `« ${SEGMENT_EXAMPLE} » (ou 5 cm 3 mm, 5,3 cm, 72 mm)`;
	const match = SEGMENT_REGEX.exec(rest.trim());
	if (!match) {
		throw new LineError(
			`segment attend le point de départ, le nom de l’autre bout et une longueur : ${usage}`
		);
	}
	const [point, end] = [match[1], match[2]];
	const name = `${point}${end}`;
	if (point === end) {
		throw new LineError(
			`segment ${name} : le point de départ et l’autre bout doivent être différents`
		);
	}
	const onRay = ON_RAY_REGEX.exec(match[3].trim());
	let ray: string | undefined;
	if (onRay) {
		const rayMatch = RAY_REGEX.exec(onRay[2].trim());
		if (!rayMatch) {
			throw new LineError(
				`segment ${name} : la demi-droite s’écrit avec son origine et son nom : « ${SEGMENT_EXAMPLE} sur [${point}x) »`
			);
		}
		if (rayMatch[1] !== point) {
			throw new LineError(
				`segment ${name} : la demi-droite part de ${point} (« sur [${point}${rayMatch[2]}) »)`
			);
		}
		ray = rayMatch[2];
	}
	const lengthText = (onRay ? onRay[1] : match[3]).trim();
	// Outil n° 83 : des segments à mettre bout à bout (`DE + EF + FD`) à la place d'une longueur
	if (lengthText.includes('+') || SUM_SIDE_REGEX.test(lengthText)) {
		return readSegmentSum(point, end, lengthText, ray, line);
	}
	const read = readLengthText(lengthText);
	if (!read) {
		throw new LineError(`segment ${name} : longueur en cm ou en mm : ${usage}`);
	}
	if (Number.isNaN(read.length)) {
		throw new LineError(
			`segment ${name} : longueur au millimètre près (5,3 cm, 5 cm 3 mm ou 53 mm)`
		);
	}
	if (read.length <= 0) {
		throw new LineError(`segment ${name} : longueur plus grande que 0`);
	}
	return {
		kind: 'segment',
		point,
		end,
		length: read.length,
		unit: read.unit,
		...(ray ? { ray } : {}),
		line
	};
}

const SEGMENT_SUM_EXAMPLE = 'segment AB = DE + EF + FD sur [Ax)';
/** `DE` : un segment à reporter, par ses deux bouts (outil n° 83) */
const SUM_SIDE_REGEX = /^([A-Z])([A-Z])$/;

/**
 * `segment AB = DE + EF + FD sur [Ax)` (outil n° 83, chantier `outil-compas-arcs`) : deux
 * segments au moins, chacun par deux points différents, sans B (le bout à construire) ; la
 * demi-droite est obligatoire. Le reste (points visibles, place dans la fenêtre) se vérifie
 * sur la figure (`assertSegmentSum`).
 */
function readSegmentSum(
	point: string,
	end: string,
	text: string,
	ray: string | undefined,
	line: number
): ConstructionCheck {
	const name = `segment ${point}${end}`;
	const terms = text.split('+').map((term) => term.trim());
	const sides = terms.map((term) => SUM_SIDE_REGEX.exec(term));
	if (sides.some((side) => side === null)) {
		throw new LineError(
			`${name} : chaque segment s’écrit par ses deux bouts : « ${SEGMENT_SUM_EXAMPLE} »`
		);
	}
	if (terms.length < 2) {
		throw new LineError(
			`${name} : au moins deux segments à mettre bout à bout : « ${SEGMENT_SUM_EXAMPLE} »`
		);
	}
	const pairs = sides.map((side): [string, string] => [side?.[1] ?? '', side?.[2] ?? '']);
	for (const [p, q] of pairs) {
		if (p === q) throw new LineError(`${name} : ${p}${q} : deux points différents`);
		if (p === end || q === end) {
			throw new LineError(
				`${name} : ${end} est le bout à construire, il n’est pas dans un segment à reporter (${p}${q})`
			);
		}
	}
	if (!ray) {
		throw new LineError(
			`${name} : la somme se reporte sur une demi-droite d’origine ${point} : « ${SEGMENT_SUM_EXAMPLE} »`
		);
	}
	return { kind: 'segment_somme', point, end, sides: pairs, ray, line };
}

/**
 * Outil n° 83 : seul dans la figure, papier uni, Report · Segment (ni règle graduée : on
 * mesurerait au lieu de reporter ; ni compas libre)
 */
function segmentSumError(
	check: SegmentSumCheck,
	spec: ConstructionSpec,
	grid: boolean
): string | null {
	const name = `segment ${check.point}${check.end}`;
	if (spec.checks.length > 1) {
		return `${name} : un segment bout à bout ne se mêle pas à d’autres vérifications`;
	}
	const allowed = PLAIN_PAPER_TOOLS.segment_somme ?? [];
	const other = spec.tools.find((t) => !allowed.includes(t));
	if (other) return `${name} : outil ${other} hors de la palette (${allowed.join(', ')})`;
	if (!allowed.every((t) => spec.tools.includes(t))) {
		return `${name} : les côtés se reportent au Report, puis [${check.point}${check.end}] se trace au segment (outils: ${allowed.join(', ')})`;
	}
	if (grid) {
		return `${name} : les longueurs se reportent au compas sur papier uni (sur quadrillage, on compterait les carreaux) ; retirer « grille: » (ou écrire « grille: non »)`;
	}
	return null;
}

const NAMED_EXAMPLES = {
	point: "point A' = symetrie(A, axe=d)",
	droite: 'droite m = mediatrice(A, B)',
	cercle: 'cercle c = cercle_circonscrit(A, B, C)'
} as const;

/**
 * `point A' = symetrie(A, axe=d)` ou `droite m = mediatrice(A, B)` : le nom et
 * l'expression, calculée au jugement
 */
function readNamed(
	kind: 'point' | 'droite' | 'cercle',
	rest: string,
	line: number
): ConstructionCheck {
	const match = POINT_CHECK_REGEX.exec(rest.trim());
	if (!match) {
		throw new LineError(`${kind} attend un nom et une expression : « ${NAMED_EXAMPLES[kind]} »`);
	}
	const expression = match[2].trim();
	if (expression.length > POINT_EXPRESSION_MAX_LENGTH) {
		throw new LineError(
			`${kind} : expression trop longue (${POINT_EXPRESSION_MAX_LENGTH} caractères au plus)`
		);
	}
	return { kind, name: match[1], expression, line };
}

const RULED_SQUARE_EXAMPLE = 'carre A ; B ; C ; D';
const RULED_RECTANGLE_EXAMPLE = 'rectangle A ; B ; C ; D : BC = 3 cm';

/**
 * Carré / rectangle cotés sur papier uni (chantier `regle-graduee`, PR 6, Q19) :
 * quatre sommets nommés, `: BC = 3 cm` pour le rectangle ; null pour les formes
 * du quadrillage (`carre A ; B`, `rectangle A ; B ; C`), lues par l'appelant
 */
function readRuledPolygon(
	kind: 'carre' | 'rectangle',
	text: string,
	line: number
): RuledPolygonCheck | DiagonalRectangleCheck | null {
	const colon = text.indexOf(':');
	const pointsText = colon === -1 ? text : text.slice(0, colon);
	const lengthText = colon === -1 ? null : text.slice(colon + 1).trim();
	const points = splitPoints(pointsText);
	// Pas quatre sommets : la forme du quadrillage, dont le message d'arité cite aussi celle-ci
	// (revue de #2508 : `rectangle A ; B ; C : BC = 3 cm` n'est pas « quatre sommets attendus »)
	if (points.length !== 4) return null;
	const example = kind === 'carre' ? RULED_SQUARE_EXAMPLE : RULED_RECTANGLE_EXAMPLE;
	if (points.length !== 4 || !points.every((name) => POINT_NAME_REGEX.test(name))) {
		throw new LineError(`${kind} sur papier uni attend quatre sommets : « ${example} »`);
	}
	if (new Set(points).size !== 4) {
		throw new LineError(`${kind} attend quatre sommets différents`);
	}
	const [a, b, c, d] = points;
	if (kind === 'carre') {
		if (lengthText !== null) {
			throw new LineError(
				`carré ${a}${b}${c}${d} : le côté est [${a}${b}], déjà tracé : pas de longueur à donner (« ${RULED_SQUARE_EXAMPLE} »)`
			);
		}
		return { kind, points: [a, b, c, d], ruled: true, line };
	}
	// Rectangle sans équerre : deux longueurs, ou une longueur nommée autre que [BC]
	if (lengthText !== null) {
		const parts = lengthText.split(';').map((part) => part.trim());
		const namesOtherThanBC = (part: string) => {
			const named = /^([A-Z])([A-Z])\s*=/.exec(part);
			return named !== null && [named[1], named[2]].sort().join('') !== [b, c].sort().join('');
		};
		if (parts.length > 1 || parts.some(namesOtherThanBC)) {
			return readDiagonalRectangle([a, b, c, d], parts, line);
		}
	}
	const usage = `« rectangle ${a} ; ${b} ; ${c} ; ${d} : ${b}${c} = 3 cm »`;
	if (lengthText === null) {
		throw new LineError(`rectangle ${a}${b}${c}${d} : donner la longueur de [${b}${c}], ${usage}`);
	}
	const match = /^([A-Z])([A-Z])\s*=\s*(.+)$/.exec(lengthText);
	if (!match || match[1] + match[2] !== b + c) {
		throw new LineError(
			`rectangle ${a}${b}${c}${d} : la longueur donnée est celle de [${b}${c}], ${usage}`
		);
	}
	const read = readLengthText(match[3].trim());
	if (!read) throw new LineError(`rectangle ${a}${b}${c}${d} : longueur en cm ou en mm, ${usage}`);
	if (!Number.isInteger(read.length) || read.length <= 0) {
		throw new LineError(
			`rectangle ${a}${b}${c}${d} : une longueur à la règle graduée se donne au millimètre près (3 cm, 3 cm 5 mm ou 35 mm)`
		);
	}
	return { kind, points: [a, b, c, d], ruled: true, height: read, line };
}

/**
 * Rectangle sans équerre (chantier `rectangle-sans-equerre`, phase 0 du 2026-11-17) :
 * `rectangle A ; B ; C ; D : AB = 4 cm ; AC = 6 cm`, le côté [AB] et la diagonale
 * [AC] (dans n'importe quel ordre, `BA` et `CA` admis), au mm près, le côté plus
 * court que la diagonale
 */
function readDiagonalRectangle(
	points: [string, string, string, string],
	parts: readonly string[],
	line: number
): DiagonalRectangleCheck {
	const [a, b, c, d] = points;
	const name = `rectangle ${a}${b}${c}${d}`;
	const usage = `« rectangle ${a} ; ${b} ; ${c} ; ${d} : ${a}${b} = 4 cm ; ${a}${c} = 6 cm »`;
	const read = parts.map((part) => /^([A-Z])([A-Z])\s*=\s*(.+)$/.exec(part));
	const is = (match: RegExpExecArray | null, p: string, q: string) =>
		match !== null && [match[1], match[2]].sort().join('') === [p, q].sort().join('');
	const diagonalAt = read.findIndex((match) => is(match, a, c));
	if (read.length !== 2 || read.some((match) => match === null) || diagonalAt === -1) {
		throw new LineError(`${name} : donner le côté [${a}${b}] et la diagonale [${a}${c}], ${usage}`);
	}
	const sideMatch = read[1 - diagonalAt];
	if (is(sideMatch, a, c)) {
		throw new LineError(`${name} : donner le côté [${a}${b}] et la diagonale [${a}${c}], ${usage}`);
	}
	if (!is(sideMatch, a, b)) {
		throw new LineError(
			`${name} : le côté donné est [${a}${b}] (la diagonale [${a}${c}] est tracée), ${usage}`
		);
	}
	const lengthOf = (match: RegExpExecArray | null) => {
		const length = match ? readLengthText(match[3].trim()) : null;
		if (!length) throw new LineError(`${name} : longueur en cm ou en mm, ${usage}`);
		if (!Number.isInteger(length.length) || length.length <= 0) {
			throw new LineError(
				`${name} : une longueur à la règle graduée se donne au millimètre près (3 cm, 3 cm 5 mm ou 35 mm)`
			);
		}
		return length;
	};
	const side = lengthOf(sideMatch);
	const diagonal = lengthOf(read[diagonalAt]);
	if (side.length >= diagonal.length) {
		throw new LineError(
			`${name} : le côté [${a}${b}] doit être plus court que la diagonale [${a}${c}]`
		);
	}
	return { kind: 'rectangle', points: [a, b, c, d], side, diagonal, line };
}

const LOSANGE_DIAGONAL_EXAMPLE = 'losange A ; B ; C ; D : AB = 5 cm ; AC = 8 cm';
const LOSANGE_ANGLE_EXAMPLE = 'losange A ; B ; C ; D : DAB = 60';

/**
 * Losange à construire (outil n° 106, phase 0 du 2026-11-30) : quatre sommets, puis
 * le côté [AB] et la diagonale [AC] (dans n'importe quel ordre, `BA` et `CA` admis),
 * au mm près, le côté plus long que la moitié de la diagonale ; ou l'angle DAB
 * (`BAD` admis), en degrés entiers de 1 à 179
 */
function readLosange(text: string, line: number): LosangeCheck {
	const colon = text.indexOf(':');
	const points = splitPoints(colon === -1 ? text : text.slice(0, colon));
	const usage = `« ${LOSANGE_DIAGONAL_EXAMPLE} » ou « ${LOSANGE_ANGLE_EXAMPLE} »`;
	if (points.length !== 4 || !points.every((name) => POINT_NAME_REGEX.test(name))) {
		throw new LineError(`losange attend quatre sommets : ${usage}`);
	}
	if (new Set(points).size !== 4) throw new LineError('losange attend quatre sommets différents');
	const [a, b, c, d] = points;
	const name = `losange ${a}${b}${c}${d}`;
	const given = colon === -1 ? '' : text.slice(colon + 1).trim();
	const at = (named: string) => `« losange ${a} ; ${b} ; ${c} ; ${d} : ${named} »`;
	const named = `${at(`${a}${b} = 5 cm ; ${a}${c} = 8 cm`)} ou ${at(`${d}${a}${b} = 60`)}`;
	if (given === '') {
		throw new LineError(`${name} : donner le côté et la diagonale, ou l’angle en ${a} : ${named}`);
	}
	const parts = given.split(';').map((part) => part.trim());
	// Un angle : trois lettres, le sommet A au milieu
	const angle =
		parts.length === 1 ? /^([A-Z])([A-Z])([A-Z])\s*=\s*(\d+)\s*°?$/.exec(parts[0]) : null;
	if (angle) {
		const ends = [angle[1], angle[3]].sort().join('');
		if (angle[2] !== a || ends !== [b, d].sort().join('')) {
			throw new LineError(`${name} : l’angle donné est celui en ${a}, ${at(`${d}${a}${b} = 60`)}`);
		}
		const measure = Number(angle[4]);
		if (measure < ANGLE_MIN || measure > ANGLE_MAX) {
			throw new LineError(`${name} : mesure en degrés entière, de ${ANGLE_MIN} à ${ANGLE_MAX}`);
		}
		return { kind: 'losange', points: [a, b, c, d], construction: { by: 'angle', measure }, line };
	}
	const read = parts.map((part) => /^([A-Z])([A-Z])\s*=\s*(.+)$/.exec(part));
	const is = (match: RegExpExecArray | null, p: string, q: string) =>
		match !== null && [match[1], match[2]].sort().join('') === [p, q].sort().join('');
	const diagonalAt = read.findIndex((match) => is(match, a, c));
	if (read.length !== 2 || diagonalAt === -1 || !is(read[1 - diagonalAt], a, b)) {
		throw new LineError(
			`${name} : donner le côté [${a}${b}] et la diagonale [${a}${c}], ou l’angle en ${a} : ${named}`
		);
	}
	const lengthOf = (match: RegExpExecArray | null) => {
		const length = match ? readLengthText(match[3].trim()) : null;
		if (!length) throw new LineError(`${name} : longueur en cm ou en mm, ${named}`);
		if (!Number.isInteger(length.length) || length.length <= 0) {
			throw new LineError(
				`${name} : une longueur à la règle graduée se donne au millimètre près (3 cm, 3 cm 5 mm ou 35 mm)`
			);
		}
		return length;
	};
	const side = lengthOf(read[1 - diagonalAt]);
	const diagonal = lengthOf(read[diagonalAt]);
	if (2 * side.length <= diagonal.length) {
		throw new LineError(
			`${name} : le côté [${a}${b}] doit être plus long que la moitié de la diagonale [${a}${c}] (sinon les arcs ne se coupent pas)`
		);
	}
	return {
		kind: 'losange',
		points: [a, b, c, d],
		construction: { by: 'diagonale', side, diagonal },
		line
	};
}

/** Les mots de `verifier:` (le segment à mesurer s'écrit `mesure AB`) */
const AUTHOR_CHECK_WORDS = [
	...CONSTRUCTION_CHECK_KINDS.filter(
		(kind) =>
			kind !== 'mesure_segment' &&
			kind !== 'segment_par' &&
			kind !== 'segment_somme' &&
			kind !== 'demidroite_par' &&
			kind !== 'point_sur'
	),
	'demidroite'
];

/** `segment [AC]` (outil n° 45) : deux points nommés, différents */
const SEGMENT_THROUGH_REGEX = /^\[\s*([A-Z][A-Za-z0-9_]*?)\s*([A-Z][A-Za-z0-9_]*)\s*\]$/;

function readSegmentThrough(rest: string, line: number): ConstructionCheck {
	const match = SEGMENT_THROUGH_REGEX.exec(rest.trim());
	if (!match)
		throw new LineError('segment [AC] attend deux points entre crochets : « segment [AC] »');
	if (match[1] === match[2]) {
		throw new LineError(`segment [${match[1]}${match[2]}] : deux points différents`);
	}
	return { kind: 'segment_par', points: [match[1], match[2]], line };
}

const REGION_EXAMPLE = 'colorier disque(O, rayon=3 cm)';
const REGION_WITHIN_EXAMPLE = 'colorier disque(P, rayon=4 cm) dans polygone(A, B, C, D)';
const REGION_RING_EXAMPLE = 'colorier disque(O, rayon=3 cm) sauf disque(O, rayon=2 cm)';
/** `(…)` d'un disque : une parenthèse imbriquée au plus (`rayon=distance(D, E)`) */
const DISC_ARGS = String.raw`(\([^()]*(?:\([^()]*\)[^()]*)?\))`;
/** `disque(…)`, puis `sauf disque(…)` et `dans polygone(…)`, facultatifs, dans cet ordre */
const REGION_REGEX = new RegExp(
	String.raw`^disque${DISC_ARGS}(?:\s+sauf\s+disque${DISC_ARGS})?(?:\s+dans\s+polygone\(([^()]*)\))?$`
);
/** Un polygone a au plus tant de sommets (ligne d'en-tête, pas un script) */
const REGION_MAX_VERTICES = 12;

/** Le cercle d'un disque, de centre donné ; LineError sinon */
function readDisc(args: string, name: string, line: number): CircleCheck {
	const expression = `cercle${args}`;
	if (expression.length > POINT_EXPRESSION_MAX_LENGTH || !centeredCircleOf(expression)) {
		throw new LineError(
			`colorier : disque de centre donné, « disque(O, rayon=3 cm) » ou « disque(O, passant=A) »`
		);
	}
	return { kind: 'cercle', name, expression, line };
}

/**
 * `colorier disque(O, rayon=3 cm)` (outil n° 82) : le disque s'écrit comme un cercle de
 * centre donné (`rayon=4 cm`, `passant=A`, `rayon=distance(D, E)`) ; `sauf disque(…)`
 * en retire un petit disque de même centre (couronne) ; `dans polygone(A, B, C, D)` en
 * garde la partie commune avec un polygone de la figure
 */
function readRegion(rest: string, line: number): RegionCheck {
	const match = REGION_REGEX.exec(rest.trim());
	if (!match) {
		throw new LineError(
			`colorier attend un disque : « ${REGION_EXAMPLE} », « ${REGION_RING_EXAMPLE} » ou « ${REGION_WITHIN_EXAMPLE} »`
		);
	}
	const disc = readDisc(match[1], REGION_DISC_NAME, line);
	const region: RegionCheck = { kind: 'colorier', disc, line };
	if (match[2] !== undefined) {
		const hole = readDisc(match[2], REGION_HOLE_NAME, line);
		const outer = centeredCircleOf(disc.expression) as CenteredCircle;
		const inner = centeredCircleOf(hole.expression) as CenteredCircle;
		if (inner.center !== outer.center) {
			throw new LineError(
				`colorier : les deux disques d’une couronne ont le même centre (${outer.center})`
			);
		}
		if (inner.kind !== outer.kind) {
			throw new LineError(
				'colorier : les deux rayons d’une couronne se donnent de la même façon (deux longueurs, deux « passant= » ou deux « distance(…) »)'
			);
		}
		// Rayons illisibles (NaN) : `regionError` le dit
		if (inner.kind === 'longueur' && outer.kind === 'longueur') {
			if (inner.length >= outer.length) {
				throw new LineError('colorier : le disque retiré (sauf) est plus petit que le disque');
			}
		}
		region.hole = hole;
	}
	if (match[3] === undefined) return region;
	const within = match[3].split(',').map((name) => name.trim());
	if (
		within.length < 3 ||
		within.length > REGION_MAX_VERTICES ||
		!within.every((name) => POINT_NAME_REGEX.test(name))
	) {
		throw new LineError(
			`colorier : polygone de 3 à ${REGION_MAX_VERTICES} sommets nommés, « polygone(A, B, C, D) »`
		);
	}
	if (new Set(within).size !== within.length) {
		throw new LineError('colorier : polygone aux sommets différents');
	}
	return { ...region, within };
}

/** `demidroite [CD)` (outil n° 85) : l'origine, puis le point de passage */
const RAY_THROUGH_REGEX = /^\[\s*([A-Z][A-Za-z0-9_]*?)\s*([A-Z][A-Za-z0-9_]*)\s*\)$/;

function readRayThrough(rest: string, line: number): ConstructionCheck {
	const match = RAY_THROUGH_REGEX.exec(rest.trim());
	if (!match) {
		throw new LineError(
			'demidroite attend son origine et un point de passage : « demidroite [CD) » (origine C, passe par D)'
		);
	}
	if (match[1] === match[2]) {
		throw new LineError(`demidroite [${match[1]}${match[2]}) : deux points différents`);
	}
	return { kind: 'demidroite_par', points: [match[1], match[2]], line };
}

const STRAIGHT_REF = String.raw`([(\[])\s*([A-Z][A-Za-z0-9_]*?)\s*([A-Z][A-Za-z0-9_]*)\s*([)\]])`;
/** `point F sur (AB) hors de [AB]` (outil n° 85) : « hors de … » facultatif */
const POINT_ON_REGEX = new RegExp(
	`^([A-Za-z][A-Za-z0-9_']*)\\s+sur\\s+${STRAIGHT_REF}(?:\\s+hors\\s+de\\s+${STRAIGHT_REF})?$`
);
/** `point F sur …` : la vérification d'un point sous condition, même mal écrite */
const POINT_ON_START_REGEX = /^[A-Za-z][A-Za-z0-9_']*\s+sur\b/;
const POINT_ON_EXAMPLE = 'point F sur (AB) hors de [AB]';

/** `(AB)`, `[AB]`, `[AB)` ; `(AB]` n'existe pas */
function straightRefOf(open: string, a: string, b: string, close: string): StraightRef {
	if (open === '(' && close === ']') {
		throw new LineError(`(${a}${b}] n’existe pas : écrire (${a}${b}), [${a}${b}] ou [${a}${b})`);
	}
	if (a === b) throw new LineError(`${open}${a}${b}${close} : deux points différents`);
	const kind = open === '(' ? 'droite' : close === ']' ? 'segment' : 'demidroite';
	return { kind, points: [a, b] };
}

function readPointOn(rest: string, line: number): ConstructionCheck {
	const match = POINT_ON_REGEX.exec(rest.trim());
	if (!match) {
		throw new LineError(
			`un point sous condition s’écrit « ${POINT_ON_EXAMPLE} » : sur une droite (AB), un segment [AB] ou une demi-droite [AB), et « hors de … » facultatif`
		);
	}
	const on = straightRefOf(match[2], match[3], match[4], match[5]);
	const off = match[6] ? straightRefOf(match[6], match[7], match[8], match[9]) : undefined;
	return { kind: 'point_sur', name: match[1], on, ...(off && { off }), line };
}

const ARC_EXAMPLE = 'arc(A, O, B)';
const ARC_NAME = "([A-Za-z][A-Za-z0-9_']*)";
/** `arc(A, O, B)` : trois points nommés, le centre au milieu (outil n° 84) */
const ARC_REGEX = new RegExp(
	`^arc\\(\\s*${ARC_NAME}\\s*,\\s*${ARC_NAME}\\s*,\\s*${ARC_NAME}\\s*\\)$`
);
/** `arc(…` ou `arc …` : la vérification d'un arc, même mal écrite */
const ARC_START_REGEX = /^arc\b/;

/**
 * `arc(A, O, B)` (outil n° 84) : centre O, de A à B dans le sens trigonométrique ;
 * trois noms, A et B différents, O différent des deux (le reste, OA = OB, se vérifie
 * sur la figure : `assertArcs`)
 */
function readArc(value: string, line: number): ConstructionCheck {
	const match = ARC_REGEX.exec(value.trim());
	if (!match) {
		throw new LineError(
			`arc attend trois points, le centre au milieu : « ${ARC_EXAMPLE} » (centre O, de A à B dans le sens inverse des aiguilles d’une montre)`
		);
	}
	const points: [string, string, string] = [match[1], match[2], match[3]];
	const [a, o, b] = points;
	if (a === b) {
		throw new LineError(
			`${arcText(points)} : les deux extrémités doivent être différentes (le cercle entier : « verifier: cercle c = cercle(${o}, passant=${a}) »)`
		);
	}
	if (o === a || o === b) {
		throw new LineError(`${arcText(points)} : le centre ${o} doit être différent des extrémités`);
	}
	return { kind: 'arc', points, line };
}

const CODES_EXAMPLE = 'codes AB = AC ; angle droit A';
/** Un côté : deux sommets d'une lettre, crochets admis (`AB`, `[AB]`) */
const CODES_SIDE_REGEX = /^\[?\s*([A-Z])\s*([A-Z])\s*\]?$/;
/** Un angle : son sommet (`B`, `en B`) ou trois lettres, le sommet au milieu (`AHB`, outil n° 92) */
const CODES_RIGHT_ANGLE_REGEX = /^angle\s+droit\s+(?:en\s+([A-Z])|([A-Z]{3}|[A-Z]))$/;
/** Un angle d'une égalité d'angles (outil n° 91) : `angle B`, `angle en B` */
const CODES_ANGLE_REGEX = /^angle\s+(?:en\s+([A-Z])|([A-Z]{3}|[A-Z]))$/;
/** Outil n° 94 : `codes symetrique A ; B par d`, seul sur la ligne */
const CODES_SYMMETRY_REGEX = /^sym[eé]trique\s+(.+?)\s+par\s+(\S+)$/;
const CODES_SYMMETRY_START_REGEX = /^sym[eé]trique\b/;
const CODES_SYMMETRY_EXAMPLE = 'codes symetrique A ; B par d';
/** 1, 2 ou 3 traits (ou arcs) : trois égalités de côtés, et trois d'angles, au plus */
const CODES_MAX_GROUPS = 3;
/** Les outils de l'outil n° 86 : rien d'autre dans la palette */
const CODES_TOOLS: readonly ConstructionTool[] = ['noms', 'codes'];

/**
 * `codes AB = AC ; angle droit A` (outil n° 86) : des faits séparés par `;`, une égalité
 * de côtés (deux au moins, `AB = AC = BC`), une égalité d'angles (outil n° 91,
 * `angle B = angle C`) ou un angle droit ; chaque côté et chaque angle dans un seul groupe. Le reste (côtés tracés, faits vrais sur le dessin) se
 * vérifie sur la figure : `assertCodes`.
 */
/**
 * L'angle lu (`B` ou `AHB`) et sa clé (`AHB` et `BHA` : le même angle) ; erreur si les trois
 * lettres ne disent pas un angle (sommet répété)
 */
function codesAngle(match: RegExpExecArray): { angle: string; key: string } {
	const angle = match[1] ?? match[2];
	if (angle.length === 1) return { angle, key: angle };
	const [p, v, q] = angle;
	if (p === v || q === v || p === q) {
		throw new LineError(
			`codes : « ${angle} » n’est pas un angle ; trois sommets différents, celui de l’angle au milieu (« angle droit AHB »)`
		);
	}
	return { angle, key: `${v}|${[p, q].sort().join('')}` };
}

/**
 * `codes symetrique A ; B par d` (outil n° 94) : un à trois points d'une lettre, différents,
 * et l'axe ; le reste (A' et [AA'] tracés, A' symétrique de A) se vérifie sur la figure
 */
function readCodesSymmetry(rest: string, line: number): CodesCheck {
	const match = CODES_SYMMETRY_REGEX.exec(rest);
	if (!match || !POINT_NAME_REGEX.test(match[2])) {
		throw new LineError(
			`codes : la symétrie se code seule sur la ligne, avec son axe : « ${CODES_SYMMETRY_EXAMPLE} »`
		);
	}
	const points = match[1].split(';').map((point) => point.trim());
	if (!points.every((point) => /^[A-Z]$/.test(point))) {
		throw new LineError(
			`codes : les points d’une symétrie s’appellent d’une lettre (leur image a un prime) : « ${CODES_SYMMETRY_EXAMPLE} »`
		);
	}
	if (new Set(points).size !== points.length) {
		throw new LineError('codes : un point de la symétrie est écrit deux fois');
	}
	if (points.length > CODES_MAX_GROUPS) {
		throw new LineError(
			`codes : ${CODES_MAX_GROUPS} points au plus (1, 2 ou 3 traits pour les distinguer)`
		);
	}
	return {
		kind: 'codes',
		equal: [],
		equalAngles: [],
		rightAngles: [],
		symmetric: { points, by: match[2] },
		line
	};
}

function readCodes(rest: string, line: number): CodesCheck {
	if (CODES_SYMMETRY_START_REGEX.test(rest.trim())) return readCodesSymmetry(rest.trim(), line);
	const facts = rest
		.split(';')
		.map((fact) => fact.trim())
		.filter((fact) => fact !== '');
	if (facts.length === 0) {
		throw new LineError(`codes attend les faits de l’énoncé : « ${CODES_EXAMPLE} »`);
	}
	const equal: [string, string][][] = [];
	const equalAngles: string[][] = [];
	const rightAngles: string[] = [];
	const seenSides = new Set<string>();
	const seenAngles = new Set<string>();
	const rightKeys = new Set<string>();
	for (const fact of facts) {
		// Outil n° 94 : la symétrie ne se mêle pas aux autres faits (phase 0, Q3)
		if (CODES_SYMMETRY_START_REGEX.test(fact)) {
			throw new LineError(
				`codes : la symétrie se code seule sur la ligne : « ${CODES_SYMMETRY_EXAMPLE} », sans autre fait`
			);
		}
		const right = CODES_RIGHT_ANGLE_REGEX.exec(fact);
		if (right) {
			const { angle, key } = codesAngle(right);
			if (rightKeys.has(key)) {
				throw new LineError(`codes : angle droit ${angle} écrit deux fois`);
			}
			rightKeys.add(key);
			rightAngles.push(angle);
			continue;
		}
		const parts = fact.split('=').map((part) => part.trim());
		// Angles de même mesure (outil n° 91) : `angle B = angle C`
		if (parts.some((part) => part.startsWith('angle'))) {
			const angles = parts.map((part) => CODES_ANGLE_REGEX.exec(part));
			if (parts.length < 2 || angles.some((angle) => angle === null)) {
				throw new LineError(
					`codes : « ${fact} » illisible ; écrire des angles égaux (« angle B = angle C »), des côtés égaux (« AB = AC ») ou un angle droit (« angle droit A »)`
				);
			}
			const group: string[] = [];
			for (const angle of angles) {
				if (!angle) continue;
				const read = codesAngle(angle);
				if (seenAngles.has(read.key)) {
					throw new LineError(
						`codes : l’angle ${read.angle} est écrit deux fois ; tous les angles égaux vont dans une seule égalité (« angle A = angle B = angle C »)`
					);
				}
				seenAngles.add(read.key);
				group.push(read.angle);
			}
			equalAngles.push(group);
			continue;
		}
		const sides = parts.map((part) => CODES_SIDE_REGEX.exec(part));
		if (parts.length < 2 || sides.some((side) => side === null)) {
			throw new LineError(
				`codes : « ${fact} » illisible ; écrire des côtés égaux (« AB = AC ») ou un angle droit (« angle droit A ») : « ${CODES_EXAMPLE} »`
			);
		}
		const group: [string, string][] = [];
		for (const side of sides) {
			if (!side) continue;
			const [a, b] = [side[1], side[2]];
			if (a === b) throw new LineError(`codes : le côté ${a}${b} a deux fois le même sommet`);
			const key = [a, b].sort().join('');
			if (seenSides.has(key)) {
				throw new LineError(
					`codes : le côté ${a}${b} est écrit deux fois ; tous les côtés égaux vont dans une seule égalité (« AB = AC = BC »)`
				);
			}
			seenSides.add(key);
			group.push([a, b]);
		}
		equal.push(group);
	}
	if (equal.length > CODES_MAX_GROUPS) {
		throw new LineError(
			`codes : ${CODES_MAX_GROUPS} égalités au plus (1, 2 ou 3 traits pour les distinguer)`
		);
	}
	// Un coin porte un seul code : le carré, ou des arcs (phase 0 du n° 91, Q1)
	const both = rightAngles.find((_, i) => seenAngles.has([...rightKeys][i]));
	if (both) {
		throw new LineError(
			`codes : l’angle ${both} est droit (petit carré) ; il ne va pas aussi dans une égalité d’angles (petits arcs)`
		);
	}
	if (equalAngles.length > CODES_MAX_GROUPS) {
		throw new LineError(
			`codes : ${CODES_MAX_GROUPS} égalités d’angles au plus (1, 2 ou 3 arcs pour les distinguer)`
		);
	}
	return { kind: 'codes', equal, equalAngles, rightAngles, line };
}

/** Outil n° 86 : seul dans la figure, une seule ligne, palette Noms · Codes */
function codesError(check: CodesCheck, spec: ConstructionSpec): string | null {
	const name = codesText(check);
	if (spec.checks.some((c) => c.kind !== 'codes')) {
		return `${name} : les codes ne se mêlent pas à d’autres vérifications`;
	}
	if (spec.checks.find((c) => c.kind === 'codes') !== check) {
		return 'codes écrit deux fois : tous les faits vont sur une seule ligne, séparés par « ; »';
	}
	const other = spec.tools.find((t) => !CODES_TOOLS.includes(t));
	if (other) return `${name} : outil ${other} hors de la palette (${CODES_TOOLS.join(', ')})`;
	// Outil n° 94 : A et A' sont nommés sur la figure, l'élève code seulement
	if (check.symmetric && spec.tools.includes('noms')) {
		return `${name} : outil noms hors de la palette d’une symétrie (les noms sont donnés ; outils: codes)`;
	}
	return null;
}

const PAVE_EXAMPLE = 'pave A ; B ; C ; D ; E';

/**
 * `pave A ; B ; C ; D ; E` ou `pave A ; B ; C ; D ; E ; F ; G ; H` (outil n° 102) : la
 * face de devant, le bout de la fuyante, puis les noms des sommets du fond
 */
function readPave(rest: string, line: number): PaveCheck {
	const points = splitPoints(rest);
	if (
		(points.length !== 5 && points.length !== 8) ||
		!points.every((name) => POINT_NAME_REGEX.test(name))
	) {
		throw new LineError(
			`pave attend cinq sommets (la face de devant ABCD, puis le bout de la fuyante [AE]) : « ${PAVE_EXAMPLE} », ou huit pour nommer ceux du fond : « ${PAVE_EXAMPLE} ; F ; G ; H »`
		);
	}
	if (new Set(points).size !== points.length)
		throw new LineError('pave attend des sommets différents');
	const [a, b, c, d, e, f, g, h] = points;
	return {
		kind: 'pave',
		points: [a, b, c, d, e],
		...(f !== undefined && { back: [f, g, h] as [string, string, string] }),
		line
	};
}

/** Outil n° 102 : seul dans la figure, sur quadrillage, au segment seul */
function paveError(spec: ConstructionSpec, grid: boolean): string | null {
	if (spec.checks.length > 1) {
		return 'pave : une perspective à compléter ne se mêle pas à d’autres vérifications';
	}
	if (!grid) return 'pave : la perspective se complète sur quadrillage (ajouter « grille: 1 »)';
	const other = spec.tools.find((t) => t !== 'segment');
	if (other) return `pave : outil ${other} hors de la palette (segment)`;
	return null;
}

const REGULAR_EXAMPLES =
	'« regulier 4 sur A ; B » (de côté [AB]) ou « regulier 6 dans O ; A » (centre, sommet)';
const REGULAR_REGEX = /^(\d{1,3})\s+(sur|dans)\s+(.+)$/;

/** `regulier 4 sur A ; B`, `regulier 6 dans O ; A` (chantier `epures-achras`, lot 3) */
function readRegular(text: string, line: number): RegularCheck {
	const match = REGULAR_REGEX.exec(text.trim());
	const points = match ? splitPoints(match[3]) : [];
	if (!match || points.length !== 2 || !points.every((name) => POINT_NAME_REGEX.test(name))) {
		throw new LineError(`regulier s’écrit ${REGULAR_EXAMPLES}`);
	}
	const sides = REGULAR_SIDES.find((n) => n === Number(match[1]));
	if (!sides) throw new LineError(`regulier : un polygone de 3, 4 ou 6 côtés (${match[1]} écrit)`);
	const [first, second] = points;
	if (first === second) throw new LineError('regulier attend deux points différents');
	const by = match[2] === 'sur' ? 'cote' : 'centre';
	return { kind: 'regulier', sides, by, points: [first, second], line };
}

function readCheck(value: string, line: number): ConstructionCheck {
	if (ARC_START_REGEX.test(value.trim())) return readArc(value, line);
	const [rawWord = '', ...rest] = value.split(/\s+/);
	// `symétrique` accentué, comme `vérifier:`
	const word = rawWord.toLowerCase() === 'symétrique' ? 'symetrique' : rawWord;
	if (word === 'symetrique') return readSymetrique(rest.join(' '), line);
	if (word === 'translation') return readTranslation(rest.join(' '), line);
	if (word === 'codes') return readCodes(rest.join(' '), line);
	if (word === 'triangle') return readTriangle(rest.join(' '), line);
	if (word === 'angle') return readAngle(rest.join(' '), line);
	if (word === 'mesure') return readMeasure(rest.join(' '), line);
	if (word === 'colorier') return readRegion(rest.join(' '), line);
	if (word === 'pave' || word === 'pavé') return readPave(rest.join(' '), line);
	if (word === 'segment') {
		const text = rest.join(' ');
		return text.trim().startsWith('[')
			? readSegmentThrough(text, line)
			: readSegmentLength(text, line);
	}
	if (word === 'demidroite') return readRayThrough(rest.join(' '), line);
	if (word === 'point' && POINT_ON_START_REGEX.test(rest.join(' '))) {
		return readPointOn(rest.join(' '), line);
	}
	if (word === 'mesure_segment') {
		throw new LineError(`pour mesurer un segment, écrire « ${SEGMENT_MEASURE_EXAMPLE} »`);
	}
	if (word === 'losange') return readLosange(rest.join(' '), line);
	if (word === 'regulier') return readRegular(rest.join(' '), line);
	if (word === 'carre' || word === 'rectangle') {
		const ruled = readRuledPolygon(word, rest.join(' '), line);
		if (ruled) return ruled;
	}
	if (word === 'point' || word === 'droite' || word === 'cercle') {
		return readNamed(word, rest.join(' '), line);
	}
	if (!(CONSTRUCTION_CHECK_KINDS as readonly string[]).includes(word)) {
		throw new LineError(`vérification « ${word} » inconnue (${AUTHOR_CHECK_WORDS.join(', ')})`);
	}
	const kind = word as Exclude<ConstructionCheckKind, NamedKind>;
	const { count, example, word: countWord } = CHECK_ARITY[kind];
	const points = splitPoints(rest.join(' '));
	if (points.length !== count || !points.every((name) => POINT_NAME_REGEX.test(name))) {
		// PR 6 de `regle-graduee` : la forme du papier uni, à quatre sommets
		const plain =
			kind === 'carre'
				? ` (sur papier uni : « ${RULED_SQUARE_EXAMPLE} »)`
				: kind === 'rectangle'
					? ` (sur papier uni : « ${RULED_RECTANGLE_EXAMPLE} »)`
					: '';
		throw new LineError(`${kind} attend ${countWord} points : « ${example} »${plain}`);
	}
	if (new Set(points).size !== count) {
		throw new LineError(`${kind} attend ${countWord} points différents`);
	}
	if (kind === 'rectangle') {
		return { kind, points: [points[0], points[1], points[2]], line };
	}
	// `carre` désigne aussi le carré coté (PR 6) : le discriminant seul ne suffit plus au typage
	if (kind === 'carre') return { kind, points: [points[0], points[1]], line };
	return { kind, points: [points[0], points[1]], line };
}

const RULER_CIRCLE_EXAMPLE = 'cercle c = cercle(O, rayon=4 cm)';

/**
 * `cercle c = cercle(O, rayon=4 cm)` (chantier `regle-graduee`, PR 3) : longueur au
 * mm près, plus de 0 ; papier uni ; palette Règle graduée · Compas, rien d'autre
 * (un segment ou un Report serait jugé comme une réponse forgée). Le cercle
 * ne se mêle qu'à d'autres cercles (règle des lots 3 et 3b).
 */
function rulerCircleError(
	check: Extract<ConstructionCheck, { kind: 'cercle' }>,
	spec: ConstructionSpec,
	grid: boolean
): string | null {
	const centered = centeredCircleOf(check.expression);
	if (centered?.kind !== 'longueur') return null;
	const label = `cercle ${check.name}`;
	if (Number.isNaN(centered.length)) {
		return `${label} : rayon au millimètre près (3,5 cm, 3 cm 5 mm ou 35 mm)`;
	}
	if (centered.length <= 0) return `${label} : rayon plus grand que 0`;
	if (spec.checks.some((c) => c.kind !== 'cercle')) {
		return `${label} : un cercle à construire ne se mêle pas à d’autres vérifications`;
	}
	const first = spec.checks.find((c) => c.kind === 'cercle' && c.name === check.name);
	if (first !== check) return `deux cercles nommés ${check.name.replace("'", '’')}`;
	const allowed: ConstructionTool[] = ['regle', 'compas'];
	const other = spec.tools.find((t) => !allowed.includes(t));
	if (other) return `${label} : outil ${other} hors de la palette (${allowed.join(', ')})`;
	if (!spec.tools.includes('regle') || !spec.tools.includes('compas')) {
		return `${label} : le rayon se prend à la règle graduée, puis au compas (outils: ${allowed.join(', ')})`;
	}
	if (grid) {
		return `${label} : la règle graduée sert sur papier uni (sur quadrillage, le carreau fait l’unité) ; retirer « grille: » (ou écrire « grille: non »)`;
	}
	return null;
}

/**
 * Carré / rectangle coté (PR 6 de `regle-graduee`) : seul dans la figure, papier
 * uni, palette Segment · Équerre · Règle graduée exactement (Q13 : l'angle droit à
 * l'équerre)
 */
function ruledPolygonError(
	check: RuledPolygonCheck,
	spec: ConstructionSpec,
	grid: boolean
): string | null {
	const name = `${check.kind === 'carre' ? 'carré' : 'rectangle'} ${check.points.join('')}`;
	if (spec.checks.length > 1) {
		return `${name} : un carré ou un rectangle coté ne se mêle pas à d’autres vérifications`;
	}
	if (grid) {
		return `${name} : la règle graduée sert sur papier uni (sur quadrillage : « carre A ; B » ou « rectangle A ; B ; C ») ; retirer « grille: » (ou écrire « grille: non »)`;
	}
	const other = spec.tools.find((t) => !RULED_POLYGON_TOOLS.includes(t));
	if (other)
		return `${name} : outil ${other} hors de la palette (${RULED_POLYGON_TOOLS.join(', ')})`;
	const labels: Record<string, string> = {
		segment: 'le segment',
		equerre: 'l’équerre',
		regle: 'la règle graduée'
	};
	const missing = RULED_POLYGON_TOOLS.find((t) => !spec.tools.includes(t));
	if (missing) {
		return `${name} : il faut ${labels[missing]} (outils: ${RULED_POLYGON_TOOLS.join(', ')})`;
	}
	return null;
}

/**
 * Rectangle sans équerre : seul dans la figure, papier uni, palette Segment ·
 * Compas · Règle graduée exactement (décision 2)
 */
function diagonalRectangleError(
	check: DiagonalRectangleCheck,
	spec: ConstructionSpec,
	grid: boolean
): string | null {
	const name = `rectangle ${check.points.join('')}`;
	if (spec.checks.length > 1) {
		return `${name} : un rectangle sans équerre ne se mêle pas à d’autres vérifications`;
	}
	if (grid) {
		return `${name} : le rectangle sans équerre se construit sur papier uni ; retirer « grille: » (ou écrire « grille: non »)`;
	}
	const palette = DIAGONAL_RECTANGLE_TOOLS.join(', ');
	const other = spec.tools.find((t) => !DIAGONAL_RECTANGLE_TOOLS.includes(t));
	if (other) return `${name} : outil ${other} hors de la palette (${palette})`;
	const labels: Record<string, string> = {
		segment: 'le segment',
		compas: 'le compas',
		regle: 'la règle graduée'
	};
	const missing = DIAGONAL_RECTANGLE_TOOLS.find((t) => !spec.tools.includes(t));
	if (missing) return `${name} : il faut ${labels[missing]} (outils: ${palette})`;
	return null;
}

/**
 * Losange à construire (outil n° 106) : seul dans la figure, papier uni, palette
 * exactement celle de sa construction (`losangeTools`, Q5 de la phase 0)
 */
function losangeError(check: LosangeCheck, spec: ConstructionSpec, grid: boolean): string | null {
	const name = `losange ${check.points.join('')}`;
	if (spec.checks.length > 1) {
		return `${name} : un losange à construire ne se mêle pas à d’autres vérifications`;
	}
	if (grid) {
		return `${name} : le losange se construit sur papier uni ; retirer « grille: » (ou écrire « grille: non »)`;
	}
	const tools = losangeTools(check);
	const palette = tools.join(', ');
	const other = spec.tools.find((t) => !tools.includes(t));
	if (other) return `${name} : outil ${other} hors de la palette (${palette})`;
	const labels: Record<string, string> = {
		segment: 'le segment',
		rapporteur: 'le rapporteur',
		compas: 'le compas',
		regle: 'la règle graduée'
	};
	const missing = tools.find((t) => !spec.tools.includes(t));
	if (missing) return `${name} : il faut ${labels[missing]} (outils: ${palette})`;
	return null;
}

/**
 * Une vérification qui ne va pas avec les autres : son outil n'est pas celui
 * de la figure, ou c'est un second carré / rectangle (le juge compte les
 * segments en trop sur UN polygone).
 */
/**
 * Région à colorier (outil n° 82) : seule dans la figure ; palette exactement celle de
 * son cercle plus le pot de peinture ; rayon en cm : au mm près, papier uni (la règle graduée)
 */
function regionError(check: RegionCheck, spec: ConstructionSpec, grid: boolean): string | null {
	if (spec.checks.length > 1) {
		return 'colorier : une région à colorier ne se mêle pas à d’autres vérifications';
	}
	for (const circle of regionCircles(check)) {
		const centered = centeredCircleOf(circle.expression);
		if (centered?.kind !== 'longueur') continue;
		if (Number.isNaN(centered.length)) {
			return 'colorier : rayon au millimètre près (3,5 cm, 3 cm 5 mm ou 35 mm)';
		}
		if (centered.length <= 0) return 'colorier : rayon plus grand que 0';
		if (grid) {
			return 'colorier : le rayon se prend à la règle graduée, sur papier uni ; retirer « grille: » (ou écrire « grille: non »)';
		}
	}
	const allowed = regionTools(check);
	const other = spec.tools.find((t) => !allowed.includes(t));
	if (other) return `colorier : outil ${other} hors de la palette (${allowed.join(', ')})`;
	const missing = allowed.find((t) => !spec.tools.includes(t));
	if (missing) return `colorier : il faut l’outil ${missing} (outils: ${allowed.join(', ')})`;
	return null;
}

/**
 * Outil n° 97 : une mesure dans une figure qui a d'autres vérifications, seulement
 * après un seul triangle à construire, sur papier uni, trois au plus, avec l'outil qui
 * la lit ; undefined si les autres vérifications sont des mesures (la mesure seule garde
 * ses règles d'avant)
 */
function measureAfterTriangleError(
	check: FigureMeasureCheck,
	spec: ConstructionSpec,
	grid: boolean
): string | null | undefined {
	const others = spec.checks.filter((c) => !isFigureMeasureCheck(c));
	if (others.length === 0) return undefined;
	const name = measureText(check);
	const triangle = others.find((c) => c.kind === 'triangle');
	if (!triangle) {
		return `${name} : une mesure ne se mêle pas à d’autres vérifications, sauf après un triangle à construire (« verifier: ${TRIANGLE_MEASURE_EXAMPLE} »)`;
	}
	if (others.length > 1) {
		return `${name} : une seule construction avant les mesures (un triangle à construire)`;
	}
	if (triangle.model) {
		return `${name} : on mesure un triangle à construire, pas un triangle à reproduire`;
	}
	if (spec.checks.indexOf(check) < spec.checks.indexOf(triangle)) {
		return `${name} : écrire les mesures après le triangle (« verifier: ${TRIANGLE_MEASURE_EXAMPLE} »)`;
	}
	const rank = spec.checks.filter(isFigureMeasureCheck).indexOf(check);
	if (rank >= TRIANGLE_MEASURES_MAX) {
		return `${name} : ${TRIANGLE_MEASURES_MAX} mesures au plus après le triangle`;
	}
	if (check.kind === 'mesure' && check.posed) {
		return `${name}, rapporteur posé : après un triangle, l’élève pose le rapporteur lui-même ; écrire « ${name} »`;
	}
	if (grid) {
		return check.kind === 'mesure_segment'
			? `${name} : la règle graduée sert sur papier uni (sur quadrillage, le carreau fait l’unité) ; retirer « grille: » (ou écrire « grille: non »)`
			: `${name} : l’angle se mesure sur papier uni ; retirer « grille: » (ou écrire « grille: non »)`;
	}
	if (check.kind === 'mesure_segment' && !spec.tools.includes('regle')) {
		return `${name} : la longueur se lit à la règle graduée (ajouter regle à outils:)`;
	}
	if (check.kind === 'mesure' && !spec.tools.includes('rapporteur')) {
		return `${name} : l’angle se lit au rapporteur (ajouter rapporteur à outils:)`;
	}
	return null;
}

function coherenceError(
	check: ConstructionCheck,
	spec: ConstructionSpec,
	grid: boolean
): string | null {
	// Outil n° 86 : ses propres règles (seul, palette Noms · Codes) ; ces deux outils ne
	// servent à rien d'autre
	if (check.kind === 'codes') return codesError(check, spec);
	const codesTool = spec.tools.find((t) => CODES_TOOLS.includes(t));
	if (codesTool) {
		return `l’outil ${codesTool} ne sert qu’à poser des codes ou des noms (« verifier: ${CODES_EXAMPLE} ») ; le retirer de outils:`;
	}
	if (check.kind === 'colorier') return regionError(check, spec, grid);
	if (check.kind === 'pave') return paveError(spec, grid);
	// Chantier `epures-achras`, lot 3 : ses règles sont celles de l'épure (`epureErrors`)
	if (check.kind === 'regulier') {
		return spec.epure
			? null
			: 'regulier ne se demande que dans une épure : ajouter « gestes: » et la solution (« tracer: »)';
	}
	if (check.kind === 'translation') return translationError(spec, grid);
	// Outil n° 97 : une mesure après un triangle a ses propres règles
	if (isFigureMeasureCheck(check)) {
		const message = measureAfterTriangleError(check, spec, grid);
		if (message !== undefined) return message;
	}
	// … et le triangle suivi de mesures : leur règle graduée, leur rapporteur
	const measures = check.kind === 'triangle' ? (triangleMeasuresOf(spec)?.measures ?? []) : [];
	const tool = CHECK_TOOL[check.kind];
	// Lot 5 (§ 16) : le rapporteur ne sert qu'à l'angle (ses repères construisent des points) ;
	// lot 6 (§ 19) : ou à le mesurer
	// lot 7 (§ 21) : ou à un triangle dont un angle est donné
	// lot 9 (§ 25) : ou à une bissectrice (si le prof l'ajoute à outils:)
	const protractorAllowed =
		check.kind === 'angle' ||
		check.kind === 'mesure' ||
		(check.kind === 'triangle' && check.angles.length > 0 && !rightAngleOf(check)) ||
		measures.some((m) => m.kind === 'mesure') ||
		(check.kind === 'droite' && bissectriceOf(check.expression) !== null) ||
		// Outil n° 71a : ou à l'image d'un point par une rotation, sur papier uni ; la palette se
		// déduit sur toute la figure (revue : une rotation et un symétrique ensemble)
		(check.kind === 'point' &&
			!grid &&
			spec.checks.some((c) => c.kind === 'point' && rotationOf(c.expression) !== null));
	// Chantier `regle-graduee` (ADR 0036) : la règle graduée ne sert qu'au segment de longueur
	// donnée, au cercle de rayon donné en cm (PR 3) et au triangle coté en cm (PR 4, rectangle ;
	// chantier `triangle-cote-cm`, quelconque)
	const rulerCircle =
		check.kind === 'cercle' && centeredCircleOf(check.expression)?.kind === 'longueur';
	const rulerTriangle =
		check.kind === 'triangle' &&
		(check.lengths.some(isRuledLength) || measures.some((m) => m.kind === 'mesure_segment'));
	// … et au milieu marqué sur la règle (outil n° 38) : médiatrice ou milieu, papier uni
	const rulerMidpoint = rulerMidpointOf(check) !== null && spec.tools.includes('regle');
	// … et à l'image d'un point par une homothétie, sur papier uni (outil n° 71b) ; la palette
	// se déduit sur toute la figure, comme le rapporteur d'une rotation
	const rulerHomothety =
		check.kind === 'point' &&
		!grid &&
		spec.checks.some((c) => c.kind === 'point' && homothetyOf(c.expression) !== null);
	// Revue de 71b : `outils:` écrit sans l'instrument de la transformation = question impossible
	if (check.kind === 'point' && !grid) {
		if (homothetyOf(check.expression) && !spec.tools.includes('regle')) {
			return `point ${check.name.replace(/'/g, '’')} : l’image par une homothétie se marque à la règle graduée sur papier uni ; ajouter regle à outils:`;
		}
		const rotation = rotationOf(check.expression);
		if (rotation && Math.abs(rotation.angle) !== 180 && !spec.tools.includes('rapporteur')) {
			return `point ${check.name.replace(/'/g, '’')} : l’image par une rotation se construit au rapporteur sur papier uni ; ajouter rapporteur à outils:`;
		}
		// Outil n° 71c : la translation, par deux reports (parallélogramme)
		if (translationOf(check.expression) && !spec.tools.includes('report')) {
			return `point ${check.name.replace(/'/g, '’')} : l’image par une translation se construit par deux reports sur papier uni ; ajouter report à outils:`;
		}
	}
	if (rulerMidpoint && grid && (check.kind === 'droite' || check.kind === 'point')) {
		return `${check.kind} ${check.name} : le milieu se marque à la règle graduée sur papier uni (sur quadrillage, on compte les carreaux) ; retirer regle de outils: (ou retirer « grille: »)`;
	}
	// … et au carré / rectangle coté (PR 6), qui a ses propres règles ci-dessous
	if (isRuledPolygonCheck(check)) return ruledPolygonError(check, spec, grid);
	// … et au rectangle sans équerre (chantier `rectangle-sans-equerre`)
	if (isDiagonalRectangleCheck(check)) return diagonalRectangleError(check, spec, grid);
	// … et au losange à construire (outil n° 106)
	if (check.kind === 'losange') return losangeError(check, spec, grid);
	// Outil n° 83 : reports bout à bout, ses propres règles (palette, papier uni)
	if (check.kind === 'segment_somme') return segmentSumError(check, spec, grid);
	// … et à mesurer un segment (n° 26)
	if (
		check.kind !== 'segment' &&
		check.kind !== 'mesure_segment' &&
		!rulerCircle &&
		!rulerTriangle &&
		!rulerMidpoint &&
		!rulerHomothety &&
		spec.tools.includes('regle')
	) {
		return `la règle graduée ne sert qu’à tracer un segment de longueur donnée (« verifier: ${SEGMENT_EXAMPLE} »), un cercle de rayon donné (« verifier: ${RULER_CIRCLE_EXAMPLE} »), un triangle coté en cm (« verifier: ${RULER_TRIANGLE_EXAMPLE} »), à mesurer un segment (« verifier: ${SEGMENT_MEASURE_EXAMPLE} ») ou à placer l’image d’un point par une homothétie sur papier uni (« verifier: point A' = homothetie(A, centre=O, rapport=1.5) ») ; la retirer de outils:`;
	}
	if (!protractorAllowed && spec.tools.includes('rapporteur')) {
		return `le rapporteur ne sert qu’à construire un angle (« verifier: ${ANGLE_EXAMPLE} »), à le mesurer (« verifier: ${MEASURE_EXAMPLE} ») à construire un triangle dont un angle est donné (« verifier: ${TRIANGLE_ANGLES_EXAMPLE} ») une bissectrice (« verifier: droite d = bissectrice(A, O, B) ») ou l’image d’un point par une rotation sur papier uni (« verifier: point A' = rotation(A, centre=O, angle=50) ») ; le retirer de outils:`;
	}
	if (!spec.tools.includes(tool))
		return check.kind === 'point'
			? 'point se place avec l’outil point (outils: point)'
			: `${check.kind} se trace avec l’outil ${tool} (outils: ${tool})`;
	if (check.kind === 'segment') {
		// ADR 0036 : seul dans la figure, papier uni, règle graduée et segment
		const name = `${check.point}${check.end}`;
		if (spec.checks.length > 1) {
			return `segment ${name} : un segment de longueur donnée ne se mêle pas à d’autres vérifications`;
		}
		const allowed = PLAIN_PAPER_TOOLS.segment ?? [];
		const other = spec.tools.find((t) => !allowed.includes(t));
		if (other) return `segment ${name} : outil ${other} hors de la palette (${allowed.join(', ')})`;
		if (!spec.tools.includes('segment')) {
			return `segment ${name} : le segment se trace avec l’outil segment, le long de la règle (outils: ${allowed.join(', ')})`;
		}
		if (grid) {
			return `segment ${name} : la règle graduée sert sur papier uni (sur quadrillage, le carreau fait l’unité) ; retirer « grille: » (ou écrire « grille: non »)`;
		}
	} else if (check.kind === 'angle') {
		// Lot 5 (§ 16) : seul dans la figure, papier uni, rapporteur et segment
		const name = `${check.points[0]}${check.points[1]}${check.side}`;
		if (spec.checks.length > 1) {
			return `angle ${name} : un angle à construire ne se mêle pas à d’autres vérifications`;
		}
		const allowed = PLAIN_PAPER_TOOLS.angle ?? [];
		const other = spec.tools.find((t) => !allowed.includes(t));
		if (other) return `angle ${name} : outil ${other} hors de la palette (${allowed.join(', ')})`;
		if (!spec.tools.includes('segment')) {
			return `angle ${name} : le côté se trace au segment (outils: ${allowed.join(', ')})`;
		}
		if (grid) {
			return `angle ${name} : l’angle se construit sur papier uni ; retirer « grille: » (ou écrire « grille: non »)`;
		}
	} else if (check.kind === 'mesure_segment') {
		// N° 26 : seul dans la figure, papier uni, la règle graduée seule
		const name = check.points.join('');
		if (spec.checks.length > 1) {
			return `mesure ${name} : un segment à mesurer ne se mêle pas à d’autres vérifications`;
		}
		const other = spec.tools.find((t) => t !== 'regle');
		if (other) return `mesure ${name} : outil ${other} hors de la palette (regle)`;
		if (grid) {
			return `mesure ${name} : la règle graduée sert sur papier uni (sur quadrillage, le carreau fait l’unité) ; retirer « grille: » (ou écrire « grille: non »)`;
		}
	} else if (check.kind === 'mesure') {
		// Lot 6 (§ 19) : seul dans la figure, papier uni, le rapporteur seul
		const name = check.points.join('');
		if (spec.checks.length > 1) {
			return `mesure ${name} : un angle à mesurer ne se mêle pas à d’autres vérifications`;
		}
		const other = spec.tools.find((t) => t !== 'rapporteur');
		if (other) return `mesure ${name} : outil ${other} hors de la palette (rapporteur)`;
		if (grid) {
			return `mesure ${name} : l’angle se mesure sur papier uni ; retirer « grille: » (ou écrire « grille: non »)`;
		}
	} else if (check.kind === 'triangle') {
		// Lot 4 (§ 13) : seul dans la figure, papier uni, palette du triangle
		const name = check.points.join('');
		// Outil n° 97 : suivi de ses mesures (leurs règles : `measureAfterTriangleError`)
		if (spec.checks.some((c) => c !== check && !isFigureMeasureCheck(c))) {
			return `triangle ${name} : un triangle à construire ne se mêle pas à d’autres vérifications`;
		}
		// Outil n° 47 : sur quadrillage, au segment seul
		if (check.model) {
			if (!grid) {
				return `triangle ${name} : un triangle se reproduit sur quadrillage (ajouter « grille: 1 »)`;
			}
			const other = spec.tools.find((t) => t !== 'segment');
			if (other) {
				return `triangle ${name} : outil ${other} hors de la palette (segment) : sur quadrillage, on compte les carreaux`;
			}
			return null;
		}
		const right = rightAngleOf(check);
		// Outil n° 96 (Q3, 2026-11-29) : l'hypoténuse au compas, sur papier uni seulement
		const hypotenuse = hypotenuseOf(check);
		if (hypotenuse && grid) {
			return `triangle ${name} : l’hypoténuse [${hypotenuse.side.join('')}] se construit au compas sur papier uni (sur quadrillage, ${check.points[2]} ne tombe pas sur un nœud) ; retirer « grille: » (ou écrire « grille: non »)`;
		}
		// PR 4 de `regle-graduee` (triangle rectangle) et chantier `triangle-cote-cm` (quelconque) :
		// les cm, sur papier uni seulement ; toutes les longueurs en cm, ou aucune (décision de
		// David du 2026-11-14 : une seule façon de prendre les longueurs par question)
		const ruled = check.lengths.some(isRuledLength);
		if (ruled) {
			if (!check.lengths.every(isRuledLength)) {
				return `triangle ${name} : les longueurs se donnent toutes en cm (à la règle graduée) ou toutes par un segment à reporter, pas les deux`;
			}
			if (grid) {
				return right
					? `triangle ${name} : une longueur en cm se construit sur papier uni (sur quadrillage : « ${right.vertex}${check.points[2]} = 3 carreaux »)`
					: `triangle ${name} : une longueur en cm se construit sur papier uni ; retirer « grille: » (ou écrire « grille: non »)`;
			}
		}
		// N° 20 : les carreaux, pour le triangle rectangle sur quadrillage seulement
		if (check.lengths.some(isSquaresLength)) {
			if (!right) {
				return `triangle ${name} : une longueur en carreaux ne sert qu’au triangle rectangle sur quadrillage (« triangle ${name} : C${check.points[0]}${check.points[1]} = 90 ; ${check.points[0]}${check.points[2]} = 3 carreaux »)`;
			}
			if (!grid) {
				return `triangle ${name} : une longueur en carreaux demande un quadrillage (ajouter « grille: 1 »), sinon donner un segment à reporter`;
			}
		}
		if (right && grid) {
			const segmentLength = check.lengths.find(
				(l) => !isSquaresLength(l) && !isRuledLength(l) && l.source.length === 1
			);
			if (segmentLength) {
				return `triangle ${name} : sur quadrillage, la longueur se donne en carreaux (« ${segmentLength.side.join('')} = 3 carreaux ») ou par deux points (« ${segmentLength.side.join('')} = ${check.points[0]}${check.points[1]} ») : le report se fait sur papier uni`;
			}
		}
		const allowed = triangleTools(check, grid);
		const palette = measures.length > 0 ? triangleMeasureTools(check, measures, grid) : allowed;
		const other = spec.tools.find((t) => !palette.includes(t));
		if (other)
			return `triangle ${name} : outil ${other} hors de la palette (${palette.join(', ')})`;
		if (right) {
			// N° 20 : l'angle droit à l'équerre (papier uni), la longueur au Report ; le segment
			const missing = allowed.find((t) => !spec.tools.includes(t));
			if (missing) {
				return grid
					? `triangle ${name} : sur quadrillage, les côtés se tracent au segment (outils: segment)`
					: `triangle ${name} : l’angle droit se construit à l’équerre${check.lengths.length === 0 ? '' : hypotenuse && check.lengths.some(isRuledLength) ? ', l’hypoténuse au compas ouvert sur la règle graduée' : check.lengths.some(isRuledLength) ? ', la longueur à la règle graduée' : ', la longueur au report'}, puis les côtés au segment (outils: ${allowed.join(', ')})`;
			}
			return null;
		}
		// Chantier `triangle-cote-cm` : les longueurs au compas ouvert sur la règle graduée ;
		// l'angle au rapporteur, C sur la graduation ou à l'arc : la palette entière est exigée
		// (revue de #2658 : un cercle tracé est alors toujours dans la palette)
		if (ruled) {
			const missing = allowed.find((t) => !spec.tools.includes(t));
			if (missing) {
				return check.angles.length > 0
					? `triangle ${name} : l’angle se construit au rapporteur, la longueur à la règle graduée ou au compas ouvert sur la règle, puis les côtés au segment (outils: ${allowed.join(', ')})`
					: `triangle ${name} : les longueurs se prennent au compas ouvert sur la règle graduée, puis les côtés au segment (outils: ${allowed.join(', ')})`;
			}
			return null;
		}
		// Lot 7 (§ 21) : les angles se construisent au rapporteur, leurs côtés à la règle
		if (check.angles.length > 0) {
			const missing = (['rapporteur', 'droite', 'segment'] as const).find(
				(t) => !spec.tools.includes(t)
			);
			if (missing) {
				return `triangle ${name} : un angle donné se construit au rapporteur, son côté à la règle, puis les côtés au segment (outils: ${allowed.join(', ')})`;
			}
		}
		if (grid) {
			return `triangle ${name} : le triangle se construit sur papier uni ; retirer « grille: » (ou écrire « grille: non »), ou le faire reproduire d’après un modèle tracé (« ${TRIANGLE_COPY_EXAMPLE} »)`;
		}
	} else if (check.kind === 'cercle' && rulerCircle) {
		const message = rulerCircleError(check, spec, grid);
		if (message) return message;
	} else if (check.kind === 'droite' || check.kind === 'cercle') {
		// Lots 3 et 3b : ce juge ignore les autres traits ; il ne juge rien d'autre
		const what = check.kind === 'droite' ? 'une droite' : 'un cercle';
		if (spec.checks.some((c) => c.kind !== check.kind)) {
			return `${check.kind} ${check.name} : ${what} à construire ne se mêle pas à d’autres vérifications`;
		}
		const first = spec.checks.find((c) => c.kind === check.kind && c.name === check.name);
		if (first !== check) {
			const twins = check.kind === 'droite' ? 'deux droites nommées' : 'deux cercles nommés';
			return `${twins} ${check.name.replace("'", '’')}`;
		}
		// Un point ou un segment tracé serait jugé comme une réponse forgée (revue du lot 3)
		// Lot 9 (§ 25) : une bissectrice admet aussi le rapporteur
		const allowed = [
			...(PLAIN_PAPER_TOOLS[check.kind] ?? []),
			...(protractorAllowed && check.kind === 'droite' ? (['rapporteur'] as const) : []),
			...(rulerMidpoint ? (['regle', 'point'] as const) : [])
		];
		const other = spec.tools.find((t) => !allowed.includes(t));
		if (other)
			return `${check.kind} ${check.name} : outil ${other} hors de la palette (${allowed.join(', ')})`;
		// Outil n° 38 : à la règle graduée, le milieu se marque au point, la perpendiculaire
		// par ce point se trace à l'équerre (décision de David, 2026-11-28)
		if (rulerMidpoint && (!spec.tools.includes('point') || !spec.tools.includes('equerre'))) {
			return `droite ${check.name} : à la règle graduée, le milieu se marque au point, puis la perpendiculaire se trace à l’équerre (outils: droite, regle, point, equerre)`;
		}
		// Outil n° 40 : sur papier uni, la perpendiculaire et la parallèle par un point se
		// tracent à l'équerre (décision 2 de David, 2026-11-28) ; sur quadrillage, compter suffit
		const through = check.kind === 'droite' ? throughLineOf(check.expression) : null;
		// Épure : au compas, sa solution prouve que la construction se fait
		if (through && !grid && !spec.epure && !spec.tools.includes('equerre')) {
			const what = through.kind === 'perpendiculaire' ? 'perpendiculaire' : 'parallèle';
			return `droite ${check.name} : la ${what} se trace à l’équerre sur papier uni (outils: droite, equerre)`;
		}
		// Lot 9 (§ 25) : sur quadrillage, la médiatrice passe par les nœuds ; le Report garde un écartement libre
		if (check.kind === 'droite' && grid && spec.tools.includes('report')) {
			return `droite ${check.name} : le report se prend sur papier uni ; le retirer de outils: (ou retirer « grille: »)`;
		}
		// N° 19 : un rayon pris sur un segment se reporte au Report
		const radiusTaken = check.kind === 'cercle' ? centeredCircleOf(check.expression) : null;
		if (radiusTaken?.kind === 'rayon' && !spec.tools.includes('report')) {
			return `cercle ${check.name} : le rayon ${radiusTaken.from}${radiusTaken.to} se prend au Report (outils: compas, report)`;
		}
		// Lot 3b (§ 11, décision de David) : le centre tombe rarement sur un nœud ; le cercle
		// de centre donné (n° 19, 2026-11-08) se trace sur quadrillage s'il passe par un point,
		// pas si son rayon se reporte (le Report se prend sur papier uni)
		if (check.kind === 'cercle' && grid) {
			const centered = centeredCircleOf(check.expression);
			if (!centered) {
				return `cercle ${check.name} : le cercle circonscrit se construit sur papier uni ; retirer « grille: » (ou écrire « grille: non »)`;
			}
			if (centered.kind === 'rayon' || spec.tools.includes('report')) {
				return `cercle ${check.name} : le rayon se reporte sur papier uni ; retirer « grille: » (ou écrire « grille: non »), ou écrire cercle(${centered.center}, passant=…)`;
			}
		}
	} else if (check.kind === 'arc') {
		// Outil n° 84 : les arcs forment une forme, jugée seule ; au compas seul
		const name = arcText(check.points);
		if (spec.checks.some((c) => c.kind !== 'arc')) {
			return `${name} : un arc de cercle ne se mêle pas à d’autres vérifications`;
		}
		const first = spec.checks.find(
			(c) => c.kind === 'arc' && c.points.join(',') === check.points.join(',')
		);
		if (first !== check) return `deux fois le même arc ${name}`;
		const other = spec.tools.find((t) => t !== 'compas');
		if (other) return `${name} : outil ${other} hors de la palette (compas)`;
	} else if (check.kind === 'point') {
		const first = spec.checks.find((c) => c.kind === 'point' && c.name === check.name);
		if (first !== check) return `deux points nommés ${check.name.replace("'", '’')}`;
	} else {
		const segmentChecks = spec.checks.filter(
			(c) =>
				c.kind !== 'droite_par' &&
				c.kind !== 'point' &&
				c.kind !== 'droite' &&
				c.kind !== 'cercle' &&
				c.kind !== 'triangle' &&
				c.kind !== 'angle' &&
				c.kind !== 'mesure' &&
				c.kind !== 'segment' &&
				c.kind !== 'segment_somme' &&
				c.kind !== 'mesure_segment'
		);
		if (check.kind !== 'droite_par' && segmentChecks[0] !== check) {
			const symmetry = check.kind === 'symetrique' || segmentChecks[0].kind === 'symetrique';
			return symmetry
				? 'un seul carré, rectangle ou symétrique par figure'
				: 'un seul carré ou rectangle par figure';
		}
	}
	const plainPaper = PLAIN_PAPER_TOOLS[check.kind];
	if (!plainPaper) {
		// Droite, carré, rectangle : le juge ne connaît que les traits de leur outil
		if (spec.tools.length > 1) return `${check.kind} : un seul outil par figure (outils: ${tool})`;
	} else if (!grid && !spec.tools.some((t) => INSTRUMENT_TOOLS.includes(t))) {
		return `sans quadrillage, ${check.kind} demande les instruments (outils: ${plainPaper.join(', ')}), ou ajouter « grille: 1 »`;
	}
	return null;
}

/** Ce qui se mêle à une figure composée (outil n° 45), pour les messages */
const COMPOSITE_FAMILIES_TEXT =
	'segment de longueur donnée, carré ou rectangle coté, triangle à construire, segment [AC], droite (AB), droite à construire, demi-droite [CD), cercle, point';

/**
 * Outil n° 85 : les étapes d'une figure composée sur quadrillage (traits droits par des
 * points nommés, points) ; les autres se construisent sur papier uni
 */
const GRID_COMPOSITE_KINDS: readonly ConstructionCheckKind[] = [
	'droite_par',
	'segment_par',
	'demidroite_par',
	'point',
	'point_sur'
];

function isGridComposite(spec: ConstructionSpec): boolean {
	return spec.checks.every((c) => GRID_COMPOSITE_KINDS.includes(c.kind));
}

/**
 * Figure composée (outil n° 45, chantier `outil-equerre-uni`) : chaque étape est
 * vérifiée comme si elle était seule, avec les outils de `outils:` qui lui servent ;
 * papier uni, `outils:` écrit. Le reste (outil de trop) : `compositeToolErrors`.
 */
function compositeCoherenceError(
	check: ConstructionCheck,
	spec: ConstructionSpec,
	grid: boolean,
	toolsSeen: boolean
): string | null {
	const first = spec.checks[0] === check;
	const gridAllowed = isGridComposite(spec);
	if (first && grid && !gridAllowed) {
		return 'une figure composée se construit sur papier uni ; retirer « grille: » (ou écrire « grille: non ») ; sur quadrillage, seulement des droites (AB), des segments [AC], des demi-droites [CD) et des points';
	}
	if (first && !toolsSeen) {
		return 'une figure composée donne ses outils (outils: …), ceux de toutes ses étapes';
	}
	if ((grid && !gridAllowed) || !toolsSeen) return null;
	const family = compositeFamilyOf(check);
	if (!family) {
		return `${check.kind} ne se mêle pas à une figure composée (${COMPOSITE_FAMILIES_TEXT})`;
	}
	// Outil n° 71a (revue) : l'image par une rotation se construit seule, pas en étape (le juge
	// d'une étape ne garde pas les repères du rapporteur)
	if (!grid && check.kind === 'point' && rotationOf(check.expression)) {
		return `point ${check.name.replace(/'/g, '’')} : l’image par une rotation ne se mêle pas à un programme de construction (seule, ou avec d’autres points)`;
	}
	// Outil n° 71b : l'homothétie de même (le juge d'une étape ne garde pas les graduations)
	if (!grid && check.kind === 'point' && homothetyOf(check.expression)) {
		return `point ${check.name.replace(/'/g, '’')} : l’image par une homothétie ne se mêle pas à un programme de construction (seule, ou avec d’autres points)`;
	}
	// Outil n° 71c : la translation de même, comme ses deux sœurs
	if (!grid && check.kind === 'point' && translationOf(check.expression)) {
		return `point ${check.name.replace(/'/g, '’')} : l’image par une translation ne se mêle pas à un programme de construction (seule, ou avec d’autres points)`;
	}
	if (spec.checks.every((c) => c.kind === 'segment_par')) {
		return 'segment [AC] ne sert que dans une figure composée, avec d’autres étapes (carré, cercle…)';
	}
	// Outil n° 99 : une droite aussi, reprise par son nom à une étape d'après
	const named = (c: ConstructionCheck) =>
		c.kind === 'point' || c.kind === 'cercle' || c.kind === 'point_sur' || c.kind === 'droite';
	if (named(check) && 'name' in check) {
		const twin = spec.checks.find((c) => named(c) && 'name' in c && c.name === check.name);
		if (twin !== check) return `deux étapes nommées ${check.name.replace(/'/g, '’')}`;
	}
	// Outil n° 99 : `point O = intersection(m, m')` reprend des droites des étapes d'avant
	const crossed = check.kind === 'point' ? namedLinesIntersectionOf(check.expression) : null;
	if (check.kind === 'point' && crossed) {
		const at = spec.checks.indexOf(check);
		const later = crossed.find((name) =>
			spec.checks.some((c, i) => i > at && c.kind === 'droite' && c.name === name)
		);
		if (later) {
			return `point ${check.name} : la droite ${later} est construite à une étape d’après ; mettre sa ligne verifier: avant celle du point`;
		}
		// Revue : une droite d'étape et un trait de la figure ne se mêlent pas (rien n'est résolu)
		const steps = crossed.filter((name) =>
			spec.checks.some((c) => c.kind === 'droite' && c.name === name)
		);
		if (steps.length === 1) {
			const other = crossed.find((name) => name !== steps[0]) ?? steps[0];
			return `point ${check.name} : ${other} n’est pas une droite à construire ; les deux droites de intersection(…) sont des étapes (verifier: droite …)`;
		}
	}
	if (check.kind === 'segment_par') {
		return spec.tools.includes('segment')
			? null
			: `segment [${check.points.join('')}] se trace avec l’outil segment (outils: segment)`;
	}
	// Outil n° 85 : chaque trait avec son outil ; le point sous condition, sur quadrillage
	if (check.kind === 'demidroite_par') {
		return spec.tools.includes('demidroite')
			? null
			: `demidroite [${check.points.join('')}) se trace avec l’outil demi-droite (outils: demidroite)`;
	}
	if (check.kind === 'droite_par' && !spec.tools.includes('droite')) {
		return `droite_par ${check.points.join(' ; ')} se trace avec l’outil droite (outils: droite)`;
	}
	if (check.kind === 'triangle') {
		const at = spec.checks.indexOf(check);
		const name = check.points.join('');
		// Revue : le triangle part de [AB] tracé dans la figure ; un A ou un B construit avant
		// ferait prendre le côté [AC] pour un second essai de l'étape d'avant
		const built = check.points
			.slice(0, 2)
			.find((p) => spec.checks.slice(0, at).some((c) => compositeBuiltNames(c).includes(p)));
		if (built) {
			return `triangle ${name} : ${built} est construit à une étape d’avant ; le triangle part du côté [${check.points[0]}${check.points[1]}] tracé dans la figure`;
		}
		// Outil n° 98 : les étapes d'après reprennent C, qui doit être fixé par les données
		if (at < spec.checks.length - 1 && check.lengths.length === 0 && rightAngleOf(check)) {
			return `triangle ${name} : ${check.points[2]} n’est pas fixé (l’angle droit seul le laisse n’importe où sur la perpendiculaire) ; donner aussi la longueur d’un côté de l’angle droit pour le reprendre à une étape d’après`;
		}
	}
	if (check.kind === 'point_sur') {
		if (!grid) {
			return `point ${check.name} sur … : un point sous condition se place sur quadrillage (grille: 1)`;
		}
		return spec.tools.includes('point')
			? null
			: `point ${check.name} se place avec l’outil point (outils: point)`;
	}
	const step: ConstructionSpec = {
		...spec,
		tools: compositeStepTools(check, spec.tools),
		checks: [check]
	};
	return coherenceError(check, step, grid);
}

/** Figure composée : un outil de `outils:` qui ne sert à aucune étape */
function compositeToolErrors(spec: ConstructionSpec): string[] {
	// `segment [AC]` seul : son message à lui (`compositeCoherenceError`)
	if (spec.checks.every((c) => c.kind === 'segment_par')) return [];
	return spec.tools
		.filter((tool) => !spec.checks.some((c) => compositeStepPalette(c).includes(tool)))
		.map((tool) => `l’outil ${tool} ne sert à aucune étape ; le retirer de outils:`);
}

const EPURE_POINT_REGEX = /^[A-Za-z][A-Za-z0-9_]*$/;
const EPURE_STEP_REGEX = /^([A-Za-z][A-Za-z0-9_]*)\s*=\s*(\S.*)$/;

/** `gestes: 3` : le budget d'une épure */
function readBudget(value: string): number {
	const budget = /^\d{1,2}$/.test(value) ? Number(value) : 0;
	if (budget < 1 || budget > EPURE_MAX_GESTURES) {
		throw new LineError(`gestes « ${value} » : un nombre entier de 1 à ${EPURE_MAX_GESTURES}`);
	}
	return budget;
}

/** `tracer: c = cercle(A, passant=B)` : un trait de la solution, ou un croisement nommé */
function readEpureStep(value: string, line: number): EpureStep {
	const match = EPURE_STEP_REGEX.exec(value);
	const trace = match ? epureTraceOf(match[2]) : undefined;
	if (!match || trace === undefined) {
		throw new LineError(
			`tracer « ${value} » : écrire d = droite(P, Q), s = segment(P, Q), c = cercle(O, passant=A), c = cercle(O, rayon=distance(A, B)) ou P = intersection(c, d, 1)`
		);
	}
	return { name: match[1], expression: match[2].trim(), trace, line };
}

/** `nommer: P, R` : les points à nommer sur la figure du corrigé */
function readEpureNames(value: string): string[] {
	const names = value.split(',').map((name) => name.trim());
	const wrong = names.find((name) => !EPURE_POINT_REGEX.test(name));
	if (wrong !== undefined) {
		throw new LineError(
			`nommer: attend des noms de points séparés par des virgules (nommer: P, R)${wrong ? ` : « ${wrong} »` : ''}`
		);
	}
	const twice = names.find((name, i) => names.indexOf(name) !== i);
	if (twice) throw new LineError(`nommer: ${twice} est écrit deux fois`);
	return names;
}

/** Ce qui empêche une épure (chantier `epures-achras`, découpage du 2026-12-22, point 15) */
function epureErrors(spec: ConstructionSpec, grid: boolean): string[] {
	const { epure } = spec;
	if (!epure) return [];
	const errors: string[] = [];
	if (grid) errors.push('une épure se construit sur papier uni ; retirer « grille: »');
	const forbidden = spec.tools.find((t) => !EPURE_TOOLS.includes(t));
	if (forbidden) {
		errors.push(
			`une épure se fait à la règle et au compas : outil ${forbidden} à retirer (règle et compas seulement)`
		);
	}
	const kind = spec.checks.find((c) => !EPURE_CHECK_KINDS.includes(c.kind))?.kind;
	if (kind) errors.push(`une épure ne demande pas ${kind} (${EPURE_CHECK_KINDS.join(', ')})`);
	else if (spec.checks.length > 1) errors.push('une épure ne demande qu’une construction');
	const traces = epure.steps.flatMap((s) => (s.trace ? [s.trace] : []));
	if (traces.length === 0) {
		errors.push('une épure porte sa solution : ajouter une ligne « tracer: » par trait');
	} else if (traces.length !== epure.budget) {
		const count = `${traces.length} trait${traces.length > 1 ? 's' : ''}`;
		errors.push(`gestes: ${epure.budget}, mais la solution a ${count}`);
	}
	// Le point à placer prend une place dans la réponse, bornée à 20 objets
	if (epure.budget === EPURE_MAX_GESTURES && spec.checks.some((c) => c.kind === 'point')) {
		errors.push(
			`gestes: ${epure.budget} : avec un point à placer, ${EPURE_MAX_GESTURES - 1} gestes au plus`
		);
	}
	const needed = traces
		.map((t): ConstructionTool => (t.kind === 'cercle' ? 'compas' : t.kind))
		.find((tool) => !spec.tools.includes(tool));
	if (needed && !forbidden)
		errors.push(`la solution se sert de l’outil ${needed}, absent de outils:`);
	return errors;
}

/**
 * Lire les lignes propres du bloc (avant `---`) : la spécification, les
 * erreurs situées, et le texte à donner au parseur de ```figure.
 * `work` : bloc ```figure-de-travail (`verifier:` refusé, aucune vérification exigée).
 */
export function readConstructionHeader(
	source: string,
	{ work = false }: { work?: boolean } = {}
): {
	figureSource: string;
	spec: ConstructionSpec;
	errors: FigureIssue[];
} {
	const lines = source.split('\n');
	const separator = lines.findIndex((l) => SEPARATOR_REGEX.test(l));
	const headerEnd = separator === -1 ? lines.length : separator;
	const errors: FigureIssue[] = [];
	const spec: ConstructionSpec = { tools: ['droite'], checks: [], ...(work && { work: true }) };
	let toolsSeen = false;
	let checkErrors = 0;
	let budget: number | undefined;
	const steps: EpureStep[] = [];
	let named: string[] | undefined;
	let epureLineErrors = 0;

	for (let index = 0; index < headerEnd; index++) {
		const kv = KEY_LINE_REGEX.exec(lines[index].trim());
		if (!kv) continue;
		const line = index + 1;
		const key = kv[1].toLowerCase();
		const value = kv[2].trim();
		lines[index] = '';
		try {
			if (key === 'outils') {
				if (toolsSeen) throw new LineError('outils: écrit deux fois');
				toolsSeen = true;
				spec.tools = readTools(value);
				// Outil n° 86 : poser des codes ou des noms se juge, une figure de travail ne l'est pas
				const codesTool = work ? spec.tools.find((t) => CODES_TOOLS.includes(t)) : undefined;
				if (codesTool) {
					throw new LineError(
						`outil ${codesTool} : il pose des codes ou des noms jugés ; une figure de travail n’est pas notée`
					);
				}
			} else if (key === 'case') {
				if (!CASE_INDEX_REGEX.test(value)) {
					throw new LineError('case: attend un numéro de case (0, 1, 2…)');
				}
				spec.caseIndex = Number(value);
			} else if (key === 'solution') {
				// Corrigé d'une série d'automatismes (outil 112) : la construction attendue dessinée
				if (work)
					throw new LineError('une figure de travail n’a pas de corrigé : pas de solution:');
				if (value.toLowerCase() !== 'oui') {
					throw new LineError(`solution « ${value} » : seulement « oui »`);
				}
				spec.solution = true;
			} else if (key === 'vraie-grandeur') {
				// Série d'automatismes (outil 112, décision A) : imprimée à 1 unité = 1 cm
				if (value.toLowerCase() !== 'oui') {
					throw new LineError(`vraie-grandeur « ${value} » : seulement « oui »`);
				}
				spec.realSize = true;
			} else if (key === 'gestes' || key === 'tracer' || key === 'nommer') {
				if (work) throw new LineError(`une figure de travail n’est pas notée : pas de ${key}:`);
				try {
					if (key === 'tracer') steps.push(readEpureStep(value, line));
					else if (key === 'nommer') {
						if (named) throw new LineError('nommer: écrit deux fois');
						named = readEpureNames(value);
					} else if (budget !== undefined) throw new LineError('gestes: écrit deux fois');
					else budget = readBudget(value);
				} catch (error) {
					epureLineErrors++;
					throw error;
				}
			} else if (work) {
				throw new LineError(WORK_FIGURE_CHECK_MESSAGE);
			} else if (isMaskedValue(value)) {
				// Énoncé masqué d'une évaluation (chantier `fuite-enonce`) : rien à vérifier ici
				spec.masked = true;
			} else {
				// Outil n° 97 : plusieurs vérifications sur une ligne, séparées par « · »
				// (`triangle ABC : … · mesure MC`) ; masqué : `? · mesure MC`, les cases restent
				const parts = value.split('·').map((part) => part.trim());
				const masked = parts.length > 1 && isMaskedValue(parts[0]);
				if (masked) spec.masked = true;
				try {
					for (const part of masked ? parts.slice(1) : parts) {
						const check = readCheck(part, line);
						if (masked && !isFigureMeasureCheck(check)) {
							throw new LineError('après « ? · », seulement des mesures (« ? · mesure MC »)');
						}
						spec.checks.push(check);
					}
				} catch (error) {
					checkErrors++;
					throw error;
				}
			}
		} catch (error) {
			if (!(error instanceof LineError)) throw error;
			errors.push({ message: `Ligne ${line} : ${error.message}`, line });
		}
	}
	if (spec.solution && spec.caseIndex !== undefined) {
		errors.push({ message: 'solution: oui ne se combine pas avec case:' });
	}
	if (!work && !spec.masked && spec.checks.length === 0 && checkErrors === 0) {
		errors.push({ message: CONSTRUCTION_MISSING_CHECK_MESSAGE });
	}
	// `outils:` absent : l'outil de la première vérification (droite par défaut) ;
	// point ou symétrique sans quadrillage : les instruments (lot 2b)
	const grid = hasGrid(lines, headerEnd);
	if (!toolsSeen && spec.checks.length > 0) {
		const kind = spec.checks[0].kind;
		// La droite (lot 3) garde ses instruments sur quadrillage ; le cercle (lot 3b) y est refusé
		const keeps =
			kind === 'droite' ||
			kind === 'cercle' ||
			kind === 'triangle' ||
			kind === 'angle' ||
			kind === 'mesure' ||
			kind === 'segment' ||
			kind === 'segment_somme' ||
			kind === 'mesure_segment' ||
			kind === 'colorier';
		const first = spec.checks[0];
		// Cercle de centre donné (n° 19) : le compas (et le Report), sur papier uni comme sur quadrillage
		const centered = first.kind === 'cercle' ? centeredCircleOf(first.expression) : null;
		const plainPaper =
			grid && !keeps
				? undefined
				: isRuledPolygonCheck(first)
					? RULED_POLYGON_TOOLS
					: isDiagonalRectangleCheck(first)
						? DIAGONAL_RECTANGLE_TOOLS
						: first.kind === 'losange'
							? losangeTools(first)
							: first.kind === 'triangle'
								? triangleMeasureTools(first, triangleMeasuresOf(spec)?.measures ?? [], grid)
								: first.kind === 'colorier'
									? regionTools(first)
									: centered
										? centeredCircleTools(centered)
										: kind === 'droite' && grid
											? LINE_GRID_TOOLS
											: kind === 'point'
												? plainPaperPointTools(spec.checks)
												: PLAIN_PAPER_TOOLS[kind];
		spec.tools = plainPaper ? [...plainPaper] : [CHECK_TOOL[kind]];
	}
	if (budget !== undefined) {
		spec.epure = { budget, steps, named: named ?? [] };
		// Palette déduite : celle de la vérification, sans l'équerre
		if (!toolsSeen) spec.tools = spec.tools.filter((t) => EPURE_TOOLS.includes(t));
		if (epureLineErrors === 0) {
			for (const message of epureErrors(spec, grid)) errors.push({ message });
		}
	} else if (steps.length > 0 && epureLineErrors === 0) {
		errors.push({ message: 'tracer: donne la solution d’une épure : ajouter « gestes: »' });
	} else if (named && epureLineErrors === 0) {
		errors.push({ message: 'nommer: sert au corrigé d’une épure : ajouter « gestes: »' });
	}
	const coherent: ConstructionCheck[] = [];
	const composite = isCompositeFigure(spec.checks);
	if (composite && toolsSeen && (!grid || isGridComposite(spec))) {
		for (const message of compositeToolErrors(spec)) errors.push({ message });
	}
	for (const check of spec.checks) {
		// Énoncé masqué (outil n° 97, `? · mesure MC`) : les cases seules, rien à vérifier
		if (spec.masked) {
			coherent.push(check);
			continue;
		}
		// Rapporteur déjà posé (lot 8) : l'élève n'a aucun outil, `outils:` ne dirait rien de vrai
		const posedMessage =
			check.kind === 'mesure' && check.posed && toolsSeen
				? `mesure ${check.points.join('')}, rapporteur posé : l’élève n’a aucun outil ; retirer outils:`
				: null;
		const message =
			posedMessage ??
			(composite
				? compositeCoherenceError(check, spec, grid, toolsSeen)
				: coherenceError(check, spec, grid));
		if (message) errors.push({ message: `Ligne ${check.line} : ${message}`, line: check.line });
		else coherent.push(check);
	}
	spec.checks = coherent;
	return { figureSource: lines.join('\n'), spec, errors };
}
