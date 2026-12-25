/**
 * Bloc ```courbe — types
 * ======================
 *
 * Représentation d'une figure d'analyse statique : courbes de fonctions dans
 * un repère ANISOTROPE (fenêtre x et y indépendantes), grille, points nommés,
 * asymptotes données et aires sous la courbe.
 *
 * Le nœud porte toujours son texte source (aller-retour de l'éditeur riche) et,
 * en cas d'erreur, ses messages situés : une erreur ne fait PAS disparaître le
 * bloc (décision Q48 du 2026-10-01).
 *
 * @module ubumark/types/courbe
 */

import { NAMED_COLORS, type NamedColor } from '#lib/theme/named-colors.ts';
import type { BaseNode } from './ast';
import type { MathNode } from '#lib/mathAST/types.ts';

// ============================================================================
// VALEURS
// ============================================================================

/**
 * Couleurs proposées à l'auteur : les 12 noms de la palette commune des figures
 * (src/lib/theme/named-colors.ts). Les synonymes anglais (`red`, `grey`…) sont
 * ramenés au nom français par les parseurs.
 */
export const COURBE_COLORS = NAMED_COLORS;
export type CourbeColor = NamedColor;

export const COURBE_SIZES = ['petite', 'moyenne', 'grande'] as const;
export type CourbeSize = (typeof COURBE_SIZES)[number];

/** Fenêtre en coordonnées mathématiques. */
export interface CourbeWindow {
	xMin: number;
	xMax: number;
	yMin: number;
	yMax: number;
}

/** Intervalle de définition donné par `sur [a ; b]`, `]a ; b]`… */
export interface CourbeDomain {
	min: number;
	max: number;
	/** `]a` : borne exclue (disque vide) */
	minOpen: boolean;
	/** `b[` : borne exclue (disque vide) */
	maxOpen: boolean;
}

/**
 * Nom de courbe en LaTeX restreint (`C_f`, `\mathcal{C}_f`, `C_{g}`).
 *
 * Volontairement structuré plutôt que du LaTeX libre : pas de `{@html}` à
 * l'écran, et la même étiquette se traduit sans ambiguïté en Typst.
 */
export interface CourbeLabel {
	/** Texte source, tel qu'écrit après `nom=` */
	latex: string;
	/** Lettre principale */
	base: string;
	/** Indice éventuel */
	sub: string | null;
	/** `\mathcal{…}` → lettre calligraphique */
	calligraphic: boolean;
}

export interface CourbeFunction {
	/** Nom de la fonction (`f`) */
	name: string;
	/** Expression après normalisation des signes (`x--2` → `x+2`) */
	expression: string;
	/** AST mathAST de l'expression, en x */
	ast: MathNode;
	domain: CourbeDomain | null;
	color: CourbeColor;
	dashed: boolean;
	label: CourbeLabel | null;
	/** Ligne du bloc (1 = première ligne après la clôture d'ouverture) */
	line: number;
}

export interface CourbePoint {
	name: string;
	x: number;
	y: number;
	line: number;
}

/** Couleur par défaut de la courbe de données (`données:`) */
export const COURBE_DATA_COLOR: CourbeColor = 'bleu';

/** Couleur par défaut de la série de droite (`données droite:`, outil 115) */
export const COURBE_RIGHT_DATA_COLOR: CourbeColor = 'rouge';

/** Courbe de données (`données:`) : points donnés, reliés dans l'ordre des abscisses */
export interface CourbeData {
	/** Triés par abscisse croissante, abscisses distinctes, 2 à `COURBE_LIMITS.dataPoints` */
	points: { x: number; y: number }[];
	line: number;
	/** Couleur écrite en fin de ligne ; absente : `COURBE_DATA_COLOR` (gauche), `COURBE_RIGHT_DATA_COLOR` (droite) */
	color?: CourbeColor;
}

/** Fenêtre de l'axe de droite (`droite: 0 ; 1000`, outil 115) : la série de droite s'y lit */
export interface CourbeRightAxis {
	min: number;
	max: number;
	line: number;
}

export interface CourbeAsymptote {
	/** `x=2` → verticale ; `y=1` → horizontale */
	kind: 'vertical' | 'horizontal';
	value: number;
	line: number;
}

export interface CourbeArea {
	functionName: string;
	/** Seconde courbe : l'aire est entre les deux, sinon entre la courbe et l'axe des abscisses */
	secondName?: string;
	/** Hachures et contour au lieu d'un fond uni (`hachures` en fin de ligne) */
	hatched?: boolean;
	from: number;
	to: number;
	line: number;
}

/** Terme calculé d'une suite : rang n et valeur u_n. */
export interface CourbeSequenceTerm {
	n: number;
	value: number;
}

