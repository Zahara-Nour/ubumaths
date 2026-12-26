/**
 * Typst Generator - Convert AST to Typst
 * =======================================
 *
 * This module generates compilable Typst documents from our markdown AST.
 * Typst is a modern typesetting system that combines simplicity with power.
 *
 * Features:
 * - Full document generation with setup
 * - Support for all AST node types
 * - Image path resolution
 * - Special character escaping
 * - Customizable options
 * - French number formatting (comma decimal, thin spaces)
 *
 * ## French Decimal Handling
 *
 * Numbers are displayed in French notation:
 * - Comma as decimal separator: 3,14 (not 3.14)
 * - Thin spaces for digit grouping: 1 234 567
 *
 * The conversion flow:
 * 1. Source markdown uses standard notation: 3.14
 * 2. math-utils.ts converts to LaTeX French: 3{,}14, 1\,234
 * 3. This generator converts to Typst:
 *    - {,} → "," (string for literal comma without separator spacing)
 *    - \, → thin (Typst thin space keyword)
 *
 * Why use "," (string) for decimal comma:
 * - In Typst math mode, bare comma is an argument separator with spacing
 * - String "," displays as literal comma without extra spacing
 * - This preserves proper spacing for argument separators like (a, b, c)
 *
 * @see https://github.com/typst/typst/issues/5272 - Typst decimal separator discussion
 * @module ubumark/generators/typst-generator
 */

import type {
	DocumentNode,
	BlockNode,
	InlineNode,
	ParagraphNode,
	HeadingNode,
	ListNode,
	TableNode,
	ListItemNode,
	MathBlockNode,
	ImageNode,
	BlockquoteNode,
	CodeBlockNode,
	TypstTranspilerOptions,
	ResolvedTypstTranspilerOptions
} from '#lib/exercises/types.ts';
import { getDimensionsForFormat } from '#lib/exercises/services/image-dimensions.ts';
import { expressionToRawLatex } from '#lib/components/markdown/utils/math-utils.ts';
import { unitWritingToTypst } from '#lib/mathAST/units/display.ts';
import { toLocaleDecimal } from '#lib/utils/french-math.ts';
import { generateVariationTableTypst } from './variation-table-typst';
import { generateProbabilityTreeTypst } from './probability-tree-typst';
import { generateTrigCircleTypst } from './trig-circle-typst';
import { MOTIF_ECART } from '../utils/calcul-centre';
import { generateNumberLineTypst } from './number-line-typst';
import { generateCourbeTypst } from './courbe-typst';
import { generateStatChartTypst } from './stat-chart-typst';
import type { RangerNode } from '../types/ranger';
import { displayedLabels } from '../utils/ranger';
import type { AssocierNode } from '../types/associer';
import { associerItemIsWide, displayedAssocierLabels } from '../utils/associer';
import { associerItemHasBlock } from '../parser/associer-parser';
import type { TrousNode } from '../types/trous';
import { displayedTrousLabels, TROUS_RESERVE_COLUMNS } from '../utils/trous';
import { generateQrTypst } from './qr-typst';
import { generateEngrenagesTypst } from './engrenages-typst';
import { generateTriTypst } from './tri-typst';
import { generateScratchTypst } from './scratch-typst';
import { generateHorlogeTypst } from './horloge-typst';
import { generateTortueTypst } from './tortue-typst';
import { generateRobotTypst } from './robot-typst';
import { generateLabyrintheTypst } from './labyrinthe-typst';
import { generateRayerTypst } from './rayer-typst';
import { generateTraverserTypst } from './traverser-typst';
import { generateYohakuTypst } from './yohaku-typst';
import { generateTableurTypst } from './tableur-typst';
import { generateEchiquierTypst } from './echiquier-typst';
import { generateMotifTypst } from './motif-typst';
import { generateCalculTypst } from './calcul-typst';
import { CODE_TYPST_DEFINITIONS, codeBlockTypst } from './code-typst';
import { generatePythonAEcrireTypst } from './python-a-ecrire-typst';
import { generatePartageTypst } from './partage-typst';
import { generateEspaceTypst } from './espace-typst';
import { generateOperationTypst } from './operation-typst';
import { generateCollectionTypst } from './collection-typst';
import { generateMonnaieTypst } from './monnaie-typst';
import { generateSchemaBarresTypst } from './schema-barres-typst';
// Registre LÉGER : pas d'import de geometry-core ici (voir figure-typst-registry.ts)
import { renderFigureTypst } from './figure-typst-registry';
import { parseMarkdown } from '../parser/markdown-parser';
import type { VariationTableNode } from '../types/variation-table';
import type { ProbabilityTreeNode } from '../types/probability-tree';
import type { TrigCircleNode } from '../types/trig-circle';
import type { NumberLineNode } from '../types/number-line';
import { createLogger } from '#lib/utils/logger.ts';
import {
	detailKindLabel,
	maskSpans,
	parseSpanClasses,
	SPAN_MARK_REGEX,
	type CalloutKind,
	type DetailKind
} from '../utils/detail-kinds';
import { namedColorTypst, type NamedColor } from '#lib/theme/named-colors.ts';
import { urlToVirtualPath, isExternalUrl as checkExternalUrl } from '#lib/typst/image-loader.ts';

const logger = createLogger('typst-generator');

// ============================================================================
// EXTERNAL IMAGE TRACKING
// ============================================================================

/**
 * Module-level set to track external image URLs during Typst generation.
 *
 * Call `clearTrackedExternalImages()` before generating content,
 * then `getTrackedExternalImages()` after to get the list of URLs
 * that need to be fetched and mapped to the virtual file system.
 */
const trackedExternalImages = new Set<string>();

/**
 * Clear the tracked external images set
 *
 * Call this before starting a new Typst generation to reset the tracking.
 */
export function clearTrackedExternalImages(): void {
	trackedExternalImages.clear();
}

/**
 * Get all tracked external image URLs
 *
 * Call this after generating Typst content to get the list of external
 * images that need to be fetched and mapped to the virtual file system.
 *
 * @returns Array of external image URLs
 */
export function getTrackedExternalImages(): string[] {
	return Array.from(trackedExternalImages);
}

/**
 * Track an external image URL
 *
 * @param url - External URL to track
 */
function trackExternalImage(url: string): void {
	trackedExternalImages.add(url);
}

// ============================================================================
// DEFAULT OPTIONS
// ============================================================================

const DEFAULT_OPTIONS: ResolvedTypstTranspilerOptions = {
	paperSize: 'a4',
	fontSize: 11,
	language: 'fr',
	imageBasePath: '',
	includeSetup: true,
	title: '',
	author: ''
	// `genericFunctions` et `capitalPairs` n'ont pas de défaut ici : leur absence veut
	// dire « défauts du parseur » (pour `AB` : le produit), comme à l'écran.
};

// ============================================================================
// ESCAPE SEQUENCE HANDLING
// ============================================================================

/**
 * Regex to match markdown escape sequences: \* \_ \` \\
 */
const MARKDOWN_ESCAPE_REGEX = /\\([*_`\\])/g;

/**
 * Unescape markdown escape sequences fully
 *
 * Handles multiple levels of escaping by looping until no more changes.
 * This is necessary because source markdown may have double-escaped sequences
 * like \\* which need multiple passes to fully unescape.
 *
 * @param text - Text containing escape sequences
 * @returns Text with all escape sequences resolved
 *
 * @example
 * unescapeMarkdown('10\\*\\*(-4)') // Returns '10**(-4)'
 * unescapeMarkdown('10\\\\*\\\\*(-4)') // Returns '10**(-4)' (double backslash)
 */
function unescapeMarkdown(text: string): string {
	let result = text;
	let prev = '';
	// Loop until no more changes (handles multiple escape levels)
	while (result !== prev) {
		prev = result;
		result = result.replace(MARKDOWN_ESCAPE_REGEX, '$1');
	}
	return result;
}

// ============================================================================
// MAIN GENERATOR FUNCTION
// ============================================================================

/**
 * Generate Typst document from AST
 *
 * @param ast - Document AST to generate from
 * @param options - Generator options
 * @returns Complete Typst document string
 *
 * @example
 * const typst = generateTypst(ast, {
 *   title: 'Exercices de Mathematiques',
 *   author: 'Prof. Dupont'
 * });
 */
export function generateTypst(ast: DocumentNode, options: TypstTranspilerOptions = {}): string {
	const opts = { ...DEFAULT_OPTIONS, ...options };

	const setup = opts.includeSetup ? generateSetup(opts) : '';
	const generated = generateBody(ast, opts);
	// Après un titre d'exercice : bloc vide collé en tête (cf. `ubu-item`), pour
	// qu'un dessin (`context`) qui part sur la page suivante emmène le titre
	const body =
		opts.chainedStart && generated.trim() ? `${CHAINED_START_TYPST}\n${generated}` : generated;

	// Document vide : pas d'en-tête (rien à rendre lisible)
	return setup + (body.trim() ? PDF_READABILITY_HEADER : '') + body;
}

/**
 * En-tête de lisibilité, émis avant le corps de chaque document généré (souvent
 * par exercice ; parfois au niveau du document — règles et fonctions idempotentes).
 * Les formules des tableaux, tableaux de variation et étiquettes gardent des
 * fractions réduites (compacité voulue) : seul le texte courant est concerné.
 *  - l'interligne suit la hauteur RÉELLE des formules du texte : une fraction en
 *    taille normale dans une ligne faisait chevaucher les lignes voisines
 *    (mesuré avec le compilateur de prod) ;
 *  - `ubu-item` : item de liste dont le numéro est DANS la première ligne, donc
 *    aligné sur sa ligne de base (`enum` le colle en haut d'un premier item haut) ;
 *    `w` = numéro le plus large de la liste, dont la place est réservée (comme `enum`) ;
 *    `tete` = premier paragraphe collé au bloc qui le suit, numéro compris (sinon
 *    le numéro resterait seul sur sa ligne, au-dessus du bloc collé) ;
 *    `avant` = numéros des questions qui commencent par cet item (« 3) a) … »), du
 *    plus extérieur au plus proche, avec leur largeur réservée : écrits à gauche du
 *    sien, sur la même ligne de base (une fraction la fait descendre, V387) ;
 *  - `ubu-item-bloc` : item qui commence par un bloc (formule centrée, cercle…),
 *    numéro posé (`place`) à gauche de ce bloc, à sa hauteur ; numéro vide si le
 *    premier sous-item le porte (`avant`) ;
 *  - un titre d'exercice collé à l'énoncé ne suit le début de l'énoncé, parti sur
 *    la page suivante, que si le premier morceau de l'énoncé est VIDE (Typst 0.13,
 *    mesuré au compilateur de prod, chantier coupures-pdf § 5). Un `block` qui
 *    enveloppe le contenu, ou un `context` (dessin `cetz` compris) devant un bloc
 *    qui part en entier, y laissent une trace : le titre restait seul en bas de
 *    page. D'où, pour les deux items : `context` puis `pad` (qui ne laisse pas de
 *    trace), précédés d'un bloc vide collé (`sticky`) qui emmène avec lui la trace
 *    du `context` ; l'espacement de l'item (1,5em, le plus grand l'emporte sur
 *    celui du voisin, comme `block(spacing: 1.5em)`) porté par deux blocs vides de
 *    hauteur nulle, `v(0pt, weak: true)` annulant l'espacement du gabarit entre
 *    eux et le contenu. Rendu identique au point près (mesuré). La tête collée
 *    (`tete`) reste dans le même `pad` que le corps, pour emmener un dessin ;
 *  - `ubu-colle()` (dans un `context`) : un paragraphe d'introduction reste collé
 *    au bloc qui le suit seulement si la coupure tomberait en fin de PAGE (chantier
 *    coupures-pdf, David, 2026-11-09) : vrai quand le dernier marqueur de coupure
 *    (`TYPST_BREAK_MARKER`, posé avant la chaîne collée) est dans la dernière
 *    colonne de sa page — x + 2 × largeur dépasse la largeur de la page. Une seule
 *    colonne : toujours vrai. Pas encore de marqueur (premier passage) : vrai ;
 *  - `ubu-calcul(it)` : calcul sur plusieurs lignes, insécable tant qu'il tient dans 55 %
 *    de la hauteur de page (paysage et grande taille compris). Plus haut, il pourrait ne
 *    tenir dans aucune colonne et déborderait : il se coupe. Mesuré à la largeur de la
 *    colonne quand un marqueur `<ubu-coupure>` la donne.
 *  - `ubu-grille(n, ..lignes)` : lignes d'un calcul en `n` colonnes, posées sur leur ligne
 *    de base (V410) : centrées en hauteur, le signe `=` montait dès que sa ligne portait une
 *    flèche ou une fraction. La hauteur au-dessus de la ligne de base de chaque cellule est
 *    mesurée (`leading` énorme : Typst rogne alors tout ce qui descend dessous), et la
 *    cellule est descendue d'autant. Une ligne réduite à une cellule occupe toute la largeur ;
 *  - `ubu-code` : ligne de code trop large repliée en retrait (cf. code-typst.ts).
 */
const PDF_READABILITY_HEADER = [
	'#show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")',
	'#let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }',
	'#let ubu-calcul(it) = context { let m = query(selector(<ubu-coupure>).before(here())); let t = if m.len() == 0 { measure(it) } else { measure(width: m.last().value, it) }; let h = if page.flipped { page.width } else { page.height }; block(breakable: type(h) == length and t.height > 0.55 * h, it) }',
	'#let ubu-grille(n, ..lignes) = context { let haut(it) = measure({ set par(leading: 100cm); show math.equation: set text(bottom-edge: "baseline"); it }).height; let suite = (); for ligne in lignes.pos() { let h = ligne.map(haut); let m = calc.max(..h); suite += ligne.zip(h).map(((c, x)) => grid.cell(colspan: if ligne.len() == 1 { n } else { 1 }, inset: (top: m - x), c)) }; grid(columns: (auto,) * n, column-gutter: 0.5em, row-gutter: 1em, align: (c, _) => top + if n == 2 { (right, left).at(c) } else if c == n - 1 { left } else { (right, center, left).at(calc.rem(c, 3)) }, ..suite) }',
	'#let ubu-item(num, body, w: "a)", tete: none, avant: ()) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let d = 0.5em; let devant = []; for (m, l) in avant.rev() { let r = d + measure(m).width; devant = [#h(-r)#m#h(d)] + devant; d += measure(l).width + 0.5em }; let ligne(x) = [#h(-n)#devant#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }',
	'#let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }',
	...CODE_TYPST_DEFINITIONS,
	'// ubumark: fin de l’en-tête',
	''
].join('\n');

// ============================================================================
// SETUP GENERATION
// ============================================================================

/**
 * Generate Typst document setup
 *
 * Includes:
 * - Page size configuration
 * - Font size
 * - Language settings
 * - Title and author (if provided)
 *
 * @param options - Generator options
 * @returns Typst setup string
 */
function generateSetup(options: ResolvedTypstTranspilerOptions): string {
	const { paperSize, fontSize, language, title, author } = options;

	let setup = `#set page(paper: "${paperSize}")\n`;
	setup += `#set text(font: "New Computer Modern", size: ${fontSize}pt, lang: "${language}")\n`;
	setup += '#set par(justify: true)\n';
	setup += '#set heading(numbering: "1.1")\n';

	// List item spacing (numbering is set per-list via #enum())
	setup += '#set enum(spacing: 1.5em, tight: false)\n';
	setup += '#set list(spacing: 2em, tight: false)\n';

	// Display limits above/below for common operators (like LaTeX display mode)
	setup += '#show math.sum: math.limits\n';
	setup += '#show math.product: math.limits\n';
	setup += '#show math.integral: math.limits.with(inline: false)\n';

	// Redefine operators with limits: true (Typst defaults to false)
	setup += '#let lim = math.op("lim", limits: true)\n';
	setup += '#let limsup = math.op("lim sup", limits: true)\n';
	setup += '#let liminf = math.op("lim inf", limits: true)\n';
	setup += '#let max = math.op("max", limits: true)\n';
	setup += '#let min = math.op("min", limits: true)\n';
	setup += '#let sup = math.op("sup", limits: true)\n';
	setup += '#let inf = math.op("inf", limits: true)\n\n';

	// Title block
	if (title || author) {
		if (title) {
			setup += `#align(center, text(17pt, weight: "bold")[${escapeTypst(title)}])\n`;
		}
		if (author) {
			setup += `#align(center, text(12pt)[${escapeTypst(author)}])\n`;
		}
		setup += '#v(1em)\n\n';
	}

	return setup;
}

// ============================================================================
// BODY GENERATION
// ============================================================================

/**
 * Generate document body (all block nodes)
 *
 * @param ast - Document AST
 * @param options - Generator options
 * @returns Typst body content
 */
function generateBody(ast: DocumentNode, options: ResolvedTypstTranspilerOptions): string {
	const { afterQuestion, keepEndWithNext } = options;
	if (keepEndWithNext) {
		// Ce qui suit le document (cadre de réponse) emmène son dernier bloc
		const last = ast.children.length - 1;
		return ast.children
			.map((node, index) =>
				index === last
					? stickyBlock(node, options, isChained(ast, index, options))
					: generateTopBlock(ast, index, options)
			)
			.join('\n\n');
	}
	if (!afterQuestion)
		return ast.children.map((_node, index) => generateTopBlock(ast, index, options)).join('\n\n');

	// Questions : éléments de premier niveau des listes numérotées de premier
	// niveau, numérotées d'une liste à l'autre (cadres de réponse, ADR 0030)
	let questionIndex = 0;
	return ast.children
		.map((node, index) => {
			if (node.type !== 'list' || !node.ordered) return generateTopBlock(ast, index, options);
			const first = questionIndex;
			questionIndex += node.items.length;
			return generateList(
				node,
				options,
				0,
				(index) => afterQuestion(first + index),
				false,
				isChained(ast, index, options)
			);
		})
		.join('\n\n');
}

/** Bloc de premier niveau, paragraphe collé au bloc qui le suit s'il y a lieu */
function generateTopBlock(
	ast: DocumentNode,
	index: number,
	options: ResolvedTypstTranspilerOptions
): string {
	const node = ast.children[index];
	const chained = isChained(ast, index, options);
	if (node.type === 'list') return generateList(node, options, 0, undefined, false, chained);
	const typst = generateBlock(node, options);
	// Titre : collé par Typst à ce qui le suit, il ouvre une chaîne → son marqueur
	if (node.type === 'heading') return chained ? typst : `${TYPST_BREAK_MARKER}\n${typst}`;
	return keepsWithNext(node, ast.children[index + 1]) ? keepWithNextOnPage(typst, chained) : typst;
}

/**
 * Le bloc de premier niveau `index` continue-t-il une chaîne de blocs collés ?
 * Après un titre (collé par Typst) ou un paragraphe collé à lui ; le premier bloc,
 * si le document suit un titre d'exercice (`chainedStart`). Un bloc qui continue
 * une chaîne n'a pas de marqueur de coupure : celui du début de la chaîne sert.
 */
function isChained(
	ast: DocumentNode,
	index: number,
	options: ResolvedTypstTranspilerOptions
): boolean {
	if (index === 0) return options.chainedStart === true;
	const previous = ast.children[index - 1];
	return previous.type === 'heading' || keepsWithNext(previous, ast.children[index]);
}

/** Blocs qu'un paragraphe ne quitte pas en bas de page (décision de David, 2026-10-26) */
const NOT_KEPT_WITH: ReadonlySet<string> = new Set(['paragraph', 'heading', 'horizontal-rule']);

/**
 * Un paragraphe ne reste pas seul en bas de page quand le bloc qui le suit
 * (dessin, formule, tableau, liste…) part sur la suivante : « 30 pièces en
 * vrac : » puis son bloc ```monnaie.
 */
function keepsWithNext(
	node: { type: string } | undefined,
	next: { type: string } | undefined
): boolean {
	return node?.type === 'paragraph' && next !== undefined && !NOT_KEPT_WITH.has(next.type);
}

/**
 * Un bloc qui reste collé au suivant (`sticky`) : s'il ne tient pas avant une
 * fin de colonne, le suivant (cadre de réponse) ne part pas seul. Une liste :
 * seul son dernier élément est collé, le reste peut se couper.
 */
function stickyBlock(
	node: BlockNode,
	options: ResolvedTypstTranspilerOptions,
	chained: boolean
): string {
	if (node.type === 'list') return generateList(node, options, 0, undefined, true, chained);
	return keepWithNext(generateBlock(node, options));
}

/** Typst collé à ce qui le suit */
function keepWithNext(typst: string, spacing = ''): string {
	return `#block(width: 100%, sticky: true${spacing})[\n${typst}\n]`;
}

/**
 * Tête d'un énoncé qui suit un titre d'exercice (`chainedStart`) : bloc vide de
 * hauteur nulle, collé à ce qui le suit. Si le premier bloc de l'énoncé part sur
 * la page suivante, il l'emmène avec la trace d'un `context` (dessin `cetz`) qui
 * le précède : le premier morceau de l'énoncé reste vide, le titre suit. `v(0pt,
 * weak: true)` : l'espace au-dessus du premier bloc reste supprimé, comme en tête
 * de l'énoncé.
 */
export const CHAINED_START_TYPST =
	'#block(sticky: true, above: 0pt, below: 0pt)\n#v(0pt, weak: true)';

/**
 * Marqueur de coupure (chantier coupures-pdf) : posé AVANT une chaîne de blocs
 * collés, il reste là où finit le contenu précédent, quoi que la chaîne devienne :
 * `ubu-colle()` y lit la colonne (sans oscillation de la mise en page). Sa valeur :
 * la largeur disponible. `place` sans alignement vertical : à la position courante,
 * hors du flux — un bloc de hauteur nulle, premier bloc d'une colonne, empêchait
 * Typst d'y supprimer l'espace au-dessus du titre (+ 18 pt en haut de chaque
 * colonne, mesuré sur les fiches en base). Jamais entre deux blocs collés.
 */
export const TYPST_BREAK_MARKER = '#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))';

/**
 * Paragraphe d'introduction collé au bloc qui le suit, en fin de page seulement
 * (`ubu-colle()`). Marqueur devant lui, sauf s'il continue une chaîne (`chained`).
 */
function keepWithNextOnPage(typst: string, chained: boolean): string {
	const marker = chained ? '' : `${TYPST_BREAK_MARKER}\n`;
	return `${marker}#context block(width: 100%, sticky: ubu-colle())[\n${typst}\n]`;
}

/** Espacement d'un élément de liste (celui de `ubu-item`), pour un élément enveloppé */
const ITEM_SPACING = ', above: 1.5em, below: 1.5em';

/**
 * Generate a single block node
 *
 * @param node - Block node to generate
 * @param options - Generator options
 * @returns Typst string for this block
 */
function generateBlock(node: BlockNode, options: ResolvedTypstTranspilerOptions): string {
	switch (node.type) {
		case 'paragraph':
			return generateParagraph(node, options);

		case 'heading':
			return generateHeading(node, options);

		case 'list':
			return generateList(node, options);

		case 'table':
			return generateTable(node, options);

		case 'math-block':
			return generateMathBlock(node, options);

		case 'image':
			return transpileImage(node, options);

		case 'horizontal-rule':
			return '#line(length: 100%)';

		case 'blockquote':
			return generateBlockquote(node, options);

		case 'code-block':
			return generateCodeBlock(node);

		case 'variation-table':
			return generateVariationTableTypst(node as unknown as VariationTableNode, {
				language: options.language
			});

		case 'probability-tree':
			return generateProbabilityTreeTypst(node as unknown as ProbabilityTreeNode, {
				language: options.language
			});

		case 'trig-circle':
			return generateTrigCircleTypst(node as unknown as TrigCircleNode);

		case 'number-line':
			return generateNumberLineTypst(node as unknown as NumberLineNode, {
				language: options.language
			});

		case 'courbe':
			return generateCourbeTypst(node, { language: options.language });

		case 'figure':
			return renderFigureTypst(node, { language: options.language });

		case 'stat-chart':
			return generateStatChartTypst(node, { language: options.language });

		case 'qr':
			return generateQrTypst(node);
		case 'engrenages':
			// Engrenages : la figure à l'arrêt (l'animation est réservée au corrigé à l'écran)
			return generateEngrenagesTypst(node);
		case 'tri':
			// Tri animé : les barres dans l'ordre de départ
			return generateTriTypst(node);
		case 'scratch':
			return generateScratchTypst(node);
		case 'horloge':
			return generateHorlogeTypst(node);
		case 'partage':
			return generatePartageTypst(node);
		case 'espace':
			return generateEspaceTypst(node);
		case 'operation':
			return generateOperationTypst(node);
		case 'collection':
			return generateCollectionTypst(node);
		case 'monnaie':
			return generateMonnaieTypst(node);
		case 'schema-barres':
			return generateSchemaBarresTypst(node);
		case 'choice':
			// Bloc ```choix (case « choix ») : une case à cocher par choix (forme par défaut des QCM,
			// décision de David 2026-12-17 ; avant : « A) … »), chaque choix rendu en markdown
			return node.choices
				.map((content) => {
					const body = parseMarkdown(content)
						.children.map((block) => generateBlock(block, options))
						.join('\n\n');
					return `${CASE_VIDE_TYPST} ${body}`;
				})
				.join('\n\n');

		case 'ranger':
			return generateRangerTypst(node, options);
		case 'associer':
			return generateAssocierTypst(node, options);
		case 'trous':
			return generateTrousTypst(node, options);
		case 'tortue':
			// Programme tortue : la figure à reproduire (`montrer: oui`) et « À faire sur Chiphre »
			return generateTortueTypst(node);
		case 'calcul':
			// Programme de calcul : « À faire sur Chiphre » (la consigne est dans l'énoncé)
			return generateCalculTypst(node);
		case 'python-a-ecrire':
			// Programme Python : le départ en bloc de code (sans éditeur), jamais la solution
			return generatePythonAEcrireTypst(node);
		case 'robot':
			// Robot : le quadrillage ; à produire, « Écris le code : » et 15 cases vides
			return generateRobotTypst(node);
		case 'labyrinthe':
			// Labyrinthe : la grille, l'entrée et les sorties ; en solution, le bon chemin teinté
			return generateLabyrintheTypst(node);
		case 'rayer':
			// Grille à rayer : les nombres et leurs totaux ; en solution, les cases rayées barrées
			return generateRayerTypst(node);
		case 'traverser':
			// Grille à traverser : le départ, les cases, la valeur demandée ; en solution, le chemin teinté
			return generateTraverserTypst(node);
		case 'tableur':
			// Feuille de tableur : cellules ? vides encadrées ; en solution, la formule de l'auteur
			return generateTableurTypst(node);
		case 'yohaku':
			// Grille yohaku : cases à remplir vides, totaux au bord ; en solution, la solution écrite
			return generateYohakuTypst(node);
		case 'echiquier':
			// Échiquier : le tableau de l'auteur ; à construire, un tableau vide et les listes
			return generateEchiquierTypst(node);
		case 'motif':
			// Motif : les étapes données, la grille vide ; en solution, l'étape attendue dessinée
			return generateMotifTypst(node);

		default:
			return '';
	}
}

// ============================================================================
// PARAGRAPH GENERATION
// ============================================================================

/**
 * Generate paragraph node
 *
 * @param node - Paragraph node
 * @param options - Generator options
 * @returns Typst paragraph string
 */
function generateParagraph(node: ParagraphNode, options: ResolvedTypstTranspilerOptions): string {
	return generateInlines(node.children, options);
}

/** Espace nulle insécable (U+2060) : interdit à Typst de couper la ligne à cet endroit */
const WORD_JOINER = '\u2060';

/**
 * Suite de nœuds en ligne. Un trait d'union collé après une formule (« $y$-coordinate »)
 * ne passe jamais seul à la ligne suivante (V378).
 */
function generateInlines(nodes: InlineNode[], options: ResolvedTypstTranspilerOptions): string {
	return nodes
		.map((node, index) => {
			const hyphenated =
				node.type === 'text' &&
				!node.code &&
				nodes[index - 1]?.type === 'math-inline' &&
				/^-\p{L}/u.test(node.content);
			return (hyphenated ? WORD_JOINER : '') + generateInline(node, options);
		})
		.join('');
}

/**
 * Generate inline node
 *
 * @param node - Inline node
 * @param options - Generator options
 * @returns Typst inline content
 */
function generateInline(node: InlineNode, options: ResolvedTypstTranspilerOptions): string {
	switch (node.type) {
		case 'text': {
			// Unescape markdown escape sequences (handles multiple levels like \\*)
			const unescapedContent = unescapeMarkdown(node.content);

			// For inline code, don't escape - Typst raw text preserves content as-is
			if (node.code) {
				return `\`${unescapedContent}\``;
			}

			// For regular text, escape special Typst characters ; crochets compris : le
			// texte est souvent posé dans un contenu `[…]` (élément de liste, bloc collé),
			// qu'un `]` d'intervalle (`]2 ; 3[`) fermerait trop tôt
			let text = escapeTypstBrackets(unescapedContent);
			if (node.bold) text = `*${text}*`;
			// Texte coloré `[…]{.orange}` (ADR 0042) : au plus près du texte, pour qu'il
			// l'emporte sur le gris d'un calcul intermédiaire (comme à l'écran)
			text = wrapInlineColor(text, node.color);
			// `;` final : sans lui, un `(`, `[` ou `.lettre` collé après serait lu comme la suite de l'appel
			// Use #emph[] instead of _..._ for italic - more reliable in content blocks
			if (node.italic) text = `#emph[${text}];`;
			if (node.strikethrough) text = `#strike[${text}];`;
			if (node.highlight) text = `#highlight[${text}];`;
			return wrapInlineDetail(text, node.detail);
		}

		case 'math-inline': {
			// Fractions de premier niveau en taille normale
			const typstMath =
				node.syntax === 'custom'
					? customInlineMathToTypst(
							node.expression,
							options.genericFunctions,
							options.language,
							options.capitalPairs
						)
					: convertLatexToTypstMath(
							markDisplayFractions(toLocaleDecimal(node.expression, options.language))
						);
			// DEBUG LOG: Keep for Typst debugging - logs each inline math conversion
			console.log('[typst-gen] math-inline:', { expression: node.expression, typstMath });

			// ============================================================================
			// IMPORTANT: Why we DON'T use #box[] for inline math
			// ============================================================================
			//
			// Problem: We wanted to use #box[$...$] to prevent line breaks within
			// inline math expressions. However, this causes baseline misalignment.
			//
			// Root cause: Known Typst bug #4796 - "Boxing an inline equation shifts
			// the baseline". When wrapping inline math in box(), Typst shifts the
			// baseline to the vertical center instead of preserving the equation's
			// natural baseline.
			//
			// See:
			// - https://github.com/typst/typst/issues/4796
			// - https://forum.typst.app/t/how-to-force-inline-equation-not-to-break-without-baseline-shift/5406
			// - https://github.com/typst/typst/discussions/4751
			//
			// Attempted solutions that DON'T work:
			// - #box[$...$]              → baseline shifts to center (bug)
			// - #box(baseline: 40%)[$...$] → manual value, not universal
			// - #box(baseline: 50%)[$...$] → still misaligned
			//
			// Current solution: No box wrapper. Typst handles baseline alignment
			// naturally like LaTeX does with $...$. The tradeoff is that very long
			// inline equations might break across lines, but this is rare and
			// acceptable (same behavior as LaTeX).
			//
			// Future: When Typst fixes bug #4796, we can reconsider using box().
			// ============================================================================
			const formula = node.bold ? boldFormula(typstMath) : `$${typstMath}$`;
			return wrapInlineDetail(wrapInlineColor(formula, node.color), node.detail);
		}

		case 'line-break':
			return node.hard ? ' \\\n' : '\n';

		default:
			return '';
	}
}

// ============================================================================
// HEADING GENERATION
// ============================================================================

/**
 * Generate heading node
 *
 * Maps markdown heading levels to Typst headings:
 * - # -> = Heading
 * - ## -> == Heading
 * - ### -> === Heading
 * - etc.
 *
 * @param node - Heading node
 * @param options - Generator options
 * @returns Typst heading
 */
function generateHeading(node: HeadingNode, options: ResolvedTypstTranspilerOptions): string {
	const content = generateInlines(node.children, options);

	const prefix = '='.repeat(node.level);

	return `${prefix} ${content}`;
}

// ============================================================================
// LIST GENERATION
// ============================================================================

/**
 * Numbering patterns by depth: 1) then a) then i). Same hierarchy as the
 * screen's default scheme (`1-a-i` in types/list-numbering).
 */
const ENUM_NUMBERING_PATTERNS = ['1)', 'a)', 'i)'];

/**
 * Get numbering pattern for a given enumerate depth
 */
function getNumberingPattern(depth: number): string {
	return ENUM_NUMBERING_PATTERNS[Math.min(depth - 1, ENUM_NUMBERING_PATTERNS.length - 1)];
}

/** Libellé du numéro `n` pour un motif `a)`, `1)` ou `i)` (comme `numbering` de Typst). */
function listLabel(pattern: string, n: number): string {
	if (pattern === '1)') return `${n})`;
	if (pattern === 'a)') {
		let label = '';
		for (let k = n; k > 0; k = Math.floor((k - 1) / 26)) {
			label = String.fromCharCode(97 + ((k - 1) % 26)) + label;
		}
		return `${label})`;
	}
	const romans: [number, string][] = [
		[1000, 'm'],
		[900, 'cm'],
		[500, 'd'],
		[400, 'cd'],
		[100, 'c'],
		[90, 'xc'],
		[50, 'l'],
		[40, 'xl'],
		[10, 'x'],
		[9, 'ix'],
		[5, 'v'],
		[4, 'iv'],
		[1, 'i']
	];
	let label = '';
	let k = n;
	for (const [value, symbol] of romans) {
		while (k >= value) {
			label += symbol;
			k -= value;
		}
	}
	return `${label})`;
}

/**
 * Numéro le plus large d'une liste (estimation typographique : m et w larges,
 * i et l étroits) — sa place est réservée pour tous les items, comme `enum`.
 */
function widestLabel(pattern: string, first: number, last: number): string {
	const width = (label: string) =>
		[...label].reduce((sum, ch) => sum + (/[mw]/.test(ch) ? 1.5 : /[il)]/.test(ch) ? 0.5 : 1), 0);
	let widest = listLabel(pattern, first);
	for (let n = first + 1; n <= last; n++) {
		const label = listLabel(pattern, n);
		if (width(label) > width(widest)) widest = label;
	}
	return widest;
}

