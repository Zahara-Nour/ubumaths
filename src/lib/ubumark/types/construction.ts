/**
 * Blocs ```figure-a-completer et ```figure-de-travail — types
 * ========================================================
 *
 * Figure de départ (même en-tête, même langage que ```figure) que l'élève
 * complète avec des outils ; la case de la question est le bloc lui-même.
 * Figure de travail : l'élève y trace pour vérifier, rien n'est noté (aucune
 * vérification, `work`).
 * Le parseur rend un nœud `figure` qui porte `construction` (spécification :
 * `docs/archive/wip/geometrie-validation-progress.md` § 3 et § 4).
 *
 * @module ubumark/types/construction
 */

/**
 * Outils proposés à l'élève : droite (la règle, CP-059), segment (CP-060), point
 * (un toucher, chantier `controles-figure` lot 2a), équerre (perpendiculaire à
 * une droite par un point) et compas (cercle par son centre et un point),
 * lot 2b. Plusieurs outils : une palette (papier uni, instruments). Report :
 * prendre un écartement entre deux points, puis piquer le compas ailleurs
 * (lot 4, `docs/archive/wip/controles-figure-progress.md` § 13). Rapporteur : poser
 * son centre et sa base, puis placer des repères aux graduations (lot 5, § 16).
 * Règle graduée (chantier `regle-graduee`, ADR 0036) : poser son 0 puis sa
 * direction ; le segment s'arrête sur ses graduations du millimètre.
 */
export const CONSTRUCTION_TOOLS = [
	'droite',
	'segment',
	'point',
	'equerre',
	'compas',
	'report',
	'rapporteur',
	'regle',
	// Outil n° 82 (chantier `outil-colorier-region`) : un toucher colore la zone fermée qui l'entoure
	'colorier',
	// Outil n° 86 : poser les noms des sommets, poser les codes (traits, angle droit)
	'noms',
	'codes',
	// Outil n° 85 (`outil-demi-droite`) : l'origine, puis un point de passage
	'demidroite'
] as const;
export type ConstructionTool = (typeof CONSTRUCTION_TOOLS)[number];

/** Les instruments du papier uni (une palette qui en contient permet le papier uni) */
export const INSTRUMENT_TOOLS: readonly ConstructionTool[] = [
	'equerre',
	'compas',
	'report',
	'rapporteur',
	'regle'
];

/**
 * Palette déduite sans `grille:` (décision de David, 2026-11-02,
 * `docs/archive/wip/controles-figure-progress.md` § 7) : placer un point ou tracer un
 * symétrique sur papier uni demande les instruments.
 */
export const PLAIN_PAPER_TOOLS: Partial<Record<ConstructionCheckKind, ConstructionTool[]>> = {
	// Lot 4 (§ 13) : le Report, pour le 4e sommet d'un parallélogramme
	point: ['point', 'droite', 'equerre', 'compas', 'report'],
	symetrique: ['segment', 'droite', 'equerre', 'compas'],
	// Lot 3 (§ 9) : la même palette sur quadrillage (équerre gardée, décision de David) ;
	// lot 9 (§ 25) : le Report garde l'écartement des deux cercles égaux (papier uni
	// seulement, `LINE_GRID_TOOLS` sur quadrillage)
	droite: ['droite', 'equerre', 'compas', 'report'],
	// Lot 3b (§ 11) : cercle circonscrit, papier uni seulement ; Report : lot 9 (§ 25)
	cercle: ['droite', 'equerre', 'compas', 'report'],
	// Lot 4 (§ 13) : triangle de trois longueurs, papier uni seulement ; lot 7 (§ 21) : le
	// rapporteur s'y ajoute quand un angle est donné (`triangleTools`)
	triangle: ['segment', 'compas', 'report', 'droite'],
	// Lot 5 (§ 16) : angle de mesure donnée, papier uni seulement
	angle: ['rapporteur', 'segment'],
	// Lot 6 (§ 19) : mesurer un angle, le rapporteur seul
	mesure: ['rapporteur'],
	// Chantier `regle-graduee` (ADR 0036) : segment de longueur donnée, papier uni seulement
	segment: ['regle', 'segment'],
	// N° 26 (`amelioration`) : mesurer un segment, la règle graduée seule
	mesure_segment: ['regle'],
	// Outil n° 83 (`outil-compas-arcs`) : reports bout à bout, papier uni seulement ; ni règle
	// graduée (on mesurerait au lieu de reporter), ni compas libre
	segment_somme: ['report', 'segment'],
	// Chantier `epures-achras`, lot 3 : comme le triangle, papier uni (épure) seulement
	regulier: ['segment', 'compas', 'report', 'droite']
};

/** `bissectrice(A, O, B)` : trois points nommés, le sommet au milieu (lot 9, § 25) */
const BISSECTRICE_REGEX =
	/^bissectrice\(\s*([A-Za-z][A-Za-z0-9_]*)\s*,\s*([A-Za-z][A-Za-z0-9_]*)\s*,\s*([A-Za-z][A-Za-z0-9_]*)\s*\)$/;

/** Les trois points d'une bissectrice (A, sommet, B) ; null pour une autre expression */
export function bissectriceOf(expression: string): [string, string, string] | null {
	const match = BISSECTRICE_REGEX.exec(expression.trim());
	return match ? [match[1], match[2], match[3]] : null;
}

/** `mediatrice(A, B)` / `milieu(A, B)` : deux points nommés */
const RULER_MIDPOINT_REGEX = {
	droite: /^m[eé]diatrice\(\s*([A-Za-z][A-Za-z0-9_]*)\s*,\s*([A-Za-z][A-Za-z0-9_]*)\s*\)$/,
	point: /^milieu\(\s*([A-Za-z][A-Za-z0-9_]*)\s*,\s*([A-Za-z][A-Za-z0-9_]*)\s*\)$/
} as const;

/**
 * Outil n° 38 (chantier `outil-equerre-uni`) : une vérification dont le milieu peut se
 * marquer à la règle graduée, `droite m = mediatrice(A, B)` ou `point M = milieu(A, B)` :
 * ses deux points ; null sinon
 */
export function rulerMidpointOf(check: ConstructionCheck): [string, string] | null {
	if (check.kind !== 'droite' && check.kind !== 'point') return null;
	const match = RULER_MIDPOINT_REGEX[check.kind].exec(check.expression.trim());
	return match ? [match[1], match[2]] : null;
}

/** Image d'un point par une rotation : l'antécédent, le centre, l'angle (degrés, + = sens trigonométrique) */
export interface PointRotation {
	source: string;
	center: string;
	angle: number;
}

const ROTATION_REGEX =
	/^rotation\(\s*([A-Za-z][A-Za-z0-9_]*)\s*,\s*(centre|angle)\s*=\s*([^,()]+?)\s*,\s*(centre|angle)\s*=\s*([^,()]+?)\s*\)$/;

/**
 * Outil n° 71a : `rotation(A, centre=O, angle=50)` (arguments nommés dans un ordre
 * ou l'autre) ; null pour une autre expression. L'angle peut ne pas être un nombre
 * (NaN) : l'erreur d'auteur le dit.
 */
export function rotationOf(expression: string): PointRotation | null {
	const match = ROTATION_REGEX.exec(expression.trim());
	if (!match || match[2] === match[4]) return null;
	const [center, angle] = match[2] === 'centre' ? [match[3], match[5]] : [match[5], match[3]];
	if (!/^[A-Za-z][A-Za-z0-9_]*$/.test(center)) return null;
	return { source: match[1], center, angle: Number(angle) };
}

