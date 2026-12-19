/**
 * Moteur du bloc ```rayer
 * =======================
 *
 * - `lireNombres` : les nombres écrits par l'auteur (`entiers`, `relatifs de -9 à 9`,
 *   `décimaux de 0,5 à 9,5`).
 * - `ecrireValeur` : un nombre de la grille écrit pour l'élève (`−3`, `4,5`).
 * - `compterSolutions` : les façons de rayer qui font tomber juste chaque ligne et chaque
 *   colonne, comptées jusqu'à une limite.
 * - `tirerGrille` : d'une graine, les nombres et les cases à rayer ; le tirage est refait tant
 *   que la grille a plus d'une façon d'être rayée.
 *
 * Les nombres sont des entiers en unités de l'échelle (10 pour les décimaux : 4,5 → 45) : les
 * totaux se calculent sans erreur d'arrondi.
 *
 * Sans dépendance à l'écran : le parseur, le juge, l'écran et le PDF le partagent.
 *
 * @module ubumark/utils/rayer-moteur
 */

import { createRandomSource, randomInt, shuffled, type RandomSource } from '#lib/utils/random.ts';
import {
	RAYER_MIN_VALEURS,
	type GrilleRayer,
	type Nombres,
	type NombresKind
} from '../types/rayer';

// ============================================================================
// CONSTANTES
// ============================================================================

/** Signe moins typographique */
const MOINS = '−';

/** Grilles tirées avant de renoncer (mesuré : au pire 1 sur 7 a une seule solution) */
const ESSAIS_GRILLE = 300;

/** Tirages des cases à rayer d'une grille avant d'en tirer d'autres nombres */
const ESSAIS_RAYURES = 20;

const PAR_DEFAUT: Record<NombresKind, Nombres> = {
	entiers: { kind: 'entiers', min: 1, max: 9, echelle: 1 },
	relatifs: { kind: 'relatifs', min: -9, max: 9, echelle: 1 },
	decimaux: { kind: 'decimaux', min: 1, max: 99, echelle: 10 }
};

const sansAccent = (texte: string) => texte.normalize('NFD').replace(/[̀-ͯ]/g, '');

// ============================================================================
// NOMBRES
// ============================================================================

export type NombresLus = { ok: true; nombres: Nombres } | { ok: false; message: string };

/** Les valeurs qu'une plage peut tirer : jamais 0, jamais un entier pour les décimaux */
export function valeursPossibles(nombres: Nombres): number[] {
	const valeurs: number[] = [];
	for (let v = nombres.min; v <= nombres.max; v++) {
		if (v === 0) continue;
		if (nombres.echelle === 10 && v % 10 === 0) continue;
		valeurs.push(v);
	}
	return valeurs;
}

/** Une borne écrite : `-9`, `−9`, `4,5`, `4.5` ; null si ce n'est pas un nombre */
function lireBorne(texte: string): { valeur: number; decimales: number } | null {
	const m = /^([-−]?)(\d+)(?:[,.](\d+))?$/.exec(texte);
	if (!m) return null;
	const decimales = m[3]?.length ?? 0;
	const valeur = Number(`${m[2]}.${m[3] ?? '0'}`) * (m[1] === '' ? 1 : -1);
	return { valeur, decimales };
}

