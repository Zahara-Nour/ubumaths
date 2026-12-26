/**
 * Bloc ```cubes (nœud `espace`) — types
 * =====================================
 *
 * Assemblage de cubes en perspective cavalière, ou l'une de ses vues
 * (chantier `solides`, ADR 0034) :
 *
 * ```cubes
 * hauteurs: 2 1 1 / 1 0 1
 * vue: perspective
 * ```
 *
 * Un seul nœud `espace` pour tous les blocs « d'espace » : le genre (`kind`
 * de la spécification) dit ce qu'on dessine : `cubes` (assemblage), `solide`
 * (cube, pavé, prisme, pyramide, cylindre, cône, boule) et `patron` (patron
 * d'un solide, ou faux patron).
 *
 * Le dessin est calculé par `utils/espace-scene.ts` (cubes),
 * `utils/espace-solides.ts` (solide) et `utils/espace-patrons.ts` (patron),
 * partagés écran / PDF.
 *
 * @module ubumark/types/espace
 */

import type { BaseNode } from './ast';

// ============================================================================
// VALEURS
// ============================================================================

/** Les mots d'ouverture (```mot) des blocs d'espace, un par genre */
export const ESPACE_FENCES = ['cubes', 'solide', 'patron'] as const;

export type EspaceKind = (typeof ESPACE_FENCES)[number];

/** Bornes d'un assemblage de cubes : 6 rangées × 6 colonnes × 6 niveaux */
export const CUBES_LIMITS = { rows: 6, cols: 6, height: 6 } as const;

/** Les vues d'un assemblage (`vue:`), la perspective par défaut */
export const CUBES_VIEWS = ['perspective', 'dessus', 'face', 'droite', 'gauche'] as const;

export type CubesView = (typeof CUBES_VIEWS)[number];

/** Les vues que l'élève peut dessiner (`dessiner:`) : toutes sauf la perspective */
export const CUBES_DRAWN_VIEWS = ['dessus', 'face', 'droite', 'gauche'] as const;

export type CubesDrawnView = (typeof CUBES_DRAWN_VIEWS)[number];

/** Les vues données à `retrouver:` : la vue de dessus est TOUJOURS donnée (grille de saisie) */
export const CUBES_SIDE_VIEWS = ['face', 'droite', 'gauche'] as const;

export type CubesSideView = (typeof CUBES_SIDE_VIEWS)[number];

/**
 * Les clés du bloc ```cubes (`dessiner:`, `retrouver:` : gestes de l'élève ;
 * `case:` posée par le générateur de questions ; `vues:` écrite par le serveur dans
 * l'énoncé masqué d'une évaluation, jamais par un auteur — chantier `fuite-enonce` ;
 * `solution: oui` : corrigé d'une série imprimée, outil 112)
 */
export const CUBES_KEYS = [
	'hauteurs',
	'vue',
	'dessiner',
	'retrouver',
	'tourner',
	'case',
	'vues',
	'solution'
] as const;

/** Les clés du bloc ```solide */
export const SOLIDE_KEYS = [
	'forme',
	'dedans',
	'pose',
	'etages',
	'sommets',
	'marquer',
	'cotes',
	'cachees',
	'section',
	'points',
	'vecteurs',
	'droites',
	'segments',
	'angles-droits',
	'graduer',
	'plans',
	'repere',
	'tracer',
	'tourner',
	'solution',
	'case'
] as const;

/** Points déclarés (`points:`) et vecteurs donnés (`vecteurs:`) d'un ```solide : au plus */
export const SOLIDE_MAX_POINTS = 8;
export const SOLIDE_MAX_VECTORS = 8;

/** Droites données (`droites:`) d'un ```solide : au plus (au-delà, on ne lit plus rien) */
export const SOLIDE_MAX_DROITES = 4;

