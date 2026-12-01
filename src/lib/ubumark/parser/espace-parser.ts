/**
 * Bloc ```cubes (nœud `espace`) — analyse du texte
 * ================================================
 *
 * ```cubes
 * hauteurs: 2 1 1 / 1 0 1      (rangées séparées par /)
 * vue: perspective | dessus | face | droite | gauche
 * ```
 *
 * ou les rangées en retrait sous la clé :
 *
 * ```cubes
 * hauteurs:
 *   2 1 1
 *   1 0 1
 * ```
 *
 * - `hauteurs:` (obligatoire) : la première rangée est AU FOND, la dernière
 *   DEVANT ; colonnes de gauche à droite ; chaque nombre est une hauteur
 *   entière de 0 à 6, au plus 6 rangées et 6 colonnes, toutes rangées de même
 *   longueur. Les rangées et colonnes entièrement vides AU BORD sont retirées
 *   (une variable à 0 ne décale pas le dessin) ; un trou intérieur reste.
 * - `vue:` (facultatif) : la perspective cavalière par défaut.
 * - `dessiner: face` (`dessus`, `droite`, `gauche`) : geste de l'élève, qui colorie
 *   la vue dans un quadrillage vide, à côté de la perspective.
 * - `retrouver: face, droite` : geste de l'élève, qui retrouve l'assemblage d'après
 *   ses vues (la vue de dessus, toujours donnée, sert de grille de saisie).
 *   Les deux gestes s'excluent, et excluent `vue:`. `case: N` y est posée par le
 *   générateur de questions (chantier `solides`, § 7).
 * - `solution: oui` (avec un geste, sans `case:`, outil 112) : la réponse dessinée, sans
 *   geste ni case — corrigé d'une série imprimée.
 * - `tourner: oui` (`non` par défaut, chantier `solides-3d`, lot 6) : l'élève peut
 *   faire tourner la perspective à l'écran. Valeur mal écrite, vue à plat
 *   (`vue: face`…) ou geste (`dessiner:`, `retrouver:`) : le bloc n'est PAS en
 *   erreur, phrase pour l'auteur (`rotationErrors`), dessin fixe.
 * - Une clé inconnue ou répétée est une erreur située. Dans un modèle de
 *   question, `{{a}}` est résolu AVANT : le bloc ne lit que des nombres.
 *
 * Une erreur ne fait pas disparaître le bloc (le nœud porte ses phrases).
 * Repérage et blocs non fermés : ceux de ```partage (Q63, Q66).
 *
 * La clôture ```solide (lot 3) est lue par `solide-parser.ts`, ```patron (lot 4)
 * par `patron-parser.ts`.
 *
 * @module ubumark/parser/espace-parser
 */

import { unnestedLine } from './nested-line';
import { MASKED_VALUE } from '../utils/masked-value';
import { specialBlockEnd } from './unclosed-block';
import { parseSolideContent } from './solide-parser';
import { parsePatronContent, readSolution } from './patron-parser';
import {
	CUBES_DRAWN_VIEWS,
	CUBES_KEYS,
	CUBES_LIMITS,
	CUBES_SIDE_VIEWS,
	CUBES_VIEWS,
	PATRON_KEYS,
	SOLIDE_KEYS,
	type CubesDrawnView,
	type CubesSideView,
	type CubesTask,
	type CubesView,
	type EspaceBlockRange,
	type EspaceKind,
	type EspaceNode
} from '../types/espace';

// ============================================================================
// CONSTANTES
// ============================================================================

const ESPACE_BLOCK_START_REGEX = /^```(cubes|solide|patron)\s*$/;
const BLOCK_END_REGEX = /^```\s*$/;

/** `clé: valeur` */
const KEY_LINE_REGEX = /^([A-Za-zÀ-ÿ]+)\s*:\s*(.*)$/;

const KEY_LIST = CUBES_KEYS.join(', ');
const HEIGHT_REGEX = /^\d+$/;
/** `?` dans les hauteurs, `vues:` : forme de l'énoncé masqué d'une évaluation, jamais écrite */
export const MASKED_CUBES_MESSAGE =
	'« ? » dans les hauteurs et vues: sont réservés à l’énoncé envoyé pendant une évaluation : écris les hauteurs';