/** Image d'un point par une homothétie : l'antécédent, le centre, le rapport */
export interface PointHomothety {
	source: string;
	center: string;
	ratio: number;
}

const HOMOTHETY_REGEX =
	/^homothetie\(\s*([A-Za-z][A-Za-z0-9_]*)\s*,\s*(centre|rapport)\s*=\s*([^,()]+?)\s*,\s*(centre|rapport)\s*=\s*([^,()]+?)\s*\)$/;

/**
 * Outil n° 71b : `homothetie(A, centre=O, rapport=1.5)` (arguments nommés dans un ordre
 * ou l'autre) ; null pour une autre expression. Le rapport peut ne pas être un nombre
 * (NaN) : l'erreur d'auteur le dit.
 */
export function homothetyOf(expression: string): PointHomothety | null {
	const match = HOMOTHETY_REGEX.exec(expression.trim());
	if (!match || match[2] === match[4]) return null;
	const [center, ratio] = match[2] === 'centre' ? [match[3], match[5]] : [match[5], match[3]];
	if (!/^[A-Za-z][A-Za-z0-9_]*$/.test(center)) return null;
	return { source: match[1], center, ratio: Number(ratio) };
}

/** Image d'un point par une translation : l'antécédent, et le vecteur de `from` vers `to` */
export interface PointTranslation {
	source: string;
	from: string;
	to: string;
}

const TRANSLATION_REGEX =
	/^translation\(\s*([A-Za-z][A-Za-z0-9_]*)\s*,\s*vecteur\s*=\s*\(\s*([A-Za-z][A-Za-z0-9_]*)\s*,\s*([A-Za-z][A-Za-z0-9_]*)\s*\)\s*\)$/;

/**
 * Outil n° 71c : `translation(M, vecteur=(A, B))` ; null pour une autre expression
 * (un vecteur nommé, `vecteur=v`, n'est pas pris)
 */
export function translationOf(expression: string): PointTranslation | null {
	const match = TRANSLATION_REGEX.exec(expression.trim());
	return match ? { source: match[1], from: match[2], to: match[3] } : null;
}

/**
 * Palette des points sur papier uni : celle de `PLAIN_PAPER_TOOLS`, plus le rapporteur
 * quand un point est l'image par une rotation (outil n° 71a), la règle graduée quand
 * il est l'image par une homothétie (outil n° 71b)
 */
export function plainPaperPointTools(checks: readonly ConstructionCheck[]): ConstructionTool[] {
	const tools = [...(PLAIN_PAPER_TOOLS.point ?? [])];
	const points = checks.filter((c) => c.kind === 'point');
	if (points.some((c) => rotationOf(c.expression) !== null)) tools.push('rapporteur');
	if (points.some((c) => homothetyOf(c.expression) !== null)) tools.push('regle');
	return tools;
}

/**
 * Perpendiculaire ou parallèle à un trait droit par un point (outil n° 40, chantier
 * `outil-equerre-uni`) : `perpendiculaire(A, d)`, `parallele(A, d)` ; à l'équerre
 * sur papier uni
 */
export interface ThroughLine {
	kind: 'perpendiculaire' | 'parallele';
	point: string;
	line: string;
}