/** Lit la ligne `nombres:` d'un bloc ; accents, majuscules et signe moins tolérés */
export function lireNombres(texte: string): NombresLus {
	const brut = texte.trim();
	const t = sansAccent(brut.toLowerCase()).replace(/\s+/g, ' ');
	const m = /^(entiers|relatifs|decimaux)(?: de (\S+) a (\S+))?$/.exec(t);
	if (!m) {
		return {
			ok: false,
			message: `nombres « ${brut} » inconnus (entiers, relatifs, décimaux ; bornes au choix : entiers de 1 à 20)`
		};
	}
	const kind = m[1] as NombresKind;
	if (m[2] === undefined) return { ok: true, nombres: PAR_DEFAUT[kind] };

	const refus = (raison: string): NombresLus => ({
		ok: false,
		message: `nombres « ${brut} » : ${raison}`
	});
	const a = lireBorne(m[2]);
	const b = lireBorne(m[3]);
	if (a === null || b === null) return refus('bornes illisibles (ex. de 1 à 20)');
	if (a.valeur >= b.valeur) return refus('bornes à l’envers (la plus petite d’abord)');

	let nombres: Nombres;
	if (kind === 'decimaux') {
		if (a.decimales > 1 || b.decimales > 1) {
			return refus('un chiffre après la virgule au plus');
		}
		nombres = { kind, min: Math.round(a.valeur * 10), max: Math.round(b.valeur * 10), echelle: 10 };
		if (nombres.min < 1 || nombres.max > 999) return refus('décimaux de 0,1 à 99,9');
	} else {
		if (a.decimales > 0 || b.decimales > 0) return refus(`des ${kind} : pas de virgule`);
		nombres = { kind, min: a.valeur, max: b.valeur, echelle: 1 };
		if (kind === 'entiers' && (nombres.min < 1 || nombres.max > 99)) {
			return refus('entiers de 1 à 99');
		}
		if (kind === 'relatifs') {
			if (nombres.min >= 0 || nombres.max <= 0) {
				return refus('des relatifs : un nombre négatif et un nombre positif (ex. de -9 à 9)');
			}
			if (nombres.min < -99 || nombres.max > 99) return refus('relatifs de -99 à 99');
		}
	}
	if (valeursPossibles(nombres).length < RAYER_MIN_VALEURS) {
		return refus(`bornes trop proches, au moins ${RAYER_MIN_VALEURS} nombres possibles`);
	}
	return { ok: true, nombres };
}

/** Un nombre de la grille écrit pour l'élève : `−3`, `4,5` (jamais `4,0`) */
export function ecrireValeur(valeur: number, echelle: 1 | 10): string {
	const signe = valeur < 0 ? MOINS : '';
	const absolu = Math.abs(valeur);
	if (echelle === 1 || absolu % 10 === 0) return `${signe}${absolu / echelle}`;
	return `${signe}${Math.floor(absolu / 10)},${absolu % 10}`;
}

/**
 * Le plus long des nombres et des totaux qu'une grille peut montrer, écrit comme dans la
 * grille : il fixe la largeur des colonnes (`colonnesSurTelephone`)
 */
export function plusLongTexte(nombres: Nombres, colonnes: number, lignes: number): string {
	const candidats = [nombres.min, nombres.max, colonnes * nombres.max, lignes * nombres.max];
	if (nombres.min < 0) candidats.push(colonnes * nombres.min, lignes * nombres.min);
	const textes = candidats.map((v) => ecrireValeur(v, nombres.echelle));
	return textes.reduce((plus, t) => (t.length > plus.length ? t : plus));
}

/**
 * Colonnes de nombres qui tiennent sur un téléphone de 375 px de large (iPhone SE), dans la
 * carte d'une question, colonne des totaux en plus. Mêmes seuils que le labyrinthe (mesurés le
 * 2026-11-24 avec des cases d'au moins 34 px) : 7 colonnes en tout jusqu'à 3 caractères, 5 de 4
 * à 6, 4 au-delà.
 */
export function colonnesSurTelephone(nombres: Nombres, colonnes: number, lignes: number): number {
	const longueur = plusLongTexte(nombres, colonnes, lignes).length;
	if (longueur <= 3) return 6;
	if (longueur <= 6) return 4;
	return 3;
}

// ============================================================================
// SOLUTIONS
// ============================================================================

/**
 * Les façons de rayer (cases gardées de chaque ligne) qui donnent chaque total de ligne et de
 * colonne, comptées jusqu'à `limite`. Une ligne toute rayée compte (total 0).
 */