/**
 * L'élément commence-t-il par une liste dont la première ligne est du texte
 * (« 3) a) … », à toute profondeur) ? Son numéro s'écrit alors dans cette ligne.
 */
function startsWithSubItemLine(item: ListItemNode): boolean {
	const first = item.children[0];
	if (first?.type !== 'list') return false;
	const subItem = first.items[0];
	return (
		subItem?.children[0]?.type === 'paragraph' || (!!subItem && startsWithSubItemLine(subItem))
	);
}

/**
 * Generate list node with depth tracking for proper numbering
 *
 * Uses numbered lists for ordered, bullet lists for unordered.
 * Ordered lists are numbered 1) a) i)
 *
 * @param node - List node
 * @param options - Generator options
 * @param enumerateDepth - Current enumerate depth (only increments for ordered lists)
 * @param afterItem - Posé à la fin de chaque élément (questions, `afterQuestion`)
 * @param outerNumbers - Numéros (et largeurs, en Typst) des éléments qui commencent par
 *   cette liste, écrits dans la première ligne de son premier élément
 * @returns Typst list
 */
function generateList(
	node: ListNode,
	options: ResolvedTypstTranspilerOptions,
	enumerateDepth: number = 0,
	afterItem?: (index: number) => string,
	stickyLast = false,
	chained = false,
	outerNumbers: string[] = []
): string {
	// Calculate new depth: only ordered lists increment enumerate depth
	const newDepth = node.ordered ? enumerateDepth + 1 : enumerateDepth;
	const startNumber = node.start ?? 1;

	// Numéro de chaque item : style de la profondeur et numéro de départ pour une liste
	// numérotée, puce sinon. Calculé par Typst (`numbering`), comme le faisait `enum`.
	const pattern = getNumberingPattern(newDepth);
	const widest = node.ordered
		? widestLabel(pattern, startNumber, startNumber + node.items.length - 1)
		: '•';
	const items = node.items.map((item: ListItemNode, index: number) => {
		const number = node.ordered ? `numbering("${pattern}", ${startNumber + index})` : '[•]';
		const outer = index === 0 ? outerNumbers : [];
		// Numéro confié au premier sous-élément, avec ceux déjà reçus
		const delegated = startsWithSubItemLine(item);
		const label = `${delegated ? '[]' : number}, w: "${widest}"`;
		const before = !delegated && outer.length > 0 ? `, avant: (${outer.join(', ')},)` : '';
		// Fin de l'élément, après ses sous-éléments (cadre de réponse d'une question)
		const after = afterItem?.(index) ?? '';
		// Le cadre n'est jamais séparé de ce qui le précède : élément d'un seul bloc,
		// insécable avec son cadre ; sinon son dernier bloc reste collé au cadre
		const unbreakable = after !== '' && item.children.length <= 1;
		// Premier paragraphe collé au bloc qui le suit : porté par `ubu-item`, avec le numéro
		const [first, second] = item.children;
		const head = keepsWithNext(first, second)
			? `, tete: [${generateParagraph(first as ParagraphNode, options)}]`
			: '';
		const rawContent = generateListItemContent(
			head ? { ...item, children: item.children.slice(1) } : item,
			options,
			newDepth,
			after !== '' && !unbreakable,
			head !== '',
			delegated ? [...outer, `(${number}, "${widest}")`] : []
		);
		// Élément qui commence par une chaîne (sous-question « 1) a) … », titre) : son
		// numéro est collé à elle, le marqueur de la chaîne passe donc devant l'élément.
		// Entre les deux, il partirait avec la chaîne et la décision de `ubu-colle()`
		// s'inverserait à chaque passage : mise en page qui ne converge pas (V385)
		const opensChain = rawContent.startsWith(`${TYPST_BREAK_MARKER}\n`);
		const itemContent = opensChain ? rawContent.slice(TYPST_BREAK_MARKER.length + 1) : rawContent;
		const content = after ? `${itemContent}\n${after}` : itemContent;
		// Item qui commence par un bloc (formule centrée, cercle…) : numéro à côté du bloc
		const helper =
			item.children[0] && item.children[0].type !== 'paragraph' ? 'ubu-item-bloc' : 'ubu-item';
		const sticky = stickyLast && index === node.items.length - 1;
		// Numéro et première phrase collés au bloc qui suit (`tete`) : marqueur de
		// coupure devant l'élément, sauf pour le premier d'une liste qui continue
		// une chaîne (liste collée au paragraphe qui l'introduit)
		const marker = (head !== '' || opensChain) && !(index === 0 && chained);
		return { helper, num: label + before + head, content, unbreakable, sticky, marker };
	});

	// `:colonnes N` : grille lue en lignes (a) b) / c) d)). `columns()` de Typst ne se
	// répartit pas dans une page déjà en deux colonnes.
	if (node.columns && node.columns > 1) {
		// Marqueurs de coupure hors des cellules (largeur de cellule, pas de colonne) :
		// un seul, avant la grille, si une cellule a un bloc collé en fin de page
		const cells = items.map(({ helper, num, content }) =>
			`${helper}(${num})[${content}]`.split(`${TYPST_BREAK_MARKER}\n`).join('')
		);
		const fractions = Array(node.columns).fill('1fr').join(', ');
		const grid = `#grid(columns: (${fractions}), column-gutter: 1em, row-gutter: 1.5em,\n  ${cells.join(',\n  ')}\n)`;
		const glued = cells.some((cell) => cell.includes('ubu-colle()') || cell.includes('tete: ['));
		const marker = glued && !chained ? `${TYPST_BREAK_MARKER}\n` : '';
		return marker + (stickyLast ? keepWithNext(grid) : grid);
	}

	return items
		.map(({ helper, num, content, unbreakable, sticky, marker }) => {
			const typst = `#${helper}(${num})[${content}]`;
			const before = marker ? `${TYPST_BREAK_MARKER}\n` : '';
			if (unbreakable)
				return `${before}#block(width: 100%, breakable: false${ITEM_SPACING})[${typst}]`;
			return before + (sticky ? keepWithNext(typst, ITEM_SPACING) : typst);
		})
		.join('\n');
}

/**
 * Generate content for a list item, handling nested lists and multiple blocks
 */
function generateListItemContent(
	item: ListItemNode,
	options: ResolvedTypstTranspilerOptions,
	currentDepth: number,
	stickyLast = false,
	afterHead = false,
	outerNumbers: string[] = []
): string {
	const blocks: string[] = [];

	for (let i = 0; i < item.children.length; i++) {
		const child = item.children[i];
		// Dernier bloc collé à ce qui suit l'élément (cadre de réponse)
		const sticky = stickyLast && i === item.children.length - 1;
		// Bloc qui continue une chaîne collée : après la tête de l'élément, un titre
		// ou un paragraphe collé à lui (pas de marqueur de coupure à lui)
		const previous = item.children[i - 1];
		const chained =
			i === 0 ? afterHead : previous.type === 'heading' || keepsWithNext(previous, child);

		if (child.type === 'heading' && !chained) blocks.push(TYPST_BREAK_MARKER);

		if (child.type === 'list') {
			// Nested list - generate with current depth
			const listContent = generateList(
				child,
				options,
				currentDepth,
				undefined,
				sticky,
				chained,
				i === 0 ? outerNumbers : []
			);
			// Add blank line before nested list if there's content before it
			if (blocks.length > 0) {
				blocks.push('\n' + listContent);
			} else {
				blocks.push(listContent);
			}
		} else {
			// Regular block (paragraph, math, etc.)
			const generated = generateBlock(child as BlockNode, options);
			const blockContent = sticky
				? keepWithNext(generated)
				: keepsWithNext(child, item.children[i + 1])
					? keepWithNextOnPage(generated, chained)
					: generated;

			// Add blank line between paragraphs to preserve line breaks
			if (i > 0 && item.children[i - 1].type !== 'list') {
				blocks.push('\n' + blockContent);
			} else {
				blocks.push(blockContent);
			}
		}
	}

	return blocks.join('\n');
}

// ============================================================================
// TABLE GENERATION
// ============================================================================

/**
 * Generate table node
 *
 * Uses Typst's table function with proper column alignment.
 *
 * @param node - Table node
 * @param options - Generator options
 * @returns Typst table
 */
function generateTable(node: TableNode, options: ResolvedTypstTranspilerOptions): string {
	if (node.transpose) {
		// Transposed table: transpose data, first column is bold (headers)
		// Number of output columns = 1 (header) + number of data rows
		const numCols = 1 + node.rows.length;
		// First column left-aligned, rest centered
		const alignments = ['left', ...Array(node.rows.length).fill('center')];

		// Transpose: each source column becomes an output row
		const rows: string[] = [];
		for (let col = 0; col < node.header.length; col++) {
			const cells: string[] = [
				// First cell: header in bold (may contain math like $z_i$)
				`[*${processTableCellContent(node.header[col].content, options.language, options.genericFunctions, options.capitalPairs)}*]`
			];
			// Data cells from each row (may contain math)
			for (const row of node.rows) {
				cells.push(
					`[${processTableCellContent(row[col]?.content || '', options.language, options.genericFunctions, options.capitalPairs)}]`
				);
			}
			rows.push(cells.join(', '));
		}

		return `#table(
  columns: ${numCols},
  align: (${alignments.join(', ')}),
  ${rows.join(',\n  ')}
)`;
	}

	if (node.cross) {
		// Cross table (double-entry): first row AND first column are headers
		const numCols = node.header.length;

		// Map alignments (default to center for cross tables)
		const alignments = node.alignments.map((align: string) => {
			switch (align) {
				case 'center':
					return 'center';
				case 'right':
					return 'right';
				default:
					return 'left';
			}
		});

		// Build header cells with conditional fill for corner cell
		// Corner cell: header styling only if non-empty
		const headerCells = node.header
			.map((cell: { content: string }, index: number) => {
				const content = processTableCellContent(
					cell.content,
					options.language,
					options.genericFunctions,
					options.capitalPairs
				);
				if (index === 0) {
					// Corner cell: bold only if has content
					return content.trim() ? `[*${content}*]` : `[${content}]`;
				}
				return `[*${content}*]`;
			})
			.join(', ');

		// Build body rows with first cell bold (row header)
		const bodyRows = node.rows
			.map((row: { content: string }[]) =>
				row
					.map((cell: { content: string }, cellIndex: number) => {
						const content = processTableCellContent(
							cell.content,
							options.language,
							options.genericFunctions,
							options.capitalPairs
						);
						return cellIndex === 0 ? `[*${content}*]` : `[${content}]`;
					})
					.join(', ')
			)
			.join(',\n  ');

		// Use fill parameter to style headers with background
		// First row and first column get muted background
		return `#table(
  columns: ${numCols},
  align: (${alignments.join(', ')}),
  fill: (x, y) => if x == 0 or y == 0 { luma(240) } else { none },
  table.header(${headerCells}),
  ${bodyRows}
)`;
	}

	// Standard vertical table
	const numCols = node.header.length;

	// Map alignments
	const alignments = node.alignments.map((align: string) => {
		switch (align) {
			case 'center':
				return 'center';
			case 'right':
				return 'right';
			default:
				return 'left';
		}
	});

	// Build header cells (may contain math like $z_i$)
	const headerCells = node.header
		.map(
			(cell: { content: string }) =>
				`[*${processTableCellContent(cell.content, options.language, options.genericFunctions, options.capitalPairs)}*]`
		)
		.join(', ');

	// Build body rows (may contain math)
	const bodyRows = node.rows
		.map((row: { content: string }[]) =>
			row
				.map(
					(cell: { content: string }) =>
						`[${processTableCellContent(cell.content, options.language, options.genericFunctions, options.capitalPairs)}]`
				)
				.join(', ')
		)
		.join(',\n  ');

	return `#table(
  columns: ${numCols},
  align: (${alignments.join(', ')}),
  table.header(${headerCells}),
  ${bodyRows}
)`;
}

// ============================================================================
// MATH GENERATION
// ============================================================================

/**
 * `trim()` qui respecte l'espace de contrôle LaTeX `\ ` : une cellule
 * `x \iff\ ` découpée sur `&` puis rognée finissait par un `\` orphelin, qui
 * échappait en Typst le délimiteur suivant (`<=>\$`, `display(x\)`) →
 * « unclosed delimiter », TOUTE la fiche échouait. Un nombre impair de `\` en
 * fin de chaîne garde donc une espace.
 */
function trimLatex(text: string): string {
	const start = text.trimStart();
	const end = start.trimEnd();
	if (end.length === start.length) return end;
	const backslashes = end.match(/\\+$/)?.[0].length ?? 0;
	return backslashes % 2 === 1 ? `${end} ` : end;
}

/** Cellules d'une ligne d'alignement : `&` non échappé (`\&` est une esperluette). */
function splitAlignCells(row: string): string[] {
	return row.split(/(?<!\\)&/).map(trimLatex);
}

/**
 * Pattern to match alignment symbols in LaTeX align environments.
 * Matches: \Rightarrow, \Leftrightarrow, =, <, >, \leq, \geq, \neq, etc.
 */
// `(?![a-zA-Z])` : la commande doit finir là — sans quoi `\\left(` était lu `\\le` (≤)
// suivi de « ft(… », et `\\leqslant` comme `\\leq` suivi de « slant ».
// Les autres relations (`\\approx`, `\\in`…) : sans elles, la ligne passait par la grille à
// deux colonnes (V405).
const ALIGNMENT_SYMBOL_PATTERN =
	/^(\\(Rightarrow|Leftarrow|Leftrightarrow|Longrightarrow|Longleftarrow|Longleftrightarrow|iff|implies|impliedby|leq|geq|leqslant|geqslant|neq|ne|lt|gt|le|ge|approx|simeq|sim|equiv|in|notin|subseteq|subset|supseteq|supset|perp|parallel)(?![a-zA-Z])|[=<>])/;

/**
 * Signe SEUL laissé en blanc en tête de ligne (`&\phantom{=}+2`, `&\phantom{={}}+2`) : il
 * occupe la colonne des signes. Un membre entier (`\phantom{=c+d}`) l'élargirait pour toutes
 * les lignes : il reste dans le membre de droite.
 */
const PHANTOM_SYMBOL_PATTERN = new RegExp(
	String.raw`^\\h?phantom\s*\{(?:\{\}|\s)*${ALIGNMENT_SYMBOL_PATTERN.source.slice(1)}(?:\{\}|\\[ ,:;]|\s)*\}`
);

/** Opérateurs dont la taille dépend du style (petits au fil du texte, grands en formule centrée) */
const BIG_OPERATOR = /\\(?:i{0,2}int|oint|sum|prod|bigcup|bigcap|lim|max|min|sup|inf)(?![a-zA-Z])/;

/**
 * Contenu d'une cellule d'`align*`, composé comme une formule centrée (V391, V394, V405) :
 * la cellule d'une grille est une formule du texte, où Typst réduit fractions, binômes et
 * grands opérateurs. Vide → cellule vide.
 */
