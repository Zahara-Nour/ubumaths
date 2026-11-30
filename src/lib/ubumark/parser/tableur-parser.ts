/**
 * Bloc ```tableur — parseur
 * =========================
 *
 * ```tableur
 *   | A      | B
 * 1 | Nombre | Double
 * 2 | {{n}}  | ?
 * attendu B2: =A2*2
 * ```
 *
 * - La ligne d'en-tête commence par `|` : les lettres des colonnes, A, B, C… dans l'ordre
 *   (au plus `TABLEUR_MAX_COLONNES`).
 * - Une ligne de la feuille : son numéro, puis ses cellules séparées par `|` (au plus
 *   `TABLEUR_MAX_LIGNES` lignes, numéros croissants). Une cellule est un nombre (`7`, `2,5`,
 *   `-3`), un mot, vide, ou `?` : la cellule où l'élève tape sa formule (une case chacune).
 * - `attendu B2: =A2*2` (une ligne par cellule `?`) : la formule de l'auteur. Elle doit se
 *   calculer sur la grille, et changer quand les nombres changent (sinon toute constante
 *   serait juste).
 * - `solution: oui | non` (défaut `non`) : la formule de l'auteur écrite dans la cellule.
 * - `case: N` : posée par le générateur.
 * - Énoncé masqué d'une évaluation notée (`maskGestureAnswers`) : `attendu B2: ?`.
 *
 * Tout bloc ```tableur a au moins une cellule `?` : c'est une question.
 *
 * @module ubumark/parser/tableur-parser
 */

import { unnestedLine } from './nested-line';
import { bodyOpensParagraph } from './block-closure';
import { unclosedBlockEnd } from './unclosed-block';
import { isMaskedValue } from '../utils/masked-value';
import {
	calculerFeuille,
	ecrireValeur,
	estFormule,
	formuleTableur,
	grillesEssais,
	memeValeur
} from '../utils/tableur-moteur';
import {
	TABLEUR_CASE,
	TABLEUR_MAX_COLONNES,
	TABLEUR_MAX_LIGNES,
	type TableurBlockRange,
	type TableurIssue,
	type TableurNode
} from '../types/tableur';

// ============================================================================
// CONSTANTES
// ============================================================================

const TABLEUR_BLOCK_START_REGEX = /^```tableur\s*$/;
const BLOCK_END_REGEX = /^```\s*$/;

/** `attendu B2: =A2*2` */
const ATTENDU_REGEX = /^attendu\s+\$?([A-Za-z]+)\$?(\d+)\s*:\s*(.*)$/i;
/** `attendu: …` sans cellule */
const ATTENDU_SANS_CELLULE = /^attendu\s*:/i;
/** `clé: valeur` */
const KEY_LINE_REGEX = /^([A-Za-zÀ-ÿ]+)\s*:\s*(.*)$/;
/** Ligne de la feuille : `2 | 7 | ?` */
const ROW_REGEX = /^(\d+)\s*\|(.*)$/;

const LETTRES = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
const EXEMPLE_ATTENDU = 'attendu B2: =A2*2';

// ============================================================================
// DÉTECTION
// ============================================================================

export function isTableurBlockStart(line: string): boolean {
	return TABLEUR_BLOCK_START_REGEX.test(line);
}

/** Une ligne du bloc : en-tête, ligne de la feuille ou clé (jamais du texte, Q66) */
function isBlockLine(line: string): boolean {
	const text = line.trim();
	return (
		text.startsWith('|') ||
		ROW_REGEX.test(text) ||
		/^(attendu|solution|case)\b/i.test(text) ||
		/[\d$]/.test(text)
	);
}

/**
 * Fin d'un bloc ouvert en `startIndex` : le ``` trouvé plus loin s'il ne fait pas lire du
 * texte comme contenu (Q66), sinon la première ligne vide (Q63) — comme `specialBlockEnd`,
 * avec les lignes de la feuille (`| A | B`) comptées comme lignes du bloc.
 */
function tableurBlockEnd(
	lines: readonly string[],
	startIndex: number
): { endIndex: number; closed: boolean } {
	let end = startIndex + 1;
	while (end < lines.length && !BLOCK_END_REGEX.test(lines[end])) end++;
	if (end < lines.length && !bodyOpensParagraph(lines.slice(startIndex + 1, end), isBlockLine)) {
		return { endIndex: end, closed: true };
	}
	return { endIndex: unclosedBlockEnd(lines, startIndex), closed: false };
}

/**
 * Blocs ```tableur d'une liste de lignes (indices inclusifs, clôtures comprises). Fermé par un
 * ``` qui ne fait pas lire du texte comme contenu (Q66), sinon jusqu'à la première ligne vide.
 */
export function findTableurBlocks(lines: string[]): TableurBlockRange[] {
	const blocks: TableurBlockRange[] = [];
	let i = 0;
	while (i < lines.length) {
		if (isTableurBlockStart(lines[i])) {
			const { endIndex } = tableurBlockEnd(lines, i);
			blocks.push({ startIndex: i, endIndex });
			i = endIndex;
		}
		i++;
	}
	return blocks;
}

