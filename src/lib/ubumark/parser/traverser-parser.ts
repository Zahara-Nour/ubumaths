/**
 * Bloc ```traverser — parseur
 * ===========================
 *
 * ```traverser
 * grille: 3 x 3
 * opérations: +, −, ×, carré
 * contrôles: comparaison, distance, multiple
 * détour: oui
 * traverser: oui
 * ```
 *
 * - `grille: C x L` (obligatoire) : 2 à 4 colonnes, 2 à 4 lignes.
 * - `opérations:` (défaut `+, −, ×`) : au moins `+` ou `−` ; `carré` sans contrôle : moins de
 *   12 cases.
 * - `contrôles:` (défaut `aucun`) : `comparaison` (« > −4 »), `distance` (« |x − 2| < 5 »),
 *   `multiple` (« pair », « multiple de 3 ») ; au moins 6 cases.
 * - `détour: oui | non` (défaut `non`) : le bon chemin est plus long que le plus court ; au moins
 *   6 cases, et 3 x 3 avec des contrôles.
 * - `traverser: oui | non` (défaut `non`) : une question, l'élève trace le chemin.
 * - `solution: oui | non` (défaut `non`) : le bon chemin déjà tracé (corrigé imprimé, cours) ;
 *   pas avec `traverser: oui`.
 * - `graine: N` : posée par le générateur dans une question (`avecGrainesTraverser`) ; sans elle,
 *   la graine est tirée du texte du bloc (même texte, même grille).
 * - `case: N` : posée par le générateur (question seulement).
 *
 * Les tailles refusées sont celles où presque aucun tirage ne tient les règles ; pour toutes les
 * autres, au moins 1 tirage sur 1 000 convient (mesuré le 2026-12-26 sur les 1 176 réglages).
 *
 * @module ubumark/parser/traverser-parser
 */

import { unnestedLine } from './nested-line';
import { specialBlockEnd } from './unclosed-block';
import { tirerTraverser } from '../utils/traverser-moteur';
import { randomInt, type RandomSource } from '#lib/utils/random.ts';
import {
	TRAVERSER_MAX,
	TRAVERSER_MIN,
	type ReglagesTraverser,
	type SorteControle,
	type SorteOperation,
	type TraverserBlockRange,
	type TraverserIssue,
	type TraverserNode
} from '../types/traverser';

// ============================================================================
// CONSTANTES
// ============================================================================

const TRAVERSER_BLOCK_START_REGEX = /^```traverser\s*$/;
const BLOCK_END_REGEX = /^```\s*$/;

/** `clé: valeur` */
const KEY_LINE_REGEX = /^([A-Za-zÀ-ÿ]+)\s*:\s*(.*)$/;

/** `traverser: oui`, la ligne qui fait d'un bloc une question */
const TRAVERSER_OUI = /^traverser\s*:\s*oui\s*$/i;

/** `graine:`, déjà posée */
const GRAINE_LINE = /^\s*graine\s*:/i;

/** Lignes qui ne changent pas la grille (graine tirée du texte sans elles) */
const CASE_LINE = /^\s*case\s*:/i;

/** Graine posée par le générateur : 1 à 999 999 */
const GRAINE_MAX = 999_999;

/** Cases, au moins, pour des contrôles ou un détour */
const CASES_MIN = 6;

/** Cases, au moins, où « au carré » demande un contrôle : sinon les nombres s'envolent */
const CASES_CARRE_CONTROLE = 12;

type Key =
	'grille' | 'operations' | 'controles' | 'detour' | 'traverser' | 'solution' | 'graine' | 'case';

/** Sans accent : `opérations` et `operations` se lisent pareil */
const KEY_NAMES: Key[] = [
	'grille',
	'operations',
	'controles',
	'detour',
	'traverser',
	'solution',
	'graine',
	'case'
];