const HEIGHT_HINT = `une hauteur est un nombre entier de 0 à ${CUBES_LIMITS.height}`;

/** `face 2 1 1 ; droite 1 2` : une vue donnée par entrée (énoncé masqué) */
const GIVEN_VIEW_REGEX = /^([a-zà-ÿ]+)\s+(\d+(?:\s+\d+)*)$/i;

/** Une ligne de geste (`dessiner:` ou `retrouver:`), qui fait du bloc une case */
const TASK_LINE_REGEX = /^(dessiner|retrouver)\s*:/i;

/**
 * Une ligne de geste d'un patron (`designer:` ou `completer:`, lot 5), accents
 * permis comme au parseur (`Compléter:` : sans eux, le bloc échappait au repérage,
 * sans case et sans masque en évaluation — revue de #2145)
 */
const PATRON_TASK_LINE_REGEX = /^(d[eé]signer|compl[eé]ter)\s*:/i;

/** Une ligne de geste d'un solide (`tracer:`, chantier `solide-vecteur`, lot 2) */
const SOLIDE_TASK_LINE_REGEX = /^tracer\s*:/i;

/** `solution: oui` : la réponse est dessinée, pas de geste (solide, outil 24 ; cubes, patron, outil 112) */
const SOLVED_LINE_REGEX = /^solution\s*:\s*oui$/i;

// ============================================================================
// DÉTECTION
// ============================================================================

export function isEspaceBlockStart(line: string): boolean {
	return ESPACE_BLOCK_START_REGEX.test(line);
}

/** Le genre d'un bloc d'espace, d'après sa ligne d'ouverture */
export function espaceKindOf(line: string): EspaceKind | null {
	const match = ESPACE_BLOCK_START_REGEX.exec(line);
	return match ? (match[1] as EspaceKind) : null;
}

/** Les clés d'un genre (fermeture d'un bloc non fermé) */
const keysOf = (line: string) => {
	const kind = espaceKindOf(line);
	return kind === 'solide' ? SOLIDE_KEYS : kind === 'patron' ? PATRON_KEYS : CUBES_KEYS;
};

/**
 * Blocs d'espace (```cubes, ```solide, ```patron) d'une liste de lignes (indices inclusifs,
 * clôtures comprises). Fermé par un ``` qui ne fait pas lire du texte comme
 * contenu (Q66), sinon jusqu'à la première ligne vide (Q63).
 */
export function findEspaceBlocks(lines: string[]): EspaceBlockRange[] {
	const blocks: EspaceBlockRange[] = [];
	let i = 0;
	while (i < lines.length) {
		if (isEspaceBlockStart(lines[i])) {
			const { endIndex } = specialBlockEnd(
				lines,
				i,
				(line) => BLOCK_END_REGEX.test(line),
				keysOf(lines[i])
			);
			blocks.push({ startIndex: i, endIndex });
			i = endIndex;
		}
		i++;
	}
	return blocks;
}

/** Un bloc d'espace à geste, délimité comme le parseur */
export interface EspaceToBuild {
	startIndex: number;
	body: string[];
	closed: boolean;
	nested: boolean;
}

/**
 * Les blocs d'espace à geste d'un genre dans un énoncé, délimités comme le
 * parseur : corps sans clôtures, fermeture, et `nested` pour un bloc en retrait
 * ou cité (l'élève ne pourrait pas y répondre : sa case n'est pas créée)
 */
