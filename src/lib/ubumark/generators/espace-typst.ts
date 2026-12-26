/**
 * Bloc ```cubes → Typst
 * =====================
 *
 * Chaque face (ou carré de vue) est un `polygon` Typst natif, depuis la MÊME
 * scène que l'écran (`buildEspaceScene`) : mêmes sommets, même ordre de
 * dessin. Ni paquet, ni image. L'arête d'un cube mesure 1 cm.
 *
 * Noir sur blanc : trois gris imprimables (dessus le plus clair, côté le plus
 * foncé), contours noirs.
 *
 * Gestes (`dessiner:`, `retrouver:`) : les figures côte à côte, titrées.
 * `dessiner:` → la perspective et un quadrillage vide, à colorier au crayon ;
 * `retrouver:` → la vue de dessus vide (une hauteur à écrire par carreau) et les
 * vues données, sans perspective. `solved` (corrigé) : la vue coloriée, ou les
 * hauteurs du bloc.
 *
 * ```solide (lot 3) : traits pleins ou en tirets (`dash: "dashed"`), face
 * marquée en gris clair, noms et cotes, depuis `buildSolideScene` (la scène
 * de l'écran) ; section (lot 6) en orange clair. ```patron (lot 4) : contour, plis en trait fin, depuis
 * `buildPatronScene`.
 *
 * Gestes du patron (lot 5) : `designer:` → le patron, l'élève colorie au crayon ;
 * `completer:` → les faces données sur un quadrillage en pointillés, l'élève
 * dessine la face manquante. `solved` : les faces attendues, ou les faces
 * retirées du patron du prof, en gris.
 *
 * Geste du solide (`tracer: vecteur …`, chantier `solide-vecteur`, lot 2) : le
 * solide seul, l'élève trace la flèche ; `solved` : la flèche juste (`solideSolutionVector`).
 *
 * Un bloc en erreur devient le cadre neutre « Solide indisponible » — jamais
 * une erreur de compilation (une seule erreur Typst fait échouer toute la fiche).
 *
 * @module ubumark/generators/espace-typst
 */

import {
	ESPACE_CM_PER_UNIT,
	ESPACE_MARGIN,
	ESPACE_STROKE,
	buildEspaceScene,
	type EspaceFaceKind
} from '../utils/espace-scene';
import {
	ESPACE_UNAVAILABLE,
	type CubesView,
	type EspaceNode,
	type CubesSpec,
	type PatronSpec,
	type SolideSpec
} from '../types/espace';
import { drawingGridSize, viewGrid } from '../utils/cubes-gestes';
import {
	SOLIDE_DASH,
	SOLIDE_DOT_RADIUS,
	SOLIDE_LABEL_SIZE,
	buildSolideScene,
	solideLineStroke,
	type SolideLabel
} from '../utils/espace-solides';
import { PATRON_FOLD_STROKE, buildPatronScene, type PatronLine } from '../utils/espace-patrons';
import { expectedPatronAnswer, readCompleterAnswer } from '../utils/patron-gestes';
import { solideSolutionVector } from '../utils/solide-gestes';
import { authorColorTypst, resolveAuthorColor } from '#lib/theme/author-color.ts';

// ============================================================================
// CONSTANTES
// ============================================================================

const UNAVAILABLE_TYPST = `#block(stroke: 0.5pt + luma(160), inset: 6pt, radius: 3pt)[${ESPACE_UNAVAILABLE}]`;

/** Gris de chaque genre de face (0 noir, 255 blanc) : dessus clair, côté foncé */
export const ESPACE_LUMA: Record<EspaceFaceKind, number> = {
	dessus: 245,
	devant: 215,
	cote: 170,
	case: 255
};

/** Gris d'un carreau colorié du quadrillage (corrigé) */
const COLORED_LUMA = 150;

const VIEW_TITLES: Record<Exclude<CubesView, 'perspective'>, string> = {
	dessus: 'Vue de dessus',
	face: 'Vue de face',
	droite: 'Vue de droite',
	gauche: 'Vue de gauche'
};

// ============================================================================
// FONCTIONS
// ============================================================================

const cm = (units: number) => `${Number((units * ESPACE_CM_PER_UNIT).toFixed(4))}cm`;