/** Les clés du bloc : une ligne qui commence par l'une d'elles n'est jamais du texte (Q66) */
const BLOCK_KEYS: readonly string[] = [...KEY_NAMES, 'opérations', 'contrôles', 'détour'];

const OPERATIONS: ReadonlyMap<string, SorteOperation> = new Map([
	['+', '+'],
	['-', '-'],
	['−', '-'],
	['×', '×'],
	['*', '×'],
	['x', '×'],
	['carre', 'carré']
]);
const ORDRE_OPERATIONS: SorteOperation[] = ['+', '-', '×', 'carré'];

const CONTROLES: ReadonlyMap<string, SorteControle> = new Map([
	['comparaison', 'comparaison'],
	['distance', 'distance'],
	['multiple', 'multiple']
]);
const ORDRE_CONTROLES: SorteControle[] = ['comparaison', 'distance', 'multiple'];

const ENTIER = /^\d+$/;

const sansAccent = (texte: string) => texte.normalize('NFD').replace(/\p{Diacritic}/gu, '');

// ============================================================================
// DÉTECTION
// ============================================================================

export function isTraverserBlockStart(line: string): boolean {
	return TRAVERSER_BLOCK_START_REGEX.test(line);
}

/**
 * Blocs ```traverser d'une liste de lignes (indices inclusifs, clôtures comprises). Fermé par un
 * ``` qui ne fait pas lire du texte comme contenu (Q66), sinon jusqu'à la première ligne vide.
 */
