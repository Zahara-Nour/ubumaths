/**
 * Bloc ```echiquier — parseur
 * ===========================
 *
 * ```echiquier
 * lignes: prix unitaire ; masse totale ; prix total
 * colonnes: pommes
 * cases: 3 €/kg ; 5 kg ; ?
 * autres lignes: nombre de fruits ; durée
 * autres colonnes: oranges ; total
 * construire: oui
 * ```
 *
 * - `lignes:` (obligatoire) : les en-têtes des lignes (grandeurs), séparés par `;`.
 * - `colonnes:` (obligatoire) : les en-têtes des colonnes (objets), séparés par `;`.
 * - `cases:` (obligatoire) : les données, ligne par ligne séparées par `;`, les colonnes d'une
 *   ligne par `|` (`cases: 450 g | 120 g | ?`) ; une case vide reste vide.
 * - `autres lignes:`, `autres colonnes:` : les en-têtes proposés en plus (pièges).
 * - `construire: oui | non` (défaut `non`) : l'élève construit le tableau (une case de réponse).
 * - `griser: en-tête ; en-tête` : les lignes et colonnes qui ne servent pas (des en-têtes de
 *   `lignes:` ou `colonnes:`, jamais toutes les lignes ni toutes les colonnes) ; avec
 *   `construire: oui`, l'élève les grise ; sinon le tableau est montré avec leurs hachures.
 * - `solution: oui | non` (défaut `non`) : le tableau attendu montré malgré `construire: oui`
 *   (corrigé imprimé).
 * - `case: N` : posée par le générateur (question seulement).
 * - Énoncé masqué d'une évaluation notée (`maskGestureAnswers`) : `choix lignes:`,
 *   `choix colonnes:` et `données:` remplacent `lignes:`, `colonnes:`, `cases:` et les `autres`,
 *   `griser: ?` remplace `griser:` : le tableau attendu ne part pas au navigateur.
 *
 * @module ubumark/parser/echiquier-parser
 */

import { unnestedLine } from './nested-line';
import { specialBlockEnd } from './unclosed-block';
import {
	ECHIQUIER_MAX,
	ECHIQUIER_MAX_CHOIX,
	ECHIQUIER_MAX_TEXTE,
	type EchiquierBlockRange,
	type EchiquierIssue,
	type EchiquierNode
} from '../types/echiquier';

// ============================================================================
// CONSTANTES
// ============================================================================

const ECHIQUIER_BLOCK_START_REGEX = /^```echiquier\s*$/;
const BLOCK_END_REGEX = /^```\s*$/;

/** `clé: valeur` (clés de deux mots comprises : `autres lignes:`) */
const KEY_LINE_REGEX = /^([A-Za-zÀ-ÿ]+(?: [A-Za-zÀ-ÿ]+)?)\s*:\s*(.*)$/;

type Key =
	| 'lignes'
	| 'colonnes'
	| 'cases'
	| 'autres lignes'
	| 'autres colonnes'
	| 'choix lignes'
	| 'choix colonnes'
	| 'données'
	| 'construire'
	| 'griser'
	| 'solution'
	| 'case';

const KEY_NAMES: Key[] = [
	'lignes',
	'colonnes',
	'cases',
	'autres lignes',
	'autres colonnes',
	'choix lignes',
	'choix colonnes',
	'données',
	'construire',
	'griser',
	'solution',
	'case'
];

/** Les clés du bloc (sans accent comprises) : une ligne qui commence par l'une d'elles n'est
 * jamais du texte (Q66) */
const BLOCK_KEYS: readonly string[] = [...KEY_NAMES, 'donnees'];

/** Clés de l'énoncé masqué, et celles qu'il remplace */
const CLES_MASQUEES: readonly Key[] = ['choix lignes', 'choix colonnes', 'données'];
const CLES_ATTENDUES: readonly Key[] = [
	'lignes',
	'colonnes',
	'cases',
	'autres lignes',
	'autres colonnes'
];

const ENTIER = /^\d+$/;

