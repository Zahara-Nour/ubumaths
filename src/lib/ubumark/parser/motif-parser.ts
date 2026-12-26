/**
 * Bloc ```motif — parseur
 * =======================
 *
 * ```motif
 * pieces: jetons
 * etape:
 *   . o .
 *   o o o
 *   . o .
 * etape:
 *   …
 * ```
 *
 * - `pieces:` (obligatoire) : `jetons`, `allumettes` ou `cubes` (`pièces` accepté).
 * - `etape:` (2 à 5 fois, `étape` accepté), suivie de son dessin sur les lignes suivantes,
 *   en retrait. La DERNIÈRE étape est celle que l'élève construit.
 *   - `jetons` : `o` = un jeton, `.` = rien, séparés par des espaces (ou collés) ; rangées
 *     de même longueur.
 *   - `allumettes` : le dessin à la main, `+` = un coin, `-` = une allumette horizontale
 *     (entre deux `+`), `|` = une allumette verticale (sous un `+`) ; le dessin commence et
 *     finit par une rangée de coins. Les espaces comptent : le retrait commun est retiré.
 *   - `cubes` : les hauteurs des piles, vue de dessus, comme ```cubes : une rangée par ligne
 *     (la première AU FOND), un nombre de 0 à 6 par pile, séparés par des espaces (ou collés),
 *     `.` accepté pour 0 ; `/` sépare aussi les rangées (`1 2 / 0 1` sur une ligne).
 * - `solution: oui | non` (défaut `non`) : l'étape attendue dessinée (corrigé imprimé, cours).
 * - `case: N` : posée par le générateur (question seulement).
 * - Énoncé masqué d'une évaluation notée (`maskGestureAnswers`) : la dernière étape devient
 *   `etape: ? 3x5` (la taille de sa boîte, en cases, en points ou en piles) ; le dessin ne part pas
 *   au navigateur.
 *
 * Tout bloc lisible est une question (une case de réponse).
 *
 * @module ubumark/parser/motif-parser
 */

import { unnestedLine } from './nested-line';
import { specialBlockEnd } from './unclosed-block';
import { answerGridSize, boxOf, cropPieces } from '../utils/motif-answer';
import {
	MOTIF_LIMITS,
	MOTIF_PIECES,
	type MotifBlockRange,
	type MotifGrille,
	type MotifIssue,
	type MotifNode,
	type MotifPieces
} from '../types/motif';

// ============================================================================
// CONSTANTES
// ============================================================================

const MOTIF_BLOCK_START_REGEX = /^```motif\s*$/;
const BLOCK_END_REGEX = /^```\s*$/;

/** `clé: valeur` */
const KEY_LINE_REGEX = /^([A-Za-zÀ-ÿ]+)\s*:\s*(.*)$/;

/** Étape masquée : `? 3x5` */
const MASKED_STEP_REGEX = /^\?\s*(\d+)\s*x\s*(\d+)$/i;

/** Valeur d'une étape masquée */
export const MOTIF_MASQUEE = '?';

type Key = 'pieces' | 'etape' | 'solution' | 'case';

const KEY_NAMES: Key[] = ['pieces', 'etape', 'solution', 'case'];

/** Les clés du bloc, accents compris : une ligne qui commence par l'une d'elles n'est jamais du texte */
const BLOCK_KEYS: readonly string[] = [...KEY_NAMES, 'pièces', 'étape'];

const ENTIER = /^\d+$/;

const JETONS_CHARS = /^[o.]*$/;
const ALLUMETTES_CHARS = /^[+\-| ]*$/;
const CUBES_CHARS = /^[0-9.]$/;

// ============================================================================
// DÉTECTION
// ============================================================================

export function isMotifBlockStart(line: string): boolean {
	return MOTIF_BLOCK_START_REGEX.test(line);
}

/**
 * Blocs ```motif d'une liste de lignes (indices inclusifs, clôtures comprises). Fermé par un
 * ``` qui ne fait pas lire du texte comme contenu (Q66), sinon jusqu'à la première ligne vide.
 */
