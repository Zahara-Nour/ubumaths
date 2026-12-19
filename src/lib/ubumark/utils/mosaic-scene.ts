/**
 * Le diagramme en mosaïque d'un tableau croisé (chantier lois-post-bac, PR L2f ;
 * phase 0 du lot 2 § 5, Q-L2-7) : sous `.croiser L M` (bouton « Mosaïque ») et
 * sous un test du khi-deux d'indépendance, dans l'Atelier seulement.
 *
 * Un carré découpé en colonnes de largeur proportionnelle à l'effectif de
 * chaque modalité de M, chaque colonne découpée en hauteur selon les
 * fréquences conditionnelles de L. C'est un diagramme en barres empilées à
 * 100 % aux barres de largeurs inégales : la scène est une `BarScene` à
 * couches (outil 114), dessinée par `StatChart` sans rien de neuf.
 */
import { COURBE_PIXEL_WIDTH } from './courbe-scene';
import {
	LAYER_COLORS,
	LAYER_MOTIFS,
	STAT_CHART_ASPECT_RATIO,
	STAT_CHART_CHAR_PX,
	type BarScene,
	type SceneBar,
	type SceneLayer
} from './stat-chart-scene';

// =============================================================================
// Types
// =============================================================================

/** Le tableau croisé d'effectifs de L (lignes) et M (colonnes) */
export interface MosaicInput {
	readonly rowsName: string;
	readonly columnsName: string;
	readonly rowLabels: readonly string[];
	readonly columnLabels: readonly string[];
	/** `cells[i][j]` : effectif de la modalité i de L et j de M */
	readonly cells: readonly (readonly number[])[];
}

export interface MosaicScene {
	/** Le dessin : barres empilées à 100 %, largeurs proportionnelles aux effectifs */
	chart: BarScene;
	/** Comment la lire : « Si L et M étaient indépendantes, … » */
	reading: string;
	/** Les modalités de M sans individu, nommées sous le dessin ; null sinon */
	absent: string | null;
}

// =============================================================================
// Constantes
// =============================================================================

/** Écart entre deux colonnes, en largeur de colonne moyenne */
const GAP = 0.06;
/** Marge à chaque bout de l'axe, en largeur de colonne moyenne */
const MARGIN = 0.04;
/** Hauteur d'écran sous laquelle un morceau n'écrit pas sa fréquence (texte de 12 px) */
const VALUE_MIN_PX = 12;
/**
 * Largeur du cadre sur laquelle se décident les fréquences écrites et les noms
 * inclinés : celle d'un téléphone. La scène n'a pas de spec à recalculer
 * (`fitBarScene` la réduit sans la refaire) : ce qui tient ici tient partout.
 */
const DECISION_WIDTH = 300;
/** Au-delà, les noms des colonnes sont inclinés (comme les barres) */
const FLAT_LABELS_MAX = 6;
const TICKS = [0, 25, 50, 75, 100];

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Teinte et motif de la couche k : les quatre premières comme les barres
 * empilées ; ensuite (cinq teintes, quatre motifs) les vingt paires
 * (k mod 5, k mod 4) sont toutes différentes, assez pour la borne de
 * `.croiser` (20 modalités).
 */
function mosaicLayers(names: readonly string[]): SceneLayer[] {
	return names.map((name, k) => ({
		name,
		color: LAYER_COLORS[k % LAYER_COLORS.length],
		motif: LAYER_MOTIFS[k % LAYER_MOTIFS.length]
	}));
}

function individuals(count: number): string {
	return `${count} individu${count > 1 ? 's' : ''}`;
}

/** La mosaïque du tableau ; null s'il ne compte aucun individu (rien à dessiner) */
export function buildMosaicScene(input: MosaicInput): MosaicScene | null {
	const width = COURBE_PIXEL_WIDTH.moyenne;
	const height = width * STAT_CHART_ASPECT_RATIO;
	const totals = input.columnLabels.map((_, j) =>
		input.cells.reduce((sum, row) => sum + row[j], 0)
	);
	const kept = input.columnLabels.map((_, j) => j).filter((j) => totals[j] > 0);
	const absentLabels = input.columnLabels.filter((_, j) => totals[j] === 0);
	const grand = kept.reduce((sum, j) => sum + totals[j], 0);
	const count = kept.length;
	if (count === 0) return null;

	// L'axe va de 0 à `count` (une unité par colonne, comme les barres) : les
	// marges et les écarts retirés, le reste partagé selon les effectifs
	const available = count * (1 - 2 * MARGIN) - GAP * (count - 1);
	const bars: SceneBar[] = [];
	const labels: { text: string; center: number }[] = [];
	const listed: string[] = [];
	let left = count * MARGIN;
	let narrowest = Infinity;
	for (const j of kept) {
		const columnWidth = available * (totals[j] / grand);
		const right = left + columnWidth;
		const label = `${input.columnLabels[j]} (${totals[j]})`;
		const columnPx = (columnWidth / count) * DECISION_WIDTH;
		narrowest = Math.min(narrowest, columnPx / label.length);
		let base = 0;
		const parts: string[] = [];
		input.rowLabels.forEach((rowLabel, i) => {
			const value = (100 * input.cells[i][j]) / totals[j];
			const text = `${Math.round(value)} %`;
			parts.push(`${rowLabel} ${text}`);
			if (value === 0) return;
			// Morceau trop bas ou trop étroit pour sa fréquence : elle déborderait
			const fits =
				(value / 100) * DECISION_WIDTH * STAT_CHART_ASPECT_RATIO >= VALUE_MIN_PX &&
				columnPx >= text.length * STAT_CHART_CHAR_PX + 4;
			bars.push({
				label,
				layer: i,
				...(base > 0 && { base }),
				value,
				valueLabel: fits ? text : '',
				left,
				right
			});
			base += value;
		});
		labels.push({ text: label, center: (left + right) / 2 });
		listed.push(`${input.columnLabels[j]}, ${individuals(totals[j])} — ${parts.join(', ')}`);
		left = right + GAP;
	}

	const longest = Math.max(0, ...labels.map((label) => label.text.length));
	const chart: BarScene = {
		kind: 'barres',
		title: null,
		accessibleTitle: 'Diagramme en mosaïque',
		description: `Diagramme en mosaïque de ${input.rowsName} selon ${input.columnsName} : ${listed.join(' ; ')}.`,
		pixelSize: { width, height },
		bars,
		yMax: 100,
		ticks: TICKS.map((value) => ({ value, label: `${value} %` })),
		axisTitles: { x: input.columnsName, y: `Fréquences de ${input.rowsName} (%)` },
		color: 'bleu',
		showValues: true,
		rotateLabels: count > FLAT_LABELS_MAX || narrowest < STAT_CHART_CHAR_PX,
		longestLabel: longest,
		labels,
		legend: null,
		secondColor: null,
		indicatorTable: null,
		indicators: [],
		layers: mosaicLayers(input.rowLabels)
	};
	return {
		chart,
		reading: `Si ${input.rowsName} et ${input.columnsName} étaient indépendantes, les découpes seraient à la même hauteur dans toutes les colonnes.`,
		absent:
			absentLabels.length === 0
				? null
				: `Sans individu, absente${absentLabels.length > 1 ? 's' : ''} du dessin : ${absentLabels.join(', ')}.`
	};
}
