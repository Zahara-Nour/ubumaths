/**
 * Blocs statistiques (barres, circulaire, histogramme, polygone) — scène pure
 * ===========================================================================
 *
 * La MÊME scène sert l'écran (`StatChart.svelte`, SVG) et le PDF
 * (`stat-chart-typst.ts`, cetz) : mêmes barres, mêmes secteurs, mêmes
 * étiquettes. Aucun des deux ne recalcule quoi que ce soit.
 *
 * Coordonnées abstraites, indépendantes du support :
 * - barres : x en « catégories » (la i-ème occupe [i ; i + 1]), y dans
 *   l'unité des données, de 0 à `yMax` ;
 * - circulaire : repère mathématique (y vers le HAUT), centre (0 ; 0),
 *   rayon 1 ; angles en degrés depuis midi, dans le sens horaire (Q18). Demi-disque
 *   (`forme: demi-disque`, outil 88) : de 270° (gauche) à 450° (droite) par midi,
 *   diamètre en bas, rien sous y = 0.
 *
 * Les fréquences viennent de `src/lib/statistics/` (une seule source de calcul).
 *
 * @module ubumark/utils/stat-chart-scene
 */

import type {
	DensityQuery,
	LawData,
	LawFrame,
	LawSum,
	LawThreshold,
	StatChartDatum,
	StatChartDirection,
	StatChartLabels,
	SimulationData,
	SimulatedNamedLaw,
	StatChartIndicator,
	StatChartAxis,
	StatChartSpec,
	StatChartUnit,
	QueryInterval
} from '../types/stat-chart';
import { STAT_CHART_LIMITS } from '../types/stat-chart';
import { blockNumber, SUM_CHART_VALUES, SUM_TABLE_VALUES } from './law-sum';
import type { CourbeColor } from '../types/courbe';
import type { MosaicScene } from './mosaic-scene';
import type { ContentLocale } from '#lib/types/locale.ts';
import { groupNumberText } from '#lib/mathAST/digit-grouping.ts';
import { computeGridStep } from '#lib/geometry-core/viewport/grid.ts';
import { categoryFrequencies, describeList, summarizeTable } from '#lib/statistics/describe.ts';
import {
	estimateClassQuantile,
	summarizeClasses,
	type ClassSummary,
	type StatClass
} from '#lib/statistics/classes.ts';
import { COURBE_PIXEL_WIDTH, formatTick } from './courbe-scene';
import { carreauGrid, usesCarreaux } from './stat-chart-carreaux';
import { SCALE_TICKS } from './barres-placer';
import { crossTable } from '#lib/statistics/cross-table.ts';
import {
	exactWithDecimal,
	formatApproxValue,
	formatFraction,
	formatLawApproxValue,
	formatLawIndicators,
	formatStatNumber,
	withDecimalMark
} from '#lib/statistics/format.ts';
import { Fraction } from '#lib/statistics/fraction.ts';
import {
	decimalFit,
	relationPole,
	relationY,
	squaredSign,
	transformValue,
	type VariableChange
} from '#lib/statistics/variable-change.ts';
import { bivariateFit, readExactValue, toSafeNumber } from '#lib/statistics/bivariate.ts';
import { randomVariable, type RandomVariableLaw } from '#lib/statistics/random-variable.ts';
import {
	discreteSampler,
	exponentialSampler,
	geometricSampler,
	normalSampler,
	simulateCounts,
	simulateDraws,
	simulateLawRunningMean,
	simulateLawSamples,
	uniformDensitySampler,
	uniformSampler,
	type LawSampler
} from '#lib/statistics/simulation.ts';
// ⚠️ Import circulaire (simulation-scene construit ses histogrammes par
// `buildStatChartScene`) : sans risque, rien n'y est appelé au chargement
import { buildRunningMeanScene, buildSampleMeansScene } from './simulation-scene';
import { buildComparisonScene } from './comparison-scene';
// ⚠️ Import circulaire (boxplot-scene reprend `scatterAxis`) : sans risque, rien
// n'y est appelé au chargement
import { buildBoxPlotScene } from './boxplot-scene';
import { STAT_TEXT, type IndicatorRowId } from './stat-chart-text';
import {
	asWritten,
	changedEquations,
	changedPredictionLines,
	changeText,
	decimalCorrelationText,
	exactCorrelationText,
	exactPredictionLines,
	groupThousands,
	scatterDecimal,
	scatterEquation,
	scatterNumber
} from './scatter-lines';
import { createRandomSource } from '#lib/utils/random.ts';
import {
	binomialDistribution,
	binomialInterval,
	binomialMoments,
	binomialProbability,
	binomialThreshold,
	type BinomialDistribution
} from '#lib/statistics/binomial.ts';
import { roundExact, roundNumber } from '#lib/statistics/rounding.ts';
import {
	hypergeometricDistribution,
	hypergeometricMoments,
	hypergeometricTails,
	type HypergeometricDistribution
} from '#lib/statistics/hypergeometric.ts';
import {
	geometricConditional,
	geometricMoments,
	GEOMETRIC_MAX_K,
	geometricProbability,
	geometricThreshold
} from '#lib/statistics/geometric.ts';
import type { ThresholdResult } from '#lib/statistics/threshold.ts';
import { uniformMoments, uniformProbability } from '#lib/statistics/uniform.ts';
import {
	exponentialDensity,
	exponentialMoments,
	exponentialProbability,
	normalCdf,
	normalDensity,
	normalMoments,
	uniformDensityMoments,
	uniformDensityProbability
} from '#lib/statistics/density.ts';
import { poissonMass, poissonTails } from '#lib/statistics/poisson.ts';
import { studentDensity, studentQuantile, studentTails } from '#lib/statistics/student.ts';
import {
	chiSquaredDensity,
	chiSquaredQuantile,
	chiSquaredTails
} from '#lib/statistics/chi-squared.ts';
import {
	hasTwoParameters,
	twoParameterAlias,
	twoParameterFrameHigh,
	twoParameterDensity,
	twoParameterInfiniteEdges,
	twoParameterLawOf,
	twoParameterMoments,
	twoParameterQuantile,
	twoParameterSupport,
	twoParameterTails,
	type TwoParameterLaw
} from '#lib/statistics/two-parameter-densities.ts';
import { binomialTailsFloat } from '#lib/statistics/binomial-float.ts';
import { eventProbability, type LawEvent, type TailLaw } from '#lib/statistics/law-events.ts';
import {
	exactExtremeProbabilityText,
	floatProbabilityText,
	type FloatProbability
} from '#lib/statistics/probability-text.ts';
import {
	binomialFloatRuleLines,
	lawQueryCount,
	mergeQuantileLines,
	quantileAnswers,
	type QuantileAnswer,
	type QuantileDrawing
} from './law-quantile-scene';
import type { LawHandles } from './law-handles';
import { approximatingDensity, approximatingMass } from '#lib/statistics/approximation.ts';
import {
	approximatingOf,
	approximationLines,
	approximationName,
	approximationWindow,
	approximationWindowNote,
	sourceMass,
	sourceName
} from './law-approximation';

// ============================================================================
// TYPES
// ============================================================================

export interface ScenePoint {
	x: number;
	y: number;
}

export interface SceneTick {
	value: number;
	label: string;
}

interface SceneCommon {
	/** Titre affiché au-dessus du diagramme (celui de l'auteur), ou null */
	title: string | null;
	/**
	 * Titre accessible (`<title>`) : le GENRE du diagramme. Le titre de l'auteur
	 * est déjà lu dans `<figcaption>` : le répéter le ferait annoncer deux fois
	 * (audit a11y du lot 2).
	 */
	accessibleTitle: string;
	/** Description accessible (`<desc>`) : celle de l'auteur, sinon automatique */
	description: string;
	/** Taille du cadre de dessin, en px à l'écran */
	pixelSize: { width: number; height: number };
	/**
	 * Ligne d'indicateurs sous la figure (Q28), dans l'ordre de l'auteur. Texte
	 * visible : pas répétée dans `description`, sinon lue deux fois.
	 */
	indicators: string[];
	/**
	 * `série:` (Q106) : la série brute écrite au-dessus de la figure, prête à
	 * afficher ; absente ou null sans `série:` (et dans les scènes de l'atelier)
	 */
	series?: string | null;
	/** `série: seule` : la série sans la figure ni les indicateurs */
	seriesOnly?: boolean;
	/**
	 * Lignes d'indicateurs à exposants (lois à densité, « e^(−1) ») : une par
	 * ligne de `indicators`, découpée en texte / exposant, et sa lecture pour le
	 * lecteur d'écran ; absente sans exposant
	 */
	indicatorParts?: IndicatorLine[];
}

/** Une ligne d'indicateurs à exposants : `e` puis `<sup>−1</sup>` */
export interface IndicatorLine {
	segments: { text: string; exponent: boolean }[];
	/** « e puissance −1 », « e puissance (−0,5 × 2) » */
	spoken: string;
}

export interface SceneBar {
	label: string;
	/** Deux séries (Q115) : 1 pour la seconde, hachurée ; absente sinon */
	series?: 0 | 1;
	/** Barres empilées (outil 114) : rang de la couche dans `layers` ; absente sinon */
	layer?: number;
	/** Barres empilées : bas du morceau (somme des couches du dessous) ; absente = 0 */
	base?: number;
	/** Loi binomiale avec `intervalle:`, quantile (L1c), test exact (L2d-bis) : false hors de l'événement (gris) ; absente sinon */
	highlighted?: boolean;
	/** Quantile (L1c), valeur observée d'un test exact (L2d-bis) : la flèche sur ce bâton, et son écriture (« k = 8 ») ; absente sinon */
	mark?: string;
	/**
	 * Barre à construire par l'élève (`placer:`) : `value` est l'effectif attendu,
	 * que seule la correction dessine ; absente sinon
	 */
	toPlace?: true;
	/** Barre attendue d'un corrigé (`solution: oui`, V109) : dessinée en vert ; absente sinon */
	solved?: true;
	value: number;
	/** Valeur écrite au-dessus de la barre (`valeurs: oui`) */
	valueLabel: string;
	/** Bords de la barre, en catégories */
	left: number;
	right: number;
}

export interface BarScene extends SceneCommon {
	kind: 'barres';
	bars: SceneBar[];
	/** Haut de l'axe vertical, multiple du pas */
	yMax: number;
	ticks: SceneTick[];
	/** `axe: à choisir` sans échelle choisie : graduations sans nombres */
	scaleToChoose?: true;
	axisTitles: { x: string | null; y: string };
	color: CourbeColor;
	showValues: boolean;
	/** Noms de catégories inclinés (trop nombreux ou trop longs pour tenir à plat) */
	rotateLabels: boolean;
	/** Caractères du nom le plus long : place à réserver sous l'axe s'il est incliné */
	longestLabel: number;
	/** Une étiquette par catégorie, au centre de sa bande (une ou deux barres) */
	labels: { text: string; center: number }[];
	/** Deux séries (Q115) : leurs noms, pour la légende ; null sinon */
	legend: string[] | null;
	/** Couleur de la seconde série, hachurée (Q117) ; null avec une seule série */
	secondColor: CourbeColor | null;
	/** Deux séries + `indicateurs:` (Q118) : le tableau, une colonne par série */
	indicatorTable: ComparisonScene | null;
	/**
	 * Barres empilées (outil 114) : les couches de bas en haut, chacune sa couleur
	 * ET son motif (lisible en noir et blanc), pour la légende ; absente sinon
	 */
	layers?: SceneLayer[];
	/**
	 * Une loi approchée par une loi à densité (L1d) : la courbe par-dessus les
	 * bâtons, x en catégories (le centre du bâton de k), y en probabilité ; la
	 * légende : la loi des bâtons, puis celle de la courbe. Absente sinon.
	 */
	overlay?: { points: ScenePoint[]; color: CourbeColor; legend: [string, string] };
	/**
	 * Le dessin d'un test d'une proportion aux conditions non remplies (L2d-bis) :
	 * les bâtons de B(n ; p₀), ceux de la p-valeur exacte en couleur ; absent sinon
	 */
	test?: BarTestOverlay;
}

/** Le test exact d'une proportion sur les bâtons de B(n ; p₀) (lois-post-bac L2d-bis) */
export interface BarTestOverlay {
	/** « p-valeur exacte ≈ 0,445 : P(X ⩽ 0) + P(X ⩾ 3) », en légende */
	pText: string;
	/** Valeurs coupées, valeur observée hors du dessin ; null sinon */
	note: string | null;
	/** La ligne qui définit la loi dans l'Atelier (« Ouvrir la loi ») */
	openLine: string;
}

/** Motif d'une couche de barres empilées, du plein aux croisillons */
export type LayerMotif = 'plein' | 'obliques' | 'horizontales' | 'croisillons';

export interface SceneLayer {
	name: string;
	color: CourbeColor;
	motif: LayerMotif;
}

export interface SceneSector {
	label: string;
	/** Degrés depuis midi, sens horaire */
	startAngle: number;
	endAngle: number;
	/** Contour fermé : centre, puis l'arc échantillonné (disque entier : l'arc seul) */
	polygon: ScenePoint[];
	colorIndex: number;
	/**
	 * Numéro de la ligne de légende (1 = première catégorie écrite) : relie le
	 * secteur à sa légende sans passer par la couleur (Q23, daltonisme et
	 * impression en noir et blanc)
	 */
	marker: number;
	/** Centre du repère : dans le secteur, ou hors du disque s'il est trop petit */
	markerPosition: ScenePoint;
	/**
	 * Trait vers un repère placé dehors, sinon null : il part du milieu du
	 * secteur, sort à l'aplomb, puis rejoint le repère (coudé : un repère
	 * écarté de ses voisins, Q54, aurait sinon un trait qui coupe le disque)
	 */
	leader: ScenePoint[] | null;
}

export interface SceneLegendItem {
	label: string;
	/** Ligne affichée : « Bus — 46,7 % » selon `étiquettes:` */
	text: string;
	/**
	 * `étiquettes: fractions` (outil 44) : la part simplifiée, écrite en étage
	 * à l'écran et au PDF ; absente pour 0 et 1, écrits en entier
	 */
	fraction?: { num: string; den: string };
	colorIndex: number;
	marker: number;
}

export interface PieScene extends SceneCommon {
	kind: 'circulaire';
	/** `forme: demi-disque` : diagramme semi-circulaire (outil 88) */
	half: boolean;
	sectors: SceneSector[];
	legend: SceneLegendItem[];
}

export interface SceneRect {
	label: string;
	lower: number;
	upper: number;
	/** Effectif (mode `axe`) ou nombre de carreaux (mode `carreaux`) */
	height: number;
	/** Effectif écrit dans le rectangle (`valeurs: oui`) */
	valueLabel: string;
	/**
	 * Classe mise en valeur : dans l'intervalle μ ± 2σ/√n de l'histogramme des
	 * moyennes d'échantillons (atelier, Q82). Absent ailleurs.
	 */
	highlighted?: boolean;
}

export interface HistogramScene extends SceneCommon {
	kind: 'histogramme';
	xMin: number;
	xMax: number;
	rects: SceneRect[];
	/**
	 * `axe` : amplitudes égales, axe « Effectif » gradué ; `carreaux` :
	 * amplitudes inégales (ou `légende:`), quadrillage et légende d'aire (Q26)
	 */
	mode: 'axe' | 'carreaux';
	/** Haut de l'axe vertical, dans l'unité de `height` */
	yMax: number;
	/** Graduations verticales (mode `axe` seulement) */
	ticks: SceneTick[];
	/** Graduations horizontales : les bornes des classes */
	xTicks: SceneTick[];
	/** Carreau du quadrillage : largeur en unités de x, valeur, légende */
	carreau: { width: number; value: number; legend: string } | null;
	/** Lignes du quadrillage (x en unités de x, y dans l'unité de `height`) */
	grid: { xs: number[]; ys: number[] };
	axisTitles: { x: string | null; y: string | null };
	color: CourbeColor;
	showValues: boolean;
	/** Deux séries (lot 5 PR c) : le nom écrit au-dessus de cet histogramme */
	seriesName?: string;
	/** Seconde série : rectangles hachurés (Q117), dans `hatchColor` */
	hatched?: boolean;
	hatchColor?: CourbeColor;
	/** Le second histogramme, même classes, même échelle, dessiné dessous */
	second?: HistogramScene;
	/** `indicateurs:` à deux séries (Q118) : le tableau, une colonne par série */
	indicatorTable?: ComparisonScene | null;
	/**
	 * Tirages d'une loi à densité (```simulation, manche 14) : hauteurs en
	 * densité, et la courbe de la loi superposée — celle du bloc ```loi
	 */
	densityCurve?: { points: ScenePoint[]; color: CourbeColor };
	/**
	 * Les échantillons de `.échantillons`, à retirer pour un autre n (théorème
	 * central limite, lois-post-bac L3g), posés par l'Atelier seul
	 * (`atelier/sample-means.ts`) : jamais par un bloc de document
	 */
	samples?: SampleMeansData;
}

/** Ce qu'il faut pour retirer les échantillons de `.échantillons` à un autre n (L3g) */
export interface SampleMeansData {
	/** La loi : deux listes (valeurs telles que lues) ou la loi retenue d'une variable */
	source:
		| { kind: 'listes'; values: number[]; probabilities: number[] }
		| { kind: 'loi'; variable: string; head: string };
	/** N */
	sampleCount: number;
	/** Le n tapé */
	sampleSize: number;
	seed: number;
	/** La ligne sans n (`.échantillons X 1000`) : « Écrire » y ajoute celui du curseur */
	prefix: string;
	/** σ > 0 : la courbe N(μ ; σ²/n) a un sens */
	curve: boolean;
}

export interface SceneReading {
	name: 'Q1' | 'Me' | 'Q3';
	/** Ordonnée de lecture, en % */
	percent: number;
	/** Abscisse lue sur le polygone */
	x: number;
	/** `Me ≈ 14,44` */
	text: string;
}

export interface CumulativeScene extends SceneCommon {
	kind: 'frequences-cumulees';
	xMin: number;
	xMax: number;
	/** Sommets du polygone : x en unités de x, y en % */
	points: ScenePoint[];
	xTicks: SceneTick[];
	/** Graduations verticales, de 0 à 100 % */
	ticks: SceneTick[];
	readings: SceneReading[];
	direction: StatChartDirection;
	axisTitles: { x: string | null; y: string };
	color: CourbeColor;
	/** Deux séries (lot 5 PR c) : leurs noms, pour la légende */
	legend?: string[];
	/** Le second polygone, sur les mêmes axes, en pointillés */
	second?: { points: ScenePoint[]; readings: SceneReading[]; color: CourbeColor };
	indicatorTable?: ComparisonScene | null;
}

export interface SceneCell {
	/** Texte affiché ; vide si la case est à compléter */
	text: string;
	/** Case à compléter (`masquer:`, ou `?` et les totaux qui en dépendent) */
	hidden: boolean;
	/** Ce que lit le lecteur d'écran à la place de `text` (« — » est muet), sinon null */
	srText: string | null;
}

export interface CrossTableScene extends SceneCommon {
	kind: 'tableau-croise';
	/** Coin haut-gauche, ou null */
	corner: string | null;
	/** Le coin tel que le lit un lecteur d'écran : `Sexe \ Régime` → « lignes : Sexe, colonnes : Régime » */
	cornerSpoken: string | null;
	/** Ce qu'annonce une case à compléter, dans la langue du document */
	hiddenLabel: string;
	/** En-têtes des colonnes, `Total` compris */
	columnHeaders: string[];
	/** Lignes, `Total` comprise : en-tête et cases */
	rows: { header: string; cells: SceneCell[] }[];
	/**
	 * Sous `.croiser L M` dans l'Atelier (lois-post-bac L2e) : la ligne du bouton
	 * « Tester l'indépendance », `.test indépendance ; L ; M` ; absente ailleurs
	 */
	independenceLine?: string;
	/** Sous `.croiser L M` dans l'Atelier (L2f, Q-L2-7) : la mosaïque du bouton « Mosaïque » ; absente ailleurs */
	mosaic?: MosaicScene;
}

export interface LawScene extends SceneCommon {
	kind: 'loi';
	/** Lettre de la variable (`G`) : en-têtes `gᵢ` et `P(G = gᵢ)` */
	variable: string;
	/** Valeurs telles qu'écrites, vrai signe moins, séparateur selon la langue */
	values: string[];
	/** Probabilités telles qu'écrites ; vides et marquées si à compléter */
	probabilities: SceneCell[];
	/** Ce qu'annonce une case à compléter, dans la langue du document */
	hiddenLabel: string;
	/** Loi binomiale de plus de 30 valeurs (Q138) : pas de tableau, les lignes seulement */
	tableHidden?: boolean;
	/** Loi binomiale trop large pour une ligne : tableau vertical (k, P(X = k)) */
	vertical?: boolean;
	/** Loi binomiale, `diagramme: oui` : les bâtons de la loi (I en couleur, Q140) */
	chart?: BarScene;
	/**
	 * Lois géométrique et de Poisson, `diagramme: oui` : « valeurs suivantes non représentées » ;
	 * χ²(ν), ν < 2 : « la courbe monte au-delà du cadre » (L1b) ; approximation dessinée :
	 * bâtons coupés ou absents (L1d-bis), écrite même sans dessin
	 */
	chartNote?: string;
	/** Loi à densité, `diagramme: oui` : la courbe et l'aire hachurée (PR b) */
	densityChart?: DensityScene;
	/**
	 * `répartition: oui` avec `diagramme: oui` (L1f) : la fonction de répartition,
	 * à côté de la courbe ou des bâtons ; absente sans dessin de la loi
	 */
	cdfChart?: CdfScene;
	/**
	 * L'Atelier (L1f-b) : `cdfChart` calculée mais repliée, montrée par le bouton
	 * « Répartition » de la ligne (`true`) ; absente partout ailleurs
	 */
	cdfHidden?: boolean;
	/**
	 * L'Atelier (L1g) : les poignées de l'aire, posées par les commandes de loi
	 * (`law-commands.ts`) ; absentes partout ailleurs (Q-L1-6)
	 */
	handles?: LawHandles;
	/**
	 * L'Atelier (L1h) : les lignes du bloc ```loi écrites par la commande de loi,
	 * pour refaire le dessin sur un autre cadre (`lawChartFor`) ; absentes ailleurs
	 */
	block?: readonly string[];
	/**
	 * L'Atelier (L1h) : la ligne de l'historique qui dessine cette loi. Une loi qui
	 * suit un curseur est redessinée à chaque cran : les poignées et le curseur de F
	 * gardent leur place d'une scène à l'autre de la même ligne. Absente ailleurs.
	 */
	lineKey?: string;
	/**
	 * Lois binomiale et géométrique (chantier calculatrice, K12a), loi donnée par
	 * un tableau (K12b) : pour chaque
	 * ligne de `indicators`, la valeur que la ligne arrondit, SANS arrondi —
	 * fraction exacte (`3/125`) quand elle est rationnelle, et toujours son flottant ;
	 * `null` : rien à rendre (ligne d'explication, seuil introuvable).
	 */
	indicatorValues?: IndicatorValue[];
}

/**
 * Le cadre du dessin d'une loi (L1h), ou `null` sans dessin : l'axe horizontal
 * et le haut de l'axe vertical de la densité ; le haut seul pour des bâtons.
 */
export function lawFrameOf(scene: LawScene): LawFrame | null {
	if (scene.densityChart !== undefined) {
		const { xMin, xMax, yMax } = scene.densityChart;
		return { xMin, xMax, yMax };
	}
	if (scene.chart !== undefined) return { xMin: 0, xMax: 0, yMax: scene.chart.yMax };
	return null;
}

/** Le plus petit cadre qui contient les deux (L1h : le dessin s'élargit pendant le glissé) */
export function unitedLawFrame(a: LawFrame, b: LawFrame): LawFrame {
	return {
		xMin: Math.min(a.xMin, b.xMin),
		xMax: Math.max(a.xMax, b.xMax),
		yMax: Math.max(a.yMax, b.yMax)
	};
}

/** La valeur sans arrondi d'une ligne d'indicateurs d'une loi (`LawScene.indicatorValues`) */
export type IndicatorValue = { fraction?: string; float: number } | null;

/**
 * Tableau d'effectifs (```effectifs, Q125-Q129) : une ligne des valeurs, une
 * ligne par grandeur ; vertical au-delà de 12 valeurs (`vertical`).
 */
export interface FrequencyTableScene extends SceneCommon {
	kind: 'effectifs';
	/** Légende du tableau : le titre de l'auteur, sinon « Tableau des effectifs » */
	caption: string;
	/** « Valeur » ou « Classe » */
	valueHeader: string;
	/** Les valeurs (ou classes), puis « Total » si la colonne est là */
	columns: string[];
	/** Une ligne par grandeur ; une case vide pour le total d'un cumul ; `hidden` : à compléter */
	rows: { header: string; cells: string[]; hidden: boolean[] }[];
	/** Ce qu'annonce une case à compléter (`masquer:`, Q130) */
	hiddenLabel: string;
	vertical: boolean;
	/** Ce que lit le lecteur d'écran dans une case vide (« sans objet ») */
	emptyLabel: string;
}

/**
 * Comparer deux séries (atelier, `.comparer`, v2 lot 5, Q112) : une ligne par
 * indicateur, une colonne par série. Jamais produite par un bloc (pour l'instant).
 */
export interface ComparisonScene extends SceneCommon {
	kind: 'comparaison';
	/** Noms des séries : en-têtes des colonnes */
	columns: string[];
	/** `groupStart` : première ligne d'un groupe (moyenne, médiane, minimum) */
	rows: { id: IndicatorRowId; header: string; cells: string[]; groupStart: boolean }[];
	/**
	 * `.comparer` (lois-post-bac L3d) : les boîtes des séries, empilées sur un même
	 * axe, sous le tableau ; absentes pour un bloc à deux séries
	 */
	boxes?: BoxPlotScene;
}

/** Une valeur simulée : une ligne du tableau */
export interface SimulationRow {
	/** Valeur telle qu'écrite, vrai signe moins, séparateur selon la langue */
	value: string;
	/** Effectif observé */
	count: string;
	/** Fréquence observée, au millième */
	frequency: string;
	/** Probabilité telle qu'écrite */
	probability: string;
}

/**
 * Bloc ```simulation, mode `tirages` (v2, lot 3) : effectifs et fréquences
 * observés à côté des probabilités. La graine fixe les tirages : l'écran et le
 * PDF montrent les mêmes nombres.
 */
export interface SimulationScene extends SceneCommon {
	kind: 'simulation';
	/** Lettre de la variable (`G`) : en-tête `gᵢ` */
	variable: string;
	/** « Simulation de 600 tirages (graine 42) » */
	caption: string;
	/** En-têtes des trois colonnes après celle des valeurs */
	headers: { count: string; frequency: string; probability: string };
	rows: SimulationRow[];
}

/**
 * Moyenne des tirages selon leur nombre (atelier, `.fréquence`, Q81) : la loi
 * des grands nombres. Jamais produite par un bloc ubumark.
 */
export interface MeanScene extends SceneCommon {
	kind: 'moyenne-selon-n';
	/** 1 et le nombre de tirages */
	xMin: number;
	xMax: number;
	yMin: number;
	yMax: number;
	/** Moyenne des x premiers tirages ; au plus `RUNNING_MEAN_MAX_POINTS` points */
	points: ScenePoint[];
	xTicks: SceneTick[];
	/** Graduations verticales, de `yMin` à `yMax` */
	ticks: SceneTick[];
	/**
	 * La droite y = E(X), en pointillés ; absente pour la fréquence observée de
	 * la calculatrice (décision 17 : aucune probabilité théorique affichée)
	 */
	reference?: { value: number; label: string };
	axisTitles: { x: string; y: string };
	color: CourbeColor;
}

/**
 * Cent intervalles de confiance (atelier, `.confiance p = 0,3 ; n 50 ; 100 fois`,
 * chantier lois-post-bac, L2h) : l'un sous l'autre, la vraie valeur en trait
 * vertical, ceux qui la manquent en rouge. Jamais produite par un bloc ubumark :
 * dessinée par `ConfidenceIntervalsChart.svelte`, pas par `StatChart`.
 */
export interface ConfidenceIntervalsScene extends SceneCommon {
	kind: 'intervalles';
	/** L'axe horizontal : la valeur du paramètre */
	xMin: number;
	xMax: number;
	xTicks: SceneTick[];
	/** La vraie valeur, et son étiquette (`p = 0,3`, `μ = 3,5`) */
	truth: { value: number; label: string };
	/** Dans l'ordre des tirages, de haut en bas */
	intervals: { low: number; high: number; estimate: number; contains: boolean }[];
	/** Au-delà de 200 intervalles : traits fins, sans espace (phase 0 § 6) */
	dense: boolean;
	/** « 94 intervalles sur 100 contiennent p = 0,3 (on en attend 95 % en moyenne). » */
	reading: string;
	/** La ligne qui refait le tirage avec une autre graine (bouton « Retirer ») */
	redrawLine: string;
	axisTitle: string;
}

/**
 * Courbe de densité (lois à densité, manche 13, PR b), en unités de la loi :
 * x de `xMin` à `xMax`, y de 0 à `yMax` ; l'aire hachurée est un polygone fermé.
 */
export interface DensityScene extends SceneCommon {
	kind: 'densite';
	xMin: number;
	xMax: number;
	yMax: number;
	points: ScenePoint[];
	/** L'aire de la probabilité choisie, ou null */
	area: ScenePoint[] | null;
	/**
	 * Le quantile qui ouvre `probabilités:` (L1c) : sa probabilité écrite dans
	 * l'aire, une flèche vers chaque valeur pointée sur l'axe ; `side` : le côté
	 * de la flèche où s'écrit la valeur
	 */
	quantile?: {
		probability: ScenePoint & { text: string };
		marks: { x: number; text: string; side: 'left' | 'right' }[];
	};
	xTicks: SceneTick[];
	ticks: SceneTick[];
	axisTitles: { x: string | null; y: string };
	color: CourbeColor;
	/** Une loi approchée par une autre (L1d) : la seconde courbe, en pointillés ; absente sinon */
	second?: { points: ScenePoint[]; color: CourbeColor };
	/** Avec `second` : la loi de la courbe pleine, puis celle des pointillés */
	legend?: [string, string];
	/** Le dessin d'un test (L2d) : la valeur observée, la p-valeur, la région de rejet */
	test?: TestOverlay;
}