export function findMotifBlocks(lines: string[]): MotifBlockRange[] {
	const blocks: MotifBlockRange[] = [];
	let i = 0;
	while (i < lines.length) {
		if (isMotifBlockStart(lines[i])) {
			const { endIndex } = specialBlockEnd(
				lines,
				i,
				(line) => BLOCK_END_REGEX.test(line),
				BLOCK_KEYS
			);
			blocks.push({ startIndex: i, endIndex });
			i = endIndex;
		}
		i++;
	}
	return blocks;
}

/**
 * Les motifs à continuer d'un énoncé (une case de réponse chacun), délimités comme le
 * parseur : corps sans clôtures, fermeture, et `nested` pour un bloc en retrait ou cité
 * (l'élève ne pourrait pas y répondre : sa case n'est pas créée)
 */
export function findMotifsAConstruire(markdown: string): {
	startIndex: number;
	body: string[];
	closed: boolean;
	nested: boolean;
}[] {
	const lines = markdown.split('\n');
	const plain = lines.map(unnestedLine);
	const found: { startIndex: number; body: string[]; closed: boolean; nested: boolean }[] = [];
	let i = 0;
	while (i < plain.length) {
		if (isMotifBlockStart(plain[i])) {
			const { endIndex, closed } = specialBlockEnd(
				plain,
				i,
				(line) => BLOCK_END_REGEX.test(line),
				BLOCK_KEYS
			);
			// Le corps garde ses retraits relatifs (dessin des allumettes) : retiré du seul retrait du bloc
			const indent = lines[i].length - lines[i].trimStart().length;
			const body = lines
				.slice(i + 1, closed ? endIndex : endIndex + 1)
				.map((line) =>
					line.slice(0, indent).trim() === '' ? line.slice(indent) : unnestedLine(line)
				);
			found.push({ startIndex: i, body, closed, nested: lines[i] !== plain[i] });
			i = endIndex;
		}
		i++;
	}
	return found;
}

/** L'énoncé a-t-il un motif à continuer ? */
export function hasMotifAConstruire(markdown: string): boolean {
	return findMotifsAConstruire(markdown).length > 0;
}

// ============================================================================
// ANALYSE
// ============================================================================

/** Erreur d'une ligne, levée par les lecteurs de valeur */
class LineError extends Error {}

function normalizeKey(raw: string): Key | null {
	const plain = raw.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
	return KEY_NAMES.find((k) => k === plain) ?? null;
}

function lireOuiNon(value: string, key: string): boolean {
	const v = value.toLowerCase();
	if (v !== 'oui' && v !== 'non') throw new LineError(`${key} « ${value} » : choisis oui ou non`);
	return v === 'oui';
}

function lirePieces(value: string): MotifPieces {
	const v = value.toLowerCase();
	if ((MOTIF_PIECES as readonly string[]).includes(v)) return v as MotifPieces;
	throw new LineError(`pieces « ${value} » : jetons, allumettes ou cubes`);
}

/** Une étape lue : son dessin (lignes du bloc) ou sa taille (étape masquée) */
interface EtapeLue {
	line: number;
	rows: { text: string; line: number }[];
	masquee: { rows: number; cols: number } | null;
}

/** Le dessin sans son retrait commun, sans les lignes vides du bout */
function dessin(rows: EtapeLue['rows']): EtapeLue['rows'] {
	const kept = [...rows];
	while (kept.length > 0 && kept[kept.length - 1].text.trim() === '') kept.pop();
	while (kept.length > 0 && kept[0].text.trim() === '') kept.shift();
	const indents = kept
		.filter((r) => r.text.trim() !== '')
		.map((r) => r.text.length - r.text.trimStart().length);
	const indent = indents.length > 0 ? Math.min(...indents) : 0;
	return kept.map((r) => ({ ...r, text: r.text.slice(indent).trimEnd() }));
}