function findEspaceToBuild(markdown: string, genre: EspaceKind): EspaceToBuild[] {
	const lines = markdown.split('\n');
	const plainLines = lines.map(unnestedLine);
	const taskLine = {
		cubes: TASK_LINE_REGEX,
		patron: PATRON_TASK_LINE_REGEX,
		solide: SOLIDE_TASK_LINE_REGEX
	}[genre];
	const found: EspaceToBuild[] = [];
	let i = 0;
	while (i < plainLines.length) {
		if (espaceKindOf(plainLines[i]) === genre) {
			const { endIndex, closed } = specialBlockEnd(
				plainLines,
				i,
				(line) => BLOCK_END_REGEX.test(line),
				{ cubes: CUBES_KEYS, patron: PATRON_KEYS, solide: SOLIDE_KEYS }[genre]
			);
			const body = plainLines.slice(i + 1, closed ? endIndex : endIndex + 1);
			// Un bloc résolu (`solution: oui`, outils 24 et 112) n'est pas à construire : sa
			// réponse est dessinée
			const solved = body.some((line) => SOLVED_LINE_REGEX.test(line.trim()));
			if (body.some((line) => taskLine.test(line.trim())) && !solved) {
				found.push({ startIndex: i, body, closed, nested: lines[i] !== plainLines[i] });
			}
			i = endIndex;
		}
		i++;
	}
	return found;
}

/** Les assemblages à geste (`dessiner:`, `retrouver:`) d'un énoncé */
export function findCubesToBuild(markdown: string): EspaceToBuild[] {
	return findEspaceToBuild(markdown, 'cubes');
}

/** L'énoncé a-t-il un assemblage à geste ? */
export function hasCubesToBuild(markdown: string): boolean {
	return findCubesToBuild(markdown).length > 0;
}

/** Les patrons à geste (`designer:`, `completer:`) d'un énoncé (lot 5) */
export function findPatronsToBuild(markdown: string): EspaceToBuild[] {
	return findEspaceToBuild(markdown, 'patron');
}

/** L'énoncé a-t-il un patron à geste ? */
export function hasPatronsToBuild(markdown: string): boolean {
	return findPatronsToBuild(markdown).length > 0;
}

/** Les solides à geste (`tracer:`) d'un énoncé (chantier `solide-vecteur`, lot 2) */
export function findSolidesToBuild(markdown: string): EspaceToBuild[] {
	return findEspaceToBuild(markdown, 'solide');
}

/** L'énoncé a-t-il un solide à geste ? */
export function hasSolidesToBuild(markdown: string): boolean {
	return findSolidesToBuild(markdown).length > 0;
}

// ============================================================================
// ANALYSE
// ============================================================================

/** Retire les accents et les majuscules */
function plain(text: string): string {
	return text.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
}

/** Une rangée écrite, avec la ligne du texte d'où elle vient */
interface WrittenRow {
	text: string;
	line: number;
}

/** Retire les rangées et colonnes entièrement vides AU BORD */
export function trimHeights(heights: number[][]): number[][] {
	const rows = heights;
	const nonEmptyRows = rows
		.map((row, r) => (row.some((h) => h > 0) ? r : -1))
		.filter((r) => r >= 0);
	if (nonEmptyRows.length === 0) return [];
	const rowStart = nonEmptyRows[0];
	const rowEnd = nonEmptyRows[nonEmptyRows.length - 1];
	const kept = rows.slice(rowStart, rowEnd + 1);
	const nonEmptyCols = kept[0]
		.map((_, c) => (kept.some((row) => row[c] > 0) ? c : -1))
		.filter((c) => c >= 0);
	const colStart = nonEmptyCols[0];
	const colEnd = nonEmptyCols[nonEmptyCols.length - 1];
	return kept.map((row) => row.slice(colStart, colEnd + 1));
}

/**
 * Analyser le texte d'un bloc (sans les clôtures).
 * Ligne 1 = première ligne après ```cubes (ou ```solide, ```patron).
 */