export function compterSolutions(
	valeurs: readonly (readonly number[])[],
	totauxLignes: readonly number[],
	totauxColonnes: readonly number[],
	limite = 2
): number {
	const lignes = valeurs.length;
	const colonnes = valeurs[0]?.length ?? 0;
	if (lignes === 0 || colonnes === 0) return 0;

	// Pour chaque ligne, les masques de cases gardées qui donnent son total
	const choix = valeurs.map((ligne, l) => {
		const masques: number[] = [];
		for (let m = 0; m < 1 << colonnes; m++) {
			let somme = 0;
			for (let c = 0; c < colonnes; c++) if (m & (1 << c)) somme += ligne[c];
			if (somme === totauxLignes[l]) masques.push(m);
		}
		return masques;
	});

	// Ce que les lignes restantes peuvent encore ajouter à chaque colonne, au moins et au plus
	const auMoins: number[][] = Array.from({ length: lignes + 1 }, () => Array(colonnes).fill(0));
	const auPlus: number[][] = Array.from({ length: lignes + 1 }, () => Array(colonnes).fill(0));
	for (let l = lignes - 1; l >= 0; l--) {
		for (let c = 0; c < colonnes; c++) {
			auMoins[l][c] = auMoins[l + 1][c] + Math.min(0, valeurs[l][c]);
			auPlus[l][c] = auPlus[l + 1][c] + Math.max(0, valeurs[l][c]);
		}
	}

	const cumul: number[] = Array(colonnes).fill(0);
	let trouvees = 0;

	const poser = (l: number, m: number, signe: 1 | -1) => {
		for (let c = 0; c < colonnes; c++) if (m & (1 << c)) cumul[c] += signe * valeurs[l][c];
	};
	const encorePossible = (l: number) =>
		cumul.every((s, c) => {
			const reste = totauxColonnes[c] - s;
			return reste >= auMoins[l][c] && reste <= auPlus[l][c];
		});

	const chercher = (l: number) => {
		if (l === lignes) {
			if (cumul.every((s, c) => s === totauxColonnes[c])) trouvees++;
			return;
		}
		for (const m of choix[l]) {
			poser(l, m, 1);
			if (encorePossible(l + 1)) chercher(l + 1);
			poser(l, m, -1);
			if (trouvees >= limite) return;
		}
	};
	chercher(0);
	return Math.min(trouvees, limite);
}

// ============================================================================
// TIRAGE
// ============================================================================

/** Les cases à rayer : entre un quart et la moitié, chaque ligne et colonne en garde une */
function tirerRayures(colonnes: number, lignes: number, random: RandomSource): boolean[][] | null {
	const n = colonnes * lignes;
	const combien = randomInt(Math.ceil(n / 4), Math.floor(n / 2), random);
	const indices = Array.from({ length: n }, (_, i) => i);
	for (let essai = 0; essai < ESSAIS_RAYURES; essai++) {
		const rayees = Array.from({ length: lignes }, () => Array<boolean>(colonnes).fill(false));
		for (const i of shuffled(indices, random).slice(0, combien)) {
			rayees[Math.floor(i / colonnes)][i % colonnes] = true;
		}
		const lignesOk = rayees.every((ligne) => ligne.some((r) => !r));
		const colonnesOk = Array.from({ length: colonnes }, (_, c) => c).every((c) =>
			rayees.some((ligne) => !ligne[c])
		);
		if (lignesOk && colonnesOk) return rayees;
	}
	return null;
}

/**
 * La grille d'une graine : même graine, même grille ; null si aucune grille à une seule
 * solution n'a été trouvée (plage trop étroite : `lireNombres` l'empêche en pratique).
 *
 * ⚠️ Seule la graine est gardée dans l'énoncé d'une instance, alors que le juge lit la grille
 * écrite dans la réponse attendue : toute modification du tirage (ici, `utils/random.ts`)
 * redessinerait une autre grille sur les copies existantes. Test « golden » :
 * `rayer-moteur.test.ts`.
 */
export function tirerGrille(
	colonnes: number,
	lignes: number,
	nombres: Nombres,
	graine: number
): GrilleRayer | null {
	const random = createRandomSource(graine);
	const possibles = valeursPossibles(nombres);
	for (let essai = 0; essai < ESSAIS_GRILLE; essai++) {
		const valeurs = Array.from({ length: lignes }, () =>
			Array.from({ length: colonnes }, () => possibles[randomInt(0, possibles.length - 1, random)])
		);
		const rayees = tirerRayures(colonnes, lignes, random);
		if (rayees === null) continue;
		const totauxLignes = valeurs.map((ligne, l) =>
			ligne.reduce((s, v, c) => s + (rayees[l][c] ? 0 : v), 0)
		);
		const totauxColonnes = Array.from({ length: colonnes }, (_, c) =>
			valeurs.reduce((s, ligne, l) => s + (rayees[l][c] ? 0 : ligne[c]), 0)
		);
		if (compterSolutions(valeurs, totauxLignes, totauxColonnes) === 1) {
			return { valeurs, rayees, totauxLignes, totauxColonnes };
		}
	}
	return null;
}