/**
 * Escalier d'une récurrence `u(n+1) = f(u(n))` (option `escalier`) : le repère
 * devient (u_n ; u_{n+1}), on y trace la courbe de f, la droite y = x et
 * l'escalier, à la place du nuage de points.
 */
export interface CourbeStaircase {
	/** Option `termes` : rappels vers l'axe des abscisses et étiquettes u_0, u_1… */
	showTerms: boolean;
	/**
	 * Relation f : AST où `u(n)` est la variable `PREV_TERM_VARIABLE` du
	 * grapheur (`createRecurrenceFunctionEvaluator` l'évalue en x).
	 */
	relation: MathNode;
	/**
	 * Escalier à construire (`construire N`) : seul u₀ est dessiné (terme marqué sur
	 * l'axe), l'élève construit la suite
	 */
	build?: true;
}

/**
 * Suite numérique : `u(n) = 2*n+1 pour n de 0 à 8` (explicite) ou
 * `v(0) = 1 ; v(n+1) = 0.5*v(n)+2 pour n de 0 à 9` (récurrente).
 *
 * Les termes sont calculés à l'analyse (budget borné, arrêt sur un terme non
 * fini ou démesuré) : l'écran et le PDF dessinent les mêmes nombres.
 */
export interface CourbeSequence {
	name: string;
	kind: 'explicite' | 'recurrence';
	/** Membre de droite après normalisation (`0.5*v(n)+2`) */
	expression: string;
	/** Premier rang dessiné (n0) */
	firstIndex: number;
	/** Dernier rang dessiné (n1) */
	lastIndex: number;
	/** Récurrence : premier terme donné (`v(0) = 1`) */
	firstTerm: CourbeSequenceTerm | null;
	/** Termes calculés de rang n0 à n1, rangs non définis absents */
	terms: CourbeSequenceTerm[];
	/** null : nuage de points (n ; u_n) */
	staircase: CourbeStaircase | null;
	color: CourbeColor;
	label: CourbeLabel | null;
	line: number;
}

/**
 * Escalier à construire par l'élève (`construire N` sur la ligne d'une suite
 * récurrente, une question, outil 48) : la suite dessinée ne garde que son premier
 * terme (u₀ marqué sur l'axe) ; les termes suivants sont les RÉPONSES, jamais
 * dessinés ni écrits dans le DOM avant la correction.
 */
export interface CourbeStaircaseToBuild {
	sequenceName: string;
	/** Rang du premier terme (u₀ : 0) */
	firstIndex: number;
	/** Valeur du premier terme, donnée */
	start: number;
	/** Les N vrais termes suivants, dans l'ordre : les réponses attendues */
	terms: number[];
	/** f écrite en x (syntaxe maison mathAST), lue par le juge : `sqrt(2*(x)+3)` */
	relation: string;
	/** Écart toléré : 3 % de la largeur de la fenêtre */
	margin: number;
	line: number;
}

/** Pas de la grille, par axe (repère anisotrope). */
export interface CourbeGrid {
	x: number;
	y: number;
}

/**
 * Tangente à la courbe d'une fonction (`tangente: f ; 1`) : pente calculée à
 * l'analyse (dérivée exacte de mathAST, sinon différence centrée).
 */
export interface CourbeTangent {
	functionName: string;
	/** Point de contact */
	x: number;
	y: number;
	/** f′(x) */
	slope: number;
	line: number;
}

/**
 * Point à placer par l'élève (`placer: A=(2 ; 3)`, une question) : toujours sur
 * un nœud de la grille et dans la fenêtre (vérifié à l'analyse). Nom vide pour
 * un point seul écrit sans nom (`placer: (2 ; 3)`). Jamais dessiné : c'est la
 * réponse attendue.
 */
export interface CourbeTarget {
	name: string;
	x: number;
	y: number;
	line: number;
}

/**
 * Vecteur à tracer par l'élève (`tracer: vecteur u = (3 ; -2) depuis A`, une
 * question) : ses coordonnées (multiples du pas de la grille, vecteur non nul),
 * `null` dans l'énoncé masqué d'une évaluation notée ; nom facultatif (une
 * minuscule, '' sans nom) ; origine imposée `from` (un point de `points:`), dont
 * `origin` donne les coordonnées ; ou extrémité imposée `to` (`… vers B`, outil 93),
 * dont `end` donne les coordonnées, jamais les deux. Jamais dessiné avant la correction.
 */
export interface CourbeVectorToTrace {
	name: string;
	coords: { x: number; y: number } | null;
	from?: string;
	origin?: { x: number; y: number };
	to?: string;
	end?: { x: number; y: number };
	/**
	 * Combinaison écrite (`tracer: vecteur 2u - AC`, chantier `somme-vecteurs`) :
	 * ses termes, dans l'ordre écrit ; `coords` en est la somme. Absent quand le
	 * vecteur est donné par ses coordonnées.
	 */
	terms?: CourbeVectorTerm[];
	line: number;
}