const STROKE = `(paint: black, thickness: ${cm(ESPACE_STROKE)}, join: "round")`;

/** Un polygone Typst, placé dans sa boîte */
function polygonTypst(points: { x: number; y: number }[], luma: number): string {
	const at = points
		.map((p) => `(${cm(p.x + ESPACE_MARGIN)}, ${cm(p.y + ESPACE_MARGIN)})`)
		.join(', ');
	return `  #place(top + left, polygon(fill: luma(${luma}), stroke: ${STROKE}, ${at}))`;
}

/** Boîte de la taille d'un dessin de `width` × `height` unités, marge comprise */
function boxTypst(width: number, height: number, content: string[]): string {
	return [
		`#box(width: ${cm(width + 2 * ESPACE_MARGIN)}, height: ${cm(height + 2 * ESPACE_MARGIN)})[`,
		...content,
		']'
	].join('\n');
}

/** L'assemblage dessiné dans une vue (ou en perspective) */
function sceneTypst(spec: CubesSpec, view: CubesView): string {
	const scene = buildEspaceScene({ kind: 'cubes', heights: spec.heights, view });
	return boxTypst(
		scene.width,
		scene.height,
		scene.polygons.map((polygon) => polygonTypst(polygon.points, ESPACE_LUMA[polygon.kind]))
	);
}

/** Un assemblage en perspective, d'après ses seules hauteurs (étapes d'un ```motif de cubes) */
export function cubesPerspectiveTypst(heights: number[][]): string {
	return sceneTypst({ kind: 'cubes', heights, view: 'perspective' }, 'perspective');
}

/** Carré de 1 × 1 au coin (x, y) */
const unitSquare = (x: number, y: number) => [
	{ x, y },
	{ x: x + 1, y },
	{ x: x + 1, y: y + 1 },
	{ x, y: y + 1 }
];

/** Une figure titrée */
const titled = (title: string, figure: string) =>
	`#stack(dir: ttb, spacing: 0.2cm, align(center)[#text(size: 0.9em)[${title}]], ${figure.replace(/^#/, '')})`;

/** Quadrillage de `dessiner:` : vide, ou la vue coloriée à un carreau du bord */
function drawingTypst(spec: CubesSpec, view: Exclude<CubesView, 'perspective'>, solved: boolean) {
	const { rows, cols } = drawingGridSize(spec.heights, view);
	const wanted = viewGrid(spec.heights, view);
	const squares: string[] = [];
	for (let r = 0; r < rows; r++) {
		for (let c = 0; c < cols; c++) {
			const colored = solved && (wanted[r - 1]?.[c - 1] ?? false);
			squares.push(polygonTypst(unitSquare(c, r), colored ? COLORED_LUMA : ESPACE_LUMA.case));
		}
	}
	return boxTypst(cols, rows, squares);
}

/** Vue de dessus de `retrouver:` : une case par pile, vide ou avec sa hauteur */
function heightsTypst(spec: CubesSpec, solved: boolean): string {
	const content: string[] = [];
	spec.heights.forEach((row, r) =>
		row.forEach((h, c) => {
			if (h === 0) return;
			content.push(polygonTypst(unitSquare(c, r), ESPACE_LUMA.case));
			if (solved) {
				content.push(
					`  #place(top + left, dx: ${cm(c + ESPACE_MARGIN)}, dy: ${cm(r + ESPACE_MARGIN)}, box(width: ${cm(1)}, height: ${cm(1)}, align(center + horizon)[${h}]))`
				);
			}
		})
	);
	return boxTypst(spec.heights[0].length, spec.heights.length, content);
}

/** Les figures d'un bloc, côte à côte */
const sideBySide = (figures: string[]) =>
	figures.length === 1
		? figures[0]
		: `#stack(dir: ltr, spacing: 1cm, ${figures.map((f) => f.replace(/^#/, '')).join(', ')})`;

/** Gris d'une face marquée */
const MARKED_FACE_LUMA = 215;

/** Section (`section:`) : l'orange des figures, clair (lisible en noir et blanc) */
const SECTION_FILL = 'rgb(248, 200, 150)';

/** Droite, segment, angle droit donnés : le bleu des figures (`--color-fig-bleu` à l'écran) */
const DROITE_STROKE = 'rgb(37, 99, 235)';