const THROUGH_LINE_REGEX =
	/^(perpendiculaire|parall[eè]le)\(\s*([A-Za-z][A-Za-z0-9_]*)\s*,\s*([A-Za-z][A-Za-z0-9_']*)\s*\)$/;

/** Le point et le trait d'une perpendiculaire ou d'une parallèle ; null pour une autre expression */
export function throughLineOf(expression: string): ThroughLine | null {
	const match = THROUGH_LINE_REGEX.exec(expression.trim());
	if (!match) return null;
	const kind = match[1] === 'perpendiculaire' ? 'perpendiculaire' : 'parallele';
	return { kind, point: match[2], line: match[3] };
}

/**
 * Cercle de centre donné (chantier `cercle-triangle-rectangle`, n° 19, 2026-11-08) :
 * `cercle(O, passant=A)` (centre O passant par A) ou `cercle(O, rayon=distance(D, E))`
 * (rayon pris sur [DE], au Report) ; `cercle(O, rayon=4 cm)` (chantier
 * `regle-graduee`, PR 3 : compas ouvert sur la règle graduée ; `length` en mm,
 * NaN si pas au mm près — le parseur refuse NaN et 0)
 */
export type CenteredCircle =
	| { center: string; kind: 'passant'; through: string }
	| { center: string; kind: 'rayon'; from: string; to: string }
	| { center: string; kind: 'longueur'; length: number; unit: LengthUnit };

const CIRCLE_NAME = '([A-Za-z][A-Za-z0-9_]*)';
const CENTERED_THROUGH_REGEX = new RegExp(
	`^cercle\\(\\s*${CIRCLE_NAME}\\s*,\\s*passant\\s*=\\s*${CIRCLE_NAME}\\s*\\)$`
);
/** `cercle(O, rayon=4 cm)` : le texte de la longueur, lu par `readLengthText` */
const CENTERED_LENGTH_REGEX = new RegExp(
	`^cercle\\(\\s*${CIRCLE_NAME}\\s*,\\s*rayon\\s*=\\s*(\\d[^)]*?)\\s*\\)$`
);
const CENTERED_RADIUS_REGEX = new RegExp(
	`^cercle\\(\\s*${CIRCLE_NAME}\\s*,\\s*rayon\\s*=\\s*distance\\(\\s*${CIRCLE_NAME}\\s*,\\s*${CIRCLE_NAME}\\s*\\)\\s*\\)$`
);

/** Le centre et le point de passage (ou les bouts du rayon) ; null pour une autre expression */
export function centeredCircleOf(expression: string): CenteredCircle | null {
	const text = expression.trim();
	const through = CENTERED_THROUGH_REGEX.exec(text);
	if (through) return { center: through[1], kind: 'passant', through: through[2] };
	const radius = CENTERED_RADIUS_REGEX.exec(text);
	if (radius) return { center: radius[1], kind: 'rayon', from: radius[2], to: radius[3] };
	const length = CENTERED_LENGTH_REGEX.exec(text);
	const read = length ? readLengthText(length[2]) : null;
	if (length && read) return { center: length[1], kind: 'longueur', ...read };
	return null;
}

/**
 * Palette d'un cercle de centre donné : le compas, et le Report si le rayon est
 * pris sur un segment, la règle graduée s'il est donné en cm
 */
export function centeredCircleTools(circle: CenteredCircle): ConstructionTool[] {
	if (circle.kind === 'longueur') return ['regle', 'compas'];
	return circle.kind === 'passant' ? ['compas'] : ['compas', 'report'];
}

/** Palette déduite d'une droite sur quadrillage (lot 3) : les nœuds suffisent, sans Report */
export const LINE_GRID_TOOLS: ConstructionTool[] = ['droite', 'equerre', 'compas'];

/**
 * Palette d'un triangle à construire : celle du lot 4 (trois longueurs), ou,
 * avec un angle (lot 7, § 21), Rapporteur · Règle · Segment, plus le Report et
 * le Compas s'il reste une longueur à reporter ; triangle rectangle (n° 20) :
 * Segment · Équerre (· Report, ou · Règle graduée pour un côté en cm) sur papier
 * uni, Segment seul sur quadrillage ; longueurs en cm (`triangle-cote-cm`) :
 * Segment · Compas · Règle graduée, ou Segment · Rapporteur · Règle graduée ·
 * Compas avec l'angle
 */
export function triangleTools(
	check: Pick<TriangleCheck, 'angles' | 'lengths' | 'model'>,
	grid = false
): ConstructionTool[] {
	// Triangle à reproduire (n° 47) : sur quadrillage, au segment seul
	if (check.model) return ['segment'];
	// Triangle rectangle (n° 20) : l'équerre et le Report sur papier uni, le segment seul sur quadrillage
	if (rightAngleOf(check)) {
		if (grid) return ['segment'];
		// Côté coté en cm (PR 4 de `regle-graduee`) : la règle graduée à la place du Report ;
		// l'hypoténuse en cm (outil n° 96) : le compas piqué au bout de [AB], ouvert sur la règle
		if (check.lengths.some(isRuledLength)) {
			return hypotenuseOf(check)
				? ['segment', 'equerre', 'compas', 'regle']
				: ['segment', 'equerre', 'regle'];
		}
		return check.lengths.length > 0 ? ['segment', 'equerre', 'report'] : ['segment', 'equerre'];
	}
	// Triangle quelconque coté en cm (chantier `triangle-cote-cm`, décision de David du
	// 2026-11-14) : la règle graduée à la place du Report, la longueur se prend sur la règle
	if (check.lengths.some(isRuledLength)) {
		return check.angles.length === 0
			? ['segment', 'compas', 'regle']
			: ['segment', 'rapporteur', 'regle', 'compas'];
	}
	if (check.angles.length === 0) return [...(PLAIN_PAPER_TOOLS.triangle ?? [])];
	const tools: ConstructionTool[] = ['rapporteur', 'droite', 'segment'];
	return check.lengths.length > 0 ? [...tools, 'report', 'compas'] : tools;
}

/** Vérifications que l'auteur peut nommer dans `verifier:` */
export const CONSTRUCTION_CHECK_KINDS = [
	'droite_par',
	'carre',
	'rectangle',
	'symetrique',
	'point',
	'droite',
	'cercle',
	'triangle',
	'angle',
	'mesure',
	'segment',
	'mesure_segment',
	'segment_par',
	'arc',
	'segment_somme',
	'colorier',
	'codes',
	'demidroite_par',
	'point_sur',
	'pave',
	// Outil n° 106 : losange à construire (`LosangeCheck`)
	'losange',
	// Outil n° 1 (§ 1b) : image par une translation (`TranslationCheck`)
	'translation',
	// Épure (chantier `epures-achras`, lot 3) : polygone régulier (`RegularCheck`)
	'regulier'
] as const;
export type ConstructionCheckKind = (typeof CONSTRUCTION_CHECK_KINDS)[number];

/** `droite_par A ; B` : une droite tracée passe par les points A et B */
export interface DroiteParCheck {
	kind: 'droite_par';
	points: [string, string];
	/** Ligne de la vérification dans le bloc (1 = première ligne après la clôture) */
	line: number;
}

/**
 * `carre A ; B` : le côté [AB] (déjà tracé) et les segments de l'élève forment
 * un carré, d'un côté ou de l'autre de [AB]
 */
export interface CarreCheck {
	kind: 'carre';
	points: [string, string];
	line: number;
}

/**
 * `rectangle A ; B ; C` : les côtés [AB] et [BC] (déjà tracés) et les segments
 * de l'élève forment le rectangle ABCD
 */
export interface RectangleCheck {
	kind: 'rectangle';
	points: [string, string, string];
	line: number;
}

/** Carré ou rectangle à compléter : une seule vérification de ce genre par figure */
export type PolygonCheck = CarreCheck | RectangleCheck;

/**
 * Carré ou rectangle coté sur papier uni (chantier `regle-graduee`, PR 6, Q19) :
 * `carre A ; B ; C ; D` ou `rectangle A ; B ; C ; D : BC = 3 cm`. [AB] est tracé
 * dans la figure, C et D n'y sont pas (leurs noms servent aux messages). L'élève
 * construit les angles droits à l'équerre et prend les longueurs à la règle
 * graduée. Carré : le côté est [AB] ; rectangle : `height`, la longueur de [BC]
 * en millimètres entiers. Seul dans la figure.
 */
export interface RuledPolygonCheck {
	kind: 'carre' | 'rectangle';
	points: [string, string, string, string];
	ruled: true;
	/** Rectangle seulement : la longueur de [BC] (= [AD]) */
	height?: { length: number; unit: LengthUnit };
	line: number;
}

/** Palette d'un carré ou d'un rectangle coté (PR 6 de `regle-graduee`) */
export const RULED_POLYGON_TOOLS: ConstructionTool[] = ['segment', 'equerre', 'regle'];

/** Carré ou rectangle coté sur papier uni (PR 6), pas la forme du quadrillage */
export function isRuledPolygonCheck(check: ConstructionCheck): check is RuledPolygonCheck {
	return 'ruled' in check;
}

/**
 * Rectangle sans équerre (chantier `rectangle-sans-equerre`, phase 0 validée par
 * David le 2026-11-17) : `rectangle A ; B ; C ; D : AB = 4 cm ; AC = 6 cm`. La
 * diagonale [AC] est tracée dans la figure (sa longueur y est vérifiée), B et D
 * n'y sont pas. L'élève construit B et D au compas et à la règle graduée (les
 * diagonales : même milieu, même longueur ; B sur le cercle de diamètre [AC]).
 * Longueurs en millimètres entiers, côté plus court que la diagonale. Seul dans
 * la figure, papier uni.
 */
export interface DiagonalRectangleCheck {
	kind: 'rectangle';
	points: [string, string, string, string];
	/** Longueur du côté [AB] */
	side: { length: number; unit: LengthUnit };
	/** Longueur de la diagonale [AC] */
	diagonal: { length: number; unit: LengthUnit };
	line: number;
}

/** Palette du rectangle sans équerre : Segment · Compas · Règle graduée */
export const DIAGONAL_RECTANGLE_TOOLS: ConstructionTool[] = ['segment', 'compas', 'regle'];

export function isDiagonalRectangleCheck(
	check: ConstructionCheck
): check is DiagonalRectangleCheck {
	return check.kind === 'rectangle' && 'diagonal' in check;
}

/**
 * Losange à construire (outil n° 106, phase 0 validée par David le 2026-11-30,
 * `docs/wip/outil-triangle-losange-progress.md` § 2), papier uni, seul dans la figure :
 * - `losange A ; B ; C ; D : AB = 5 cm ; AC = 8 cm` : la diagonale [AC] est tracée,
 *   l'élève construit B et D au compas (Segment · Compas · Règle graduée) ;
 * - `losange A ; B ; C ; D : DAB = 60` : le côté [AB] est tracé (sa longueur est le
 *   côté du losange), l'élève construit D au rapporteur, puis C au compas
 *   (Segment · Rapporteur · Compas · Règle graduée).
 */
export interface LosangeCheck {
	kind: 'losange';
	points: [string, string, string, string];
	construction:
		| {
				by: 'diagonale';
				/** Longueur du côté [AB] (le côté du losange) */
				side: { length: number; unit: LengthUnit };
				/** Longueur de la diagonale [AC], tracée dans la figure */
				diagonal: { length: number; unit: LengthUnit };
		  }
		| {
				by: 'angle';
				/** Mesure de l'angle DAB, en degrés entiers de 1 à 179 */
				measure: number;
		  };
	line: number;
}

/** Nombre de côtés d'un polygone régulier à construire (les épures du lot 3) */
export const REGULAR_SIDES = [3, 4, 6] as const;
export type RegularSides = (typeof REGULAR_SIDES)[number];

/**
 * Polygone régulier à construire, dans une épure seulement (chantier `epures-achras`, lot 3) :
 * - `regulier 4 sur A ; B` : de côté [AB], déjà tracé, d'un côté ou de l'autre de (AB) ;
 * - `regulier 6 dans O ; A` : inscrit dans le cercle de centre O, de sommet A.
 */
export interface RegularCheck {
	kind: 'regulier';
	sides: RegularSides;
	by: 'cote' | 'centre';
	/** A et B (côté), ou O et A (centre, sommet) */
	points: [string, string];
	line: number;
}

/** Palette du losange par la diagonale : Segment · Compas · Règle graduée */
export const LOSANGE_DIAGONAL_TOOLS: ConstructionTool[] = ['segment', 'compas', 'regle'];
/** Palette du losange par un angle : Segment · Rapporteur · Compas · Règle graduée */
export const LOSANGE_ANGLE_TOOLS: ConstructionTool[] = ['segment', 'rapporteur', 'compas', 'regle'];

/** La palette d'un losange à construire, selon ce qui est donné */
export function losangeTools(check: LosangeCheck): ConstructionTool[] {
	return check.construction.by === 'diagonale' ? LOSANGE_DIAGONAL_TOOLS : LOSANGE_ANGLE_TOOLS;
}

/**
 * `symetrique par d` : l'élève trace l'image de tout ce qui est tracé dans la
 * figure sauf l'axe ; `par O` (un point) : symétrie centrale.
 * `symetrique A ; B ; C par d` : seulement les traits dont les deux bouts sont
 * parmi ces points (chantier `controles-figure`, lot 1, 2026-11-02)
 */
export interface SymetriqueCheck {
	kind: 'symetrique';
	/** Nom de l'axe (droite, segment) ou du centre (point) */
	by: string;
	/** Points listés (forme facultative) ; absent : tout le tracé */
	points?: string[];
	line: number;
}

/**
 * `pave A ; B ; C ; D ; E` (outil n° 102, chantier `outil-perspective-tracer`, phase 0
 * validée par David le 2026-11-30) : la perspective cavalière d'un pavé (ou d'un cube)
 * à compléter sur quadrillage. La face de devant ABCD (un rectangle aux bords du
 * quadrillage, sommets dans l'ordre) et la fuyante [AE] sont tracées ; l'élève trace
 * les sept autres arêtes au segment, les cachées en tirets. `back` : les noms de F, G,
 * H (derrière B, C, D), absents de la figure, pour les messages et la correction ;
 * sans eux, les messages disent où est l'arête. Seule dans la figure.
 */
export interface PaveCheck {
	kind: 'pave';
	points: [string, string, string, string, string];
	back?: [string, string, string];
	line: number;
}

/**
 * `translation de A vers B` (outil n° 1, chantier `outil-figure-controles`, phase 0
 * validée par David le 2026-11-30, § 1b) : l'élève trace au segment, sur quadrillage,
 * l'image de tout ce qui est tracé (sauf le vecteur) par la translation qui transforme
 * A en B ; `translation E ; F ; G de A vers B` : seulement les traits entre ces points.
 */
export interface TranslationCheck {
	kind: 'translation';
	/** A : le point de départ du vecteur */
	from: string;
	/** B : son point d'arrivée */
	to: string;
	/** Points listés (forme facultative) ; absent : tout le tracé */
	points?: string[];
	line: number;
}

/** Image d'une figure par une transformation (jugée par `symmetry.ts`) */
export type ImageCheck = SymetriqueCheck | TranslationCheck;

/** Vérifications qui jugent l'ensemble des segments : une seule par figure */
export type SegmentFigureCheck = PolygonCheck | ImageCheck;

/**
 * `point A' = symetrie(A, axe=d)` : l'élève place un point là où l'expression
 * du langage des figures le met (chantier `controles-figure`, lot 2a,
 * 2026-11-02). Plusieurs par figure : points jugés comme un ensemble. Le nom
 * n'est pas un objet de la figure (le langage n'a pas de prime) : il sert à
 * l'étiquette de la correction et aux messages.
 */
export interface PointCheck {
	kind: 'point';
	name: string;
	expression: string;
	line: number;
}

/**
 * `droite m = mediatrice(A, B)` : une des droites tracées par l'élève (règle,
 * équerre) est celle que l'expression du langage des figures donne ; les autres
 * traits sont de construction (chantier `controles-figure`, lot 3, 2026-11-02).
 * Le nom sert aux messages et à la correction.
 */
export interface LineCheck {
	kind: 'droite';
	name: string;
	expression: string;
	line: number;
}

/**
 * `cercle c = cercle_circonscrit(A, B, C)` : un des cercles tracés par l'élève
 * (compas) est celui que l'expression du langage des figures donne, construit
 * (centre et point de passage construits) ; les autres traits sont de
 * construction (chantier `controles-figure`, lot 3b, 2026-11-02).
 */
export interface CircleCheck {
	kind: 'cercle';
	name: string;
	expression: string;
	line: number;
}

/**
 * Une longueur donnée d'un triangle : le côté (ses deux sommets) et ce qui la
 * donne, un segment nommé de la figure (`['u']`) ou deux points visibles
 * (`['A', 'B']`)
 */
export type TriangleLength =
	| { side: [string, string]; source: [string] | [string, string] }
	/** Sur quadrillage (n° 20) : `AC = 3 carreaux`, le long d'une ligne du quadrillage */
	| { side: [string, string]; squares: number }
	/**
	 * À la règle graduée (chantier `regle-graduee`, PR 4) : `AC = 4 cm`, en
	 * millimètres entiers ; papier uni seulement (triangle rectangle, ou
	 * quelconque depuis le chantier `triangle-cote-cm`)
	 */
	| { side: [string, string]; length: number; unit: LengthUnit };

/** Une longueur donnée en carreaux (n° 20) */
export function isSquaresLength(
	length: TriangleLength
): length is Extract<TriangleLength, { squares: number }> {
	return 'squares' in length;
}

/** Une longueur donnée en cm ou mm, à la règle graduée (PR 4 de `regle-graduee`) */
export function isRuledLength(
	length: TriangleLength
): length is Extract<TriangleLength, { length: number }> {
	return 'length' in length;
}

/** Le triangle rectangle (n° 20) : son angle droit, construit à l'équerre ; null sinon */
export function rightAngleOf(check: Pick<TriangleCheck, 'angles'>): TriangleAngle | null {
	return check.angles.find((g) => g.measure === 90) ?? null;
}

/**
 * Triangle rectangle dont l'hypoténuse est donnée (outil n° 96, `CAB = 90 ; BC = 5 cm`) :
 * la longueur donnée est celle du côté opposé à l'angle droit, partie de l'autre bout
 * de [AB] ; null sinon
 */
export function hypotenuseOf(
	check: Pick<TriangleCheck, 'angles' | 'lengths'>
): TriangleLength | null {
	const right = rightAngleOf(check);
	const [length] = check.lengths;
	return right && length && length.side[0] === right.base ? length : null;
}

/**
 * Un angle donné d'un triangle (lot 7) : `CAB = 40` — `vertex` (A ou B) est
 * son sommet, `base` l'autre bout de [AB] ; mesure entière en degrés, 1..179
 */
export interface TriangleAngle {
	vertex: string;
	base: string;
	measure: number;
	/**
	 * Outil n° 1, § 1c : l'angle en C donné par l'auteur (`ACB = 75`), d'où celui-ci
	 * est calculé (180 − l'autre angle − l'angle en C) ; absent sinon
	 */
	thirdAngle?: number;
}

/**
 * `triangle ABC : AC = u ; BC = v` : [AB] est tracé ; l'élève trace [AC] et
 * [BC] (outil segment), C = leur extrémité commune, construite au compas, aux
 * longueurs données (chantier `controles-figure`, lot 4, 2026-11-03).
 * Lot 7 (§ 21) : un côté et deux angles (`CAB = 40 ; ABC = 65`, au rapporteur)
 * ou deux côtés et l'angle compris (`AC = u ; CAB = 40`).
 * Deux données en tout : `lengths` ([AC] puis [BC]) et `angles` (en A puis en B).
 * Triangle rectangle (n° 20) : un angle de 90° (construit à l'équerre), seul ou
 * avec la longueur du côté qui le porte (`CAB = 90 ; AC = u`, `AC = 3 carreaux`,
 * ou `AC = 4 cm` à la règle graduée, PR 4 de `regle-graduee`).
 * À reproduire sur quadrillage (outil n° 47) : `reproduit DEF`, le modèle, seule
 * donnée (`lengths` et `angles` vides) ; l'élève trace ABC, DEF déplacé.
 */
export interface TriangleCheck {
	kind: 'triangle';
	points: [string, string, string];
	lengths: TriangleLength[];
	angles: TriangleAngle[];
	/** Outil n° 47 : le triangle modèle à reproduire (A ↔ D, B ↔ E, C ↔ F) */
	model?: [string, string, string];
	line: number;
}

/**
 * `angle AOy = 50` : le côté [OA) est donné ; l'élève trace au segment le côté
 * [Oy) (y : son nom, pour les messages) tel que l'angle AOy mesure 50°, d'un
 * côté ou de l'autre de (OA), depuis un repère du rapporteur (chantier
 * `controles-figure`, lot 5, 2026-11-03). `points` : A puis O ; `measure` :
 * degrés entiers, de 1 à 179.
 */
export interface AngleCheck {
	kind: 'angle';
	points: [string, string];
	side: string;
	measure: number;
	line: number;
}

/**
 * `mesure AOB` : l'angle AOB est tracé (ses deux côtés) ; l'élève le mesure au
 * rapporteur et tape sa mesure en degrés, sous la figure. La mesure attendue est
 * calculée sur la figure (chantier `controles-figure`, lot 6, 2026-11-03).
 * `points` : A, O (le sommet), B.
 */
export interface MeasureCheck {
	kind: 'mesure';
	points: [string, string, string];
	/**
	 * `mesure AOB, rapporteur posé` (lot 8, § 23) : le rapporteur apparaît posé en O,
	 * base sur le premier côté nommé, figé ; l'élève tape seulement la mesure
	 */
	posed?: true;
	line: number;
}

/**
 * `mesure AB` (n° 26 de `outils-manquants.md`, CP-035, CE1-044 ; phase 0 validée
 * par David le 2026-11-12) : le segment [AB] est tracé ; l'élève pose la règle
 * graduée (jamais notée) et tape la longueur sous la figure. La longueur attendue
 * est calculée sur la figure (1 unité = 1 cm, ADR 0036). `unit` : `mesure AB`
 * ou `mesure AB en cm` → cm entiers ; `mesure AB en mm` → mm entiers.
 */
export interface SegmentMeasureCheck {
	kind: 'mesure_segment';
	points: [string, string];
	unit: 'cm' | 'mm';
	line: number;
}

/**
 * Unité dans laquelle l'auteur a écrit la longueur (messages à l'élève dans la
 * même) : `6 cm` ou `5,3 cm` → cm décimaux ; `5 cm 3 mm` → cm et mm ; `72 mm` → mm
 */
export type LengthUnit = 'cm' | 'cm-mm' | 'mm';

/** `6 cm`, `5,3 cm` (virgule ou point) */
const CM_REGEX = /^(\d{1,3})(?:[,.](\d{1,3}))?\s*cm$/;
/** `5 cm 3 mm` : des centimètres et un chiffre de millimètres */
const CM_MM_REGEX = /^(\d{1,3})\s*cm\s*(\d)\s*mm$/;
/** `72 mm` */
const MM_REGEX = /^(\d{1,4})\s*mm$/;

/**
 * Longueur écrite par l'auteur → millimètres (null : illisible ; NaN : pas au mm
 * près) ; segment de longueur donnée et cercle de rayon donné en cm
 */
export function readLengthText(text: string): { length: number; unit: LengthUnit } | null {
	const cmMm = CM_MM_REGEX.exec(text);
	if (cmMm) return { length: Number(cmMm[1]) * 10 + Number(cmMm[2]), unit: 'cm-mm' };
	const mm = MM_REGEX.exec(text);
	if (mm) return { length: Number(mm[1]), unit: 'mm' };
	const cm = CM_REGEX.exec(text);
	if (!cm) return null;
	const decimals = cm[2] ?? '';
	// Plus d'un chiffre après la virgule (non nul) : pas au millimètre près
	if (decimals.replace(/0+$/, '').length > 1) return { length: NaN, unit: 'cm' };
	return { length: Number(cm[1]) * 10 + Number(decimals.charAt(0) || '0'), unit: 'cm' };
}

/**
 * `segment AB = 6 cm` (chantier `regle-graduee`, CE2-039, ADR 0036) : A est un
 * point de la figure ; l'élève trace à la règle graduée un segment d'un bout en
 * A, de la longueur donnée (B : le nom de l'autre bout, pour les messages).
 * 1 unité de la figure = 1 cm. `length` : en millimètres entiers, plus de 0.
 * `segment AB = 6 cm sur [Ax)` (PR 2, § 4 du journal) : le segment se trace le
 * long de la demi-droite x de la figure, d'origine A (`x = demidroite(A, X)`).
 */
export interface SegmentLengthCheck {
	kind: 'segment';
	point: string;
	end: string;
	length: number;
	unit: LengthUnit;
	/** Nom de la demi-droite d'origine A le long de laquelle tracer ; absent : direction libre */
	ray?: string;
	line: number;
}

/**
 * `segment [AC]` (outil n° 45, chantier `outil-equerre-uni`) : l'élève trace le
 * segment qui joint deux points (les diagonales d'un carré). Dans une figure
 * composée seulement ; A et C sont des points de la figure ou construits à une
 * étape d'avant.
 */
export interface SegmentThroughCheck {
	kind: 'segment_par';
	points: [string, string];
	line: number;
}

/**
 * Région à colorier (outil n° 82, chantier `outil-colorier-region`, phase 0 validée
 * par David le 2026-11-29) : `colorier disque(O, rayon=3 cm)`, ou la partie commune
 * d'un disque et d'un polygone de la figure, `colorier disque(P, rayon=4 cm) dans
 * polygone(A, B, C, D)` (la chèvre dans son enclos). L'élève trace le cercle au
 * compas (jugé comme `cercle(O, rayon=…)`), puis colorie au pot de peinture.
 */
export interface RegionCheck {
	kind: 'colorier';
	/** Le cercle du disque, jugé par `judgeCircles` : nom interne, jamais affiché */
	disc: CircleCheck;
	/**
	 * Couronne (`sauf disque(O, rayon=2 cm)`, demandée par David le 2026-11-29) : le petit
	 * disque retiré, même centre, rayon plus petit, même façon de donner le rayon
	 */
	hole?: CircleCheck;
	/** Sommets du polygone (`dans polygone(…)`), tracé dans la figure ; absent : le disque seul */
	within?: string[];
	line: number;
}

/** Nom interne du cercle d'une région (pas un nom de point : jamais écrit par l'auteur) */
export const REGION_DISC_NAME = '__disque';
/** Nom interne du petit cercle d'une couronne */
export const REGION_HOLE_NAME = '__trou';

/** Les cercles à tracer d'une région : le disque, puis le petit disque d'une couronne */
export function regionCircles(check: RegionCheck): CircleCheck[] {
	return check.hole ? [check.disc, check.hole] : [check.disc];
}

/**
 * `demidroite [CD)` (outil n° 85, chantier `outil-demi-droite`) : l'élève trace, à l'outil
 * demi-droite, la demi-droite d'origine C qui passe par D. Dans une figure composée
 * seulement (seule, elle en fait une d'une étape).
 */
export interface RayThroughCheck {
	kind: 'demidroite_par';
	/** L'origine, puis le point de passage */
	points: [string, string];
	line: number;
}

/** Une droite (AB), un segment [AB] ou une demi-droite [AB) de la figure, par deux points */
export interface StraightRef {
	kind: 'droite' | 'segment' | 'demidroite';
	points: [string, string];
}

/** `(AB)`, `[AB]`, `[AB)` : comment l'écrire */
export function straightRefText(ref: StraightRef): string {
	const [a, b] = ref.points;
	if (ref.kind === 'droite') return `(${a}${b})`;
	return ref.kind === 'segment' ? `[${a}${b}]` : `[${a}${b})`;
}

/**
 * `point F sur (AB) hors de [AB]` (outil n° 85) : l'élève place un point qui remplit une
 * condition (sur un trait droit, et facultativement hors d'un autre), pas à une place
 * exacte ; sur quadrillage seulement (un nœud qui la remplit), dans une figure composée.
 */
export interface PointOnCheck {
	kind: 'point_sur';
	name: string;
	on: StraightRef;
	off?: StraightRef;
	line: number;
}

/**
 * `arc(A, O, B)` (outil n° 84, chantier `outil-compas-arcs`, phase 0 validée par David le
 * 2026-11-29) : l'élève trace au compas l'arc de centre O, de A à B dans le sens
 * trigonométrique (la convention de `arc(A, O, B)` du langage des figures). `points` : A,
 * O, B, dans l'ordre de l'auteur (les messages les disent ainsi). Plusieurs arcs forment
 * une forme, jugée d'un bloc ; seuls dans la figure, au compas seul (quadrillage ou
 * papier uni).
 */
export interface ArcCheck {
	kind: 'arc';
	points: [string, string, string];
	line: number;
}

/**
 * `segment AB = DE + EF + FD sur [Ax)` (outil n° 83, chantier `outil-compas-arcs`, phase 0
 * validée par David le 2026-11-29) : l'élève reporte au Report les segments `sides` à la
 * suite sur la demi-droite [Ax) (`ray`), puis trace [AB]. Juste : B construit et AB = la
 * somme des longueurs, dans n'importe quel ordre. Deux segments au moins, chacun par deux
 * points de la figure ; seul dans la figure, papier uni, Report · Segment. Un genre à part
 * de `SegmentLengthCheck` : celui-là est lié à la règle graduée (longueur en mm, palette,
 * figure composée), aucune de ses branches ne vaut ici.
 */
export interface SegmentSumCheck {
	kind: 'segment_somme';
	point: string;
	end: string;
	sides: [string, string][];
	ray: string;
	line: number;
}

/** L'écriture d'un segment bout à bout dans les messages : `segment AB = DE + EF + FD sur [Ax)` */
export function segmentSumText(
	check: Pick<SegmentSumCheck, 'point' | 'end' | 'sides' | 'ray'>
): string {
	const sum = check.sides.map((side) => side.join('')).join(' + ');
	return `segment ${check.point}${check.end} = ${sum} sur [${check.point}${check.ray})`;
}

/** L'écriture d'un arc dans les messages à l'auteur : `arc(A, O, B)` */
export function arcText(points: readonly [string, string, string]): string {
	return `arc(${points.join(', ')})`;
}

/**
 * `codes AB = AC ; angle droit A` (outil n° 86, chantier `outil-figure-codes`, phase 0
 * validée par David le 2026-11-29) : les faits de l'énoncé sur un polygone tracé. Avec
 * l'outil `codes`, l'élève les code (traits de longueurs égales, petit carré de l'angle
 * droit) ; avec l'outil `noms`, il nomme les sommets, et les faits doivent être vrais
 * sur le dessin avec SES noms. Un code juste que l'énoncé ne demande pas est accepté ;
 * seul un code faux fait perdre. `equal` : groupes de côtés de même longueur, chaque côté
 * par ses deux bouts ; `rightAngles` : les sommets des angles droits ; `equalAngles`
 * (outil n° 91, `angle B = angle C`) : groupes d'angles de même mesure, chaque angle par son
 * sommet (un coin de deux côtés), codés de petits arcs. Outil n° 92 : un angle d'un sommet de
 * plusieurs coins (pied d'une hauteur) s'écrit par trois lettres, le sommet au milieu (`AHB`),
 * dans `rightAngles` comme dans `equalAngles`. Seul dans la figure.
 *
 * Outil n° 94 (`codes symetrique A ; B par d`, chantier `outil-codes-symetrique`) : la
 * construction du symétrique de chaque point par l'axe, donnée sur la figure (A', [AA']) ;
 * l'élève code l'angle droit au pied de [AA'] et ses deux moitiés. Seul sur la ligne : les
 * trois listes de faits sont alors vides.
 */
export interface CodesCheck {
	kind: 'codes';
	equal: [string, string][][];
	equalAngles: string[][];
	rightAngles: string[];
	/** Outil n° 94 : les points (une lettre, l'image est la lettre et un prime) et l'axe */
	symmetric?: { points: string[]; by: string };
	line: number;
}

/** L'écriture des faits dans les messages à l'auteur : `codes AB = AC ; angle B = angle C ; angle droit A` */
export function codesText(
	check: Pick<CodesCheck, 'equal' | 'equalAngles' | 'rightAngles' | 'symmetric'>
): string {
	if (check.symmetric) {
		return `codes symetrique ${check.symmetric.points.join(' ; ')} par ${check.symmetric.by}`;
	}
	const facts = [
		...check.equal.map((group) => group.map((side) => side.join('')).join(' = ')),
		...check.equalAngles.map((group) => group.map((vertex) => `angle ${vertex}`).join(' = ')),
		...check.rightAngles.map((vertex) => `angle droit ${vertex}`)
	];
	return `codes ${facts.join(' ; ')}`;
}

export type ConstructionCheck =
	| RegionCheck
	| DroiteParCheck
	| CodesCheck
	| ArcCheck
	| SegmentThroughCheck
	| RayThroughCheck
	| PointOnCheck
	| SegmentFigureCheck
	| RuledPolygonCheck
	| DiagonalRectangleCheck
	| LosangeCheck
	| PointCheck
	| LineCheck
	| CircleCheck
	| TriangleCheck
	| AngleCheck
	| MeasureCheck
	| SegmentLengthCheck
	| SegmentSumCheck
	| SegmentMeasureCheck
	| PaveCheck
	| RegularCheck;

/** L'outil avec lequel se trace chaque vérification */
export const CHECK_TOOL: Record<ConstructionCheckKind, ConstructionTool> = {
	droite_par: 'droite',
	carre: 'segment',
	rectangle: 'segment',
	symetrique: 'segment',
	point: 'point',
	droite: 'droite',
	cercle: 'compas',
	triangle: 'segment',
	// Le segment est exigé aussi (coherence du parseur) ; le rapporteur est l'outil de départ
	angle: 'rapporteur',
	mesure: 'rapporteur',
	// Le segment est exigé aussi (cohérence du parseur) ; la règle graduée est l'outil de départ
	segment: 'regle',
	mesure_segment: 'regle',
	segment_par: 'segment',
	arc: 'compas',
	// Le segment est exigé aussi (cohérence du parseur) ; le Report est l'outil de départ
	segment_somme: 'report',
	colorier: 'colorier',
	codes: 'codes',
	demidroite_par: 'demidroite',
	point_sur: 'point',
	pave: 'segment',
	losange: 'segment',
	translation: 'segment',
	regulier: 'segment'
};

/** Palette d'une région à colorier : celle de son cercle, puis le pot de peinture */
export function regionTools(check: RegionCheck): ConstructionTool[] {
	const centered = centeredCircleOf(check.disc.expression);
	return [...(centered ? centeredCircleTools(centered) : (['compas'] as const)), 'colorier'];
}

/**
 * Figure composée (outil n° 45, chantier `outil-equerre-uni`, phase 0 validée par
 * David le 2026-11-28) : la famille de chaque vérification ; deux familles dans
 * une figure en font un programme de construction, une étape par `verifier:`.
 * `null` : une vérification qui ne se mêle pas à une figure composée.
 */
export type CompositeFamily =
	| 'segment'
	| 'polygone'
	| 'segment_par'
	| 'cercle'
	| 'point'
	| 'droite_par'
	| 'demidroite_par'
	| 'point_sur'
	| 'droite'
	| 'triangle';

export function compositeFamilyOf(check: ConstructionCheck): CompositeFamily | null {
	if (check.kind === 'segment' || check.kind === 'segment_par') return check.kind;
	// Outil n° 85 : la droite (AB), la demi-droite [CD), le point sous condition
	if (check.kind === 'droite_par' || check.kind === 'demidroite_par') return check.kind;
	if (check.kind === 'point_sur') return check.kind;
	if (check.kind === 'cercle' || check.kind === 'point') return check.kind;
	// Outil n° 99 : une droite à construire (médiatrice…), reprise par son nom à une étape d'après
	if (check.kind === 'droite') return check.kind;
	// Outil n° 98 : un triangle de papier uni, son sommet C repris aux étapes d'après (le
	// triangle à reproduire sur quadrillage, n° 47, reste seul)
	if (check.kind === 'triangle' && !check.model) return check.kind;
	if (isRuledPolygonCheck(check)) return 'polygone';
	return null;
}

/** Ce qui fait une famille au sens de la figure composée (le genre de vérification) */
function familyKey(check: ConstructionCheck): string {
	return compositeFamilyOf(check) ?? `autre:${check.kind}`;
}

/**
 * Figure composée : une vérification `segment [AC]`, ou au moins deux familles, toutes
 * d'une figure composée. Les autres mélanges (une droite, un triangle…) gardent leurs
 * messages d'avant (« … ne se mêle pas à d'autres vérifications »).
 */
export function isCompositeFigure(checks: readonly ConstructionCheck[]): boolean {
	// Outil n° 85 : la demi-droite et le point sous condition n'existent que dans une figure
	// composée (seuls, ils en font une d'une étape)
	if (checks.some((c) => c.kind === 'segment_par' || c.kind === 'demidroite_par')) return true;
	if (checks.some((c) => c.kind === 'point_sur')) return true;
	if (new Set(checks.map(familyKey)).size < 2) return false;
	return checks.every((c) => compositeFamilyOf(c) !== null);
}

/** Les outils dont une étape d'une figure composée peut se servir */
export function compositeStepPalette(check: ConstructionCheck): ConstructionTool[] {
	if (check.kind === 'segment') return ['regle', 'segment'];
	if (check.kind === 'segment_par') return ['segment'];
	if (check.kind === 'droite_par') return ['droite'];
	if (check.kind === 'demidroite_par') return ['demidroite'];
	if (check.kind === 'point_sur') return ['point'];
	if (isRuledPolygonCheck(check)) return [...RULED_POLYGON_TOOLS];
	// Outil n° 98 : la palette du triangle seul (papier uni)
	if (check.kind === 'triangle') return triangleTools(check);
	if (check.kind === 'cercle') {
		const centered = centeredCircleOf(check.expression);
		return centered ? centeredCircleTools(centered) : [...(PLAIN_PAPER_TOOLS.cercle ?? [])];
	}
	if (check.kind === 'point') {
		const tools = [...(PLAIN_PAPER_TOOLS.point ?? [])];
		return rulerMidpointOf(check) ? [...tools, 'regle'] : tools;
	}
	// Outil n° 99 : la palette de la droite seule ; le rapporteur pour une bissectrice, la
	// règle graduée et le point pour une médiatrice (milieu marqué, outil n° 38)
	if (check.kind === 'droite') {
		const tools = [...(PLAIN_PAPER_TOOLS.droite ?? [])];
		if (bissectriceOf(check.expression)) return [...tools, 'rapporteur'];
		return rulerMidpointOf(check) ? [...tools, 'regle', 'point'] : tools;
	}
	return [];
}

/**
 * Les points qu'une étape d'une figure composée construit (B de `segment AB = 6 cm`, C et
 * D d'un carré coté, le point placé) : ils n'ont pas à être nommés dans la figure
 */
export function compositeBuiltNames(check: ConstructionCheck): string[] {
	if (check.kind === 'segment') return [check.end];
	if (isRuledPolygonCheck(check)) return check.points.slice(2);
	if (check.kind === 'triangle') return [check.points[2]];
	if (check.kind === 'point' || check.kind === 'point_sur') return [check.name];
	return [];
}

/** Les outils de `outils:` qui servent à cette étape (dans l'ordre de `outils:`) */
export function compositeStepTools(
	check: ConstructionCheck,
	tools: readonly ConstructionTool[]
): ConstructionTool[] {
	const palette = compositeStepPalette(check);
	// Outil n° 99 : la règle graduée et le point d'une médiatrice servent au milieu marqué, à
	// l'équerre ensuite ; sans les trois, la règle ou le point sont ceux d'une autre étape
	// (revue : `segment AB = 4,5 cm` puis la médiatrice au compas)
	const ruled =
		check.kind !== 'droite' ||
		['regle', 'point', 'equerre'].every((t) => tools.some((u) => u === t));
	return tools.filter((t) => palette.includes(t) && ((t !== 'point' && t !== 'regle') || ruled));
}

/** Le trait d'une ligne `tracer:` d'une épure, par les points nommés qui le portent */
export type EpureTrace =
	| { kind: 'droite' | 'segment'; points: [string, string] }
	| { kind: 'cercle'; center: string; through: string }
	| { kind: 'report'; center: string; from: string; to: string };

/** Une ligne `tracer: nom = expression` ; `trace` null : un croisement nommé, pas un geste */
export interface EpureStep {
	name: string;
	expression: string;
	trace: EpureTrace | null;
	line: number;
}

/** Épure (chantier `epures-achras`) : `gestes: N` et la solution de l'auteur */
export interface EpureSpec {
	budget: number;
	steps: EpureStep[];
	/** `nommer: P, R` : les points que le texte de la correction cite, nommés au corrigé (V366) */
	named: string[];
}

/** Budget d'une épure : au plus la place d'une réponse (`CONSTRUCTION_ANSWER_LIMITS.objects`) */
export const EPURE_MAX_GESTURES = 20;

/** Règle et compas seuls (Q5 de David, 2026-12-22) ; le point se place, il ne construit rien */
export const EPURE_TOOLS: readonly ConstructionTool[] = [
	'droite',
	'segment',
	'point',
	'compas',
	'report'
];

/** Les constructions qu'une épure peut demander (lot 1 : les classiques ; lot 3 : `regulier`) */
export const EPURE_CHECK_KINDS: readonly ConstructionCheckKind[] = [
	'droite',
	'point',
	'cercle',
	'triangle',
	'regulier'
];

const EPURE_NAME = '([A-Za-z][A-Za-z0-9_]*)';
const EPURE_STRAIGHT_REGEX = new RegExp(
	`^(droite|segment)\\(\\s*${EPURE_NAME}\\s*,\\s*${EPURE_NAME}\\s*\\)$`
);
const EPURE_CROSSING_REGEX = new RegExp(
	`^intersection\\(\\s*${EPURE_NAME}\\s*,\\s*${EPURE_NAME}\\s*(?:,\\s*[12]\\s*)?\\)$`
);

/** Ce que trace une ligne `tracer:` ; null : croisement ; undefined : ni l'un ni l'autre */
export function epureTraceOf(expression: string): EpureTrace | null | undefined {
	const text = expression.trim();
	const straight = EPURE_STRAIGHT_REGEX.exec(text);
	if (straight) {
		return { kind: straight[1] as 'droite' | 'segment', points: [straight[2], straight[3]] };
	}
	if (EPURE_CROSSING_REGEX.test(text)) return null;
	const circle = centeredCircleOf(text);
	if (circle?.kind === 'passant') {
		return { kind: 'cercle', center: circle.center, through: circle.through };
	}
	if (circle?.kind === 'rayon') {
		return { kind: 'report', center: circle.center, from: circle.from, to: circle.to };
	}
	return undefined;
}

export interface ConstructionSpec {
	tools: ConstructionTool[];
	checks: ConstructionCheck[];
	/**
	 * Numéro de la case de la question (`case: N`), posé par le générateur
	 * (`assign-blank-indices.ts`) ; absent hors d'une question à remplir.
	 */
	caseIndex?: number;
	/** Bloc ```figure-de-travail : tracés possibles, jamais notés (`checks` vide) */
	work?: true;
	/**
	 * `verifier: ?` : énoncé masqué d'une évaluation (chantier `fuite-enonce`),
	 * `checks` vide ; refusé dans un modèle
	 */
	masked?: true;
	/**
	 * `solution: oui` : corrigé d'une série d'automatismes (outil 112), la construction
	 * attendue dessinée en vert, à l'écran comme au PDF ; jamais avec `case:`
	 */
	solution?: true;
	/**
	 * `vraie-grandeur: oui` : série d'automatismes (outil 112, décision A), imprimée à
	 * 1 unité = 1 cm si elle tient dans la place disponible
	 */
	realSize?: true;
	/** `gestes: N` et `tracer: …` : une épure, à la règle et au compas (`epures-achras`) */
	epure?: EpureSpec;
}

/** Une mesure à taper sous la figure : un angle (`mesure AOB`) ou un segment (`mesure AB`) */
export type FigureMeasureCheck = MeasureCheck | SegmentMeasureCheck;

export function isFigureMeasureCheck(check: ConstructionCheck): check is FigureMeasureCheck {
	return check.kind === 'mesure' || check.kind === 'mesure_segment';
}

/** Outil n° 97 : trois mesures au plus après le triangle */
export const TRIANGLE_MEASURES_MAX = 3;

/** Le texte d'auteur d'une mesure : `mesure MC`, `mesure MC en mm`, `mesure ACB` */
export function measureText(check: FigureMeasureCheck): string {
	const name = check.points.join('');
	return check.kind === 'mesure_segment' && check.unit === 'mm'
		? `mesure ${name} en mm`
		: `mesure ${name}`;
}

/**
 * Outil n° 97 (« construire puis mesurer sa figure », phase 0 validée par David le
 * 2026-11-29) : un triangle à construire suivi de ses mesures, dans le même
 * `verifier:` (`triangle ABC : AC = 4 cm ; BC = 5 cm · mesure MC`). Le triangle
 * (null dans l'énoncé masqué, `verifier: ? · mesure MC`) et les mesures ; null hors de
 * ce cas (`mesure AB` seul garde son juge à lui).
 */
export function triangleMeasuresOf(spec: {
	checks: readonly ConstructionCheck[];
	masked?: true;
}): { triangle: TriangleCheck | null; measures: FigureMeasureCheck[] } | null {
	const measures = spec.checks.filter(isFigureMeasureCheck);
	if (measures.length === 0) return null;
	if (spec.masked) return { triangle: null, measures };
	const triangle = spec.checks.find((c): c is TriangleCheck => c.kind === 'triangle');
	return triangle ? { triangle, measures } : null;
}

/** Outil n° 97 : la palette du triangle, plus la règle graduée et le rapporteur des mesures */
export function triangleMeasureTools(
	triangle: TriangleCheck,
	measures: readonly FigureMeasureCheck[],
	grid = false
): ConstructionTool[] {
	const tools = triangleTools(triangle, grid);
	const extra: ConstructionTool[] = [
		...(measures.some((m) => m.kind === 'mesure_segment') ? (['regle'] as const) : []),
		...(measures.some((m) => m.kind === 'mesure') ? (['rapporteur'] as const) : [])
	];
	return [...tools, ...extra.filter((t) => !tools.includes(t))];
}

/** Un nom de droite d'une vérification (`m`, `m'`, `m''`) */
const LINE_NAME = String.raw`([A-Za-z][A-Za-z0-9_]*'*)`;
/** `intersection(m, m')` : le croisement de deux droites nommées (outil n° 99) */
const NAMED_LINES_INTERSECTION_REGEX = new RegExp(
	String.raw`^intersection\(\s*${LINE_NAME}\s*,\s*${LINE_NAME}\s*\)$`
);

/**
 * Outil n° 99 (chantier `outil-figure-composee-plus`) : les deux noms de
 * `point O = intersection(m, m')` ; null pour une autre expression
 */
export function namedLinesIntersectionOf(expression: string): [string, string] | null {
	const match = NAMED_LINES_INTERSECTION_REGEX.exec(expression.trim());
	return match ? [match[1], match[2]] : null;
}

/**
 * `intersection(m, m')` avec les droites des étapes d'avant (`lines` : nom → expression)
 * → `intersection(mediatrice(A, B), mediatrice(A, C))` ; l'expression telle quelle sinon
 */
export function resolveNamedLines(expression: string, lines: ReadonlyMap<string, string>): string {
	const names = namedLinesIntersectionOf(expression);
	if (!names || !names.every((name) => lines.has(name))) return expression;
	const [first, second] = names.map((name) => lines.get(name));
	return `intersection(${first}, ${second})`;
}

/** Une droite à construire sur papier uni : médiatrice, bissectrice, perpendiculaire, parallèle */
function isConstructedLine(expression: string): boolean {
	const text = expression.trim();
	return (
		RULER_MIDPOINT_REGEX.droite.test(text) ||
		bissectriceOf(text) !== null ||
		throughLineOf(text) !== null
	);
}

/**
 * Outil n° 99 : `intersection(mediatrice(A, B), mediatrice(A, C))` (les noms des droites
 * déjà remplacés, `resolveNamedLines`) → les deux droites ; null pour une autre expression
 */
export function constructedLinesIntersectionOf(expression: string): [string, string] | null {
	const match = /^intersection\((.*)\)$/.exec(expression.trim());
	if (!match) return null;
	// La virgule qui sépare les deux droites : hors de toute parenthèse
	let depth = 0;
	const inner = match[1];
	for (let i = 0; i < inner.length; i++) {
		if (inner[i] === '(') depth++;
		else if (inner[i] === ')') depth--;
		else if (inner[i] === ',' && depth === 0) {
			const parts: [string, string] = [inner.slice(0, i).trim(), inner.slice(i + 1).trim()];
			return parts.every(isConstructedLine) ? parts : null;
		}
	}
	return null;
}