/** `griser: ?` : l'énoncé masqué dit le geste, pas les en-têtes */
export const ECHIQUIER_GRISER_MASQUE = '?';

/** Ligne `construire: oui` d'un bloc */
const CONSTRUIRE_OUI = /^construire\s*:\s*oui\s*$/i;

// ============================================================================
// DÉTECTION
// ============================================================================

export function isEchiquierBlockStart(line: string): boolean {
	return ECHIQUIER_BLOCK_START_REGEX.test(line);
}

/**
 * Blocs ```echiquier d'une liste de lignes (indices inclusifs, clôtures comprises). Fermé par
 * un ``` qui ne fait pas lire du texte comme contenu (Q66), sinon jusqu'à la première ligne vide.
 */
export function findEchiquierBlocks(lines: string[]): EchiquierBlockRange[] {
	const blocks: EchiquierBlockRange[] = [];
	let i = 0;
	while (i < lines.length) {
		if (isEchiquierBlockStart(lines[i])) {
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
 * Les échiquiers à construire d'un énoncé (`construire: oui`, une case de réponse chacun),
 * délimités comme le parseur : corps sans clôtures, fermeture, et `nested` pour un bloc en
 * retrait ou cité (l'élève ne pourrait pas y répondre : sa case n'est pas créée)
 */
export function findEchiquiersAConstruire(markdown: string): {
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
		if (isEchiquierBlockStart(plain[i])) {
			const { endIndex, closed } = specialBlockEnd(
				plain,
				i,
				(line) => BLOCK_END_REGEX.test(line),
				BLOCK_KEYS
			);
			const body = plain.slice(i + 1, closed ? endIndex : endIndex + 1);
			if (body.some((line) => CONSTRUIRE_OUI.test(line.trim()))) {
				found.push({ startIndex: i, body, closed, nested: lines[i] !== plain[i] });
			}
			i = endIndex;
		}
		i++;
	}
	return found;
}

/** L'énoncé a-t-il un échiquier à construire ? */
export function hasEchiquierAConstruire(markdown: string): boolean {
	return findEchiquiersAConstruire(markdown).length > 0;
}

// ============================================================================
// TEXTE
// ============================================================================

/** Forme comparable d'un en-tête ou d'une donnée : espaces réduits, minuscules */
export function cleEchiquier(texte: string): string {
	return texte.normalize('NFC').trim().replace(/\s+/g, ' ').toLocaleLowerCase('fr');
}

/** Ordre alphabétique français, sans doublon (comparés par `cleEchiquier`) */
export function trierChoix(textes: readonly string[]): string[] {
	const vus = new Set<string>();
	const uniques: string[] = [];
	for (const t of textes) {
		const cle = cleEchiquier(t);
		if (cle === '' || vus.has(cle)) continue;
		vus.add(cle);
		uniques.push(t.trim().replace(/\s+/g, ' '));
	}
	return uniques.sort((a, b) => a.localeCompare(b, 'fr', { sensitivity: 'base' }));
}

// ============================================================================
// ANALYSE
// ============================================================================

/** Erreur d'une ligne, levée par les lecteurs de valeur */
class LineError extends Error {}

function normalizeKey(raw: string): Key | null {
	const lower = raw.toLowerCase().replace(/\s+/g, ' ');
	if (lower === 'donnees') return 'données';
	return KEY_NAMES.find((k) => k === lower) ?? null;
}

function lireOuiNon(value: string, key: string): boolean {
	const v = value.toLowerCase();
	if (v !== 'oui' && v !== 'non') throw new LineError(`${key} « ${value} » : choisis oui ou non`);
	return v === 'oui';
}

function verifierTexte(texte: string, quoi: string): void {
	if (texte.length > ECHIQUIER_MAX_TEXTE) {
		throw new LineError(
			`${quoi} « ${texte} » trop long (${ECHIQUIER_MAX_TEXTE} caractères au plus)`
		);
	}
}

/** Une liste d'en-têtes `a ; b ; c`, sans vide ni doublon */
function lireListe(value: string, key: string): string[] {
	const morceaux = value.split(';').map((m) => m.trim().replace(/\s+/g, ' '));
	if (morceaux.some((m) => m === '')) {
		throw new LineError(`${key} « ${value} » : un en-tête vide (sépare-les par ;)`);
	}
	const vus = new Set<string>();
	for (const m of morceaux) {
		verifierTexte(m, 'en-tête');
		const cle = cleEchiquier(m);
		if (vus.has(cle)) throw new LineError(`${key} : « ${m} » écrit deux fois`);
		vus.add(cle);
	}
	return morceaux;
}

/** `cases: a | b ; c | d` : les lignes par `;`, les colonnes d'une ligne par `|` */
function lireCases(value: string): string[][] {
	return value.split(';').map((ligne) =>
		ligne.split('|').map((c) => {
			const texte = c.trim().replace(/\s+/g, ' ');
			verifierTexte(texte, 'donnée');
			return texte;
		})
	);
}

/**
 * Analyser le texte d'un bloc (sans les clôtures).
 * Ligne 1 = première ligne après ```echiquier.
 */
export function parseEchiquierContent(source: string): EchiquierNode {
	const lines = source.split('\n');
	const errors: EchiquierIssue[] = [];
	const fail = (line: number, message: string) =>
		errors.push({ message: `Ligne ${line} : ${message}`, line });

	const valeurs = new Map<Key, string[]>();
	let cases: string[][] | null = null;
	let construire = false as boolean;
	let solution = false as boolean;
	/** `griser:` tel qu'écrit (liste lue), `?` : énoncé masqué */
	let griser: string[] | null = null;
	let caseIndex: number | undefined;
	const seen = new Map<Key, number>();

	lines.forEach((line, index) => {
		const text = line.trim();
		if (text === '') return;
		const lineNo = index + 1;
		const match = KEY_LINE_REGEX.exec(text);
		if (!match) {
			fail(
				lineNo,
				`ligne « ${text} » non comprise (attendu : clé: valeur, ex. lignes: masse ; prix)`
			);
			return;
		}
		const key = normalizeKey(match[1]);
		const value = match[2].trim();
		if (key === null) {
			fail(
				lineNo,
				`clé « ${match[1]} » inconnue (clés possibles : lignes, colonnes, cases, autres lignes, autres colonnes, construire, griser, solution)`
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
				case 'lignes':
				case 'colonnes':
				case 'autres lignes':
				case 'autres colonnes':
				case 'choix lignes':
				case 'choix colonnes':
				case 'données':
					valeurs.set(key, lireListe(value, key));
					break;
				case 'cases':
					cases = lireCases(value);
					break;
				case 'construire':
					construire = lireOuiNon(value, 'construire');
					break;
				case 'griser':
					griser = lireListe(value, 'griser');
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

	const withCase = caseIndex === undefined ? {} : { caseIndex };
	const enErreur = (): EchiquierNode => ({
		type: 'echiquier',
		source,
		spec: null,
		errors,
		...withCase
	});

	const masque = CLES_MASQUEES.some((k) => seen.has(k));
	if (masque) {
		// Énoncé masqué : les choix seulement, jamais avec le tableau attendu
		const melee = CLES_ATTENDUES.find((k) => seen.has(k));
		if (melee !== undefined) {
			fail(seen.get(melee) ?? 1, `« ${melee} » ne se mêle pas aux choix d'un énoncé masqué`);
		}
		for (const k of CLES_MASQUEES) {
			if (!seen.has(k)) fail(1, `il manque la ligne ${k}: (énoncé masqué)`);
		}
		if (errors.length === 0 && !construire) {
			fail(1, 'énoncé masqué sans construire: oui');
		}
		const griserLu = griser as string[] | null;
		if (griserLu !== null && (griserLu.length !== 1 || griserLu[0] !== ECHIQUIER_GRISER_MASQUE)) {
			fail(seen.get('griser') ?? 1, `énoncé masqué : griser: ${ECHIQUIER_GRISER_MASQUE} seulement`);
		}
		// Mêmes bornes que le bloc complet : un énoncé masqué écrit à la main n'en propose pas plus
		for (const k of ['choix lignes', 'choix colonnes'] as const) {
			if ((valeurs.get(k)?.length ?? 0) > ECHIQUIER_MAX_CHOIX) {
				fail(seen.get(k) ?? 1, `${ECHIQUIER_MAX_CHOIX} en-têtes proposés au plus (${k}:)`);
			}
		}
		if (errors.length > 0) return enErreur();
		return {
			type: 'echiquier',
			source,
			spec: {
				lignes: [],
				colonnes: [],
				cases: [],
				choixLignes: trierChoix(valeurs.get('choix lignes') ?? []),
				choixColonnes: trierChoix(valeurs.get('choix colonnes') ?? []),
				donnees: trierChoix(valeurs.get('données') ?? []),
				construire,
				griser: griserLu !== null,
				lignesGrises: [],
				colonnesGrises: [],
				solution: false,
				masque: true
			},
			errors,
			...withCase
		};
	}

	if (!seen.has('lignes'))
		fail(1, 'il manque la ligne lignes: (ex. lignes: prix unitaire ; masse)');
	if (!seen.has('colonnes')) fail(1, 'il manque la ligne colonnes: (ex. colonnes: pommes ; total)');
	if (!seen.has('cases'))
		fail(1, 'il manque la ligne cases: (les données, ex. cases: 3 €/kg ; 5 kg ; ?)');
	if (errors.length > 0) return enErreur();

	const lignes = valeurs.get('lignes') ?? [];
	const colonnes = valeurs.get('colonnes') ?? [];
	const autresLignes = valeurs.get('autres lignes') ?? [];
	const autresColonnes = valeurs.get('autres colonnes') ?? [];
	const grille = (cases ?? []) as string[][];
	const ligneDe = (k: Key) => seen.get(k) ?? 1;

	if (lignes.length > ECHIQUIER_MAX) {
		fail(ligneDe('lignes'), `${ECHIQUIER_MAX} lignes au plus (${lignes.length} données)`);
	}
	if (colonnes.length > ECHIQUIER_MAX) {
		fail(ligneDe('colonnes'), `${ECHIQUIER_MAX} colonnes au plus (${colonnes.length} données)`);
	}
	const doublon = (attendus: string[], autres: string[]) =>
		autres.find((a) => attendus.some((e) => cleEchiquier(e) === cleEchiquier(a)));
	const dejaLigne = doublon(lignes, autresLignes);
	if (dejaLigne !== undefined) {
		fail(ligneDe('autres lignes'), `« ${dejaLigne} » est déjà une ligne du tableau`);
	}
	const dejaColonne = doublon(colonnes, autresColonnes);
	if (dejaColonne !== undefined) {
		fail(ligneDe('autres colonnes'), `« ${dejaColonne} » est déjà une colonne du tableau`);
	}
	if (lignes.length + autresLignes.length > ECHIQUIER_MAX_CHOIX) {
		fail(ligneDe('autres lignes'), `${ECHIQUIER_MAX_CHOIX} en-têtes de lignes proposés au plus`);
	}
	if (colonnes.length + autresColonnes.length > ECHIQUIER_MAX_CHOIX) {
		fail(
			ligneDe('autres colonnes'),
			`${ECHIQUIER_MAX_CHOIX} en-têtes de colonnes proposés au plus`
		);
	}
	if (grille.length !== lignes.length) {
		fail(
			ligneDe('cases'),
			`cases : ${lignes.length} ligne${lignes.length > 1 ? 's' : ''} attendue${lignes.length > 1 ? 's' : ''} (séparées par ;), ${grille.length} donnée${grille.length > 1 ? 's' : ''}`
		);
	} else {
		grille.forEach((ligne, l) => {
			if (ligne.length !== colonnes.length) {
				fail(
					ligneDe('cases'),
					`cases, ligne « ${lignes[l]} » : ${colonnes.length} case${colonnes.length > 1 ? 's' : ''} attendue${colonnes.length > 1 ? 's' : ''} (séparées par |), ${ligne.length} donnée${ligne.length > 1 ? 's' : ''}`
				);
			}
		});
	}
	if (errors.length === 0 && grille.flat().every((c) => c === '')) {
		fail(ligneDe('cases'), 'aucune donnée dans les cases');
	}
	const { lignesGrises, colonnesGrises } = lireGriser(
		(griser as string[] | null) ?? [],
		lignes,
		colonnes,
		(message) => fail(ligneDe('griser'), message)
	);
	if (errors.length > 0) return enErreur();

	return {
		type: 'echiquier',
		source,
		spec: {
			lignes,
			colonnes,
			cases: grille,
			choixLignes: trierChoix([...lignes, ...autresLignes]),
			choixColonnes: trierChoix([...colonnes, ...autresColonnes]),
			donnees: trierChoix(grille.flat()),
			construire,
			griser: griser !== null,
			lignesGrises,
			colonnesGrises,
			solution,
			masque: false
		},
		errors,
		...withCase
	};
}

/**
 * Les en-têtes de `griser:` rangés en lignes et colonnes, écrits comme dans `lignes:` et
 * `colonnes:` ; chaque refus passe par `fail`
 */
function lireGriser(
	noms: readonly string[],
	lignes: readonly string[],
	colonnes: readonly string[],
	fail: (message: string) => void
): { lignesGrises: string[]; colonnesGrises: string[] } {
	const lignesGrises: string[] = [];
	const colonnesGrises: string[] = [];
	const trouver = (liste: readonly string[], nom: string) =>
		liste.find((t) => cleEchiquier(t) === cleEchiquier(nom));
	for (const nom of noms) {
		const ligne = trouver(lignes, nom);
		const colonne = trouver(colonnes, nom);
		if (ligne !== undefined && colonne !== undefined) {
			fail(`griser : « ${nom} » est à la fois une ligne et une colonne, impossible de choisir`);
		} else if (ligne !== undefined) {
			lignesGrises.push(ligne);
		} else if (colonne !== undefined) {
			colonnesGrises.push(colonne);
		} else {
			fail(`griser : « ${nom} » n'est ni une ligne ni une colonne du tableau`);
		}
	}
	if (lignes.length > 0 && lignesGrises.length === lignes.length) {
		fail('griser : toutes les lignes grisées, il ne reste rien du tableau');
	}
	if (colonnes.length > 0 && colonnesGrises.length === colonnes.length) {
		fail('griser : toutes les colonnes grisées, il ne reste rien du tableau');
	}
	return { lignesGrises, colonnesGrises };
}

/**
 * Les lignes `choix lignes:`, `choix colonnes:` et `données:` de l'énoncé masqué, et
 * `griser: ?` quand l'élève grise (le geste, pas les en-têtes)
 */
export function choixEcrits(spec: {
	choixLignes: readonly string[];
	choixColonnes: readonly string[];
	donnees: readonly string[];
	griser?: boolean;
}): string[] {
	return [
		`choix lignes: ${spec.choixLignes.join(' ; ')}`,
		`choix colonnes: ${spec.choixColonnes.join(' ; ')}`,
		`données: ${spec.donnees.join(' ; ')}`,
		...(spec.griser === true ? [`griser: ${ECHIQUIER_GRISER_MASQUE}`] : [])
	];
}

/**
 * Analyser un bloc repéré dans les lignes d'un document : `end` EXCLU, la fence de fin pour un
 * bloc fermé, la ligne qui suit le bloc sinon.
 */
export function parseEchiquier(
	lines: string[],
	startIndex: number,
	end: number
): { node: EchiquierNode } {
	const body = lines.slice(startIndex + 1, end);
	const node = parseEchiquierContent(body.join('\n'));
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