export function findTraverserBlocks(lines: string[]): TraverserBlockRange[] {
	const blocks: TraverserBlockRange[] = [];
	let i = 0;
	while (i < lines.length) {
		if (isTraverserBlockStart(lines[i])) {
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
 * Les grilles à traverser d'un énoncé (`traverser: oui`, une case chacune), délimitées comme le
 * parseur : corps sans clôtures, fermeture, et `nested` pour un bloc en retrait ou cité
 * (l'élève ne pourrait pas y répondre : sa case n'est pas créée)
 */
export function findGrillesATraverser(markdown: string): {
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
		if (isTraverserBlockStart(plain[i])) {
			const { endIndex, closed } = specialBlockEnd(
				plain,
				i,
				(line) => BLOCK_END_REGEX.test(line),
				BLOCK_KEYS
			);
			const body = plain.slice(i + 1, closed ? endIndex : endIndex + 1);
			if (body.some((line) => TRAVERSER_OUI.test(line.trim()))) {
				found.push({ startIndex: i, body, closed, nested: lines[i] !== plain[i] });
			}
			i = endIndex;
		}
		i++;
	}
	return found;
}

/** L'énoncé a-t-il une grille à traverser ? */
export function hasGrilleATraverser(markdown: string): boolean {
	return findGrillesATraverser(markdown).length > 0;
}

/**
 * Pose une graine (`graine: N`, tirée de `random`) dans chaque grille à traverser qui n'en a pas,
 * juste après son ouverture : chaque instance de la question a sa grille, et l'écran, le
 * corrigé et le juge lisent la même. Un bloc en retrait ou cité n'est pas touché (le
 * générateur le refuse).
 */
export function avecGrainesTraverser(markdown: string, random: RandomSource): string {
	const blocs = findGrillesATraverser(markdown).filter(
		(b) => !b.nested && !b.body.some((line) => GRAINE_LINE.test(line))
	);
	if (blocs.length === 0) return markdown;
	const lines = markdown.split('\n');
	// Du dernier au premier : les rangs des blocs précédents restent justes
	for (const bloc of [...blocs].reverse()) {
		lines.splice(bloc.startIndex + 1, 0, `graine: ${randomInt(1, GRAINE_MAX, random)}`);
	}
	return lines.join('\n');
}

// ============================================================================
// ANALYSE
// ============================================================================

/** Erreur d'une ligne, levée par les lecteurs de valeur */
class LineError extends Error {}

function normalizeKey(raw: string): Key | null {
	const lower = sansAccent(raw.toLowerCase());
	return KEY_NAMES.find((k) => k === lower) ?? null;
}

function lireOuiNon(value: string, key: string): boolean {
	const v = value.toLowerCase();
	if (v !== 'oui' && v !== 'non') throw new LineError(`${key} « ${value} » : choisis oui ou non`);
	return v === 'oui';
}

/** Graine d'un bloc sans `graine:` : tirée de son texte (hors `case:`), toujours la même */
function graineDuTexte(source: string): number {
	const texte = source
		.split('\n')
		.filter((line) => !CASE_LINE.test(line))
		.map((line) => line.trim())
		.join('\n');
	let h = 5381;
	for (let i = 0; i < texte.length; i++) h = (Math.imul(h, 33) + texte.charCodeAt(i)) >>> 0;
	return h;
}

/** Une liste de sortes (`+, −, ×`), rangée dans l'ordre du bloc, sans doublon */
function lireSortes<T>(
	value: string,
	connues: ReadonlyMap<string, T>,
	ordre: readonly T[],
	inconnue: (mot: string) => string
): T[] {
	const lues = new Set<T>();
	for (const mot of value.split(',').map((m) => m.trim())) {
		if (mot === '') throw new LineError('il manque un mot dans la liste (sépare par des virgules)');
		const sorte = connues.get(sansAccent(mot.toLowerCase()));
		if (sorte === undefined) throw new LineError(inconnue(mot));
		if (lues.has(sorte)) throw new LineError(`« ${mot} » écrite deux fois`);
		lues.add(sorte);
	}
	return ordre.filter((s) => lues.has(s));
}

/**
 * Analyser le texte d'un bloc (sans les clôtures).
 * Ligne 1 = première ligne après ```traverser.
 */
export function parseTraverserContent(source: string): TraverserNode {
	const lines = source.split('\n');
	const errors: TraverserIssue[] = [];
	const fail = (line: number, message: string) =>
		errors.push({ message: `Ligne ${line} : ${message}`, line });

	const r: ReglagesTraverser = {
		colonnes: 0,
		lignes: 0,
		operations: ['+', '-', '×'],
		controles: [],
		detour: false
	};
	let traverser = false as boolean;
	let solution = false as boolean;
	let graine: number | undefined;
	let caseIndex: number | undefined;
	const seen = new Map<Key, number>();

	lines.forEach((line, index) => {
		const text = line.trim();
		if (text === '') return;
		const lineNo = index + 1;
		const match = KEY_LINE_REGEX.exec(text);
		if (!match) {
			fail(lineNo, `ligne « ${text} » non comprise (attendu : clé: valeur, ex. grille: 3 x 3)`);
			return;
		}
		const key = normalizeKey(match[1]);
		const value = match[2].trim();
		if (key === null) {
			fail(
				lineNo,
				`clé « ${match[1]} » inconnue (clés possibles : grille, opérations, contrôles, détour, traverser, solution)`
			);
			return;
		}
		const previous = seen.get(key);
		if (previous !== undefined) {
			fail(lineNo, `« ${match[1]} » déjà donnée ligne ${previous}`);
			return;
		}
		seen.set(key, lineNo);

		try {
			switch (key) {
				case 'grille': {
					const m = /^(\d+)\s*[x×]\s*(\d+)$/i.exec(value);
					if (!m) throw new LineError(`grille « ${value} » : écris colonnes x lignes (ex. 3 x 3)`);
					const [colonnes, lignes] = [Number(m[1]), Number(m[2])];
					if ([colonnes, lignes].some((n) => n < TRAVERSER_MIN || n > TRAVERSER_MAX)) {
						throw new LineError(
							`grille « ${value} » : de ${TRAVERSER_MIN} à ${TRAVERSER_MAX} colonnes et de ${TRAVERSER_MIN} à ${TRAVERSER_MAX} lignes`
						);
					}
					r.colonnes = colonnes;
					r.lignes = lignes;
					break;
				}
				case 'operations':
					r.operations = lireSortes(
						value,
						OPERATIONS,
						ORDRE_OPERATIONS,
						(mot) => `opération « ${mot} » inconnue (choisis parmi +, −, ×, carré)`
					);
					if (!r.operations.includes('+') && !r.operations.includes('-')) {
						throw new LineError(
							'opérations : il faut + ou − (sans eux, presque aucune grille n’a un seul bon chemin)'
						);
					}
					break;
				case 'controles':
					if (value.toLowerCase() === 'aucun') break;
					if (/(^|,)\s*aucun\s*(,|$)/i.test(value)) {
						throw new LineError('contrôles : « aucun » ne va avec rien d’autre');
					}
					r.controles = lireSortes(
						value,
						CONTROLES,
						ORDRE_CONTROLES,
						(mot) =>
							`contrôle « ${mot} » inconnu (choisis parmi comparaison, distance, multiple, ou aucun)`
					);
					break;
				case 'detour':
					r.detour = lireOuiNon(value, 'détour');
					break;
				case 'traverser':
					traverser = lireOuiNon(value, 'traverser');
					break;
				case 'solution':
					solution = lireOuiNon(value, 'solution');
					break;
				case 'graine':
					if (!ENTIER.test(value)) throw new LineError(`graine « ${value} » : un nombre entier`);
					graine = Number(value);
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

	if (!seen.has('grille')) fail(1, 'il manque la ligne grille: (ex. grille: 3 x 3)');
	if (traverser && solution) {
		fail(seen.get('solution') ?? 1, 'solution: oui ne va pas avec traverser: oui');
	}
	if (!traverser && caseIndex !== undefined) {
		fail(seen.get('case') ?? 1, 'case: seulement avec traverser: oui');
	}
	if (r.colonnes > 0) {
		const ligne = seen.get('grille') ?? 1;
		const petite = r.colonnes * r.lignes < CASES_MIN;
		const conseil = `prends au moins 3 x 2`;
		if (petite && r.controles.length > 0) {
			fail(ligne, `grille trop petite pour des contrôles : ${conseil}`);
		} else if (petite && r.detour) {
			fail(ligne, `grille trop petite pour un détour : ${conseil}`);
		} else if (r.detour && r.controles.length > 0 && Math.min(r.colonnes, r.lignes) < 3) {
			fail(ligne, 'détour et contrôles ensemble : au moins 3 colonnes et 3 lignes');
		} else if (
			r.operations.includes('carré') &&
			r.controles.length === 0 &&
			r.colonnes * r.lignes >= CASES_CARRE_CONTROLE
		) {
			fail(
				seen.get('operations') ?? ligne,
				'carré dans une grande grille : ajoute des contrôles, ou prends moins de 12 cases (sinon les nombres dépassent 200)'
			);
		}
	}

	const withCase = caseIndex === undefined ? {} : { caseIndex };
	if (errors.length > 0) return { type: 'traverser', source, spec: null, errors, ...withCase };

	const grille = tirerTraverser(r, graine ?? graineDuTexte(source));
	if (grille === null) {
		fail(seen.get('grille') ?? 1, 'aucune grille à un seul chemin trouvée : change les réglages');
		return { type: 'traverser', source, spec: null, errors, ...withCase };
	}
	return {
		type: 'traverser',
		source,
		spec: { ...grille, reglages: r, traverser, solution },
		errors,
		...withCase
	};
}

/**
 * Analyser un bloc repéré dans les lignes d'un document : `end` EXCLU, la fence de fin pour un
 * bloc fermé, la ligne qui suit le bloc sinon.
 */
export function parseTraverser(
	lines: string[],
	startIndex: number,
	end: number
): { node: TraverserNode } {
	const body = lines.slice(startIndex + 1, end);
	const node = parseTraverserContent(body.join('\n'));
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