export function parseEspaceContent(source: string, genre: EspaceKind = 'cubes'): EspaceNode {
	if (genre === 'solide') {
		const { spec, errors, caseIndex, rotationErrors } = parseSolideContent(source);
		return {
			type: 'espace',
			genre,
			source,
			spec,
			errors,
			...(rotationErrors !== undefined && { rotationErrors }),
			...(caseIndex !== undefined && { caseIndex })
		};
	}
	if (genre === 'patron') {
		const { spec, errors, caseIndex } = parsePatronContent(source);
		return {
			type: 'espace',
			genre,
			source,
			spec,
			errors,
			...(caseIndex !== undefined && { caseIndex })
		};
	}
	const lines = source.split('\n');
	const errors: string[] = [];
	const fail = (line: number, message: string) => errors.push(`Ligne ${line} : ${message}`);

	const written: WrittenRow[] = [];
	let view: CubesView = 'perspective';
	let task: CubesTask | undefined;
	let caseIndex: number | undefined;
	let givenViews: Partial<Record<CubesSideView, number[]>> | undefined;
	/** `solution: oui` telle qu'elle est écrite (outil 112) */
	let solutionLine: { value: string; line: number } | undefined;
	const seen = new Map<string, number>();
	/** La ligne `tourner:` telle qu'elle est écrite */
	let turn: { value: string; line: number } | undefined;
	/** Les lignes sans clé qui suivent `hauteurs:` sont des rangées */
	let inHeights = false;

	lines.forEach((line, index) => {
		const text = line.trim();
		if (text === '') return;
		const lineNo = index + 1;
		const match = KEY_LINE_REGEX.exec(text);
		if (!match) {
			if (inHeights) {
				for (const row of text.split('/')) written.push({ text: row.trim(), line: lineNo });
				return;
			}
			fail(
				lineNo,
				`ligne « ${text} » non comprise (attendu : clé: valeur, ex. hauteurs: 2 1 / 1 0)`
			);
			return;
		}
		const key = plain(match[1]);
		const value = match[2].trim();
		inHeights = false;
		if (!(CUBES_KEYS as readonly string[]).includes(key)) {
			fail(lineNo, `clé « ${match[1]} » inconnue (clés possibles : ${KEY_LIST})`);
			return;
		}
		const previous = seen.get(key);
		if (previous !== undefined) {
			fail(lineNo, `« ${key} » déjà donnée ligne ${previous}`);
			return;
		}
		seen.set(key, lineNo);

		if (key === 'hauteurs') {
			inHeights = true;
			if (value !== '') {
				for (const row of value.split('/')) written.push({ text: row.trim(), line: lineNo });
			}
		} else if (key === 'dessiner') {
			const wanted = plain(value);
			if ((CUBES_DRAWN_VIEWS as readonly string[]).includes(wanted)) {
				task = { kind: 'dessiner', view: wanted as CubesDrawnView };
			} else {
				fail(
					lineNo,
					`dessiner « ${value} » : vue à dessiner inconnue (vues possibles : ${CUBES_DRAWN_VIEWS.join(', ')})`
				);
			}
		} else if (key === 'retrouver') {
			const views = readSideViews(value);
			if (typeof views === 'string') fail(lineNo, views);
			else task = { kind: 'retrouver', views };
		} else if (key === 'tourner') {
			turn = { value, line: lineNo };
		} else if (key === 'case') {
			if (/^\d+$/.test(value)) caseIndex = Number(value);
			else fail(lineNo, `case « ${value} » : numéro de case entier`);
		} else if (key === 'solution') {
			solutionLine = { value, line: lineNo };
		} else if (key === 'vues') {
			const views = readGivenViews(value);
			if (typeof views === 'string') fail(lineNo, views);
			else givenViews = views;
		} else {
			const wanted = plain(value);
			if ((CUBES_VIEWS as readonly string[]).includes(wanted)) {
				view = wanted as CubesView;
			} else {
				fail(lineNo, `vue « ${value} » inconnue (vues possibles : ${CUBES_VIEWS.join(', ')})`);
			}
		}
	});

	// Les hauteurs ; `?` : énoncé masqué d'une évaluation (un carreau occupé)
	let heights: number[][] = [];
	let masked = false;
	if (written.length === 0) {
		fail(1, 'il manque les hauteurs (ex. hauteurs: 2 1 1 / 1 0 1)');
	} else {
		let readable = true;
		const parsed: number[][] = [];
		for (const row of written) {
			const cells = row.text === '' ? [] : row.text.split(/\s+/);
			if (cells.length === 0) {
				fail(row.line, 'rangée vide (écris au moins une hauteur par rangée)');
				readable = false;
				continue;
			}
			const bad = cells.find(
				(cell) =>
					cell !== MASKED_VALUE && (!HEIGHT_REGEX.test(cell) || Number(cell) > CUBES_LIMITS.height)
			);
			if (bad !== undefined) {
				fail(row.line, `« ${bad} » : ${HEIGHT_HINT}`);
				readable = false;
				continue;
			}
			if (cells.includes(MASKED_VALUE)) masked = true;
			parsed.push(cells.map((cell) => (cell === MASKED_VALUE ? 1 : Number(cell))));
		}
		if (readable) {
			if (parsed.some((row) => row.length !== parsed[0].length)) {
				const odd = written[parsed.findIndex((row) => row.length !== parsed[0].length)];
				fail(odd.line, 'chaque rangée doit avoir le même nombre de cases');
			} else if (parsed.length > CUBES_LIMITS.rows) {
				fail(
					written[CUBES_LIMITS.rows].line,
					`${parsed.length} rangées : au plus ${CUBES_LIMITS.rows} rangées`
				);
			} else if (parsed[0].length > CUBES_LIMITS.cols) {
				fail(
					written[0].line,
					`${parsed[0].length} colonnes : au plus ${CUBES_LIMITS.cols} colonnes`
				);
			} else {
				heights = trimHeights(parsed);
				if (heights.length === 0) fail(written[0].line, 'assemblage vide (aucun cube)');
			}
		}
	}

	// Les gestes s'excluent, et excluent `vue:`
	const dessinerLine = seen.get('dessiner');
	const retrouverLine = seen.get('retrouver');
	const vueLine = seen.get('vue');
	if (dessinerLine !== undefined && retrouverLine !== undefined) {
		fail(
			retrouverLine,
			'dessiner: et retrouver: ne vont pas ensemble (un seul geste par assemblage)'
		);
	}
	const taskKey = dessinerLine !== undefined ? 'dessiner' : 'retrouver';
	const taskLine = dessinerLine ?? retrouverLine;
	if (vueLine !== undefined && taskLine !== undefined) {
		fail(
			vueLine,
			`vue: ne va pas avec ${taskKey}: (${taskKey === 'dessiner' ? 'la perspective est dessinée à côté du quadrillage' : 'les vues dessinées sont celles de retrouver:'})`
		);
	}
	const caseLine = seen.get('case');
	if (caseLine !== undefined && taskLine === undefined) {
		fail(caseLine, 'case: sans objet sans dessiner: ni retrouver:');
	}
	// Corrigé (`solution: oui`, outil 112) : la réponse dessinée ; seulement sur un geste, sans case
	const solved = readSolution(solutionLine, taskLine !== undefined, caseLine !== undefined, {
		task: 'dessiner: ni retrouver:',
		fail
	});

	// Énoncé masqué : `?` et `vues:` vont ensemble, avec retrouver: et ses vues
	const vuesLine = seen.get('vues');
	if (masked || vuesLine !== undefined) {
		const line = vuesLine ?? seen.get('hauteurs') ?? 1;
		const listed = task?.kind === 'retrouver' ? task.views : null;
		if (!masked || givenViews === undefined || listed === null) {
			if (errors.length === 0) fail(line, MASKED_CUBES_MESSAGE);
		} else if (heights.length > 0) {
			const given = givenViews;
			const sameViews =
				Object.keys(given).length === listed.length && listed.every((v) => given[v] !== undefined);
			const width = (view: CubesSideView) => (view === 'face' ? heights[0].length : heights.length);
			if (!sameViews || listed.some((view) => given[view]!.length !== width(view))) {
				fail(line, MASKED_CUBES_MESSAGE);
			}
		}
	}

	const withCase = caseIndex === undefined ? {} : { caseIndex };
	if (errors.length > 0 || heights.length === 0) {
		return { type: 'espace', genre, source, spec: null, errors, ...withCase };
	}

	// Rotation : une ligne `tourner:` qu'on ne peut pas suivre laisse le dessin fixe, sans
	// mettre le bloc en erreur
	let rotate = false;
	let rotationErrors: string[] | undefined;
	if (turn !== undefined) {
		const wanted = plain(turn.value);
		const { line } = turn;
		const refuse = (message: string) => {
			rotationErrors = [`Ligne ${line} : ${message}`];
		};
		if (wanted !== 'oui' && wanted !== 'non') refuse(`tourner « ${turn.value} » : oui ou non`);
		else if (wanted === 'oui') {
			if (task?.kind === 'retrouver') {
				refuse('tourner: oui ne va pas avec retrouver: (la perspective est cachée)');
			} else if (task?.kind === 'dessiner') {
				refuse(
					'tourner: oui ne va pas avec dessiner: (en tournant la perspective, l’élève recopierait la vue)'
				);
			} else if (view !== 'perspective') {
				refuse(`tourner: oui ne va pas avec vue: ${view} (un dessin à plat ne tourne pas)`);
			} else rotate = true;
		}
	}
	return {
		type: 'espace',
		genre,
		source,
		spec: {
			kind: 'cubes',
			heights,
			view,
			...(task && { task }),
			...(solved && { solution: true as const }),
			...(givenViews && masked && { givenViews }),
			...(rotate && { rotate: true as const })
		},
		errors,
		...(rotationErrors !== undefined && { rotationErrors }),
		...withCase
	};
}