/**
 * Un terme d'une combinaison à tracer : `coef` × le vecteur de `from` à `to`
 * (points de `points:`) ; `name` : le nom écrit (`u`, un vecteur de `vecteurs:`),
 * '' pour un couple de points (`AC`). `at` : l'origine du représentant donné,
 * `u` : ses coordonnées (sans le coefficient).
 */
export interface CourbeVectorTerm {
	coef: number;
	name: string;
	from: string;
	to: string;
	at: { x: number; y: number };
	u: { x: number; y: number };
}

/**
 * Vecteur donné (`vecteurs: u = AB, AC`), dessiné en flèche de `from` à `to`
 * (points de `points:`) ; nom facultatif (une minuscule, '' sans nom), écrit près
 * du milieu de la flèche.
 */
export interface CourbeGivenVector {
	name: string;
	from: string;
	to: string;
	line: number;
}

/**
 * Droite à tracer par l'élève (`tracer: y = 2x - 1`, une question) : l'équation
 * telle qu'écrite (normalisée), passant par au moins deux nœuds de la grille dans
 * la fenêtre (vérifié à l'analyse) ; `?` dans l'énoncé masqué d'une évaluation
 * notée. Jamais dessinée avant la correction : c'est la réponse attendue.
 */
export interface CourbeLineToTrace {
	equation: string;
	line: number;
}

/**
 * Courbe à tracer point par point par l'élève (`tracer: courbe y = x^2 - 1 sur
 * [-3 ; 3]`, une question, outil 60) : l'expression en x (syntaxe maison, `²`
 * converti), l'intervalle (la fenêtre en x sans `sur`) et le nombre de points
 * minimal (`avec N points`, sinon les nœuds de la courbe d'abscisse entière).
 * Jamais dessinée avant la correction : c'est la réponse attendue.
 */
export interface CourbeCurveToTrace {
	/** Nom de la fonction (`tracer: courbe f(x) = …`), '' pour `y = …` */
	name: string;
	expression: string;
	from: number;
	to: number;
	minPoints: number;
	line: number;
}

/** Titres des axes (`axes: x = Durée (min) ; y = Température (°C)`), null : pas de titre */
export interface CourbeAxisTitles {
	x: string | null;
	y: string | null;
	/** Axe de droite (`droite = …`, seulement avec `droite:`) ; absent sans titre */
	droite?: string | null;
}

/** Figure complète, valide : tout ce qu'il faut pour construire la scène. */
export interface CourbeSpec {
	window: CourbeWindow;
	/** null : pas automatique (`computeGridStep`) */
	grid: CourbeGrid | null;
	functions: CourbeFunction[];
	sequences: CourbeSequence[];
	points: CourbePoint[];
	asymptotes: CourbeAsymptote[];
	areas: CourbeArea[];
	/** Absent dans une spécification antérieure aux tangentes */
	tangents?: CourbeTangent[];
	size: CourbeSize;
	/** `repere: orthonormé` : le cadre prend la forme de la fenêtre ; absent = cadre 4:3 */
	orthonormal?: true;
	description: string | null;
	/**
	 * Points à placer (`placer:`, 1 à 6), dans l'ordre écrit : les RÉPONSES
	 * attendues. L'écran ne doit jamais les dessiner ni les écrire dans le DOM
	 * (chantier `docs/archive/wip/points-repere-progress.md`).
	 */
	placer?: CourbeTarget[];
	/**
	 * Droite à tracer (`tracer:`, jamais avec `placer:`) : la RÉPONSE attendue,
	 * jamais dessinée ni écrite dans le DOM avant la correction
	 */
	tracer?: CourbeLineToTrace;
	/**
	 * Vecteur à tracer (`tracer: vecteur …`, jamais avec `placer:`) : la RÉPONSE
	 * attendue, jamais dessinée ni écrite dans le DOM avant la correction
	 */
	vecteur?: CourbeVectorToTrace;
	/**
	 * Courbe à tracer point par point (`tracer: courbe …`, jamais avec `placer:`) :
	 * la RÉPONSE attendue, jamais dessinée avant la correction
	 */
	courbeTracee?: CourbeCurveToTrace;
	/**
	 * Escalier à construire (`construire N`, jamais avec `placer:`, `tracer:` ni
	 * `données:`) : ses termes sont les RÉPONSES attendues
	 */
	construire?: CourbeStaircaseToBuild;
	/** Vecteurs donnés (`vecteurs:`), dessinés en flèches ; absent sans la clé */
	vecteurs?: CourbeGivenVector[];
	/** Titres des axes (`axes:`) ; absent sans la clé */
	axisTitles?: CourbeAxisTitles;
	/** Courbe de données (`données:`, jamais avec `placer:` ni `tracer:`) ; absente sans la clé */
	donnees?: CourbeData;
	/** Fenêtre de l'axe de droite (`droite:`, toujours avec `données droite:`) ; absente sans la clé */
	droite?: CourbeRightAxis;
	/** Série de droite (`données droite:`), lue sur l'axe de droite ; absente sans la clé */
	donneesDroite?: CourbeData;
	/**
	 * `solution: oui` (avec `placer:` ou `tracer:`, sans `case:`) : la réponse
	 * attendue est dessinée en vert, à l'écran comme au PDF ; rien à faire pour
	 * l'élève (corrigé imprimé d'une série d'automatismes, V108)
	 */
	solution?: true;
}

