/**
 * Bloc ```schema-barres — la scène
 * ================================
 *
 * Calcul pur du schéma (rectangles, accolades, textes), partagé par l'écran
 * (`SchemaBarres.svelte`) et le PDF (`schema-barres-typst.ts`) : les deux ne
 * peuvent pas diverger.
 *
 * Repère : origine au coin haut gauche, y vers le BAS (comme en SVG). Une unité
 * vaut `SCHEMA_BARRES_CM_PER_UNIT` cm au PDF ; à l'écran, le dessin est réduit à
 * la largeur de la colonne.
 *
 * - Échelle commune : la plus longue barre (parties manquantes comprises) occupe
 *   toute la largeur de dessin `SCHEMA_BARRES_DRAW_WIDTH` ; une unité de longueur
 *   a la même largeur sur toutes les barres.
 * - Les barres sont alignées à gauche, l'une sous l'autre ; les noms forment une
 *   colonne alignée à droite, à leur gauche.
 * - Accolade horizontale : sous sa barre, du début à la fin du dernier segment
 *   PLEIN. Accolade verticale (`total`) : à droite, de la première à la dernière
 *   barre (hors accolades horizontales).
 * - La largeur d'un texte est ESTIMÉE, caractère par caractère, par famille
 *   (étroits, courants, capitales et chiffres, larges) : l'écran et le PDF n'ont
 *   pas la même police. L'estimation est prise AU-DESSUS de la mesure (Inter et
 *   Luciole, corps 16) : un nom trop large sortirait du dessin, rogné.
 * - Valeur cachée (`?12`, outil n° 32) : un cadre vide (`cases`) à la place du nombre, le
 *   texte qui le suit (` €`) écrit à sa droite ; avec `fill`, le nombre écrit (corrigé,
 *   réponses de l'élève), le rang de sa case gardé (`caseRank`). Une part trop courte
 *   pour son cadre allonge toutes les barres : l'échelle reste commune.
 *
 * @module ubumark/utils/schema-barres-scene
 */

import type { SchemaBarresCase, SchemaBarresSpec } from '../types/schema-barres';
import { schemaBarresNumberText } from './schema-barres-number';

// ============================================================================
// CONSTANTES
// ============================================================================

/** Taille réelle d'une unité de la scène au PDF, en cm (la zone des barres fait 7,9 cm) */
export const SCHEMA_BARRES_CM_PER_UNIT = 0.022;

/** Largeur de dessin de la plus longue barre, en unités (PDF, et écran assez large) */
export const SCHEMA_BARRES_DRAW_WIDTH = 360;

/** Taille d'une unité à l'écran sans réduction, en px (1 cm CSS = 96 / 2,54 px) */
export const SCHEMA_BARRES_PX_PER_UNIT = (SCHEMA_BARRES_CM_PER_UNIT * 96) / 2.54;

/**
 * Colonne étroite (téléphone, case choix) : corps du texte visé à l'écran, en px.
 * Les barres raccourcissent pour que le dessin, réduit à la colonne, le garde.
 */
export const SCHEMA_BARRES_MIN_FONT_PX = 12;

/** Plus courte largeur de dessin admise, en unités (au-delà, le texte rapetisse) */
export const SCHEMA_BARRES_MIN_DRAW_WIDTH = 120;

/** Épaisseur des traits, en unités */
export const SCHEMA_BARRES_STROKE = 1.6;

/** Corps du texte, en unités */
export const SCHEMA_BARRES_FONT_SIZE = 16;

/**
 * Largeur estimée d'un caractère, en unités, par famille. Plus large que la mesure
 * au corps 16 (Inter et Luciole, WebKit et Chromium, 2026-11-28) : « i » 4,7 ;
 * « a » 9,1 ; « O » 12,6 ; « m » 14,9 ; « W » 16,2.
 */