/**
 * Les feuilles à remplir d'un énoncé (tout bloc ```tableur : une case par cellule `?`),
 * délimitées comme le parseur : corps sans clôtures, fermeture, et `nested` pour un bloc en
 * retrait ou cité (l'élève ne pourrait pas y répondre : ses cases ne sont pas créées)
 */
export function findTableursARemplir(markdown: string): {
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
		if (isTableurBlockStart(plain[i])) {
			const { endIndex, closed } = tableurBlockEnd(plain, i);
			const body = plain.slice(i + 1, closed ? endIndex : endIndex + 1);
			found.push({ startIndex: i, body, closed, nested: lines[i] !== plain[i] });
			i = endIndex;
		}
		i++;
	}
	return found;
}

/** L'énoncé a-t-il une feuille de tableur à remplir ? */
export function hasTableurARemplir(markdown: string): boolean {
	return findTableursARemplir(markdown).length > 0;
}

// ============================================================================
// ANALYSE
// ============================================================================

/** Les morceaux d'une ligne coupée aux `|` (le dernier, vide après un `|` final, retiré) */
function morceaux(texte: string): string[] {
	const parts = texte.split('|').map((p) => p.trim());
	if (parts.length > 1 && parts[parts.length - 1] === '') parts.pop();
	return parts;
}

/**
 * Analyser le texte d'un bloc (sans les clôtures).
 * Ligne 1 = première ligne après ```tableur.
 */
export function parseTableurContent(source: string): TableurNode {
	const lines = source.split('\n');
	const errors: TableurIssue[] = [];
	const fail = (line: number, message: string) =>
		errors.push({ message: `Ligne ${line} : ${message}`, line });

	let colonnes: string[] | null = null;
	const lignes: number[] = [];
	const cellules: Record<string, string> = {};
	const cases: string[] = [];
	const attendus: Record<string, string | null> = {};
	const ligneAttendu = new Map<string, number>();
	let solution = false;
	let solutionVue: number | null = null;
	let caseIndex: number | undefined;

	lines.forEach((line, index) => {
		const text = line.trim();
		if (text === '') return;
		const lineNo = index + 1;

		// En-tête : les lettres des colonnes
		if (text.startsWith('|')) {
			if (colonnes !== null) return fail(lineNo, 'une seule ligne d’en-tête (| A | B)');
			if (lignes.length > 0) {
				return fail(lineNo, 'l’en-tête (| A | B) vient avant les lignes de la feuille');
			}
			const lues = morceaux(text.slice(1)).map((l) => l.toUpperCase());
			if (lues.length === 0 || lues.length > TABLEUR_MAX_COLONNES) {
				colonnes = [];
				return fail(lineNo, `de 1 à ${TABLEUR_MAX_COLONNES} colonnes (| A | B)`);
			}
			const fausse = lues.findIndex((l, k) => l !== LETTRES[k]);
			if (fausse >= 0) {
				colonnes = [];
				return fail(
					lineNo,
					`colonne « ${lues[fausse]} » : les colonnes sont A, B, C… dans l’ordre`
				);
			}
			colonnes = lues;
			return;
		}

		// Ligne de la feuille
		const row = ROW_REGEX.exec(text);
		if (row) {
			if (colonnes === null) {
				return fail(lineNo, 'il manque l’en-tête des colonnes avant (  | A | B)');
			}
			const numero = Number(row[1]);
			if (numero < 1) return fail(lineNo, 'les lignes sont numérotées à partir de 1');
			const precedente = lignes[lignes.length - 1];
			if (precedente !== undefined && numero <= precedente) {
				return fail(lineNo, `ligne ${numero} : les numéros de ligne vont en croissant`);
			}
			if (lignes.length >= TABLEUR_MAX_LIGNES) {
				return fail(lineNo, `au plus ${TABLEUR_MAX_LIGNES} lignes`);
			}
			lignes.push(numero);
			const valeurs = morceaux(row[2]);
			if (valeurs.length > colonnes.length) {
				return fail(
					lineNo,
					`${valeurs.length} cellules pour ${colonnes.length} colonne${colonnes.length > 1 ? 's' : ''}`
				);
			}
			valeurs.forEach((valeur, k) => {
				const adresse = `${colonnes![k]}${numero}`;
				if (valeur === '') return;
				if (valeur === TABLEUR_CASE) {
					cases.push(adresse);
					return;
				}
				if (estFormule(valeur)) {
					fail(
						lineNo,
						`cellule ${adresse} : une formule s’écrit sur une ligne attendu ${adresse}: (et ? dans la cellule)`
					);
					return;
				}
				cellules[adresse] = valeur;
			});
			return;
		}

		// attendu B2: =A2*2
		const attendu = ATTENDU_REGEX.exec(text);
		if (attendu) {
			const adresse = `${attendu[1].toUpperCase()}${Number(attendu[2])}`;
			const valeur = attendu[3].trim();
			const deja = ligneAttendu.get(adresse);
			if (deja !== undefined) {
				return fail(lineNo, `attendu ${adresse}: déjà donné ligne ${deja}`);
			}
			ligneAttendu.set(adresse, lineNo);
			if (isMaskedValue(valeur)) {
				attendus[adresse] = null;
				return;
			}
			if (valeur === '') return fail(lineNo, `attendu ${adresse}: vide (ex. ${EXEMPLE_ATTENDU})`);
			if (!estFormule(valeur)) {
				return fail(lineNo, `attendu ${adresse}: une formule commence par = (ex. =A2*2)`);
			}
			attendus[adresse] = formuleTableur(valeur);
			return;
		}
		if (ATTENDU_SANS_CELLULE.test(text)) {
			return fail(lineNo, `attendu: sans cellule (ex. ${EXEMPLE_ATTENDU})`);
		}

		const key = KEY_LINE_REGEX.exec(text);
		if (key) {
			const nom = key[1].toLowerCase();
			const valeur = key[2].trim();
			if (nom === 'case') {
				if (!/^\d+$/.test(valeur))
					return fail(lineNo, `case « ${valeur} » : numéro de case entier`);
				caseIndex = Number(valeur);
				return;
			}
			if (nom === 'solution') {
				if (solutionVue !== null)
					return fail(lineNo, `« solution » déjà donnée ligne ${solutionVue}`);
				solutionVue = lineNo;
				if (valeur !== 'oui' && valeur !== 'non') return fail(lineNo, 'solution: oui ou non');
				solution = valeur === 'oui';
				return;
			}
			return fail(
				lineNo,
				`clé « ${key[1]} » inconnue (clés possibles : attendu B2:, solution, case)`
			);
		}
		fail(
			lineNo,
			`ligne « ${text} » non comprise (attendu : | A | B, puis 1 | … | …, puis ${EXEMPLE_ATTENDU})`
		);
	});

	if (colonnes === null) fail(1, 'il manque l’en-tête des colonnes (  | A | B)');
	if (errors.length === 0 && cases.length === 0) {
		fail(1, 'aucune cellule ? : mettre ? dans la cellule où l’élève tape sa formule');
	}
	for (const adresse of cases) {
		if (!(adresse in attendus)) {
			fail(1, `il manque la ligne attendu ${adresse}: (la formule juste, ex. ${EXEMPLE_ATTENDU})`);
		}
	}
	for (const [adresse, ligne] of ligneAttendu) {
		if (!cases.includes(adresse)) {
			fail(ligne, `attendu ${adresse}: la cellule ${adresse} n’est pas une cellule ?`);
		}
	}

	// Les formules de l'auteur : elles se calculent, et changent quand les nombres changent
	if (errors.length === 0) verifierAttendus(cellules, cases, attendus, ligneAttendu, fail);

	const withCase = caseIndex === undefined ? {} : { caseIndex };
	if (errors.length > 0) return { type: 'tableur', source, spec: null, errors, ...withCase };

	return {
		type: 'tableur',
		source,
		spec: { colonnes: colonnes ?? [], lignes, cellules, cases, attendus, solution },
		errors,
		...withCase
	};
}