/** Une valeur marquée sur l'axe d'un test (L2d) */
export interface TestMark {
	x: number;
	/** « t ≈ 2,2 », « 2,045 » */
	text: string;
	/** Hors du cadre : le bord où une flèche la montre ; null dans le cadre */
	beyond: 'left' | 'right' | null;
}

/**
 * Le dessin d'un test sur la loi de sa statistique sous H₀ (lois-post-bac L2d,
 * phase 0 du lot 2 § 3) ; pas de curseur (Q-L2-6)
 */
export interface TestOverlay {
	/** La valeur observée : un trait vertical plein */
	observed: TestMark;
	/**
	 * L'aire de la p-valeur, coloriée (les deux queues reliées par l'axe si le
	 * test est bilatéral) ; null quand elle est hors du cadre
	 */
	pArea: ScenePoint[] | null;
	/** « p-valeur ≈ 0,036 », en légende */
	pText: string;
	/** Avec un seuil : les bornes en pointillé, la zone hachurée légèrement ; null sans seuil */
	rejection: { area: ScenePoint[] | null; bounds: TestMark[]; text: string } | null;
	/** La ligne qui définit la loi dans l'Atelier (« Ouvrir la loi ») */
	openLine: string;
	/** Un test du khi-deux (L2e) : son tableau observé / attendu / contributions ; absent sinon */
	chiTable?: ChiSquaredTableScene;
	/** Un khi-deux d'indépendance (L2f) : la mosaïque, dessinée d'office ; absente sinon */
	mosaic?: MosaicScene;
}

/** Une case du tableau d'un khi-deux : observé, attendu sous H₀, contribution (O − E)²/E */
export interface ChiSquaredCell {
	observed: string;
	expected: string;
	contribution: string;
	/** La plus grande contribution du tableau (une seule case), en gras */
	largest: boolean;
	/** Effectif attendu sous `MIN_EXPECTED_COUNT` : un astérisque */
	small: boolean;
}

/**
 * Le tableau d'un test du khi-deux (lois-post-bac L2e, phase 0 du lot 2 § 4).
 * Adéquation (`classes`) : une colonne par classe, trois lignes (observé,
 * attendu, contribution). Indépendance (`croise`) : le tableau croisé, les trois
 * nombres dans chaque case.
 */
export interface ChiSquaredTableScene {
	layout: 'classes' | 'croise';
	/** `L \\ M` pour un tableau croisé ; null pour l'adéquation */
	corner: string | null;
	columnHeaders: string[];
	/** Les modalités de la première liste (indépendance) ; vide pour l'adéquation */
	rowHeaders: string[];
	/** Une ligne par modalité (indépendance) ; une seule ligne (adéquation) */
	cells: ChiSquaredCell[][];
	/** Ce que disent les cases (indépendance) ; la note de l'astérisque ; null sans elle */
	legend: string | null;
	note: string | null;
}

/**
 * Fonction de répartition F d'une loi (L1f, phase 0 § 6b), sur l'axe horizontal
 * du dessin de la loi, y de 0 à 1 : la courbe d'une loi à densité (`points`),
 * l'escalier d'une loi discrète (`steps`).
 */
export interface CdfScene extends SceneCommon {
	kind: 'repartition';
	xMin: number;
	xMax: number;
	yMax: number;
	/** Loi à densité : la courbe de F ; null pour une loi discrète */
	points: ScenePoint[] | null;
	/**
	 * Loi discrète : les paliers, F vaut `y` sur [from ; to[ — point plein à
	 * gauche, ouvert à droite (sauf au bord du cadre) ; null pour une loi à densité
	 */
	steps: { from: number; to: number; y: number }[] | null;
	/**
	 * Le quantile qui ouvre `probabilités:` lu sur F (§ 6e) : de `level` sur
	 * l'axe vertical jusqu'à la courbe, puis jusqu'à x sur l'axe ; absente sinon
	 */
	readings?: { x: number; level: number; levelText: string; text: string }[];
	xTicks: SceneTick[];
	ticks: SceneTick[];
	axisTitles: { x: string | null; y: string };
	color: CourbeColor;
	/**
	 * Le curseur qui relie les deux dessins (L1f-b, phase 0 § 6f) : ses
	 * positions de gauche à droite, et le rang de départ (la médiane) ; absent :
	 * pas de curseur (deux lois superposées, Q-F-2)
	 */
	cursor?: { stops: CdfCursorStop[]; start: number };
}

/** Une position du curseur de la fonction de répartition (L1f-b) */
export interface CdfCursorStop {
	x: number;
	/** x écrit (« 1,2 », « −1,5 ») */
	xText: string;
	/** F(x) */
	level: number;
	/** F(x) en court, pour l'axe vertical (« 0,885 », « 1 », « 3,2 × 10⁻⁵ ») */
	levelText: string;
	/** « F(1,2) = P(Y ⩽ 1,2) ≈ 0,885 », écrit comme `P(Y ⩽ 1,2)` tapé */
	text: string;
}

/**
 * Nuage de points (```nuage, manche 15) : x de `xMin` à `xMax`, y de `yMin` à
 * `yMax`, axes adaptés aux données (Q171) ; les axes se croisent en
 * (`xMin` ; `yMin`), où aboutissent les pointillés des prévisions.
 */
export interface ScatterScene extends SceneCommon {
	kind: 'nuage';
	xMin: number;
	xMax: number;
	yMin: number;
	yMax: number;
	points: ScenePoint[];
	xTicks: SceneTick[];
	/** Graduations verticales, de `yMin` à `yMax` */
	ticks: SceneTick[];
	axisTitles: { x: string; y: string };
	color: CourbeColor;
	/** Droite des moindres carrés, sur toute la largeur du cadre ; null sans `ajustement:` */
	line: [ScenePoint, ScenePoint] | null;
	/** Point moyen G, placé (`indicateurs: point moyen`), sinon null */
	mean: ScenePoint | null;
	/** Points (x ; ŷ) des prévisions qui ont une solution, pointillés vers les deux axes */
	predictions: ScenePoint[];
	/**
	 * Changement de variable (PR b) : la relation retrouvée, en morceaux coupés
	 * là où elle n'est pas définie ou sort du cadre ; null sinon
	 */
	curve: ScenePoint[][] | null;
	/**
	 * Les points qu'on déplace (lois-post-bac, L3e), posés par l'Atelier seul sous
	 * `.ajustement` (`atelier/scatter-drag.ts`) : jamais par un bloc de document
	 */
	drag?: ScatterDragData;
	/**
	 * Carrés des écarts (L3f), posés par l'Atelier seul : pour chaque point, sa
	 * valeur `fitted` sur la droite ; le côté du carré est l'écart vertical
	 */
	squares?: ScatterSquare[];
	/** Droite à la main (L3f) : coupée au cadre (null si elle n'y passe pas), ses deux poignées */
	hand?: { line: [ScenePoint, ScenePoint] | null; handles: [ScenePoint, ScenePoint] };
}

/** Ce que tient le geste ou le clavier dans un nuage qu'on déplace (L3f) : un point, ou une poignée de la droite à la main */
export interface ScatterTarget {
	readonly kind: 'point' | 'hand';
	readonly index: number;
}

/** Le carré d'un écart (L3f) : le point (x ; y) et sa valeur sur la droite */
export interface ScatterSquare {
	x: number;
	y: number;
	fitted: number;
}

/** Ce qu'il faut pour glisser les points d'un nuage (L3e) */
export interface ScatterDragData {
	/** Les valeurs de la ligne tapée, en langue interne (point décimal) */
	xs: string[];
	ys: string[];
	/** Les prévisions de la ligne, recopiées par « Écrire » */
	predictions: { axis: 'x' | 'y'; value: string }[];
	/** Le pas d'aimantation de chaque axe */
	units: { x: number; y: number };
}

/** Une boîte d'une boîte à moustaches, prête à dessiner */
export interface BoxPlotSceneBox {
	/** null : boîte sans nom (pas d'étiquette) */
	name: string | null;
	/** Minimum, Q1, médiane, Q3, maximum */
	values: [number, number, number, number, number];
	/** Les mêmes, écrits selon la langue (`valeurs: oui`) */
	labels: string[];
	/**
	 * Rangée de chaque étiquette sous la boîte (0 = la plus proche) : deux valeurs
	 * proches ne s'écrivent pas l'une sur l'autre
	 */
	valueRows: number[];
	/** Boîte à construire par l'élève (`placer:`) : jamais dessinée, son nom seul */
	toPlace?: true;
}

/**
 * Boîtes à moustaches (```boite-a-moustaches) : horizontales, empilées dans
 * l'ordre de l'auteur ; un seul axe en bas, de `xMin` à `xMax`.
 */
export interface BoxPlotScene extends SceneCommon {
	kind: 'boite-a-moustaches';
	xMin: number;
	xMax: number;
	xTicks: SceneTick[];
	/** `titre:` du bloc, sous l'axe ; null sans titre */
	axisTitle: string | null;
	boxes: BoxPlotSceneBox[];
	showValues: boolean;
	/** Place de chaque boîte en hauteur, dans l'ordre de `boxes` */
	bands: BoxPlotBand[];
	color: CourbeColor;
}

/**
 * Place d'une boîte en hauteur, en px depuis le haut du cadre (`pixelSize`) ; le
 * PDF la met à l'échelle de sa largeur
 */
export interface BoxPlotBand {
	/** Ligne de base du nom ; null quand aucune boîte n'a de nom */
	nameY: number | null;
	/** Haut et bas de la boîte */
	top: number;
	bottom: number;
	/** Ligne de base de chaque rangée d'étiquettes de valeurs (`valueRows`) */
	valueY: number[];
}

export type StatChartScene =
	| BoxPlotScene
	| ConfidenceIntervalsScene
	| ScatterScene
	| DensityScene
	| CdfScene
	| FrequencyTableScene
	| ComparisonScene
	| SimulationScene
	| MeanScene
	| LawScene
	| BarScene
	| PieScene
	| HistogramScene
	| CumulativeScene
	| CrossTableScene;

export interface StatChartSceneOptions {
	/** Langue du document : séparateur décimal */
	locale?: ContentLocale;
	/**
	 * Écran étroit (barres, boîtes à moustaches) : largeur du cadre réellement
	 * dessiné, en px, à la place de celle de `taille:`. Les noms inclinés, les
	 * graduations automatiques et les rangées de valeurs sont décidés pour elle
	 * (écart E46 : le dessin n'est plus rétréci, son texte garde sa taille).
	 */
	plotWidth?: number;
	/** Largeur d'un caractère d'un nom de catégorie à l'écran, en px (barres) */
	labelCharPx?: number;
}

// ============================================================================
// CONSTANTES
// ============================================================================

/** Couleurs des secteurs, dans cet ordre, reprises au-delà (Q21) */
export const PIE_PALETTE_SIZE = 7;

/** Hauteur / largeur du cadre des barres : partagé avec le Typst */
export const STAT_CHART_ASPECT_RATIO = 3 / 4;

/** Écart visé entre deux graduations, en px */
const TICK_TARGET_PX = 40;

/** Largeur d'une barre, en part de sa catégorie */
const BAR_WIDTH = 0.6;

/** Largeur d'un bâton fin (`asSticks`), en part de sa catégorie */
const STICK_WIDTH = 0.08;

/** Un bâton n'est jamais plus fin que 3 px, même avec 40 valeurs (revue de V241) */
const STICK_MIN_PX = 3;

/**
 * Le diagramme en bâtons de la calculatrice (V241) : chaque barre devient un
 * bâton fin, centré au même endroit. Les barres des exercices ne changent pas.
 * Deux séries ou des barres empilées restent des barres : leurs bâtons se
 * superposeraient au centre de la catégorie.
 */
export function asSticks(scene: BarScene): BarScene {
	if (scene.legend !== null || scene.layers !== undefined) return scene;
	const bandPx = scene.pixelSize.width / Math.max(1, scene.labels.length);
	const width = Math.min(BAR_WIDTH, Math.max(STICK_WIDTH, STICK_MIN_PX / bandPx));
	return {
		...scene,
		bars: scene.bars.map((bar) => {
			const center = (bar.left + bar.right) / 2;
			return { ...bar, left: center - width / 2, right: center + width / 2 };
		})
	};
}

/** Au-delà, les noms de catégories sont inclinés */
const FLAT_LABELS_MAX = 6;

/**
 * Largeur moyenne d'un caractère à 11 px, pour savoir si un nom tient à plat ;
 * partagée avec `StatChart.svelte`, qui en déduit la place d'un nom incliné.
 */
export const STAT_CHART_CHAR_PX = 6.5;

/** En dessous de cet angle, le repère d'un secteur est placé hors du disque */
const MARKER_INSIDE_MIN_DEGREES = 20;

/** Distance au centre d'un repère intérieur, extérieur, et bout du trait (rayon = 1) */
const MARKER_INSIDE_RADIUS = 0.62;
const MARKER_OUTSIDE_RADIUS = 1.2;
const LEADER_ELBOW_RADIUS = 1.05;

/** Rayon d'un repère numéroté : à l'écran (px), dans le PDF (cm) */
export const PIE_MARKER_PX = 9;
export const PIE_MARKER_CM = 0.17;

/**
 * Le même, en rayons du disque, ARRONDI AU-DESSUS du plus grand des rendus :
 * 0,17 cm sur un disque de 1,35 cm (PDF, petite taille) ≈ 0,126 ; 9 px sur
 * 105 px (écran, petite taille) ≈ 0,086. Un test le recalcule depuis les tailles.
 */
export const PIE_MARKER_RADIUS = 0.13;

/** Pas d'échantillonnage des arcs, en degrés */
const ARC_STEP_DEGREES = 3;

/** Demi-disque : départ du premier secteur, à gauche (degrés depuis midi) */
const HALF_START = 270;

// Titres des genres de blocs : `STAT_TEXT[locale].kind` (stat-chart-text.ts)

/** Nom de la ligne et de la colonne des totaux */
const TOTAL = 'Total';

/** Textes lus par le lecteur d'écran d'un tableau croisé, selon la langue du document */
const CROSS_TABLE_SPOKEN: Record<
	ContentLocale,
	{ title: string; hidden: string; undefined: string; rows: string; columns: string }
> = {
	fr: {
		title: 'Tableau croisé',
		hidden: 'case à compléter',
		undefined: 'non définie',
		rows: 'lignes',
		columns: 'colonnes'
	},
	en: {
		// Q122 : « Two-way table », le nom du dictionnaire
		title: STAT_TEXT.en.kind['tableau-croise'],
		hidden: 'blank cell',
		undefined: 'undefined',
		rows: 'rows',
		columns: 'columns'
	}
};

// ============================================================================
// FORMATAGE
// ============================================================================

/** Arrondi à `decimals` décimales, zéros inutiles retirés, séparateur selon la langue. */
function formatRounded(value: number, decimals: number, locale: ContentLocale): string {
	// `roundNumber` lit le décimal écrit : 100 × 23 / 80 = 28,749999… en flottant s'arrondit
	// à 28,8 comme 28,75 (écart L114).
	return formatTick(roundNumber(value, decimals), locale);
}

/** `= 15,75` / `≈ 14,44` : la règle du module statistique (Q13) */
function formatIndicatorValue(value: number, locale: ContentLocale): string {
	return formatApproxValue(value, locale);
}

/** Valeur telle qu'écrite par l'auteur : effectif, ou pourcentage. */
function formatValue(value: number, unit: StatChartUnit, locale: ContentLocale): string {
	const text = formatTick(value, locale);
	return unit === 'pourcentages' ? `${text}${STAT_TEXT[locale].percent}` : text;
}

// ============================================================================
// BARRES
// ============================================================================

/** Lignes du tableau d'indicateurs d'un bloc à deux séries, dans l'ordre de l'auteur */
const INDICATOR_ROWS: Record<StatChartIndicator, IndicatorRowId[]> = {
	effectif: ['count'],
	moyenne: ['mean'],
	mediane: ['median'],
	quartiles: ['q1', 'q3'],
	'ecart-interquartile': ['iqr'],
	etendue: ['range'],
	'ecart-type': ['deviation'],
	'classe-mediane': []
};

/** Hauteur d'écran sous laquelle un morceau empilé n'écrit pas sa valeur (texte de 12 px) */
const LAYER_VALUE_MIN_PX = 12;
/** Motifs des couches, de bas en haut (outil 114) */
export const LAYER_MOTIFS: readonly LayerMotif[] = [
	'plein',
	'obliques',
	'horizontales',
	'croisillons'
];
/** Teintes des couches : celle de `couleur:` d'abord, puis les suivantes, sans doublon */
export const LAYER_COLORS: readonly CourbeColor[] = ['bleu', 'orange', 'vert', 'violet', 'rouge'];

/** Couleurs et motifs des couches d'un diagramme empilé */
function sceneLayers(names: readonly string[], first: CourbeColor): SceneLayer[] {
	const colors = [first, ...LAYER_COLORS.filter((c) => c !== first)];
	return names.map((name, k) => ({ name, color: colors[k], motif: LAYER_MOTIFS[k] }));
}

/**
 * Barres empilées (outil 114) : une barre par catégorie, faite de ses morceaux
 * posés l'un sur l'autre ; l'axe monte jusqu'au plus grand total. Une couche à
 * 0 n'a pas de morceau ; `valeurs: oui` écrit chaque morceau, jamais le total.
 */
function buildStackedBarScene(
	spec: StatChartSpec,
	layers: NonNullable<StatChartSpec['layers']>,
	locale: ContentLocale,
	options: StatChartSceneOptions
): BarScene {
	const height = COURBE_PIXEL_WIDTH[spec.size] * STAT_CHART_ASPECT_RATIO;
	const width = options.plotWidth ?? COURBE_PIXEL_WIDTH[spec.size];
	const labelCharPx = options.labelCharPx ?? STAT_CHART_CHAR_PX;
	const count = spec.data.length;
	const maxValue = Math.max(...spec.data.map((d) => d.value)) || 1;
	const { yMax, ticks } = spec.axis
		? writtenAxis(spec.axis, locale)
		: valueAxis(maxValue, height, spec.unit, locale);

	const margin = (1 - BAR_WIDTH) / 2;
	const bars: SceneBar[] = spec.data.flatMap((d, i) => {
		let base = 0;
		return layers.values[i].flatMap((value, k) => {
			const bottom = base;
			base += value;
			if (value === 0) return [];
			// Morceau trop mince pour sa valeur : elle chevaucherait celle du voisin
			const tall = (value / yMax) * height >= LAYER_VALUE_MIN_PX;
			return [
				{
					label: shownLabel(d.label, locale),
					layer: k,
					...(bottom > 0 && { base: bottom }),
					value,
					valueLabel: tall ? formatValue(value, spec.unit, locale) : '',
					left: i + margin,
					right: i + margin + BAR_WIDTH
				}
			];
		});
	});
	const labels = spec.data.map((d, i) => ({ text: shownLabel(d.label, locale), center: i + 0.5 }));
	const longest = Math.max(...spec.data.map((d) => d.label.length));
	const rotateLabels = count > FLAT_LABELS_MAX || longest * labelCharPx > width / count;
	const listed = spec.data.map(
		(d, i) =>
			`${shownLabel(d.label, locale)} — ${layers.names
				.map((name, k) => `${name} ${formatValue(layers.values[i][k], spec.unit, locale)}`)
				.join(', ')}`
	);

	return {
		kind: 'barres',
		title: spec.title,
		accessibleTitle: STAT_TEXT[locale].kind.stacked,
		description:
			spec.description ??
			`${STAT_TEXT[locale].kind.stacked}${STAT_TEXT[locale].colon}${listed.join(' ; ')}.`,
		pixelSize: { width, height },
		bars,
		yMax,
		ticks,
		axisTitles: {
			x: spec.axes.x,
			y:
				spec.axes.y ??
				(spec.unit === 'pourcentages'
					? STAT_TEXT[locale].axis.relative
					: STAT_TEXT[locale].axis.count)
		},
		color: spec.color,
		showValues: spec.showValues,
		rotateLabels,
		longestLabel: longest,
		labels,
		legend: null,
		secondColor: null,
		indicatorTable: null,
		indicators: [],
		layers: sceneLayers(layers.names, spec.color)
	};
}

function buildBarScene(
	spec: StatChartSpec,
	locale: ContentLocale,
	options: StatChartSceneOptions = {}
): BarScene {
	if (spec.layers) return buildStackedBarScene(spec, spec.layers, locale, options);
	// La hauteur reste celle de `taille:` : seul le cadre se resserre (`plotWidth`)
	const height = COURBE_PIXEL_WIDTH[spec.size] * STAT_CHART_ASPECT_RATIO;
	const width = options.plotWidth ?? COURBE_PIXEL_WIDTH[spec.size];
	const labelCharPx = options.labelCharPx ?? STAT_CHART_CHAR_PX;
	const two = spec.twoSeries;
	const count = spec.data.length;

	// Deux séries (Q116) : effectifs, ou fréquences en % au dixième
	const unit: StatChartUnit = two?.display === 'fréquences' ? 'pourcentages' : spec.unit;
	const shown = (series: 0 | 1, i: number): number => {
		if (two === null) return spec.data[i].value;
		const c = two.counts[series][i];
		if (two.display === 'effectifs') return c;
		const total = two.counts[series].reduce((a, b) => a + b, 0);
		return total === 0 ? 0 : Math.round((1000 * c) / total) / 10;
	};
	const seriesList: (0 | 1)[] = two === null ? [0] : [0, 1];
	const values = seriesList.flatMap((s) => spec.data.map((_, i) => shown(s, i)));
	const maxValue = Math.max(...values) || 1;

	const { yMax, ticks } = spec.axis
		? writtenAxis(spec.axis, locale)
		: spec.chooseScale
			? mutedAxis(locale)
			: valueAxis(maxValue, height, unit, locale);
	const toPlace = new Set(spec.toPlace ?? []);
	const solved = new Set(spec.solvedBars ?? []);

	const margin = (1 - BAR_WIDTH) / 2;
	const barWidth = BAR_WIDTH / seriesList.length;
	const bars: SceneBar[] = spec.data.flatMap((d, i) =>
		seriesList.map((s) => {
			const left = i + margin + s * barWidth;
			const value = shown(s, i);
			return {
				label: shownLabel(d.label, locale),
				...(two !== null && { series: s }),
				...(toPlace.has(i) && { toPlace: true as const }),
				...(solved.has(i) && { solved: true as const }),
				value,
				valueLabel: formatValue(value, unit, locale),
				left,
				right: left + barWidth
			};
		})
	);
	const labels = spec.data.map((d, i) => ({ text: shownLabel(d.label, locale), center: i + 0.5 }));

	const bandPx = width / count;
	const longest = Math.max(...spec.data.map((d) => d.label.length));
	const rotateLabels = count > FLAT_LABELS_MAX || longest * labelCharPx > bandPx;

	// Barre à construire : son effectif n'est jamais dit avant la correction
	const listed = spec.data.map((d, i) =>
		two === null
			? `${shownLabel(d.label, locale)} ${toPlace.has(i) ? STAT_TEXT[locale].toBuild : formatValue(d.value, spec.unit, locale)}`
			: `${shownLabel(d.label, locale)} — ${two.names[0]} ${formatValue(shown(0, i), unit, locale)}, ${two.names[1]} ${formatValue(shown(1, i), unit, locale)}`
	);

	let indicatorTable: ComparisonScene | null = null;
	if (two !== null && two.values !== null && spec.indicators.length > 0) {
		const summaries = two.values.map((v, s) => ({
			name: two.names[s],
			summary: describeList(v)
		}));
		if (summaries.every((s) => s.summary !== null)) {
			indicatorTable = buildComparisonScene(
				summaries.map((s) => ({ name: s.name, summary: s.summary! })),
				locale,
				spec.indicators.flatMap((indicator) => INDICATOR_ROWS[indicator])
			);
		}
	}

	return {
		kind: 'barres',
		title: spec.title,
		accessibleTitle: STAT_TEXT[locale].kind.barres,
		description:
			spec.description ??
			`${STAT_TEXT[locale].kind.barres}${STAT_TEXT[locale].colon}${listed.join(two === null ? ', ' : ' ; ')}.`,
		pixelSize: { width, height },
		bars,
		yMax,
		ticks,
		...(spec.chooseScale && !spec.axis && { scaleToChoose: true as const }),
		axisTitles: {
			x: spec.axes.x,
			y:
				spec.axes.y ??
				(unit === 'pourcentages' ? STAT_TEXT[locale].axis.relative : STAT_TEXT[locale].axis.count)
		},
		color: spec.color,
		showValues: spec.showValues,
		rotateLabels,
		longestLabel: longest,
		labels,
		legend: two === null ? null : [...two.names],
		// La seconde série dans une autre teinte, hachurée (Q117)
		secondColor: two === null ? null : spec.color === 'orange' ? 'bleu' : 'orange',
		indicatorTable,
		indicators: two === null ? barIndicators(spec, locale) : []
	};
}

/** Axe vertical depuis 0, au pas automatique ; entier pour des effectifs. */
function valueAxis(
	maxValue: number,
	heightPx: number,
	unit: StatChartUnit,
	locale: ContentLocale
): { yMax: number; ticks: SceneTick[] } {
	const automatic = computeGridStep(heightPx / maxValue, { targetPx: TICK_TARGET_PX }).major;
	// Un effectif est entier : un axe « Effectif » gradué en 0,5 serait faux
	// (revue du lot 2). Les pas automatiques valent 1, 2 ou 5 × 10^k : au moins 1 reste propre.
	const step = unit === 'effectifs' ? Math.max(1, automatic || 1) : automatic || maxValue;
	const tickCount = Math.ceil(maxValue / step - 1e-9);
	const ticks = Array.from({ length: tickCount + 1 }, (_, i) => ({
		value: i * step,
		label: formatTick(i * step, locale)
	}));
	return { yMax: tickCount * step, ticks };
}

/** Axe vertical écrit par le prof (`axe: 0 à 20, de 2 en 2`) */
function writtenAxis(
	axis: StatChartAxis,
	locale: ContentLocale
): { yMax: number; ticks: SceneTick[] } {
	const ticks = Array.from({ length: axis.max / axis.step + 1 }, (_, i) => ({
		value: i * axis.step,
		label: formatTick(i * axis.step, locale)
	}));
	return { yMax: axis.max, ticks };
}

/**
 * Échelle à choisir (`axe: à choisir`) : `SCALE_TICKS` graduations sans nombres,
 * tant que l'élève n'a pas choisi ce que vaut une graduation
 */
function mutedAxis(locale: ContentLocale): { yMax: number; ticks: SceneTick[] } {
	const { yMax, ticks } = writtenAxis({ max: SCALE_TICKS, step: 1 }, locale);
	return { yMax, ticks: ticks.map((t) => ({ ...t, label: '' })) };
}

/** Indicateurs d'une série à effectifs dont les catégories sont des nombres (Q28). */
function barIndicators(spec: StatChartSpec, locale: ContentLocale): string[] {
	if (spec.indicators.length === 0) return [];
	// Fraction.parse lit `0,5` comme `1/3` : la moyenne part des valeurs EXACTES ;
	// au-delà de 15 chiffres, il renonce et la lecture décimale prend le relais
	const values = spec.data.map(
		(d) => Fraction.parse(d.label)?.toNumber() ?? Number(d.label.replace(',', '.'))
	);
	const outcome = summarizeTable(
		values,
		spec.data.map((d) => d.value)
	);
	// Le parseur a vérifié les catégories numériques ; une défaillance ici est un bug
	if (outcome === null || !outcome.ok) return [];
	const s = outcome.value.summary;
	const v = (value: number) => formatIndicatorValue(value, locale);
	return spec.indicators.flatMap((indicator) => {
		switch (indicator) {
			case 'effectif':
				return [STAT_TEXT[locale].total(formatTick(s.count, locale))];
			case 'moyenne':
				return [`${STAT_TEXT[locale].rows.mean} ${v(s.mean)}`];
			case 'mediane':
				return [`${STAT_TEXT[locale].rows.median} ${v(s.median)}`];
			case 'quartiles':
				return [`Q1 ${v(s.q1)}`, `Q3 ${v(s.q3)}`];
			case 'ecart-interquartile':
				return [`${STAT_TEXT[locale].rows.iqr} ${v(s.iqr)}`];
			case 'etendue':
				return [`${STAT_TEXT[locale].rows.range} ${v(s.range)}`];
			case 'ecart-type':
				return [`${STAT_TEXT[locale].rows.deviation} ${v(s.deviation)}`];
			case 'classe-mediane':
				return [];
		}
	});
}

// ============================================================================
// CIRCULAIRE
// ============================================================================

/** Point du cercle unité à `degrees` depuis midi, sens horaire (y vers le haut). */
function onCircle(degrees: number): ScenePoint {
	const radians = (degrees * Math.PI) / 180;
	return { x: Math.sin(radians), y: Math.cos(radians) };
}

function sectorPolygon(start: number, end: number): ScenePoint[] {
	const steps = Math.max(1, Math.ceil((end - start) / ARC_STEP_DEGREES));
	const arc = Array.from({ length: steps + 1 }, (_, i) =>
		onCircle(start + ((end - start) * i) / steps)
	);
	// Un disque entier n'a pas de rayon : passer par le centre tracerait un
	// trait de bordure du centre vers midi
	return end - start >= 360 ? arc : [{ x: 0, y: 0 }, ...arc];
}