function alignCell(latex: string, before = ''): string {
	if (!latex) return '[]';
	const typstMath = convertLatexToTypstMath(
		(BIG_OPERATOR.test(latex) ? '\\displaystyle ' : '') + markDisplayFractions(latex, 'align')
	);
	return `[${before}$${typstMath}$]`;
}

/**
 * Generate math block node
 *
 * Uses $ ... $ with display modifier for block math.
 * For aligned equations (align, aligned, etc.), uses a grid for proper alignment.
 *
 * @param node - Math block node
 * @param options - Generator options (fonctions déclarées de l'exercice)
 * @returns Typst math block
 */
function generateMathBlock(node: MathBlockNode, options: ResolvedTypstTranspilerOptions): string {
	const latex =
		node.syntax === 'custom'
			? expressionToRawLatex(
					node.expression,
					'custom',
					options.genericFunctions,
					options.language,
					options.capitalPairs
				)
			: toLocaleDecimal(node.expression, options.language);

	// Formule réduite à un environnement d'alignement → grille. Seulement si elle ne
	// contient RIEN d'autre : ce qui entoure l'environnement (`S = \left\{ … \right.` d'un
	// système) était jeté avec la grille, et l'accolade disparaissait du PDF.
	const alignMatch = latex.match(
		/^\s*\\begin\s*\{(align|aligned)\*?\}([\s\S]*?)\\end\s*\{\1\*?\}\s*$/
	);

	if (alignMatch && !/\\begin\s*\{align/.test(alignMatch[2])) {
		return generateAlignedEquation(alignMatch[2]);
	}

	// Calcul centré de l'éditeur (`array{rcl}` : gauche, relation, droite) → la même
	// grille, dont la colonne de la relation est déjà centrée. La 2e colonne y EST la
	// relation, quelle qu'elle soit (`\approx`, `\subset`…) : prise telle quelle.
	const centreMatch = latex.match(
		/^\s*\\begin\s*\{array\}\s*\{\s*rcl\s*\}([\s\S]*)\\end\s*\{array\}\s*$/
	);

	if (centreMatch && !/\\begin\s*\{array\}/.test(centreMatch[1])) {
		return generateAlignedEquation(centreMatch[1], true);
	}

	// Convert LaTeX math to Typst math syntax
	const typstMath = convertLatexToTypstMath(markDisplayFractions(latex, 'block'));
	// DEBUG LOG: Keep for Typst debugging - logs each block math conversion
	console.log('[typst-gen] math-block:', { latex, typstMath });

	// Display math ($ with space) is centered by default in Typst.
	// Do NOT wrap in #align(center)[...] — the content block brackets [...]
	// confuse the parser when math contains ] (e.g., from \left[...\right])
	return `$ ${typstMath} $`;
}

/**
 * Generate aligned equation using Typst grid for proper alignment
 *
 * Detects implication/equivalence chains and generates a 4-column grid:
 * - Column 1: Initial expression (only first row), right-aligned
 * - Column 2: Logical symbol (⇒, ⇔, etc.), centered
 * - Column 3: Result expression, left-aligned
 * - Column 4: Explanatory text, left-aligned
 *
 * @param content - Content inside \begin{align}...\end{align}
 * @param relationEnColonne - calcul centré (`array{rcl}`) : la 2e cellule de chaque
 *   ligne est la relation, sans la reconnaître par motif
 * @returns Typst grid structure
 */
function generateAlignedEquation(content: string, relationEnColonne = false): string {
	// Protect nested environments (cases, matrix, etc.) before splitting by \\
	// These environments contain \\ that should NOT be treated as row separators
	const nestedEnvs: string[] = [];
	const protectedContent = content.replace(
		/\\begin\s*\{(cases|matrix|pmatrix|bmatrix|vmatrix|Vmatrix|array)\}[\s\S]*?\\end\s*\{\1\}/g,
		(match) => {
			nestedEnvs.push(match);
			return `__NESTED_ENV_${nestedEnvs.length - 1}__`;
		}
	);

	// Split by \\ to get rows
	const rows = protectedContent
		.split(/\\\\/)
		// Écart entre deux lignes (`\\[6pt]` du calcul centré) : la grille a le sien
		.map((row) => row.replace(MOTIF_ECART, ''))
		.map(trimLatex)
		.filter((row) => row.length > 0)
		// Restore nested environments
		.map((row) => row.replace(/__NESTED_ENV_(\d+)__/g, (_, idx) => nestedEnvs[parseInt(idx)]));

	if (rows.length === 0) {
		return '';
	}

	// Check if this uses alignment symbols (implications, equivalences, equations, inequations)
	const hasAlignmentSymbol = rows.some((row) => {
		const parts = splitAlignCells(row);
		if (relationEnColonne && parts.length >= 3 && parts[1] !== '') return true;
		if (parts.length >= 2) {
			const rightPart = parts[1];
			return ALIGNMENT_SYMBOL_PATTERN.test(rightPart);
		}
		return false;
	});

	if (hasAlignmentSymbol) {
		return generateAlignedGrid(rows, relationEnColonne);
	}

	// Fallback to simple 2-column grid for other align environments
	return generateSimpleAlignGrid(rows);
}

/**
 * Generate the grid of aligned equations (implications, equivalences, equations, inequations):
 * three columns per equality (left, relation, right), then one for the explanatory text.
 */
function generateAlignedGrid(rows: string[], relationEnColonne = false): string {
	// Deux égalités par ligne (`a &= 1 & b &= 2`, V381) : la 2e et la 4e cellule commencent
	// par une relation, la 2e suivie de son membre. Sinon les `&` suivants (`a &\iff& b`,
	// `a &=& b &=& c`) sont de simples points d'alignement.
	const cellsByRow = rows.map(splitAlignCells);
	const severalEqualities =
		!relationEnColonne &&
		cellsByRow.some(
			(cells) =>
				ALIGNMENT_SYMBOL_PATTERN.test(cells[3] ?? '') &&
				trimLatex(cells[1].replace(ALIGNMENT_SYMBOL_PATTERN, '')) !== ''
		);
	const pairCount = severalEqualities
		? Math.max(...cellsByRow.map((cells) => Math.ceil(cells.length / 2)))
		: 1;

	const gridRows = cellsByRow.map((cells) => {
		const columns: string[] = [];
		let explanation = '[]';
		for (let pair = 0; pair < pairCount; pair++) {
			const parts = severalEqualities ? cells.slice(2 * pair, 2 * pair + 2) : cells;
			const row = alignedRow(parts, relationEnColonne, pair > 0 ? '#h(2em)' : '');
			columns.push(...row.columns);
			if (row.explanation !== '[]') explanation = row.explanation;
		}
		return `  (${[...columns, explanation].join(', ')})`;
	});

	return centeredCalculation(`#ubu-grille(${3 * pairCount + 1},\n${gridRows.join(',\n')}\n)`);
}

/**
 * Une égalité d'une ligne d'alignement → ses trois cellules (gauche, relation, droite) et son
 * texte d'explication (`\quad \text{car …}`).
 *
 * @param before - Typst écrit devant le membre de gauche (écart avec l'égalité précédente)
 */
function alignedRow(
	parts: string[],
	relationEnColonne: boolean,
	before: string
): { columns: string[]; explanation: string } {
	// Calcul centré de l'éditeur (`array{rcl}`) : formules du texte, seules les `\dfrac` y
	// sont en taille normale, comme à l'écran
	const cell = (latex: string, prefix = ''): string => {
		if (!relationEnColonne) return alignCell(latex, prefix);
		return latex ? `[${prefix}$${convertLatexToTypstMath(markDisplayFractions(latex))}$]` : '[]';
	};

	// No alignment point - put everything in the right column (pas aussi à gauche :
	// l'expression était écrite deux fois sur une première ligne sans `&`)
	if (parts.length < 2) {
		return { columns: ['[]', '[]', cell(parts[0] ?? '', before)], explanation: '[]' };
	}

	// `&` suivants (`a &\iff& b`) : simples points d'alignement, pas de cellule en plus
	const rightPart = trimLatex(parts.slice(1).join(' '));
	// Extract alignment symbol (=, <, >, \Rightarrow, \leq, etc.)
	const symbolMatch =
		rightPart.match(ALIGNMENT_SYMBOL_PATTERN) ?? rightPart.match(PHANTOM_SYMBOL_PATTERN);
	let symbol = '';
	let restOfRight = rightPart;
	if (relationEnColonne && parts.length >= 3) {
		// Calcul centré : la 2e cellule est la relation, telle quelle
		symbol = parts[1];
		restOfRight = trimLatex(parts.slice(2).join(' '));
	} else if (symbolMatch) {
		symbol = symbolMatch[0];
		restOfRight = trimLatex(rightPart.slice(symbol.length));
	}

	// Explanatory text, after the first \quad or \qquad
	const quadIndex = restOfRight.search(/\\q?quad/);
	const right = quadIndex === -1 ? restOfRight : trimLatex(restOfRight.slice(0, quadIndex));
	const text =
		quadIndex === -1 ? '' : trimLatex(restOfRight.slice(quadIndex)).replace(/^\\q?quad\s*/, '');

	return {
		// Membre de gauche de CHAQUE ligne (vide pour une continuation `&=`)
		columns: [
			cell(parts[0], before),
			symbol ? `[$${convertLatexToTypstMath(symbol)}$]` : '[]',
			cell(right)
		],
		// Left padding with #h(1em) for visual separation
		explanation: text ? `[#h(1em)$${convertLatexToTypstMath(text)}$]` : '[]'
	};
}

/**
 * Generate simple 2-column grid for align environments without alignment symbols
 */
function generateSimpleAlignGrid(rows: string[]): string {
	const gridRows = rows.map((row) => {
		const parts = splitAlignCells(row);
		// Virgule finale : `(x)` est une parenthèse pour Typst, `(x,)` une liste d'un élément
		return parts.length >= 2
			? `  (${alignCell(parts[0])}, ${alignCell(parts.slice(1).join(' '))})`
			: `  (${alignCell(parts[0])},)`;
	});
	return centeredCalculation(`#ubu-grille(2,\n${gridRows.join(',\n')}\n)`);
}

/**
 * Calcul sur plusieurs lignes, centré, jamais coupé entre deux colonnes ou pages (V400).
 * `ubu-calcul` (en-tête de lisibilité) le mesure : trop haut, il se coupe comme avant.
 */
function centeredCalculation(grid: string): string {
	return `#align(center)[#ubu-calcul[${grid}]]`;
}

// ============================================================================
// IMAGE GENERATION
// ============================================================================

/**
 * Generate image node with full multi-format sizing support
 *
 * Supports:
 * - sizeClass: Semantic sizes (inline, small, medium, large, full)
 * - widthPercent: Explicit percentage width (0-100)
 * - alignment: left, center, right positioning
 * - caption: Wraps in #figure() with caption
 *
 * Output formats:
 * - Inline image: #box(height: 1em)[#image("path")]
 * - Block without caption: #align(center)[#image("path", width: 50%)]
 * - Block with caption: #figure(image("path", width: 50%), caption: [caption])
 *
 * @param node - Image node with optional sizing attributes
 * @param options - Generator options
 * @returns Typst image command with proper formatting
 *
 * @example Basic image
 * ```typescript
 * transpileImage({ type: 'image', src: 'fig.png' }, options);
 * // #align(center)[#image("fig.png", width: 50%)]
 * ```
 *
 * @example Image with caption
 * ```typescript
 * transpileImage({ type: 'image', src: 'fig.png', caption: 'Figure 1' }, options);
 * // #figure(image("fig.png", width: 50%), caption: [Figure 1])
 * ```
 *
 * @example Inline image
 * ```typescript
 * transpileImage({ type: 'image', src: 'icon.png', sizeClass: 'inline' }, options);
 * // #box(height: 1em)[#image("icon.png")]
 * ```
 */
export function transpileImage(node: ImageNode, options: ResolvedTypstTranspilerOptions): string {
	const isInline = node.sizeClass === 'inline';

	// Handle external URLs: use virtual paths for Typst WASM compatibility
	// The caller must fetch these images and map them to the virtual file system
	if (checkExternalUrl(node.src)) {
		// Track this URL so caller knows which images to fetch
		trackExternalImage(node.src);

		// Convert to virtual path
		const virtualPath = urlToVirtualPath(node.src);

		// Get dimensions from the service
		const dimensions = getDimensionsForFormat(node, 'typst');

		// Build the image command with virtual path
		const imageCommand = buildImageCommand(node, virtualPath, dimensions, isInline);

		// Inline images: wrap in box for text alignment
		if (isInline) {
			return `#box(height: 1em)[#image("${virtualPath}")]`;
		}

		// Images with caption: use figure function
		if (node.caption) {
			return buildFigure(node, virtualPath, dimensions);
		}

		// Block images without caption: use alignment wrapper
		return buildAlignedImage(node, imageCommand);
	}

	// Local images: use resolved path
	const imagePath = resolveImagePath(node.src, options.imageBasePath);

	// Get dimensions from the service
	const dimensions = getDimensionsForFormat(node, 'typst');

	// Build the image command
	const imageCommand = buildImageCommand(node, imagePath, dimensions, isInline);

	// Inline images: wrap in box for text alignment
	if (isInline) {
		return `#box(height: 1em)[#image("${imagePath}")]`;
	}

	// Images with caption: use figure function
	if (node.caption) {
		return buildFigure(node, imagePath, dimensions);
	}

	// Block images without caption: use alignment wrapper
	return buildAlignedImage(node, imageCommand);
}

/**
 * Build the image command with width options
 *
 * @param node - Image node for aspect ratio checks
 * @param imagePath - Resolved image path
 * @param dimensions - Computed dimensions from service
 * @param isInline - Whether this is an inline image
 * @returns Image command string
 */
function buildImageCommand(
	node: ImageNode,
	imagePath: string,
	dimensions: { width: string; height?: string },
	isInline: boolean
): string {
	if (isInline) {
		return `#image("${imagePath}")`;
	}

	const opts: string[] = [];

	// Add width
	opts.push(`width: ${dimensions.width}`);

	// Handle extreme aspect ratios to prevent overflow
	if (node.originalWidth && node.originalHeight) {
		const aspectRatio = node.originalWidth / node.originalHeight;

		// Very wide images (panoramic, >3:1): add max height
		if (aspectRatio > 3) {
			opts.push('height: auto');
		}
		// Very tall images (<1:3): constrain width further
		else if (aspectRatio < 0.33) {
			// Override width for very tall images
			opts[0] = 'width: 50%';
		}
	}

	return `#image("${imagePath}", ${opts.join(', ')})`;
}

/**
 * Build a figure with caption
 *
 * @param node - Image node with caption
 * @param imagePath - Resolved image path
 * @param dimensions - Computed dimensions
 * @returns Complete figure command
 */
function buildFigure(node: ImageNode, imagePath: string, dimensions: { width: string }): string {
	const caption = escapeTypstBrackets(node.caption || '');

	// Build image options
	const imageOpts: string[] = [`width: ${dimensions.width}`];

	// Handle extreme aspect ratios
	if (node.originalWidth && node.originalHeight) {
		const aspectRatio = node.originalWidth / node.originalHeight;
		if (aspectRatio < 0.33) {
			imageOpts[0] = 'width: 50%';
		}
	}

	return `#figure(
  image("${imagePath}", ${imageOpts.join(', ')}),
  caption: [${caption}]
)`;
}

/**
 * Build an aligned image block without figure
 *
 * @param node - Image node
 * @param imageCommand - The #image() command
 * @returns Aligned image block
 */
function buildAlignedImage(node: ImageNode, imageCommand: string): string {
	const alignment = node.alignment || 'center';
	return `#align(${alignment})[${imageCommand}]`;
}

// ============================================================================
// BLOCKQUOTE GENERATION
// ============================================================================

/**
 * Generate blockquote node
 *
 * Uses Typst's #quote block with block: true for block quotes.
 *
 * @param node - Blockquote node
 * @param options - Generator options
 * @returns Typst quote block
 */
function generateBlockquote(node: BlockquoteNode, options: ResolvedTypstTranspilerOptions): string {
	const content = node.children.map((child) => generateBlock(child, options)).join('\n\n');

	if (node.callout) return generateCallout(node.callout, content, options.language);
	return `#quote(block: true)[${content}]`;
}

// ============================================================================
// DÉTAILS D'UNE CORRECTION (ADR 0017, D8)
// ============================================================================

/**
 * Couleurs pensées pour l'impression : le bord et le titre portent
 * l'information (une photocopie en noir et blanc reste lisible), le fond pâle
 * n'est qu'un plus. Teintes des tokens de l'écran (`detail-styles.ts`).
 */
const CALLOUT_STYLE: Record<CalloutKind, { border: string; fill: string }> = {
	method: { border: '#0369a1', fill: '#f0f9ff' },
	reminder: { border: '#7c3aed', fill: '#f5f3ff' },
	warning: { border: '#c2410c', fill: '#fff7ed' }
};

/** Fond d'un détail en ligne (le calcul, lui, s'écrit en gris) */
const INLINE_DETAIL_FILL: Record<CalloutKind, string> = {
	method: '#e0f2fe',
	reminder: '#ede9fe',
	warning: '#ffedd5'
};

const CALCULATION_GRAY = '#6b7280';

/**
 * Encadré `> [!méthode|rappel|attention]` : bord gauche, fond pâle, titre dans
 * la langue du document. Le rappel, en marge à l'écran sur grand écran, reste
 * ici à sa place (la marge d'une fiche sert à la mise en page), en plus petit.
 */
function generateCallout(kind: CalloutKind, content: string, language?: string): string {
	const { border, fill } = CALLOUT_STYLE[kind];
	const body = kind === 'reminder' ? `#text(size: 0.92em)[${content}]` : content;
	return [
		`#block(width: 100%, inset: (left: 8pt, rest: 5pt), radius: 2pt, fill: rgb("${fill}"), stroke: (left: 2.5pt + rgb("${border}")))[`,
		`#text(weight: "bold", fill: rgb("${border}"))[${detailKindLabel(kind, language)}] \\`,
		body,
		']'
	].join('\n');
}

/**
 * Détail en ligne `[…]{.type}` : calcul en gris, les autres sur fond teinté.
 * `;` final : sans lui, un `(`, `[` ou `.lettre` collé après serait lu par
 * Typst comme la suite de l'appel, et toute la fiche échouerait (revue du
 * 2026-10-11, compilateur de la prod). Typst consomme le `;`.
 */
/**
 * Texte coloré `[…]{.orange}` (ADR 0042) : la variante claire du nom, celle des
 * figures au PDF. Seul un nom de la palette arrive ici, jamais une chaîne d'auteur.
 */
function wrapInlineColor(content: string, color: NamedColor | undefined): string {
	if (!color) return content;
	return `#text(fill: ${namedColorTypst(color)})[${content}];`;
}

/**
 * Formule écrite dans du gras (V401). Le `*…*` de Typst ne touche pas une formule : la
 * règle choisit la police mathématique grasse (New Computer Modern, Chiphre Math), signes
 * compris ; `math.bold` met lettres et chiffres en gras quand la police n'en a pas (Luciole
 * Math, repli sans la police grasse). `;` final : voir `wrapInlineDetail`.
 */
function boldFormula(typstMath: string): string {
	return `#{ show math.equation: set text(weight: "bold"); math.bold($${typstMath}$) };`;
}

function wrapInlineDetail(content: string, kind: DetailKind | undefined): string {
	if (!kind) return content;
	if (kind === 'calculation') return `#text(fill: rgb("${CALCULATION_GRAY}"))[${content}];`;
	return `#highlight(fill: rgb("${INLINE_DETAIL_FILL[kind]}"))[${content}];`;
}

// ============================================================================
// CODE BLOCK GENERATION
// ============================================================================

/**
 * Generate code block node
 *
 * Typst raw block ; une ligne trop large est repliée en retrait (`ubu-code`, V382).
 *
 * @param node - Code block node
 * @returns Typst raw block
 */
function generateCodeBlock(node: CodeBlockNode): string {
	// Don't include language to avoid syntax highlighting in PDF output
	// Unescape markdown escape sequences (handles multiple levels like \\*)
	const cleanedCode = unescapeMarkdown(node.code);
	return codeBlockTypst(cleanedCode);
}

// ============================================================================
// LATEX TO TYPST MATH CONVERSION
// ============================================================================

/**
 * Find the matching closing brace for an opening brace at the given position.
 * Handles nested braces properly.
 *
 * @param str - The string to search in
 * @param openPos - Position of the opening brace
 * @returns Position of the matching closing brace, or -1 if not found
 */
function findMatchingBrace(str: string, openPos: number): number {
	if (str[openPos] !== '{') return -1;
	let depth = 1;
	let i = openPos + 1;
	while (i < str.length && depth > 0) {
		if (str[i] === '{') depth++;
		else if (str[i] === '}') depth--;
		i++;
	}
	return depth === 0 ? i - 1 : -1;
}

/**
 * Convert a LaTeX command with one braced argument to a Typst function
 * Handles nested braces properly
 *
 * @param str - Input string
 * @param latexCmd - LaTeX command without backslash (e.g., "mathcal")
 * @param typstFunc - Typst function name (e.g., "cal")
 * @param options.decimalCommas - virgules nues de premier niveau = virgules décimales
 *   (`\sqrt{1,44}` : `sqrt(1,44)` recevait deux arguments)
 * @returns String with command converted
 */
function convertLatexOneArgCommand(
	str: string,
	latexCmd: string,
	typstFunc: string,
	options?: { decimalCommas?: boolean }
): string {
	let result = str;

	// First, handle \command{...} syntax (with braces)
	const bracePattern = new RegExp(`\\\\${latexCmd}\\s*\\{`, 'g');
	let match;

	let changed = true;
	while (changed) {
		changed = false;
		bracePattern.lastIndex = 0;

		while ((match = bracePattern.exec(result)) !== null) {
			const startIndex = match.index;
			const openBraceIndex = match.index + match[0].length - 1;

			// Find matching closing brace
			const closeIndex = findMatchingBrace(result, openBraceIndex);
			if (closeIndex === -1) continue;

			const rawContent = result.slice(openBraceIndex + 1, closeIndex);
			const content = options?.decimalCommas ? protectTopLevelCommas(rawContent) : rawContent;

			// Replace the whole \command{...} with func(...). Collé derrière un nom
			// (`\lambda\vec{u}`, `k\vec{u}`), on sépare : sinon `lambdaarrow`, variable
			// inconnue qui fait échouer tout le PDF.
			const needsSpace = startIndex > 0 && /[a-zA-Z]/.test(result[startIndex - 1]);
			const replacement = `${needsSpace ? ' ' : ''}${typstFunc}(${content})`;
			result = result.slice(0, startIndex) + replacement + result.slice(closeIndex + 1);

			changed = true;
			bracePattern.lastIndex = 0;
			break;
		}
	}

	// Second, handle \command X syntax (space + single character, no braces)
	// This is valid LaTeX syntax for single-character arguments
	// Match: \mathcal followed by space(s) then a single letter (not followed by another letter)
	const spacePattern = new RegExp(`\\\\${latexCmd}\\s+([A-Za-z])(?![A-Za-z])`, 'g');
	result = result.replace(spacePattern, `${typstFunc}($1)`);

	return result;
}

/**
 * Convert LaTeX \underbrace{content}_{label} or \overbrace{content}^{label}
 * to Typst underbrace(content, label) or overbrace(content, label)
 *
 * Uses balanced brace matching for nested content.
 *
 * @param str - Input string
 * @param cmd - LaTeX command name ('underbrace' or 'overbrace')
 * @param labelChar - The character before the label brace ('_' or '^')
 * @returns String with commands converted
 */
function convertUnderbrace(str: string, cmd: string, labelChar: string): string {
	let result = str;
	const pattern = new RegExp(`\\\\${cmd}\\s*\\{`, 'g');

	let changed = true;
	while (changed) {
		changed = false;
		pattern.lastIndex = 0;

		let match;
		while ((match = pattern.exec(result)) !== null) {
			const startIndex = match.index;
			const openBraceIndex = match.index + match[0].length - 1;

			// Find matching closing brace for content
			const closeIndex = findMatchingBrace(result, openBraceIndex);
			if (closeIndex === -1) continue;

			const content = result.slice(openBraceIndex + 1, closeIndex);

			// Check for label: _{ or ^{ after the closing brace
			const afterContent = result.slice(closeIndex + 1);
			const labelMatch = afterContent.match(new RegExp(`^\\s*\\${labelChar}\\s*\\{`));

			let label = '';
			let endIndex = closeIndex + 1;

			if (labelMatch) {
				const labelOpenIndex = closeIndex + 1 + labelMatch[0].length - 1;
				const labelCloseIndex = findMatchingBrace(result, labelOpenIndex);
				if (labelCloseIndex !== -1) {
					label = result.slice(labelOpenIndex + 1, labelCloseIndex);
					endIndex = labelCloseIndex + 1;
				}
			}

			const replacement = label ? `${cmd}(${content}, ${label})` : `${cmd}(${content})`;
			result = result.slice(0, startIndex) + replacement + result.slice(endIndex);

			changed = true;
			pattern.lastIndex = 0;
			break;
		}
	}

	return result;
}

/**
 * Convert LaTeX \textcolor{color}{content} to Typst text(fill: color, content)
 *
 * In Typst math mode, colored text/math can be done with:
 * text(fill: red, content) where content can be math or text
 *
 * @param str - Input string containing \textcolor commands
 * @returns String with \textcolor commands converted
 */
function convertTextcolorCommand(str: string): string {
	let result = str;
	const pattern = /\\textcolor\s*\{/g;
	let match;

	let changed = true;
	while (changed) {
		changed = false;
		pattern.lastIndex = 0;

		while ((match = pattern.exec(result)) !== null) {
			const startIndex = match.index;
			const colorOpenBrace = match.index + match[0].length - 1;

			// Find closing brace for color argument
			const colorCloseIndex = findMatchingBrace(result, colorOpenBrace);
			if (colorCloseIndex === -1) continue;

			const rawColor = result.slice(colorOpenBrace + 1, colorCloseIndex).trim();
			// Couleur hexadécimale (`{{color:primary.0}}` → `#FF5722`) : `fill: #FF5722` ne compile
			// pas en Typst, une seule erreur fait échouer tout le PDF. Toute autre forme qu'un nom
			// de couleur (`red`, `blue.darken`) est recopiée dans du code Typst : `red)#panic(1)//`
			// y était évalué (T38). Elle laisse le contenu en noir.
			const color = /^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})$/.test(rawColor)
				? `rgb("${rawColor}")`
				: /^[a-zA-Z]+(?:\.[a-zA-Z]+)?$/.test(rawColor)
					? rawColor
					: 'black';

			// Look for the second argument (content) immediately after
			const afterColor = result.slice(colorCloseIndex + 1);
			const contentMatch = afterColor.match(/^\s*\{/);
			if (!contentMatch) continue;

			const contentOpenBrace =
				colorCloseIndex + 1 + contentMatch.index! + contentMatch[0].length - 1;
			const contentCloseIndex = findMatchingBrace(result, contentOpenBrace);
			if (contentCloseIndex === -1) continue;

			const content = result.slice(contentOpenBrace + 1, contentCloseIndex);

			// Convert to Typst: text(fill: color, content)
			// Note: In Typst math, we need to use the hash prefix to call content-mode functions
			// Use placeholders for [ ] to protect them from the catch-all bracket replacement
			// Contenu entre `$…$` : on est en math, un bloc `[…]` seul serait du TEXTE (une
			// fraction s'imprimait « display(frac(1, 2)) »)
			const replacement = `#text(fill: ${color})<<<CONTENT_L>>>$${content}$<<<CONTENT_R>>>`;
			result = result.slice(0, startIndex) + replacement + result.slice(contentCloseIndex + 1);

			changed = true;
			pattern.lastIndex = 0;
			break;
		}
	}

	return result;
}

/**
 * `\boxed{…}` → `#box(stroke: 0.5pt, inset: 2pt)[$…$]`, formule encadrée ; `\phantom{…}` →
 * `#hide[$…$]`. `typstCall` : l'appel Typst écrit devant le contenu. Comme pour `\textcolor`, le contenu reste en place (converti par la suite de la conversion) entre
 * deux marqueurs de crochets, restitués en fin de conversion.
 */
function convertContentCommand(str: string, latexCmd: string, typstCall: string): string {
	let result = str;
	const pattern = new RegExp(`\\\\${latexCmd}\\s*\\{`);
	let match;
	while ((match = pattern.exec(result)) !== null) {
		const openBrace = match.index + match[0].length - 1;
		const closeBrace = findMatchingBrace(result, openBrace);
		if (closeBrace === -1) break;
		const content = result.slice(openBrace + 1, closeBrace);
		const before = /[A-Za-z0-9]/.test(result[match.index - 1] ?? '') ? ' ' : '';
		const replacement = `${before}${typstCall}<<<CONTENT_L>>>$${content}$<<<CONTENT_R>>>`;
		result = result.slice(0, match.index) + replacement + result.slice(closeBrace + 1);
	}
	return result;
}

/**
 * `\underset{a}{b}` → `limits(b)_{a}`, `\overset{a}{b}` → `limits(b)^{a}` : les accolades
 * de l'indice sont converties plus loin avec les autres. Sortaient en « "underset" ».
 */
function convertStackedCommand(str: string, latexCmd: string, operator: '_' | '^'): string {
	let result = str;
	const pattern = new RegExp(`\\\\${latexCmd}(?![a-zA-Z])`);
	let match;
	while ((match = pattern.exec(result)) !== null) {
		const script = readLatexArgument(result, match.index + match[0].length);
		const base = script && readLatexArgument(result, script.end);
		if (!script || !base) break;
		const before = /[A-Za-z0-9]/.test(result[match.index - 1] ?? '') ? ' ' : '';
		const replacement = `${before}limits(${base.content})${operator}{${script.content}}`;
		result = result.slice(0, match.index) + replacement + result.slice(base.end);
	}
	return result;
}

/**
 * Texte d'un `\text{…}` (sans ses formules `$…$`) → chaîne Typst entre guillemets.
 *
 * Seules les commandes de TEXTE sont converties : espaces (`\,` `\;` `\:` `\ ` `~`
 * `\quad`) → espace, `\%` `\{` `\}` `\$` `\&` `\_` `\#` → le caractère, `{,}` → virgule,
 * accolades de groupe effacées, `\ldots` → points de suspension ; une commande inconnue
 * garde son nom. `"` et `\` sont échappés pour la chaîne Typst.
 */
function latexTextToTypstString(text: string): string {
	const result = text
		// Virgule décimale `\{,\}` ou `{,}` avant les accolades échappées
		.replace(/\\\{,\\\}|\{,\}/g, ',')
		// Accolades échappées : mises de côté le temps d'effacer les accolades de groupe
		.replace(/\\\{/g, '\u0001')
		.replace(/\\\}/g, '\u0002')
		.replace(/[{}]/g, '')
		.replaceAll('\u0001', '{')
		.replaceAll('\u0002', '}')
		// Saut de ligne `\\` avant les espaces (`\\ ` n'est pas une espace de contrôle)
		.replace(/\\\\/g, ' ')
		.replace(/\\(?:q?quad(?![a-zA-Z])|[,;: ])\s*/g, ' ')
		.replace(/\\!/g, '')
		.replace(/~/g, ' ')
		.replace(/\\([%$&_#])/g, '$1')
		.replace(/\\(?:ldots|dots)(?![a-zA-Z])\s*/g, '…')
		.replace(/\\([a-zA-Z]+)\s*/g, '$1');
	return `"${result.replace(/[\\"]/g, '\\$&')}"`;
}

/**
 * Convert LaTeX \text{...} commands to Typst, handling nested math expressions.
 *
 * In LaTeX, \text{car $x-1<0$} contains text "car " and math "$x-1<0$".
 * In Typst math mode, this becomes: "car " x - 1 < 0
 *
 * Le texte devient une chaîne Typst mise À L'ABRI derrière un marqueur `<<<TEXTn>>>`
 * (rangée dans `texts`), restituée en fin de conversion : aucune règle mathématique ne
 * doit la toucher (`\,` → « thin », `[` → « bracket.l », `"` → « prime.double »).
 * Les formules `$…$` imbriquées restent en place, converties avec le reste.
 *
 * @param str - Input string containing \text commands
 * @param texts - Chaînes Typst mises de côté (indice = numéro du marqueur)
 * @returns String with \text commands converted
 */
function convertTextCommand(str: string, texts: string[]): string {
	const protectText = (text: string): string => {
		texts.push(latexTextToTypstString(text.replaceAll('\u0003', '\\$')));
		return `<<<TEXT${texts.length - 1}>>>`;
	};
	let result = str;
	// `\textrm{…}` : texte droit, comme `\text` (sortait « "textrm" »)
	const pattern = /\\text(?:rm)?\s*\{/g;
	let match;

	let changed = true;
	while (changed) {
		changed = false;
		pattern.lastIndex = 0;

		while ((match = pattern.exec(result)) !== null) {
			const startIndex = match.index;
			const openBraceIndex = match.index + match[0].length - 1;

			// Find matching closing brace
			const closeIndex = findMatchingBrace(result, openBraceIndex);
			if (closeIndex === -1) continue;

			// `\$` (dollar affiché) n'ouvre pas de formule : mis de côté pendant le découpage
			const content = result.slice(openBraceIndex + 1, closeIndex).replace(/\\\$/g, '\u0003');

			// Parse content for $...$ math segments
			const parts: string[] = [];
			let lastIndex = 0;
			const mathRegex = /\$([^$]+)\$/g;
			let mathMatch;

			while ((mathMatch = mathRegex.exec(content)) !== null) {
				// Add text before this math segment (quoted)
				if (mathMatch.index > lastIndex) {
					parts.push(protectText(content.slice(lastIndex, mathMatch.index)));
				}

				// Add the math segment (will be converted by the outer function)
				// Just remove the $ delimiters - the math is already in math mode
				parts.push(mathMatch[1].replaceAll('\u0003', '\\$'));

				lastIndex = mathMatch.index + mathMatch[0].length;
			}

			// Add remaining text after last math segment (quoted)
			if (lastIndex < content.length) {
				parts.push(protectText(content.slice(lastIndex)));
			}

			// If no math was found, just quote the whole content
			const replacement = parts.length > 0 ? parts.join(' ') : protectText(content);
			result = result.slice(0, startIndex) + replacement + result.slice(closeIndex + 1);

			changed = true;
			pattern.lastIndex = 0;
			break;
		}
	}

	return result;
}

/**
 * Convert LaTeX \sqrt[n]{x} (n-th root) to Typst root(n, x)
 * Uses balanced brace matching to handle nested braces in the argument
 *
 * @param str - Input string
 * @returns String with n-th roots converted
 *
 * @example
 * convertLatexNthRoot('\\sqrt[3]{e^4}') // Returns 'root(3, e^4)'
 * convertLatexNthRoot('\\sqrt[3]{e}') // Returns 'root(3, e)'
 */
function convertLatexNthRoot(str: string): string {
	let result = str;
	// Pattern: \sqrt followed by optional whitespace, [n], optional whitespace, {
	const pattern = /\\sqrt\s*\[([^\]]*)\]\s*\{/g;
	let match;

	let changed = true;
	while (changed) {
		changed = false;
		pattern.lastIndex = 0;

		while ((match = pattern.exec(result)) !== null) {
			const startIndex = match.index;
			const nthRoot = match[1]; // The 'n' in \sqrt[n]
			const openBraceIndex = result.indexOf('{', match.index + match[0].length - 1);

			if (openBraceIndex === -1) continue;

			// Find matching closing brace
			const closeIndex = findMatchingBrace(result, openBraceIndex);
			if (closeIndex === -1) continue;

			const content = result.slice(openBraceIndex + 1, closeIndex);

			// Replace \sqrt[n]{...} with root(n, ...)
			const replacement = `root(${nthRoot}, ${protectTopLevelCommas(content)})`;
			result = result.slice(0, startIndex) + replacement + result.slice(closeIndex + 1);

			changed = true;
			pattern.lastIndex = 0;
			break;
		}
	}

	return result;
}

/**
 * Convert LaTeX subscript/superscript braces to Typst parentheses
 * Handles nested braces properly (e.g., P_{\overline{R_{n}}} -> P_(overline(R_(n))))
 *
 * @param str - Input string
 * @param operator - The operator to convert ('^' for superscript, '_' for subscript)
 * @returns String with subscripts/superscripts converted
 */
function convertSubscriptSuperscript(str: string, operator: '^' | '_'): string {
	let result = str;
	// Escape the operator for regex (^ needs escaping)
	const escapedOp = operator === '^' ? '\\^' : '_';
	const pattern = new RegExp(`${escapedOp}\\{`, 'g');
	let match;

	// Keep converting until no more matches (handles nested cases)
	let changed = true;
	while (changed) {
		changed = false;
		pattern.lastIndex = 0;

		while ((match = pattern.exec(result)) !== null) {
			const startIndex = match.index;
			const openBraceIndex = match.index + match[0].length - 1;

			// Find matching closing brace
			const closeIndex = findMatchingBrace(result, openBraceIndex);
			if (closeIndex === -1) continue;

			const content = result.slice(openBraceIndex + 1, closeIndex);

			// Replace operator{...} with operator(...)
			const replacement = `${operator}(${content})`;
			result = result.slice(0, startIndex) + replacement + result.slice(closeIndex + 1);

			changed = true;
			pattern.lastIndex = 0;
			break;
		}
	}

	return result;
}

/**
 * Find the matching closing parenthesis for an opening parenthesis at the given position.
 * Handles nested parentheses properly.
 *
 * @param str - The string to search in
 * @param openPos - Position of the opening parenthesis
 * @returns Position of the matching closing parenthesis, or -1 if not found
 */
function findMatchingParen(str: string, openPos: number): number {
	if (str[openPos] !== '(') return -1;
	let depth = 1;
	let i = openPos + 1;
	while (i < str.length && depth > 0) {
		if (str[i] === '(') depth++;
		else if (str[i] === ')') depth--;
		i++;
	}
	return depth === 0 ? i - 1 : -1;
}

/**
 * Add space after subscript parentheses when immediately followed by open parenthesis
 * Handles nested parentheses properly (e.g., P_(overline(R_(n)))(x) -> P_(overline(R_(n))) (x))
 *
 * @param str - Input string
 * @returns String with spaces added
 */
function addSpaceAfterSubscriptParens(str: string): string {
	let result = str;
	let i = 0;

	while (i < result.length - 1) {
		// Look for _( pattern
		if (result[i] === '_' && result[i + 1] === '(') {
			const openPos = i + 1;
			const closePos = findMatchingParen(result, openPos);

			if (closePos !== -1 && closePos + 1 < result.length && result[closePos + 1] === '(') {
				// Insert space after the closing paren
				result = result.slice(0, closePos + 1) + ' ' + result.slice(closePos + 1);
				// Move past this subscript
				i = closePos + 2;
			} else {
				i++;
			}
		} else {
			i++;
		}
	}

	return result;
}

/**
 * Au-delà de cette largeur « visible » (caractères, commandes et accolades ôtées),
 * une fraction en taille normale déborderait de la colonne : elle reste réduite.
 * Calibré sur les fiches réelles (compilateur de prod).
 */
const DISPLAY_FRACTION_MAX_WIDTH = 30;

/** Largeur visible approchée d'un morceau de LaTeX. */
function visibleWidth(latex: string): number {
	return latex
		.replace(/\\(?:left|right|,|;|!|quad)/g, '')
		.replace(/\\[a-zA-Z]+/g, 'x')
		.replace(/[{}\s]/g, '').length;
}

/**
 * Marque `\dfrac` et `\cfrac` → `\ubudfrac` pour les fractions qui doivent garder leur
 * taille normale : à tous les étages (V404), sauf en exposant ou en indice, et assez
 * étroites pour la colonne (dans une fraction trop large, donc réduite, celles du dedans
 * le restent aussi). Typst réduit sinon toute fraction d'une ligne de texte, alors que
 * l'écran (KaTeX, `\dfrac`) les affiche en taille normale. Un `\frac` écrit par l'auteur
 * est respecté.
 *
 * `context` : où la formule est composée.
 * - `text` : au fil du texte ;
 * - `block` : formule centrée, où Typst compose déjà le premier étage en grand ; seuls les
 *   étages suivants sont marqués ;
 * - `align` : cellule d'un `align*`, à composer comme une formule centrée : `\frac` et
 *   `\binom` de premier niveau sont en grand eux aussi, `\tfrac` reste petite.
 *
 * Même règle pour une matrice de premier niveau (coordonnées d'un vecteur en
 * colonne, `\vec{n}\begin{pmatrix}1\\-2\end{pmatrix}`) : marquée `\ubudisplay`,
 * elle sort en `display(mat(…))` ; sinon Typst l'écrivait en taille d'indice.
 */
export function markDisplayFractions(
	latex: string,
	context: 'text' | 'block' | 'align' = 'text'
): string {
	// Contexte de chaque accolade ouverte : fraction (`reduced` : trop large, donc
	// réduite), exposant/indice, ou groupe neutre
	const stack: ('frac' | 'reduced' | 'script' | 'group')[] = [];
	// Accolades qui ouvrent un argument de fraction ou de binôme
	const fracBraces = new Map<number, 'frac' | 'reduced'>();
	let matrixDepth = 0;
	let out = '';
	for (let i = 0; i < latex.length; i++) {
		// `\{` `\}` (ensembles) : accolades échappées, pas des groupes ; `\\` : saut de ligne,
		// dont le second antislash n'ouvre pas la commande qui suit
		if (latex[i] === '\\' && ['{', '}', '\\'].includes(latex[i + 1])) {
			out += latex.slice(i, i + 2);
			i++;
			continue;
		}
		const prevChar = out.trimEnd().slice(-1);
		const inScript = stack.includes('script') || prevChar === '^' || prevChar === '_';
		const firstLevel = !inScript && !stack.includes('frac') && !stack.includes('reduced');
		// Une matrice compose ses cellules en petit, même dans une formule centrée
		const alignLevel = context === 'align' && firstLevel && matrixDepth === 0;
		const frac = latex.slice(i).match(/^\\([dtc]?)(frac|binom)(?![a-zA-Z])\s*/);
		if (frac) {
			const [matched, style, name] = frac;
			// Arguments avec ou sans accolades (`\frac12`), lus comme à la conversion
			const num = readLatexArgument(latex, i + matched.length);
			const den = num && readLatexArgument(latex, num.end);

			let command = `${style}${name}`;
			let level: 'frac' | 'reduced' = 'frac';
			if (name === 'binom') {
				if (alignLevel && style === '') command = 'dbinom';
			} else if (num && den && !inScript && !stack.includes('reduced')) {
				const width = Math.max(visibleWidth(num.content), visibleWidth(den.content));
				const display = style === 'd' || style === 'c' || (alignLevel && style === '');
				if (context === 'block' && firstLevel) {
					// Déjà en grand, quelle que soit sa largeur
				} else if (display && width <= DISPLAY_FRACTION_MAX_WIDTH) {
					command = 'ubudfrac';
				} else if (display || (alignLevel && style === 't')) {
					// Dans un `align*` composé en grand, il faut demander la petite taille
					if (alignLevel) command = 'ubutfrac';
					level = 'reduced';
				}
			}
			for (const argument of [num, den]) {
				// Argument entre accolades : `{`, son contenu, `}`, puis `end`
				const brace = argument ? argument.end - argument.content.length - 2 : -1;
				if (latex[brace] === '{') fracBraces.set(brace, level);
			}
			out += '\\' + command + matched.slice(style.length + name.length + 1);
			i += matched.length - 1;
			continue;
		}
		if (/^\\begin\s*\{(?:[pbvV]?matrix|array)\}/.test(latex.slice(i))) {
			if (firstLevel && context !== 'block') out += '\\ubudisplay';
			matrixDepth++;
		} else if (/^\\end\s*\{(?:[pbvV]?matrix|array)\}/.test(latex.slice(i))) {
			matrixDepth--;
		}
		const c = latex[i];
		if (c === '{') {
			stack.push(fracBraces.get(i) ?? (prevChar === '^' || prevChar === '_' ? 'script' : 'group'));
		} else if (c === '}') {
			stack.pop();
		}
		out += c;
	}
	return out;
}

/**
 * Lit l'argument d'une commande LaTeX qui commence à `pos` (espaces sautées) : un groupe
 * `{…}`, une commande (`\pi`) ou un seul caractère (`\frac56`, `\dfrac{\pi}2`).
 * Rend son contenu (sans accolades) et l'index qui le suit, ou `null`.
 */
function readLatexArgument(str: string, pos: number): { content: string; end: number } | null {
	let i = pos;
	while (i < str.length && /\s/.test(str[i])) i++;
	if (i >= str.length) return null;
	if (str[i] === '{') {
		const close = findMatchingBrace(str, i);
		return close === -1 ? null : { content: str.slice(i + 1, close), end: close + 1 };
	}
	const command = str.slice(i).match(/^\\[a-zA-Z]+/);
	if (command) return { content: command[0], end: i + command[0].length };
	if (/[}\\^_&<]/.test(str[i])) return null;
	return { content: str[i], end: i + 1 };
}

/**
 * Convert LaTeX \frac{...}{...} and \dfrac{...}{...} to Typst frac(..., ...), and
 * \binom{...}{...} to binom(..., ...) (`\dbinom` : toujours en grand, V391)
 * Handles nested braces properly (e.g., \dfrac{(-1)^{n+1}}{u^2_n})
 *
 * Arguments sans accolades acceptés (`\frac56`, `\frac{1}2`, `\dfrac{\pi}2`) : ils
 * sortaient en « "frac"56 », et `pi2` faisait échouer tout le PDF. `\tfrac` comme `\frac`.
 * Une virgule nue de premier niveau dans un argument (`\frac{2,5}{3}`) est la virgule
 * décimale : sinon `frac(2,5, 3)` reçoit trois arguments.
 *
 * @param str - Input string
 * @returns String with fractions converted
 */
function convertLatexFractions(str: string): string {
	let result = str;
	// Nombre PAIR d'antislashs devant : dans `\\\\frac(1, 2)` (saut de ligne puis fraction déjà
	// convertie), le second antislash n'ouvre pas une commande `\\frac` (V406)
	const fracPattern = /(?<=(?<!\\)(?:\\\\)*)\\(ubud|ubut|d|t|c)?(frac|binom)(?![a-zA-Z])/g;
	let match;

	// Keep converting until no more matches (handles nested fractions)
	let changed = true;
	while (changed) {
		changed = false;
		fracPattern.lastIndex = 0;

		while ((match = fracPattern.exec(result)) !== null) {
			const startIndex = match.index;
			const numerator = readLatexArgument(result, startIndex + match[0].length);
			if (!numerator) continue;
			const denominator = readLatexArgument(result, numerator.end);
			if (!denominator) continue;

			// Replace the whole \frac{...}{...} with frac(...)
			// Add space before frac() if preceded by a letter to prevent fusion
			// Example: \times\dfrac{...} should become "\times frac(...)" not "\timesfrac(...)"
			// This allows the later \times conversion to match properly.
			const needsSpace = startIndex > 0 && /[a-zA-Z]/.test(result[startIndex - 1]);
			const [, style, name] = match;
			const fraction =
				`${name}(` +
				protectTopLevelCommas(numerator.content) +
				', ' +
				protectTopLevelCommas(denominator.content) +
				')';
			// `\ubudfrac`, `\ubutfrac` : taille choisie par markDisplayFractions
			const size =
				style === 'ubud' || (name === 'binom' && style === 'd')
					? 'display'
					: style === 'ubut'
						? 'inline'
						: '';
			const replacement = (needsSpace ? ' ' : '') + (size ? `${size}(${fraction})` : fraction);
			result = result.slice(0, startIndex) + replacement + result.slice(denominator.end);

			changed = true;
			// Reset and start over since string changed
			fracPattern.lastIndex = 0;
			break;
		}
	}

	return result;
}

/**
 * Known Typst symbols that should NOT be split by implicit multiplication.
 * Includes built-in functions, Greek letters, and math symbols.
 */
const KNOWN_TYPST_SYMBOLS = new Set([
	// Spacing produced from LaTeX `\ `
	'space',
	// Functions
	'sin',
	'cos',
	'tan',
	'cot',
	'sec',
	'csc',
	'arcsin',
	'arccos',
	'arctan',
	'sinh',
	'cosh',
	'tanh',
	'log',
	'ln',
	'exp',
	'lim',
	'max',
	'min',
	'sup',
	'inf',
	'det',
	'dim',
	'ker',
	'deg',
	'gcd',
	'mod',
	'arg',
	'sum',
	'product',
	'sqrt',
	'root',
	'frac',
	'compose',
	'binom',
	'integral',
	'display',
	'cases',
	'lr',
	'grid',
	'cell',
	'text',
	'bold',
	'italic',
	'upright',
	'cal',
	'frak',
	'overline',
	'underline',
	'underbrace',
	'overbrace',
	'hat',
	'macron',
	'tilde',
	'arrow',
	'dot',
	'diaer',
	'limsup',
	'liminf',
	// Greek letters (lowercase)
	'alpha',
	'beta',
	'gamma',
	'delta',
	'epsilon',
	'zeta',
	'eta',
	'theta',
	'iota',
	'kappa',
	'lambda',
	'mu',
	'nu',
	'xi',
	'pi',
	'rho',
	'sigma',
	'tau',
	'upsilon',
	'phi',
	'chi',
	'psi',
	'omega',
	// Greek letters (uppercase — needed because regex also matches Uppercase+lowercase)
	'Gamma',
	'Delta',
	'Theta',
	'Lambda',
	'Xi',
	'Pi',
	'Sigma',
	'Upsilon',
	'Phi',
	'Psi',
	'Omega',
	// Typst math symbols
	'infinity',
	'forall',
	'exists',
	'partial',
	'dif',
	'diff',
	'nabla',
	'emptyset',
	'union',
	'sect',
	'subset',
	'supset',
	'approx',
	'equiv',
	'prime',
	'ell',
	'plus',
	'minus',
	'times',
	'div',
	'dots',
	// Symboles écrits par la conversion avant le découpage (`angle.l`, `divides`,
	// `bracket.l.double`) : découpés, ils devenaient « a n g l e »
	'angle',
	'divides',
	'bracket',
	'floor',
	'ceil',
	'dotless',
	// Dot variants
	'thin',
	'med',
	'thick',
	'quad',
	'wide',
	// Symbol modifiers (used in constructs like lt.eq.slant)
	'in',
	'eq',
	'lt',
	'gt',
	'not',
	'slant',
	'double',
	'cont',
	'triple',
	// Typst number set symbols (blackboard bold)
	'RR',
	'NN',
	'ZZ',
	'QQ',
	'CC'
	// NOTE: dx, dy, dt etc. are NOT protected here because Typst needs "d x" (with space).
	// Typst treats "dx" as an unknown variable. The implicit multiplication split into "d x"
	// is the correct Typst rendering for differential notation in integrals.
]);

/**
 * Fonctions Typst que la conversion écrit devant une parenthèse, en plus de celles de
 * KNOWN_TYPST_SYMBOLS. Seuls ces noms (et ceux de KNOWN_TYPST_SYMBOLS) restent collés à
 * leur `(` : un autre mot devant une parenthèse est un produit de lettres (`3xy(x+2)`,
 * `AB(1;2)`), que Typst lirait sinon comme un appel de la variable inconnue `xy`.
 */
const TYPST_FUNCTIONS = new Set([
	'op',
	'bb',
	'mat',
	'attach',
	'limits',
	'inline',
	'abs',
	'norm',
	'floor',
	'ceil'
]);

/**
 * Add spaces between adjacent single letters for implicit multiplication in Typst
 *
 * In LaTeX: `nr` means n × r (implicit multiplication)
 * In Typst: `nr` is an unknown variable; `n r` means n × r
 *
 * This function splits sequences of 2+ lowercase letters that aren't known
 * Typst symbols into individual letters with spaces.
 *
 * IMPORTANT: This function protects content that should NOT be modified:
 * - Quoted strings: "text" should stay as "text", not "t e x t"
 * - Typst code: #text(fill: red) should stay intact
 *
 * @param str - Math expression string
 * @returns String with spaces added for implicit multiplication
 *
 * @example
 * addImplicitMultiplicationSpaces('e^(-nr)') // Returns 'e^(-n r)'
 * addImplicitMultiplicationSpaces('sin(x)') // Returns 'sin(x)' (known function)
 * addImplicitMultiplicationSpaces('xyz') // Returns 'x y z'
 * addImplicitMultiplicationSpaces('"text"') // Returns '"text"' (protected)
 */
function addImplicitMultiplicationSpaces(str: string): string {
	// Protect content that should not be modified
	const protections: string[] = [];
	let protected_ = str;

	// Protect quoted strings "..."
	protected_ = protected_.replace(/"[^"]*"/g, (match) => {
		protections.push(match);
		return `<<<PROTECT_${protections.length - 1}>>>`;
	});

	// Protect Typst function calls #func(...)[...] or #func[...]
	// Pattern matches: #identifier followed by optional (...) and optional [...]
	protected_ = protected_.replace(/#[a-zA-Z_]+(?:\([^)]*\))?(?:\[[^\]]*\])?/g, (match) => {
		protections.push(match);
		return `<<<PROTECT_${protections.length - 1}>>>`;
	});

	// Le contenu de \textcolor (<<<CONTENT_L>>>$…$<<<CONTENT_R>>>) est en math : il est découpé
	// comme le reste (`ab` collé serait une variable inconnue) ; seuls ses marqueurs sont protégés.

	// Protect ALL remaining <<<PLACEHOLDER>>> sequences (decimal comma, arrows, braces,
	// matrix prefixes, and the <<<PROTECT_N>>> markers from above). These would be
	// incorrectly split. Use a non-uppercase marker (__pN__) to avoid recursive matching.
	protected_ = protected_.replace(/<<<[a-zA-Z_0-9]+>>>/g, (match) => {
		protections.push(match);
		return `__p${protections.length - 1}__`;
	});

	// Minuscule suivie d'une majuscule : toujours deux facteurs (`kAD` = k × A × D).
	// Sans cette coupure, `k` restait collé (`kA D`), variable inconnue → PDF en échec.
	// `Delta` (majuscule puis minuscules) n'est pas touché ; `sinA` devient `sin A`.
	protected_ = protected_.replace(/([a-z])(?=[A-Z])/g, '$1 ');

	// Majuscule devant une majuscule suivie d'une minuscule : deux facteurs (`AOy`, angle de
	// sommet O = `A Oy`, puis `A O y` ci-dessous ; `ADelta` = `A Delta`). Sans cette coupure,
	// `[A-Z]{2,}` prenait `AO` et laissait `Oy`, variable inconnue → PDF en échec.
	protected_ = protected_.replace(/([A-Z])(?=[A-Z][a-z])/g, '$1 ');

	// Apply implicit multiplication to remaining content
	// Match 2+ lowercase letters, uppercase+lowercase (e.g., Delta, Gamma),
	// or 2+ uppercase letters (e.g., AB, MI - common in geometry)
	protected_ = protected_.replace(
		/([A-Z]{2,}|[A-Z][a-z]+|[a-z]{2,})/g,
		(match, _group, offset, fullStr) => {
			// Suivi de '(' : appel de fonction, seulement pour un nom connu
			const nextChar = fullStr[offset + match.length];
			if (nextChar === '(' && TYPST_FUNCTIONS.has(match)) {
				return match;
			}

			// Check if this is a known symbol
			if (KNOWN_TYPST_SYMBOLS.has(match)) {
				return match;
			}

			// Check if preceded by . which indicates a method/property (e.g., dots.c)
			if (offset > 0 && fullStr[offset - 1] === '.') {
				return match;
			}

			// Split into individual letters with spaces
			return match.split('').join(' ');
		}
	);

	// Restore protected content: __pN__ markers first (which may restore <<<PROTECT_N>>> markers),
	// then <<<PROTECT_N>>> markers to get the original content
	protected_ = protected_.replace(/__p(\d+)__/g, (_, idx) => protections[parseInt(idx)]);
	// Protections imbriquées (`#text(fill: rgb("#FF5722"))` contient une chaîne protégée) :
	// restaurer jusqu'à épuisement, au plus une fois par protection
	for (let i = 0; i <= protections.length && /<<<PROTECT_\d+>>>/.test(protected_); i++) {
		protected_ = protected_.replace(/<<<PROTECT_(\d+)>>>/g, (_, idx) => protections[parseInt(idx)]);
	}

	return protected_;
}

/**
 * Protège les virgules LITTÉRALES de premier niveau d'un texte destiné à devenir
 * UN argument d'une fonction Typst générée (`display(…)`, cellule de `mat(…)`).
 *
 * En Typst, une virgule nue dans `display(a, b)` sépare deux arguments ; on la
 * remplace par le marqueur de virgule décimale, restitué en `","` (virgule
 * affichée) en fin de conversion. Restent intactes :
 * - les virgules imbriquées dans `(…)` ou `{…}` (`frac(1, 2)`, `f(a, b)`, `x_{i,j}`) ;
 * - l'espace fine LaTeX `\,`.
 * Les crochets ne comptent pas comme imbrication : ils deviennent plus tard
 * `bracket.l`/`bracket.r`, qui ne protègent rien (`[0, 5]`, `]0, 5[`).
 */
function protectTopLevelCommas(text: string): string {
	let depth = 0;
	let out = '';
	for (let i = 0; i < text.length; i++) {
		const char = text[i];
		if (char === '(' || char === '{') depth++;
		else if (char === ')' || char === '}') depth = Math.max(0, depth - 1);
		if (char === ',' && depth === 0 && text[i - 1] !== '\\') {
			out += '<<<DECIMAL_COMMA>>>';
		} else {
			out += char;
		}
	}
	return out;
}

/**
 * Convert LaTeX math to Typst math syntax
 *
 * Typst uses different syntax than LaTeX for math mode.
 * This function converts common LaTeX math commands to Typst equivalents.
 *
 * @param latex - LaTeX math expression
 * @returns Typst math expression
 */
/**
 * Replace LaTeX command with Typst equivalent, adding spaces to prevent
 * variable name fusion like "xtimes" or "times0" or "times(" being parsed as function.
 */
function replaceLatexCmd(
	str: string,
	latexCmd: string,
	typstCmd: string,
	options?: { noSpaceBeforeParen?: boolean }
): string {
	// Pattern: \command not followed by letter (to avoid partial matches)
	const pattern = new RegExp(`\\\\${latexCmd}(?![a-zA-Z])`, 'g');

	return str.replace(pattern, (match, offset) => {
		let result = typstCmd;

		// Espace AVANT si le nom Typst se collerait à ce qui précède (`xtimes`, `2sect`,
		// `NNsubset`, `𝔻subset`) : voir gluesBefore
		if (gluesBefore(str, offset)) {
			result = ' ' + result;
		}

		// Add space AFTER if followed by:
		// - digit, letter (hors ASCII : `in𝔻`), backslash or `{` (effacé plus tard) :
		//   voir gluesAfter
		// - open paren: prevents "times(...)" being parsed as function call
		//   (skip for math functions like \sin where sin(x) is correct)
		const afterPos = offset + match.length;
		if (gluesAfter(str, afterPos)) {
			result = result + ' ';
		} else if (str[afterPos] === '(' && !options?.noSpaceBeforeParen) {
			result = result + ' ';
		}

		return result;
	});
}

/**
 * Vrai si un nom Typst inséré à `offset` se collerait à ce qui précède pour former un
 * identifiant inconnu, qui fait échouer TOUT le PDF. Collent : une lettre (y compris hors
 * ASCII : `𝔻`, `ℝ`), un chiffre, `)`, et `}` (le groupe LaTeX est effacé en fin de
 * conversion, et `\mathbb{N}` devient `NN` APRÈS les opérateurs : `\mathbb{N}\subset`
 * donnait `NNsubset`).
 */
function gluesBefore(str: string, offset: number): boolean {
	return offset > 0 && /[\p{L}\p{N})}]$/u.test(str.slice(Math.max(0, offset - 2), offset));
}