/** Étape de jetons : une case par caractère `o` ou `.` */
function lireJetons(rows: EtapeLue['rows'], rang: number): MotifGrille {
	const grid = rows.map((r) => {
		const text = r.text.replace(/\s+/g, '');
		if (text === '') {
			throw new LineError(`étape ${rang} : rangée vide (écris . pour une case sans jeton)`);
		}
		const bad = [...text].find((ch) => !JETONS_CHARS.test(ch));
		if (bad !== undefined) {
			throw new LineError(`caractère « ${bad} » inconnu : o pour un jeton, . pour rien`);
		}
		return [...text].map((ch) => ch === 'o');
	});
	const lengths = grid.map((row) => row.length);
	const unequal = lengths.findIndex((n) => n !== lengths[0]);
	if (unequal > 0) {
		throw new LineError(
			`étape ${rang} : rangées inégales (${lengths[0]} cases rangée 1, ${lengths[unequal]} rangée ${unequal + 1}) ; complète avec des .`
		);
	}
	const limits = MOTIF_LIMITS.jetons;
	if (lengths[0] > limits.colonnes) {
		throw new LineError(`étape ${rang} trop large : ${limits.colonnes} jetons de large au plus`);
	}
	if (grid.length > limits.rangees) {
		throw new LineError(`étape ${rang} trop haute : ${limits.rangees} rangées au plus`);
	}
	return { rows: grid.length, cols: lengths[0], cases: grid };
}

/** Ce qu'il faut à une place du dessin d'allumettes, selon la parité de sa rangée et de sa colonne */
function attenduA(y: number, x: number): string {
	if (y % 2 === 0) return x % 2 === 0 ? '+' : '-';
	return x % 2 === 0 ? '|' : '';
}

/** Étape d'allumettes : le dessin lui-même, une allumette par `-` ou `|` */
function lireAllumettes(rows: EtapeLue['rows'], rang: number): MotifGrille {
	for (const r of rows) {
		const bad = [...r.text].find((ch) => !ALLUMETTES_CHARS.test(ch));
		if (bad !== undefined) {
			throw new LineError(
				`caractère « ${bad} » inconnu : + pour un coin, - et | pour une allumette`
			);
		}
	}
	if (rows.length % 2 === 0) {
		throw new LineError(
			`étape ${rang} : le dessin commence et finit par une rangée de coins (+-+), une rangée de | entre deux`
		);
	}
	const widest = Math.max(...rows.map((r) => r.text.length));
	const cols = widest % 2 === 0 ? widest + 1 : widest;
	const grid = rows.map((r, y) =>
		Array.from({ length: cols }, (_, x) => {
			const ch = r.text[x] ?? ' ';
			if (ch === ' ') return false;
			if (ch !== attenduA(y, x)) {
				throw new LineError(
					`allumette mal placée (« ${r.text.trim()} ») : un - entre deux +, un | sous un + (ex. +-+-+ puis | | |)`
				);
			}
			return ch === '-' || ch === '|';
		})
	);
	const limits = MOTIF_LIMITS.allumettes;
	if ((cols - 1) / 2 > limits.colonnes) {
		throw new LineError(`étape ${rang} trop large : ${limits.colonnes} carrés de large au plus`);
	}
	if ((rows.length - 1) / 2 > limits.rangees) {
		throw new LineError(`étape ${rang} trop haute : ${limits.rangees} carrés de haut au plus`);
	}
	return { rows: rows.length, cols, cases: grid };
}

/** Étape de cubes : une pile par chiffre (sa hauteur), `.` pour 0 ; `/` sépare aussi les rangées */
function lireCubes(rows: EtapeLue['rows'], rang: number): MotifGrille {
	const limits = MOTIF_LIMITS.cubes;
	const lignes = rows.flatMap((r) => r.text.split('/'));
	const hauteurs = lignes.map((ligne) => {
		const text = ligne.replace(/\s+/g, '');
		if (text === '') {
			throw new LineError(`étape ${rang} : rangée vide (écris 0 pour une case sans pile)`);
		}
		const bad = [...text].find((ch) => !CUBES_CHARS.test(ch));
		if (bad !== undefined) {
			throw new LineError(
				`caractère « ${bad} » inconnu : une hauteur de 0 à ${limits.hauteur} par pile`
			);
		}
		return [...text].map((ch) => (ch === '.' ? 0 : Number(ch)));
	});
	const lengths = hauteurs.map((row) => row.length);
	const unequal = lengths.findIndex((n) => n !== lengths[0]);
	if (unequal > 0) {
		throw new LineError(
			`étape ${rang} : rangées inégales (${lengths[0]} piles rangée 1, ${lengths[unequal]} rangée ${unequal + 1}) ; complète avec des 0`
		);
	}
	if (hauteurs.some((row) => row.some((h) => h > limits.hauteur))) {
		throw new LineError(`étape ${rang} : ${limits.hauteur} cubes de haut au plus par pile`);
	}
	if (lengths[0] > limits.colonnes) {
		throw new LineError(`étape ${rang} trop large : ${limits.colonnes} piles de large au plus`);
	}
	if (hauteurs.length > limits.rangees) {
		throw new LineError(`étape ${rang} trop profonde : ${limits.rangees} rangées au plus`);
	}
	return {
		rows: hauteurs.length,
		cols: lengths[0],
		cases: hauteurs.map((row) => row.map((h) => h > 0)),
		hauteurs
	};
}

