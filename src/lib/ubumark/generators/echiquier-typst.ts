/**
 * Bloc ```echiquier → Typst
 * =========================
 *
 * - Tableau de l'auteur (sans `construire: oui`, ou avec `solution: oui`) : en-têtes en gras
 *   sur fond gris, données dans les cases.
 * - À construire : un tableau vide d'une ligne et d'une colonne de plus que l'attendu (Q4 de
 *   la phase 0 : sa taille ne donne pas la réponse), puis les listes « Grandeurs », « Objets »
 *   et « Données » dessous ; l'élève écrit au crayon.
 *
 * Formes Typst natives (`#table`). Un bloc en erreur devient le cadre neutre « Échiquier
 * indisponible » — jamais une erreur de compilation (une seule erreur Typst fait échouer
 * toute la fiche).
 *
 * @module ubumark/generators/echiquier-typst
 */

import { ECHIQUIER_UNAVAILABLE, type EchiquierNode } from '../types/echiquier';
import { escapeTypst, escapeTypstBrackets } from './typst-generator';

// ============================================================================
// CONSTANTES
// ============================================================================

const FRAME = 'stroke: 0.5pt + luma(160), inset: 6pt, radius: 3pt';

const UNAVAILABLE_TYPST = `#block(${FRAME})[${ECHIQUIER_UNAVAILABLE}]`;

/** Largeur d'une colonne vide (cm) et hauteur d'une rangée vide (cm) */
const LARGEUR_VIDE_CM = 2.8;
const HAUTEUR_VIDE_CM = 0.9;

// ============================================================================
// FONCTIONS
// ============================================================================

const texte = (t: string) => escapeTypstBrackets(escapeTypst(t));

/** Un en-tête, sur fond gris ; vide (à construire) : la case grise seule */
const enTete = (t: string) => `table.cell(fill: luma(235))[${t === '' ? '' : `*${texte(t)}*`}]`;

/** Un tableau Typst : `entetesColonnes` en haut, `lignes` (en-tête puis cases) dessous */
function tableau(
	colonnes: string[],
	lignes: { entete: string; cases: string[] }[],
	vide: boolean
): string {
	const n = colonnes.length + 1;
	const largeur = vide ? `${LARGEUR_VIDE_CM}cm` : 'auto';
	const hauteur = vide ? `${HAUTEUR_VIDE_CM}cm` : 'auto';
	const cellules = [
		'[]',
		...colonnes.map(enTete),
		...lignes.flatMap((l) => [enTete(l.entete), ...l.cases.map((c) => `[${texte(c)}]`)])
	];
	return `#table(columns: (${Array(n).fill(largeur).join(', ')}), rows: ${hauteur}, align: center + horizon, stroke: 0.6pt + luma(60), ${cellules.join(', ')})`;
}

/** Typst d'un bloc ```echiquier */
export function generateEchiquierTypst(node: EchiquierNode): string {
	const spec = node.spec;
	if (node.errors.length > 0 || spec === null) return UNAVAILABLE_TYPST;

	if (!spec.construire || (spec.solution && !spec.masque)) {
		const corps = tableau(
			spec.colonnes,
			spec.lignes.map((entete, l) => ({ entete, cases: spec.cases[l] })),
			false
		);
		return `#align(center)[#block(breakable: false)[\n${corps}\n]]`;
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
		']]'
	].join('\n');
}