/** Valeur affichée par la légende selon `étiquettes:`, ou null (`aucune`). */
function shownValue(
	labels: StatChartLabels,
	value: string,
	percent: string,
	angle: string,
	fraction: string
): string | null {
	switch (labels) {
		case 'aucune':
			return null;
		case 'effectifs':
			return value;
		case 'angles':
			return angle;
		case 'pourcentages':
			return percent;
		case 'fractions':
			return fraction;
	}
}

/**
 * Parts exactes des catégories, part ÷ total, irréductibles (outil 44) :
 * 2 sur 10 → 1/5 ; 35 % → 7/20. Chaque valeur est relue telle que l'auteur
 * l'a écrite (`String(12.3456789)` redonne ses chiffres), sans passer par une
 * approximation. Une valeur illisible (écriture 1e-7) → null : la légende
 * retombe sur les pourcentages plutôt que de casser le bloc (revue).
 */
function exactShares(values: readonly number[]): Fraction[] | null {
	const exact: Fraction[] = [];
	for (const v of values) {
		const f = Fraction.parse(String(v));
		if (f === null) return null;
		exact.push(f);
	}
	const total = exact.reduce((sum, f) => sum.add(f), Fraction.ZERO);
	if (total.num === 0n) return null;
	const inverse = new Fraction(total.den, total.num);
	return exact.map((f) => f.mul(inverse));
}

function scaled(point: ScenePoint, radius: number): ScenePoint {
	return { x: point.x * radius, y: point.y * radius };
}

/**
 * Couleurs des secteurs dessinés, dans l'ordre de la palette, sans que deux
 * voisins se ressemblent — le dernier touche le premier, à midi (Q23).
 */
function sectorColors(count: number, closed: boolean): number[] {
	const colors: number[] = [];
	for (let k = 0; k < count; k++) {
		const forbidden = new Set<number>();
		if (k > 0) forbidden.add(colors[k - 1]);
		// Demi-disque : le dernier secteur ne touche pas le premier
		if (closed && k === count - 1 && k > 0) forbidden.add(colors[0]);
		let color = k % PIE_PALETTE_SIZE;
		while (forbidden.has(color)) color = (color + 1) % PIE_PALETTE_SIZE;
		colors.push(color);
	}
	return colors;
}

/** Écart angulaire voulu entre deux repères extérieurs : un diamètre de repère, et un peu d'air */
function outsideMarkerStep(): number {
	const chord = 2 * PIE_MARKER_RADIUS * 1.05;
	return (2 * Math.asin(chord / (2 * MARKER_OUTSIDE_RADIUS)) * 180) / Math.PI;
}

/**
 * Écarter les repères extérieurs voisins (Q54) : deux petits secteurs
 * consécutifs plaçaient leurs repères l'un sur l'autre.
 *
 * Chaque groupe de repères trop proches est étalé à pas constant autour de la
 * moyenne de ses angles, dans l'ordre des secteurs ; deux groupes qui se
 * touchent alors fusionnent. Le parcours commence après le plus grand vide,
 * pour qu'un groupe à cheval sur midi ne soit pas coupé en deux.
 *
 * @param angles milieux des secteurs, en degrés depuis midi, croissants
 * @returns les angles des repères, dans le même ordre
 */
function spreadOutsideMarkers(angles: readonly number[]): number[] {
	const n = angles.length;
	if (n < 2) return [...angles];
	// Trop de repères pour le tour : répartis régulièrement, au mieux
	const step = Math.min(outsideMarkerStep(), 360 / n);

	let first = 0;
	let widest = -1;
	for (let i = 0; i < n; i++) {
		const gap = (angles[i] - angles[(i + n - 1) % n] + 360) % 360 || 360;
		if (gap > widest) [widest, first] = [gap, i];
	}
	// Le tour, déplié en angles croissants à partir du plus grand vide
	const sequence = Array.from({ length: n }, (_, k) => {
		const index = (first + k) % n;
		const angle = angles[index] < angles[first] ? angles[index] + 360 : angles[index];
		return { index, angle };
	});

	type Cluster = { members: typeof sequence; center: number };
	const half = (c: Cluster) => ((c.members.length - 1) / 2) * step;
	const pack = (items: typeof sequence): Cluster[] => {
		const clusters: Cluster[] = [];
		for (const item of items) {
			clusters.push({ members: [item], center: item.angle });
			while (clusters.length > 1) {
				const [previous, last] = clusters.slice(-2);
				if (last.center - half(last) - (previous.center + half(previous)) >= step - 1e-9) break;
				const members = [...previous.members, ...last.members];
				const center = members.reduce((sum, m) => sum + m.angle, 0) / members.length;
				clusters.splice(-2, 2, { members, center });
			}
		}
		return clusters;
	};

	// La jonction du tour (dernier groupe → premier + 360°) n'est pas revérifiée :
	// au plus 12 catégories (parseur), elle ne se chevauche jamais — un fuzz sur
	// de vrais disques le prouve (scene.test.ts). Au-delà de 15 repères, si.
	const clusters = pack(sequence);

	const result = new Array<number>(n);
	for (const cluster of clusters) {
		cluster.members.forEach((m, j) => {
			const angle = cluster.center + (j - (cluster.members.length - 1) / 2) * step;
			result[m.index] = ((angle % 360) + 360) % 360;
		});
	}
	return result;
}

/**
 * Demi-disque : les repères extérieurs écartés (`spreadOutsideMarkers`) puis
 * gardés au-dessus du diamètre, de 270° à 450°, sans se chevaucher : une passe
 * vers la droite, une vers la gauche.
 *
 * @param angles milieux des secteurs, de 270° à 450°, croissants
 */
function spreadHalfOutsideMarkers(angles: readonly number[]): number[] {
	const n = angles.length;
	const step = Math.min(outsideMarkerStep(), 180 / Math.max(1, n - 1));
	const spread = spreadOutsideMarkers(angles.map((a) => a % 360)).map((a) =>
		a < 180 ? a + 360 : a
	);
	for (let i = 0; i < n; i++) {
		const low = i === 0 ? HALF_START : spread[i - 1] + step;
		spread[i] = Math.max(spread[i], low);
	}
	for (let i = n - 1; i >= 0; i--) {
		const high = i === n - 1 ? HALF_START + 180 : spread[i + 1] - step;
		spread[i] = Math.min(spread[i], high);
	}
	return spread;
}

function buildPieScene(spec: StatChartSpec, locale: ContentLocale): PieScene {
	const half = spec.pieShape === 'demi-disque';
	const turn = half ? 180 : 360;
	const origin = half ? HALF_START : 0;
	const kindName = half ? STAT_TEXT[locale].halfPie : STAT_TEXT[locale].kind.circulaire;
	const width = COURBE_PIXEL_WIDTH[spec.size] * STAT_CHART_ASPECT_RATIO;
	const outcome = categoryFrequencies(spec.data.map((d) => d.value));
	// Le parseur garantit un total > 0 ; une défaillance ici est un bug
	if (outcome === null || !outcome.ok) {
		throw new Error(
			`Diagramme circulaire sans fréquences : ${outcome?.ok === false ? outcome.message : 'vide'}`
		);
	}
	const frequencies = outcome.value;
	const shares = spec.labels === 'fractions' ? exactShares(spec.data.map((d) => d.value)) : null;

	const drawn = spec.data.filter((d) => d.value > 0).length;
	const colors = sectorColors(drawn, !half);
	const sectors: SceneSector[] = [];
	const legend: SceneLegendItem[] = [];
	const listed: string[] = [];
	const outsideAngles: { index: number; angle: number }[] = [];
	let start = origin;

	spec.data.forEach((d, i) => {
		const marker = i + 1;
		// Une catégorie sans secteur garde une pastille, sans voisin à éviter
		const colorIndex = d.value > 0 ? colors[sectors.length] : i % PIE_PALETTE_SIZE;
		const sweep = frequencies[i] * turn;
		// Le dernier secteur non nul ferme le cercle (ou le demi-disque) exactement
		const isLastNonZero = frequencies.slice(i + 1).every((f) => f === 0);
		const end = isLastNonZero ? origin + turn : start + sweep;

		const value = formatValue(d.value, spec.unit, locale);
		const percent =
			spec.unit === 'pourcentages'
				? value
				: `${formatRounded(frequencies[i] * 100, 1, locale)}${STAT_TEXT[locale].percent}`;
		const angle = `${formatRounded(sweep, 0, locale)}°`;

		if (d.value > 0) {
			const middle = onCircle((start + end) / 2);
			const inside = end - start >= MARKER_INSIDE_MIN_DEGREES;
			sectors.push({
				label: shownLabel(d.label, locale),
				startAngle: start,
				endAngle: end,
				polygon: sectorPolygon(start, end),
				colorIndex,
				marker,
				markerPosition: scaled(middle, inside ? MARKER_INSIDE_RADIUS : MARKER_OUTSIDE_RADIUS),
				leader: inside ? null : [middle, scaled(middle, LEADER_ELBOW_RADIUS)]
			});
			if (!inside) outsideAngles.push({ index: sectors.length - 1, angle: (start + end) / 2 });
			start = end;
		}

		// Q24 : la description dit ce que la légende affiche, jamais une valeur cachée
		const share = shares?.[i] ?? null;
		// Fractions introuvables (`exactShares` null) : les pourcentages
		const labels = spec.labels === 'fractions' && shares === null ? 'pourcentages' : spec.labels;
		const shown = shownValue(labels, value, percent, angle, share?.toString() ?? '');
		legend.push({
			label: shownLabel(d.label, locale),
			text:
				shown === null ? shownLabel(d.label, locale) : `${shownLabel(d.label, locale)} — ${shown}`,
			...(share !== null && share.den !== 1n
				? { fraction: { num: String(share.num), den: String(share.den) } }
				: {}),
			colorIndex,
			marker
		});
		listed.push(
			shown === null ? shownLabel(d.label, locale) : `${shownLabel(d.label, locale)} ${shown}`
		);
	});

	// Les repères extérieurs écartés ; le trait part toujours du milieu du secteur
	const outside = outsideAngles.map((o) => o.angle);
	const spread = half ? spreadHalfOutsideMarkers(outside) : spreadOutsideMarkers(outside);
	outsideAngles.forEach(({ index }, k) => {
		const sector = sectors[index];
		const toward = onCircle(spread[k]);
		sector.markerPosition = scaled(toward, MARKER_OUTSIDE_RADIUS);
		sector.leader = [...sector.leader!, sector.markerPosition];
	});

	return {
		kind: 'circulaire',
		half,
		title: spec.title,
		accessibleTitle: kindName,
		description: spec.description ?? `${kindName}${STAT_TEXT[locale].colon}${listed.join(', ')}.`,
		pixelSize: { width, height: half ? width / 2 : width },
		sectors,
		legend,
		indicators: []
	};
}

// ============================================================================
// CLASSES (histogramme, polygone)
// ============================================================================

function classesOf(data: readonly StatChartDatum[]): StatClass[] {
	return data.map((d) => ({
		lower: d.interval?.lower ?? 0,
		upper: d.interval?.upper ?? 0,
		count: d.value
	}));
}

/** Résumé d'une série en classes : le parseur l'a déjà validée. */
function classSummaryOf(spec: StatChartSpec): ClassSummary {
	const outcome = summarizeClasses(classesOf(spec.data));
	if (outcome === null || !outcome.ok) {
		throw new Error(
			`Série en classes invalide : ${outcome?.ok === false ? outcome.message : 'vide'}`
		);
	}
	return outcome.value;
}

function boundTicks(spec: StatChartSpec, locale: ContentLocale): SceneTick[] {
	const bounds = [
		spec.data[0].interval?.lower ?? 0,
		...spec.data.map((d) => d.interval?.upper ?? 0)
	];
	// Plus de classes que le bloc n'en permet (`.classes` de l'Atelier, jusqu'à 50,
	// lois-post-bac L3b) : une étiquette sur `stride`, sinon elles se chevauchent.
	// Chaque borne garde son trait. Le bloc (20 classes au plus) n'est pas touché
	const stride =
		bounds.length > STAT_CHART_LIMITS.classes + 1
			? Math.ceil(bounds.length / MANY_BOUNDS_LABELS)
			: 1;
	return bounds.map((value, i) => ({
		value,
		label: i % stride === 0 ? formatTick(value, locale) : ''
	}));
}

/** Indicateurs d'une série en classes (Q28). */
function classIndicators(
	spec: StatChartSpec,
	summary: ClassSummary,
	locale: ContentLocale
): string[] {
	const v = (value: number) => formatIndicatorValue(value, locale);
	// Série brute connue (`données:`, Q105) : moyenne et médiane EXACTES ; sinon
	// estimées à partir des classes (centres, interpolation)
	const exact = spec.rawValues === null ? null : describeList(spec.rawValues);
	// Q109 : série brute connue, la classe médiane est celle qui CONTIENT la
	// médiane exacte (`4 ; 6` en [0 ; 5[, [5 ; 10[ : médiane 5, classe [5 ; 10[) ;
	// la règle des 50 % la plaçait dans [0 ; 5[, contredisant « Médiane = 5 »
	const containing =
		exact === null
			? -1
			: spec.data.findIndex(
					(d) =>
						d.interval !== null &&
						exact.median >= d.interval.lower &&
						exact.median < d.interval.upper
				);
	const medianClass = containing === -1 ? summary.medianClassIndex : containing;
	return spec.indicators.flatMap((indicator) => {
		switch (indicator) {
			case 'effectif':
				return [STAT_TEXT[locale].total(formatTick(summary.total, locale))];
			case 'moyenne':
				return [`${STAT_TEXT[locale].rows.mean} ${v(exact?.mean ?? summary.mean)}`];
			case 'classe-mediane':
				return [STAT_TEXT[locale].medianClass(shownLabel(spec.data[medianClass].label, locale))];
			case 'mediane':
				return [`${STAT_TEXT[locale].rows.median} ${v(exact?.median ?? summary.estimatedMedian)}`];
			default:
				return [];
		}
	});
}

function buildHistogramScene(spec: StatChartSpec, locale: ContentLocale): HistogramScene {
	const width = COURBE_PIXEL_WIDTH[spec.size];
	const height = width * STAT_CHART_ASPECT_RATIO;
	const summary = classSummaryOf(spec);
	const xMin = summary.classes[0].lower;
	const xMax = summary.classes[summary.classes.length - 1].upper;
	const mode = usesCarreaux(summary.classes, spec.areaLegend !== null) ? 'carreaux' : 'axe';

	const valueLabel = (count: number) => formatValue(count, spec.unit, locale);
	const common = {
		kind: 'histogramme' as const,
		title: spec.title,
		accessibleTitle: STAT_TEXT[locale].kind.histogramme,
		pixelSize: { width, height },
		xMin,
		xMax,
		xTicks: boundTicks(spec, locale),
		color: spec.color,
		showValues: spec.showValues,
		indicators: classIndicators(spec, summary, locale)
	};

	if (mode === 'axe') {
		const maxCount = Math.max(...summary.classes.map((c) => c.count)) || 1;
		const { yMax, ticks } = valueAxis(maxCount, height, spec.unit, locale);
		const listed = spec.data.map((d) => `${shownLabel(d.label, locale)} ${valueLabel(d.value)}`);
		return {
			...common,
			description:
				spec.description ??
				`${STAT_TEXT[locale].kind.histogramme}${STAT_TEXT[locale].colon}${listed.join(', ')}.`,
			rects: summary.classes.map((c, i) => ({
				label: shownLabel(spec.data[i].label, locale),
				lower: c.lower,
				upper: c.upper,
				height: c.count,
				valueLabel: valueLabel(c.count)
			})),
			mode,
			yMax,
			ticks,
			carreau: null,
			grid: { xs: [], ys: ticks.map((t) => t.value) },
			axisTitles: {
				x: spec.axes.x,
				y:
					spec.axes.y ??
					(spec.unit === 'pourcentages'
						? STAT_TEXT[locale].axis.relative
						: STAT_TEXT[locale].axis.count)
			}
		};
	}

	// Amplitudes inégales : l'AIRE porte l'effectif (Q26) — règle partagée avec le parseur
	const outcome = carreauGrid(summary.classes, spec.areaLegend?.value ?? null);
	// Le parseur a refusé un quadrillage démesuré ; une défaillance ici est un bug
	if (!outcome.ok) throw new Error(`Quadrillage refusé : ${outcome.message}`);
	const { width: carreauWidth, value, heights, columns, rows: yMax } = outcome.grid;
	const unitWord =
		spec.areaLegend?.unit ??
		(spec.areaLegend === null && spec.unit === 'pourcentages' ? '%' : null);
	const legend = `${STAT_TEXT[locale].square}${formatTick(value, locale)}${unitWord ? ` ${unitWord}` : ''}`;

	const described = summary.classes.map((c, i) => {
		const across = Math.round(c.width / carreauWidth);
		// Un rectangle très plat ne fait pas « 0 de haut »
		const tall =
			heights[i] > 0 && heights[i] < 0.005
				? STAT_TEXT[locale].lessThan(formatTick(0.01, locale))
				: formatRounded(heights[i], 2, locale);
		const size = STAT_TEXT[locale].squareSize(across, tall);
		return spec.showValues
			? `${shownLabel(spec.data[i].label, locale)}${STAT_TEXT[locale].colon}${valueLabel(c.count)}, ${size}`
			: `${shownLabel(spec.data[i].label, locale)}${STAT_TEXT[locale].colon}${size}`;
	});

	return {
		...common,
		// Q30 : les dimensions visibles, pas les effectifs (sauf `valeurs: oui`)
		description:
			spec.description ??
			`${STAT_TEXT[locale].kind.histogramme}${STAT_TEXT[locale].colon}${described.join(' ; ')} ; ${legend}.`,
		rects: summary.classes.map((c, i) => ({
			label: shownLabel(spec.data[i].label, locale),
			lower: c.lower,
			upper: c.upper,
			height: heights[i],
			valueLabel: valueLabel(c.count)
		})),
		mode,
		yMax,
		ticks: [],
		carreau: { width: carreauWidth, value, legend },
		grid: {
			xs: Array.from({ length: columns + 1 }, (_, i) => xMin + i * carreauWidth),
			ys: Array.from({ length: yMax + 1 }, (_, i) => i)
		},
		axisTitles: { x: spec.axes.x, y: null }
	};
}

// ============================================================================
// DEUX SÉRIES EN CLASSES (lot 5 PR c)
// ============================================================================

/** Couleur de la seconde série : une autre teinte que celle du bloc (Q117) */
function secondColorOf(color: CourbeColor): CourbeColor {
	return color === 'orange' ? 'bleu' : 'orange';
}

/**
 * La spec d'UNE des deux séries : ses effectifs (ou fréquences en % au dixième,
 * Q116) dans les classes communes, sans titre, sans indicateurs.
 */
function seriesSpec(
	spec: StatChartSpec,
	series: 0 | 1,
	frequencies = spec.twoSeries!.display === 'fréquences'
): StatChartSpec {
	const two = spec.twoSeries!;
	const counts = two.counts[series];
	const total = counts.reduce((a, b) => a + b, 0);
	return {
		...spec,
		data: spec.data.map((d, i) => ({
			...d,
			value: frequencies
				? total === 0
					? 0
					: Math.round((1000 * counts[i]) / total) / 10
				: counts[i]
		})),
		unit: frequencies ? 'pourcentages' : 'effectifs',
		title: null,
		description: null,
		indicators: [],
		twoSeries: null,
		scatter: null,
		rawValues: two.values?.[series] ?? null,
		series: null
	};
}

/**
 * Tableau d'indicateurs de deux séries en classes (Q118) : ceux de `.comparer`
 * (moyenne, médiane EXACTES), et la classe médiane — celle qui contient la
 * médiane (Q109) — dans l'ordre de l'auteur.
 */
function classIndicatorTable(spec: StatChartSpec, locale: ContentLocale): ComparisonScene | null {
	const two = spec.twoSeries!;
	if (spec.indicators.length === 0 || two.values === null) return null;
	const summaries = two.values.map((values) => describeList(values));
	if (summaries.some((s) => s === null)) return null;
	const named = summaries.map((summary, i) => ({ name: two.names[i], summary: summary! }));
	const table = buildComparisonScene(
		named,
		locale,
		spec.indicators.flatMap((indicator) => INDICATOR_ROWS[indicator])
	);
	const medianClass = named.map(({ summary }) => {
		const found = spec.data.find(
			(d) =>
				d.interval !== null &&
				summary.median >= d.interval.lower &&
				summary.median < d.interval.upper
		);
		return found ? shownLabel(found.label, locale) : '';
	});
	const rows = spec.indicators.flatMap((indicator) =>
		indicator === 'classe-mediane'
			? [
					{
						id: 'medianClass' as const,
						header: STAT_TEXT[locale].rows.medianClass,
						cells: medianClass,
						groupStart: false
					}
				]
			: table.rows.filter((row) => INDICATOR_ROWS[indicator].includes(row.id))
	);
	return { ...table, rows };
}

/** Deux histogrammes l'un au-dessus de l'autre : mêmes classes, même échelle */
function buildTwoHistograms(spec: StatChartSpec, locale: ContentLocale): HistogramScene {
	const two = spec.twoSeries!;
	const [a, b] = ([0, 1] as const).map((s) => buildHistogramScene(seriesSpec(spec, s), locale));
	// Même échelle verticale : celle du plus haut des deux
	const top = a.yMax >= b.yMax ? a : b;
	const scale = { yMax: top.yMax, ticks: top.ticks, grid: top.grid };
	// Chaque histogramme nomme et décrit SA série (revue a11y : B était lu deux
	// fois, la seconde sans son nom)
	const named = (scene: HistogramScene, name: string) => ({
		accessibleTitle: `${STAT_TEXT[locale].kind.histogramme} — ${name}`,
		description: `${scene.description.replace(/\.$/, '')} (${name}).`
	});
	return {
		...a,
		...scale,
		...named(a, two.names[0]),
		...(spec.description !== null && { description: spec.description }),
		title: spec.title,
		seriesName: two.names[0],
		second: {
			...b,
			...scale,
			...named(b, two.names[1]),
			seriesName: two.names[1],
			hatched: true,
			hatchColor: secondColorOf(spec.color)
		},
		indicatorTable: classIndicatorTable(spec, locale),
		indicators: []
	};
}

/** Deux polygones sur les mêmes axes, le second en pointillés */
function buildTwoPolygons(spec: StatChartSpec, locale: ContentLocale): CumulativeScene {
	const two = spec.twoSeries!;
	// Effectifs bruts : le polygone normalise lui-même ; des fréquences arrondies
	// au dixième déplaçaient les lectures selon la série voisine (revue)
	const [a, b] = ([0, 1] as const).map((s) =>
		buildCumulativeScene(seriesSpec(spec, s, false), locale)
	);
	return {
		...a,
		title: spec.title,
		description:
			spec.description ??
			`${a.description.replace(/\.$/, '')} (${two.names[0]}) ; ${b.description.replace(/\.$/, '')} (${two.names[1]}).`,
		legend: [...two.names],
		second: { points: b.points, readings: b.readings, color: secondColorOf(spec.color) },
		indicatorTable: classIndicatorTable(spec, locale),
		indicators: []
	};
}

function buildCumulativeScene(spec: StatChartSpec, locale: ContentLocale): CumulativeScene {
	const width = COURBE_PIXEL_WIDTH[spec.size];
	const height = width * STAT_CHART_ASPECT_RATIO;
	const summary = classSummaryOf(spec);
	const rows = summary.classes;
	const xMin = rows[0].lower;
	const xMax = rows[rows.length - 1].upper;
	const increasing = spec.direction === 'croissantes';

	// Croissantes : bornes droites depuis (première borne ; 0) ; décroissantes :
	// bornes gauches jusqu'à (dernière borne ; 0) (Q27)
	const points: ScenePoint[] = increasing
		? [{ x: xMin, y: 0 }, ...rows.map((r) => ({ x: r.upper, y: r.cumulativeFrequency * 100 }))]
		: [
				...rows.map((r) => ({ x: r.lower, y: r.decreasingCumulativeFrequency * 100 })),
				{ x: xMax, y: 0 }
			];

	const wanted: { name: SceneReading['name']; percent: number }[] =
		spec.reading === 'quartiles'
			? [
					{ name: 'Q1', percent: 25 },
					{ name: 'Me', percent: 50 },
					{ name: 'Q3', percent: 75 }
				]
			: spec.reading === 'médiane'
				? [{ name: 'Me', percent: 50 }]
				: [];
	const classes = classesOf(spec.data);
	const readings = wanted.flatMap(({ name, percent }) => {
		const outcome = estimateClassQuantile(classes, percent);
		if (outcome === null || !outcome.ok) return [];
		return [
			{
				name,
				// Sur le polygone décroissant, Q1 laisse 75 % des données au-dessus
				percent: increasing ? percent : 100 - percent,
				x: outcome.value,
				text: `${STAT_TEXT[locale].reading[name]} ${formatIndicatorValue(outcome.value, locale)}`
			}
		];
	});

	const listed = points.map((p) =>
		STAT_TEXT[locale].vertex(formatRounded(p.y, 1, locale), formatTick(p.x, locale))
	);
	// « Me » est prononcé « mé » par les lecteurs d'écran : en toutes lettres ici
	const spoken = readings.map((r) =>
		r.name === 'Me' ? r.text.replace(/^\S+/, STAT_TEXT[locale].medianSpoken) : r.text
	);
	const read = spoken.length > 0 ? ` ${spoken.join(', ')}.` : '';
	const title = STAT_TEXT[locale].polygonTitle(spec.direction);

	return {
		kind: 'frequences-cumulees',
		title: spec.title,
		accessibleTitle: STAT_TEXT[locale].kind['frequences-cumulees'],
		description:
			spec.description ?? `${title}${STAT_TEXT[locale].colon}${listed.join(', ')}.${read}`,
		pixelSize: { width, height },
		xMin,
		xMax,
		points,
		xTicks: boundTicks(spec, locale),
		ticks: Array.from({ length: 11 }, (_, i) => ({
			value: i * 10,
			label: formatTick(i * 10, locale)
		})),
		readings,
		direction: spec.direction,
		axisTitles: { x: spec.axes.x, y: spec.axes.y ?? STAT_TEXT[locale].axis.cumulative },
		color: spec.color,
		indicators: classIndicators(spec, summary, locale)
	};
}

// ============================================================================
// TABLEAU CROISÉ
// ============================================================================

function buildCrossTableScene(spec: StatChartSpec, locale: ContentLocale): CrossTableScene {
	const table = spec.table;
	if (table === null) throw new Error('Tableau croisé sans données');
	const { rows, columns, cells, showTotals, display } = table;

	// `?` vaut 0 pour le calcul ; les totaux qui en dépendent seront cachés
	const outcome = crossTable(
		cells.map((row) => row.map((value) => value ?? 0)),
		display
	);
	// Le parseur a vérifié le tableau ; une défaillance ici est un bug
	if (outcome === null || !outcome.ok) {
		throw new Error(
			`Tableau croisé invalide : ${outcome?.ok === false ? outcome.message : 'vide'}`
		);
	}
	const values = outcome.value;

	const unknownInRow = cells.map((row) => row.some((value) => value === null));
	const unknownInColumn = columns.map((_, j) => cells.some((row) => row[j] === null));
	const anyUnknown = unknownInRow.some(Boolean);
	const isMasked = (row: string, column: string) =>
		table.masked.some((m) => m.row === row && m.column === column);

	const spoken = CROSS_TABLE_SPOKEN[locale];
	const cell = (row: string, column: string, value: number | null, unknown: boolean): SceneCell => {
		if (unknown || isMasked(row, column)) return { text: '', hidden: true, srText: null };
		// Fréquence non définie (ligne ou colonne toute nulle) : « — » est muet
		if (value === null) return { text: '—', hidden: false, srText: spoken.undefined };
		const text =
			display === 'effectifs'
				? formatValue(value, spec.unit, locale)
				: `${formatRounded(value * 100, 1, locale)}${STAT_TEXT[locale].percent}`;
		return { text, hidden: false, srText: null };
	};
	// `Sexe \ Régime` : le « \ » serait lu « barre oblique inversée »
	const cornerParts = table.corner?.split('\\').map((part) => part.trim()) ?? [];
	const cornerSpoken =
		table.corner === null
			? null
			: cornerParts.length === 2 && cornerParts.every((part) => part !== '')
				? `${spoken.rows}${STAT_TEXT[locale].colon}${cornerParts[0]}, ${spoken.columns}${STAT_TEXT[locale].colon}${cornerParts[1]}`
				: table.corner;

	const bodyRows = rows.map((name, i) => {
		const line = columns.map((column, j) =>
			cell(name, column, values.cells[i][j], cells[i][j] === null)
		);
		if (showTotals) line.push(cell(name, TOTAL, values.rowTotals[i], unknownInRow[i]));
		return { header: name, cells: line };
	});
	if (showTotals) {
		const totals = columns.map((column, j) =>
			cell(TOTAL, column, values.columnTotals[j], unknownInColumn[j])
		);
		totals.push(cell(TOTAL, TOTAL, values.total, anyUnknown));
		bodyRows.push({ header: TOTAL, cells: totals });
	}

	return {
		kind: 'tableau-croise',
		title: spec.title,
		accessibleTitle: spoken.title,
		// Un <table> se décrit lui-même (en-têtes de lignes et de colonnes)
		description: spec.description ?? spoken.title,
		pixelSize: { width: 0, height: 0 },
		indicators: [],
		corner: table.corner,
		cornerSpoken,
		hiddenLabel: spoken.hidden,
		columnHeaders: showTotals ? [...columns, TOTAL] : [...columns],
		rows: bodyRows
	};
}

// ============================================================================
// LOI D'UNE VARIABLE ALÉATOIRE
// ============================================================================