/** Segments donnés (`segments:`) et angles droits codés (`angles-droits:`) d'un ```solide : au plus */
export const SOLIDE_MAX_SEGMENTS = 6;
export const SOLIDE_MAX_RIGHT_ANGLES = 3;

/** Segments gradués (`graduer:`) d'un ```solide : au plus ; nombre de parts de chacun */
export const SOLIDE_MAX_GRADUATIONS = 4;
export const SOLIDE_MAX_PARTS = 10;

/** Plans donnés (`plans:`) d'un ```solide : au plus (au-delà, on ne lit plus rien) */
export const SOLIDE_MAX_PLANS = 2;

/** Vecteurs de la combinaison de `tracer:` : au plus */
export const SOLIDE_MAX_TERMS = 6;

/**
 * Les formes d'un ```solide (mot de `forme:`, puis la base s'il y a lieu, puis
 * la pose d'un prisme quand elle n'est pas celle par défaut) et le nombre de
 * leurs dimensions. Prisme triangulaire : couché sans `pose:` (`-debout` sinon) ;
 * prisme à base de 5 à 8 côtés : debout sans `pose:` (`-couche` sinon) — outil
 * n° 100 d'`outils-manquants.md`. Assemblage (outil n° 107) : un seul nombre
 * sur `forme:` (le côté du bas), le reste vient de `etages:` (`dims` = profil,
 * voir `SolideSpec.dims`). Repère sans solide (outil n° 73) : le nombre de
 * graduations de chaque axe (abscisses, ordonnées, cotes).
 */
export const SOLIDE_FORMS = {
	cube: 1,
	pave: 3,
	'prisme-triangle': 3,
	'prisme-triangle-rectangle': 3,
	'prisme-triangle-debout': 3,
	'prisme-triangle-rectangle-debout': 3,
	'prisme-pentagone': 2,
	'prisme-hexagone': 2,
	'prisme-heptagone': 2,
	'prisme-octogone': 2,
	'prisme-pentagone-couche': 2,
	'prisme-hexagone-couche': 2,
	'prisme-heptagone-couche': 2,
	'prisme-octogone-couche': 2,
	'pyramide-carree': 2,
	'pyramide-rectangle': 3,
	'pyramide-triangle': 2,
	'pyramide-pentagone': 2,
	'pyramide-hexagone': 2,
	'pyramide-heptagone': 2,
	'pyramide-octogone': 2,
	cylindre: 2,
	cone: 2,
	boule: 1,
	'assemblage-triangle': 1,
	'assemblage-carre': 1,
	'assemblage-pentagone': 1,
	'assemblage-hexagone': 1,
	'assemblage-heptagone': 1,
	'assemblage-octogone': 1,
	repere: 3
} as const;

export type SolideForm = keyof typeof SOLIDE_FORMS;

/** Bases régulières de 5 à 8 côtés d'un prisme ou d'une pyramide, et leur nombre de côtés */
export const SOLIDE_POLYGON_SIDES = {
	pentagone: 5,
	hexagone: 6,
	heptagone: 7,
	octogone: 8
} as const;

export type SolidePolygon = keyof typeof SOLIDE_POLYGON_SIDES;

/** Bases régulières d'un assemblage (outil n° 107), et leur nombre de côtés */
export const SOLIDE_ASSEMBLAGE_SIDES = {
	triangle: 3,
	carre: 4,
	...SOLIDE_POLYGON_SIDES
} as const;

/** Étages d'un assemblage (`etages:`) : au plus */
export const SOLIDE_MAX_ETAGES = 3;

/** Unités de `cotes:` (`''` : `cotes: oui`, nombres sans unité) */
export const SOLIDE_UNITS = ['cm', 'mm', 'm'] as const;

/**
 * Repère de l'espace sans solide (`forme: repere 4 4 4`, outil n° 73) : ses
 * quatre points, dans l'ordre des sommets (O, puis le point unité de chaque axe),
 * et le plus grand nombre de graduations d'un axe
 */