/** Traits d'un solide dans une boule (`dedans:`), les couleurs de l'écran ; sans ton : noir */
const LINE_PAINTS = {
	equateur: 'luma(150)',
	dedans: DROITE_STROKE,
	triangle: 'rgb(182, 90, 0)'
};

/** Flèche juste d'un corrigé (`solved`) : le vert des autres corrigés */
const SOLUTION_STROKE = authorColorTypst(resolveAuthorColor('vert', 'vert'));

/**
 * Plans donnés (`plans:`) : le vert puis le violet des figures (`--color-fig-vert`,
 * `--color-fig-violet` à l'écran), le bord franc et l'intérieur clair
 */
const PLAN_STROKES = ['rgb(1, 134, 57)', 'rgb(147, 51, 234)'];
const PLAN_FILLS = ['rgb(179, 219, 196)', 'rgb(223, 194, 249)'];

/**
 * Un ```solide en perspective cavalière ; `solutionArrow` : rang de la flèche juste
 * (corrigé), peinte en vert
 */
function solideTypst(spec: SolideSpec, solutionArrow?: number): string {
	const scene = buildSolideScene(spec);
	const at = (p: { x: number; y: number }) =>
		`(${cm(p.x + ESPACE_MARGIN)}, ${cm(p.y + ESPACE_MARGIN)})`;
	const content: string[] = [];
	for (const fill of scene.fills) {
		content.push(
			`  #place(top + left, polygon(fill: luma(${MARKED_FACE_LUMA}), stroke: none, ${fill.map(at).join(', ')}))`
		);
	}
	if (scene.section) {
		content.push(
			`  #place(top + left, polygon(fill: ${SECTION_FILL}, stroke: none, ${scene.section.map(at).join(', ')}))`
		);
	}
	// Plans donnés : teintés sous les arêtes
	(scene.plans ?? []).forEach((plan, k) => {
		content.push(
			`  #place(top + left, polygon(fill: ${PLAN_FILLS[k % PLAN_FILLS.length]}, stroke: none, ${plan.fill.map(at).join(', ')}))`
		);
	});
	for (const line of scene.lines) {
		const dash = line.dashed ? `, dash: (${SOLIDE_DASH.map(cm).join(', ')})` : '';
		const thickness = cm(solideLineStroke(line));
		const [first, ...rest] = line.points;
		content.push(
			`  #place(top + left, curve(stroke: (paint: ${line.tone === undefined ? 'black' : LINE_PAINTS[line.tone]}, thickness: ${thickness}, cap: "round", join: "round"${dash}), curve.move(${at(first)}), ${rest.map((p) => `curve.line(${at(p)})`).join(', ')}))`
		);
	}
	// Bord des plans donnés : en couleur après les arêtes, un trait par morceau (caché ou non)
	(scene.plans ?? []).forEach((plan, k) => {
		for (const piece of plan.border) {
			const dash = piece.dashed ? `, dash: (${SOLIDE_DASH.map(cm).join(', ')})` : '';
			const [from, to] = piece.points;
			content.push(
				`  #place(top + left, curve(stroke: (paint: ${PLAN_STROKES[k % PLAN_STROKES.length]}, thickness: ${cm(solideLineStroke(piece))}, cap: "round"${dash}), curve.move(${at(from)}), curve.line(${at(to)})))`
			);
		}
	});
	// Droites données : en couleur après les arêtes, un trait par morceau (caché ou non) ;
	// segments et carrés d'angles droits donnés : du même bleu
	for (const piece of [...(scene.droites ?? []).flat(), ...(scene.segments ?? [])]) {
		const dash = piece.dashed ? `, dash: (${SOLIDE_DASH.map(cm).join(', ')})` : '';
		const [from, to] = piece.points;
		content.push(
			`  #place(top + left, curve(stroke: (paint: ${DROITE_STROKE}, thickness: ${cm(solideLineStroke(piece))}, cap: "round"${dash}), curve.move(${at(from)}), curve.line(${at(to)})))`
		);
	}
	// Graduations (`graduer:`) : un petit trait noir en travers du segment, à bouts droits
	for (const [from, to] of scene.ticks ?? []) {
		content.push(
			`  #place(top + left, curve(stroke: (paint: black, thickness: ${cm(ESPACE_STROKE)}, cap: "butt"), curve.move(${at(from)}), curve.line(${at(to)})))`
		);
	}
	// Flèches (vecteurs donnés, petites flèches des noms) : le trait, puis la pointe noire
	scene.arrows.forEach((arrow, k) => {
		const thickness = cm(arrow.small ? ESPACE_STROKE * 0.8 : ESPACE_STROKE);
		const paint = k === solutionArrow ? SOLUTION_STROKE : 'black';
		content.push(
			`  #place(top + left, curve(stroke: (paint: ${paint}, thickness: ${thickness}, cap: "round"), curve.move(${at(arrow.shaft[0])}), curve.line(${at(arrow.shaft[1])})))`,
			`  #place(top + left, polygon(fill: ${paint}, stroke: none, ${arrow.head.map(at).join(', ')}))`
		);
	});
	for (const dot of scene.dots) {
		content.push(
			`  #place(top + left, dx: ${cm(dot.x + ESPACE_MARGIN - SOLIDE_DOT_RADIUS)}, dy: ${cm(dot.y + ESPACE_MARGIN - SOLIDE_DOT_RADIUS)}, circle(radius: ${cm(SOLIDE_DOT_RADIUS)}, fill: black))`
		);
	}
	content.push(...labelsTypst(scene.labels));
	return boxTypst(scene.width, scene.height, content);
}