const COMMON_CHAR_WIDTH = 10;
const NARROW_CHAR_WIDTH = 7;
const CAPITAL_CHAR_WIDTH = 13;
const WIDE_CHAR_WIDTH = 16.5;
const NARROW_CHARS = /[ijlfrt.,;:!'’()[\]| ]/;
const WIDE_CHARS = /[mwMWŒÆœæ&@%—]/;
const CAPITAL_CHARS = /[A-ZÀ-ÖØ-Þ0-9€]/;

/** Marge autour du dessin (le trait ne doit pas être rogné), en unités */
export const SCHEMA_BARRES_MARGIN = 4;

/** Longueur des tirets d'une partie manquante, et leur écart, en unités */
export const SCHEMA_BARRES_DASH = [5, 4] as const;

/** Marge d'une étiquette dans sa part de barre, de chaque côté, en unités */
const LABEL_PADDING = 4;

/** Cadre d'une valeur cachée : largeur, hauteur, écart avant le texte qui le suit, en unités */
export const SCHEMA_BARRES_CASE_WIDTH = 60;
export const SCHEMA_BARRES_CASE_HEIGHT = 28;
const CASE_GAP = 12;

const BAR_HEIGHT = 36;
const BAR_GAP = 16;
const NAME_GAP = 12;
/** Accolade horizontale : écart sous la barre, hauteur, écart avant son texte, hauteur du texte */
const BRACE_OFFSET = 4;
const BRACE_HEIGHT = 10;
const BRACE_TEXT_GAP = 4;
const BRACE_TEXT_HEIGHT = 20;
/** Accolade verticale : écart à droite des barres, épaisseur, écart avant son texte */
const TOTAL_OFFSET = 8;
const TOTAL_BRACE_WIDTH = 10;
const TOTAL_TEXT_GAP = 6;

// ============================================================================
// TYPES
// ============================================================================

export interface SchemaBarresPoint {
	x: number;
	y: number;
}

/** Un segment de barre */
export interface SchemaBarresRect {
	x: number;
	y: number;
	width: number;
	height: number;
	/** Partie manquante : pointillés, sans fond */
	dashed: boolean;
}

/** Une accolade : une ligne brisée ouverte (sommets dans l'ordre) */
export interface SchemaBarresBrace {
	orientation: 'horizontal' | 'vertical';
	points: SchemaBarresPoint[];
}

/**
 * Un texte, centré verticalement sur `y`. `x` : le milieu (`middle`), la fin
 * (`end`, colonne des noms alignée à droite) ou le début (`start`).
 */
export interface SchemaBarresText {
	kind: 'label' | 'name' | 'brace' | 'total';
	text: string;
	x: number;
	y: number;
	anchor: 'start' | 'middle' | 'end';
	/** Largeur estimée de la boîte du texte (pour l'alignement au PDF) */
	width: number;
	/** Valeur cachée écrite (`fill`) : rang de sa case */
	caseRank?: number;
}

/** Cadre vide d'une valeur cachée (coin haut gauche) */
export interface SchemaBarresCaseBox {
	rank: number;
	x: number;
	y: number;
	width: number;
	height: number;
}

export interface SchemaBarresSceneOptions {
	/** Largeur de dessin de la plus longue barre, en unités (défaut : `SCHEMA_BARRES_DRAW_WIDTH`) */
	drawWidth?: number;
	/** Valeurs à écrire dans les cases, rang par rang (vide : cadre) ; absent : cadres vides */
	fill?: readonly string[];
}

export interface SchemaBarresScene {
	width: number;
	height: number;
	rects: SchemaBarresRect[];
	braces: SchemaBarresBrace[];
	texts: SchemaBarresText[];
	cases: SchemaBarresCaseBox[];
}

/** Un texte du schéma avant sa mise en place : ordinaire, ou valeur cachée */
interface Label {
	kind: SchemaBarresText['kind'];
	text: string;
	hidden?: SchemaBarresCase;
}

// ============================================================================
// FONCTIONS
// ============================================================================

function charWidth(char: string): number {
	if (WIDE_CHARS.test(char)) return WIDE_CHAR_WIDTH;
	if (NARROW_CHARS.test(char)) return NARROW_CHAR_WIDTH;
	if (CAPITAL_CHARS.test(char)) return CAPITAL_CHAR_WIDTH;
	return COMMON_CHAR_WIDTH;
}

/** Largeur estimée d'un texte au corps `SCHEMA_BARRES_FONT_SIZE`, en unités */
export function schemaBarresTextWidth(text: string): number {
	let width = 0;
	for (const char of text) width += charWidth(char);
	return width;
}

/** Somme des longueurs d'une barre, parties manquantes comprises */
function barLength(segments: { length: number }[]): number {
	return segments.reduce((sum, s) => sum + s.length, 0);
}

/** Accolade horizontale sous une barre : `x1` → `x2`, sommet en haut (en `y`) */
function horizontalBrace(x1: number, x2: number, y: number): SchemaBarresBrace {
	const run = Math.min(BRACE_HEIGHT * 0.6, (x2 - x1) / 4);
	const mid = (x1 + x2) / 2;
	const bottom = y + BRACE_HEIGHT * 0.6;
	return {
		orientation: 'horizontal',
		points: [
			{ x: x1, y },
			{ x: x1 + run, y: bottom },
			{ x: mid - run, y: bottom },
			{ x: mid, y: y + BRACE_HEIGHT },
			{ x: mid + run, y: bottom },
			{ x: x2 - run, y: bottom },
			{ x: x2, y }
		]
	};
}

/** Accolade verticale à droite : de `y1` à `y2`, côté des barres en `x` */
function verticalBrace(x: number, y1: number, y2: number): SchemaBarresBrace {
	const run = Math.min(TOTAL_BRACE_WIDTH * 0.6, (y2 - y1) / 4);
	const mid = (y1 + y2) / 2;
	const side = x + TOTAL_BRACE_WIDTH * 0.6;
	return {
		orientation: 'vertical',
		points: [
			{ x, y: y1 },
			{ x: side, y: y1 + run },
			{ x: side, y: mid - run },
			{ x: x + TOTAL_BRACE_WIDTH, y: mid },
			{ x: side, y: mid + run },
			{ x: side, y: y2 - run },
			{ x, y: y2 }
		]
	};
}

/** Valeur à écrire dans une case : `undefined` = cadre vide */
function filledValue(hidden: SchemaBarresCase, fill: readonly string[] | undefined) {
	const value = fill?.[hidden.rank]?.trim();
	return value === undefined || value === '' ? undefined : schemaBarresNumberText(value);
}

/** Largeur d'un texte du schéma, cadre compris */
function labelWidth(label: Label, fill: readonly string[] | undefined): number {
	if (label.hidden === undefined) return schemaBarresTextWidth(label.text);
	const value = filledValue(label.hidden, fill);
	if (value !== undefined) return schemaBarresTextWidth(value + label.hidden.after);
	const after = label.hidden.after.trim();
	return SCHEMA_BARRES_CASE_WIDTH + (after === '' ? 0 : CASE_GAP + schemaBarresTextWidth(after));
}

/** Place un texte (`x` selon `anchor`, centré verticalement sur `y`) : textes et cadre */
function placeLabel(
	label: Label,
	x: number,
	y: number,
	anchor: SchemaBarresText['anchor'],
	fill: readonly string[] | undefined,
	out: { texts: SchemaBarresText[]; cases: SchemaBarresCaseBox[] }
): void {
	const width = labelWidth(label, fill);
	const hidden = label.hidden;
	if (hidden === undefined) {
		out.texts.push({ kind: label.kind, text: label.text, x, y, anchor, width });
		return;
	}
	const value = filledValue(hidden, fill);
	if (value !== undefined) {
		const text = value + hidden.after;
		out.texts.push({ kind: label.kind, text, x, y, anchor, width, caseRank: hidden.rank });
		return;
	}
	const start = anchor === 'middle' ? x - width / 2 : anchor === 'end' ? x - width : x;
	out.cases.push({
		rank: hidden.rank,
		x: start,
		y: y - SCHEMA_BARRES_CASE_HEIGHT / 2,
		width: SCHEMA_BARRES_CASE_WIDTH,
		height: SCHEMA_BARRES_CASE_HEIGHT
	});
	const after = hidden.after.trim();
	if (after !== '') {
		out.texts.push({
			kind: label.kind,
			text: after,
			x: start + SCHEMA_BARRES_CASE_WIDTH + CASE_GAP,
			y,
			anchor: 'start',
			width: schemaBarresTextWidth(after)
		});
	}
}

/** Texte d'un segment, de l'accolade d'une barre ou du total */
const segmentLabel = (s: SchemaBarresSpec['bars'][number]['segments'][number]): Label => ({
	kind: 'label',
	text: s.label,
	...(s.case && { hidden: s.case })
});

/**
 * Largeur de dessin la plus courte où chaque cadre vide tient dans sa part (marges
 * comprises) ; 0 sans valeur cachée de part
 */
function casesFitDrawWidth(spec: SchemaBarresSpec): number {
	const longest = Math.max(...spec.bars.map((b) => barLength(b.segments)));
	return Math.max(
		0,
		...spec.bars.flatMap((b) =>
			b.segments
				.filter((s) => s.case !== undefined)
				.map(
					(s) => ((labelWidth(segmentLabel(s), undefined) + 2 * LABEL_PADDING) * longest) / s.length
				)
		)
	);
}

/** La scène d'un schéma (spec valide) */
export function buildSchemaBarresScene(
	spec: SchemaBarresSpec,
	options: SchemaBarresSceneOptions = {}
): SchemaBarresScene {
	const { bars } = spec;
	const fill = options.fill;
	// Les cadres vides tiennent dans leur part, même rempli (même dessin à l'énoncé et au corrigé)
	const drawWidth = Math.max(
		options.drawWidth ?? SCHEMA_BARRES_DRAW_WIDTH,
		Math.ceil(casesFitDrawWidth(spec))
	);
	const nameText = Math.max(...bars.map((b) => schemaBarresTextWidth(b.name)));
	const nameWidth = nameText > 0 ? nameText + NAME_GAP : 0;
	const unit = drawWidth / Math.max(...bars.map((b) => barLength(b.segments)));
	const left = SCHEMA_BARRES_MARGIN + nameWidth;
	const right = left + drawWidth;

	const rects: SchemaBarresRect[] = [];
	const braces: SchemaBarresBrace[] = [];
	const texts: SchemaBarresText[] = [];
	const cases: SchemaBarresCaseBox[] = [];
	const out = { texts, cases };
	// Textes sous une accolade horizontale : recentrés dans la scène une fois sa largeur connue
	const braceTexts: { label: Label; x: number; y: number; width: number }[] = [];

	let top = SCHEMA_BARRES_MARGIN;
	const firstTop = top;
	let lastBottom = top;
	bars.forEach((bar) => {
		const centerY = top + BAR_HEIGHT / 2;
		if (bar.name !== '') {
			texts.push({
				kind: 'name',
				text: bar.name,
				x: left - NAME_GAP,
				y: centerY,
				anchor: 'end',
				width: schemaBarresTextWidth(bar.name)
			});
		}
		let x = left;
		let plainEnd = left;
		// Accolade partielle (`[? ; ?] = 48`) : du début du premier au bout du dernier segment couvert
		let braceStart = left;
		let braceEnd = left;
		bar.segments.forEach((segment, index) => {
			const width = segment.length * unit;
			rects.push({ x, y: top, width, height: BAR_HEIGHT, dashed: segment.missing });
			if (segment.case !== undefined) {
				placeLabel(segmentLabel(segment), x + width / 2, centerY, 'middle', fill, out);
			} else if (segment.label !== '') {
				texts.push({
					kind: 'label',
					text: segment.label,
					x: x + width / 2,
					y: centerY,
					anchor: 'middle',
					width: Math.max(width, schemaBarresTextWidth(segment.label))
				});
			}
			if (index === bar.braceSegments?.from) braceStart = x;
			x += width;
			if (!segment.missing) plainEnd = x;
			if (index === bar.braceSegments?.to) braceEnd = x;
		});
		// Sans crochets : toute la barre, jusqu'au bout du dernier segment plein
		if (bar.braceSegments === undefined) braceEnd = plainEnd;
		lastBottom = top + BAR_HEIGHT;
		let rowBottom = lastBottom;
		if (bar.brace !== undefined) {
			const braceTop = lastBottom + BRACE_OFFSET;
			braces.push(horizontalBrace(braceStart, braceEnd, braceTop));
			const textY = braceTop + BRACE_HEIGHT + BRACE_TEXT_GAP + BRACE_TEXT_HEIGHT / 2;
			const label: Label = {
				kind: 'brace',
				text: bar.brace,
				...(bar.braceCase && { hidden: bar.braceCase })
			};
			braceTexts.push({
				label,
				x: (braceStart + braceEnd) / 2,
				y: textY,
				width: labelWidth(label, fill)
			});
			rowBottom = braceTop + BRACE_HEIGHT + BRACE_TEXT_GAP + BRACE_TEXT_HEIGHT;
		}
		top = rowBottom + BAR_GAP;
	});

	let width = right + SCHEMA_BARRES_MARGIN;
	if (spec.total !== undefined) {
		const braceX = right + TOTAL_OFFSET;
		braces.push(verticalBrace(braceX, firstTop, lastBottom));
		const textX = braceX + TOTAL_BRACE_WIDTH + TOTAL_TEXT_GAP;
		const label: Label = {
			kind: 'total',
			text: spec.total,
			...(spec.totalCase && { hidden: spec.totalCase })
		};
		placeLabel(label, textX, (firstTop + lastBottom) / 2, 'start', fill, out);
		width = textX + labelWidth(label, fill) + SCHEMA_BARRES_MARGIN;
	}

	// Le texte sous une accolade ne sort pas de la scène (accolade courte, texte long)
	for (const item of braceTexts) {
		const half = item.width / 2;
		const min = SCHEMA_BARRES_MARGIN + half;
		const max = width - SCHEMA_BARRES_MARGIN - half;
		const x = min > max ? width / 2 : Math.min(Math.max(item.x, min), max);
		placeLabel(item.label, x, item.y, 'middle', fill, out);
	}

	// `top` est déjà décalé de l'écart qui suit la dernière barre
	const height = top - BAR_GAP + SCHEMA_BARRES_MARGIN;
	return { width, height, rects, braces, texts, cases };
}

/**
 * Largeur de dessin pour une colonne de `columnPx` px à l'écran.
 *
 * Le dessin est réduit à la colonne : barres de 360 unités dans 258 px, le texte
 * tombe vers 9 px. On raccourcit donc les barres (noms, total et hauteurs ne
 * bougent pas) jusqu'à ce que le texte garde `SCHEMA_BARRES_MIN_FONT_PX`, sans
 * descendre sous `SCHEMA_BARRES_MIN_DRAW_WIDTH` ni sous la longueur où une
 * étiquette ne tiendrait plus dans sa part. Colonne inconnue (0, rendu serveur)
 * ou assez large : `SCHEMA_BARRES_DRAW_WIDTH`, comme au PDF.
 */
export function schemaBarresDrawWidth(spec: SchemaBarresSpec, columnPx: number): number {
	if (!(columnPx > 0)) return SCHEMA_BARRES_DRAW_WIDTH;
	const full = buildSchemaBarresScene(spec);
	if (full.width * SCHEMA_BARRES_PX_PER_UNIT <= columnPx) return SCHEMA_BARRES_DRAW_WIDTH;

	// Hors barres (noms, accolade du total, marges) : ne dépend pas de la largeur de dessin
	const rest = full.width - SCHEMA_BARRES_DRAW_WIDTH;
	// Réduit à la colonne, le texte fait FONT_SIZE × columnPx / largeur de la scène
	const target = (SCHEMA_BARRES_FONT_SIZE * columnPx) / SCHEMA_BARRES_MIN_FONT_PX - rest;

	const longest = Math.max(...spec.bars.map((b) => barLength(b.segments)));
	const labelsFit = Math.max(
		0,
		...spec.bars.flatMap((b) =>
			b.segments
				.filter((s) => s.label !== '' && s.case === undefined)
				.map((s) => ((schemaBarresTextWidth(s.label) + 2 * LABEL_PADDING) * longest) / s.length)
		)
	);
	const minDrawWidth = Math.max(SCHEMA_BARRES_MIN_DRAW_WIDTH, labelsFit, casesFitDrawWidth(spec));
	// Arrondis du côté sûr : vers le bas pour le corps visé, vers le haut pour le plancher
	return Math.min(SCHEMA_BARRES_DRAW_WIDTH, Math.max(Math.floor(target), Math.ceil(minDrawWidth)));
}

/**
 * Nom accessible : « Schéma en barres » suivi des noms des barres (« Schéma en
 * barres : Or, Argent, Bronze »), jamais les étiquettes (ce serait la réponse).
 */
export function schemaBarresLabel(spec: SchemaBarresSpec): string {
	const names = spec.bars.map((b) => b.name).filter((name) => name !== '');
	return names.length === 0 ? 'Schéma en barres' : `Schéma en barres : ${names.join(', ')}`;
}