/** Un nombre seul, ou une fraction d'entiers, tel qu'une catégorie peut l'écrire */
const NUMERIC_LABEL = /^[-−]?\d+(?:[.,]\d+)?$|^[-−]?\d+\/\d+$/;

/** `[−5 ; 2,5[` : une classe, ses deux bornes */
const CLASS_LABEL = /^\[(.+) ; (.+)\[$/;

/**
 * Nom de catégorie AFFICHÉ (Q110) : un nombre ou une classe s'écrit selon la
 * langue du document (séparateur décimal, vrai signe moins), comme le tableau
 * d'une loi ; un mot reste tel quel. Les données (et les indicateurs, qui
 * relisent les noms) ne changent pas.
 */
function shownLabel(label: string, locale: ContentLocale): string {
	const number = (text: string) => asWritten(text.replace('−', '-'), locale);
	if (NUMERIC_LABEL.test(label)) return number(label);
	const bounds = CLASS_LABEL.exec(label);
	if (bounds && NUMERIC_LABEL.test(bounds[1]) && NUMERIC_LABEL.test(bounds[2])) {
		return `[${number(bounds[1])} ; ${number(bounds[2])}[`;
	}
	return label;
}

/**
 * Une fraction de dénominateur 2^a·5^b écrite en décimal EXACT (np, np(1 − p)
 * pour un p décimal), selon la langue.
 */
function exactDecimal(value: Fraction, locale: ContentLocale): string {
	// Le moins de décimales qui tombe juste (au plus 40 : un p décimal en a 15)
	let places = 0;
	while (places < 40 && (value.num * 10n ** BigInt(places)) % value.den !== 0n) places++;
	const magnitude = value.num < 0n ? -value.num : value.num;
	// En chaîne, sans flottant : un V à 27 chiffres garde tous ses chiffres
	const { digits } = roundExact(magnitude, value.den, places);
	const text = locale === 'en' ? digits : digits.replace('.', ',');
	return value.num < 0n ? `−${text}` : text;
}

/** Caractères d'une ligne horizontale de loi binomiale au plus (valeurs × « 0,028 ») */
const BINOMIAL_ROW_CHARACTERS = 40;

/** Un arrondi exact écrit selon la langue ; exact : sans zéros inutiles (`0,5`) */
function roundedText(num: bigint, den: bigint, places: number, locale: ContentLocale) {
	const { digits, exact } = roundExact(num, den, places);
	const text = exact ? formatStatNumber(Number(digits), locale) : digits;
	return { text: locale === 'en' ? text : text.replace('.', ','), exact };
}

/** Le niveau d'un intervalle et α/2, en fractions */
function intervalParts(binomial: NonNullable<LawData['binomial']>) {
	const level = Fraction.parse(binomial.interval ?? '') ?? Fraction.ONE;
	return { level, half: Fraction.ONE.sub(level).mul(new Fraction(1n, 2n)) };
}

/** Des lignes d'indicateurs et leurs valeurs sans arrondi, ligne pour ligne */
interface IndicatorLines {
	lines: string[];
	values: IndicatorValue[];
}

/** `intervalle:` (Q140) : I et P(X ∈ I), puis la règle qui a choisi a et b */
function intervalLines(
	distribution: BinomialDistribution,
	binomial: NonNullable<LawData['binomial']>,
	variable: string,
	locale: ContentLocale
): IndicatorLines {
	if (binomial.interval === null) return { lines: [], values: [] };
	const { level, half } = intervalParts(binomial);
	const { a, b, num, den } = binomialInterval(distribution, level);
	const shownLevel = exactDecimal(level, locale);
	// Au moins les décimales du niveau : « ≈ 0,97 ⩾ 0,971 » se lisait faux (revue)
	const levelPlaces = shownLevel.split(/[.,]/)[1]?.length ?? 0;
	const { text, exact } = roundedText(num, den, Math.max(binomial.places, levelPlaces), locale);
	const sign = exact ? '=' : '≈';
	const shownHalf = exactDecimal(half, locale);
	const lines =
		locale === 'en'
			? [
					`I = [${a}, ${b}]: P(${variable} ∈ I) ${sign} ${text} ⩾ ${shownLevel}`,
					`a and b chosen so that P(${variable} < a) ⩽ ${shownHalf} and P(${variable} > b) ⩽ ${shownHalf}`
				]
			: [
					`I = [${a} ; ${b}] : P(${variable} ∈ I) ${sign} ${text} ⩾ ${shownLevel}`,
					`a et b choisis pour que P(${variable} < a) ⩽ ${shownHalf} et P(${variable} > b) ⩽ ${shownHalf}`
				];
	return { lines, values: [fractionValue({ num, den }), null] };
}

/** Une probabilité exacte en valeur d'indicateur (`IndicatorValue`) */
function fractionValue({ num, den }: { num: bigint; den: bigint }): IndicatorValue {
	if (den === 0n) return null;
	// Au-delà de 400 chiffres, réduire coûte une seconde (G(p) à 14 chiffres, k = 999) :
	// le flottant seul, qui suffit à 7 chiffres significatifs
	if (den > EXACT_VALUE_LIMIT || num > EXACT_VALUE_LIMIT || -num > EXACT_VALUE_LIMIT) {
		return { float: ratioNumber(num, den) };
	}
	const fraction = new Fraction(num, den);
	return { fraction: fraction.toString(), float: ratioNumber(fraction.num, fraction.den) };
}

/** La plus grande fraction rendue telle quelle dans `indicatorValues` */
const EXACT_VALUE_LIMIT = 10n ** 400n;

/**
 * num/den en flottant, sans `Infinity / Infinity` : B(1000 ; 0,3) a des
 * dénominateurs de 1 000 chiffres ; on retire les bits de trop aux deux.
 */
function ratioNumber(num: bigint, den: bigint): number {
	const n = Number(num);
	const d = Number(den);
	if (Number.isFinite(n) && Number.isFinite(d)) return n / d;
	const hexDigits = Math.max((num < 0n ? -num : num).toString(16).length, den.toString(16).length);
	const shift = BigInt(Math.max(0, hexDigits * 4 - 1000));
	return Number(num >> shift) / Number(den >> shift);
}

/** Une fraction en valeur d'indicateur */
function exactValue(fraction: Fraction): IndicatorValue {
	return fractionValue({ num: fraction.num, den: fraction.den });
}

/** E, V, σ d'une loi en valeurs d'indicateurs, dans l'ordre de `law.indicators` */
function momentValues(law: LawData, moments: RandomVariableLaw): IndicatorValue[] {
	return law.indicators.map((indicator): IndicatorValue => {
		switch (indicator) {
			case 'esperance':
				return exactValue(moments.expectation);
			case 'variance':
				return exactValue(moments.variance);
			case 'ecart-type':
				return moments.exactDeviation === null
					? { float: moments.deviation }
					: exactValue(moments.exactDeviation);
		}
	});
}

/** La valeur d'une ligne de seuil : P au k trouvé, rien sans k */
function thresholdValue(result: ThresholdResult): IndicatorValue {
	return result.k === null || result.beyond ? null : fractionValue(result);
}

/** `seuil:` (Q140, surréservation) : le plus petit (ou le plus grand) k */
function thresholdLines(
	distribution: BinomialDistribution,
	binomial: NonNullable<LawData['binomial']>,
	variable: string,
	locale: ContentLocale
): IndicatorLines {
	const threshold = binomial.threshold;
	if (threshold === null) return { lines: [], values: [] };
	const alpha = Fraction.parse(threshold.alpha) ?? Fraction.ZERO;
	const result = binomialThreshold(distribution, threshold.event, threshold.comparison, alpha);
	return {
		lines: [
			thresholdLine(threshold, result, String(binomial.n), variable, binomial.places, locale)
		],
		values: [thresholdValue(result)]
	};
}

/** Un entier avec séparateur de milliers : « 1 000 » / « 1,000 » (espace ordinaire) */
function thousands(value: number, locale: ContentLocale): string {
	const text = value.toLocaleString('en-US');
	return locale === 'en' ? text : text.replace(/,/g, ' ');
}

/**
 * La ligne d'un seuil, toutes lois (binomiale, géométrique) : « plus petit k
 * tel que … : k = 14 (P(X > 14) ≈ 0,044) », ou « aucun k de 0 à `last` … »
 */
function thresholdLine(
	threshold: LawThreshold,
	{ k, smallest, num, den, beyond }: ThresholdResult,
	last: string,
	variable: string,
	places: number,
	locale: ContentLocale
): string {
	const shownAlpha = asWritten(threshold.alpha, locale);
	const condition = `P(${variable} ${threshold.event} k) ${threshold.comparison} ${shownAlpha}`;
	// Tous les k cherchés conviennent : le plus grand est au-delà (loi géométrique, revue)
	if (beyond) {
		return locale === 'en'
			? `every k from 0 to ${last} satisfies ${condition} (the largest is beyond ${last})`
			: `tous les k de 0 à ${last} vérifient ${condition} (le plus grand est au-delà de ${last})`;
	}
	if (k === null) {
		return locale === 'en'
			? `no k from 0 to ${last} satisfies ${condition}`
			: `aucun k de 0 à ${last} ne vérifie ${condition}`;
	}
	const { text, exact } = roundedText(num, den, places, locale);
	const reached = `P(${variable} ${threshold.event} ${k}) ${exact ? '=' : '≈'} ${text}`;
	return locale === 'en'
		? `${smallest ? 'smallest' : 'largest'} k such that ${condition}: k = ${k} (${reached})`
		: `plus ${smallest ? 'petit' : 'grand'} k tel que ${condition} : k = ${k} (${reached})`;
}

/**
 * Les bâtons d'une loi (binomiale, géométrique, uniforme), hauteur P(X = k),
 * une probabilité EXACTE par valeur, arrondie seulement pour la description
 */
function lawBars(
	spec: StatChartSpec,
	labels: readonly string[],
	exact: readonly { num: bigint; den: bigint }[],
	places: number,
	variable: string,
	locale: ContentLocale
): BarScene {
	return probabilityBars(
		spec,
		labels,
		exact.map(({ num, den }) => {
			const { text, exact: isExact } = roundedText(num, den, places, locale);
			return {
				value: new Fraction(num, den).toNumber() || Number(num) / Number(den),
				shown: `${isExact ? '=' : '≈'} ${text}`
			};
		}),
		variable,
		locale
	);
}

/**
 * Les bâtons d'une loi, hauteur P(X = k) ; `shown` : ce qu'en dit le lecteur
 * d'écran (« ≈ 0,224 »). Lois exactes (`lawBars`) et en flottants (Poisson, L1b).
 */
export function probabilityBars(
	spec: StatChartSpec,
	labels: readonly string[],
	bars: readonly { value: number; shown: string }[],
	variable: string,
	locale: ContentLocale
): BarScene {
	const chartSpec: StatChartSpec = {
		...spec,
		kind: 'barres',
		data: bars.map(({ value }, i) => ({
			label: labels[i],
			value,
			interval: null,
			line: 0
		})),
		unit: 'effectifs',
		title: null,
		description: null,
		axes: { x: null, y: locale === 'en' ? 'Probability' : 'Probabilité' },
		showValues: false,
		indicators: [],
		law: null,
		twoSeries: null,
		scatter: null,
		series: null,
		rawValues: null
	};
	const built = buildBarScene(chartSpec, locale);
	// Un axe de PROBABILITÉS : gradué en décimaux (celui des barres, fait pour des
	// effectifs entiers, montait à 1 et écrasait les bâtons — fiche compilée)
	// Le haut imposé (L1h, une loi qui suit un curseur) : il ne descend pas pendant le glissé
	const max = Math.max(spec.law?.frame?.yMax ?? 0, ...built.bars.map((bar) => bar.value)) || 1;
	// `pourcentages` : seulement pour lever le pas minimal de 1 des effectifs (pas de « % »)
	const { yMax, ticks } = valueAxis(max, built.pixelSize.height, 'pourcentages', locale);
	// Des numéros courts tiennent à plat, même nombreux
	const longest = Math.max(...labels.map((label) => label.length));
	const bandPx = built.pixelSize.width / built.labels.length;
	// « P(X = 3) ≈ 0,267 » : lu sans ambiguïté (« 3 0,267, 4 0,200 » mêlait les virgules, revue)
	const shown = bars.map((bar, i) => `P(${variable} = ${labels[i]}) ${bar.shown}`);
	return {
		...built,
		yMax,
		ticks,
		rotateLabels: longest * STAT_CHART_CHAR_PX > bandPx,
		description: `${STAT_TEXT[locale].kind.barres}${STAT_TEXT[locale].colon}${shown.join(' ; ')}.`
	};
}

/**
 * `diagramme: oui` : les bâtons de la loi, hauteur P(X = k) ; avec
 * `intervalle:`, ceux de I en couleur, les autres en gris (Q140)
 */
function binomialChart(
	spec: StatChartSpec,
	distribution: BinomialDistribution,
	binomial: NonNullable<LawData['binomial']>,
	variable: string,
	locale: ContentLocale
): BarScene {
	const scene = lawBars(
		spec,
		distribution.numerators.map((_, k) => String(k)),
		distribution.numerators.map((num) => ({ num, den: distribution.denominator })),
		binomial.places,
		variable,
		locale
	);
	if (binomial.interval === null) return scene;
	const { a, b } = binomialInterval(distribution, intervalParts(binomial).level);
	return {
		...scene,
		bars: scene.bars.map((bar, k) => ({ ...bar, highlighted: k >= a && k <= b }))
	};
}

/**
 * Loi binomiale (`X ~ B(n ; p)`, manche 11) : le tableau P(X = k) arrondi,
 * E / V / σ par les formules, puis les lignes `probabilités:` — tout en
 * valeurs exactes, arrondies à l'affichage seulement.
 */
function buildBinomialScene(spec: StatChartSpec, law: LawData, locale: ContentLocale): LawScene {
	const binomial = law.binomial!;
	const p = Fraction.parse(binomial.p) ?? Fraction.ZERO;
	const distribution = binomialDistribution(binomial.n, p);
	const shownP = asWritten(binomial.p, locale);
	const tableHidden = law.values.length > STAT_CHART_LIMITS.binomialTableValues;
	const text = STAT_TEXT[locale].law;
	const name = text.binomial(binomial.n, shownP);
	// B(1 ; p) : la loi de Bernoulli (manche 13)
	const title = text.title(law.variable, binomial.n === 1 ? `${name} (${text.bernoulli})` : name);
	const moments = binomialMoments(distribution);
	// p écrit en décimal : E et V aussi, sans fraction géante (revue : « 6172839450617/50000000000 »)
	const decimalP = /[.,]/.test(binomial.p);
	const momentLine = (indicator: (typeof law.indicators)[number]): string => {
		if (!decimalP || indicator === 'ecart-type') {
			return formatLawIndicators(law.variable, moments, locale, [indicator])[0];
		}
		const value = indicator === 'esperance' ? moments.expectation : moments.variance;
		const name = indicator === 'esperance' ? 'E' : 'V';
		return `${name}(${law.variable}) = ${exactDecimal(value, locale)}`;
	};
	const queryValues = binomial.queries.map((query) =>
		conditional((contains) => binomialProbability(distribution, contains), query)
	);
	const interval = intervalLines(distribution, binomial, law.variable, locale);
	const threshold = thresholdLines(distribution, binomial, law.variable, locale);
	const indicators = [
		...law.indicators.map(momentLine),
		...interval.lines,
		...threshold.lines,
		...binomial.queries.map((query, i) =>
			queryLine(query.display, queryValues[i], binomial.places, locale, true)
		)
	];
	// Les mêmes valeurs, sans arrondi, ligne pour ligne (K12a de la calculatrice)
	const indicatorValues: IndicatorValue[] = [
		...momentValues(law, moments),
		...interval.values,
		...threshold.values,
		...queryValues.map(fractionValue)
	];
	return {
		kind: 'loi',
		title: spec.title,
		accessibleTitle: title,
		description: title,
		pixelSize: { width: 0, height: 0 },
		indicators,
		indicatorValues,
		variable: law.variable,
		values: law.values,
		// Pas de tableau au-delà de 30 valeurs : rien à arrondir (revue)
		probabilities: (tableHidden ? [] : distribution.numerators).map((num, k) =>
			law.masked.includes(k)
				? { text: '', hidden: true, srText: null }
				: {
						text: roundedText(num, distribution.denominator, binomial.places, locale).text,
						hidden: false,
						srText: null
					}
		),
		hiddenLabel: CROSS_TABLE_SPOKEN[locale].hidden,
		tableHidden,
		...(binomial.chart &&
			!tableHidden && { chart: binomialChart(spec, distribution, binomial, law.variable, locale) }),
		// À l'horizontale, une ligne doit tenir dans une colonne de fiche : la
		// largeur compte, pas seulement le nombre de valeurs (« 0,0156 » × 7
		// débordait, B(10 ; p) au millième aussi — mesuré sur la fiche compilée)
		vertical: law.values.length * (binomial.places + 3) > BINOMIAL_ROW_CHARACTERS
	};
}

/** Une ligne de `probabilités:` : le texte normalisé selon la langue, = ou ≈ */
/** `P(|X − m| > a)` : la probabilité contraire de l'intervalle (2026-10-09) */
function contrary(
	value: { num: bigint; den: bigint },
	complement: boolean | undefined
): { num: bigint; den: bigint } {
	return complement === true ? { num: value.den - value.num, den: value.den } : value;
}

/** P(X ∈ E) pour X ~ U(a ; b) : le nombre de valeurs de E sur b − a + 1 */
function uniformCount(
	a: number,
	b: number,
	contains: (k: number) => boolean
): { num: bigint; den: bigint } {
	let count = 0n;
	for (let k = a; k <= b; k++) if (contains(k)) count++;
	return { num: count, den: BigInt(b - a + 1) };
}

/**
 * La probabilité d'une requête d'une loi discrète : P(low ⩽ X ⩽ high),
 * éventuellement contraire, ou P(A ∩ B) / P(B) si elle est conditionnelle
 * (le parseur a refusé P(B) = 0)
 */
function conditional(
	probability: (contains: (k: number) => boolean) => { num: bigint; den: bigint },
	query: QueryInterval
): { num: bigint; den: bigint } {
	const inEvent = (k: number) => k >= query.low && k <= query.high;
	const given = query.condition;
	if (given === undefined) return contrary(probability(inEvent), query.complement);
	const inGiven = (k: number) => k >= given.low && k <= given.high;
	return {
		num: probability((k) => inEvent(k) && inGiven(k)).num,
		den: probability(inGiven).num
	};
}

function queryLine(
	display: string,
	{ num, den }: { num: bigint; den: bigint },
	places: number,
	locale: ContentLocale,
	// Loi binomiale (L1b, Q-L1-4) : « ≈ 9,3 × 10⁻³⁰² », « ≈ 1 (l’événement contraire…) »
	extremes = false
): string {
	const shown = locale === 'en' ? display.replace(/,/g, '.') : display.replace(/\./g, ',');
	const extreme = extremes ? exactExtremeProbabilityText(num, den, places, locale) : null;
	if (extreme !== null) return `${shown} ${extreme}`;
	const { text, exact } = roundedText(num, den, places, locale);
	return `${shown} ${exact ? '=' : '≈'} ${text}`;
}

/**
 * E, V, σ d'une loi nommée : p écrit en fraction → la fraction (formatLawIndicators) ;
 * p écrit en décimal → le décimal exact s'il tombe juste (comme la loi
 * binomiale), sinon la valeur approchée SEULE : pas de fraction géante
 * (« 50000000000000/6172839450617 », revue)
 */
function namedMomentLines(
	law: LawData,
	moments: RandomVariableLaw,
	decimal: boolean,
	locale: ContentLocale
): string[] {
	return law.indicators.map((indicator) => {
		const value =
			indicator === 'esperance'
				? moments.expectation
				: indicator === 'variance'
					? moments.variance
					: null;
		if (!decimal || value === null) {
			return formatLawIndicators(law.variable, moments, locale, [indicator])[0];
		}
		const name = indicator === 'esperance' ? 'E' : 'V';
		if (!value.isDecimal()) {
			// Toujours ≈ : formatApproxValue dirait « = 8,1 » pour 8,1000000000006
			// Sous 0,01 : deux chiffres significatifs, jamais « ≈ 0 » (revue du 2026-10-09)
			const small = Math.abs(value.toNumber()) < 0.01 && !value.equals(Fraction.ZERO);
			const shown = small
				? formatLawApproxValue(value.toNumber(), locale).slice(2)
				: formatStatNumber(roundNumber(value.toNumber(), 2), locale);
			return `${name}(${law.variable}) ≈ ${shown}`;
		}
		return `${name}(${law.variable}) = ${exactDecimal(value, locale)}`;
	});
}

/** Les cases P(X = k) arrondies d'une loi nommée ; `masquer:` les vide */
function namedCells(
	law: LawData,
	exact: readonly { num: bigint; den: bigint }[],
	places: number,
	locale: ContentLocale
): SceneCell[] {
	return exact.map(({ num, den }, i) =>
		law.masked.includes(i)
			? { text: '', hidden: true, srText: null }
			: { text: roundedText(num, den, places, locale).text, hidden: false, srText: null }
	);
}

/**
 * Loi géométrique (`X ~ G(p)`, manche 13) : le tableau k = 1 à `jusqu'à:`,
 * puis « … » ; E par défaut ; probabilités exactes, P(X > a | X > b) compris ;
 * les bâtons coupés au même k, avec la mention des valeurs non représentées.
 */
function buildGeometricScene(spec: StatChartSpec, law: LawData, locale: ContentLocale): LawScene {
	const geometric = law.geometric!;
	const p = Fraction.parse(geometric.p) ?? Fraction.ONE;
	const text = STAT_TEXT[locale].law;
	const title = text.title(law.variable, text.geometric(asWritten(geometric.p, locale)));
	const exact = law.values.map((_, i) => geometricProbability(p, i + 1, i + 1));
	const queryValues = geometric.queries.map((query) => {
		const exactValue =
			query.given === null
				? geometricProbability(p, query.low, query.high)
				: // P(X ⩾ low | X ⩾ given) = q^(low − given) : la loi est sans mémoire
					geometricConditional(p, query.low, query.given);
		return contrary(exactValue, query.complement);
	});
	const queries = geometric.queries.map((query, i) =>
		queryLine(query.display, queryValues[i], geometric.places, locale)
	);
	const thresholdResult =
		geometric.threshold === null
			? null
			: geometricThreshold(
					p,
					geometric.threshold.event,
					geometric.threshold.comparison,
					Fraction.parse(geometric.threshold.alpha) ?? Fraction.ZERO
				);
	const moments = geometricMoments(p);
	const ellipsis: SceneCell = { text: '…', hidden: false, srText: null };
	return {
		kind: 'loi',
		title: spec.title,
		accessibleTitle: title,
		description: title,
		pixelSize: { width: 0, height: 0 },
		indicators: [
			...namedMomentLines(law, moments, /[.,%]/.test(geometric.p), locale),
			// `seuil:` (manche 14) : k cherché de 0 à 1 000
			...(geometric.threshold === null || thresholdResult === null
				? []
				: [
						thresholdLine(
							geometric.threshold,
							thresholdResult,
							thousands(GEOMETRIC_MAX_K, locale),
							law.variable,
							geometric.places,
							locale
						)
					]),
			...queries
		],
		// Les mêmes valeurs, sans arrondi, ligne pour ligne (K12a de la calculatrice)
		indicatorValues: [
			...momentValues(law, moments),
			...(thresholdResult === null ? [] : [thresholdValue(thresholdResult)]),
			...queryValues.map(fractionValue)
		],
		variable: law.variable,
		values: [...law.values, '…'],
		probabilities: [...namedCells(law, exact, geometric.places, locale), ellipsis],
		hiddenLabel: CROSS_TABLE_SPOKEN[locale].hidden,
		tableHidden: false,
		...(geometric.chart && {
			chart: lawBars(spec, law.values, exact, geometric.places, law.variable, locale),
			chartNote: text.notShown
		}),
		vertical: (law.values.length + 1) * (geometric.places + 3) > BINOMIAL_ROW_CHARACTERS
	};
}

// ============================================================================
// LOIS EN FLOTTANTS : POISSON, BINOMIALE AU-DELÀ DE n = 1 000 (L1b)
// ============================================================================

/** P(λ) vue par ses queues : valeurs entières à partir de 0 */
function poissonTailLaw(lambda: number): TailLaw {
	return {
		tails: (k) => poissonTails(lambda, k),
		support: { low: 0, high: Infinity },
		discrete: true
	};
}

/** B(n ; p) en flottants ; p = 0 ou 1 : la loi tient en une valeur */
function binomialTailLaw(n: number, p: number): TailLaw {
	const support =
		p === 0 ? { low: 0, high: 0 } : p === 1 ? { low: n, high: n } : { low: 0, high: n };
	return { tails: (k) => binomialTailsFloat(n, p, k), support, discrete: true };
}

/** Une requête de loi discrète (bornes entières, `null` : pas de borne) en événement */
function discreteEvent(query: {
	low: number;
	high: number | null;
	complement?: boolean;
	condition?: { low: number; high: number | null };
}): LawEvent {
	const bound = (value: number | null) => (value === null || value === Infinity ? null : value);
	return {
		low: query.low,
		high: bound(query.high),
		...(query.condition !== undefined && {
			condition: { low: query.condition.low, high: bound(query.condition.high) }
		}),
		...(query.complement === true && { complement: true })
	};
}

/** Une ligne de probabilité en flottants : « P(X ⩽ 4) ≈ 0,815 » (Q-L1-4 pour les extrêmes) */
function floatQueryLine(
	display: string,
	probability: FloatProbability,
	places: number,
	locale: ContentLocale
): string {
	return `${normalEvent(display, locale)} ${floatProbabilityText(probability, places, locale)}`;
}

/** La valeur sans arrondi d'une probabilité en flottants (`indicatorValues`) */
function floatValue(probability: FloatProbability): IndicatorValue {
	return probability.conditionTooSmall === true ? null : { float: probability.value };
}

/**
 * Loi de Poisson (`X ~ P(λ)`, L1b) : le tableau k = 0 à `jusqu'à:`, puis « … »
 * (caché au-delà de k = 30) ; E par défaut ; probabilités en flottants, par
 * leurs queues ; les bâtons coupés au même k.
 */
function buildPoissonScene(spec: StatChartSpec, law: LawData, locale: ContentLocale): LawScene {
	const poisson = law.poisson!;
	const lambdaFraction = Fraction.parse(poisson.lambda) ?? Fraction.ONE;
	const lambda = lambdaFraction.toNumber();
	const text = STAT_TEXT[locale].law;
	const title = text.title(law.variable, text.poisson(asWritten(poisson.lambda, locale)));
	const tailLaw = poissonTailLaw(lambda);
	const probabilities = poisson.queries.map((query) =>
		eventProbability(tailLaw, discreteEvent(query))
	);
	const moments: RandomVariableLaw = {
		expectation: lambdaFraction,
		variance: lambdaFraction,
		deviation: Math.sqrt(lambda),
		exactDeviation: lambdaFraction.sqrt()
	};
	const masses = law.values.map((_, k) => poissonMass(lambda, k));
	const cell = (mass: number) => withDecimalMark(mass.toFixed(poisson.places), locale);
	const cells: SceneCell[] = masses.map((mass, k) =>
		law.masked.includes(k)
			? { text: '', hidden: true, srText: null }
			: { text: cell(mass), hidden: false, srText: null }
	);
	const ellipsis: SceneCell = { text: '…', hidden: false, srText: null };
	return {
		kind: 'loi',
		title: spec.title,
		accessibleTitle: title,
		description: title,
		pixelSize: { width: 0, height: 0 },
		indicators: [
			...namedMomentLines(law, moments, /[.,%]/.test(poisson.lambda), locale),
			...poisson.queries.map((query, i) =>
				floatQueryLine(query.display, probabilities[i], poisson.places, locale)
			)
		],
		indicatorValues: [...momentValues(law, moments), ...probabilities.map(floatValue)],
		variable: law.variable,
		values: poisson.tableHidden ? [] : [...law.values, '…'],
		probabilities: poisson.tableHidden ? [] : [...cells, ellipsis],
		hiddenLabel: CROSS_TABLE_SPOKEN[locale].hidden,
		tableHidden: poisson.tableHidden,
		...(poisson.chart &&
			!poisson.tableHidden && {
				chart: probabilityBars(
					spec,
					law.values,
					masses.map((mass) => ({
						value: mass,
						// Lu par le lecteur d'écran : jamais « ≈ 0,000 » pour une valeur possible
						shown: floatProbabilityText(
							{ value: mass, complement: 1 - mass, possible: true, complementPossible: true },
							poisson.places,
							locale
						)
					})),
					law.variable,
					locale
				),
				chartNote: text.notShown
			}),
		vertical: (law.values.length + 1) * (poisson.places + 3) > BINOMIAL_ROW_CHARACTERS
	};
}

/**
 * Loi binomiale au-delà de n = 1 000 (L1b, phase 0 § 3) : E et V exacts, les
 * probabilités approchées en flottants (par leurs queues), sans tableau ni
 * bâtons — comme toute loi binomiale de plus de 30 valeurs.
 */
function buildBinomialFloatScene(
	spec: StatChartSpec,
	law: LawData,
	locale: ContentLocale
): LawScene {
	const binomial = law.binomialFloat!;
	const p = Fraction.parse(binomial.p) ?? Fraction.ZERO;
	const text = STAT_TEXT[locale].law;
	const title = text.title(law.variable, text.binomial(binomial.n, asWritten(binomial.p, locale)));
	const expectation = new Fraction(BigInt(binomial.n)).mul(p);
	const variance = expectation.mul(Fraction.ONE.sub(p));
	const moments: RandomVariableLaw = {
		expectation,
		variance,
		deviation: Math.sqrt(variance.toNumber()),
		exactDeviation: variance.sqrt()
	};
	const tailLaw = binomialTailLaw(binomial.n, p.toNumber());
	const probabilities = binomial.queries.map((query) =>
		eventProbability(tailLaw, discreteEvent(query))
	);
	// `intervalle:`, `seuil:` approchés (L1c), avant les probabilités comme jusqu'à n = 1 000
	const rules = binomialFloatRuleLines(binomial, law.variable, locale);
	return {
		kind: 'loi',
		title: spec.title,
		accessibleTitle: title,
		description: title,
		pixelSize: { width: 0, height: 0 },
		indicators: [
			// p écrit en décimal : E et V aussi, comme jusqu'à n = 1 000
			...namedMomentLines(law, moments, /[.,%]/.test(binomial.p), locale),
			...rules.lines,
			...binomial.queries.map((query, i) =>
				floatQueryLine(query.display, probabilities[i], binomial.places, locale)
			)
		],
		indicatorValues: [
			...momentValues(law, moments),
			...rules.values,
			...probabilities.map(floatValue)
		],
		variable: law.variable,
		values: [],
		probabilities: [],
		hiddenLabel: CROSS_TABLE_SPOKEN[locale].hidden,
		tableHidden: true
	};
}

/** `{1, …, 6}` ; deux ou trois valeurs : toutes (`{0, 1}`) */
function uniformSet(a: number, b: number, locale: ContentLocale): string {
	const shown = (k: number) => asWritten(String(k), locale);
	const listed =
		b - a <= 2
			? Array.from({ length: b - a + 1 }, (_, i) => shown(a + i))
			: [shown(a), '…', shown(b)];
	return `{${listed.join(', ')}}`;
}

/** Loi uniforme (`X ~ U(a ; b)`, manche 13) : comme la loi binomiale, valeurs a à b */
function buildUniformScene(spec: StatChartSpec, law: LawData, locale: ContentLocale): LawScene {
	const uniform = law.uniform!;
	const text = STAT_TEXT[locale].law;
	const title = text.title(law.variable, text.uniform(uniformSet(uniform.a, uniform.b, locale)));
	const tableHidden = law.values.length > STAT_CHART_LIMITS.binomialTableValues;
	const one = uniformProbability(uniform.a, uniform.b, uniform.a, uniform.a);
	const exact = tableHidden ? [] : law.values.map(() => one);
	const values = law.values.map((v) => asWritten(v, locale));
	const moments = uniformMoments(uniform.a, uniform.b);
	const answers = uniform.queries.map((query) =>
		conditional((contains) => uniformCount(uniform.a, uniform.b, contains), query)
	);
	return {
		kind: 'loi',
		title: spec.title,
		accessibleTitle: title,
		description: title,
		pixelSize: { width: 0, height: 0 },
		indicators: [
			...namedMomentLines(law, moments, false, locale),
			...uniform.queries.map((query, i) =>
				queryLine(query.display, answers[i], uniform.places, locale)
			)
		],
		// Sans arrondi : l'Atelier range `A = P(X ⩽ 2)` (1/3, pas 0,333)
		indicatorValues: [...momentValues(law, moments), ...answers.map(fractionValue)],
		variable: law.variable,
		values,
		probabilities: namedCells(law, exact, uniform.places, locale),
		hiddenLabel: CROSS_TABLE_SPOKEN[locale].hidden,
		tableHidden,
		...(uniform.chart &&
			!tableHidden && {
				chart: lawBars(spec, values, exact, uniform.places, law.variable, locale)
			}),
		vertical:
			values.reduce((width, v) => width + Math.max(v.length, uniform.places + 2) + 1, 0) >
			BINOMIAL_ROW_CHARACTERS
	};
}

/** P(X ∈ E) pour X ~ H(N ; K ; n) : les numérateurs des valeurs de E, sur C(N, n) */
function hypergeometricCount(
	distribution: HypergeometricDistribution,
	contains: (k: number) => boolean
): { num: bigint; den: bigint } {
	let num = 0n;
	distribution.numerators.forEach((value, i) => {
		if (contains(distribution.lowest + i)) num += value;
	});
	return { num, den: distribution.denominator };
}

/**
 * Loi hypergéométrique (`X ~ H(N ; K ; n)`, L4b-H) : comme la loi binomiale,
 * valeurs de max(0, n − (N − K)) à min(n, K), probabilités exactes ; une seule
 * valeur possible (K = 0, K = N, n = N…) : dite dans le titre
 */
function buildHypergeometricScene(
	spec: StatChartSpec,
	law: LawData,
	locale: ContentLocale
): LawScene {
	const hyper = law.hypergeometric!;
	const distribution = hypergeometricDistribution(hyper.population, hyper.successes, hyper.draws);
	const text = STAT_TEXT[locale].law;
	const name = text.hypergeometric(hyper.population, hyper.successes, hyper.draws);
	const certain = distribution.lowest === distribution.highest;
	const title = text.title(
		law.variable,
		certain ? `${name}, ${text.certain(law.variable, distribution.lowest)}` : name
	);
	const tableHidden = law.values.length > STAT_CHART_LIMITS.binomialTableValues;
	const exact = tableHidden
		? []
		: distribution.numerators.map((num) => ({ num, den: distribution.denominator }));
	const values = law.values.map((v) => asWritten(v, locale));
	const moments = hypergeometricMoments(distribution);
	const answers = hyper.queries.map((query) =>
		conditional((contains) => hypergeometricCount(distribution, contains), query)
	);
	return {
		kind: 'loi',
		title: spec.title,
		accessibleTitle: title,
		description: title,
		pixelSize: { width: 0, height: 0 },
		indicators: [
			...namedMomentLines(law, moments, false, locale),
			...hyper.queries.map((query, i) =>
				queryLine(query.display, answers[i], hyper.places, locale, true)
			)
		],
		// Sans arrondi : l'Atelier range `A = P(X ⩽ 1)` en fraction
		indicatorValues: [...momentValues(law, moments), ...answers.map(fractionValue)],
		variable: law.variable,
		values,
		probabilities: namedCells(law, exact, hyper.places, locale),
		hiddenLabel: CROSS_TABLE_SPOKEN[locale].hidden,
		tableHidden,
		...(hyper.chart &&
			!tableHidden && {
				chart: lawBars(spec, values, exact, hyper.places, law.variable, locale)
			}),
		vertical:
			values.reduce((width, v) => width + Math.max(v.length, hyper.places + 2) + 1, 0) >
			BINOMIAL_ROW_CHARACTERS
	};
}

// ============================================================================
// LOIS À DENSITÉ (manche 13, PR b)
// ============================================================================

/** Points de la courbe exponentielle, et de son aire */
const DENSITY_SAMPLES = 60;

/**
 * Les lois du lot 4 (L4b) : F(3 ; 20) monte en √x depuis 0, Bêta(0,5 ; 0,5)
 * descend en 1/√x ; 60 points y dessinent des angles
 */
const FINE_DENSITY_SAMPLES = 240;

/** Arrondi « joli » vers le haut : 1, 2, 2,5 ou 5 × 10^k (9,2 → 10) */
function niceCeil(value: number): number {
	const power = 10 ** Math.floor(Math.log10(value));
	const factor = [1, 2, 2.5, 5, 10].find((m) => m * power >= value - 1e-9) ?? 10;
	return Number((factor * power).toPrecision(12));
}

/** Une fraction positive écrite : décimal exact (`1,5`), sinon `2/3` */
function fractionText(value: Fraction, locale: ContentLocale): string {
	return value.isDecimal() ? exactDecimal(value, locale) : formatFraction(value);
}

/** Le texte d'un événement selon la langue (`P(X > 7,5)` / `P(X > 7.5)`) */
function shownEvent(display: string, locale: ContentLocale): string {
	return locale === 'en' ? display.replace(/,/g, '.') : display.replace(/\./g, ',');
}

/** « = 3/10 = 0,3 », « = 1/3 ≈ 0,333 », « = 0 » */
function exactProbabilityText(value: Fraction, places: number, locale: ContentLocale): string {
	if (value.den === 1n) return `= ${value.num}`;
	if (value.isDecimal()) return `= ${formatFraction(value)} = ${exactDecimal(value, locale)}`;
	return `= ${formatFraction(value)} ≈ ${roundedText(value.num, value.den, places, locale).text}`;
}

/** Une valeur approchée de l'exponentielle, arrondie une seule fois */
function approxText(value: number, places: number, locale: ContentLocale): string {
	if (value <= 0) return '= 0';
	if (value >= 1) return '= 1';
	const text = value.toFixed(places);
	return `≈ ${locale === 'en' ? text : text.replace('.', ',')}`;
}

/** Bornes numériques d'un événement de loi à densité ; la conditionnelle : {X > a} */
function eventBounds(query: DensityQuery): { low: number; high: number } {
	const read = (text: string | null, fallback: number) =>
		text === null ? fallback : (Fraction.parse(text)?.toNumber() ?? fallback);
	return { low: read(query.low, -Infinity), high: read(query.high, Infinity) };
}

/**
 * Une ligne écrite avec `e^(…)` ou `10^(…)` découpée en texte / exposant
 * (parenthèses imbriquées comprises : « e^(−0,5 × (5 − 2)) »), et sa lecture
 */
function exponentParts(line: string, locale: ContentLocale): IndicatorLine {
	const segments: IndicatorLine['segments'] = [];
	let spoken = '';
	let rest = line;
	// `start` : le « ^ » ; la base (e, 10) reste dans le texte qui précède
	for (let start = rest.indexOf('^('); start !== -1; start = rest.indexOf('^(')) {
		let depth = 1;
		let end = start + 2;
		for (; end < rest.length && depth > 0; end++) {
			if (rest[end] === '(') depth++;
			else if (rest[end] === ')') depth--;
		}
		const before = rest.slice(0, start);
		const exponent = rest.slice(start + 2, end - 1);
		segments.push({ text: before, exponent: false }, { text: exponent, exponent: true });
		const read = exponent.includes(' ') ? `(${exponent})` : exponent;
		spoken += `${before} ${STAT_TEXT[locale].law.power} ${read}`;
		rest = rest.slice(end);
	}
	if (rest !== '') segments.push({ text: rest, exponent: false });
	return { segments, spoken: spoken + rest };
}

/**
 * Une ligne de l'exponentielle : la forme exacte, puis la valeur approchée
 * (« P(X ⩽ 2) = 1 − e^(−0,5 × 2) = 1 − e^(−1) ≈ 0,632 »).
 */
function exponentialLine(
	query: DensityQuery,
	lambdaText: string,
	variable: string,
	places: number,
	locale: ContentLocale
): string {
	const display = shownEvent(query.display, locale);
	if (query.point) return `${display} = 0 (${STAT_TEXT[locale].law.pointZero(variable)})`;
	const lambda = Fraction.parse(lambdaText) ?? Fraction.ONE;
	const shownLambda = asWritten(lambdaText, locale);
	const showProduct = !lambda.equals(Fraction.ONE);
	const positive = (text: string | null) => {
		const value = text === null ? null : Fraction.parse(text);
		return value === null || value.isNegative() ? Fraction.ZERO : value;
	};
	// e^(−λt) : le produit écrit, puis l'exposant calculé
	const term = (written: string, t: Fraction) => ({
		product: `e^(−${shownLambda} × ${asWritten(written, locale)})`,
		simple: `e^(−${fractionText(lambda.mul(t), locale)})`
	});
	const join = (parts: { product: string; simple: string }[], ones: boolean) => {
		const prefix = ones ? '1 − ' : '';
		const glue = (key: 'product' | 'simple') => prefix + parts.map((p) => p[key]).join(' − ');
		return showProduct ? `${glue('product')} = ${glue('simple')}` : glue('simple');
	};

	if (query.given !== null) {
		const a = positive(query.low);
		const b = positive(query.given);
		// Condition toujours vraie (b ⩽ 0) : c'est P(X > a), écrit comme tel
		// (« e^(−0,5 × (3 − −1)) » donnait une égalité fausse, revue)
		if (b.equals(Fraction.ZERO)) {
			return exponentialLine({ ...query, given: null }, lambdaText, variable, places, locale);
		}
		const value = Math.exp(-lambda.toNumber() * a.sub(b).toNumber());
		if (!a.greaterThan(b)) return `${display} = 1`;
		const difference = `(${asWritten(query.low!, locale)} − ${asWritten(query.given, locale)})`;
		const simple = `e^(−${fractionText(lambda.mul(a.sub(b)), locale)})`;
		const exact = showProduct ? `e^(−${shownLambda} × ${difference}) = ${simple}` : simple;
		return `${display} = ${exact} ${approxText(value, places, locale)}`;
	}

	const low = positive(query.low);
	const high = query.high === null ? null : Fraction.parse(query.high);
	const value = exponentialProbability(lambda.toNumber(), low.toNumber(), high?.toNumber() ?? null);
	if (high !== null && !high.greaterThan(low)) return `${display} = 0`;
	const startsAtZero = low.equals(Fraction.ZERO);
	if (startsAtZero && high === null) return `${display} = 1`;
	const parts: { product: string; simple: string }[] = [];
	if (!startsAtZero) parts.push(term(query.low!, low));
	if (high !== null) parts.push(term(query.high!, high));
	return `${display} = ${join(parts, startsAtZero)} ${approxText(value, places, locale)}`;
}

/**
 * La valeur sans arrondi d'une ligne de `exponentialLine` (mêmes cas, même ordre) :
 * point, conditionnelle sans mémoire, contraire `P(|T − 2| > 1)`, encadrement.
 */
function exponentialValue(query: DensityQuery, lambda: Fraction): number {
	if (query.point) return 0;
	const read = (text: string | null) => (text === null ? null : Fraction.parse(text));
	const rate = lambda.toNumber();
	if (query.given !== null) {
		const a = Math.max(read(query.low)?.toNumber() ?? 0, 0);
		const b = Math.max(read(query.given)?.toNumber() ?? 0, 0);
		if (b === 0) return exponentialValue({ ...query, given: null }, lambda);
		return a <= b ? 1 : Math.exp(-rate * (a - b));
	}
	const inside = exponentialProbability(
		rate,
		read(query.low)?.toNumber() ?? null,
		read(query.high)?.toNumber() ?? null
	);
	return query.complement === true ? 1 - inside : inside;
}

/** F d'une loi uniforme : « (x − 2)/3 », « x/10 » */
function uniformCdf(a: Fraction, b: Fraction, locale: ContentLocale): string {
	const length = b.sub(a);
	const shift = a.isNegative() ? new Fraction(-a.num, a.den) : a;
	const numerator = a.equals(Fraction.ZERO)
		? 'x'
		: `x ${a.isNegative() ? '+' : '−'} ${fractionText(shift, locale)}`;
	if (length.equals(Fraction.ONE)) return numerator;
	const top = numerator === 'x' ? 'x' : `(${numerator})`;
	const bottom = fractionText(length, locale);
	return `${top}/${bottom.includes('/') ? `(${bottom})` : bottom}`;
}

/** F d'une exponentielle : l'exposant « −0,5x », « −x », « −(1/3)x » */
function exponentialCdf(lambdaText: string, locale: ContentLocale): string {
	const lambda = Fraction.parse(lambdaText) ?? Fraction.ONE;
	if (lambda.equals(Fraction.ONE)) return '−x';
	const shown = asWritten(lambdaText, locale);
	return shown.includes('/') ? `−(${shown})x` : `−${shown}x`;
}

/** μ et σ d'une loi normale, en flottants (σ² > 0 : contrôlé par le parseur) */
function normalParameters(law: { mu: string; variance: string }): { mu: number; sigma: number } {
	const mu = Fraction.parse(law.mu)?.toNumber() ?? 0;
	const variance = Fraction.parse(law.variance)?.toNumber() ?? 1;
	return { mu, sigma: Math.sqrt(variance) };
}

/**
 * Le cadre de la courbe d'une loi du lot 4 (L4b) : du quantile 0,1 % (ou de 0,
 * quand la courbe en est proche) au quantile 99,9 % — Fisher, à queue lourde,
 * coupée à 20 fois sa médiane ; Bêta, dans [0 ; 1]. La hauteur : le plus haut
 * point de la courbe, ou, quand elle part de l'infini à un bord, sa hauteur à
 * 5 % de l'axe depuis ce bord (comme χ²(ν), ν < 2).
 */
function twoParameterFrame(
	shaped: TwoParameterLaw,
	curve: (x: number) => number
): { xMin: number; xMax: number; top: number } {
	const low = twoParameterQuantile(shaped, 'lower', 1e-3);
	const high = twoParameterFrameHigh(shaped);
	const xMin = low < high - low ? 0 : low;
	const xMax = shaped.family === 'beta' && 1 - high < high - low ? 1 : high;
	const edges = twoParameterInfiniteEdges(shaped);
	const fifth = (xMax - xMin) / 20;
	const heights = [
		...(edges.left ? [curve(xMin + fifth)] : []),
		...(edges.right ? [curve(xMax - fifth)] : [])
	];
	const top =
		heights.length > 0
			? Math.max(...heights)
			: Math.max(...sampled(xMin, xMax, curve, FINE_DENSITY_SAMPLES).map((point) => point.y));
	return { xMin, xMax, top };
}

/**
 * Une loi à densité de la phase 0 (normale, Student, khi-deux) vue par ses
 * queues, pour `eventProbability` (L1b) ; null pour l'uniforme et l'exponentielle,
 * écrites en valeurs exactes
 */
function densityTailLaw(law: NonNullable<LawData['density']>['law']): TailLaw | null {
	switch (law.family) {
		case 'normal': {
			const { mu, sigma } = normalParameters(law);
			return {
				tails: (x) => ({ lower: normalCdf((x - mu) / sigma), upper: normalCdf((mu - x) / sigma) }),
				support: { low: -Infinity, high: Infinity },
				discrete: false
			};
		}
		case 'student': {
			const nu = Fraction.parse(law.nu)?.toNumber() ?? 1;
			return {
				tails: (t) => studentTails(nu, t),
				support: { low: -Infinity, high: Infinity },
				discrete: false
			};
		}
		case 'chi-squared': {
			const nu = Fraction.parse(law.nu)?.toNumber() ?? 1;
			return {
				tails: (x) => chiSquaredTails(nu, x),
				support: { low: 0, high: Infinity },
				discrete: false
			};
		}
		case 'fisher':
		case 'gamma':
		case 'beta': {
			const shaped = twoParameterLawOf(law);
			return {
				tails: twoParameterTails(shaped),
				support: twoParameterSupport(shaped),
				discrete: false
			};
		}
		default:
			return null;
	}
}

/** Un événement de loi à densité en bornes numériques ; la conditionnelle P(X > a | X > b) */
function densityEvent(query: DensityQuery): LawEvent {
	const read = (text: string | null) =>
		text === null ? null : (Fraction.parse(text)?.toNumber() ?? null);
	if (query.given !== null) {
		return { low: read(query.low), high: null, condition: { low: read(query.given), high: null } };
	}
	return {
		low: read(query.low),
		high: read(query.high),
		...(query.complement === true && { complement: true })
	};
}

/** La ligne d'une probabilité de loi normale, de Student ou du khi-deux (L1b, Q-L1-4) */
function tailLawLine(
	tailLaw: TailLaw,
	query: DensityQuery,
	variable: string,
	places: number,
	locale: ContentLocale
): { line: string; value: IndicatorValue } {
	const display = normalEvent(query.display, locale);
	if (query.point) {
		return {
			line: `${display} = 0 (${STAT_TEXT[locale].law.pointZero(variable)})`,
			value: { float: 0 }
		};
	}
	const probability = eventProbability(tailLaw, densityEvent(query));
	return {
		line: `${display} ${floatProbabilityText(probability, places, locale)}`,
		value: floatValue(probability)
	};
}

/**
 * E, V, σ de la loi de Student T(ν) (L1b) : E = 0 pour ν > 1, V = ν/(ν − 2)
 * pour ν > 2 ; sinon « E(T) n’existe pas pour ν ⩽ 1 » (pas de valeur infinie écrite)
 */
function studentMomentLines(
	law: LawData,
	nuText: string,
	locale: ContentLocale
): { lines: string[]; values: IndicatorValue[] } {
	const nu = Fraction.parse(nuText) ?? Fraction.ONE;
	const two = new Fraction(2n);
	const variance = nu.greaterThan(two) ? nu.div(nu.sub(two)) : Fraction.ONE;
	const moments: RandomVariableLaw = {
		expectation: Fraction.ZERO,
		variance,
		deviation: Math.sqrt(variance.toNumber()),
		exactDeviation: variance.sqrt()
	};
	const text = STAT_TEXT[locale].law;
	const lines = namedMomentLines(law, moments, /[.,%]/.test(nuText), locale);
	const values = momentValues(law, moments);
	law.indicators.forEach((indicator, i) => {
		const exists = indicator === 'esperance' ? nu.greaterThan(Fraction.ONE) : nu.greaterThan(two);
		if (exists) return;
		const letter = indicator === 'esperance' ? 'E' : indicator === 'variance' ? 'V' : 'σ';
		lines[i] = text.noMoment(`${letter}(${law.variable})`, indicator === 'esperance' ? '1' : '2');
		values[i] = null;
	});
	return { lines, values };
}

/** L'écriture d'un événement de loi normale : vrai signe moins (« P(−1,96 ⩽ Y) ») */
function normalEvent(display: string, locale: ContentLocale): string {
	return shownEvent(display, locale).replace(/-/g, '−');
}

/**
 * L'événement hachuré et sa valeur, pour le lecteur d'écran : une
 * conditionnelle hachure {X > a} (« P(X > 5) ≈ 0,082 », revue)
 */
function areaEvent(density: NonNullable<LawData['density']>, locale: ContentLocale): string {
	const area = density.area!;
	const event: DensityQuery = { ...area, given: null };
	const display = shownEvent(
		area.given === null ? area.display : `${area.display.slice(0, area.display.indexOf(' |'))})`,
		locale
	);
	if (area.point) return `${display} = 0`;
	const read = (value: string | null) => (value === null ? null : Fraction.parse(value));
	const tailLaw = densityTailLaw(density.law);
	if (tailLaw !== null) {
		const probability = eventProbability(tailLaw, densityEvent(event));
		return `${display.replace(/-/g, '−')} ${floatProbabilityText(probability, density.places, locale)}`;
	}
	if (density.law.family === 'uniform') {
		const a = Fraction.parse(density.law.a) ?? Fraction.ZERO;
		const b = Fraction.parse(density.law.b) ?? Fraction.ONE;
		const inside = uniformDensityProbability(a, b, read(event.low), read(event.high));
		const value = event.complement === true ? Fraction.ONE.sub(inside) : inside;
		return `${display} ${exactProbabilityText(value, density.places, locale)}`;
	}
	const lambda =
		density.law.family === 'exponential'
			? (Fraction.parse(density.law.lambda)?.toNumber() ?? 1)
			: 1;
	const inside = exponentialProbability(
		lambda,
		read(event.low)?.toNumber() ?? null,
		read(event.high)?.toNumber() ?? null
	);
	const value = event.complement === true ? 1 - inside : inside;
	return `${display} ${approxText(value, density.places, locale)}`;
}

/**
 * Le point entre `outside` (où la courbe dépasse `yMax`) et `inside` (où elle
 * est sous `yMax`) où elle vaut `yMax`, par dichotomie
 */
function topCrossing(
	curve: (x: number) => number,
	outside: number,
	inside: number,
	yMax: number
): number {
	let [over, under] = [outside, inside];
	for (let i = 0; i < 60; i++) {
		const middle = (over + under) / 2;
		if (curve(middle) > yMax) over = middle;
		else under = middle;
	}
	return under;
}

/** `count` + 1 points de la courbe (`DENSITY_SAMPLES` par défaut), de `from` à `to` */
function sampled(
	from: number,
	to: number,
	curve: (x: number) => number,
	count: number = DENSITY_SAMPLES
): ScenePoint[] {
	return Array.from({ length: count + 1 }, (_, i) => {
		const x = from + (i / count) * (to - from);
		return { x, y: curve(x) };
	});
}

/** La courbe de densité et l'aire hachurée, en unités de la loi */
function densityChart(
	spec: StatChartSpec,
	density: NonNullable<LawData['density']>,
	variable: string,
	locale: ContentLocale,
	// Le quantile qui ouvre `probabilités:` (L1c) : son aire et ses flèches
	quantile: QuantileDrawing | null = null,
	// La loi qui approche (L1d) : sa densité en pointillés, et la légende
	approximation: { curve: (x: number) => number; legend: [string, string] } | null = null
): DensityScene {
	const width = COURBE_PIXEL_WIDTH[spec.size];
	const height = width * STAT_CHART_ASPECT_RATIO;
	const law = density.law;
	let xMin: number;
	let xMax: number;
	let top: number;
	let points: ScenePoint[];
	let support: { low: number; high: number };
	let curve: (x: number) => number;
	// La courbe sort par le haut du cadre (χ²(ν), ν < 2) ; `cutRight` : par son bord droit
	// (Bêta(a ; b), b < 1, L4b)
	let cut = false;
	let cutRight = false;
	// Le nombre de points de la courbe
	let samples = DENSITY_SAMPLES;
	if (law.family === 'uniform') {
		const a = Fraction.parse(law.a)?.toNumber() ?? 0;
		const b = Fraction.parse(law.b)?.toNumber() ?? 1;
		top = 1 / (b - a);
		const margin = (b - a) * 0.2;
		// Un peu de marge de part et d'autre ; pas sous 0 pour une loi qui part de 0 ou plus
		xMin = a >= 0 && a - margin < 0 ? 0 : a - margin;
		xMax = b + margin;
		points = [
			...(xMin < a ? [{ x: xMin, y: 0 }] : []),
			{ x: a, y: 0 },
			{ x: a, y: top },
			{ x: b, y: top },
			{ x: b, y: 0 },
			{ x: xMax, y: 0 }
		];
		support = { low: a, high: b };
		// La hauteur de la loi, pas `top` : un cadre imposé (L1h) peut monter plus haut
		const height = top;
		curve = () => height;
	} else if (law.family === 'normal') {
		const { mu, sigma } = normalParameters(law);
		top = normalDensity(mu, sigma, mu);
		// μ ± 4σ : il reste moins de 0,01 % de chaque côté
		xMin = mu - 4 * sigma;
		xMax = mu + 4 * sigma;
		points = Array.from({ length: DENSITY_SAMPLES + 1 }, (_, i) => {
			const x = xMin + (i / DENSITY_SAMPLES) * (xMax - xMin);
			return { x, y: normalDensity(mu, sigma, x) };
		});
		support = { low: -Infinity, high: Infinity };
		curve = (x) => normalDensity(mu, sigma, x);
	} else if (law.family === 'student') {
		const nu = Fraction.parse(law.nu)?.toNumber() ?? 1;
		top = studentDensity(nu, 0);
		// Symétrique : ±4 en général, jusqu'à ±8 pour les queues lourdes (ν petit)
		const half = Math.max(4, Math.min(studentQuantile(nu, 'upper', 0.01), 8));
		xMin = -half;
		xMax = half;
		curve = (t) => studentDensity(nu, t);
		points = sampled(xMin, xMax, curve);
		support = { low: -Infinity, high: Infinity };
	} else if (law.family === 'chi-squared') {
		const nu = Fraction.parse(law.nu)?.toNumber() ?? 1;
		// De 0 (ou du quantile 0,1 % quand la courbe est loin de 0, ν grand) au quantile 99,9 %
		const low = chiSquaredQuantile(nu, 'lower', 1e-3);
		xMax = chiSquaredQuantile(nu, 'upper', 1e-3);
		xMin = low < xMax - low ? 0 : low;
		// ν < 2 : la densité part de l'infini ; le cadre s'arrête à la hauteur en x = 5 % de l'axe
		top =
			nu < 2
				? chiSquaredDensity(nu, xMin + (xMax - xMin) / 20)
				: chiSquaredDensity(nu, Math.max(nu - 2, xMin));
		curve = (x) => chiSquaredDensity(nu, x);
		points = sampled(xMin, xMax, curve);
		support = { low: 0, high: Infinity };
		cut = nu < 2;
	} else if (hasTwoParameters(law)) {
		const shaped = twoParameterLawOf(law);
		curve = twoParameterDensity(shaped);
		({ xMin, xMax, top } = twoParameterFrame(shaped, curve));
		samples = FINE_DENSITY_SAMPLES;
		points = sampled(xMin, xMax, curve, samples);
		support = twoParameterSupport(shaped);
		const edges = twoParameterInfiniteEdges(shaped);
		cut = edges.left;
		cutRight = edges.right;
	} else {
		const lambda = Fraction.parse(law.lambda)?.toNumber() ?? 1;
		top = lambda;
		xMin = 0;
		// Coupée où il reste moins de 1 % : x = ln(100)/λ, arrondi joliment vers le haut
		xMax = niceCeil(Math.log(100) / lambda);
		points = Array.from({ length: DENSITY_SAMPLES + 1 }, (_, i) => {
			const x = (i / DENSITY_SAMPLES) * xMax;
			return { x, y: exponentialDensity(lambda, x) };
		});
		support = { low: 0, high: Infinity };
		curve = (x) => exponentialDensity(lambda, x);
	}
	// Le cadre imposé (L1h, une loi qui suit un curseur) : la courbe refaite sur lui
	const frame = spec.law?.frame;
	if (frame !== undefined && frame.xMax > frame.xMin) {
		xMin = frame.xMin;
		xMax = frame.xMax;
		top = Math.max(top, frame.yMax);
		points =
			law.family === 'uniform'
				? [
						...(xMin < support.low ? [{ x: xMin, y: 0 }] : []),
						{ x: support.low, y: 0 },
						{ x: support.low, y: curve(support.low) },
						{ x: support.high, y: curve(support.high) },
						{ x: support.high, y: 0 },
						...(xMax > support.high ? [{ x: xMax, y: 0 }] : [])
					]
				: sampled(xMin, xMax, curve, samples);
	}
	// La seconde courbe (L1d), sur le même cadre : l'axe vertical monte à la plus haute des deux
	const second = approximation === null ? null : sampled(xMin, xMax, approximation.curve);
	if (second !== null && !cut && !cutRight) top = Math.max(top, ...second.map((point) => point.y));
	const { yMax, ticks } = valueAxis(top, height, 'pourcentages', locale);
	if (cut || cutRight) {
		// χ²(ν), ν < 2 : la courbe décroissante sort par le haut du cadre. Elle part du point
		// où elle vaut yMax (dichotomie) ; l'aire s'arrête au bord du cadre. Bêta(a ; b),
		// b < 1 (L4b) : elle y remonte par la droite ; a et b < 1 : par les deux bords
		const density = curve;
		const lowest = points.reduce((best, point) => (point.y < best.y ? point : best)).x;
		const from = cut ? topCrossing(density, xMin, lowest, yMax) : xMin;
		const to = cutRight ? topCrossing(density, xMax, lowest, yMax) : xMax;
		points = sampled(from, to, density, samples);
		curve = (x) => Math.min(density(x), yMax);
	}
	const step =
		computeGridStep(width / (xMax - xMin), { targetPx: TICK_TARGET_PX }).major || xMax - xMin;
	const first = Math.ceil(xMin / step - 1e-9);
	const xTicks: SceneTick[] = [];
	// Tolérance relative au pas : une tolérance absolue ne finit pas quand xMax est minuscule
	for (let k = first; k * step <= xMax + step * 1e-9; k++) {
		const value = Number((k * step).toPrecision(12));
		xTicks.push({ value, label: formatTick(value, locale) });
	}

	let area: ScenePoint[] | null = null;
	const count = law.family === 'uniform' ? 1 : Math.ceil(samples / 2);
	/** Le bord supérieur de l'aire sous la courbe entre `left` et `right` */
	const edge = (left: number, right: number) =>
		Array.from({ length: count + 1 }, (_, i) => {
			const x = left + ((right - left) * i) / count;
			return { x, y: curve(x) };
		});
	let quantileMarks: DensityScene['quantile'];
	if (quantile !== null) {
		const from = Math.max(quantile.low ?? -Infinity, support.low, xMin);
		const to = Math.min(quantile.high ?? Infinity, support.high, xMax);
		if (to > from) area = [{ x: from, y: 0 }, ...edge(from, to), { x: to, y: 0 }];
		quantileMarks = quantileOverlay(quantile, from, to, curve, xMin, xMax);
	} else if (density.area !== null && !density.area.point) {
		const { low, high } = eventBounds(density.area);
		const from = Math.max(low, support.low, xMin);
		const to = Math.min(high, support.high, xMax);
		if (density.area.complement === true) {
			// `P(|X − m| > a)` : les deux queues, reliées par l'axe (aire nulle entre elles)
			const left = Math.max(support.low, xMin);
			const right = Math.min(support.high, xMax);
			const tails: ScenePoint[] = [];
			if (from > left) tails.push({ x: left, y: 0 }, ...edge(left, from), { x: from, y: 0 });
			if (right > to) tails.push({ x: to, y: 0 }, ...edge(to, right), { x: right, y: 0 });
			area = tails.length > 0 ? tails : null;
		} else if (to > from) {
			area = [{ x: from, y: 0 }, ...edge(from, to), { x: to, y: 0 }];
		}
	}

	const text = STAT_TEXT[locale];
	const shaded =
		quantile !== null
			? ` ; ${text.law.shadedArea(quantileEvent(quantile, variable, locale))}`
			: density.area === null
				? ''
				: ` ; ${text.law.shadedArea(areaEvent(density, locale))}`;
	return {
		kind: 'densite',
		title: null,
		accessibleTitle: text.law.densityCurve,
		description: `${text.law.densityCurve} (${variable})${shaded}.`,
		pixelSize: { width, height },
		indicators: [],
		xMin,
		xMax,
		yMax,
		points,
		area,
		...(quantileMarks !== undefined && { quantile: quantileMarks }),
		xTicks,
		ticks,
		axisTitles: { x: null, y: text.law.density },
		color: spec.color,
		...(second !== null &&
			approximation !== null && {
				// Coupée au haut du cadre (χ²(ν), ν < 2 : le cadre suit la loi exacte)
				second: {
					points: second.map((point) => ({ x: point.x, y: Math.min(point.y, yMax) })),
					color: secondColorOf(spec.color)
				},
				legend: approximation.legend
			})
	};
}

/**
 * Les flèches d'un quantile sur la courbe (L1c, phase 0 § 6e) : la probabilité
 * écrite dans l'aire, une flèche d'elle vers chaque valeur pointée sur l'axe,
 * et l'écriture de la valeur à côté (du côté opposé à l'aire).
 */
function quantileOverlay(
	quantile: QuantileDrawing,
	from: number,
	to: number,
	curve: (x: number) => number,
	xMin: number,
	xMax: number
): DensityScene['quantile'] {
	const middle = to > from ? (from + to) / 2 : (xMin + xMax) / 2;
	const centre = { x: middle, y: curve(middle) * 0.4 };
	return {
		probability: { ...centre, text: quantile.probability },
		marks: quantile.marks
			.filter((mark) => mark.x >= xMin && mark.x <= xMax)
			.map((mark) => ({ x: mark.x, text: mark.text, side: mark.x >= middle ? 'right' : 'left' }))
	};
}

/** Pour le lecteur d'écran : « P(X ⩽ a) = 0,95, a ≈ 1,645 » */
function quantileEvent(quantile: QuantileDrawing, variable: string, locale: ContentLocale): string {
	const marks = quantile.marks.map((mark) => mark.text).join(locale === 'en' ? ' and ' : ' et ');
	return `${quantile.probability} (${marks})`;
}

/**
 * Lois de Student et du khi-deux (`T ~ T(ν)`, `K ~ χ²(ν)`, L1b) : E par
 * défaut, puis les probabilités en flottants par leurs queues ; la courbe.
 * Les valeurs sans arrondi suivent, ligne pour ligne.
 */
function buildPostBacDensityScene(
	spec: StatChartSpec,
	law: LawData,
	family: { family: 'student'; nu: string } | { family: 'chi-squared'; nu: string },
	locale: ContentLocale
): LawScene {
	const density = law.density!;
	const text = STAT_TEXT[locale].law;
	const shownNu = asWritten(family.nu, locale);
	let moments: { lines: string[]; values: IndicatorValue[] };
	if (family.family === 'student') {
		moments = studentMomentLines(law, family.nu, locale);
	} else {
		const nu = Fraction.parse(family.nu) ?? Fraction.ONE;
		const variance = nu.mul(new Fraction(2n));
		const chi: RandomVariableLaw = {
			expectation: nu,
			variance,
			deviation: Math.sqrt(variance.toNumber()),
			exactDeviation: variance.sqrt()
		};
		moments = {
			lines: namedMomentLines(law, chi, /[.,%]/.test(family.nu), locale),
			values: momentValues(law, chi)
		};
	}
	const tailLaw = densityTailLaw(family)!;
	const queries = density.queries.map((query) =>
		tailLawLine(tailLaw, query, law.variable, density.places, locale)
	);
	const title = text.title(
		law.variable,
		family.family === 'student' ? text.student(shownNu) : text.chiSquared(shownNu)
	);
	const chart = density.chart ? densityChart(spec, density, law.variable, locale) : undefined;
	// χ²(ν), ν < 2 : la courbe part de l'infini, coupée en haut du cadre
	const cut = family.family === 'chi-squared' && (Fraction.parse(family.nu)?.toNumber() ?? 2) < 2;
	return {
		kind: 'loi',
		title: spec.title,
		accessibleTitle: title,
		description: title,
		pixelSize: { width: 0, height: 0 },
		indicators: [...moments.lines, ...queries.map((query) => query.line)],
		indicatorValues: [...moments.values, ...queries.map((query) => query.value)],
		variable: law.variable,
		values: [],
		probabilities: [],
		hiddenLabel: CROSS_TABLE_SPOKEN[locale].hidden,
		tableHidden: true,
		...(chart !== undefined && { densityChart: chart }),
		...(chart !== undefined && cut && { chartNote: text.curveCut })
	};
}

/**
 * E, V, σ d'une loi du lot 4 (L4b), exactes ; Fisher : « E(F) n’existe pas
 * pour d₂ ⩽ 2 », « V(F) n’existe pas pour d₂ ⩽ 4 » (comme Student)
 */
function twoParameterMomentLines(
	law: LawData,
	shaped: TwoParameterLaw,
	decimal: boolean,
	locale: ContentLocale
): { lines: string[]; values: IndicatorValue[] } {
	const exact = twoParameterMoments(shaped);
	const variance = exact.variance ?? Fraction.ONE;
	const moments: RandomVariableLaw = {
		expectation: exact.expectation ?? Fraction.ZERO,
		variance,
		deviation: Math.sqrt(variance.toNumber()),
		exactDeviation: variance.sqrt()
	};
	const text = STAT_TEXT[locale].law;
	const lines = namedMomentLines(law, moments, decimal, locale);
	const values = momentValues(law, moments);
	law.indicators.forEach((indicator, i) => {
		const exists = indicator === 'esperance' ? exact.expectation !== null : exact.variance !== null;
		if (exists) return;
		const letter = indicator === 'esperance' ? 'E' : indicator === 'variance' ? 'V' : 'σ';
		const bound = indicator === 'esperance' ? '2' : '4';
		lines[i] = text.noMoment(`${letter}(${law.variable})`, bound, 'd₂');
		values[i] = null;
	});
	return { lines, values };
}

/** Le nom d'une loi du lot 4 (« Γ(1 ; 3), c’est-à-dire E(3) », L4b) */
function twoParameterName(
	family: { family: TwoParameterLaw['family']; first: string; second: string },
	locale: ContentLocale
): string {
	const text = STAT_TEXT[locale].law;
	const first = asWritten(family.first, locale);
	const second = asWritten(family.second, locale);
	const name =
		family.family === 'fisher'
			? text.fisher(first, second)
			: family.family === 'gamma'
				? text.gamma(first, second)
				: text.beta(first, second);
	const alias = twoParameterAlias(twoParameterLawOf(family));
	if (alias === null) return name;
	const write = (value: Fraction) => asWritten(blockNumber(value), locale);
	const aliasName =
		alias.family === 'exponential'
			? text.exponential(write(alias.lambda))
			: alias.family === 'chi-squared'
				? text.chiSquared(write(alias.nu))
				: text.uniformDensity(locale === 'en' ? '[0, 1]' : '[0 ; 1]');
	return text.alias(name, aliasName);
}

/**
 * Lois de Fisher, gamma et bêta (`F ~ F(d₁ ; d₂)`, `G ~ Γ(k ; λ)`,
 * `Y ~ Bêta(a ; b)`, L4b) : E par défaut, puis les probabilités en flottants
 * par leurs queues ; la courbe, coupée en haut du cadre quand elle part de l'infini.
 */
function buildTwoParameterScene(
	spec: StatChartSpec,
	law: LawData,
	family: { family: TwoParameterLaw['family']; first: string; second: string },
	locale: ContentLocale
): LawScene {
	const density = law.density!;
	const text = STAT_TEXT[locale].law;
	const shaped = twoParameterLawOf(family);
	const moments = twoParameterMomentLines(
		law,
		shaped,
		/[.,%]/.test(family.first + family.second),
		locale
	);
	const tailLaw = densityTailLaw(density.law)!;
	const queries = density.queries.map((query) =>
		tailLawLine(tailLaw, query, law.variable, density.places, locale)
	);
	const title = text.title(law.variable, twoParameterName(family, locale));
	const chart = density.chart ? densityChart(spec, density, law.variable, locale) : undefined;
	const edges = twoParameterInfiniteEdges(shaped);
	const cut = edges.left || edges.right;
	return {
		kind: 'loi',
		title: spec.title,
		accessibleTitle: title,
		description: title,
		pixelSize: { width: 0, height: 0 },
		indicators: [...moments.lines, ...queries.map((query) => query.line)],
		indicatorValues: [...moments.values, ...queries.map((query) => query.value)],
		variable: law.variable,
		values: [],
		probabilities: [],
		hiddenLabel: CROSS_TABLE_SPOKEN[locale].hidden,
		tableHidden: true,
		...(chart !== undefined && { densityChart: chart }),
		...(chart !== undefined && cut && { chartNote: text.curveCut })
	};
}

/**
 * Loi à densité (`X ~ U([a ; b])`, `X ~ E(λ)`, manche 13, PR b) : pas de
 * tableau ; E par défaut, F sur demande, puis les probabilités ; la courbe.
 */
function buildDensityScene(spec: StatChartSpec, law: LawData, locale: ContentLocale): LawScene {
	const density = law.density!;
	const text = STAT_TEXT[locale].law;
	let name: string;
	let moments: RandomVariableLaw;
	let decimal: boolean;
	let cdf: string;
	let lines: string[];
	// La valeur sans arrondi de chaque ligne (l'Atelier la range : `A = P(X ⩽ 1)`)
	let values: IndicatorValue[];
	if (density.law.family === 'uniform') {
		const { a: aText, b: bText } = density.law;
		const a = Fraction.parse(aText) ?? Fraction.ZERO;
		const b = Fraction.parse(bText) ?? Fraction.ONE;
		const interval =
			locale === 'en'
				? `[${asWritten(aText, locale)}, ${asWritten(bText, locale)}]`
				: `[${asWritten(aText, locale)} ; ${asWritten(bText, locale)}]`;
		name = text.uniformDensity(interval);
		moments = uniformDensityMoments(a, b);
		// Bornes écrites en décimal : E et V aussi, comme l'exponentielle et la binomiale (revue)
		decimal = /[.,]/.test(aText + bText);
		cdf = text.cdfUniform(uniformCdf(a, b, locale), interval);
		const read = (value: string | null) => (value === null ? null : Fraction.parse(value));
		const exactValues: Fraction[] = [];
		lines = density.queries.map((query) => {
			const display = shownEvent(query.display, locale);
			if (query.point) {
				exactValues.push(Fraction.ZERO);
				return `${display} = 0 (${text.pointZero(law.variable)})`;
			}
			const inside = uniformDensityProbability(a, b, read(query.low), read(query.high));
			const event = query.complement === true ? Fraction.ONE.sub(inside) : inside;
			const value =
				query.given === null
					? event
					: event.mul(
							((given) => new Fraction(given.den, given.num))(
								uniformDensityProbability(a, b, read(query.given), null)
							)
						);
			exactValues.push(value);
			return `${display} ${exactProbabilityText(value, density.places, locale)}`;
		});
		values = exactValues.map(exactValue);
	} else if (density.law.family === 'normal') {
		const { mu: muText, variance: varianceText } = density.law;
		const mu = Fraction.parse(muText) ?? Fraction.ZERO;
		const variance = Fraction.parse(varianceText) ?? Fraction.ONE;
		name = text.normal(asWritten(muText, locale), asWritten(varianceText, locale));
		moments = normalMoments(mu, variance);
		decimal = /[.,]/.test(muText + varianceText);
		// F n'a pas de formule : seulement son dessin (L1f)
		cdf = '';
		// Par les queues : « ≈ 6,2 × 10⁻¹⁶ », « ≈ 1 (l’événement contraire…) » (L1b, Q-L1-4)
		const tailLaw = densityTailLaw(density.law)!;
		const answers = density.queries.map((query) =>
			tailLawLine(tailLaw, query, law.variable, density.places, locale)
		);
		lines = answers.map((answer) => answer.line);
		values = answers.map((answer) => answer.value);
	} else if (density.law.family === 'student' || density.law.family === 'chi-squared') {
		return buildPostBacDensityScene(spec, law, density.law, locale);
	} else if (hasTwoParameters(density.law)) {
		return buildTwoParameterScene(spec, law, density.law, locale);
	} else {
		const lambdaText = density.law.lambda;
		const lambda = Fraction.parse(lambdaText) ?? Fraction.ONE;
		name = text.exponential(asWritten(lambdaText, locale));
		moments = exponentialMoments(lambda);
		decimal = /[.,%]/.test(lambdaText);
		cdf = text.cdfExponential(exponentialCdf(lambdaText, locale));
		lines = density.queries.map((query) => {
			// `P(|T − 2| > 1)` : 1 − P(1 ⩽ T ⩽ 3), valeur approchée seule
			if (query.complement === true) {
				const inside = exponentialProbability(
					lambda.toNumber(),
					Fraction.parse(query.low ?? '')?.toNumber() ?? null,
					Fraction.parse(query.high ?? '')?.toNumber() ?? null
				);
				return `${shownEvent(query.display, locale)} ${approxText(1 - inside, density.places, locale)}`;
			}
			return exponentialLine(query, lambdaText, law.variable, density.places, locale);
		});
		values = density.queries.map((query) => ({ float: exponentialValue(query, lambda) }));
	}
	const title = text.title(law.variable, name);
	const indicators = [
		...namedMomentLines(law, moments, decimal, locale),
		...(density.cdf && cdf !== '' ? [cdf] : []),
		...lines
	];
	const indicatorValues = [
		...momentValues(law, moments),
		...(density.cdf && cdf !== '' ? [null] : []),
		...values
	];
	return {
		kind: 'loi',
		title: spec.title,
		accessibleTitle: title,
		description: title,
		pixelSize: { width: 0, height: 0 },
		indicators,
		indicatorValues,
		// De vrais exposants à l'écran et dans le PDF (fiche compilée : « e^(−1) » en clair)
		...(indicators.some((line) => line.includes('e^(')) && {
			indicatorParts: indicators.map((line) => exponentParts(line, locale))
		}),
		variable: law.variable,
		values: [],
		probabilities: [],
		hiddenLabel: CROSS_TABLE_SPOKEN[locale].hidden,
		tableHidden: true,
		...(density.chart && { densityChart: densityChart(spec, density, law.variable, locale) })
	};
}

/**
 * `probabilités:` d'une loi donnée par un tableau (K12c du chantier calculatrice) :
 * la somme EXACTE des probabilités des valeurs voulues, écrite comme E(X)
 * (`P(X ⩾ 2) = 1/2 = 0,5`) ; une valeur hors du tableau compte pour 0. Le parseur
 * a refusé `probabilités:` avec une probabilité « ? ».
 */
function tableQueryLines(law: LawData, locale: ContentLocale): IndicatorLines {
	const values = law.values.map(lawFraction);
	const probabilities = law.probabilities.map((p) => lawFraction(p ?? ''));
	// Seule la loi d'une somme calculée s'arrondit ; celle de l'auteur reste exacte
	const summed = law.sum !== undefined && law.sum.family === null;
	const small = !summed || shownAsFractions(probabilities);
	const lines: string[] = [];
	const lineValues: IndicatorValue[] = [];
	for (const query of law.tableQueries ?? []) {
		const low = query.low === null ? null : Fraction.parse(query.low);
		const high = query.high === null ? null : Fraction.parse(query.high);
		const sum = Fraction.sum(
			probabilities.filter((_, i) => {
				const x = values[i];
				const aboveLow =
					low === null || (query.lowStrict ? x.greaterThan(low) : !low.greaterThan(x));
				const belowHigh =
					high === null || (query.highStrict ? high.greaterThan(x) : !x.greaterThan(high));
				return aboveLow && belowHigh;
			})
		);
		const display = query.display
			.replace(/-/g, '−')
			.replace(locale === 'en' ? /,/g : /\./g, locale === 'en' ? '.' : ',');
		// La loi d'une somme (L1e) aux fractions géantes : arrondie, comme une loi binomiale
		lines.push(
			small
				? `${display} ${exactWithDecimal(sum, locale)}`
				: queryLine(query.display, { num: sum.num, den: sum.den }, SUM_PLACES, locale, true)
		);
		lineValues.push(exactValue(sum));
	}
	return { lines, values: lineValues };
}

/**
 * Une loi et ses quantiles (`P(X ⩽ ?) = 0,95`, L1c) : les lignes des quantiles
 * glissées parmi les probabilités, dans l'ordre écrit ; le dessin montre le
 * premier quantile quand il ouvre `probabilités:` (`quantileDrawn`).
 */
function buildLawScene(spec: StatChartSpec, locale: ContentLocale): LawScene {
	const built = buildLawWithAnswers(spec, locale);
	const law = spec.law!;
	const scene = law.sum === undefined ? built : withSum(built, law.sum, law.variable, locale);
	if (law.cdfDrawn !== true) return scene;
	const drawing =
		law.quantileDrawn === true ? (quantileAnswers(law, locale)[0]?.drawing ?? null) : null;
	const chart = cdfChart(spec, law, scene, drawing, locale);
	return chart === null ? scene : { ...scene, cdfChart: chart };
}

/**
 * La fonction de répartition à côté du dessin de la loi (L1f, phase 0 § 6b) :
 * loi à densité, la courbe de F sur le cadre de la densité ; loi discrète,
 * l'escalier des bâtons dessinés. Sans dessin de la loi (trop de valeurs) : null.
 */
function cdfChart(
	spec: StatChartSpec,
	law: LawData,
	scene: LawScene,
	drawing: QuantileDrawing | null,
	locale: ContentLocale
): CdfScene | null {
	const text = STAT_TEXT[locale].law;
	let frame: { xMin: number; xMax: number; xTicks: SceneTick[] };
	let points: ScenePoint[] | null = null;
	let steps: CdfScene['steps'] = null;
	let height: number;
	if (scene.densityChart !== undefined && law.density !== null) {
		const density = scene.densityChart;
		frame = density;
		height = density.pixelSize.height;
		points = cdfCurve(law.density.law, density.xMin, density.xMax);
	} else if (scene.chart !== undefined) {
		// Les bâtons de la loi seule (pas ceux, hachurés, d'une loi qui approche)
		const bars = scene.chart.bars.filter((bar) => bar.series !== 1);
		const xs = bars.map((bar) => Number(bar.label.replace('−', '-').replace(',', '.')));
		if (xs.length === 0 || xs.some((x) => !Number.isFinite(x))) return null;
		// Une marge d'un écart (le plus petit) de chaque côté : 1 pour une loi entière
		const gaps = xs.slice(1).map((x, i) => x - xs[i]);
		const margin = gaps.length === 0 ? 1 : Math.min(...gaps);
		const xMin = Number((xs[0] - margin).toPrecision(12));
		const xMax = Number((xs.at(-1)! + margin).toPrecision(12));
		let cumulated = 0;
		steps = [{ from: xMin, to: xs[0], y: 0 }];
		bars.forEach((bar, i) => {
			cumulated += bar.value;
			steps!.push({ from: xs[i], to: xs[i + 1] ?? xMax, y: Math.min(cumulated, 1) });
		});
		height = scene.chart.pixelSize.height;
		frame = { xMin, xMax, xTicks: integerTicks(xMin, xMax, scene.chart.pixelSize.width, locale) };
	} else {
		return null;
	}
	const width = COURBE_PIXEL_WIDTH[spec.size];
	const { yMax, ticks } = valueAxis(1, height, 'pourcentages', locale);
	// La lecture du quantile (§ 6e) : seulement pour les valeurs qui ont une hauteur sur F
	const readings = (drawing?.marks ?? []).flatMap((mark) =>
		mark.level === undefined || mark.x < frame.xMin || mark.x > frame.xMax
			? []
			: [{ x: mark.x, level: mark.level.value, levelText: mark.level.text, text: mark.text }]
	);
	const read =
		readings.length === 0
			? ''
			: ` ; ${readings.map((reading) => `F(${reading.text.split(' ')[0]}) = ${reading.levelText}, ${reading.text}`).join(' ; ')}`;
	// Deux lois superposées : pas de curseur pour l'instant (Q-F-2)
	const cursor =
		law.approximation === undefined
			? cdfCursor(law, frame, points !== null ? null : steps!.slice(1), locale)
			: null;
	return {
		kind: 'repartition',
		title: null,
		accessibleTitle: text.cdfChart,
		description: `${text.cdfChart} (${law.variable})${read}.`,
		pixelSize: { width, height },
		indicators: [],
		xMin: frame.xMin,
		xMax: frame.xMax,
		yMax: Math.max(yMax, 1),
		points,
		steps,
		...(readings.length > 0 && { readings }),
		xTicks: frame.xTicks,
		ticks,
		axisTitles: { x: null, y: text.cdfAxis },
		color: spec.color,
		...(cursor !== null && { cursor })
	};
}

/** En deçà de cette marge sous 0,5, F n'a pas encore atteint la médiane (flottants) */
const MEDIAN_TOLERANCE = 1e-12;

/**
 * Les positions du curseur (L1f-b, § 6f) : loi à densité, un pas rond (la
 * puissance de 10 la plus proche du centième de la largeur) d'un bord à
 * l'autre ; loi discrète, les valeurs des bâtons (`steps`, le premier palier
 * à 0 retiré). Départ : la médiane. Null si la loi n'a aucune position.
 */
function cdfCursor(
	law: LawData,
	frame: { xMin: number; xMax: number },
	steps: { from: number; y: number }[] | null,
	locale: ContentLocale
): CdfScene['cursor'] | null {
	const value = cursorValue(law, locale);
	let xs: number[];
	if (steps === null) {
		const step = 10 ** Math.round(Math.log10((frame.xMax - frame.xMin) / 100));
		xs = [];
		const last = Math.floor(frame.xMax / step + 1e-9);
		for (let k = Math.ceil(frame.xMin / step - 1e-9); k <= last; k++) {
			xs.push(Number((k * step).toPrecision(12)));
		}
	} else {
		xs = steps.map((step) => step.from);
	}
	if (xs.length === 0) return null;
	const stops = xs.map((x, i): CdfCursorStop => {
		const xText = formatTick(x, locale);
		const { level, text } = value(x, xText, steps?.[i].y ?? null);
		return {
			x,
			xText,
			level,
			levelText: shortProbability(text),
			text: `F(${xText}) = P(${law.variable} ⩽ ${xText}) ${text}`
		};
	});
	let start: number;
	if (steps === null) {
		start = 0;
		stops.forEach((stop, i) => {
			if (Math.abs(stop.level - 0.5) < Math.abs(stops[start].level - 0.5)) start = i;
		});
	} else {
		start = stops.findIndex((stop) => stop.level >= 0.5 - MEDIAN_TOLERANCE);
		if (start === -1) start = stops.length - 1;
	}
	return { stops, start };
}

/** « ≈ 0,885 » → « 0,885 » ; « = 2/5 = 0,4 » → « 0,4 » ; « ≈ 1 (l’événement…) » → « 1 » */
function shortProbability(text: string): string {
	const head = text.split(' (')[0];
	return head
		.split(/(?:^|\s)[=≈]\s/)
		.at(-1)!
		.trim();
}

/**
 * F(x) et son écriture après l'événement, pour le curseur : comme `P(X ⩽ x)`
 * tapé — par les queues (« ≈ 0,885 », « ≈ 1 (l’événement contraire…) »),
 * en valeur exacte pour la loi uniforme (« = 2/5 = 0,4 ») ; une loi discrète
 * sans queues (somme calculée) : le cumul des bâtons (`cumulated`).
 */
function cursorValue(
	law: LawData,
	locale: ContentLocale
): (x: number, xText: string, cumulated: number | null) => { level: number; text: string } {
	const density = law.density;
	if (density?.law.family === 'uniform') {
		const a = Fraction.parse(density.law.a) ?? Fraction.ZERO;
		const b = Fraction.parse(density.law.b) ?? Fraction.ONE;
		return (x, xText) => {
			const high = Fraction.parse(xText.replace('−', '-').replace(',', '.')) ?? Fraction.ZERO;
			const value = uniformDensityProbability(a, b, null, high);
			return {
				level: value.toNumber(),
				text: exactProbabilityText(value, density.places, locale)
			};
		};
	}
	const tailed = cursorTailLaw(law);
	if (tailed !== null) {
		return (x) => {
			const probability = eventProbability(tailed.law, { low: null, high: x });
			return {
				level: probability.value,
				text: floatProbabilityText(probability, tailed.places, locale)
			};
		};
	}
	return (_x, _xText, cumulated) => {
		const level = Math.min(cumulated ?? 0, 1);
		const probability: FloatProbability = {
			value: level,
			complement: 1 - level,
			possible: level > 0,
			complementPossible: level < 1
		};
		return { level, text: floatProbabilityText(probability, 3, locale) };
	};
}

/** La loi vue par ses queues pour le curseur, et ses décimales ; null : pas de queues */
function cursorTailLaw(law: LawData): { law: TailLaw; places: number } | null {
	const density = law.density;
	if (density) {
		if (density.law.family === 'exponential') {
			const lambda = Fraction.parse(density.law.lambda)?.toNumber() ?? 1;
			return {
				law: {
					tails: (x) =>
						x <= 0
							? { lower: 0, upper: 1 }
							: { lower: -Math.expm1(-lambda * x), upper: Math.exp(-lambda * x) },
					support: { low: 0, high: Infinity },
					discrete: false
				},
				places: density.places
			};
		}
		const tails = densityTailLaw(density.law);
		return tails === null ? null : { law: tails, places: density.places };
	}
	if (law.binomial) {
		const p = Fraction.parse(law.binomial.p)?.toNumber() ?? 0;
		return { law: binomialTailLaw(law.binomial.n, p), places: law.binomial.places };
	}
	if (law.poisson) {
		const lambda = Fraction.parse(law.poisson.lambda)?.toNumber() ?? 1;
		return { law: poissonTailLaw(lambda), places: law.poisson.places };
	}
	if (law.hypergeometric) {
		const { population, successes, draws, places } = law.hypergeometric;
		const distribution = hypergeometricDistribution(population, successes, draws);
		return {
			law: {
				tails: hypergeometricTails(distribution),
				support: { low: distribution.lowest, high: distribution.highest },
				discrete: true
			},
			places
		};
	}
	if (law.geometric) {
		// P(X > k) = (1 − p)^k, à partir de 1
		const logQ = Math.log1p(-(Fraction.parse(law.geometric.p)?.toNumber() ?? 0));
		return {
			law: {
				tails: (k) =>
					k < 1
						? { lower: 0, upper: 1 }
						: { lower: -Math.expm1(k * logQ), upper: Math.exp(k * logQ) },
				support: { low: 1, high: Infinity },
				discrete: true
			},
			places: law.geometric.places
		};
	}
	if (law.uniform) {
		const { a, b } = law.uniform;
		const count = b - a + 1;
		return {
			law: {
				tails: (k) => {
					const below = Math.min(Math.max(Math.floor(k) - a + 1, 0), count);
					return { lower: below / count, upper: (count - below) / count };
				},
				support: { low: a, high: b },
				discrete: true
			},
			places: law.uniform.places
		};
	}
	return null;
}

/** Les graduations d'un axe horizontal d'escalier : un pas rond, sur le cadre */
function integerTicks(
	xMin: number,
	xMax: number,
	width: number,
	locale: ContentLocale
): SceneTick[] {
	const step =
		computeGridStep(width / (xMax - xMin), { targetPx: TICK_TARGET_PX }).major || xMax - xMin;
	const ticks: SceneTick[] = [];
	for (let k = Math.ceil(xMin / step - 1e-9); k * step <= xMax + step * 1e-9; k++) {
		const value = Number((k * step).toPrecision(12));
		ticks.push({ value, label: formatTick(value, locale) });
	}
	return ticks;
}

/** La courbe de F d'une loi à densité, de `xMin` à `xMax` */
function cdfCurve(
	law: NonNullable<LawData['density']>['law'],
	xMin: number,
	xMax: number
): ScenePoint[] {
	if (law.family === 'uniform') {
		// Affine entre a et b : quatre points exacts
		const a = Fraction.parse(law.a)?.toNumber() ?? 0;
		const b = Fraction.parse(law.b)?.toNumber() ?? 1;
		return [
			...(xMin < a ? [{ x: xMin, y: 0 }] : []),
			{ x: a, y: 0 },
			{ x: b, y: 1 },
			...(xMax > b ? [{ x: xMax, y: 1 }] : [])
		];
	}
	if (law.family === 'exponential') {
		const lambda = Fraction.parse(law.lambda)?.toNumber() ?? 1;
		return sampled(xMin, xMax, (x) => (x <= 0 ? 0 : -Math.expm1(-lambda * x)));
	}
	const tails = densityTailLaw(law)!.tails;
	return sampled(xMin, xMax, (x) => {
		// Hors du support (khi-deux avant 0) : 0
		if (law.family === 'chi-squared' && x <= 0) return 0;
		return tails(x).lower;
	});
}

/**
 * La loi d'une somme (L1e ; phase 0, § 5) : le titre dit d'où elle vient
 * (« Loi de S = X + Y (X et Y supposées indépendantes) : B(15 ; 0,3) »), E et V
 * aussi (« E(S) = E(X) + E(Y) = 7 ») ; les lignes restent alignées sur leurs valeurs
 */
function withSum(scene: LawScene, sum: LawSum, variable: string, locale: ContentLocale): LawScene {
	const en = locale === 'en';
	const head = `${variable} = ${sum.left} + ${sum.right}`;
	const origin = en
		? `Distribution of ${head} (${sum.left} and ${sum.right} assumed independent)`
		: `Loi de ${head} (${sum.left} et ${sum.right} supposées indépendantes)`;
	const plain = en ? `Distribution of ${variable}` : `Loi de ${variable}`;
	const retitle = (title: string) =>
		title.startsWith(plain) ? `${origin}${title.slice(plain.length)}` : title;
	const expand = (line: string) => {
		const moment = /^(E|V)\(([A-Z])\) (?=[=≈])/.exec(line);
		if (moment === null || moment[2] !== variable) return line;
		const [whole, letter] = moment;
		return `${letter}(${variable}) = ${letter}(${sum.left}) + ${letter}(${sum.right}) ${line.slice(whole.length)}`;
	};
	return {
		...scene,
		accessibleTitle: retitle(scene.accessibleTitle),
		description: retitle(scene.description ?? scene.accessibleTitle),
		indicators: scene.indicators.map(expand),
		...(scene.indicatorParts !== undefined && {
			indicatorParts: scene.indicatorParts.map((part) => {
				const first = part.segments[0];
				if (first === undefined || first.exponent) return part;
				const text = expand(first.text);
				return text === first.text
					? part
					: {
							segments: [{ ...first, text }, ...part.segments.slice(1)],
							spoken: expand(part.spoken)
						};
			})
		})
	};
}

/**
 * Une loi et ses quantiles (`P(X ⩽ ?) = 0,95`, L1c) et ses approximations (L1d)
 */
function buildLawWithAnswers(spec: StatChartSpec, locale: ContentLocale): LawScene {
	const scene = buildLawBase(spec, locale);
	const law = spec.law!;
	const quantiles = law.quantiles ?? [];
	const approximation = law.approximation;
	if (quantiles.length === 0 && approximation === undefined) return scene;
	const answers = quantiles.length === 0 ? [] : quantileAnswers(law, locale);
	const approximated = approximation === undefined ? null : approximationLines(law, locale);
	const count = lawQueryCount(law);
	/**
	 * Les lignes de la loi, puis celles des probabilités : chacune suivie de ses
	 * lignes approchées (L1d), les quantiles à leur place (L1c) ; l'annonce de
	 * l'approximation juste avant les probabilités
	 */
	const merge = <T>(
		lines: readonly T[],
		extra: (answer: QuantileAnswer) => T[],
		added: (text: string) => T
	): T[] => {
		const base = lines.length - count;
		const groups = lines
			.slice(base)
			.map((line, i) => [line, ...(approximated?.perQuery[i] ?? []).map(added)]);
		const merged = mergeQuantileLines(
			groups,
			count,
			quantiles,
			answers.map((answer) => [extra(answer)])
		);
		return [
			...lines.slice(0, base),
			...(approximated === null ? [] : [added(approximated.header)]),
			...merged.flat()
		];
	};
	const plain = (line: string): IndicatorLine => ({
		segments: [{ text: line, exponent: false }],
		spoken: line
	});
	const drawing = law.quantileDrawn === true ? (answers[0]?.drawing ?? null) : null;
	const overlay =
		approximation?.drawn === true ? approximationOverlay(spec, law, scene, locale) : null;
	const bars = overlay?.kind === 'bars' ? overlay.chart : (scene.chart ?? null);
	return {
		...scene,
		indicators: merge(
			scene.indicators,
			(answer) => answer.lines,
			(line) => line
		),
		...(scene.indicatorValues !== undefined && {
			indicatorValues: merge<IndicatorValue>(
				scene.indicatorValues,
				(answer) => answer.values,
				() => null
			)
		}),
		...(scene.indicatorParts !== undefined && {
			indicatorParts: merge(scene.indicatorParts, (answer) => answer.lines.map(plain), plain)
		}),
		...((drawing !== null || overlay?.kind === 'density') &&
			scene.densityChart !== undefined &&
			law.density !== null && {
				densityChart: densityChart(
					spec,
					law.density,
					law.variable,
					locale,
					drawing,
					overlay?.kind === 'density' ? overlay : null
				)
			}),
		...(bars !== null && { chart: drawing !== null ? quantileBars(bars, drawing) : bars }),
		// Trop de valeurs pour les bâtons (B(10⁶ ; 0,5)) : aucun dessin, les lignes restent
		...(overlay?.kind === 'none' && { chart: undefined }),
		// Bâtons coupés, ou aucun : la mention dessous (L1d-bis) remplace celle de la loi seule
		...((overlay?.kind === 'bars' || overlay?.kind === 'none') && { chartNote: overlay.note })
	};
}

/** Au-delà de ce nombre de bâtons, l'approximation n'écrit qu'une valeur sur cinq (L1d) */
const APPROXIMATION_LABELS_EVERY_VALUE = 20;

/** Le dessin d'une approximation (L1d) : bâtons et courbe ou bâtons hachurés, ou deux courbes */
type ApproximationOverlay =
	| { kind: 'bars'; chart: BarScene; note: string | undefined }
	| { kind: 'density'; curve: (x: number) => number; legend: [string, string] }
	| { kind: 'none'; note: string | undefined };

/**
 * Les deux lois superposées (L1d, § 6d) : une loi à valeurs entières en bâtons
 * autour de son espérance (même quand elle a trop de valeurs pour son tableau),
 * la loi qui approche en courbe (densité) ou en bâtons hachurés (Poisson) ; une
 * loi à densité : sa courbe, et l'autre en pointillés. La légende nomme les deux.
 */
function approximationOverlay(
	spec: StatChartSpec,
	law: LawData,
	scene: LawScene,
	locale: ContentLocale
): ApproximationOverlay | null {
	const approximation = law.approximation!;
	const legend: [string, string] = [
		sourceName(scene.accessibleTitle),
		approximationName(approximation, locale)
	];
	const approximating = approximatingOf(approximation);
	if (law.density !== null) {
		const curve = approximatingDensity(approximating);
		return curve === null ? null : { kind: 'density', curve, legend };
	}
	const window = approximationWindow(law);
	const note = approximationWindowNote(law, window, locale);
	if (!window.drawn) return { kind: 'none', note };
	const values = Array.from({ length: window.last - window.first + 1 }, (_, i) => window.first + i);
	const places = 3;
	const bars = probabilityBars(
		spec,
		values.map(String),
		values.map((k) => {
			const mass = sourceMass(law, k);
			return { value: mass, shown: `≈ ${withDecimalMark(mass.toFixed(places), locale)}` };
		}),
		law.variable,
		locale
	);
	// Plus de 20 bâtons (B(100 ; 0,3) : 39) : une valeur sur cinq écrite, à plat ; une
	// étiquette par bâton reste (le dessin compte les catégories d'après elles)
	if (values.length > APPROXIMATION_LABELS_EVERY_VALUE) {
		bars.labels = bars.labels.map((label, i) =>
			values[i] % 5 === 0 ? label : { ...label, text: '' }
		);
		bars.rotateLabels = false;
	}
	const height = bars.pixelSize.height;
	const center = (bar: SceneBar) => (bar.left + bar.right) / 2;
	if (approximating.family === 'poisson' || approximating.family === 'binomial') {
		// Deux bâtons par valeur : la loi exacte, puis celle qui approche (Poisson, B), hachurée
		const split = bars.bars.flatMap((bar, i) => {
			const middle = center(bar);
			const mass = approximatingMass(approximating, values[i]);
			return [
				{ ...bar, right: middle },
				{ ...bar, value: mass, valueLabel: '', series: 1 as const, left: middle }
			];
		});
		const top = Math.max(...split.map((bar) => bar.value));
		const { yMax, ticks } = valueAxis(top, height, 'pourcentages', locale);
		return {
			kind: 'bars',
			chart: { ...bars, bars: split, yMax, ticks, legend, secondColor: secondColorOf(bars.color) },
			note
		};
	}
	const curve = approximatingDensity(approximating)!;
	const first = center(bars.bars[0]);
	const step = bars.bars.length > 1 ? center(bars.bars[1]) - first : 1;
	// La courbe d'une demi-unité avant la première valeur à une demi-unité après la dernière
	const samples = Math.max(DENSITY_SAMPLES, values.length * 4);
	const from = window.first - 0.5;
	const to = window.last + 0.5;
	const points = Array.from({ length: samples + 1 }, (_, i) => {
		const x = from + ((to - from) * i) / samples;
		return { x: first + (x - window.first) * step, y: curve(x) };
	});
	const top = Math.max(...bars.bars.map((bar) => bar.value), ...points.map((p) => p.y));
	const { yMax, ticks } = valueAxis(top, height, 'pourcentages', locale);
	return {
		kind: 'bars',
		chart: {
			...bars,
			yMax,
			ticks,
			overlay: { points, color: secondColorOf(bars.color), legend }
		},
		note
	};
}

/**
 * Les bâtons d'un quantile (L1c) : ceux de l'événement en couleur, les autres
 * en gris (comme `intervalle:`), et la flèche sur k. Un `intervalle:` déjà
 * colorié garde ses couleurs.
 */
function quantileBars(chart: BarScene, drawing: QuantileDrawing): BarScene {
	if (chart.bars.some((bar) => bar.highlighted !== undefined)) return chart;
	const valueOf = (label: string) => Number(label.replace('−', '-').replace(',', '.'));
	const inside = (x: number) =>
		(drawing.low === null || x >= drawing.low) && (drawing.high === null || x <= drawing.high);
	return {
		...chart,
		bars: chart.bars.map((bar) => {
			// Les bâtons hachurés de la loi qui approche (L1d) ne sont ni coloriés ni marqués
			if (bar.series === 1) return bar;
			const x = valueOf(bar.label);
			const mark = drawing.marks.find((m) => m.x === x);
			return {
				...bar,
				highlighted: inside(x),
				...(mark !== undefined && { mark: mark.text })
			};
		})
	};
}

function buildLawBase(spec: StatChartSpec, locale: ContentLocale): LawScene {
	const law = spec.law;
	if (law === null) throw new Error('Loi sans données');
	if (law.binomial !== null) return buildBinomialScene(spec, law, locale);
	if (law.binomialFloat != null) return buildBinomialFloatScene(spec, law, locale);
	if (law.geometric !== null) return buildGeometricScene(spec, law, locale);
	if (law.poisson != null) return buildPoissonScene(spec, law, locale);
	if (law.hypergeometric != null) return buildHypergeometricScene(spec, law, locale);
	if (law.uniform !== null) return buildUniformScene(spec, law, locale);
	if (law.density !== null) return buildDensityScene(spec, law, locale);
	const spoken = CROSS_TABLE_SPOKEN[locale];
	// La loi calculée d'une somme (L1e) : jusqu'à 1 000 valeurs, fractions géantes
	const summed = law.sum !== undefined && law.sum.family === null ? law.sum : null;
	const exactValues = law.values.map(lawFraction);
	const exactProbabilities = law.probabilities.map((p) => lawFraction(p ?? ''));
	const small = summed === null || shownAsFractions(exactProbabilities);

	let indicators: string[] = [];
	let indicatorValues: IndicatorValue[] | undefined;
	if (law.indicators.length > 0) {
		// Le parseur a refusé les indicateurs avec une probabilité « ? »
		const outcome = randomVariable(exactValues, exactProbabilities);
		if (outcome === null || !outcome.ok) {
			throw new Error(`Loi invalide : ${outcome?.ok === false ? outcome.message : 'vide'}`);
		}
		indicators = law.indicators.map((indicator) => {
			const line = formatLawIndicators(law.variable, outcome.value, locale, [indicator])[0];
			const value =
				indicator === 'esperance'
					? outcome.value.expectation
					: indicator === 'variance'
						? outcome.value.variance
						: null;
			// Somme : E et V en décimal quand il tombe juste (5,5 plutôt que 11/2 ≈ 5,5)
			if (summed === null || value === null || !value.isDecimal() || value.den === 1n) return line;
			return `${indicator === 'esperance' ? 'E' : 'V'}(${law.variable}) = ${exactDecimal(value, locale)}`;
		});
		// Les mêmes valeurs, sans arrondi (`.loi` de la calculatrice, K12b)
		indicatorValues = momentValues(law, outcome.value);
	}
	if ((law.tableQueries ?? []).length > 0) {
		const queries = tableQueryLines(law, locale);
		indicators = [...indicators, ...queries.lines];
		indicatorValues = [...(indicatorValues ?? []), ...queries.values];
	}

	const title = locale === 'en' ? `Distribution of ${law.variable}` : `Loi de ${law.variable}`;
	const tableHidden = summed !== null && law.values.length > SUM_TABLE_VALUES;
	const cells: SceneCell[] = tableHidden
		? []
		: law.probabilities.map((p, i) =>
				p === null || law.masked.includes(i)
					? { text: '', hidden: true, srText: null }
					: {
							text: small
								? asWritten(p, locale)
								: roundedText(
										exactProbabilities[i].num,
										exactProbabilities[i].den,
										SUM_PLACES,
										locale
									).text,
							hidden: false,
							srText: null
						}
			);
	const shownValues = law.values.map((v) => asWritten(v, locale));
	const sumChart =
		summed?.chart === true ? sumBars(spec, law, shownValues, exactProbabilities, locale) : null;
	return {
		kind: 'loi',
		title: spec.title,
		accessibleTitle: title,
		description: title,
		pixelSize: { width: 0, height: 0 },
		indicators,
		...(indicatorValues !== undefined && { indicatorValues }),
		variable: law.variable,
		values: shownValues,
		probabilities: cells,
		hiddenLabel: spoken.hidden,
		...(summed !== null && {
			tableHidden,
			// Arrondies, comme une loi binomiale : verticales si la ligne déborde d'une colonne
			// de fiche ; en fractions (deux dés), à l'horizontale comme une loi donnée par un tableau
			vertical: !small && cells.length * (SUM_PLACES + 3) > BINOMIAL_ROW_CHARACTERS
		}),
		...(sumChart?.chart !== undefined && { chart: sumChart.chart }),
		...(sumChart?.note !== undefined && { chartNote: sumChart.note })
	};
}

/** Une loi donnée par un tableau, écrite par l'auteur ou calculée (somme, L1e, sans plafond de chiffres) */
function lawFraction(text: string): Fraction {
	return Fraction.parse(text) ?? Fraction.parseComputed(text) ?? Fraction.ZERO;
}

/** Décimales des probabilités arrondies de la loi d'une somme (L1e), comme une loi binomiale */
const SUM_PLACES = 3;

/** Les probabilités d'une somme se montrent en fractions sous ce dénominateur (1/36), arrondies au-delà */
const SUM_FRACTION_DENOMINATOR = 10_000n;

/** Toutes les probabilités ont-elles un petit dénominateur (deux dés : 36) ? */
function shownAsFractions(probabilities: readonly Fraction[]): boolean {
	return probabilities.every((p) => p.den <= SUM_FRACTION_DENOMINATOR);
}

/**
 * `diagramme: oui` de la loi d'une somme (L1e) : ses bâtons, jusqu'à 60 valeurs ;
 * au-delà, la mention, comme les deux lois superposées (L1d-bis)
 */
function sumBars(
	spec: StatChartSpec,
	law: LawData,
	labels: readonly string[],
	probabilities: readonly Fraction[],
	locale: ContentLocale
): { chart?: BarScene; note?: string } {
	const count = law.values.length;
	if (count > SUM_CHART_VALUES) {
		return {
			note:
				locale === 'en'
					? `too many values to draw (${count}): only the probabilities are given`
					: `trop de valeurs à dessiner (${count}) : seules les probabilités sont données`
		};
	}
	const chart = lawBars(
		spec,
		labels,
		probabilities.map((p) => ({ num: p.num, den: p.den })),
		SUM_PLACES,
		law.variable,
		locale
	);
	// Plus de 20 bâtons : une valeur sur cinq écrite, comme les approximations (L1d)
	if (count > APPROXIMATION_LABELS_EVERY_VALUE) {
		chart.labels = chart.labels.map((label, i) => (i % 5 === 0 ? label : { ...label, text: '' }));
		chart.rotateLabels = false;
	}
	return { chart };
}

// ============================================================================
// TABLEAU D'EFFECTIFS (Q125-Q129)
// ============================================================================

/** Au-delà, le tableau passe à la verticale (Q127) */
const FREQUENCY_TABLE_MAX_COLUMNS = 12;
/** … ou au-delà de 60 caractères de libellés en tout */
const FREQUENCY_TABLE_MAX_CHARACTERS = 60;

function buildFrequencyTableScene(spec: StatChartSpec, locale: ContentLocale): FrequencyTableScene {
	const table = spec.frequencyTable;
	if (table === null) throw new Error('Tableau d’effectifs sans lignes');
	const text = STAT_TEXT[locale];
	const counts = spec.data.map((d) => d.value);
	const total = counts.reduce((a, b) => a + b, 0);
	const increasing = table.direction === 'croissantes';

	// Cumuls : croissants depuis la première valeur, décroissants depuis la dernière
	const running: number[] = [];
	counts.reduce((sum, c) => (running.push(sum + c), sum + c), 0);
	const cumulated = increasing ? running : counts.map((_, i) => total - (running[i - 1] ?? 0));

	const frequency = (part: number) => {
		const f = total === 0 ? 0 : part / total;
		// « Au centième » : toujours deux décimales (0,50), une colonne alignée (revue)
		return table.decimals
			? f.toFixed(2).replace('.', locale === 'en' ? '.' : ',')
			: `${formatRounded(f * 100, 1, locale)}${text.percent}`;
	};
	const totalCell = (row: (typeof table.rows)[number]): string => {
		if (row === 'effectifs') return formatTick(total, locale);
		if (row === 'fréquences') {
			return table.decimals ? (locale === 'en' ? '1.00' : '1,00') : `100${text.percent}`;
		}
		return '';
	};
	const rows = table.rows.map((row) => {
		const cells = counts.map((c, i) => {
			switch (row) {
				case 'effectifs':
					return formatTick(c, locale);
				case 'fréquences':
					return frequency(c);
				case 'effectifs cumulés':
					return formatTick(cumulated[i], locale);
				case 'fréquences cumulées':
					return frequency(cumulated[i]);
			}
		});
		const all = table.showTotals ? [...cells, totalCell(row)] : cells;
		const hidden = all.map((_, i) =>
			table.masked.some(
				(m) => m.row === row && (m.column === 'total' ? i === counts.length : m.column === i)
			)
		);
		return {
			header: text.frequencyTable.row(row, table.direction),
			cells: all.map((cell, i) => (hidden[i] ? '' : cell)),
			hidden
		};
	});

	const labels = spec.data.map((d) => shownLabel(d.label, locale));
	const columns = table.showTotals ? [...labels, text.frequencyTable.total] : labels;
	return {
		kind: 'effectifs',
		title: spec.title,
		accessibleTitle: text.frequencyTable.title,
		description: spec.description ?? text.frequencyTable.title,
		pixelSize: { width: 0, height: 0 },
		// Q131 : la ligne sous le tableau, comme les barres ou l'histogramme
		indicators:
			spec.indicators.length === 0
				? []
				: table.classes
					? classIndicators(spec, classSummaryOf(spec), locale)
					: barIndicators(spec, locale),
		hiddenLabel: CROSS_TABLE_SPOKEN[locale].hidden,
		caption: spec.title ?? text.frequencyTable.title,
		valueHeader: table.classes ? text.frequencyTable.classes : text.frequencyTable.value,
		columns,
		rows,
		// Vertical au-delà de 12 valeurs, ou si les libellés ne tiendraient pas en
		// largeur (ils ne se coupent pas : classes « [1000 ; 1200[ », revue)
		vertical:
			labels.length > FREQUENCY_TABLE_MAX_COLUMNS ||
			labels.reduce((sum, l) => sum + l.length, 0) > FREQUENCY_TABLE_MAX_CHARACTERS,
		emptyLabel: text.frequencyTable.notApplicable
	};
}

// ============================================================================
// SIMULATION
// ============================================================================

const SIMULATION_TEXT: Record<
	ContentLocale,
	{
		caption: (draws: string, plural: boolean, seed: number) => string;
		headers: SimulationScene['headers'];
	}
> = {
	fr: {
		caption: (draws, plural, seed) =>
			`Simulation de ${draws} tirage${plural ? 's' : ''} (graine ${seed})`,
		headers: { count: 'Effectif', frequency: 'Fréquence observée', probability: 'Probabilité' }
	},
	en: {
		caption: (draws, plural, seed) =>
			`Simulation of ${draws} draw${plural ? 's' : ''} (seed ${seed})`,
		// Q122 : *frequency* = effectif, *relative frequency* = fréquence
		headers: {
			count: 'Frequency',
			frequency: 'Observed relative frequency',
			probability: 'Probability'
		}
	}
};

/** 10000 → « 10 000 » (espace insécable, dès 5 chiffres : BIPM) ou « 10,000 » */
function groupedCount(value: number, locale: ContentLocale): string {
	return locale === 'en'
		? String(value).replace(/\B(?=(\d{3})+(?!\d))/g, ',')
		: groupNumberText(String(value), '\u00a0');
}

/** Un réel au millième, écrit selon la langue (moyennes, σ, marge) */
function thousandth(value: number, locale: ContentLocale): string {
	// Règle unique (`roundNumber`) : 287/80 = 3,5875 → 3,588 ; −3,5875 → −3,588
	return formatStatNumber(roundNumber(value, 3), locale);
}

/**
 * Histogramme de simulation : bornes des classes en graduations tant que leurs
 * étiquettes tiennent sous l'axe. Mesuré sur la fiche compilée : 32 caractères
 * (U([2 ; 5]) en 7 classes) se lisent, 50 (E(0,5) en 12 classes) se chevauchent.
 */
const BOUND_LABELS_MAX_CHARS = 34;

/** Étiquettes des bornes au plus, quand les classes dépassent celles du bloc (L3b) */
const MANY_BOUNDS_LABELS = 11;

/**
 * Un réel affiché (tirages d'une loi à densité) : au millième, sauf sous
 * 0,01 en valeur absolue — 3 chiffres significatifs, en écriture décimale.
 * E(1 000) ou E(0,001) donnaient « ≈ 0 », U([0 ; 1]) en 3 classes
 * « 0,333333333333 », une borne minuscule « 1e-7 » (revue).
 */
function shownReal(value: number, locale: ContentLocale): string {
	const size = Math.abs(value);
	if (size === 0 || size >= 0.01) return thousandth(value, locale);
	const places = Math.min(100, 2 - Math.floor(Math.log10(size)));
	// `toFixed` n'écrit jamais d'exposant sous 10^21 ; zéros de queue retirés
	const text = size.toFixed(places).replace(/0+$/, '');
	const decimal = locale === 'en' ? text : text.replace('.', ',');
	return value < 0 ? `−${decimal}` : decimal;
}

/** Ligne écrite sous la figure : la graine qui refait les mêmes tirages */
function seedLine(seed: number, locale: ContentLocale): string {
	return locale === 'en' ? `seed ${seed}` : `graine ${seed}`;
}

/**
 * Mode `moyenne` (lot 3 PR b) : la moyenne des tirages selon leur nombre et la
 * droite E(X) — le graphique de `.fréquence` dans l'atelier.
 */
function buildSimulatedMeanScene(
	spec: StatChartSpec,
	simulation: SimulationData,
	sampler: LawSampler,
	locale: ContentLocale
): MeanScene {
	const n = simulation.draws;
	const outcome = simulateLawRunningMean(sampler, n, createRandomSource(simulation.seed));
	if (!outcome.ok) throw new Error(`Simulation impossible : ${outcome.message}`);
	const { means, expectation } = outcome.value;
	const exact = formatFraction(expectation);
	const last = thousandth(means[n - 1], locale);
	const count = groupedCount(n, locale);
	const summary =
		locale === 'en'
			? `${n === 1 ? 'mean of the single draw' : `mean of the ${count} draws`}: ${last}; expectation E(${simulation.variable}) = ${exact}`
			: `${n === 1 ? 'moyenne du seul tirage' : `moyenne des ${count} tirages`} : ${last} ; espérance E(${simulation.variable}) = ${exact}`;
	return {
		...buildRunningMeanScene(means, expectation.toNumber(), exact, locale),
		title: spec.title,
		indicators: [summary, seedLine(simulation.seed, locale)]
	};
}

/**
 * Mode `échantillons` (lot 3 PR b) : l'histogramme des moyennes de N
 * échantillons de taille n, classes de μ ± 2σ/√n en couleur — le graphique de
 * `.échantillons` dans l'atelier.
 */
function buildSimulatedSamplesScene(
	spec: StatChartSpec,
	simulation: SimulationData,
	sampler: LawSampler,
	locale: ContentLocale
): HistogramScene {
	const N = simulation.samples;
	const outcome = simulateLawSamples(
		sampler,
		N,
		simulation.sampleSize,
		createRandomSource(simulation.seed)
	);
	if (!outcome.ok) throw new Error(`Simulation impossible : ${outcome.message}`);
	const { means, expectation, deviation, margin, within } = outcome.value;
	const exact = formatFraction(expectation);
	const sigma = thousandth(deviation, locale);
	const gap = thousandth(margin, locale);
	const total = groupedCount(N, locale);
	const k = groupedCount(within, locale);
	const interval = '[μ − 2σ/√n ; μ + 2σ/√n]';
	const lines =
		locale === 'en'
			? [
					`μ = ${exact}; σ ≈ ${sigma}; 2σ/√n ≈ ${gap}`,
					`${k} ${within === 1 ? 'sample' : 'samples'} out of ${total} ${within === 1 ? 'has' : 'have'} a mean in ${interval}`
				]
			: [
					`μ = ${exact} ; σ ≈ ${sigma} ; 2σ/√n ≈ ${gap}`,
					// 0 et 1 au singulier, en français
					`${k} ${within > 1 ? 'échantillons' : 'échantillon'} sur ${total} ${within > 1 ? 'ont' : 'a'} une moyenne dans ${interval}`
				];
	return {
		...buildSampleMeansScene(means, expectation.toNumber(), margin, locale),
		title: spec.title,
		indicators: [...lines, seedLine(simulation.seed, locale)]
	};
}

/** Une loi nommée (manche 14) : son tirage par inversion, et E, V, σ */
function namedSampler(named: SimulatedNamedLaw): LawSampler {
	const read = (text: string, fallback: Fraction) => Fraction.parse(text) ?? fallback;
	switch (named.family) {
		case 'geometric':
			return geometricSampler(read(named.p, Fraction.ONE));
		case 'uniform':
			return uniformSampler(named.a, named.b);
		case 'uniform-density':
			return uniformDensitySampler(read(named.a, Fraction.ZERO), read(named.b, Fraction.ONE));
		case 'exponential':
			return exponentialSampler(read(named.lambda, Fraction.ONE));
		case 'normal':
			return normalSampler(read(named.mu, Fraction.ZERO), read(named.variance, Fraction.ONE));
	}
}

/** Le tableau du mode `tirages` : une ligne par valeur (effectif, fréquence, probabilité) */
function simulationTable(
	spec: StatChartSpec,
	simulation: SimulationData,
	rows: { value: string; count: number; probability: string }[],
	locale: ContentLocale
): SimulationScene {
	const text = SIMULATION_TEXT[locale];
	const n = simulation.draws;
	const caption = text.caption(groupedCount(n, locale), n > 1, simulation.seed);
	// Toujours trois décimales : une colonne de fréquences se lit alignée.
	// Arrondi en millièmes ENTIERS : `toFixed` sur 3/80 = 0,0375 rendait 0,037
	// (le flottant est un peu sous le demi), revue de la PR
	const frequency = (count: number) => {
		const thousandths = Math.round((count * 1000) / n);
		const fraction = String(thousandths % 1000).padStart(3, '0');
		return `${Math.floor(thousandths / 1000)}${locale === 'en' ? '.' : ','}${fraction}`;
	};
	return {
		kind: 'simulation',
		title: spec.title,
		accessibleTitle: caption,
		description: caption,
		pixelSize: { width: 0, height: 0 },
		indicators: [],
		variable: simulation.variable,
		caption,
		headers: text.headers,
		rows: rows.map((row) => ({
			value: row.value,
			count: groupedCount(row.count, locale),
			frequency: frequency(row.count),
			probability: row.probability
		}))
	};
}

/**
 * G(p) et U(a ; b) en mode `tirages` (manche 14) : les effectifs des tirages
 * par inversion ; G s'arrête à `jusqu'à:` puis « 11 ou plus », de probabilité
 * EXACTE (1 − p)^10 arrondie au millième.
 */
function namedDiscreteTable(
	spec: StatChartSpec,
	simulation: SimulationData,
	named: Extract<SimulatedNamedLaw, { family: 'geometric' | 'uniform' }>,
	sampler: LawSampler,
	locale: ContentLocale
): SimulationScene {
	const outcome = simulateDraws(sampler, simulation.draws, createRandomSource(simulation.seed));
	if (!outcome.ok) throw new Error(`Simulation impossible : ${outcome.message}`);
	const draws = outcome.value;
	const probability = ({ num, den }: { num: bigint; den: bigint }) =>
		roundedText(num, den, 3, locale).text;
	if (named.family === 'uniform') {
		const { a, b } = named;
		const counts = new Array<number>(b - a + 1).fill(0);
		for (const x of draws) counts[x - a]++;
		return simulationTable(
			spec,
			simulation,
			counts.map((count, i) => ({
				value: asWritten(String(a + i), locale),
				count,
				probability: probability(uniformProbability(a, b, a + i, a + i))
			})),
			locale
		);
	}
	const p = Fraction.parse(named.p) ?? Fraction.ONE;
	const counts = new Array<number>(named.upTo + 1).fill(0);
	for (const x of draws) counts[Math.min(x, named.upTo + 1) - 1]++;
	return simulationTable(
		spec,
		simulation,
		counts.map((count, i) => {
			const k = i + 1;
			const last = k > named.upTo;
			return {
				value: last ? STAT_TEXT[locale].simulation.orMore(String(k)) : String(k),
				count,
				probability: probability(geometricProbability(p, k, last ? null : k))
			};
		}),
		locale
	);
}

/**
 * U([a ; b]), E(λ) (manche 14) et N(μ ; σ²) (2026-10-11) en mode `tirages` : l'histogramme des tirages
 * EN DENSITÉ (fréquence / amplitude, aire totale 1), en classes égales — U : de
 * a à b ; E : de 0 à la borne de l'axe de la courbe, la dernière classe prenant
 * tout ce qui dépasse — et la courbe de densité du bloc ```loi par-dessus.
 */
function buildDensityDrawsScene(
	spec: StatChartSpec,
	simulation: SimulationData,
	named: Extract<SimulatedNamedLaw, { family: 'uniform-density' | 'exponential' | 'normal' }>,
	sampler: LawSampler,
	locale: ContentLocale
): HistogramScene {
	const n = simulation.draws;
	const outcome = simulateDraws(sampler, n, createRandomSource(simulation.seed));
	if (!outcome.ok) throw new Error(`Simulation impossible : ${outcome.message}`);
	const draws = outcome.value;
	const uniform = named.family === 'uniform-density';
	// La courbe du bloc ```loi : mêmes points, même cadre, même couleur
	const curve = densityChart(
		spec,
		{
			law:
				named.family === 'uniform-density'
					? { family: 'uniform', a: named.a, b: named.b }
					: named.family === 'normal'
						? { family: 'normal', mu: named.mu, variance: named.variance }
						: { family: 'exponential', lambda: named.lambda },
			places: 3,
			queries: [],
			chart: true,
			area: null,
			cdf: false
		},
		simulation.variable,
		locale
	);
	// U : de a à b ; E : de 0 au bord de la courbe ; N : μ ± 3σ (il reste ≈ 0,13 %
	// de chaque côté), les deux classes du bord prenant ce qui dépasse
	let low = 0;
	let high = curve.xMax;
	if (named.family === 'uniform-density') {
		low = Fraction.parse(named.a)?.toNumber() ?? 0;
		high = Fraction.parse(named.b)?.toNumber() ?? 1;
	} else if (named.family === 'normal') {
		const mu = Fraction.parse(named.mu)?.toNumber() ?? 0;
		const sigma = Math.sqrt(Fraction.parse(named.variance)?.toNumber() ?? 1);
		low = Number((mu - 3 * sigma).toPrecision(12));
		high = Number((mu + 3 * sigma).toPrecision(12));
	}
	const normal = named.family === 'normal';
	const classes = named.classes;
	const width = (high - low) / classes;
	const counts = new Array<number>(classes).fill(0);
	for (const x of draws) {
		counts[Math.min(classes - 1, Math.max(0, Math.floor((x - low) / width)))]++;
	}
	const bound = (i: number) => (i === classes ? high : Number((low + i * width).toPrecision(12)));
	const rects: SceneRect[] = counts.map((count, i) => {
		const [lower, upper] = [bound(i), bound(i + 1)];
		const last = i === classes - 1;
		const closing = !last
			? `${shownReal(upper, locale)}[`
			: uniform
				? `${shownReal(upper, locale)}]`
				: '+∞[';
		// N : la première classe s'ouvre sur −∞
		const opening = normal && i === 0 ? ']−∞' : `[${shownReal(lower, locale)}`;
		return {
			label: `${opening} ; ${closing}`,
			lower,
			upper,
			// Hauteur = fréquence / amplitude : l'aire du rectangle est la fréquence
			height: count / n / (upper - lower),
			valueLabel: groupedCount(count, locale)
		};
	});

	// Les bornes des classes en graduations, que l'élève doit pouvoir lire
	// (U([2 ; 5]) en 7 classes : 2 ; 2,429 ; … et non 2 ; 2,5 ; …) ; si leurs
	// étiquettes se chevauchaient, les graduations de la courbe
	const boundTicks = Array.from({ length: classes + 1 }, (_, i) => ({
		value: bound(i),
		label: shownReal(bound(i), locale)
	}));
	const labelChars = boundTicks.reduce((sum, t) => sum + t.label.length, 0);
	const xTicks = labelChars <= BOUND_LABELS_MAX_CHARS ? boundTicks : curve.xTicks;

	const { yMax, ticks } = valueAxis(
		Math.max(...curve.points.map((p) => p.y), ...rects.map((r) => r.height)),
		curve.pixelSize.height,
		'pourcentages',
		locale
	);
	const text = STAT_TEXT[locale];
	const mean = draws.reduce((sum, x) => sum + x, 0) / n;
	const beyond = draws.filter((x) => x > high).length;
	const below = draws.filter((x) => x < low).length;
	const overflow = uniform
		? []
		: normal
			? [
					// `shownReal`, comme les étiquettes des classes : μ ± 3σ peut être
					// irrationnel (σ² = 2), `formatTick` en écrirait 12 chiffres
					text.simulation.overflowBoth(
						shownReal(low, locale),
						String(below),
						shownReal(high, locale),
						String(beyond)
					)
				]
			: [text.simulation.overflow(formatTick(high, locale), String(beyond))];
	return {
		kind: 'histogramme',
		title: spec.title,
		accessibleTitle: text.simulation.histogram,
		description: text.simulation.histogramDescription(
			groupedCount(n, locale),
			rects.map((r) => `${r.label} ${shownReal(r.height, locale)}`).join(', ')
		),
		pixelSize: curve.pixelSize,
		indicators: [
			text.simulation.summary(
				groupedCount(n, locale),
				n > 1,
				shownReal(mean, locale),
				simulation.variable,
				fractionText(sampler.law.expectation, locale)
			),
			...overflow,
			seedLine(simulation.seed, locale)
		],
		xMin: curve.xMin,
		xMax: curve.xMax,
		rects,
		mode: 'axe',
		yMax,
		ticks,
		xTicks,
		carreau: null,
		grid: { xs: [], ys: ticks.map((t) => t.value) },
		axisTitles: { x: null, y: text.law.density },
		color: spec.color,
		showValues: false,
		densityCurve: { points: curve.points, color: curve.color }
	};
}

function buildSimulationScene(spec: StatChartSpec, locale: ContentLocale): StatChartScene {
	const simulation = spec.simulation;
	if (simulation === null) throw new Error('Simulation sans données');
	const named = simulation.named;
	// Loi binomiale (PR b) : les probabilités exactes, sans passer par du texte
	// (leurs dénominateurs dépassent les 15 chiffres de `Fraction.parse`)
	const binomial =
		simulation.binomial === null
			? null
			: binomialDistribution(
					simulation.binomial.n,
					Fraction.parse(simulation.binomial.p) ?? Fraction.ZERO
				);
	const law = {
		values: simulation.values.map((v) => Fraction.parse(v) ?? Fraction.ZERO),
		probabilities:
			binomial === null
				? simulation.probabilities.map((p) => Fraction.parse(p) ?? Fraction.ZERO)
				: binomial.numerators.map((num) => new Fraction(num, binomial.denominator))
	};
	if (simulation.mode !== 'tirages') {
		// Lois nommées (manche 14) : tirées par inversion ; les autres, par leurs probabilités
		let sampler: LawSampler;
		if (named !== null) sampler = namedSampler(named);
		else {
			const discrete = discreteSampler(law.values, law.probabilities);
			if (!discrete.ok) throw new Error(`Simulation impossible : ${discrete.message}`);
			sampler = discrete.value;
		}
		return simulation.mode === 'moyenne'
			? buildSimulatedMeanScene(spec, simulation, sampler, locale)
			: buildSimulatedSamplesScene(spec, simulation, sampler, locale);
	}
	if (named !== null) {
		const sampler = namedSampler(named);
		return named.family === 'geometric' || named.family === 'uniform'
			? namedDiscreteTable(spec, simulation, named, sampler, locale)
			: buildDensityDrawsScene(spec, simulation, named, sampler, locale);
	}
	const outcome = simulateCounts(
		law.values,
		law.probabilities,
		simulation.draws,
		createRandomSource(simulation.seed)
	);
	if (!outcome.ok) throw new Error(`Simulation impossible : ${outcome.message}`);
	return simulationTable(
		spec,
		simulation,
		simulation.values.map((value, i) => ({
			value: asWritten(value, locale),
			count: outcome.value.counts[i],
			probability:
				binomial === null
					? asWritten(simulation.probabilities[i], locale)
					: roundedText(binomial.numerators[i], binomial.denominator, 3, locale).text
		})),
		locale
	);
}

// ============================================================================
// NUAGE DE POINTS (manche 15)
// ============================================================================

/** Pas candidats des graduations d'un nuage : 1, 2, 5 × 10^k */
const SCATTER_STEP_MULTIPLIERS = [1, 2, 5];

/** Écart minimal entre deux graduations, en px : abscisses, ordonnées */
const SCATTER_MIN_SPACING = { x: TICK_TARGET_PX, y: 30 };

/**
 * Largeur d'un caractère d'étiquette, en px : le plus large des deux rendus
 * (écran 11 px ; PDF 6,5 pt sur 6,5 cm pour 400 px ≈ 7 px)
 */
export const SCATTER_LABEL_CHAR_PX = 7;

/** Air entre deux étiquettes voisines, en px */
const SCATTER_LABEL_GAP_PX = 8;

/** Au-delà, un pas est écarté sans générer ses graduations */
const SCATTER_MAX_TICKS = 200;

/** Hauteur d'une étiquette des ordonnées, en px */
const SCATTER_LABEL_HEIGHT_PX = 14;

/** Une graduation d'un nuage : arrondie au pas, milliers groupés à partir de 10 000 */
export function scatterTick(value: number, locale: ContentLocale): SceneTick {
	return { value, label: groupThousands(formatTick(value, locale), locale) };
}

/**
 * Bornes et graduations d'un axe adapté aux données (Q171) : un peu de marge,
 * des bornes rondes au pas des graduations ; pas sous 0 pour des données
 * positives ; 0 compris avec `origine: oui`.
 *
 * Le pas (1, 2, 5 × 10^k) est le plus petit qui laisse la place aux
 * étiquettes : leur largeur sur l'axe des x (« 2014,5 » ne tenait pas tous
 * les 0,5 sur 400 px), leur hauteur sur l'axe des y.
 */
export function scatterAxis(
	values: readonly number[],
	pixels: number,
	withZero: boolean,
	axis: 'x' | 'y',
	locale: ContentLocale
): { min: number; max: number; ticks: SceneTick[] } {
	let low = Math.min(...values, ...(withZero ? [0] : []));
	let high = Math.max(...values, ...(withZero ? [0] : []));
	// Ordonnées toutes égales : un cadre autour de la valeur
	if (high - low < 1e-12) {
		const half = Math.abs(low) / 2 || 1;
		[low, high] = [low - half, high + half];
	}
	const margin = (high - low) * 0.05;
	const layout = (step: number) => {
		let min = Math.floor((low - margin) / step + 1e-9) * step;
		let max = Math.ceil((high + margin) / step - 1e-9) * step;
		if (low >= 0 && min < 0) min = 0;
		if (high <= 0 && max > 0) max = 0;
		// ⚠️ Un compteur de graduations, pas `k++` sur min / step : à 10^15, k
		// dépasse 2^53, `k++` ne bouge plus et la boucle ne finissait pas (revue)
		const count = Math.round((max - min) / step);
		const ticks =
			count > SCATTER_MAX_TICKS
				? []
				: Array.from({ length: count + 1 }, (_, n) =>
						scatterTick(Number((min + n * step).toPrecision(15)), locale)
					);
		return { min: Number(min.toPrecision(15)), max: Number(max.toPrecision(15)), ticks, count };
	};
	const fits = (step: number, laid: ReturnType<typeof layout>) => {
		// Trop de graduations : écarté avant d'écrire la moindre étiquette
		if (laid.count > SCATTER_MAX_TICKS || laid.ticks.length < 2) return false;
		const spacing = (step * pixels) / (laid.max - laid.min);
		const label =
			axis === 'x'
				? Math.max(...laid.ticks.map((t) => t.label.length)) * SCATTER_LABEL_CHAR_PX +
					SCATTER_LABEL_GAP_PX
				: SCATTER_LABEL_HEIGHT_PX;
		return spacing >= Math.max(SCATTER_MIN_SPACING[axis], label);
	};
	// Du plus fin au plus large : le premier pas qui laisse la place
	let power = 10 ** Math.floor(Math.log10((high - low) / 50));
	for (let tries = 0; tries < 30; tries++, power *= 10) {
		for (const multiplier of SCATTER_STEP_MULTIPLIERS) {
			const step = Number((multiplier * power).toPrecision(12));
			const laid = layout(step);
			if (fits(step, laid)) return laid;
		}
	}
	return layout(high - low + 2 * margin);
}

function buildScatterScene(spec: StatChartSpec, locale: ContentLocale): ScatterScene {
	const scatter = spec.scatter!;
	if (scatter.change !== null) return buildChangedScatterScene(spec, scatter.change, locale);
	const width = COURBE_PIXEL_WIDTH[spec.size];
	const height = width * STAT_CHART_ASPECT_RATIO;
	const text = STAT_TEXT[locale].scatter;
	const { places } = scatter;
	// Le parseur a vérifié chaque valeur
	const xs = scatter.xs.map((t) => readExactValue(t)!);
	const ys = scatter.ys.map((t) => readExactValue(t)!);
	const points = xs.map((x, i) => ({ x: toSafeNumber(x), y: toSafeNumber(ys[i]) }));
	// Le parseur a refusé des abscisses toutes égales
	const fit = bivariateFit(xs, ys)!;
	const round = (value: Fraction) => scatterNumber(value, places, locale);

	const meanText = text.meanPoint(round(fit.meanX).text, round(fit.meanY).text);
	const equation = scatterEquation(fit, places, locale);
	const showMean = scatter.indicators.includes('point-moyen');
	const lines: string[] = [];
	// L'équation va avec la droite : écrite d'office, une seule fois (Q168)
	if (scatter.fit && !scatter.indicators.includes('equation')) lines.push(text.fitLine(equation));
	for (const indicator of scatter.indicators) {
		switch (indicator) {
			case 'point-moyen':
				lines.push(text.meanLine(meanText));
				break;
			case 'equation':
				lines.push(text.fitLine(equation));
				break;
			case 'r':
				lines.push(text.correlation(exactCorrelationText(fit.correlation!, places, locale)));
				break;
		}
	}

	// Prévisions (Q169) : la valeur, interpolation ou extrapolation (étendue des x observés)
	const forecast = exactPredictionLines(fit, scatter.predictions, places, locale);
	lines.push(...forecast.lines);
	const predicted: ScenePoint[] = forecast.points;

	// Axes : les données, les prévisions, puis la droite aux bords du cadre
	const xAxis = scatterAxis(
		[...points, ...predicted].map((p) => p.x),
		width,
		scatter.origin,
		'x',
		locale
	);
	const ends = scatter.fit
		? [xAxis.min, xAxis.max].map((x) => ({
				x,
				y: toSafeNumber(fit.slope) * x + toSafeNumber(fit.intercept)
			}))
		: [];
	const yAxis = scatterAxis(
		[...points, ...predicted, ...ends].map((p) => p.y),
		height,
		scatter.origin,
		'y',
		locale
	);

	const spoken = [
		text.points(points.length),
		...(showMean ? [text.meanSpoken(meanText)] : []),
		...(scatter.fit ? [text.fitSpoken(equation)] : [])
	];
	return {
		kind: 'nuage',
		title: spec.title,
		accessibleTitle: text.title,
		description: spec.description ?? `${spoken.join(locale === 'en' ? '; ' : ' ; ')}.`,
		pixelSize: { width, height },
		xMin: xAxis.min,
		xMax: xAxis.max,
		yMin: yAxis.min,
		yMax: yAxis.max,
		points,
		xTicks: xAxis.ticks,
		ticks: yAxis.ticks,
		axisTitles: { x: scatter.names.x ?? 'x', y: scatter.names.y ?? 'y' },
		color: spec.color,
		line: scatter.fit ? [ends[0], ends[1]] : null,
		mean: showMean ? { x: toSafeNumber(fit.meanX), y: toSafeNumber(fit.meanY) } : null,
		predictions: predicted,
		curve: null,
		indicators: lines
	};
}

/** Échantillons de la courbe d'une relation retrouvée, sur la largeur du cadre */
const CURVE_SAMPLES = 60;

/** Tours de dichotomie pour situer le bord d'un morceau de courbe */
const CURVE_BISECTIONS = 40;

/**
 * La courbe y = f(x) sur [xMin ; xMax], en morceaux : coupée là où f n'est pas
 * définie, de part et d'autre d'un pôle, et au bord du cadre. Chaque morceau
 * va jusqu'au bord, situé par dichotomie : au pôle aussi, sans trou d'un
 * échantillon (revue).
 */
function sampleCurve(
	f: (x: number) => number | null,
	pole: number | null,
	frame: { xMin: number; xMax: number; yMin: number; yMax: number }
): ScenePoint[][] {
	const inside = (y: number | null): y is number =>
		y !== null && y >= frame.yMin && y <= frame.yMax;
	/**
	 * Le dernier point dans le cadre entre `xIn` (dedans) et `xOut` (dehors, non
	 * défini, ou le pôle) ; y ramené sur le bord s'il le dépasse à peine
	 */
	const border = (xIn: number, xOut: number): ScenePoint => {
		let [good, bad] = [xIn, xOut];
		for (let k = 0; k < CURVE_BISECTIONS; k++) {
			const middle = (good + bad) / 2;
			if (inside(f(middle))) good = middle;
			else bad = middle;
		}
		const y = f(good)!;
		return { x: good, y: Math.min(frame.yMax, Math.max(frame.yMin, y)) };
	};
	const segments: ScenePoint[][] = [];
	let current: ScenePoint[] = [];
	/** Abscisse précédente hors du cadre (ou pôle), dont part le prochain morceau */
	let outsideX: number | null = null;
	const close = (xOut: number) => {
		if (current.length > 0) current.push(border(current[current.length - 1].x, xOut));
		if (current.length >= 2) segments.push(current);
		current = [];
		outsideX = xOut;
	};
	let previousX: number | null = null;
	for (let i = 0; i <= CURVE_SAMPLES; i++) {
		const x = frame.xMin + ((frame.xMax - frame.xMin) * i) / CURVE_SAMPLES;
		if (previousX !== null && pole !== null && previousX < pole && pole <= x) close(pole);
		const y = f(x);
		if (inside(y)) {
			if (current.length === 0 && outsideX !== null) current.push(border(x, outsideX));
			current.push({ x, y });
		} else {
			close(x);
		}
		previousX = x;
	}
	if (current.length >= 2) segments.push(current);
	return segments;
}

/**
 * Nuage avec changement de variable (PR b, Q170) : ajustement affine de
 * (x ; z) ou (t ; y) en décimal, relation retrouvée entre x et y (courbe), ou,
 * avec `nuage: z`, le nuage transformé et sa droite. Prévisions avec les
 * coefficients exacts (décision de David), arrondies une fois.
 */
function buildChangedScatterScene(
	spec: StatChartSpec,
	change: VariableChange,
	locale: ContentLocale
): ScatterScene {
	const scatter = spec.scatter!;
	const width = COURBE_PIXEL_WIDTH[spec.size];
	const height = width * STAT_CHART_ASPECT_RATIO;
	const text = STAT_TEXT[locale].scatter;
	const { places } = scatter;
	const round = (value: number) => scatterDecimal(value, places, locale);
	// Le parseur a vérifié chaque valeur et le domaine du changement de variable
	const xs = scatter.xs.map((t) => toSafeNumber(readExactValue(t)!));
	const ys = scatter.ys.map((t) => toSafeNumber(readExactValue(t)!));
	const transform = (v: number) => transformValue(change.fn, v)!;
	const us = change.on === 'x' ? xs.map(transform) : xs;
	const vs = change.on === 'y' ? ys.map(transform) : ys;
	const squared = squaredSign(change.on === 'x' ? xs : ys);
	const sign = 'sign' in squared ? squared.sign : 1;
	// Interpolation : étendue des x D'ORIGINE
	const fit = { ...decimalFit(us, vs)!, minX: Math.min(...xs), maxX: Math.max(...xs) };
	/** La courbe : rien là où la relation n'est pas définie ou déborde */
	const f = (x: number) => {
		const y = relationY(change, fit, x, sign);
		return y === 'overflow' ? null : y;
	};

	// Droite du nuage transformé, puis relation entre x et y, coefficients arrondis
	const { lineEquation, relationText } = changedEquations(change, fit, sign, places, locale);

	const meanText = text.meanPoint(round(fit.meanX).text, round(fit.meanY).text);
	const pairSeparator = locale === 'en' ? ', ' : ' ; ';
	const lines: string[] = [];
	if (!scatter.indicators.includes('equation')) {
		lines.push(text.fitLine(lineEquation), text.relationLine(relationText));
	}
	for (const indicator of scatter.indicators) {
		switch (indicator) {
			case 'point-moyen':
				// Vue d'origine : G n'est pas sur ce nuage, dire duquel il est le point moyen
				lines.push(
					scatter.transformedCloud
						? text.meanLine(meanText)
						: text.meanLineOf(
								change.on === 'y' ? `x${pairSeparator}z` : `t${pairSeparator}y`,
								meanText
							)
				);
				break;
			case 'equation':
				lines.push(text.fitLine(lineEquation), text.relationLine(relationText));
				break;
			case 'r':
				lines.push(text.correlation(decimalCorrelationText(fit.correlation!, places, locale)));
				break;
		}
	}

	// Prévisions sur la relation retrouvée (x, y d'origine)
	const forecast = changedPredictionLines(change, fit, sign, scatter.predictions, places, locale);
	lines.push(...forecast.lines);
	const predicted: ScenePoint[] = forecast.points;

	// Le repère : d'origine (courbe), ou transformé (`nuage: z`, droite)
	const transformed = scatter.transformedCloud;
	const toView = (p: ScenePoint): ScenePoint | null => {
		if (!transformed) return p;
		const x = change.on === 'x' ? transformValue(change.fn, p.x) : p.x;
		const y = change.on === 'y' ? transformValue(change.fn, p.y) : p.y;
		return x === null || y === null ? null : { x, y };
	};
	const points = transformed
		? us.map((u, i) => ({ x: u, y: vs[i] }))
		: xs.map((x, i) => ({ x, y: ys[i] }));
	const shownPredictions = predicted.map(toView).filter((p): p is ScenePoint => p !== null);
	const xAxis = scatterAxis(
		[...points, ...shownPredictions].map((p) => p.x),
		width,
		scatter.origin,
		'x',
		locale
	);
	const ends = transformed
		? [xAxis.min, xAxis.max].map((x) => ({ x, y: fit.slope * x + fit.intercept }))
		: [];
	// La courbe n'élargit pas le cadre : une branche infinie écraserait le nuage
	const yAxis = scatterAxis(
		[...points, ...shownPredictions, ...ends].map((p) => p.y),
		height,
		scatter.origin,
		'y',
		locale
	);
	const frame = { xMin: xAxis.min, xMax: xAxis.max, yMin: yAxis.min, yMax: yAxis.max };

	const spokenRelation = exponentParts(relationText, locale).spoken;
	const spoken = [
		text.points(points.length),
		text.changeSpoken(changeText(change)),
		text.fitSpoken(lineEquation),
		text.relationSpoken(spokenRelation)
	];
	const withExponents = lines.some((line) => line.includes('^('));
	return {
		kind: 'nuage',
		title: spec.title,
		accessibleTitle: text.title,
		description: spec.description ?? `${spoken.join(locale === 'en' ? '; ' : ' ; ')}.`,
		pixelSize: { width, height },
		...frame,
		points,
		xTicks: xAxis.ticks,
		ticks: yAxis.ticks,
		axisTitles: {
			x: transformed && change.on === 'x' ? changeText(change) : (scatter.names.x ?? 'x'),
			y: transformed && change.on === 'y' ? changeText(change) : (scatter.names.y ?? 'y')
		},
		color: spec.color,
		line: transformed ? [ends[0], ends[1]] : null,
		mean:
			transformed && scatter.indicators.includes('point-moyen')
				? { x: fit.meanX, y: fit.meanY }
				: null,
		predictions: shownPredictions,
		curve: transformed ? null : sampleCurve(f, relationPole(change, fit), frame),
		indicators: lines,
		...(withExponents ? { indicatorParts: lines.map((line) => exponentParts(line, locale)) } : {})
	};
}

// ============================================================================
// SCÈNE
// ============================================================================

/**
 * `série:` (Q106) : « Série : 12 ; −3 ; 12,5 », les nombres écrits selon la
 * langue (vrai signe moins, séparateur décimal), les mots tels quels.
 */
function seriesText(spec: StatChartSpec, locale: ContentLocale): string | null {
	if (spec.series === null) return null;
	// Une ligne par série (deux séries, Q118) ; espace insécable avant « ; » (et
	// « : ») : une ligne ne commence jamais par « ; »
	return spec.series.lines
		.map((line) => {
			const values = line.values.map((v) =>
				v.numeric ? asWritten(v.text.replaceAll('−', '-'), locale) : v.text
			);
			const name = line.name ?? (locale === 'en' ? 'Data' : 'Série');
			return `${name}${locale === 'en' ? ': ' : '\u00a0: '}${values.join('\u00a0; ')}`;
		})
		.join('\n');
}

export function buildStatChartScene(
	spec: StatChartSpec,
	options: StatChartSceneOptions = {}
): StatChartScene {
	const locale = options.locale ?? 'fr';
	const scene = buildKindScene(spec, locale, options);
	// `série: seule` : l'énoncé — la série, ni figure ni indicateurs
	const seriesOnly = spec.series?.mode === 'seule';
	return {
		...scene,
		series: seriesText(spec, locale),
		seriesOnly,
		indicators: seriesOnly ? [] : scene.indicators
	};
}

function buildKindScene(
	spec: StatChartSpec,
	locale: ContentLocale,
	options: StatChartSceneOptions
): StatChartScene {
	switch (spec.kind) {
		case 'barres':
			return buildBarScene(spec, locale, options);
		case 'circulaire':
			return buildPieScene(spec, locale);
		case 'histogramme':
			return spec.twoSeries === null
				? buildHistogramScene(spec, locale)
				: buildTwoHistograms(spec, locale);
		case 'frequences-cumulees':
			return spec.twoSeries === null
				? buildCumulativeScene(spec, locale)
				: buildTwoPolygons(spec, locale);
		case 'tableau-croise':
			return buildCrossTableScene(spec, locale);
		case 'loi':
			return buildLawScene(spec, locale);
		case 'simulation':
			return buildSimulationScene(spec, locale);
		case 'effectifs':
			return buildFrequencyTableScene(spec, locale);
		case 'nuage':
			return buildScatterScene(spec, locale);
		case 'boite-a-moustaches':
			return buildBoxPlotScene(spec, locale, options.plotWidth);
	}
}