export const SOLIDE_REPERE_NAMES = ['O', 'I', 'J', 'K'] as const;
export const SOLIDE_REPERE_MAX = 10;

/** Rapport le plus grand permis entre deux dimensions d'un solide */
export const SOLIDE_MAX_RATIO = 10;

/** Plus grande dimension écrite, et chiffres après la virgule (cotes écrites telles quelles) */
export const SOLIDE_MAX_DIMENSION = 1000;
export const SOLIDE_MAX_DECIMALS = 3;

/**
 * Les clés du bloc ```patron (`designer:`, `completer:` : gestes de l'élève,
 * lot 5 ; `case:` posée par le générateur de questions ; `solution: oui` : corrigé d'une
 * série imprimée, outil 112)
 */
export const PATRON_KEYS = [
	'solide',
	'forme',
	'faux',
	'tourner',
	'retourner',
	'dessous',
	'sommets',
	'faces',
	'marquer',
	'cotes',
	'designer',
	'completer',
	'solution',
	'case'
] as const;

/** Faces retirées par `completer:` : de 1 à 3 */
export const PATRON_COMPLETE_MAX = 3;

/** Les solides qui ont un patron (```patron, lot 4) : ceux de ```solide sans le cône ni la boule */
export const PATRON_SOLIDS = [
	'cube',
	'pave',
	'prisme-triangle',
	'prisme-triangle-rectangle',
	'pyramide-carree',
	'pyramide-rectangle',
	'pyramide-triangle',
	'cylindre'
] as const satisfies readonly SolideForm[];

export type PatronSolid = (typeof PATRON_SOLIDS)[number];

/** Bornes d'une grille de faces (`forme:` en X et .) */
export const PATRON_GRID_LIMITS = { rows: 6, cols: 6, cells: 10 } as const;

/** Quarts de tour de `tourner:`, dans le sens des aiguilles d'une montre */
export const PATRON_TURNS = [0, 90, 180, 270] as const;

export type PatronTurn = (typeof PATRON_TURNS)[number];

/** Message à l'élève (et dans le PDF) pour un bloc en erreur */
export const ESPACE_UNAVAILABLE = 'Solide indisponible';

// ============================================================================
// NŒUD
// ============================================================================

/**
 * Ce que dit un bloc d'espace, par genre.
 *
 * `cubes` : `heights[r][c]` = nombre de cubes empilés ; rangée 0 = AU FOND,
 * dernière rangée = DEVANT ; colonnes de gauche à droite. Les rangées et
 * colonnes vides au bord sont déjà retirées, un trou intérieur reste.
 */
export type EspaceSpec = CubesSpec | SolideSpec | PatronSpec;

export interface CubesSpec {
	kind: 'cubes';
	heights: number[][];
	view: CubesView;
	/** Geste de l'élève (lot 2) ; absent : affichage seul */
	task?: CubesTask;
	/**
	 * `solution: oui` avec `dessiner:` ou `retrouver:` (outil 112, corrigé d'une série
	 * imprimée) : la réponse dessinée, sans geste ni case ; absent : le geste
	 */
	solution?: true;
	/**
	 * `tourner: oui` : l'élève peut faire tourner l'assemblage à l'écran (chantier
	 * `solides-3d`, lot 6) ; perspective sans geste seulement ; absent : dessin fixe
	 */
	rotate?: true;
	/**
	 * Énoncé masqué d'une évaluation (`hauteurs: ? 0 ?` + `vues:`, chantier
	 * `fuite-enonce`) : les vues données, une hauteur par colonne de la vue
	 * (`sideColumns`) ; `heights` ne vaut alors que par son empreinte (1 sur un
	 * carreau occupé), jamais montrée comme une réponse avant le verdict
	 */
	givenViews?: Partial<Record<CubesSideView, number[]>>;
}

