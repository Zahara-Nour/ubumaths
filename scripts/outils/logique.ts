/**
 * `pnpm outils` : ce qui se décide sans git ni tmux
 * =================================================
 *
 * Lecture du tableau des lots (`docs/wip/outils-lots.md`), rangement des
 * outils « à faire » d'`outils-manquants.md` § 1 qu'aucun lot ne cite (un lot
 * neuf chacun, en bas du tableau, nommé par son numéro), choix des lots à
 * prendre, écriture de la réservation, commandes de lancement. Les effets
 * (git, worktree, tmux) sont dans `index.ts`, ce qui vaut pour tout tableau de
 * lots dans `../lots/tableau.ts`. Tests :
 * `scripts/__tests__/outils.test.ts`.
 */

import { commandeDeSessionClaude } from '../lots/commandes.ts';
import {
	TableauError,
	cellules,
	choisirLots,
	lireArguments,
	lireTableau,
	lotsPris,
	reserverLots,
	type Choix,
	type Commande,
	type LigneDeLot
} from '../lots/tableau.ts';

// Types

export interface Lot extends LigneDeLot {
	outils: string;
	mathast: boolean;
}

/** Un outil du § 1 « À faire » d'`outils-manquants.md` */
export interface OutilAFaire {
	numero: string;
	/** La cellule « Outil / geste » */
	description: string;
}

export { TableauError as OutilsError };

// Constantes

export const MAX_EN_COURS = 10;
export const PREFIXE_SUJET = 'outil-';

export const USAGE = [
	'Usage :',
	'  pnpm outils                         état des lots (docs/wip/outils-lots.md)',
	'      et outils « à faire » sans lot (docs/wip/outils-manquants.md § 1)',
	'  pnpm outils lancer [<lot>…] [--essai]',
	'      réserve les lots nommés, ou les premiers lots libres jusqu’à',
	`      ${MAX_EN_COURS} en cours, puis ouvre une session par lot (worktree, tmux, Remote Control)`,
	'  pnpm outils reserver <lot> [--essai]   réserve un seul lot, sans rien lancer',
	'lancer et reserver rangent d’abord chaque outil sans lot dans un lot neuf, nommé par son numéro.'
].join('\n');

const LONGUEUR_DESCRIPTION = 120;

// Functions

/** Les lignes du tableau dont la première cellule est un nom de lot entre accents graves. */
export function lireLots(texte: string): Lot[] {
	return lireTableau(texte, PREFIXE_SUJET).map((lot) => ({
		...lot,
		outils: lot.cellules[1],
		mathast: /mathast/i.test(lot.cellules[2])
	}));
}

/**
 * Les outils du § 1 « À faire » d'`outils-manquants.md` : lignes de tableau dont
 * la première cellule est un numéro et la dernière (l'état) commence par « à
 * faire », entre le titre « ## 1. » et le titre suivant ; un numéro vu deux fois
 * ne compte qu'une fois.
 */
export function lireOutilsAFaire(texte: string): OutilAFaire[] {
	const outils: OutilAFaire[] = [];
	let dans = false;
	for (const ligne of texte.split('\n')) {
		if (ligne.startsWith('## ')) {
			dans = ligne.startsWith('## 1.');
			continue;
		}
		if (!dans) continue;
		const c = cellules(ligne);
		if (c === null || !/^\d+$/.test(c[0])) continue;
		// La dernière cellule est l'état : seules les lignes « à faire » comptent
		if (!/^à faire\b/i.test(c[c.length - 1] ?? '')) continue;
		if (outils.some((o) => o.numero === c[0])) continue;
		outils.push({ numero: c[0], description: c[1] ?? '' });
	}
	return outils;
}

/** Les outils qu'aucun lot ne cite dans sa colonne « Outils ». */
export function outilsSansLot(outils: OutilAFaire[], lots: Lot[]): OutilAFaire[] {
	const cites = new Set(lots.flatMap((l) => l.outils.match(/\d+/g) ?? []));
	return outils.filter((o) => !cites.has(o.numero));
}

function resume(description: string): string {
	const plat = description.replace(/\s+/g, ' ').trim();
	if (plat.length <= LONGUEUR_DESCRIPTION) return plat;
	return `${plat.slice(0, LONGUEUR_DESCRIPTION - 1).trimEnd()}…`;
}

/**
 * Le fichier des lots avec un lot neuf par outil sans lot, après la dernière
 * ligne de lot : nommé par le numéro de l'outil, libre, module à préciser en
 * phase 0. Un nom déjà pris par un lot refuse tout (jamais deux lots du même nom).
 */
export function rangerOutils(texte: string, outils: OutilAFaire[], date: string): string {
	if (outils.length === 0) return texte;
	const lots = lireLots(texte);
	for (const outil of outils) {
		if (lots.some((l) => l.nom === outil.numero)) {
			throw new TableauError(
				`Outil ${outil.numero} sans lot, mais un lot s'appelle déjà « ${outil.numero} » : ranger à la main.`
			);
		}
	}
	const lignes = texte.split('\n');
	const derniere = Math.max(...lots.map((l) => l.ligne));
	const neuves = outils.map(
		(o) =>
			`| \`${o.numero}\` | ${o.numero} | à préciser en phase 0 |  | ` +
			`rangé par \`pnpm outils\` le ${date} : ${resume(o.description)} |`
	);
	lignes.splice(derniere + 1, 0, ...neuves);
	return lignes.join('\n');
}

export function parseArgs(args: string[]): Commande {
	return lireArguments(args, USAGE);
}

export function choisir(lots: Lot[], noms: string[]): Choix<Lot> {
	return choisirLots(lots, noms, {
		maxEnCours: MAX_EN_COURS,
		exclusif: { concerne: (l) => l.mathast, raison: 'un autre lot mathAST est en cours' }
	});
}

export function sujet(lot: string): string {
	return `${PREFIXE_SUJET}${lot}`;
}

export function reserver(texte: string, lots: Lot[], date: string): string {
	return reserverLots(texte, lots, date, PREFIXE_SUJET);
}

export function messageDeCommit(lots: Lot[], ranges: OutilAFaire[] = []): string {
	const parties: string[] = [];
	if (ranges.length > 0) {
		const n = ranges.map((o) => o.numero).join(', ');
		parties.push(
			`${ranges.length > 1 ? 'lots' : 'lot'} ${n} ajouté${ranges.length > 1 ? 's' : ''}`
		);
	}
	if (lots.length > 0) {
		parties.push(lotsPris(lots));
	}
	return `docs(wip): outils-lots, ${parties.join(', ')}`;
}

/**
 * La commande de la fenêtre tmux : installer les dépendances dans le worktree,
 * puis Claude depuis le dépôt principal (comme les autres sessions : même
 * mémoire), avec Remote Control, nommé comme le chantier, sur `/prendre-outil`.
 */
export function commandeDeSession(lot: string, principal: string, worktree: string): string {
	return commandeDeSessionClaude({
		worktree,
		principal,
		argument: `/prendre-outil ${lot}`,
		nom: sujet(lot)
	});
}
