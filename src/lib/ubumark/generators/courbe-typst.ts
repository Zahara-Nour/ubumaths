/**
 * Bloc ```courbe → Typst (cetz 0.3.0)
 * ===================================
 *
 * Dessine la MÊME scène que l'écran (`buildCourbeScene`) : mêmes polylignes,
 * mêmes points, mêmes bornes, mêmes termes de suites. Chaque primitive est précédée d'un commentaire
 * (`// trace f`, `// point A`…) qui permet de les compter dans les tests.
 *
 * ⚠️ En production, le PDF est compilé dans le navigateur par typst.ts
 * 0.6.1-rc5 : une seule erreur fait échouer TOUTE la fiche. D'où :
 * - noms de points en TEXTE italique (en mode math, `AB` serait une variable
 *   inconnue) ;
 * - indice d'un nom de courbe entre guillemets dès qu'il a plusieurs lettres ;
 * - bloc en erreur → cadre neutre « Figure indisponible », sans cetz.
 *
 * @module ubumark/generators/courbe-typst
 */

import { COURBE_COLORS, type CourbeLabel, type CourbeNode } from '../types/courbe';
import { namedColorTable, namedColorTypst } from '#lib/theme/named-colors.ts';
import { buildCourbeScene, type ScenePoint } from '../utils/courbe-scene';
import { fitCourbeFrame } from '../utils/courbe-frame';
import { COURBE_WIDTH_CM, POINT_NAME_GAP_CM } from '../utils/courbe-point-names';
import { cetzAnchor, labelDirection } from '#lib/geometry-core/rendering/label-placement.ts';
import { solvedOverlay } from '../utils/courbe-solution';

// ============================================================================
// CONFIGURATION
// ============================================================================

export interface CourbeTypstOptions {
	/** Langue du document : séparateur décimal des graduations */
	language?: string;
}

/** Largeur du cadre en cm ; une colonne de fiche fait ~8,7 cm. Partagée avec les diagrammes statistiques. */
export const WIDTH_CM = COURBE_WIDTH_CM;

/** Variante claire de la palette commune des figures : celle de l'écran en mode clair */
const TYPST_COLORS = namedColorTable(COURBE_COLORS, namedColorTypst);

/** Contour qui interrompt les tracés autour d'un texte : le même texte, dessiné dessous */
const HALO = ', stroke: 2.2pt + white';

const UNAVAILABLE =
	'#block(stroke: 0.5pt + luma(160), inset: 6pt, radius: 3pt)[Figure indisponible]';

// ============================================================================
// AIDE
// ============================================================================

/** Texte libre (titre d'axe) en chaîne Typst : jamais interprété comme du balisage */
function typstString(text: string): string {
	return `"${text.replace(/\\/g, '\\\\').replace(/"/g, '\\"')}"`;
}

function fmt(n: number): string {
	const s = n.toFixed(3).replace(/\.?0+$/, '');
	return s === '-0' || s === '' ? '0' : s;
}

/** Nom de courbe en math Typst, sans jamais produire de variable inconnue. */
function labelToTypst(label: CourbeLabel): string {
	const base = label.calligraphic ? `cal(${label.base})` : label.base;
	if (!label.sub) return `$${base}$`;
	const sub = /^([A-Za-z]|\d+)$/.test(label.sub) ? label.sub : `"${label.sub}"`;
	return `$${base}_(${sub})$`;
}

// ============================================================================
// GÉNÉRATEUR
// ============================================================================

/** Écart du nom d'un vecteur donné à sa flèche, en cm */
const VECTOR_LABEL_GAP = 0.22;