/** `vues: face 2 1 1 ; droite 1 2` (énoncé masqué) ; une phrase d'erreur sinon */
function readGivenViews(value: string): Partial<Record<CubesSideView, number[]>> | string {
	const views: Partial<Record<CubesSideView, number[]>> = {};
	for (const item of value.split(';').map((part) => part.trim())) {
		const match = GIVEN_VIEW_REGEX.exec(item);
		const view = match ? plain(match[1]) : '';
		if (!match || !(CUBES_SIDE_VIEWS as readonly string[]).includes(view)) {
			return MASKED_CUBES_MESSAGE;
		}
		views[view as CubesSideView] = match[2].split(/\s+/).map(Number);
	}
	return views;
}

/** Les vues de `retrouver:` ; une phrase d'erreur si la liste est fausse */
function readSideViews(value: string): CubesSideView[] | string {
	const hint = `vues possibles : ${CUBES_SIDE_VIEWS.join(', ')}, séparées par des virgules`;
	const items = value
		.split(',')
		.map((item) => plain(item.trim()))
		.filter((item) => item !== '');
	if (items.length === 0) return `retrouver: quelles vues donner ? (${hint})`;
	const views: CubesSideView[] = [];
	for (const item of items) {
		if (item === 'dessus') {
			return 'retrouver: la vue de dessus est toujours donnée (c’est la grille où l’élève écrit les hauteurs) : liste les autres vues';
		}
		if (!(CUBES_SIDE_VIEWS as readonly string[]).includes(item)) {
			return `retrouver: vue « ${item} » inconnue (${hint})`;
		}
		if (views.includes(item as CubesSideView)) return `retrouver: vue « ${item} » donnée deux fois`;
		views.push(item as CubesSideView);
	}
	return views;
}

/**
 * Analyser un bloc repéré dans les lignes d'un document : `end` EXCLU, la
 * fence de fin pour un bloc fermé, la ligne qui suit le bloc sinon.
 */
export function parseEspace(
	lines: string[],
	startIndex: number,
	end: number
): { node: EspaceNode } {
	const body = lines.slice(startIndex + 1, end);
	const node = parseEspaceContent(body.join('\n'), espaceKindOf(lines[startIndex]) ?? 'cubes');
	const closed = end > startIndex && BLOCK_END_REGEX.test(lines[end] ?? '');
	if (closed) return { node };
	return {
		node: {
			...node,
			errors: [
				...node.errors,
				`Ligne ${body.length + 1} : bloc non fermé (\`\`\` manquant après la dernière ligne)`
			]
		}
	};
}