/** Les étiquettes (noms, numéros, cotes) d'une scène */
function labelsTypst(labels: SolideLabel[]): string[] {
	return labels.map((label) => {
		// Boîte large centrée sur le point : le texte s'y centre. Texte en chaîne :
		// en markup, Typst ferait de `O'` une apostrophe typographique
		const w = 2;
		const h = 1;
		// Indice d'un nom de vecteur (w1) : `sub`, comme \vec{w_{1}} de la phrase
		const body =
			label.sub === undefined
				? `, ${JSON.stringify(label.text)})`
				: `)[#${JSON.stringify(label.text)}#sub(${JSON.stringify(label.sub)})]`;
		return `  #place(top + left, dx: ${cm(label.at.x + ESPACE_MARGIN - w / 2)}, dy: ${cm(label.at.y + ESPACE_MARGIN - h / 2)}, box(width: ${cm(w)}, height: ${cm(h)}, align(center + horizon, text(size: ${cm(SOLIDE_LABEL_SIZE)}${body})))`;
	});
}

/** Un patron : contour, plis en trait fin, tirets ; `solved` : faces de `designer:` en gris */
function patronTypst(spec: PatronSpec, solved: boolean): string {
	const scene = buildPatronScene(spec);
	const at = (p: { x: number; y: number }) =>
		`(${cm(p.x + ESPACE_MARGIN)}, ${cm(p.y + ESPACE_MARGIN)})`;
	const content: string[] = [];
	const wanted = solved && spec.task?.kind === 'designer' ? spec.task.faces : [];
	// Faces attendues plus foncées que la face marquée (d'où part la question)
	for (const i of wanted) {
		content.push(
			`  #place(top + left, polygon(fill: luma(${COLORED_LUMA}), stroke: none, ${scene.faces[i].map(at).join(', ')}))`
		);
	}
	for (const fill of scene.fills) {
		content.push(
			`  #place(top + left, polygon(fill: luma(${MARKED_FACE_LUMA}), stroke: none, ${fill.map(at).join(', ')}))`
		);
	}
	const thickness = (line: PatronLine) =>
		cm(line.kind === 'pli' ? PATRON_FOLD_STROKE : ESPACE_STROKE);
	for (const line of scene.lines) {
		const dash = line.kind === 'cache' ? `, dash: (${SOLIDE_DASH.map(cm).join(', ')})` : '';
		const [first, ...rest] = line.points;
		content.push(
			`  #place(top + left, curve(stroke: (paint: black, thickness: ${thickness(line)}, cap: "round", join: "round"${dash}), curve.move(${at(first)}), ${rest.map((p) => `curve.line(${at(p)})`).join(', ')}))`
		);
	}
	for (const dot of scene.dots) {
		content.push(
			`  #place(top + left, dx: ${cm(dot.x + ESPACE_MARGIN - SOLIDE_DOT_RADIUS)}, dy: ${cm(dot.y + ESPACE_MARGIN - SOLIDE_DOT_RADIUS)}, circle(radius: ${cm(SOLIDE_DOT_RADIUS)}, fill: black))`
		);
	}
	content.push(...labelsTypst(scene.labels));
	return boxTypst(scene.width, scene.height, content);
}