/**
 * Un solide en perspective cavalière (```solide, lot 3).
 *
 * Les sommets sont numérotés dans l'ordre documenté de `sommets:` (celui de
 * `solideTopology`) : cube, pavé ABCDEFGH (ABCD en bas, E sur A) ; prisme ABC
 * devant, DEF derrière ; pyramide S puis la base ; cône S, O ; cylindre O, O' ;
 * boule O ; repère sans solide (`forme: repere`) O, I, J, K.
 */
export interface SolideSpec {
	kind: 'solide';
	form: SolideForm;
	/**
	 * Dans l'ordre de `forme:` (proportions : le dessin est mis à l'échelle).
	 * Assemblage : le profil, du bas vers le haut — côté du niveau 0, puis pour
	 * chaque étage sa hauteur et le côté de son niveau du haut (0 : une pointe),
	 * ex. `[0, 2, 2, 3, 2, 2, 0]` pour `etages: pyramide 2, prisme 3, pyramide 2`
	 */
	dims: number[];
	/** Nom de chaque sommet (`null` : sans nom, `-`) ; `null` : aucun nom */
	names: (string | null)[] | null;
	marks: SolideMark[];
	/** Écrire les dimensions sur le dessin ; `unit: ''` : sans unité */
	cotes: { unit: '' | (typeof SOLIDE_UNITS)[number] } | null;
	/** Arêtes cachées en tirets (`cachees: non` : tout en plein) */
	hidden: boolean;
	/** Plan de coupe (`section:`, lot 6) ; null : aucun */
	section: SolideSection | null;
	/**
	 * Points déclarés (`points:`, polyèdres) : le n-ième porte l'indice
	 * `vertexCount + n` dans `SolidePoint.of` et `SolideVector` (après les sommets)
	 */
	points: SolidePoint[];
	/** Vecteurs donnés (`vecteurs:`), dessinés en flèches */
	vectors: SolideVector[];
	/**
	 * Droites données (`droites:`, chantier `solides-3d`, lot 7a), dessinées en
	 * couleur ; absent : aucune (la figure reste celle d'avant)
	 */
	droites?: SolideDroite[];
	/**
	 * Segments donnés (`segments:`, outil n° 72 de `outils-manquants.md`), dessinés
	 * en couleur d'un point à l'autre ; absent : aucun (la figure reste celle d'avant)
	 */
	segments?: SolideSegment[];
	/**
	 * Angles droits codés (`angles-droits: AEG`, outil n° 72) : un petit carré au
	 * sommet du milieu ; absent : aucun (la figure reste celle d'avant)
	 */
	rightAngles?: SolideRightAngle[];
	/**
	 * Segments gradués (`graduer: AB 3`, outil n° 65) : un petit trait à chaque
	 * graduation intérieure ; absent : aucun (la figure reste celle d'avant)
	 */
	graduations?: SolideGraduation[];
	/**
	 * Plans donnés (`plans:`, chantier `solides-3d`, lot 7b) : la partie du plan
	 * dans le solide, teintée ; absent : aucun (la figure reste celle d'avant)
	 */
	plans?: SolidePlan[];
	/**
	 * Repère du solide (`repere: A ; AB, AD, AE`, chantier `solides-3d`, lot 7c) :
	 * ses trois vecteurs sont dessinés depuis l'origine ; absent : aucun (la figure
	 * reste celle d'avant)
	 */
	repere?: SolideRepere;
	/**
	 * Boule seulement (`dedans:`, outil n° 128) : le solide dont le bord touche la
	 * sphère ; `names` suit alors l'ordre de `InsideDrawing.vertices`. Absent : la
	 * boule seule
	 */
	inside?: SolideInside;
	/** Geste de l'élève (`tracer:`, chantier `solide-vecteur`, lot 2) ; absent : affichage seul */
	task?: SolideTask;
	/**
	 * `solution: oui` avec `tracer:` (outil 24, corrigé d'une série imprimée) : la flèche
	 * juste dessinée, sans geste ni case ; absent : le geste
	 */
	solution?: true;
	/**
	 * `tourner: oui` : l'élève peut faire tourner la figure à l'écran (chantier
	 * `solides-3d`, ADR 0045) ; absent : figure fixe. Le PDF n'en tient pas compte.
	 */
	rotate?: true;
}