/**
 * Taille d'une étape masquée hors bornes : la grille de l'élève en dépend (une taille énorme
 * figerait le navigateur). Jetons : en cases ; allumettes : en points (carrés + 1) ; cubes : en piles.
 */
function maskedSizeError(size: { rows: number; cols: number }, kind: MotifPieces): string | null {
	const ecrit = `etape: ? ${size.rows}x${size.cols}`;
	if (size.rows < 1 || size.cols < 1) return `${ecrit} : au moins 1 rangée et 1 colonne`;
	const limits = MOTIF_LIMITS[kind];
	const extra = kind === 'allumettes' ? 1 : 0;
	const rows = limits.rangees + extra;
	const cols = limits.colonnes + extra;
	if (size.rows <= rows && size.cols <= cols) return null;
	return `${ecrit} : ${rows} rangées et ${cols} colonnes${kind === 'allumettes' ? ' de points' : ''} au plus`;
}

const NOMS_VIDES: Record<MotifPieces, string> = {
	jetons: 'un jeton (o)',
	allumettes: 'une allumette (- ou |)',
	cubes: 'un cube (une hauteur de 1 à 6)'
};

const LECTEURS: Record<MotifPieces, (rows: EtapeLue['rows'], rang: number) => MotifGrille> = {
	jetons: lireJetons,
	allumettes: lireAllumettes,
	cubes: lireCubes
};

/**
 * Analyser le texte d'un bloc (sans les clôtures).
 * Ligne 1 = première ligne après ```motif.
 */