export function generateCourbeTypst(node: CourbeNode, options: CourbeTypstOptions = {}): string {
	if (!node.spec) return UNAVAILABLE;

	const scene = buildCourbeScene(node.spec, {
		locale: options.language === 'en' ? 'en' : 'fr'
	});
	const w = scene.window;
	const { width: W, height: H } = fitCourbeFrame(WIDTH_CM[node.spec.size], node.spec);
	const X = (x: number) => fmt(((x - w.xMin) / (w.xMax - w.xMin)) * W);
	const Y = (y: number) => fmt(((y - w.yMin) / (w.yMax - w.yMin)) * H);
	const P = (p: ScenePoint) => `(${X(p.x)}, ${Y(p.y)})`;

	/** Polyligne en coordonnées cm, sans doublons consécutifs dus à l'arrondi */
	const path = (points: ScenePoint[]): string => {
		const out: string[] = [];
		for (const p of points) {
			const coord = P(p);
			if (out[out.length - 1] !== coord) out.push(coord);
		}
		// Un morceau réduit à un point par l'arrondi reste une ligne valide
		if (out.length === 1) out.push(out[0]);
		return out.join(', ');
	};

	const lines: string[] = ['  import cetz.draw: *'];

	// Grille
	lines.push('  // grille');
	for (const x of scene.grid.xs) {
		lines.push(`  line((${X(x)}, 0), (${X(x)}, ${fmt(H)}), stroke: 0.3pt + luma(205))`);
	}
	for (const y of scene.grid.ys) {
		lines.push(`  line((0, ${Y(y)}), (${fmt(W)}, ${Y(y)}), stroke: 0.3pt + luma(205))`);
	}

	// Aires
	for (const area of scene.areas) {
		lines.push('  // aire');
		// `std.line` : dans le canevas, `line` est celui de cetz
		lines.push(
			area.hatched
				? `  line(${path(area.polygon)}, close: true, stroke: 0.6pt + ${TYPST_COLORS[area.color]}, fill: tiling(size: (5pt, 5pt))[#place(std.line(start: (0pt, 5pt), end: (5pt, 0pt), stroke: 0.6pt + ${TYPST_COLORS[area.color]}))])`
				: `  line(${path(area.polygon)}, close: true, stroke: none, fill: ${TYPST_COLORS[area.color]}.transparentize(78%))`
		);
	}

	// Axes
	const ax = Y(scene.axes.xAxisY);
	const ay = X(scene.axes.yAxisX);
	lines.push('  // axes');
	lines.push(
		`  line((0, ${ax}), (${fmt(W + 0.35)}, ${ax}), stroke: 0.6pt, mark: (end: ">", fill: black))`
	);
	// Avec un axe de droite, l'axe de gauche prend la couleur de sa série (outil 115)
	const right = scene.rightAxis;
	// Sans axe de droite, le Typst d'avant à l'identique (ni couleur ni `fill:` en plus)
	const leftPaint = right ? TYPST_COLORS[scene.dataColor] : null;
	const leftStroke = leftPaint ? ` + ${leftPaint}` : '';
	const leftFill = leftPaint ? `fill: ${leftPaint}, ` : '';
	lines.push(
		`  line((${ay}, 0), (${ay}, ${fmt(H + 0.35)}), stroke: 0.6pt${leftStroke}, mark: (end: ">", fill: ${leftPaint ?? 'black'}))`
	);
	if (right) {
		const paint = TYPST_COLORS[right.color];
		// Au-delà de la flèche de l'axe des abscisses (0,35 cm), sinon elle couvre le nombre du bas
		const RIGHT_LABEL_GAP = 0.45;
		lines.push('  // axe de droite');
		lines.push(
			`  line((${fmt(W)}, 0), (${fmt(W)}, ${fmt(H + 0.35)}), stroke: 0.6pt + ${paint}, mark: (end: ">", fill: ${paint}))`
		);
		for (const t of right.ticks) {
			const y = Y(t.value);
			lines.push(
				`  line((${fmt(W - 0.06)}, ${y}), (${fmt(W + 0.06)}, ${y}), stroke: 0.5pt + ${paint})`
			);
			lines.push(
				`  content((${fmt(W + RIGHT_LABEL_GAP)}, ${y}), anchor: "west", text(size: 6.5pt, fill: ${paint})[${t.label}])`
			);
		}
	}

	// Titres des axes (`axes:`) : au bout de chaque axe, du côté des flèches
	const titles = node.spec.axisTitles;
	if (titles?.x) {
		lines.push('  // titre axe x');
		lines.push(
			`  content((${fmt(W)}, ${fmt(Number(ax) + 0.08)}), anchor: "south-east", text(size: 7.5pt, ${typstString(titles.x)}))`
		);
	}
	if (titles?.y) {
		lines.push('  // titre axe y');
		// Axe y dans la moitié droite (fenêtre toute négative) : titre à sa gauche, sinon il sort du cadre
		const onRight = Number(ay) > W / 2;
		lines.push(
			`  content((${fmt(Number(ay) + (onRight ? -0.1 : 0.1))}, ${fmt(H + 0.3)}), anchor: "${onRight ? 'south-east' : 'south-west'}", text(size: 7.5pt, ${leftFill}${typstString(titles.y)}))`
		);
	}
	if (titles?.droite && right) {
		lines.push('  // titre axe de droite');
		lines.push(
			`  content((${fmt(W - 0.1)}, ${fmt(H + 0.3)}), anchor: "south-east", text(size: 7.5pt, fill: ${TYPST_COLORS[right.color]}, ${typstString(titles.droite)}))`
		);
	}

	// Graduations
	lines.push('  // graduations');
	// Courbe de données sous 0 : les nombres sous le cadre, les traits sur l'axe (outil 116)
	const xLabels = Y(scene.axes.xLabelsY);
	// Les nombres s'écrivent plus bas, par-dessus les tracés
	const numbers: string[] = [];
	const pushNumber = (at: string, anchor: string, label: string, style = '') => {
		for (const halo of [HALO, '']) {
			numbers.push(
				`  content(${at}, anchor: "${anchor}", text(size: 6.5pt${style}${halo})[${label}])`
			);
		}
	};
	for (const t of scene.ticks.x) {
		const x = X(t.value);
		lines.push(
			`  line((${x}, ${fmt(Number(ax) - 0.06)}), (${x}, ${fmt(Number(ax) + 0.06)}), stroke: 0.5pt)`
		);
		pushNumber(`(${x}, ${fmt(Number(xLabels) - 0.1)})`, 'north', t.label);
	}
	for (const t of scene.ticks.y) {
		const y = Y(t.value);
		lines.push(
			`  line((${fmt(Number(ay) - 0.06)}, ${y}), (${fmt(Number(ay) + 0.06)}, ${y}), stroke: 0.5pt${leftStroke})`
		);
		pushNumber(
			`(${fmt(Number(ay) - 0.1)}, ${y})`,
			'east',
			t.label,
			leftPaint ? `, fill: ${leftPaint}` : ''
		);
	}
	if (scene.originVisible) {
		pushNumber(`(${fmt(Number(ay) - 0.1)}, ${fmt(Number(ax) - 0.1)})`, 'north-east', 'O');
	}

	// Asymptotes
	for (const a of scene.asymptotes) {
		lines.push('  // asymptote');
		lines.push(
			`  line(${P(a.from)}, ${P(a.to)}, stroke: (paint: luma(110), thickness: 0.6pt, dash: "dashed"))`
		);
	}

	// Courbes
	for (const curve of scene.curves) {
		const dash = curve.dashed ? ', dash: "dashed"' : '';
		for (const poly of curve.polylines) {
			lines.push(`  // trace ${curve.functionName}`);
			lines.push(
				`  line(${path(poly)}, stroke: (paint: ${TYPST_COLORS[curve.color]}, thickness: 1.1pt, join: "round"${dash}))`
			);
		}
	}

	/** Disques des tracés : écrits après les nombres des axes, qui les couvriraient */
	const discs: string[] = [];

	// Courbe de données : ligne brisée, un disque par point visible
	for (const poly of scene.data.polylines) {
		lines.push('  // données');
		lines.push(
			`  line(${path(poly)}, stroke: (paint: ${TYPST_COLORS[scene.dataColor]}, thickness: 1.1pt, join: "round"))`
		);
	}
	for (const p of scene.data.marks) {
		discs.push('  // point de données');
		discs.push(
			`  circle(${P(p)}, radius: 0.06, fill: ${TYPST_COLORS[scene.dataColor]}, stroke: none)`
		);
	}
	// Série de droite (outil 115), déjà ramenée à l'échelle de gauche
	if (right) {
		const paint = TYPST_COLORS[right.color];
		for (const poly of right.polylines) {
			lines.push('  // données de droite');
			lines.push(
				`  line(${path(poly)}, stroke: (paint: ${paint}, thickness: 1.1pt, join: "round"))`
			);
		}
		for (const p of right.marks) {
			discs.push('  // point de données de droite');
			discs.push(`  circle(${P(p)}, radius: 0.06, fill: ${paint}, stroke: none)`);
		}
	}

	// Tangentes : droite en pointillés (couleur de la courbe) et point de contact
	for (const t of scene.tangents) {
		const color = TYPST_COLORS[t.color];
		for (const poly of t.line) {
			lines.push(`  // tangente ${t.functionName}`);
			lines.push(
				`  line(${path(poly)}, stroke: (paint: ${color}, thickness: 0.8pt, dash: "dashed"))`
			);
		}
		discs.push(`  // contact ${t.functionName}`);
		discs.push(`  circle(${P(t.point)}, radius: 0.05, fill: ${color}, stroke: none)`);
	}

	// Bornes du domaine
	for (const e of scene.endpoints) {
		const color = TYPST_COLORS[e.color];
		discs.push('  // borne');
		discs.push(
			`  circle(${P(e)}, radius: 0.065, fill: ${e.open ? 'white' : color}, stroke: 0.7pt + ${color})`
		);
	}

	// Escaliers : y = x, courbe de la relation, rappels, escalier, rangs
	for (const seq of scene.sequences) {
		const st = seq.staircase;
		if (!st) continue;
		const color = TYPST_COLORS[seq.color];
		for (const poly of st.diagonal) {
			lines.push('  // diagonale');
			lines.push(
				`  line(${path(poly)}, stroke: (paint: luma(110), thickness: 0.6pt, dash: "dashed"))`
			);
		}
		for (const poly of st.curve) {
			lines.push(`  // relation ${seq.name}`);
			lines.push(
				`  line(${path(poly)}, stroke: (paint: ${TYPST_COLORS[st.relationColor]}, thickness: 1.1pt, join: "round"))`
			);
		}
		for (const g of st.guides) {
			lines.push(`  // rappel ${seq.name}`);
			lines.push(
				`  line(${P(g.from)}, ${P(g.to)}, stroke: (paint: ${color}, thickness: 0.5pt, dash: "dotted"))`
			);
		}
		for (const poly of st.steps) {
			lines.push(`  // escalier ${seq.name}`);
			lines.push(
				`  line(${path(poly)}, stroke: (paint: ${color}, thickness: 0.9pt, join: "round"))`
			);
		}
		// Escalier à construire : u₀ marqué sur l'axe, l'élève trace la suite à la main
		if (st.start) {
			discs.push(`  // départ ${seq.name}`);
			discs.push(`  circle(${P(st.start)}, radius: 0.06, fill: ${color}, stroke: none)`);
		}
		// Sous les graduations de l'axe des abscisses
		for (const l of st.termLabels) {
			lines.push(`  // rang ${seq.name}`);
			lines.push(
				`  content((${X(l.x)}, ${fmt(Number(ax) - 0.38)}), anchor: "north", text(size: 7pt, fill: ${color})[$${seq.name}_(${l.n})$])`
			);
		}
	}

	// Nombres des axes, par-dessus les tracés : le contour blanc les garde lisibles
	lines.push('  // nombres', ...numbers, ...discs);

	// Termes des suites : un disque par terme, non reliés
	for (const seq of scene.sequences) {
		const color = TYPST_COLORS[seq.color];
		for (const t of seq.terms) {
			lines.push(`  // terme ${seq.name}`);
			lines.push(`  circle(${P(t)}, radius: 0.06, fill: ${color}, stroke: none)`);
		}
	}

	// Points nommés : nom en TEXTE italique (jamais en mode math)
	for (const p of scene.points) {
		lines.push(`  // point ${p.name}`);
		lines.push(`  circle(${P(p)}, radius: 0.05, fill: black, stroke: none)`);
		const dir = labelDirection(p.corner);
		const nameX = fmt(Number(X(p.x)) + dir.ux * POINT_NAME_GAP_CM);
		const nameY = fmt(Number(Y(p.y)) + dir.uy * POINT_NAME_GAP_CM);
		for (const halo of p.halo ? [HALO, ''] : ['']) {
			lines.push(
				`  content((${nameX}, ${nameY}), anchor: "${cetzAnchor(dir)}", text(size: 8pt, style: "italic"${halo})[${p.name}])`
			);
		}
	}

	// Vecteurs donnés : flèche noire, nom en italique près du milieu, à gauche du sens
	for (const v of scene.vectors) {
		lines.push(`  // vecteur ${v.name}`);
		lines.push(
			`  line(${P(v.from)}, ${P(v.to)}, stroke: 0.8pt + black, mark: (end: ">", fill: black))`
		);
		if (v.name === '') continue;
		const dx = Number(X(v.to.x)) - Number(X(v.from.x));
		const dy = Number(Y(v.to.y)) - Number(Y(v.from.y));
		const length = Math.hypot(dx, dy);
		const mx = (Number(X(v.from.x)) + Number(X(v.to.x))) / 2 - (dy / length) * VECTOR_LABEL_GAP;
		const my = (Number(Y(v.from.y)) + Number(Y(v.to.y))) / 2 + (dx / length) * VECTOR_LABEL_GAP;
		lines.push(`  content((${fmt(mx)}, ${fmt(my)}), text(size: 8pt, style: "italic")[${v.name}])`);
	}

	// Corrigé (`solution: oui`) : la réponse attendue, en vert (jamais dans l'énoncé)
	if (node.spec.solution) {
		const color = TYPST_COLORS.vert;
		const { marks, traces } = solvedOverlay(node.spec);
		for (const t of marks.filter((m) => m.name !== '')) {
			lines.push(`  // solution ${t.name}`);
			lines.push(`  circle(${P(t)}, radius: 0.06, fill: ${color}, stroke: none)`);
			lines.push(
				`  content((${fmt(Number(X(t.x)) + 0.08)}, ${fmt(Number(Y(t.y)) + 0.08)}), anchor: "south-west", text(size: 8pt, style: "italic", fill: ${color})[${t.name}])`
			);
		}
		for (const t of traces) {
			if (t.dashed) {
				lines.push('  // construction');
				const mark = t.arrow ? `, mark: (end: ">", fill: ${color})` : '';
				lines.push(
					`  line(${P(t.from)}, ${P(t.to)}, stroke: (paint: ${color}, thickness: 0.6pt, dash: "dashed")${mark})`
				);
			} else if (t.arrow) {
				lines.push('  // solution vecteur');
				lines.push(
					`  line(${P(t.from)}, ${P(t.to)}, stroke: 1pt + ${color}, mark: (end: ">", fill: ${color}))`
				);
			} else {
				lines.push('  // solution droite');
				lines.push(`  line(${P(t.from)}, ${P(t.to)}, stroke: 1pt + ${color})`);
			}
		}
		for (const p of marks.filter((m) => m.name === '')) {
			lines.push(`  circle(${P(p)}, radius: 0.06, fill: ${color}, stroke: none)`);
		}
	}

	// Noms des courbes
	for (const l of scene.curveLabels) {
		lines.push(`  // nom`);
		lines.push(
			`  content((${fmt(Number(X(l.x)) + 0.12)}, ${fmt(Number(Y(l.y)) + (l.below ? -0.12 : 0.12))}), anchor: "${l.below ? 'north-west' : 'south-west'}", text(size: 9pt, fill: ${TYPST_COLORS[l.color]})[${labelToTypst(l.label)}])`
		);
	}

	return `#import "@preview/cetz:0.3.0"\n\n#align(center, cetz.canvas({\n${lines.join('\n')}\n}))`;
}