/**
 * Un terme de la combinaison de `tracer:` : `coef` × vecteur de `from` à `to`
 * (indices des points : sommets, puis points déclarés) ; `coef` non nul, entier
 * ou fraction de dénominateur 2, 3 ou 4 ; `name` : vecteur de `vecteurs:` écrit
 * par son nom (`2 u`), pour que les phrases reprennent l'écriture de l'auteur
 */
export interface SolideVectorTerm {
	coef: number;
	from: number;
	to: number;
	name?: string;
}

/**
 * Geste de l'élève sur un solide (`tracer: vecteur AB + AD + AE depuis A`) :
 * il trace une flèche d'un point cliquable à un autre ; juste si extrémité −
 * origine = la combinaison (en 3D), et si l'origine est `origin` quand elle est
 * imposée (null : libre, tout représentant est juste)
 */
export interface SolideTask {
	kind: 'vecteur';
	terms: SolideVectorTerm[];
	origin: number | null;
}

/**
 * Un patron (```patron, lot 4) : un solide déplié.
 *
 * Cube, pavé : `cells` = la grille des faces telle qu'écrite (catalogue ou
 * grille du prof), rangée 0 en haut, bords vides retirés. Prisme, pyramide,
 * cylindre : `layout` = la disposition (prisme 1 ou 2, les autres 1).
 * `tourner:` et `retourner:` déplacent le dessin en bloc.
 *
 * Les faces se numérotent dans l'ordre de lecture du patron AVANT `tourner:`
 * (de gauche à droite, de haut en bas ; noms et numéros suivent le dessin
 * tourné), de 0 ici (de 1 pour le prof).
 */
export interface PatronSpec {
	kind: 'patron';
	solid: PatronSolid;
	/** Dimensions du solide (proportions) ; cube sans dimension : [1] */
	dims: number[];
	/** Dimensions écrites par le prof (un cube peut s'en passer, mais pas pour `cotes:`) */
	dimsWritten: boolean;
	/** Cube, pavé : la grille ; null pour les autres solides */
	cells: boolean[][] | null;
	/** Prisme, pyramide, cylindre : la disposition (de 1) */
	layout: number;
	/** `faux: oui` ou `forme: faux N` : la grille ne se plie PAS en cube */
	faux: boolean;
	turn: PatronTurn;
	mirror: boolean;
	/** Cube, pavé : la face (ordre de lecture, de 0) qui devient la face du dessous */
	bottom: number;
	/** Nom de chaque sommet du SOLIDE (`null` : sans nom ; `'?'` : à trouver) ; `null` : aucun nom */
	names: (string | null)[] | null;
	/** `faces: numeros` : chaque face porte son numéro */
	numbers: boolean;
	marks: PatronMark[];
	cotes: { unit: '' | (typeof SOLIDE_UNITS)[number] } | null;
	/** Geste de l'élève (lot 5) ; absent : affichage seul */
	task?: PatronTask;
	/**
	 * `solution: oui` avec `designer:` ou `completer:` (outil 112, corrigé d'une série
	 * imprimée) : la réponse dessinée, sans geste ni case ; absent : le geste
	 */
	solution?: true;
}

/**
 * Ce que `designer:` fait toucher, calculé par le pliage : la face opposée à la
 * face marquée, ses voisines, les faces qui se touchent en un sommet, la face
 * qui devient une face nommée du solide.
 */
export type PatronTarget =
	| { kind: 'opposee' }
	| { kind: 'voisines' }
	| { kind: 'sommet'; name: string }
	| { kind: 'face'; name: string };