/**
 * Vrai si un nom Typst qui se termine à `pos` se collerait à ce qui suit : une lettre
 * (hors ASCII : `\in𝔻`), un chiffre (`times0`), une commande (`\cap\overline` →
 * `sectoverline`) ou un groupe `{…}` (effacé plus tard : `\cdot{b}` → `dot.cb`).
 */
function gluesAfter(str: string, pos: number): boolean {
	return /^[\p{L}\p{N}\\{]/u.test(str.slice(pos, pos + 2));
}

/** Entoure d'espaces le symbole `typst` remplaçant `str[offset … offset+length[`, si besoin. */
function padSymbol(typst: string, str: string, offset: number, length: number): string {
	const before = gluesBefore(str, offset) ? ' ' : '';
	const after = gluesAfter(str, offset + length) ? ' ' : '';
	return `${before}${typst}${after}`;
}

// `\left` ou `\right` suivi de son délimiteur (ceux que la conversion sait écrire)
const LEFT_RIGHT =
	/\\(left|right)\s*(\\\{|\\\}|\\lbrace|\\rbrace|\\langle(?![a-zA-Z])|\\rangle(?![a-zA-Z])|\\[lr](?:floor|ceil)(?![a-zA-Z])|\\\||[()[\]|.])/g;

/** Le délimiteur LaTeX, tel que la suite de la conversion l'attend */
function delimiterToken(delimiter: string, insideLr: boolean): string {
	switch (delimiter) {
		case '\\{':
		case '\\lbrace':
			return '<<<VISIBLE_LBRACE>>>';
		case '\\}':
		case '\\rbrace':
			return '<<<VISIBLE_RBRACE>>>';
		case '\\|':
			return '||';
		// Espacés : `angle.l` ne doit se coller à rien
		case '\\langle':
			return ' angle.l ';
		case '\\rangle':
			return ' angle.r ';
		case '\\lfloor':
			return ' floor.l ';
		case '\\rfloor':
			return ' floor.r ';
		case '\\lceil':
			return ' ceil.l ';
		case '\\rceil':
			return ' ceil.r ';
		case '.':
			return '';
		// Dans `lr(…)`, une parenthèse nue ouvrirait un groupe que Typst voudrait fermer
		// (marqueurs : la multiplication implicite découperait « paren » en lettres)
		case '(':
			return insideLr ? ' <<<PAREN_L>>> ' : '(';
		case ')':
			return insideLr ? ' <<<PAREN_R>>> ' : ')';
		case '[':
		case ']':
			// Deviennent bracket.l/bracket.r plus loin ; espacés pour ne coller à rien
			return insideLr ? ` ${delimiter} ` : delimiter;
		default:
			return delimiter;
	}
}

/**
 * Apparie les `\left` et `\right` (pile) et écrit chaque paire pour Typst.
 *
 * Typst ne fait grandir que les délimiteurs tapés tels quels (`(`) : les symboles
 * `brace.l`, `bracket.l` restaient à la taille d'une lettre autour d'une fraction
 * (`S = {-π/4 ; π/4}`, relevé le 2026-10-13). Une paire `( … )` reste telle quelle,
 * toute autre devient `lr(ouvrant … fermant)`, `.` étant un délimiteur vide : la paire
 * reste équilibrée même quand un côté est invisible (`\left\{ … \right.` d'un système,
 * `\left. … \right|` d'une évaluation, qui laissait un `)` orphelin). Un `\left` ou un
 * `\right` sans partenaire garde son seul délimiteur.
 */
function pairLeftRight(text: string): string {
	const matches = [...text.matchAll(LEFT_RIGHT)];
	if (matches.length === 0) return text;
	const replacements: string[] = matches.map((match) => delimiterToken(match[2], false));
	const open: number[] = [];
	matches.forEach((match, index) => {
		if (match[1] === 'left') {
			open.push(index);
			return;
		}
		const leftIndex = open.pop();
		if (leftIndex === undefined) return;
		const left = matches[leftIndex];
		if (left[2] === '(' && match[2] === ')') return;
		// Espace avant `lr(` collé à une lettre : `xlr` serait un identifiant inconnu
		const before = /[A-Za-z0-9]/.test(text[(left.index ?? 0) - 1] ?? '') ? ' ' : '';
		replacements[leftIndex] = `${before}lr(${delimiterToken(left[2], true)}`;
		replacements[index] = `${delimiterToken(match[2], true)})`;
	});
	let out = '';
	let last = 0;
	matches.forEach((match, index) => {
		out += text.slice(last, match.index) + replacements[index];
		last = (match.index ?? 0) + match[0].length;
	});
	return out + text.slice(last);
}

/**
 * Dans les arguments de `lr(…)`, `;` sépare des lignes et `,` des arguments : au premier
 * niveau, ils deviennent `semi` et la virgule affichée (`","`), par des marqueurs
 * restitués en fin de conversion. Ceux des appels imbriqués
 * (`frac(1, 2)`) et des chaînes restent intacts.
 *
 * Même chose pour le seul `;` dans tout autre appel (`max(a;b)`, `display(x=1 ; y=2)`
 * d'une ligne de `cases`) : Typst y lit un tableau d'arguments, « expected content,
 * found array », et tout le PDF échoue. Les lignes d'une matrice (`mat(…)`) restent.
 */
function protectLrArguments(text: string): string {
	let out = '';
	// Pour chaque parenthèse ouverte : celle d'un `lr(`, d'un autre appel, ou un groupe
	const stack: ('lr' | 'call' | 'group')[] = [];
	let inString = false;
	for (let i = 0; i < text.length; i++) {
		const char = text[i];
		if (char === '"') inString = !inString;
		if (!inString) {
			// Une matrice (`mat(…` caché derrière son marqueur) ouvre une parenthèse
			const matrix = text.slice(i).match(/^<<<mat\d+>>>/);
			if (matrix) {
				stack.push('group');
				out += matrix[0];
				i += matrix[0].length - 1;
				continue;
			}
			const top = stack[stack.length - 1];
			if (char === '(') {
				// Nom d'au moins deux lettres collé à la parenthèse : un appel (une lettre
				// seule devant `(` n'en est jamais un pour Typst)
				const name = text.slice(Math.max(0, i - 64), i).match(/[A-Za-z]{2,}$/)?.[0];
				stack.push(
					name === 'lr' && !/[A-Za-z0-9.]/.test(text[i - 3] ?? '')
						? 'lr'
						: name !== undefined
							? 'call'
							: 'group'
				);
			} else if (char === ')') {
				stack.pop();
			} else if ((top === 'lr' || top === 'call') && char === ';') {
				// Marqueur : la multiplication implicite découperait « semi » en lettres
				out += ' <<<LR_SEMI>>> ';
				continue;
			} else if (top === 'lr' && char === ',') {
				out += '<<<DECIMAL_COMMA>>>';
				continue;
			}
		}
		out += char;
	}
	return out;
}

/** Ce que `\displaystyle` agrandit : sans l'un d'eux, la commande ne change rien */
const DISPLAY_SENSITIVE =
	/\\(?:[dtc]?frac|[dtc]?binom|ubu[dt]frac|i{0,2}int|oint|sum|prod|bigcup|bigcap|lim|max|min|sup|inf|under\w+|over\w+)(?![a-zA-Z])/;

/**
 * `\displaystyle` agrandit tout ce qui le suit, jusqu'à la fin de son groupe : accolade ou
 * `\right` fermants, `&`, `\\` ou `\end` (V394 : il était effacé, l'intégrale restait
 * petite au fil du texte). Rendu par `display(#$…$)` : dans sa propre formule, une virgule
 * ou une parenthèse seule du contenu ne casse pas l'appel.
 */
function convertDisplayStyle(latex: string): string {
	const command = /\\displaystyle(?![a-zA-Z])\s*/;
	let result = latex;
	let match;
	while ((match = command.exec(result)) !== null) {
		const start = match.index + match[0].length;
		let end = result.length;
		let depth = 0;
		for (const token of result
			.slice(start)
			.matchAll(/\\(?:begin|end|left|right)(?![a-zA-Z])|\\[\s\S]|[{}&]/g)) {
			if (depth === 0 && ['}', '&', '\\\\', '\\end', '\\right'].includes(token[0])) {
				end = start + token.index;
				break;
			}
			if (['{', '\\begin', '\\left'].includes(token[0])) depth++;
			else if (['}', '\\end', '\\right'].includes(token[0])) depth--;
		}
		// `trimLatex` : un `\ ` final garde son espace, sinon son antislash échapperait le `$` fermant
		const content = trimLatex(result.slice(start, end));
		const replacement = DISPLAY_SENSITIVE.test(content)
			? ` <<<DISPLAY_L>>>${content}<<<DISPLAY_R>>>`
			: content;
		result = result.slice(0, match.index) + replacement + result.slice(end);
	}
	return result;
}

/** Couleur hexadécimale de `\textcolor{#FF5722}{…}`, lue par convertTextcolorCommand */
const TEXTCOLOR_HEX = /\\textcolor\s*\{\s*$/;
const HEX_COLOR_END = /^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})\s*\}\s*\{/;

/**
 * Chaque `#` de l'auteur → `<<<HASH>>>`, rendu `\#` à la fin de
 * convertLatexToTypstMath (T38), comme chaque `\#`. Les antislashs sont lus par
 * paires : le `#` de `\\#` (saut de ligne puis dièse) est protégé lui aussi.
 * Seule exception : la couleur hexadécimale d'un `\textcolor{#FF5722}{…}`.
 */
function protectAuthorHashes(latex: string): string {
	return latex.replace(/\\[\s\S]|#/g, (token, offset: number) => {
		// `\#` aussi : collé à un `\\`, il perdait son antislash (`\\\#` → `\\#`)
		if (token === '\\#') return '<<<HASH>>>';
		if (token !== '#') return token;
		const hexColor =
			TEXTCOLOR_HEX.test(latex.slice(0, offset)) && HEX_COLOR_END.test(latex.slice(offset));
		return hexColor ? token : '<<<HASH>>>';
	});
}