/**
 * Chaque formule de l'auteur se calcule sur la grille affichée (un nombre ou un mot), et
 * donne une autre valeur sur au moins une grille d'essai : sinon toute constante serait juste.
 */
function verifierAttendus(
	cellules: Record<string, string>,
	cases: readonly string[],
	attendus: Record<string, string | null>,
	ligneAttendu: ReadonlyMap<string, number>,
	fail: (line: number, message: string) => void
): void {
	// Énoncé masqué : les formules ne sont pas là, rien à vérifier
	if (cases.some((adresse) => attendus[adresse] === null)) return;
	const feuille = (grille: Record<string, string>) => {
		const textes = new Map(Object.entries(grille));
		for (const adresse of cases) textes.set(adresse, attendus[adresse] ?? '');
		return calculerFeuille(textes);
	};
	const ici = feuille(cellules);
	const essais = grillesEssais(
		cellules,
		cases.map((adresse) => attendus[adresse] ?? '')
	).map(feuille);
	for (const adresse of cases) {
		const ligne = ligneAttendu.get(adresse) ?? 1;
		const valeur = ici.get(adresse);
		if (valeur === undefined || valeur.kind === 'empty') {
			const vide = valeur?.message ? ` (${valeur.message})` : '';
			fail(ligne, `attendu ${adresse}: la formule ne donne rien sur la grille${vide}`);
			continue;
		}
		if (valeur.kind === 'error') {
			fail(ligne, `attendu ${adresse}: ${valeur.message}`);
			continue;
		}
		if (essais.every((essai) => memeValeur(essai.get(adresse), valeur))) {
			fail(
				ligne,
				`attendu ${adresse}: la formule donne toujours ${ecrireValeur(valeur)}, même quand les nombres changent : elle doit utiliser des cellules qui contiennent des nombres`
			);
		}
	}
}

/**
 * Analyser un bloc repéré dans les lignes d'un document : `end` EXCLU, la fence de fin pour un
 * bloc fermé, la ligne qui suit le bloc sinon.
 */
export function parseTableur(
	lines: string[],
	startIndex: number,
	end: number
): { node: TableurNode } {
	const body = lines.slice(startIndex + 1, end);
	const node = parseTableurContent(body.join('\n'));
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