/**
 * Geste de l'élève sur un patron (lot 5, § 10 du journal) :
 * - `designer` : l'élève touche des faces ; `faces` = les faces attendues (ordre
 *   de lecture, de 0), calculées par le pliage ;
 * - `completer` : les cases `removed` (ordre de lecture, de 0) sont retirées du
 *   patron du cube, l'élève pose autant de faces ; juste si tout se plie en cube
 *   (énoncé masqué d'une évaluation : `masked` faces, `removed` vide).
 */
export type PatronTask =
	| { kind: 'designer'; target: PatronTarget; faces: number[] }
	| {
			kind: 'completer';
			removed: number[];
			/**
			 * Énoncé masqué d'une évaluation (`completer: ? ?`, chantier `fuite-enonce`) :
			 * le nombre de faces à poser ; `cells` est alors le patron amputé (déjà
			 * tourné, retourné) et `removed` est vide
			 */
			masked?: number;
	  };

/** Ce que `marquer:` désigne sur un patron : des faces du dessin (de 0), ou un sommet du solide */
export type PatronMark =
	| { kind: 'face'; faces: number[]; label: string }
	| { kind: 'sommet'; vertex: number; label: string };

/**
 * Plan de coupe d'un ```solide (lot 6), distance dans les unités de `forme:` :
 * - `face` (cube, pavé) : parallèle à la face `face` (sommets dans l'ordre écrit),
 *   à `distance` de cette face ; `names` : noms des sommets de la section, le
 *   i-ème sur l'arête qui part de `face[i]` ; `label` : « face ABCD », « face du dessus » ;
 * - `perpendiculaire` (cylindre) : ⊥ à l'axe, à `distance` au-dessus de la base du bas ;
 * - `parallele` (cylindre) : plan de face, à `distance` de l'axe, côté de l'œil ;
 * - `boule` : horizontal, à `distance` au-dessus du centre.
 */
export type SolideSection =
	| { kind: 'face'; face: number[]; distance: number; names: string[] | null; label: string }
	| { kind: 'perpendiculaire' | 'parallele' | 'boule'; distance: number };

/**
 * Un point déclaré d'un ```solide (`points: I milieu AE, O centre ABCD`) :
 * l'isobarycentre des points `of` (sommets, puis points déclarés avant lui) ;
 * `label` : sa lecture (« milieu de [AE] », « centre de ABCD », « centre du cube »).
 *
 * Point donné par ses coordonnées (`M (1 ; 0,5 ; 1)`, lot 7c) : `of` est vide et
 * `coords` porte le repère où elles se lisent ; `label` : « de coordonnées (1 ; 0,5 ; 1) ».
 *
 * Point d'intersection (`K intersection (IG) (BDE)`, lot 7e) : `of` est vide et
 * `meet` porte la droite `line` (deux points) et ce qu'elle coupe, `other` : un plan
 * (trois points) ou une autre droite (deux points) — indices des points : sommets,
 * puis points déclarés avant lui ; `label` : « intersection de la droite (IG) et du plan (BDE) »
 *
 * Point placé sur un segment par une fraction (`M tel que AM = 1/3 AB`, outil n° 65) :
 * `of` est vide et `along` porte les deux bouts (indices, comme `meet`) et la fraction
 * réduite `[p, q]`, 0 < p/q < 1, comptée depuis `from` ; `label` : « tel que AM = un tiers de AB »
 */
export interface SolidePoint {
	name: string;
	of: number[];
	label: string;
	coords?: SolideRepere & { values: [number, number, number] };
	meet?: { line: [number, number]; other: number[] };
	along?: { from: number; to: number; ratio: [number, number] };
}

/**
 * Le repère d'un ```solide (`repere: A ; AB, AD, AE`) : l'origine et le bout de
 * chacun des trois vecteurs, qui partent tous de l'origine (indices des points :
 * sommets, puis points déclarés sans coordonnées) ; jamais dans un même plan
 */