export function convertLatexToTypstMath(latex: string): string {
	let result = latex;

	// ========================================================================
	// TEXTE (Étape 1 sur 2)
	// ========================================================================
	// `\text{d}x` → différentielle droite ; tout autre `\text{…}` / `\textrm{…}` devient
	// une chaîne Typst mise de côté AVANT toute règle mathématique (voir convertTextCommand)
	result = result.replace(/\\text\s*\{d\}\s*([a-zA-Z])/g, 'dif $1');
	const textPlaceholders: string[] = [];
	result = convertTextCommand(result, textPlaceholders);

	// Degrés : `60^{\circ}` / `60^\circ` → `60°` ; `\circ` seul (composition) → `compose`.
	// Avant tout traitement des exposants : sinon « circ » s'affichait en toutes lettres.
	result = result.replace(/\^\s*\{\s*\\circ\s*\}|\^\s*\\circ(?![a-zA-Z])/g, '°');
	result = replaceLatexCmd(result, 'circ', 'compose');

	// `RR`, `NN`, `ZZ`, `QQ`, `CC` écrits par l'auteur (issue « deux boules rouges ») :
	// deux lettres. Sinon Typst y lit un ensemble de nombres (P(RR) → P(ℝ)). Avant la
	// conversion de `\mathbb{R}` / `\R` en `RR`, seule source légitime de ces symboles.
	result = result.replace(
		/(?<![A-Za-z\\])(RR|NN|ZZ|QQ|CC)(?![A-Za-z])/g,
		(pair: string) => `${pair[0]} ${pair[1]}`
	);

	// Debug: log if we have mathcal that might not be converted
	if (result.includes('mathcal')) {
		logger.trace('convertLatexToTypstMath: input contains mathcal', {
			preview: result.slice(0, 200)
		});
	}

	// ========================================================================
	// UNITÉS (Étape 1 sur 2)
	// ========================================================================
	// mathAST écrit « 2~\unit{cm} » pour ~2[cm]~. La commande est convertie AVANT
	// tout le reste et mise de côté dans un marqueur : ses guillemets et sa barre
	// ne doivent être touchés par aucune règle suivante (double prime, fraction).
	const unitPlaceholders: string[] = [];
	result = result.replace(/\s*~?\s*\\unit\s*\{((?:[^{}]|\{[^{}]*\})*)\}/g, (_m, unit: string) => {
		unitPlaceholders.push(unitWritingToTypst(unit));
		return ` thin <<<UNIT${unitPlaceholders.length - 1}>>>`;
	});

	// Indice ou exposant sans accolades : LaTeX n'y prend qu'UN caractère. Typst lirait
	// `v_nu_n` comme v indice ν (V372) et `x^23` comme x puissance 23 (V403).
	result = result.replace(/([_^]\s*(?:[a-zA-Z](?=[a-zA-Z0-9])|[0-9](?=[0-9])))/g, '$1 ');

	// ========================================================================
	// DIÈSE (Étape 1 sur 2)
	// ========================================================================
	// En maths Typst, `#` ouvre du code : `$#panic(1)$` dans un titre d'exercice
	// était évalué à la compilation et le PDF ne compilait plus (T38). Un `#` de
	// l'auteur reste un caractère ; mis de côté APRÈS les textes et les unités
	// (déjà en chaînes Typst) et AVANT les règles qui écrivent `#none`. Sauf la
	// couleur hexadécimale de `\textcolor{#FF5722}`, que convertTextcolorCommand lit.
	result = protectAuthorHashes(result);

	// `\displaystyle` : AVANT les fractions, tant que les accolades des groupes sont là
	result = convertDisplayStyle(result);

	// Factorielle suivie d'un égal (`4!=24`) : Typst lit `!=` comme « différent de » et
	// imprimait « 4 ≠ 24 ». AVANT la conversion de `\neq` en `!=`, seule source légitime.
	result = result.replace(/!=/g, '! =');

	// ========================================================================
	// DOUBLE QUOTE AS DOUBLE PRIME (Step 1 of 2)
	// ========================================================================
	// In LaTeX math, " (ASCII double quote) represents double prime: f"(x) = f''(x)
	// In Typst math, " starts a string literal, causing "unclosed string" errors.
	// Use placeholder to protect from Typst string interpretation.
	// Final replacement happens at the end of this function (Step 2).
	result = result.replace(/"/g, ' <<<DOUBLE_PRIME>>> ');

	// ========================================================================
	// FRENCH DECIMAL COMMA HANDLING (Step 1 of 2)
	// ========================================================================
	// LaTeX {,} represents a French decimal comma (from french-math.ts).
	// We use a placeholder here because:
	// 1. LaTeX \, (thin space) will be converted to Typst "thin" later
	// 2. {,} must become "," (string) in Typst for proper display
	// The placeholder avoids conflicts between these two conversions.
	// Final replacement happens at the end of this function (Step 2).
	result = result.replace(/\{,\}/g, '<<<DECIMAL_COMMA>>>');

	// ========================================================================
	// ARROW PLACEHOLDERS (Step 1 of 2)
	// ========================================================================
	// MUST be done BEFORE \left/\right handling because \leftarrow and
	// \leftrightarrow would otherwise match the \left\s* fallback pattern.
	// Final restoration happens at the end of this function (Step 2).
	result = result.replace(/\\leftrightarrow/g, '<<<ARROW_LEFTRIGHT>>>');
	result = result.replace(/\\leftarrow/g, '<<<ARROW_LEFT>>>');
	result = result.replace(/\\rightarrow/g, '<<<ARROW_RIGHT>>>');
	result = result.replace(/\\to(?![a-z])/g, '<<<ARROW_RIGHT>>>');

	// `\lVert … \rVert` (norme) et `\lvert … \rvert` (valeur absolue) d'amsmath, et leurs
	// formes sans côté `\Vert`, `\vert` : ramenés à `\|` et `|`, traités ci-dessous. Sinon
	// ils sortaient en texte brut (« lVert », « vert »).
	result = result.replace(/\\[lr]?Vert(?![a-zA-Z])/g, '\\|');
	result = result.replace(/\\[lr]?vert(?![a-zA-Z])\s*/g, '|');

	// `\left … \right` appariés : `lr(…)` fait grandir accolades, crochets et barres
	// (voir pairLeftRight) ; les `;` et `,` de son contenu sont protégés plus bas.
	result = pairLeftRight(result);

	// Chevrons seuls (produit scalaire `\langle u, v\rangle`) : sortaient en texte brut
	result = result.replace(
		/\\([lr])angle(?![a-zA-Z])/g,
		(m: string, side: string, offset: number, str: string) =>
			padSymbol(`angle.${side}`, str, offset, m.length)
	);

	// Parties entières seules (V386) : même raison
	result = result.replace(
		/\\([lr])(floor|ceil)(?![a-zA-Z])/g,
		(m: string, side: string, name: string, offset: number, str: string) =>
			padSymbol(`${name}.${side}`, str, offset, m.length)
	);

	// Convert standalone \lbrace and \rbrace
	result = result.replace(/\\lbrace/g, '<<<VISIBLE_LBRACE>>>');
	result = result.replace(/\\rbrace/g, '<<<VISIBLE_RBRACE>>>');

	// Handle \{,\} as decimal comma BEFORE converting standalone \{ and \}
	// In LaTeX, 0\{,\}25 is an alternative way to write 0{,}25 (French decimal)
	result = result.replace(/\\{,\\}/g, '<<<DECIMAL_COMMA>>>');

	// Convert standalone LaTeX escaped braces \{ and \}
	// These produce visible braces in LaTeX, must be after \left\{ and \{,\} handling
	result = result.replace(/\\{/g, '<<<VISIBLE_LBRACE>>>');
	result = result.replace(/\\}/g, '<<<VISIBLE_RBRACE>>>');

	// Fallback: remove any remaining \left or \right (unhandled delimiter cases)
	result = result.replace(/\\left\s*/g, '');
	result = result.replace(/\\right\s*/g, '');

	// Convert standalone \| (double bar, norm notation) to || in Typst
	// Also handle \Vert (LaTeX command for double vertical bar)
	// Must be AFTER \left\| / \right\| handling above
	result = result.replace(/\\\|/g, '||');
	result = result.replace(/\\Vert/g, '||');

	// Remove \big, \Big, \bigg, \Bigg sizing commands (Typst auto-sizes delimiters)
	// These commands just affect delimiter size in LaTeX, not needed in Typst
	// Must be done BEFORE removing unknown commands to avoid "\big" becoming "big" text
	// `\bigl(`, `\bigr)`, `\bigm|` : la lettre de côté part avec (sortait « l(x+1r) »).
	// `\bigcup`, `\bigcap` sont des opérateurs, pas des tailles : convertis avant.
	result = result.replace(/\\bigcup(?![a-zA-Z])/g, (m: string, offset: number, str: string) =>
		padSymbol('union.big', str, offset, m.length)
	);
	result = result.replace(/\\bigcap(?![a-zA-Z])/g, (m: string, offset: number, str: string) =>
		padSymbol('sect.big', str, offset, m.length)
	);
	// Devant un nom Typst (`x\big\rfloor` → `floor.r`) : une espace l'empêche de se coller au `x`
	result = result.replace(/\\[Bb]igg?[lrm]?(?![a-zA-Z])\s*(?=(?:floor|ceil|angle)\.)/g, ' ');
	result = result.replace(/\\[Bb]igg?[lrm]?(?![a-zA-Z])\s*/g, '');

	// Convert \dfrac{a}{b} and \frac{a}{b} to frac(a, b)
	// Uses balanced brace matching to handle nested braces like \dfrac{(-1)^{n+1}}{u^2_n}
	result = convertLatexFractions(result);

	// Fallback: handle \frac/\dfrac with single-char arguments (no braces)
	// In LaTeX, \frac ab means \frac{a}{b} when a and b are single characters
	// Common in handwritten LaTeX: \dfrac 1x, \frac 12, etc.
	// Must be after convertLatexFractions which handles the braced form
	result = result.replace(
		/\\d?frac\s+([a-zA-Z0-9])\s*([a-zA-Z0-9])/g,
		(_match, num: string, den: string) => ` frac(${num}, ${den})`
	);

	// \underset{a}{b} / \overset{a}{b} : `a` sous / sur `b` (`limits` place l'indice en
	// dessous même dans le texte). \substack{a\\b} : ses lignes, empilées par `\\`.
	result = convertStackedCommand(result, 'underset', '_');
	result = convertStackedCommand(result, 'overset', '^');
	result = result.replace(/\\substack(?![a-zA-Z])\s*/g, '');

	// Convert \begin{cases} ... \end{cases} to Typst cases()
	// LaTeX: \begin{cases} a & b \\ c & d \end{cases}
	// Typst: cases(display(a & b), display(c & d))
	// Use display() to ensure normal size (not cramped style)
	result = result.replace(/\\begin\s*\{cases\}([\s\S]*?)\\end\s*\{cases\}/g, (_, content) => {
		// Split by \\ and clean up
		const lines = content
			.split(/\\\\/)
			.map(trimLatex)
			.filter((line: string) => line.length > 0);
		// Wrap each line in display() for normal size
		// Virgules de premier niveau protégées : sinon `display(… -300, n in NN)`
		// reçoit deux arguments (« unexpected argument ») et tout le PDF échoue.
		return (
			'cases(' +
			lines.map((line: string) => `display(${protectTopLevelCommas(line)})`).join(', ') +
			')'
		);
	});

	// Convert \begin{pmatrix/bmatrix/vmatrix/Vmatrix/matrix} to Typst mat()
	// LaTeX: \begin{pmatrix} a \\ b \end{pmatrix} -> mat(delim: "(", a; b)
	// Rows separated by \\, columns by &
	// Convert matrix environments to Typst mat()
	// Store mat prefixes in an array and use numeric placeholders to protect from
	// implicit multiplication (which splits "delim") and bracket conversion ("[" -> "bracket.l")
	const matrixDelimiters: Record<string, string> = {
		pmatrix: '"("',
		bmatrix: '"["',
		vmatrix: '"|"',
		// Typst n'accepte qu'un caractère ou none : "||" et "none" faisaient échouer la fiche
		Vmatrix: '"‖"',
		matrix: '#none'
	};
	const matPrefixes: string[] = [];
	// `display` : `\ubudisplay` devant, matrice de premier niveau d'une formule du texte
	// (markDisplayFractions), composée en taille normale
	const toMatrix = (display: string | undefined, content: string, delim: string): string => {
		const rows = content
			.split(/\\\\/)
			.map((row: string) => row.trim())
			.filter((row: string) => row.length > 0)
			.map((row: string) =>
				row
					.split('&')
					// Une virgule dans une cellule n'est pas un séparateur de colonnes
					.map((cell: string) => protectTopLevelCommas(cell.trim()))
					.join(', ')
			);
		const idx = matPrefixes.length;
		matPrefixes.push(`mat(delim: ${delim}, `);
		// Fin de ligne par un marqueur, rendu `;` à la fin : entre deux lignes à crochets
		// (`[a] ; [b]`), la règle des intervalles y lisait le `;` de `[a ; b]` (V365)
		const mat = `<<<mat${idx}>>>${rows.join('<<<MATROW>>> ')})`;
		return display ? `display(${mat})` : mat;
	};
	for (const [env, delim] of Object.entries(matrixDelimiters)) {
		const regex = new RegExp(
			`(\\\\ubudisplay\\s*)?\\\\begin\\s*\\{${env}\\}([\\s\\S]*?)\\\\end\\s*\\{${env}\\}`,
			'g'
		);
		result = result.replace(regex, (_, display: string | undefined, content: string) =>
			toMatrix(display, content, delim)
		);
	}
	// `array` (système `\left\{\begin{array}{l} … \end{array}\right.`) : matrice sans
	// délimiteur, comme `matrix`. L'argument de colonnes (`{l}`, `{cc}`, `{l|r}`) et les
	// `\hline` sont ignorés ; ils sortaient en « yl », variable inconnue → PDF en échec.
	result = result.replace(
		/(\\ubudisplay\s*)?\\begin\s*\{array\}\s*\{[^{}]*\}([\s\S]*?)\\end\s*\{array\}/g,
		(_, display: string | undefined, content: string) =>
			toMatrix(display, content.replace(/\\hline(?![a-zA-Z])/g, ''), '#none')
	);

	// `aligned` DANS une formule (système `S = \left\{\begin{aligned} … \end{aligned}\right.`) :
	// colonne sans délimiteur, `vec(delim: #none, …)`, dont les lignes s'alignent sur leurs
	// `&` et autour de laquelle `lr(…)` fait grandir l'accolade. Effacer l'environnement
	// laissait des sauts de ligne `\` qu'aucune accolade n'englobait. (Une formule de bloc
	// réduite à `aligned` passe par la grille de generateMathBlock.) `display` : taille
	// normale ; virgules de premier niveau protégées, comme dans `cases`.
	result = result.replace(
		/\\begin\s*\{aligned\*?\}([\s\S]*?)\\end\s*\{aligned\*?\}/g,
		(_, content: string) => {
			const rows = content
				.split(/\\\\/)
				.map(trimLatex)
				.filter((row: string) => row.length > 0)
				.map((row: string) => `display(${protectTopLevelCommas(row)})`);
			const idx = matPrefixes.length;
			matPrefixes.push('vec(delim: #none, ');
			return `<<<mat${idx}>>>${rows.join(', ')})`;
		}
	);

	// \sqrt sans accolades : en LaTeX, `\sqrt5` ou `\sqrt x` prend UN seul jeton
	// (un caractère ou une commande) comme argument. On le ramène à la forme
	// `\sqrt{5}` traitée juste après ; sinon Typst affichait « sqrt5 » en toutes lettres.
	// `\sqrt{…}` et `\sqrt[n]{…}` ne sont pas concernés (lookahead).
	result = result.replace(
		/\\sqrt(?![a-zA-Z])\s*(?![{[\s])(\\[a-zA-Z]+|[a-zA-Z0-9])/g,
		(_match, arg: string) => `\\sqrt{${arg}}`
	);

	// Convert \sqrt[n]{x} to root(n, x) - MUST be done BEFORE simple \sqrt conversion
	// Uses balanced brace matching to handle nested braces in the argument
	result = convertLatexNthRoot(result);

	// Convert \sqrt{x} to sqrt(x) - use balanced brace matching
	result = convertLatexOneArgCommand(result, 'sqrt', 'sqrt', { decimalCommas: true });

	// Add space before sqrt and root when preceded by letter/digit to prevent
	// variable fusion like "esqrt" being parsed as unknown variable
	result = result.replace(/([a-zA-Z0-9)])sqrt\(/g, '$1 sqrt(');
	result = result.replace(/([a-zA-Z0-9)])root\(/g, '$1 root(');

	// \pmod{n} → `(mod n)` précédé d'un cadratin, comme LaTeX ; \bmod → mod
	result = result.replace(
		/\\pmod\s*\{([^{}]*)\}/g,
		(_m, modulus: string) => ` quad (mod ${modulus.trim()})`
	);
	result = replaceLatexCmd(result, 'bmod', 'mod');

	// Convert known functions: \sin, \cos, \tan, \log, \ln, \exp, etc.
	// Remove backslash - Typst recognizes these directly
	const knownFunctions = [
		'sin',
		'cos',
		'tan',
		'cot',
		'sec',
		'csc',
		'arcsin',
		'arccos',
		'arctan',
		'sinh',
		'cosh',
		'tanh',
		'log',
		'ln',
		'exp',
		'lim',
		'sup',
		'inf',
		'min',
		'max',
		'det',
		'dim',
		'ker',
		'deg',
		'gcd',
		'mod',
		'arg'
	];
	for (const func of knownFunctions) {
		// Use replaceLatexCmd to add spaces when needed (prevents "xln" fusion
		// that implicit multiplication would split into "x l n" instead of "x ln")
		// noSpaceBeforeParen: sin(x) is correct Typst, no space needed before (
		result = replaceLatexCmd(result, func, func, { noSpaceBeforeParen: true });
	}

	// Convert Greek letters
	const greekLetters = [
		'alpha',
		'beta',
		'gamma',
		'delta',
		'epsilon',
		'zeta',
		'eta',
		'theta',
		'iota',
		'kappa',
		'lambda',
		'mu',
		'nu',
		'xi',
		'pi',
		'rho',
		'sigma',
		'tau',
		'upsilon',
		'phi',
		'chi',
		'psi',
		'omega',
		'Gamma',
		'Delta',
		'Theta',
		'Lambda',
		'Xi',
		'Pi',
		'Sigma',
		'Upsilon',
		'Phi',
		'Psi',
		'Omega'
	];
	// Variantes : Typst ne connaît pas `varphi` et ses pareilles, une seule faisait échouer
	// tout le PDF (V374). Son `phi` est déjà φ, son `epsilon` déjà ε.
	const greekVariants: [string, string][] = [
		['varepsilon', 'epsilon'],
		['vartheta', 'theta.alt'],
		['varpi', 'pi.alt'],
		['varrho', 'rho.alt'],
		['varsigma', 'sigma.alt'],
		['varphi', 'phi']
	];
	const greekNames: [string, string][] = [
		...greekLetters.map((letter): [string, string] => [letter, letter]),
		...greekVariants
	];
	for (const [letter, typstName] of greekNames) {
		const regex = new RegExp(`\\\\${letter}(?![a-zA-Z])`, 'g');
		// Collé à une lettre (`2k\pi`, `r\theta`), le nom grec formerait `kpi`, que le
		// produit implicite découpe ensuite en `k p i` : une espace l'en sépare.
		// Suivi d'une parenthèse (`\Omega(1\,;2)`), Typst lirait un APPEL de fonction
		// dont le `;` sépare des lignes d'arguments, et tout le PDF échouerait : une
		// espace après le nom en fait une simple parenthèse.
		// Collé à un groupe effacé plus tard (`{x}\pi` → `xpi`) ou suivi d'un chiffre ou d'un
		// groupe (`\alpha2` → identifiant inconnu `alpha2`, `\pi{x}` → `pix`) : même règle.
		// Un chiffre AVANT (`2\pi` → `2pi`) ne colle pas : un nombre n'entre pas dans un nom.
		result = result.replace(regex, (match: string, offset: number, str: string) => {
			const glued = /[\p{L}}]$/u.test(str.slice(Math.max(0, offset - 2), offset));
			const before = glued ? ' ' : '';
			const end = offset + match.length;
			const after = str[end] === '(' || gluesAfter(str, end) ? ' ' : '';
			return `${before}${typstName}${after}`;
		});
	}

	// Ellipsis (dots) - MUST be before \cdot conversion
	// Collés à une commande (`\times\cdots`), ils formaient `\timesdots.c` (V364)
	result = replaceLatexCmd(result, 'cdots', 'dots.c');
	result = replaceLatexCmd(result, 'vdots', 'dots.v');
	result = replaceLatexCmd(result, 'ddots', 'dots.down');
	result = result.replace(/\\ldots/g, '...');
	// \dots (et \dotsc, \dotsb, \dotsm d'amsmath) : sortait en texte « dots »
	result = result.replace(/\\dots[cbmio]?(?![a-zA-Z])/g, '...');

	// Convert arithmetic operators (using helper to add space before digits)
	result = replaceLatexCmd(result, 'cdot', 'dot.c');
	result = replaceLatexCmd(result, 'times', 'times');
	result = replaceLatexCmd(result, 'div', 'div');
	result = replaceLatexCmd(result, 'pm', 'plus.minus');
	result = replaceLatexCmd(result, 'mp', 'minus.plus');
	result = replaceLatexCmd(result, 'infty', 'infinity');

	// Négations : `\not` devant une relation → forme niée unique (`\not\subset` = `\nsubset`),
	// convertie avec les opérateurs d'ensembles. AVANT `\neq` (`/\\neq/` lirait `\nequiv`).
	// Sinon `\not` sortait en texte brut (« A"not" subset B »).
	result = result.replace(
		/\\not\s*(?:\\(in|ni|subseteq|subset|supseteq|supset|equiv|exists)(?![a-zA-Z])|(=))/g,
		(_m, rel: string | undefined) =>
			rel === undefined
				? '\\neq'
				: rel === 'in'
					? '\\notin'
					: rel === 'ni'
						? '\\notni'
						: `\\n${rel}`
	);
	result = replaceLatexCmd(result, 'nequiv', 'equiv.not');
	result = replaceLatexCmd(result, 'nexists', 'exists.not');

	// Convert comparison operators - ORDER MATTERS: slant/negated versions before regular
	result = replaceLatexCmd(result, 'nleqslant', 'lt.eq.slant.not');
	result = replaceLatexCmd(result, 'ngeqslant', 'gt.eq.slant.not');
	result = replaceLatexCmd(result, 'leqslant', 'lt.eq.slant');
	result = replaceLatexCmd(result, 'geqslant', 'gt.eq.slant');
	result = result.replace(/\\leq/g, '<=');
	result = result.replace(/\\le(?![a-z])/g, '<=');
	result = result.replace(/\\geq/g, '>=');
	result = result.replace(/\\ge(?![a-z])/g, '>=');
	result = result.replace(/\\neq/g, '!=');
	result = result.replace(/\\ne(?![a-z])/g, '!=');
	// Comparison operators that end with letters (using helper)
	result = replaceLatexCmd(result, 'approx', 'approx');
	result = replaceLatexCmd(result, 'equiv', 'equiv');
	result = replaceLatexCmd(result, 'sim', 'tilde.eq');

	// Double arrows - use placeholders (single arrows handled earlier)
	// Long versions must come BEFORE short versions (longer pattern first)
	result = result.replace(/\\Longleftrightarrow/g, '<<<ARROW_DOUBLE_LEFTRIGHT>>>');
	result = result.replace(/\\Longrightarrow/g, '<<<ARROW_DOUBLE_RIGHT>>>');
	result = result.replace(/\\Longleftarrow/g, '<<<ARROW_DOUBLE_LEFT>>>');
	result = result.replace(/\\Rightarrow/g, '<<<ARROW_DOUBLE_RIGHT>>>');
	result = result.replace(/\\Leftarrow/g, '<<<ARROW_DOUBLE_LEFT>>>');
	result = result.replace(/\\Leftrightarrow/g, '<<<ARROW_DOUBLE_LEFTRIGHT>>>');

	// Integrals - MUST be before \in conversion (otherwise \int becomes "int")
	// Order matters: longer commands first
	result = replaceLatexCmd(result, 'iiint', 'integral.triple');
	result = replaceLatexCmd(result, 'iint', 'integral.double');
	result = replaceLatexCmd(result, 'oint', 'integral.cont');
	result = replaceLatexCmd(result, 'int', 'integral');

	// Convert set operators
	result = replaceLatexCmd(result, 'notin', 'in.not');
	result = replaceLatexCmd(result, 'notni', 'in.rev.not');
	result = replaceLatexCmd(result, 'in', 'in');
	result = replaceLatexCmd(result, 'ni', 'in.rev');
	result = replaceLatexCmd(result, 'nsubseteq', 'subset.eq.not');
	result = replaceLatexCmd(result, 'nsubset', 'subset.not');
	result = replaceLatexCmd(result, 'nsupseteq', 'supset.eq.not');
	result = replaceLatexCmd(result, 'nsupset', 'supset.not');
	result = replaceLatexCmd(result, 'subseteq', 'subset.eq');
	result = replaceLatexCmd(result, 'subset', 'subset');
	result = replaceLatexCmd(result, 'supseteq', 'supset.eq');
	result = replaceLatexCmd(result, 'supset', 'supset');
	result = replaceLatexCmd(result, 'cup', 'union');
	result = replaceLatexCmd(result, 'cap', 'sect');
	result = replaceLatexCmd(result, 'setminus', '∖');
	result = replaceLatexCmd(result, 'emptyset', 'emptyset');
	// \varnothing (∅ rond de LaTeX) : Typst n'a qu'un ensemble vide, `emptyset`
	result = replaceLatexCmd(result, 'varnothing', 'emptyset');
	result = replaceLatexCmd(result, 'complement', '∁');

	// Connecteurs logiques : écrits en Unicode, entourés d'espaces (sortaient en texte brut,
	// « "neg" P », « P"wedge" Q »)
	result = result.replace(/\s*\\(?:neg|lnot)(?![a-zA-Z])\s*/g, ' ¬ ');
	result = result.replace(/\s*\\(?:wedge|land)(?![a-zA-Z])\s*/g, ' ∧ ');
	result = result.replace(/\s*\\(?:vee|lor)(?![a-zA-Z])\s*/g, ' ∨ ');

	// \operatorname{Card} → op("Card") : opérateur droit, nom entier. Sortait en
	// « "operatorname"C a r d ».
	result = result.replace(
		/\\operatorname\*?\s*\{([^{}]*)\}/g,
		(match: string, name: string, offset: number, str: string) =>
			padSymbol(`op("${name.trim()}")`, str, offset, match.length).replace(/ $/, '')
	);

	// Géométrie : écrits en Unicode, entourés d'espaces. Un nom Typst (`perp`) collé à la
	// commande suivante (`\perp\vec v` → `perparrow(v)`) formait un mot inconnu, et ces
	// commandes sortaient en texte brut (« perp », « parallel »).
	result = result.replace(/\s*\\perp(?![a-zA-Z])\s*/g, ' ⟂ ');
	result = result.replace(/\s*\\parallel(?![a-zA-Z])\s*/g, ' ∥ ');
	result = result.replace(/\\angle(?![a-zA-Z])\s*/g, '∠ ');
	result = result.replace(/\\triangle(?![a-zA-Z])\s*/g, '△ ');

	// Convert common symbols
	result = replaceLatexCmd(result, 'forall', 'forall');
	result = replaceLatexCmd(result, 'exists', 'exists');
	result = replaceLatexCmd(result, 'partial', 'diff');
	result = replaceLatexCmd(result, 'nabla', 'nabla');
	// i et j sans point, sous une flèche (`\vec{\imath}`, V402)
	result = replaceLatexCmd(result, 'imath', 'dotless.i');
	result = replaceLatexCmd(result, 'jmath', 'dotless.j');
	result = replaceLatexCmd(result, 'ell', 'ell'); // Script lowercase L (ℓ)
	result = replaceLatexCmd(result, 'prime', 'prime'); // Prime symbol (′)
	result = replaceLatexCmd(result, 'doubleprime', 'prime.double'); // Double prime (″)
	// Relations et flèches courantes, imprimées en texte brut par le filet de fin
	// (« "mid" », « "simeq" ») : noms Typst vérifiés par compilation (2026-10-13)
	result = replaceLatexCmd(result, 'mid', 'divides');
	result = replaceLatexCmd(result, 'simeq', 'tilde.eq');
	result = replaceLatexCmd(result, 'nearrow', 'arrow.tr');
	result = replaceLatexCmd(result, 'searrow', 'arrow.br');
	result = replaceLatexCmd(result, 'nwarrow', 'arrow.tl');
	result = replaceLatexCmd(result, 'swarrow', 'arrow.bl');
	result = replaceLatexCmd(result, 'longmapsto', 'arrow.r.long.bar');
	result = replaceLatexCmd(result, 'llbracket', 'bracket.l.double');
	result = replaceLatexCmd(result, 'rrbracket', 'bracket.r.double');

	result = result.replace(/\\textbf\s*{([^{}]*)}/g, 'bold("$1")');
	result = result.replace(/\\textit\s*{([^{}]*)}/g, 'italic("$1")');
	// Convert \textcolor{color}{content} -> #text(fill: color)[content]
	result = convertTextcolorCommand(result);
	// \boxed{…} → formule encadrée, même mécanisme que \textcolor (sortait « "boxed" »)
	result = convertContentCommand(result, 'boxed', '#box(stroke: 0.5pt, inset: 2pt)');
	// \phantom{…} → blanc de la largeur de son contenu (sortait « "phantom" », V373)
	result = convertContentCommand(result, 'phantom', '#hide');
	result = convertContentCommand(result, 'hphantom', '#hide');

	// ========================================================================
	// NEW CONVERSIONS - Must be BEFORE the catch-all
	// ========================================================================

	// 1. Align environments - remove delimiters
	// Handle: align, align*, aligned, aligned*, gather, gather*, equation, equation*, split, multline
	result = result.replace(/\\begin\{align\*?\}/g, '');
	result = result.replace(/\\end\{align\*?\}/g, '');
	result = result.replace(/\\begin\{aligned\*?\}/g, '');
	result = result.replace(/\\end\{aligned\*?\}/g, '');
	result = result.replace(/\\begin\{gather\*?\}/g, '');
	result = result.replace(/\\end\{gather\*?\}/g, '');
	result = result.replace(/\\begin\{equation\*?\}/g, '');
	result = result.replace(/\\end\{equation\*?\}/g, '');
	result = result.replace(/\\begin\{split\}/g, '');
	result = result.replace(/\\end\{split\}/g, '');
	result = result.replace(/\\begin\{multline\*?\}/g, '');
	result = result.replace(/\\end\{multline\*?\}/g, '');
	result = result.replace(/\\begin\{flalign\*?\}/g, '');
	result = result.replace(/\\end\{flalign\*?\}/g, '');

	// Debug: log any remaining \begin{...} patterns that weren't converted
	const beginMatch = result.match(/\\begin\{([^}]+)\}/);
	if (beginMatch) {
		logger.warn('convertLatexToTypstMath: unhandled \\begin environment', {
			environment: beginMatch[1],
			context: result.slice(Math.max(0, beginMatch.index! - 20), beginMatch.index! + 50)
		});
	}

	// 2. Underbrace/Overbrace: \underbrace{content}_{label} -> underbrace(content, label)
	// Must be BEFORE subscript/superscript conversion which would consume the _{label}
	result = convertUnderbrace(result, 'underbrace', '_');
	result = convertUnderbrace(result, 'overbrace', '^');

	// 3. Vectors and accents (1 argument) - use balanced brace matching for nested content
	result = convertLatexOneArgCommand(result, 'overrightarrow', 'arrow');
	result = convertLatexOneArgCommand(result, 'overleftarrow', 'arrow.l');
	result = convertLatexOneArgCommand(result, 'vec', 'arrow');
	result = convertLatexOneArgCommand(result, 'widehat', 'hat');
	result = convertLatexOneArgCommand(result, 'hat', 'hat');
	result = convertLatexOneArgCommand(result, 'bar', 'macron');
	result = convertLatexOneArgCommand(result, 'tilde', 'tilde');
	result = convertLatexOneArgCommand(result, 'dot', 'dot');
	result = convertLatexOneArgCommand(result, 'ddot', 'diaer');
	result = convertLatexOneArgCommand(result, 'overline', 'overline');
	result = convertLatexOneArgCommand(result, 'underline', 'underline');

	// 4. Number sets (blackboard bold) : R, N, Z, Q, C → symboles Typst doublés ; toute
	// autre lettre (`\mathbb{D}`, `\mathbb K`) → `bb(D)`. Sortait en « "mathbb"D ».
	result = result.replace(
		/\\mathbb\s*(?:\{\s*([^{}]*?)\s*\}|([A-Za-z0-9]))/g,
		(
			match: string,
			braced: string | undefined,
			bare: string | undefined,
			offset: number,
			str: string
		) => {
			const content = braced ?? bare ?? '';
			if (!content) return '';
			const symbol = /^[RNZQC]$/.test(content) ? content + content : `bb(${content})`;
			return padSymbol(symbol, str, offset, match.length);
		}
	);
	// French shortcuts for number sets (common in French math documents)
	// Must use word boundary (?![a-zA-Z]) to avoid matching \Natural, etc.
	result = result.replace(/\\R(?![a-zA-Z])/g, 'RR');
	result = result.replace(/\\N(?![a-zA-Z])/g, 'NN');
	result = result.replace(/\\Z(?![a-zA-Z])/g, 'ZZ');
	result = result.replace(/\\Q(?![a-zA-Z])/g, 'QQ');
	result = result.replace(/\\C(?![a-zA-Z])/g, 'CC');

	// MathLive special constants
	// \exponentialE -> Euler's number e (used by MathLive for proper semantic markup)
	// \imaginaryI -> imaginary unit i
	// IMPORTANT: Add space before e/i when preceded by a LETTER to prevent
	// variable fusion like "xe" being parsed as unknown variable (should be "x e")
	// Digits before e/i are fine (Typst handles "2e" as implicit multiplication)
	result = result.replace(/([a-zA-Z])\\exponentialE/g, '$1 e');
	result = result.replace(/\\exponentialE/g, 'e');
	result = result.replace(/([a-zA-Z])\\imaginaryI/g, '$1 i');
	result = result.replace(/\\imaginaryI/g, 'i');

	// Handle implicit multiplication with Euler's number e when NOT using \exponentialE
	// Pattern: letter followed by 'e' followed by '^' (exponent) should be "x e^..." not "xe^..."
	// This is common in expressions like "xe^{-x}" meaning "x times e^(-x)"
	// Must be done BEFORE subscript/superscript conversion to catch the ^ pattern
	result = result.replace(/([a-zA-Z])e\^/g, '$1 e^');

	// 5. Math text styles (1 argument) - use balanced brace matching for nested content
	// First: convert \mathrm{d}x → dif x (differential notation, before general \mathrm)
	result = result.replace(/\\mathrm\s*\{d\}\s*([a-zA-Z])/g, 'dif $1');
	result = convertLatexOneArgCommand(result, 'mathbf', 'bold');
	// Variantes du gras que MathLive affiche (`\bold`, `\boldsymbol`, `\bm`) : sans elles,
	// commande inconnue → « bold1 » en texte dans le PDF (corrigé de 1acb6d47)
	result = convertLatexOneArgCommand(result, 'boldsymbol', 'bold');
	result = convertLatexOneArgCommand(result, 'bm', 'bold');
	result = convertLatexOneArgCommand(result, 'bold', 'bold');
	// `\textbf{…}` sans accolade imbriquée est déjà `bold("…")` ; il reste ceux qui
	// entourent une commande (`\textbf{\textcolor{…}{1}}`) : gras mathématique
	result = convertLatexOneArgCommand(result, 'textbf', 'bold');
	result = convertLatexOneArgCommand(result, 'mathit', 'italic');
	result = convertLatexOneArgCommand(result, 'mathrm', 'upright');
	result = convertLatexOneArgCommand(result, 'mathcal', 'cal');
	result = convertLatexOneArgCommand(result, 'mathfrak', 'frak');

	// Debug: check if mathcal still remains after conversion
	if (result.includes('mathcal')) {
		logger.warn('convertLatexToTypstMath: mathcal still present after conversion', {
			preview: result.slice(0, 200)
		});
	}

	// 6. Sums and products
	result = replaceLatexCmd(result, 'sum', 'sum');
	result = replaceLatexCmd(result, 'prod', 'product');

	// Limits commands - Typst handles this automatically, just remove them
	result = result.replace(/\\limits/g, '');
	result = result.replace(/\\nolimits/g, '');

	// Display style commands - remove (Typst handles display mode differently)
	// IMPORTANT: Must be before other conversions to prevent \d being interpreted as escape
	result = result.replace(/\\textstyle/g, '');
	result = result.replace(/\\scriptstyle/g, '');
	result = result.replace(/\\scriptscriptstyle/g, '');

	// Limit operator
	result = replaceLatexCmd(result, 'lim', 'lim');

	// Arrow operators - handled via placeholders earlier to prevent "<-" confusion
	// Additional arrows not handled in the main placeholder section:
	result = result.replace(/\\longrightarrow/g, '<<<ARROW_LONG_RIGHT>>>');
	result = result.replace(/\\longleftarrow/g, '<<<ARROW_LONG_LEFT>>>');
	result = result.replace(/\\mapsto/g, '<<<ARROW_MAPSTO>>>');
	result = result.replace(/\\iff/g, '<<<ARROW_DOUBLE_LEFTRIGHT>>>');
	result = result.replace(/\\implies/g, '<<<ARROW_DOUBLE_RIGHT>>>');
	result = result.replace(/\\impliedby/g, '<<<ARROW_IMPLIED_BY>>>');

	// 7. Math spaces - ORDER MATTERS: qquad before quad
	// Add spaces around to prevent merging with adjacent letters (e.g., "a\:n" -> "a med n", not "amedn")
	result = result.replace(/\\qquad/g, ' wide ');
	result = result.replace(/\\quad/g, ' quad ');
	// Apostrophe après une espace (`\vec{u}\,'`) : sans base, Typst l'imprime en grand sur la
	// ligne. Une chaîne vide lui en donne une, et l'apostrophe reste en exposant.
	result = result.replace(/(\\[,:;])\s*(?=')/g, '$1""');
	result = result.replace(/\\,/g, ' thin ');
	result = result.replace(/\\:/g, ' med ');
	result = result.replace(/\\;/g, ' thick ');
	// Espace négative : Typst n'a pas de nom pour elle (V414). Marqueur, car `#h(-1em/6)`
	// serait découpé ou échappé par les règles qui suivent
	result = result.replace(/\\!/g, ' <<<NEGTHIN>>> ');
	// LaTeX control space `\ ` (as in `400\ \text{m}^2`): in Typst math a
	// backslash before a space is a LINE BREAK. `\\` pairs are matched first so
	// the line break `x \\ y` is left for step 10.
	// Espace de contrôle suivie d'une tabulation ou d'un retour à la ligne : idem.
	result = result.replace(/\\\\|\\[ \t\r\n]/g, (m) => (m === '\\\\' ? m : ' space '));

	// 8. LaTeX tilde (~) is a non-breaking space in math mode
	// In Typst math, ~ would be interpreted as tilde symbol, so convert to space
	result = result.replace(/~/g, ' ');

	// 10. Double backslash for line breaks (align environment)
	// Collé à une lettre (`x=1\\y=2`), le `\` restant formerait la commande `\y`, que la
	// suite imprimait en texte : une espace l'en sépare (`\ ` est aussi un saut en Typst).
	result = result.replace(/\\\\(?=[a-zA-Z])/g, '\\ ');
	result = result.replace(/\\\\/g, '\\');

	// ========================================================================
	// END NEW CONVERSIONS
	// ========================================================================

	// Prime après un indice : en LaTeX, `f_k'` met le prime sur f (f indice k,
	// prime en exposant). En Typst, `f_k'` le met sur l'indice (k'). On le
	// déplace avant l'indice : `f'_k`, que Typst rend comme LaTeX.
	result = result.replace(
		/([a-zA-Z])_([a-zA-Z0-9]|\{[^{}]*\})('+)/g,
		(_match, base: string, sub: string, primes: string) => `${base}${primes}_${sub}`
	);

	// Convert subscript and superscript braces to parentheses
	// LaTeX: x^{2n} or x_{ij}  ->  Typst: x^(2n) or x_(ij)
	// Use balanced brace matching to handle nested braces like P_{\overline{R_{n}}}
	result = convertSubscriptSuperscript(result, '^');
	result = convertSubscriptSuperscript(result, '_');

	// Add space after single-letter subscripts when followed by open parenthesis
	// Prevents Typst from parsing u_n(...) as u with subscript n(...)
	// LaTeX: u_n(1-x) means u subscript n, then parenthetical expression
	// Typst: u_n (1-x) - space needed to separate subscript from parenthesis
	result = result.replace(/_([a-zA-Z0-9])\(/g, '_$1 (');
	// Même règle pour un exposant d'une lettre : `e^x(x+1)` → `e^x (x+1)`. Sans l'espace,
	// Typst lit l'appel `x(x+1)` et met toute la parenthèse en exposant. Un chiffre
	// (`x^2(x-3)`) n'est jamais appelé : rien à faire.
	result = result.replace(/\^([a-zA-Z])\(/g, '^$1 (');

	// Add space after multi-character subscripts when followed by open parenthesis
	// Handles cases like P_(overline(R_(n)))(x) -> P_(overline(R_(n))) (x)
	// Must use balanced parenthesis matching to handle nested parens like overline(R_(n))
	result = addSpaceAfterSubscriptParens(result);

	// ========================================================================
	// UNKNOWN LATEX COMMANDS HANDLING
	// ========================================================================
	// Convert remaining backslash commands to Typst text to prevent compilation errors.
	// Pattern: \commandname (backslash followed by letters)
	// These are converted to quoted strings so they display visibly for debugging.
	const knownTypstKeywords = new Set([
		// Typst spacing commands (already converted, but might appear in edge cases)
		'thin',
		'med',
		'thick',
		'quad',
		'wide',
		// Escape sequences that should remain
		'n',
		't',
		'r'
	]);

	result = result.replace(/\\([a-zA-Z]+)/g, (match, cmdName: string) => {
		// Skip known Typst keywords
		if (knownTypstKeywords.has(cmdName)) {
			return match;
		}
		// Convert unknown LaTeX command to visible text
		// This prevents Typst compilation errors while making the issue visible
		logger.warn('convertLatexToTypstMath: unknown LaTeX command converted to text', {
			command: match,
			context: result.slice(0, 50)
		});
		return `"${cmdName}"`;
	});

	// ========================================================================
	// FRENCH DECIMAL COMMA HANDLING (Step 2 of 2)
	// ========================================================================
	// Convert the placeholder to Typst string comma: ","
	// Why "," (string) and not bare comma:
	// - In Typst math mode, bare comma is an argument separator with spacing
	// - String "," displays as literal comma without extra spacing
	// - This is the recommended approach per Typst GitHub issue #5272
	// Must be done AFTER \, -> thin conversion to avoid conflict.
	result = protectLrArguments(result);
	result = result.replace(/<<<DECIMAL_COMMA>>>/g, '","');

	// ========================================================================
	// CLEANUP: Fix malformed double subscripts
	// ========================================================================
	// If LaTeX source has x_{{n}} (double braces), it becomes x_(_(n)) after conversion
	// which is invalid Typst. Fix by removing the inner subscript operator.
	// Pattern: _( immediately followed by _( -> replace with just _(
	result = result.replace(/_\(_\(/g, '_(');

	// ========================================================================
	// ARROW HANDLING: Prevent "< -x" from becoming left arrow
	// ========================================================================
	// In Typst, `<-` is interpreted as a left arrow symbol.
	// But "< -x" (less than negative x) should NOT be an arrow.
	// We use placeholders for intentional arrows, then:
	// 1. Add space between < and - to prevent unintended arrows
	// 2. Restore intentional arrow placeholders
	result = result.replace(/<-/g, '< -'); // Fix "less than negative"
	result = result.replace(/<<<ARROW_RIGHT>>>/g, '->');
	result = result.replace(/<<<ARROW_LEFT>>>/g, '<-');
	result = result.replace(/<<<ARROW_LEFTRIGHT>>>/g, '<->');
	result = result.replace(/<<<ARROW_DOUBLE_RIGHT>>>/g, '=>');
	result = result.replace(/<<<ARROW_DOUBLE_LEFT>>>/g, '<=');
	result = result.replace(/<<<ARROW_DOUBLE_LEFTRIGHT>>>/g, '<=>');
	result = result.replace(/<<<ARROW_LONG_RIGHT>>>/g, '-->');
	result = result.replace(/<<<ARROW_LONG_LEFT>>>/g, '<--');
	result = result.replace(/<<<ARROW_MAPSTO>>>/g, '|->');
	result = result.replace(/<<<ARROW_IMPLIED_BY>>>/g, 'arrow.l.double');

	// ========================================================================
	// IMPLICIT MULTIPLICATION: Add spaces between adjacent letters
	// ========================================================================
	// In LaTeX: `nr` means n × r (implicit multiplication between variables)
	// In Typst: `nr` is an unknown variable; `n r` means n × r
	//
	// We need to split sequences of 2+ lowercase letters that aren't known
	// Typst symbols into individual letters with spaces.
	result = addImplicitMultiplicationSpaces(result);

	// ========================================================================
	// DIFFERENTIAL NOTATION: Convert dx, dy, dt etc. to dif x, dif y, dif t
	// ========================================================================
	// Typst's built-in "dif" operator produces an upright "d" with correct spacing,
	// which is the standard typographic convention for differentials in integrals.
	// Must be AFTER implicit multiplication which splits "dx" into "d x".
	// See: https://github.com/typst/typst/discussions/4165
	// Un d en exposant ou en indice (`\int_c^d f(x)`) est une lettre, pas une différentielle (V412)
	result = result.replace(/(?<![\^_]\s*)\bd ([a-zA-Z])\b/g, 'dif $1');

	// ========================================================================
	// FRENCH INTERVAL NOTATION: Replace brackets with symbol names
	// ========================================================================
	// French math uses reversed brackets for intervals: ]0;+∞[, [1;+∞[, etc.
	// In Typst math, literal [ and ] are parsed as delimiters that must be matched,
	// causing "unclosed delimiter" errors for reversed/half-open intervals.
	// Fix: replace brackets with Typst symbol names (bracket.l / bracket.r)
	// which render identically but are NOT parsed as delimiters.
	// Detect interval patterns by the semicolon separator (French notation).
	// Les lignes d'une matrice sont encore séparées par <<<MATROW>>>, pas par `;`.
	result = result.replace(
		/([[\]])\s*([^[\]]*?)\s*;\s*([^[\]]*?)\s*([[\]])/g,
		(_match: string, open: string, left: string, right: string, close: string) => {
			const openSym = open === '[' ? 'bracket.l' : 'bracket.r';
			const closeSym = close === '[' ? 'bracket.l' : 'bracket.r';
			// Leading/trailing spaces prevent variable fusion (e.g., "xbracket.l")
			return ` ${openSym} ${left} semi ${right} ${closeSym} `;
		}
	);

	// ========================================================================
	// BRACE HANDLING: Strip LaTeX grouping braces, restore visible braces
	// ========================================================================
	// In LaTeX, plain { } are invisible grouping. In Typst math, { } are visible
	// (set notation). After all \command{arg} conversions consumed their braces,
	// any remaining { } are just LaTeX grouping and must be removed.
	// Intentionally visible braces (\{, \left\{) were converted to placeholders earlier.
	// Une accolade effacée entre une lettre et une lettre ou un chiffre (`{x}{y}`, `{x}2`)
	// les recollerait en un identifiant inconnu (`xy`, `x2`) : elle devient une espace.
	result = result.replace(/[{}]+/g, (braces: string, offset: number, str: string) => {
		const before = str[offset - 1] ?? '';
		const after = str[offset + braces.length] ?? '';
		return /[A-Za-z]/.test(before) && /[A-Za-z0-9]/.test(after) ? ' ' : '';
	});
	// Restore visible braces as Typst symbols
	result = result.replace(/<<<VISIBLE_LBRACE>>>/g, ' brace.l ');
	result = result.replace(/<<<VISIBLE_RBRACE>>>/g, ' brace.r ');

	// ========================================================================
	// BRACKET SAFETY: Replace remaining raw [ ] with symbol names
	// ========================================================================
	// Raw [ ] in math output confuse the Typst parser when the math is inside
	// a content block [...] (e.g., in #enum items): ] prematurely closes the
	// content block, causing "expected comma" and "^ not valid in code" errors.
	// After French interval conversion above, any remaining [ ] come from
	// \left[...\right], \right[, or the original LaTeX equation.
	// Content block brackets (from \textcolor) use <<<CONTENT_L/R>>> placeholders.
	result = result.replace(/\[/g, ' bracket.l ');
	result = result.replace(/\]/g, ' bracket.r');

	// Prevent variable fusion: ensure bracket symbols are space-separated from
	// adjacent identifiers. Without this, "x[" becomes "xbracket.l" which Typst
	// parses as unknown variable "xbracket". The leading space in replacements above
	// handles most cases, but the French interval regex return value may also need it.
	result = result.replace(/([a-zA-Z0-9)])bracket\./g, '$1 bracket.');
	// Même risque après le symbole : « ]0 » donnerait « bracket.r0 », que Typst lit
	// comme un modificateur inconnu (« unknown symbol modifier ») et qui fait échouer
	// tout le document.
	result = result.replace(/(bracket\.[lr])(?=[a-zA-Z0-9])/g, '$1 ');

	// Restore content block brackets (from \textcolor conversion)
	// `;` final (comme `wrapInlineDetail`) : sans lui, un `(` collé après le bloc
	// (`\textcolor{…}{(x+3)}(4x-2)`) serait lu par Typst comme la suite de l'appel
	// (« invalid number suffix: x ») et tout le PDF échouerait. Typst consomme le `;`,
	// en math comme en texte (compilateur de la prod, lot « Calcul » d'automatismes-1spe).
	result = result.replace(/<<<CONTENT_L>>>/g, '[');
	result = result.replace(/<<<CONTENT_R>>>/g, '];');

	// ========================================================================
	// DOUBLE QUOTE AS DOUBLE PRIME (Step 2 of 2)
	// ========================================================================
	// Restore placeholder to Typst double prime symbol
	result = result.replace(/<<<DOUBLE_PRIME>>>/g, 'prime.double');

	// Marqueur de `\!` : un sixième de cadratin en moins, la valeur de LaTeX
	result = result.replace(/<<<NEGTHIN>>>/g, '#h(-1em/6)');

	// Marqueurs de `\displaystyle` (convertDisplayStyle)
	result = result.replace(/<<<DISPLAY_L>>>/g, 'display(#$');
	result = result.replace(/<<<DISPLAY_R>>>/g, '$)');

	// Marqueurs de `lr(…)` (pairLeftRight, protectLrArguments)
	result = result.replace(/<<<LR_SEMI>>>/g, 'semi');
	result = result.replace(/<<<PAREN_L>>>/g, 'paren.l');
	result = result.replace(/<<<PAREN_R>>>/g, 'paren.r');

	// ========================================================================
	// MATRIX PLACEHOLDER RESTORATION
	// ========================================================================
	result = result.replace(/<<<mat(\d+)>>>/g, (_, idx) => matPrefixes[parseInt(idx)]);
	result = result.replace(/<<<MATROW>>>/g, ';');

	// DIÈSE (Étape 2 sur 2). Un `\` juste devant est le saut de ligne d'un `\\` (règle 10) :
	// collé, il échapperait l'antislash du dièse (`\\#`) et `#` ouvrirait du code
	result = result.replace(/(\\?)<<<HASH>>>/g, (_m, lineBreak: string) =>
		lineBreak ? '\\ \\#' : '\\#'
	);

	// UNITÉS (Étape 2 sur 2)
	result = result.replace(/<<<UNIT(\d+)>>>/g, (_, idx) => unitPlaceholders[parseInt(idx)]);

	// TEXTE (Étape 2 sur 2)
	result = result.replace(/<<<TEXT(\d+)>>>/g, (_, idx) => textPlaceholders[parseInt(idx)]);

	// Final trim: bracket symbol insertions may add leading/trailing spaces
	result = result.trim();

	return result;
}

// ============================================================================
// UTILITIES
// ============================================================================

/**
 * Case à cocher d'un QCM sur papier (choix en cases des séries figées, `buildSerie`) :
 * le caractère ☐ est trop petit pour être coché au stylo, une boîte de 0,85 em le remplace ;
 * ☑ (corrigé) : la même boîte avec une coche. Sans crochets : le texte du corrigé repasse
 * par un échappement des crochets, qui casserait un `[…]`.
 */
const CASE_REGLAGES = 'width: 0.85em, height: 0.85em, stroke: 0.6pt, baseline: 0.1em';
export const CASE_VIDE_TYPST = `#box(${CASE_REGLAGES})`;
export const CASE_COCHEE_TYPST = `#box(${CASE_REGLAGES}, align(center + horizon, text(size: 0.8em, "✓")))`;

/**
 * Unité composée écrite dans le texte : `km/s`, `tr/min`, `€/kg`. Quatre lettres au plus de
 * chaque côté : un mot long (`entrée/sortie`) garde sa coupure. Une adresse entière est
 * reconnue d'abord et laissée telle quelle : un caractère en plus casserait le lien.
 */
const COMPOUND_UNIT =
	/https?:\/\/\S+|(?<![\p{L}/.:@_-])([\p{L}€%°]{1,4}[²³]?)\/(?=\p{L}{1,4}(?![\p{L}/]))/gu;

/**
 * Escape special Typst characters
 *
 * Characters to escape: # $ @ * _ ` [ ] < > \
 *
 * @param text - Text to escape
 * @returns Escaped text safe for Typst
 */
export function escapeTypst(text: string): string {
	// Characters that need escaping in Typst content mode
	const replacements: Record<string, string> = {
		'\\': '\\\\',
		'#': '\\#',
		$: '\\$',
		'@': '\\@',
		'*': '\\*',
		_: '\\_',
		'`': '\\`',
		'<': '\\<',
		'>': '\\>'
	};

	return (
		text
			.replace(/[\\#$@*_`<>]/g, (match) => replacements[match] || match)
			// `//` et `/*` ouvrent un commentaire Typst : la fin de la ligne disparaissait (L85).
			// Sauf après `:` : `https://…` est un lien pour Typst, pas un commentaire
			.replace(/(?<!:)\/(?=[/*\\])/g, '\\/')
			// Unité composée (« km/s ») : jamais coupée après la barre (V408)
			.replace(COMPOUND_UNIT, (match, unit: string | undefined) =>
				unit === undefined ? match : `${unit}/${WORD_JOINER}`
			)
			.replace(/☐/g, CASE_VIDE_TYPST)
			.replace(/☑/g, CASE_COCHEE_TYPST)
	);
}

/** Formule réduite à une case en pointillés : `\text{……}` (points de suspension ou points) */
const TABLE_CELL_BLANK = /^\s*\\text\{\s*([….]+)\s*\}\s*$/;

/**
 * Texte d'une cellule : échappé, sauf le gras markdown `**…**` rendu en
 * `#strong[…]` (la réponse d'une case texte au corrigé, `**0,3**`, s'affichait
 * avec ses astérisques).
 * Crochets compris : la cellule (ou le titre d'exercice) est posée dans un bloc
 * `[…]`, qu'un `]` du texte fermait, et le PDF ne compilait plus (L140).
 */
function escapeTableCellText(text: string): string {
	return text
		.split(/\*\*([^*\n]+)\*\*/)
		.map((part, i) =>
			i % 2 === 1 ? `#strong[${escapeTypstBrackets(part)}]` : escapeTypstBrackets(part)
		)
		.join('');
}

/**
 * Texte d'une cellule : `\~` (tilde littéral, cf. `restoreCellContent` du parseur)
 * s'écrit `\~` en Typst, où un `~` nu serait une espace insécable.
 */
function cellText(text: string): string {
	return text.split('\\~').map(escapeTableCellText).join('\\~');
}

/**
 * Formule en ligne `~…~` (syntaxe maison) → maths Typst. Partagée par le
 * paragraphe et la cellule de tableau : une formule sort pareil aux deux endroits.
 */
function customInlineMathToTypst(
	expression: string,
	genericFunctions: ResolvedTypstTranspilerOptions['genericFunctions'],
	language: string | undefined,
	capitalPairs: ResolvedTypstTranspilerOptions['capitalPairs']
): string {
	const latex = expressionToRawLatex(
		expression,
		'custom',
		genericFunctions,
		language,
		capitalPairs
	);
	return convertLatexToTypstMath(markDisplayFractions(latex));
}

/**
 * Process table cell content that may contain inline math
 *
 * Handles mixed content like "Value: $z_i$" by:
 * 1. Extracting inline math segments ($...$)
 * 2. Converting math with convertLatexToTypstMath
 * 3. Escaping only the text parts
 * 4. Reassembling with proper Typst math delimiters
 *
 * @param content - Cell content possibly containing inline math
 * Formule `~…~` (V10, 2026-10-10) : convertie comme dans un paragraphe. `$…$`
 * est lu d'abord, de gauche à droite : le `~` d'espace insécable à l'intérieur
 * d'un `$…$` (`1~\unit{h}`) n'ouvre pas de formule. `\~` reste du texte.
 *
 * Code `` `…` `` (V367, V368) : mis de côté avant tout le reste, donc jamais lu comme
 * une formule, un gras ou un marquage, puis reposé en texte brut Typst.
 *
 * @param language - Langue du document (`en` : point décimal ; sinon virgule)
 * @param genericFunctions - Fonctions déclarées de l'exercice (formules `~…~`)
 * @param capitalPairs - Sens de `AB` de l'exercice (formules `~…~`) ; absent : produit
 * @returns Processed content safe for Typst tables
 */
export function processTableCellContent(
	content: string,
	language?: string,
	genericFunctions?: ResolvedTypstTranspilerOptions['genericFunctions'],
	capitalPairs?: ResolvedTypstTranspilerOptions['capitalPairs']
): string {
	const codes: string[] = [];
	const withoutCode = content.replace(CELL_CODE_OR_MATH, (span: string, code?: string) => {
		if (code === undefined || codes.length >= CELL_CODE_MARKS) return span;
		// `\~` : tilde littéral, ré-échappé par `restoreCellContent` du parseur
		codes.push(`\`${unescapeMarkdown(code.replace(/\\~/g, '~'))}\``);
		return String.fromCodePoint(CELL_CODE_BASE + codes.length - 1);
	});
	const typst = cellContentWithoutCode(withoutCode, language, genericFunctions, capitalPairs);
	if (codes.length === 0) return typst;
	return typst.replace(
		/[\u{f0000}-\u{f0fff}]/gu,
		(mark) => codes[(mark.codePointAt(0) ?? 0) - CELL_CODE_BASE] ?? mark
	);
}

/** Une formule (laissée en place) ou un code (capturé), le premier ouvert l'emporte */
const CELL_CODE_OR_MATH = /\$[^$\n]+\$|(?<![\\~])~(?!~)[^~\n]+~(?!~)|`([^`\n]+)`/g;

/** Repères des codes mis de côté : un caractère à usage privé par code (4096 au plus) */
const CELL_CODE_BASE = 0xf0000;
const CELL_CODE_MARKS = 0x1000;

/** Contenu d'une cellule dont les codes sont remplacés par leurs repères. */
function cellContentWithoutCode(
	content: string,
	language?: string,
	genericFunctions?: ResolvedTypstTranspilerOptions['genericFunctions'],
	capitalPairs?: ResolvedTypstTranspilerOptions['capitalPairs']
): string {
	const masked = maskSpans(content, [CELL_MATH_SPANS]);
	if (!masked.includes(']{.')) {
		return cellPlainContent(content, language, genericFunctions, capitalPairs);
	}
	// Gras autour d'un marquage (`**[a]{.orange}**`) : lu avant lui, sinon ses `**`
	// tomberaient de part et d'autre du passage et s'imprimeraient tels quels. Les `**`
	// hors marquage sont appariés deux par deux, de gauche à droite (jamais le fermant
	// d'un gras avec l'ouvrant du suivant) ; ceux d'un passage sont lus avec lui.
	const parts: string[] = [];
	let lastIndex = 0;
	for (const [open, close] of boldPairsAroundMarks(masked)) {
		parts.push(
			cellMarkedContent(content.slice(lastIndex, open), language, genericFunctions, capitalPairs)
		);
		const inner = content.slice(open + 2, close);
		parts.push(
			`#strong[${masked.slice(open, close) === content.slice(open, close) ? '' : BOLD_MATH_RULE}${cellContentWithoutCode(inner, language, genericFunctions, capitalPairs)}]`
		);
		lastIndex = close + 2;
	}
	parts.push(cellMarkedContent(content.slice(lastIndex), language, genericFunctions, capitalPairs));
	return parts.join('');
}

/**
 * Paires `**…**` hors marquage qui contiennent un marquage `[…]{.…}` entier :
 * positions de l'ouvrant et du fermant, dans la cellule aux formules masquées.
 */
function boldPairsAroundMarks(masked: string): [number, number][] {
	const marks = [...masked.matchAll(new RegExp(SPAN_MARK_REGEX.source, SPAN_MARK_REGEX.flags))].map(
		(match) => [match.index, match.index + match[0].length] as const
	);
	const insideMark = (i: number) => marks.some(([start, end]) => i >= start && i < end);
	const delimiters: number[] = [];
	for (let i = masked.indexOf('**'); i >= 0; i = masked.indexOf('**', i + 2)) {
		if (!insideMark(i)) delimiters.push(i);
	}
	const pairs: [number, number][] = [];
	for (let k = 0; k + 1 < delimiters.length; k += 2) {
		const [open, close] = [delimiters[k], delimiters[k + 1]];
		if (marks.some(([start, end]) => start > open && end <= close)) pairs.push([open, close]);
	}
	return pairs;
}

/**
 * Morceau de cellule à marquages `[texte]{.…}` (texte coloré, ADR 0042 ; détail,
 * ADR 0017), cherchés hors formules ; chaque passage est rendu à son tour (il peut
 * en contenir un autre).
 */
function cellMarkedContent(
	content: string,
	language?: string,
	genericFunctions?: ResolvedTypstTranspilerOptions['genericFunctions'],
	capitalPairs?: ResolvedTypstTranspilerOptions['capitalPairs']
): string {
	const masked = maskSpans(content, [CELL_MATH_SPANS]);
	const parts: string[] = [];
	let lastIndex = 0;
	for (const match of masked.matchAll(new RegExp(SPAN_MARK_REGEX.source, SPAN_MARK_REGEX.flags))) {
		const start = match.index;
		const inner = content.slice(start + 1, start + 1 + match[1].length);
		const classes = parseSpanClasses(match[2]);
		parts.push(
			cellPlainContent(content.slice(lastIndex, start), language, genericFunctions, capitalPairs)
		);
		const rendered = cellContentWithoutCode(inner, language, genericFunctions, capitalPairs);
		// Classe inconnue : texte normal (le message au prof n'est qu'à l'écran)
		parts.push(wrapInlineDetail(wrapInlineColor(rendered, classes.color), classes.detail));
		lastIndex = start + match[0].length;
	}
	parts.push(cellPlainContent(content.slice(lastIndex), language, genericFunctions, capitalPairs));
	return parts.join('');
}

/** Dans un gras de cellule qui contient une formule : police mathématique grasse (V401) */
const BOLD_MATH_RULE = '#show math.equation: set text(weight: "bold");';

/** Formules d'une cellule (`$…$`, `~…~`), masquées avant de chercher un marquage */
const CELL_MATH_SPANS = /\$[^$\n]+\$|(?<![\\~])~(?!~)[^~\n]+~(?!~)/g;

/** Morceau de cellule sans marquage `[…]{.…}` : texte échappé, formules converties. */
function cellPlainContent(
	content: string,
	language?: string,
	genericFunctions?: ResolvedTypstTranspilerOptions['genericFunctions'],
	capitalPairs?: ResolvedTypstTranspilerOptions['capitalPairs']
): string {
	if (content === '') return '';
	// `$…$` ou `~…~` (sans retour à la ligne)
	const parts: string[] = [];
	let lastIndex = 0;
	const mathRegex = /\$([^$\n]+)\$|(?<![\\~])~(?!~)([^~\n]+)~(?!~)/g;
	let match;

	while ((match = mathRegex.exec(content)) !== null) {
		// Add text before this math segment (escaped)
		if (match.index > lastIndex) {
			parts.push(cellText(content.slice(lastIndex, match.index)));
		}

		if (match[2] !== undefined) {
			parts.push(
				`$${customInlineMathToTypst(match[2], genericFunctions, language, capitalPairs)}$`
			);
			lastIndex = match.index + match[0].length;
			continue;
		}

		// Case à remplir seule dans sa formule (`$\text{……}$`, cf. buildSerie) : en
		// texte. Une formule Typst seule sur sa ligne prend la hauteur serrée de ses
		// glyphes ; des points n'en ont presque pas et la cellule, alignée en haut,
		// les collait au bord supérieur au lieu de la ligne de base des voisines.
		const mathContent = match[1];
		const pointilles = TABLE_CELL_BLANK.exec(mathContent);
		if (pointilles) {
			parts.push(escapeTypst(pointilles[1]));
			lastIndex = match.index + match[0].length;
			continue;
		}

		// Convert and add the math segment
		// Nombres selon la langue du document (virgule en français, point en anglais)
		const typstMath = convertLatexToTypstMath(toLocaleDecimal(mathContent, language));
		parts.push(`$${typstMath}$`);

		lastIndex = match.index + match[0].length;
	}

	// Add remaining text after last math segment (escaped)
	if (lastIndex < content.length) {
		parts.push(cellText(content.slice(lastIndex)));
	}

	return parts.join('');
}

/**
 * Escape special characters for Typst bracket content
 *
 * Inside [...], we need to escape [ and ] additionally
 *
 * @param text - Text to escape
 * @returns Escaped text safe for Typst brackets
 */
export function escapeTypstBrackets(text: string): string {
	// First apply standard escaping
	let escaped = escapeTypst(text);

	// Then escape brackets
	escaped = escaped.replace(/\[/g, '\\[').replace(/\]/g, '\\]');

	return escaped;
}

/**
 * Resolve image path for Typst
 *
 * Converts relative paths to absolute or keeps URL as-is.
 *
 * NOTE: External URLs (http/https) are kept as-is here, but the Typst WASM
 * compiler cannot actually load them. The transpileImage function handles
 * this by generating a placeholder for external URLs instead.
 *
 * @param src - Image source (relative path or URL)
 * @param basePath - Base path for relative images
 * @returns Resolved image path for Typst
 */
export function resolveImagePath(src: string, basePath: string): string {
	// Keep URLs as-is (handled specially in transpileImage for WASM compatibility)
	if (src.startsWith('http://') || src.startsWith('https://')) {
		return src;
	}

	// Relative path
	if (basePath && !src.startsWith('/')) {
		return `${basePath}/${src}`;
	}

	return src;
}

/**
 * Generate minimal Typst document from markdown
 *
 * Convenience function that parses and generates in one step.
 * Useful for quick testing.
 *
 * @param markdown - Markdown text
 * @param options - Generator options
 * @returns Complete Typst document
 */
export async function markdownToTypst(
	markdown: string,
	options: TypstTranspilerOptions = {}
): Promise<string> {
	// Dynamic import to avoid circular dependency issues
	const { parseMarkdown } = await import('#lib/ubumark/parser/markdown-parser.ts');
	// Rendu réel des blocs ```figure, chargé À LA DEMANDE (import dynamique : il
	// n'entre pas dans le chunk des pages Markdown — voir figure-typst-registry.ts)
	await import('./figure-typst-setup');
	const ast = parseMarkdown(markdown);
	return generateTypst(ast, options);
}

/**
 * Une ligne d'ubumark (étiquette, élément) en Typst, dans le texte courant. Une ligne
 * que le parseur ne lit pas en paragraphe (`+`, `-`, `1.` : une liste ; `> 0` : une
 * citation) sort en chaîne Typst, telle qu'écrite — comme le repli d'`InlineMarkdown`.
 */
function inlineUbumarkTypst(text: string, options: ResolvedTypstTranspilerOptions): string {
	const blocks = parseMarkdown(text).children;
	const paragraph = blocks[0];
	if (paragraph?.type === 'paragraph' && blocks.length === 1) {
		return generateInlines(paragraph.children, options);
	}
	return `#"${text.replace(/\\/g, '\\\\').replace(/"/g, '\\"')}"`;
}

/** Largeur au plus d'un bloc dans un élément d'associer (celle d'une courbe `petite`) */
const ASSOCIER_BLOCK_WIDTH = '4.5cm';
/** Bloc large (tableau de variation, droite graduée…) : lisible à cette largeur */
const ASSOCIER_WIDE_BLOCK_WIDTH = '7cm';

/**
 * Ramène le contenu d'un élément d'associer à `width` au plus : mesuré à la
 * compilation, réduit d'un même facteur en largeur et en hauteur (texte compris),
 * jamais agrandi. `reflow` : la place prise est celle du bloc réduit. Un bloc qui
 * prend la largeur qu'on lui donne (tableau de variation : `block(width: 100%)`) se
 * mesure nul : il reçoit une boîte de `width`, sinon il élargirait la colonne et
 * éloignerait son numéro.
 */
function fitAssocierBlockTypst(body: string, width: string): string {
	return `#context { let body = [${body}]; let w = measure(body).width; if w > ${width} { let r = ${width} / w * 100%; scale(x: r, y: r, reflow: true, body) } else if w == 0pt { box(width: ${width}, body) } else { body } }`;
}

/**
 * Bloc ```associer : deux colonnes à relier au crayon. À gauche les éléments, un
 * point « • » au bout de chacun ; à droite les étiquettes, dans l'ordre où l'élève
 * les voit, un point devant chacune. Jamais la réponse (le corrigé d'une série
 * d'automatismes remplace le bloc par la liste des bonnes associations).
 */
function generateAssocierTypst(
	node: AssocierNode,
	options: ResolvedTypstTranspilerOptions
): string {
	if (node.errors.length > 0) return '';
	// Un élément contient un bloc d'affichage (courbe, figure, tableau… : outil 27) :
	// éléments numérotés (le corrigé d'une série dit « 1 → étiquette »), bloc en petit
	const numbered = node.items.some(associerItemHasBlock);
	const items = node.items.map((item, k) => {
		if (!numbered) return inlineUbumarkTypst(item, options);
		const body = associerItemHasBlock(item)
			? fitAssocierBlockTypst(
					parseMarkdown(item)
						.children.map((block) =>
							generateBlock(
								block.type === 'courbe' && block.spec
									? { ...block, spec: { ...block.spec, size: 'petite' } }
									: block,
								options
							)
						)
						.join('\n\n'),
					associerItemIsWide(item) ? ASSOCIER_WIDE_BLOCK_WIDTH : ASSOCIER_BLOCK_WIDTH
				)
			: inlineUbumarkTypst(item, options);
		return `#grid(columns: 2, column-gutter: 0.4em, align: horizon, [*${k + 1}.*], [${body}])`;
	});
	const labels = displayedAssocierLabels(node).map((label) => inlineUbumarkTypst(label, options));
	const rows = Math.max(items.length, labels.length);
	const cells: string[] = [];
	for (let k = 0; k < rows; k++) {
		const item = items[k];
		const label = labels[k];
		cells.push(
			// Rangée insécable : sans cela, une courbe qui ne tient plus en bas de page passe
			// à la suivante en laissant son numéro et son point derrière elle
			item === undefined ? '[]' : `grid.cell(breakable: false)[${item}]`,
			item === undefined ? '[]' : '[•]',
			'[]',
			label === undefined ? '[]' : '[•]',
			label === undefined ? '[]' : `[${label}]`
		);
	}
	return `#align(center, grid(columns: (auto, auto, 2.5cm, auto, auto), column-gutter: 0.4em, row-gutter: 0.9em, align: (right + horizon, center + horizon, center, center + horizon, left + horizon), ${cells.join(', ')}))`;
}

/** Largeur d'un trou (em) : celle de la plus longue étiquette, à peu près */
function trousHoleWidth(labels: readonly string[]): number {
	const visible = (label: string) =>
		label
			.replace(/\\[a-zA-Z]+/g, 'x')
			.replace(/[$*_{}\\^]/g, '')
			.trim().length;
	const longest = Math.max(0, ...labels.map(visible));
	return Math.min(14, Math.max(3, Math.ceil(longest * 0.6) + 1));
}

/**
 * Un morceau de texte d'un bloc trous en Typst, ses espaces de bord gardés (le
 * parseur les retirerait : « est » collerait au trou qui suit)
 */
function trousTextTypst(text: string, options: ResolvedTypstTranspilerOptions): string {
	if (text.trim() === '') return text === '' ? '' : ' ';
	const before = /^\s/.test(text) ? ' ' : '';
	const after = /\s$/.test(text) ? ' ' : '';
	return `${before}${inlineUbumarkTypst(text.trim(), options)}${after}`;
}

/**
 * Bloc ```trous : la réserve encadrée (étiquettes dans l'ordre où l'élève les
 * voit), puis le texte, chaque trou en pointillés de la largeur de la plus longue
 * étiquette, numéroté (le corrigé d'une série d'automatismes dit « 1 → étiquette »).
 * Jamais la réponse.
 */
function generateTrousTypst(node: TrousNode, options: ResolvedTypstTranspilerOptions): string {
	if (node.errors.length > 0) return '';
	const labels = displayedTrousLabels(node);
	const reserve = labels
		.map((label) => `trous-etiquette[${inlineUbumarkTypst(label, options)}]`)
		.join(', ');
	const lines = node.lines.map((line) =>
		line
			.map((segment) =>
				segment.kind === 'text'
					? trousTextTypst(segment.text, options)
					: `#trous-trou(${segment.hole + 1});`
			)
			.join('')
	);
	return [
		'#[',
		// Pas de justification (les trous étireraient les espaces) ; de la place pour écrire
		'#set par(justify: false, leading: 1.1em)',
		'#let trous-etiquette(body) = box(stroke: 0.6pt, inset: (x: 6pt, y: 4pt), radius: 3pt, body)',
		`#let trous-trou(numero) = box[#text(size: 0.7em, baseline: -0.3em)[#numero]#box(width: ${trousHoleWidth(labels)}em, repeat[.])]`,
		`#block(width: 100%, stroke: 0.6pt, inset: 8pt, radius: 3pt, align(center, grid(columns: ${Math.min(labels.length, TROUS_RESERVE_COLUMNS)}, column-gutter: 0.8em, row-gutter: 0.5em, align: horizon, ${reserve})))`,
		'',
		lines.join('\n\n'),
		']'
	].join('\n');
}

/**
 * Bloc ```ranger : les étiquettes encadrées, dans l'ordre où l'élève les voit,
 * puis une place vide (pointillés) par étiquette, séparées du signe ; l'enfant
 * écrit. Signe en mode math : `<` seul ouvrirait une étiquette Typst. En étapes
 * (`signe: aucun`) : étiquettes l'une sous l'autre, puis places numérotées sur
 * toute la largeur, en colonne.
 */
function generateRangerTypst(node: RangerNode, options: ResolvedTypstTranspilerOptions): string {
	if (node.errors.length > 0) return '';
	const labels = displayedLabels(node).map((label) => {
		const paragraph = parseMarkdown(label).children[0];
		const body =
			paragraph?.type === 'paragraph' ? generateInlines(paragraph.children, options) : '';
		return `ranger-etiquette[${body}]`;
	});
	if (node.sign === 'aucun') {
		const steps = labels.map((_, k) => `ranger-etape(${k + 1})`).join(', ');
		return [
			'#[',
			'#let ranger-etiquette(body) = box(stroke: 0.6pt, inset: (x: 6pt, y: 4pt), radius: 3pt, body)',
			'#let ranger-etape(numero) = grid(columns: (auto, 1fr), column-gutter: 0.5em, align: horizon, [#(str(numero) + ".")], box(width: 100%, height: 0.9cm, stroke: (paint: luma(120), dash: "dashed"), radius: 3pt))',
			`#grid(columns: 1, row-gutter: 0.4em, ${labels.join(', ')})`,
			'',
			`#grid(columns: 1, row-gutter: 0.8em, ${steps})`,
			']'
		].join('\n');
	}
	const sign = node.sign === '>' ? ', $>$, ' : ', $<$, ';
	// Grilles centrées en hauteur : signes au milieu des places, étiquettes alignées
	return [
		'#[',
		'#let ranger-etiquette(body) = box(stroke: 0.6pt, inset: (x: 6pt, y: 4pt), radius: 3pt, body)',
		'#let ranger-place = box(width: 1.8cm, height: 0.9cm, stroke: (paint: luma(120), dash: "dashed"), radius: 3pt)',
		`#align(center, grid(columns: ${labels.length}, column-gutter: 0.8em, align: horizon, ${labels.join(', ')}))`,
		'',
		`#align(center, grid(columns: ${2 * labels.length - 1}, column-gutter: 0.4em, align: horizon, ${labels.map(() => 'ranger-place').join(sign)}))`,
		']'
	].join('\n');
}