// ============================================================================
// DIAGNOSTICS
// ============================================================================

/** Message situé, à destination de l'AUTEUR (jamais montré à l'élève). */
export interface CourbeIssue {
	message: string;
	/** Ligne du bloc, 1 = première ligne après ```courbe */
	line?: number;
	/** Contenu de la ligne fautive */
	content?: string;
}

// ============================================================================
// NŒUD
// ============================================================================

/**
 * Nœud ```courbe.
 *
 * `spec` est null dès qu'il y a une erreur : la figure n'est pas dessinée, le
 * renderer affiche le message (prof) ou « Figure indisponible » (élève).
 */
export interface CourbeNode extends BaseNode {
	type: 'courbe';
	/** Texte du bloc, sans les clôtures (aller-retour de l'éditeur riche) */
	source: string;
	spec: CourbeSpec | null;
	errors: CourbeIssue[];
	warnings: CourbeIssue[];
	/**
	 * Repère à points à placer dans une question : première case (`case: N`,
	 * posée par le générateur) ; le point k a la case N + k. Droite à tracer :
	 * une seule case, N. Escalier à construire : le terme k (1 pour u₁) a la case
	 * N + k − 1
	 */
	caseIndex?: number;
}

export interface CourbeBlockRange {
	startIndex: number;
	endIndex: number;
	/** false : clôture ``` absente, le bloc s'arrête à sa dernière ligne de courbe */
	closed?: boolean;
}

// ============================================================================
// BUDGET
// ============================================================================

/**
 * Plafonds : le bloc est aussi rendu dans le chat élève et le tableau blanc,
 * une entrée hostile ne doit jamais figer l'onglet. L'analyse REFUSE au-delà
 * (message situé) ; la scène TRONQUE, au cas où une spécification arriverait
 * sans passer par l'analyse.
 */
export const COURBE_LIMITS = {
	gridLines: 200,
	functions: 10,
	points: 50,
	/** Points d'une courbe de données (`données:`) */
	dataPoints: 25,
	asymptotes: 20,
	areas: 10,
	tangents: 10,
	/** Vecteurs donnés (`vecteurs:`) */
	vectors: 4,
	/** Termes d'une combinaison à tracer (`tracer: vecteur u + v`) */
	terms: 4,
	/** Plus grand coefficient d'un terme, en valeur absolue (entiers seulement) */
	coefficient: 3,
	/** Points à placer par l'élève (`placer:`) */
	targets: 6,
	/** Termes d'un escalier à construire (`construire N`) */
	buildTerms: 6,
	/** Longueur de l'équation d'une droite à tracer (`tracer:`) */
	equation: 80,
	/** Longueur d'un titre d'axe (`axes:`) */
	axisTitle: 60,
	sequences: 10,
	/** Termes CALCULÉS par suite (premier terme de la récurrence compris) */
	sequenceTerms: 200,
	/** Termes de toutes les suites d'une figure */
	totalSequenceTerms: 1000,
	/** Au-delà, une suite est jugée explosive : le calcul s'arrête */
	sequenceValue: 1e12,
	/** Valeur absolue maximale d'une borne de fenêtre */
	bound: 1e9,
	/** Étendue minimale, relative à la plus grande borne (et à 1) */
	relativeExtent: 1e-6
} as const;

/**
 * Pourquoi l'intervalle [min ; max] ne peut pas servir de fenêtre, ou null.
 * Au-delà de 10^9, ou trop étroit devant ses bornes, les multiples du pas ne
 * sont plus représentables en flottants : la grille ne finirait jamais.
 */
export function courbeRangeProblem(min: number, max: number): string | null {
	if (!Number.isFinite(min) || !Number.isFinite(max)) return 'bornes non finies';
	if (Math.abs(min) > COURBE_LIMITS.bound || Math.abs(max) > COURBE_LIMITS.bound) {
		return 'bornes trop grandes (au plus 10^9 en valeur absolue)';
	}
	if (!(min < max)) return 'la première borne doit être inférieure à la seconde';
	const scale = Math.max(1, Math.abs(min), Math.abs(max));
	if (max - min < COURBE_LIMITS.relativeExtent * scale)
		return 'étendue trop petite devant les bornes';
	return null;
}
