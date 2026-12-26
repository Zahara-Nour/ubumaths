/**
 * Bloc ```rayer — parseur
 * =======================
 *
 * ```rayer
 * grille: 4 x 4
 * nombres: relatifs de -9 à 9
 * rayer: oui
 * ```
 *
 * - `grille: C x L` (obligatoire) : 3 à 6 colonnes, 3 à 6 lignes ; moins de colonnes quand les
 *   nombres ou les totaux sont longs (`colonnesSurTelephone`).
 * - `nombres:` (défaut `entiers`, de 1 à 9) : `entiers`, `relatifs` (de -9 à 9), `décimaux`
 *   (de 0,1 à 9,9, un chiffre après la virgule) ; bornes au choix (`entiers de 10 à 30`).
 * - `rayer: oui | non` (défaut `non`) : une question, l'élève raye.
 * - `solution: oui | non` (défaut `non`) : la grille déjà rayée (corrigé imprimé, cours) ; pas
 *   avec `rayer: oui`.
 * - `graine: N` : posée par le générateur dans une question (`avecGrainesRayer`) ; sans elle,
 *   la graine est tirée du texte du bloc (même texte, même grille).
 * - `case: N` : posée par le générateur (question seulement).
 *
 * @module ubumark/parser/rayer-parser
 */

import { unnestedLine } from './nested-line';
import { specialBlockEnd } from './unclosed-block';
import {
	colonnesSurTelephone,
	lireNombres,
	plusLongTexte,
	tirerGrille
} from '../utils/rayer-moteur';
import { randomInt, type RandomSource } from '#lib/utils/random.ts';
import {
	RAYER_MAX,
	RAYER_MIN,
	type Nombres,
	type RayerBlockRange,
	type RayerIssue,
	type RayerNode
} from '../types/rayer';

// ============================================================================
// CONSTANTES
// ============================================================================

const RAYER_BLOCK_START_REGEX = /^```rayer\s*$/;
const BLOCK_END_REGEX = /^```\s*$/;

/** `clé: valeur` */
const KEY_LINE_REGEX = /^([A-Za-zÀ-ÿ]+)\s*:\s*(.*)$/;

/** `rayer: oui`, la ligne qui fait d'un bloc une question */
const RAYER_OUI = /^rayer\s*:\s*oui\s*$/i;

/** `graine:`, déjà posée */
const GRAINE_LINE = /^\s*graine\s*:/i;

/** Lignes qui ne changent pas la grille (graine tirée du texte sans elles) */
const CASE_LINE = /^\s*case\s*:/i;

/** Graine posée par le générateur : 1 à 999 999 */
const GRAINE_MAX = 999_999;

const ENTIERS_PAR_DEFAUT: Nombres = { kind: 'entiers', min: 1, max: 9, echelle: 1 };

type Key = 'grille' | 'nombres' | 'rayer' | 'solution' | 'graine' | 'case';

const KEY_NAMES: Key[] = ['grille', 'nombres', 'rayer', 'solution', 'graine', 'case'];

/** Les clés du bloc : une ligne qui commence par l'une d'elles n'est jamais du texte (Q66) */
const BLOCK_KEYS: readonly string[] = KEY_NAMES;

const ENTIER = /^\d+$/;

// ============================================================================
// DÉTECTION
// ============================================================================

export function isRayerBlockStart(line: string): boolean {
	return RAYER_BLOCK_START_REGEX.test(line);
}

/**
 * Blocs ```rayer d'une liste de lignes (indices inclusifs, clôtures comprises). Fermé par un
 * ``` qui ne fait pas lire du texte comme contenu (Q66), sinon jusqu'à la première ligne vide.
 */