export interface SolideRepere {
	origin: number;
	axes: [number, number, number];
}

/** Un vecteur donné (`vecteurs: AB, u = AE`) : indices des points (sommets, puis points déclarés) */
export interface SolideVector {
	from: number;
	to: number;
	/** `u = AB` : u ; null : nommé par ses extrémités */
	name: string | null;
}

/** Une droite donnée (`droites: (AG), d = (IJ)`) : indices de deux points (sommets, puis points déclarés) */
export interface SolideDroite {
	from: number;
	to: number;
	/** `d = (AG)` : d ; null : nommée par ses deux points */
	name: string | null;
}

/** Un segment donné (`segments: [AG]`) : indices de ses deux bouts (sommets, puis points déclarés) */
export interface SolideSegment {
	from: number;
	to: number;
}

/**
 * Un segment gradué (`graduer: AB 3`) : indices de ses deux bouts (sommets, puis
 * points déclarés) et le nombre de parts égales, de 2 à `SOLIDE_MAX_PARTS`
 */
export interface SolideGraduation {
	from: number;
	to: number;
	parts: number;
}

/**
 * Un angle droit codé (`angles-droits: AEG`) : `at`, le sommet de l'angle (la
 * lettre du milieu), `from` et `to`, un point sur chacun de ses côtés (indices
 * des points : sommets, puis points déclarés)
 */
export interface SolideRightAngle {
	from: number;
	at: number;
	to: number;
}

/** Un plan donné (`plans: (BDE), P = (ACG)`) : indices de trois points non alignés (sommets, puis points déclarés) */
export interface SolidePlan {
	through: [number, number, number];
	/** `P = (BDE)` : P ; null : nommé par ses trois points */
	name: string | null;
}

/**
 * Un solide dans une boule (`dedans: cylindre 9`) : sa hauteur ; ses autres
 * dimensions se calculent. `triangle` : les trois noms écrits dans
 * `marquer: triangle OHA`
 */
export type SolideInside =
	| { solid: 'cylindre' | 'cone'; height: number; triangle?: string }
	| { solid: 'cube'; triangle?: undefined };

/** Ce que `marquer:` désigne ; `label` : sa lecture (« face ABCD », « face du dessus ») */
export type SolideMark =
	| { kind: 'face'; vertices: number[]; label: string }
	| { kind: 'arete'; vertices: [number, number]; label: string }
	| { kind: 'sommet'; vertex: number; label: string };

/**
 * Geste de l'élève sur un assemblage :
 * - `dessiner` : la perspective et un quadrillage vide, l'élève colorie la vue `view` ;
 * - `retrouver` : la vue de dessus (grille de saisie) et les vues `views`, l'élève
 *   écrit une hauteur par carreau ; jugé « mêmes vues ».
 */
export type CubesTask =
	{ kind: 'dessiner'; view: CubesDrawnView } | { kind: 'retrouver'; views: CubesSideView[] };

export interface EspaceNode extends BaseNode {
	type: 'espace';
	/** Le mot d'ouverture du bloc (aller-retour de l'éditeur riche) */
	genre: EspaceKind;
	/** Texte du bloc, sans les clôtures */
	source: string;
	/** null si le bloc est en erreur */
	spec: EspaceSpec | null;
	/** Phrases pour l'AUTEUR (jamais montrées à l'élève), « Ligne N : … » */
	errors: string[];
	/**
	 * Phrases pour l'AUTEUR sur `tourner:` (valeur mal écrite ; assemblage de
	 * cubes : vue à plat ou geste) : le bloc n'est PAS en erreur, la figure se
	 * dessine, fixe (chantier `solides-3d`, lots 2 et 6)
	 */
	rotationErrors?: string[];
	/** Geste dans une question : sa case, posée par le générateur (`case: N`) */
	caseIndex?: number;
}

export interface EspaceBlockRange {
	startIndex: number;
	endIndex: number;
}
