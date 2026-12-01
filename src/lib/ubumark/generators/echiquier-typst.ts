/**
 * Bloc ```echiquier → Typst
 * =========================
 *
 * - Tableau de l'auteur (sans `construire: oui`, ou avec `solution: oui`) : en-têtes en gras
 *   sur fond gris, données dans les cases.
 * - À construire : un tableau vide d'une ligne et d'une colonne de plus que l'attendu (Q4 de
 *   la phase 0 : sa taille ne donne pas la réponse), puis les listes « Grandeurs », « Objets »
 *   et « Données » dessous ; l'élève écrit au crayon. Avec `griser:` (PR 2), la consigne
 *   « Puis hachure les lignes et les colonnes qui ne servent pas. » (G4 : un gris au crayon se
 *   voit mal à la photocopie).
 * - Tableau montré avec `griser:` : les lignes et colonnes à griser hachurées (en-tête et
 *   cases).
 *
 * Formes Typst natives (`#table`). Un bloc en erreur devient le cadre neutre « Échiquier
 * indisponible » — jamais une erreur de compilation (une seule erreur Typst fait échouer
 * toute la fiche).
 *
 * @module ubumark/generators/echiquier-typst
 */

import {
	ECHIQUIER_CONSIGNE_HACHURE,
	ECHIQUIER_UNAVAILABLE,
	type EchiquierNode
} from '../types/echiquier';
import { rangsGrises } from '../utils/echiquier-answer';
import { escapeTypst, escapeTypstBrackets } from './typst-generator';

// ============================================================================
// CONSTANTES
// ============================================================================

const FRAME = 'stroke: 0.5pt + luma(160), inset: 6pt, radius: 3pt';

const UNAVAILABLE_TYPST = `#block(${FRAME})[${ECHIQUIER_UNAVAILABLE}]`;

/** Largeur d'une colonne vide (cm) et hauteur d'une rangée vide (cm) */
const LARGEUR_VIDE_CM = 2.8;
const HAUTEUR_VIDE_CM = 0.9;

/** Hachures des lignes et colonnes grisées, posées avant le tableau */
const HACHURE =
	'#let hachure = tiling(size: (5pt, 5pt))[#place(line(start: (0pt, 5pt), end: (5pt, 0pt), stroke: 0.6pt + luma(140)))]';

// ============================================================================
// FONCTIONS
// ============================================================================

const texte = (t: string) => escapeTypstBrackets(escapeTypst(t));

/** Un en-tête, sur fond gris (hachuré s'il est grisé) ; vide (à construire) : la case seule */
const enTete = (t: string, grise = false) =>
	`table.cell(fill: ${grise ? 'hachure' : 'luma(235)'})[${t === '' ? '' : `*${texte(t)}*`}]`;

/** Une case de données, hachurée si sa ligne ou sa colonne est grisée */
const donnee = (t: string, grise: boolean) =>
	grise ? `table.cell(fill: hachure)[${texte(t)}]` : `[${texte(t)}]`;

/**
 * Un tableau Typst : `colonnes` en haut, `lignes` (en-tête puis cases) dessous ;
 * `colonnesGrises` : rangs des colonnes hachurées
 */
function tableau(
	colonnes: string[],
	lignes: { entete: string; cases: string[]; grise?: boolean }[],
	vide: boolean,
	colonnesGrises: readonly number[] = []
): string {
	const n = colonnes.length + 1;
	const largeur = vide ? `${LARGEUR_VIDE_CM}cm` : 'auto';
	const hauteur = vide ? `${HAUTEUR_VIDE_CM}cm` : 'auto';
	const colGrise = (c: number) => colonnesGrises.includes(c);
	const cellules = [
		'[]',
		...colonnes.map((t, c) => enTete(t, colGrise(c))),
		...lignes.flatMap((l) => [
			enTete(l.entete, l.grise === true),
			...l.cases.map((d, c) => donnee(d, l.grise === true || colGrise(c)))
		])
	];
	return `#table(columns: (${Array(n).fill(largeur).join(', ')}), rows: ${hauteur}, align: center + horizon, stroke: 0.6pt + luma(60), ${cellules.join(', ')})`;
}

/** Typst d'un bloc ```echiquier */
export function generateEchiquierTypst(node: EchiquierNode): string {
	const spec = node.spec;
	if (node.errors.length > 0 || spec === null) return UNAVAILABLE_TYPST;

	if (!spec.construire || (spec.solution && !spec.masque)) {
		const { lignesGrises, colonnesGrises } = rangsGrises(spec);
		const corps = tableau(
			spec.colonnes,
			spec.lignes.map((entete, l) => ({
				entete,
				cases: spec.cases[l],
				grise: lignesGrises.includes(l)
			})),
			false,
			colonnesGrises
		);
		const hachure = lignesGrises.length + colonnesGrises.length > 0 ? `${HACHURE}\n` : '';
		return `${hachure}#align(center)[#block(breakable: false)[\n${corps}\n]]`;
	}

	const nl = (spec.lignes.length || 2) + 1;
	const nc = (spec.colonnes.length || 2) + 1;
	const vide = tableau(
		Array.from({ length: nc }, () => ''),
		Array.from({ length: nl }, () => ({
			entete: '',
			cases: Array.from({ length: nc }, () => '')
		})),
		true
	);
	const liste = (nom: string, valeurs: string[]) => `*${nom} :* ${valeurs.map(texte).join(' ; ')}`;
	return [
		'#align(center)[#block(breakable: false)[',
		vide,
		'#v(0.3cm)',
		`#align(left)[${liste('Grandeurs', spec.choixLignes)} \\`,
		`${liste('Objets', spec.choixColonnes)} \\`,
		`${liste('Données', spec.donnees)}]`,
		...(spec.griser ? ['#v(0.2cm)', `#align(left)[${texte(ECHIQUIER_CONSIGNE_HACHURE)}]`] : []),
		']]'
	].join('\n');
}