/** Côté d'une case du quadrillage de `completer:`, en unités (1 cm) */
const COMPLETER_CELL = 1.2;

/**
 * Le quadrillage de `completer:` : les faces données, les autres cases en
 * pointillés ; `solved` : les faces retirées du patron du prof, en gris
 */
function completerTypst(spec: PatronSpec, solved: boolean): string {
	const frame = readCompleterAnswer(expectedPatronAnswer(spec)) ?? [];
	const dash = `(${SOLIDE_DASH.map(cm).join(', ')})`;
	const content: string[] = [];
	const square = (r: number, c: number) =>
		unitSquare(c, r).map((p) => ({ x: p.x * COMPLETER_CELL, y: p.y * COMPLETER_CELL }));
	const pointsAt = (points: { x: number; y: number }[]) =>
		points.map((p) => `(${cm(p.x + ESPACE_MARGIN)}, ${cm(p.y + ESPACE_MARGIN)})`).join(', ');
	frame.forEach((row, r) =>
		row.forEach((cell, c) => {
			if (cell === 0 || (cell === 2 && !solved)) {
				content.push(
					`  #place(top + left, polygon(fill: none, stroke: (paint: luma(150), thickness: ${cm(PATRON_FOLD_STROKE)}, dash: ${dash}), ${pointsAt(square(r, c))}))`
				);
			}
		})
	);
	frame.forEach((row, r) =>
		row.forEach((cell, c) => {
			if (cell === 1 || (cell === 2 && solved)) {
				content.push(polygonTypst(square(r, c), cell === 2 ? COLORED_LUMA : ESPACE_LUMA.case));
			}
		})
	);
	return boxTypst((frame[0]?.length ?? 0) * COMPLETER_CELL, frame.length * COMPLETER_CELL, content);
}

/**
 * Typst d'un bloc d'espace ; `solved` : corrigé d'un geste. Un bloc `solution: oui`
 * (corrigé d'une série imprimée : solide, outil 24 ; cubes et patron, outil 112) est
 * toujours dessiné résolu.
 */
export function generateEspaceTypst(node: EspaceNode, options: { solved?: boolean } = {}): string {
	const spec = node.spec;
	if (node.errors.length > 0 || spec === null) return UNAVAILABLE_TYPST;

	// Un bloc `solution: oui` (corrigé d'une série imprimée, outils 24 et 112) est toujours résolu
	const solved = (options.solved ?? false) || spec.solution === true;
	if (spec.kind === 'solide') {
		// Geste `tracer:` : le solide seul ; corrigé : la flèche juste, en vert, en plus des
		// vecteurs donnés (la juste vient juste après eux, avant les flèches du repère : indice `vectors.length`)
		const solution = solved ? solideSolutionVector(spec) : null;
		const drawn =
			solution === null
				? spec
				: { ...spec, vectors: [...spec.vectors, { ...solution, name: null }] };
		const typst = solideTypst(drawn, solution === null ? undefined : spec.vectors.length);
		return ['#align(center)[#block(breakable: false)[', typst, ']]'].join('\n');
	}
	if (spec.kind === 'patron') {
		const figure =
			spec.task?.kind === 'completer' ? completerTypst(spec, solved) : patronTypst(spec, solved);
		return ['#align(center)[#block(breakable: false)[', figure, ']]'].join('\n');
	}

	const task = spec.task;
	let figures: string[];
	if (task?.kind === 'dessiner') {
		figures = [
			sceneTypst(spec, 'perspective'),
			titled(VIEW_TITLES[task.view], drawingTypst(spec, task.view, solved))
		];
	} else if (task?.kind === 'retrouver') {
		figures = [
			titled(VIEW_TITLES.dessus, heightsTypst(spec, solved)),
			...task.views.map((view) => titled(VIEW_TITLES[view], sceneTypst(spec, view)))
		];
	} else {
		figures = [sceneTypst(spec, spec.view)];
	}
	return ['#align(center)[#block(breakable: false)[', sideBySide(figures), ']]'].join('\n');
}