export function parseMotifContent(source: string): MotifNode {
	const lines = source.split('\n');
	const errors: MotifIssue[] = [];
	const fail = (line: number, message: string) =>
		errors.push({ message: `Ligne ${line} : ${message}`, line });

	let pieces = null as MotifPieces | null;
	let solution = false as boolean;
	let caseIndex: number | undefined;
	const etapes: EtapeLue[] = [];
	const seen = new Map<Key, number>();
	let current: EtapeLue | null = null;
	let drawingBeforeStep = false;

	lines.forEach((line, index) => {
		const lineNo = index + 1;
		const text = line.trim();
		const match = KEY_LINE_REGEX.exec(text);
		if (!match) {
			// Ligne de dessin (vide comprise) de l'étape en cours
			if (current !== null) {
				current.rows.push({ text: line, line: lineNo });
			} else if (text !== '' && !drawingBeforeStep) {
				drawingBeforeStep = true;
				fail(
					lineNo,
					etapes.length === 0
						? 'dessin avant la première ligne etape:'
						: 'dessin hors d’une étape : il suit une ligne etape: (pas solution:, pieces: ni case:)'
				);
			}
			return;
		}
		const key = normalizeKey(match[1]);
		if (key === null) {
			fail(lineNo, `clé « ${match[1]} » inconnue (clés possibles : pieces, etape, solution)`);
			return;
		}
		const value = match[2].trim();
		if (key === 'etape') {
			const masked = MASKED_STEP_REGEX.exec(value);
			if (value !== '' && masked === null) {
				fail(lineNo, 'etape: seule sur sa ligne, le dessin sur les lignes suivantes, en retrait');
			}
			current = {
				line: lineNo,
				rows: [],
				masquee: masked ? { rows: Number(masked[1]), cols: Number(masked[2]) } : null
			};
			etapes.push(current);
			return;
		}
		current = null;
		const previous = seen.get(key);
		if (previous !== undefined) {
			fail(lineNo, `« ${key} » déjà donnée ligne ${previous}`);
			return;
		}
		seen.set(key, lineNo);
		try {
			switch (key) {
				case 'pieces':
					pieces = lirePieces(value);
					break;
				case 'solution':
					solution = lireOuiNon(value, 'solution');
					break;
				case 'case':
					if (!ENTIER.test(value)) throw new LineError(`case « ${value} » : numéro de case entier`);
					caseIndex = Number(value);
					break;
			}
		} catch (e) {
			if (!(e instanceof LineError)) throw e;
			fail(lineNo, e.message);
		}
	});

	if (!seen.has('pieces')) {
		fail(1, 'il manque la ligne pieces: (jetons, allumettes ou cubes)');
	}
	if (etapes.length < MOTIF_LIMITS.etapesMin) {
		fail(
			1,
			`il faut au moins ${MOTIF_LIMITS.etapesMin} étapes (les données, puis celle à construire), ${etapes.length} donnée${etapes.length > 1 ? 's' : ''}`
		);
	}
	if (etapes.length > MOTIF_LIMITS.etapesMax) {
		fail(etapes[MOTIF_LIMITS.etapesMax].line, `${MOTIF_LIMITS.etapesMax} étapes au plus`);
	}

	const withCase = caseIndex === undefined ? {} : { caseIndex };
	const kind: MotifPieces | null = pieces;
	if (errors.length > 0 || kind === null) {
		return { type: 'motif', source, spec: null, errors, ...withCase };
	}

	// Les étapes, une fois le genre de pièces connu
	const grilles: (MotifGrille | null)[] = etapes.map((etape, k) => {
		const rang = k + 1;
		if (etape.masquee !== null) {
			if (k !== etapes.length - 1) {
				fail(etape.line, 'etape: ? seulement pour la dernière étape (énoncé masqué)');
			} else if (etape.rows.some((r) => r.text.trim() !== '')) {
				fail(etape.line, 'etape: ? sans dessin');
			} else {
				const taille = maskedSizeError(etape.masquee, kind);
				if (taille !== null) fail(etape.line, taille);
			}
			return null;
		}
		const rows = dessin(etape.rows);
		if (rows.length === 0) {
			fail(etape.line, `étape ${rang} vide : dessine au moins ${NOMS_VIDES[kind]}`);
			return null;
		}
		try {
			const grille = LECTEURS[kind](rows, rang);
			if (!grille.cases.some((row) => row.some(Boolean))) {
				throw new LineError(`étape ${rang} vide : dessine au moins ${NOMS_VIDES[kind]}`);
			}
			return grille;
		} catch (e) {
			if (!(e instanceof LineError)) throw e;
			fail(etape.line, e.message);
			return null;
		}
	});

	const last = etapes[etapes.length - 1];
	if (errors.length > 0) return { type: 'motif', source, spec: null, errors, ...withCase };

	const donnees = grilles.slice(0, -1) as MotifGrille[];
	const attendue = grilles[grilles.length - 1];
	let boite: { rows: number; cols: number };
	if (attendue === null) {
		// Étape masquée : sa taille écrite
		boite = last.masquee!;
	} else {
		const cropped = cropPieces(attendue.cases, kind);
		boite = boxOf({ rows: cropped.length, cols: cropped[0].length, cases: cropped }, kind);
	}
	return {
		type: 'motif',
		source,
		spec: {
			pieces: kind,
			donnees,
			attendue,
			boite,
			grille: answerGridSize(boite, kind),
			solution
		},
		errors,
		...withCase
	};
}

/**
 * Analyser un bloc repéré dans les lignes d'un document : `end` EXCLU, la fence de fin pour un
 * bloc fermé, la ligne qui suit le bloc sinon.
 */
export function parseMotif(lines: string[], startIndex: number, end: number): { node: MotifNode } {
	const body = lines.slice(startIndex + 1, end);
	const node = parseMotifContent(body.join('\n'));
	const closed = end > startIndex && BLOCK_END_REGEX.test(lines[end] ?? '');
	if (closed) return { node };
	return {
		node: {
			...node,
			spec: null,
			errors: [
				...node.errors,
				{
					message: `Ligne ${body.length + 1} : bloc non fermé (\`\`\` manquant après la dernière ligne)`,
					line: body.length + 1
				}
			]
		}
	};
}