export function findRayerBlocks(lines: string[]): RayerBlockRange[] {
	const blocks: RayerBlockRange[] = [];
	let i = 0;
	while (i < lines.length) {
		if (isRayerBlockStart(lines[i])) {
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
 * Les grilles à rayer d'un énoncé (`rayer: oui`, une case chacune), délimitées comme le
 * parseur : corps sans clôtures, fermeture, et `nested` pour un bloc en retrait ou cité
 * (l'élève ne pourrait pas y répondre : sa case n'est pas créée)
 */
export function findGrillesARayer(markdown: string): {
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
		if (isRayerBlockStart(plain[i])) {
			const { endIndex, closed } = specialBlockEnd(
				plain,
				i,
				(line) => BLOCK_END_REGEX.test(line),
				BLOCK_KEYS
			);
			const body = plain.slice(i + 1, closed ? endIndex : endIndex + 1);
			if (body.some((line) => RAYER_OUI.test(line.trim()))) {
				found.push({ startIndex: i, body, closed, nested: lines[i] !== plain[i] });
			}
			i = endIndex;
		}
		i++;
	}
	return found;
}

/** L'énoncé a-t-il une grille à rayer ? */
export function hasGrilleARayer(markdown: string): boolean {
	return findGrillesARayer(markdown).length > 0;
}

/**
 * Pose une graine (`graine: N`, tirée de `random`) dans chaque grille à rayer qui n'en a pas,
 * juste après son ouverture : chaque instance de la question a sa grille, et l'écran, le
 * corrigé et le juge lisent la même. Un bloc en retrait ou cité n'est pas touché (le
 * générateur le refuse).
 */
export function avecGrainesRayer(markdown: string, random: RandomSource): string {
	const blocs = findGrillesARayer(markdown).filter(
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
	const lower = raw.toLowerCase();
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

/**
 * Analyser le texte d'un bloc (sans les clôtures).
 * Ligne 1 = première ligne après ```rayer.
 */
export function parseRayerContent(source: string): RayerNode {
	const lines = source.split('\n');
	const errors: RayerIssue[] = [];
	const fail = (line: number, message: string) =>
		errors.push({ message: `Ligne ${line} : ${message}`, line });

	let colonnes = 0;
	let lignes = 0;
	let grilleLue = false as boolean;
	let nombres = ENTIERS_PAR_DEFAUT as Nombres | null;
	let rayer = false as boolean;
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
			fail(lineNo, `ligne « ${text} » non comprise (attendu : clé: valeur, ex. grille: 4 x 4)`);
			return;
		}
		const key = normalizeKey(match[1]);
		const value = match[2].trim();
		if (key === null) {
			fail(
				lineNo,
				`clé « ${match[1]} » inconnue (clés possibles : grille, nombres, rayer, solution)`
			);
			return;
		}
		const previous = seen.get(key);
		if (previous !== undefined) {
			fail(lineNo, `« ${key} » déjà donnée ligne ${previous}`);
			return;
		}
		seen.set(key, lineNo);

		try {
			switch (key) {
				case 'grille': {
					const m = /^(\d+)\s*[x×]\s*(\d+)$/i.exec(value);
					if (!m) throw new LineError(`grille « ${value} » : écris colonnes x lignes (ex. 4 x 4)`);
					colonnes = Number(m[1]);
					lignes = Number(m[2]);
					if (
						colonnes < RAYER_MIN ||
						colonnes > RAYER_MAX ||
						lignes < RAYER_MIN ||
						lignes > RAYER_MAX
					) {
						throw new LineError(
							`grille « ${value} » : de ${RAYER_MIN} à ${RAYER_MAX} colonnes et de ${RAYER_MIN} à ${RAYER_MAX} lignes`
						);
					}
					grilleLue = true;
					break;
				}
				case 'nombres': {
					const lus = lireNombres(value);
					if (!lus.ok) {
						nombres = null;
						throw new LineError(lus.message);
					}
					nombres = lus.nombres;
					break;
				}
				case 'rayer':
					rayer = lireOuiNon(value, 'rayer');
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

	if (!seen.has('grille')) fail(1, 'il manque la ligne grille: (ex. grille: 4 x 4)');
	if (rayer && solution) {
		fail(seen.get('solution') ?? 1, 'solution: oui ne va pas avec rayer: oui');
	}
	if (!rayer && caseIndex !== undefined) {
		fail(seen.get('case') ?? 1, 'case: seulement avec rayer: oui');
	}

	// Une grille qui ne tient pas sur un téléphone défilerait : totaux cachés à l'élève
	if (grilleLue && nombres !== null) {
		const auPlus = colonnesSurTelephone(nombres, colonnes, lignes);
		if (colonnes > auPlus) {
			fail(
				seen.get('grille') ?? 1,
				`grille trop large pour un téléphone : au plus ${auPlus} colonnes avec des nombres comme ${plusLongTexte(nombres, colonnes, lignes)}`
			);
		}
	}

	const withCase = caseIndex === undefined ? {} : { caseIndex };
	if (errors.length > 0 || nombres === null) {
		return { type: 'rayer', source, spec: null, errors, ...withCase };
	}

	const grille = tirerGrille(colonnes, lignes, nombres, graine ?? graineDuTexte(source));
	if (grille === null) {
		fail(
			seen.get('nombres') ?? 1,
			'aucune grille à une seule solution trouvée : élargis les bornes de nombres:'
		);
		return { type: 'rayer', source, spec: null, errors, ...withCase };
	}
	return {
		type: 'rayer',
		source,
		spec: { colonnes, lignes, nombres, rayer, solution, ...grille },
		errors,
		...withCase
	};
}

/**
 * Analyser un bloc repéré dans les lignes d'un document : `end` EXCLU, la fence de fin pour un
 * bloc fermé, la ligne qui suit le bloc sinon.
 */
export function parseRayer(lines: string[], startIndex: number, end: number): { node: RayerNode } {
	const body = lines.slice(startIndex + 1, end);
	const node = parseRayerContent(body.join('\n'));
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
