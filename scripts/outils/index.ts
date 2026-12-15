/**
 * `pnpm outils` : réserver les lots d'outils manquants et ouvrir leurs sessions
 * ============================================================================
 *
 *   pnpm outils                          état des lots
 *   pnpm outils lancer [<lot>…] [--essai]
 *   pnpm outils reserver <lot> [--essai]
 *
 * Les lots et leurs règles : docs/wip/outils-lots.md. Un outil du § 1 « À
 * faire » de docs/wip/outils-manquants.md qu'aucun lot ne cite est signalé par
 * `pnpm outils`, et rangé par `lancer` et `reserver` dans un lot neuf (nommé
 * par son numéro, en bas du tableau), dans le commit de la réservation. La réservation est un
 * commit de ce seul fichier sur `main`, poussé avant tout travail (comme
 * /prendre-lot pour les écarts). `lancer` crée ensuite, pour chaque lot pris,
 * le worktree `../ubumaths-wt-outil-<lot>` (branche `feat/outil-<lot>`) et une
 * fenêtre tmux dans la session `main` : Claude avec Remote Control, nommé
 * `outil-<lot>`, qui commence par `/prendre-outil <lot>`.
 *
 * Le dépôt principal est partagé par toutes les sessions : son arbre et sa
 * branche `main` locale ne sont **jamais touchés** (une autre session peut y
 * avoir un fichier modifié, un pull ou un rebase serait refusé ou laissé à
 * moitié). Le commit de réservation est construit sur `origin/main` dans un
 * index temporaire (`read-tree`, `update-index`, `commit-tree`) puis poussé
 * vers `main` ; push refusé = une autre session a poussé entre-temps → on
 * relit `origin/main` et on recommence le choix (trois essais). Le `main`
 * local du dépôt principal le reçoit au prochain `git pull --rebase`.
 */

import { resolve } from 'node:path';
import {
	LotsError,
	aujourdhui,
	commitSurOrigine,
	depotPrincipal,
	lireSurOrigine,
	ouvrirFenetre,
	pousserSurMain,
	preparerWorktree,
	recupererMain
} from '../lots/effets';
import {
	OutilsError,
	choisir,
	commandeDeSession,
	lireLots,
	lireOutilsAFaire,
	messageDeCommit,
	outilsSansLot,
	parseArgs,
	rangerOutils,
	reserver,
	sujet,
	type Lot,
	type OutilAFaire
} from './logique';

// Constantes

const FICHIER = 'docs/wip/outils-lots.md';
const FICHIER_OUTILS = 'docs/wip/outils-manquants.md';
const SESSION_TMUX = process.env.OUTILS_TMUX ?? 'main';
const ESSAIS_DE_PUSH = 3;

// Functions

function afficherLots(lots: Lot[]): void {
	for (const lot of lots) {
		const etat = lot.etat === 'libre' ? (lot.attend ? 'attend' : 'libre') : lot.prisPar;
		console.log(`${lot.nom.padEnd(22)} ${lot.outils.padEnd(22)} ${etat}`);
	}
}

function sansLot(principal: string, lots: Lot[]): OutilAFaire[] {
	return outilsSansLot(lireOutilsAFaire(lireSurOrigine(principal, FICHIER_OUTILS)), lots);
}

/**
 * Range les outils sans lot, puis choisit et réserve. Rien n'est écrit tant que le push n'a pas réussi : un
 * échec laisse au plus un objet git orphelin, jamais un fichier modifié ni un
 * commit local à pousser.
 */
function reserverSurMain(principal: string, noms: string[], essai: boolean): Lot[] {
	for (let essaiDePush = 1; essaiDePush <= ESSAIS_DE_PUSH; essaiDePush++) {
		recupererMain(principal);
		const lu = lireSurOrigine(principal, FICHIER);
		const ranges = sansLot(principal, lireLots(lu));
		const texte = rangerOutils(lu, ranges, aujourdhui());
		for (const o of ranges) console.log(`Outil ${o.numero} sans lot : lot neuf « ${o.numero} ».`);
		const { pris, refus } = choisir(lireLots(texte), noms);
		for (const r of refus) console.log(`- ${r.nom} : ${r.raison}`);
		if (pris.length === 0) console.log('Aucun lot à prendre.');
		else console.log(`Lots pris : ${pris.map((l) => l.nom).join(', ')}`);
		if (essai || (pris.length === 0 && ranges.length === 0)) return pris;

		const commit = commitSurOrigine(
			principal,
			FICHIER,
			// Rangement seul : la ligne `status:` n'est réécrite que par une réservation
			pris.length > 0 ? reserver(texte, pris, aujourdhui()) : texte,
			messageDeCommit(pris, ranges)
		);
		if (pousserSurMain(principal, commit) === 'poussee') {
			console.log(
				pris.length > 0 ? 'Réservation poussée sur main.' : 'Lots neufs poussés sur main.'
			);
			return pris;
		}
		console.log('main a bougé pendant la réservation : relecture.');
	}
	throw new OutilsError(`Push refusé ${ESSAIS_DE_PUSH} fois, rien n'est réservé : prévenir David.`);
}

/** Worktree, fichiers d'environnement, fenêtre tmux. Un lot qui échoue n'arrête pas les autres. */
function ouvrirSession(principal: string, lot: Lot, essai: boolean): boolean {
	const nom = sujet(lot.nom);
	const worktree = resolve(principal, '..', `ubumaths-wt-${nom}`);
	const branche = `feat/${nom}`;
	const commande = commandeDeSession(lot.nom, principal, worktree);
	if (essai) {
		console.log(`\n[${lot.nom}] worktree ${worktree} (branche ${branche})`);
		console.log(`  tmux ${SESSION_TMUX} : ${commande}`);
		return true;
	}
	const refus = preparerWorktree(principal, worktree, branche);
	if (refus !== null) {
		console.log(`[${lot.nom}] ${refus} : session non lancée.`);
		return false;
	}
	if (!ouvrirFenetre(SESSION_TMUX, nom, principal, commande)) {
		console.log(`[${lot.nom}] fenêtre tmux refusée ; worktree prêt : ${worktree}`);
		return false;
	}
	console.log(`[${lot.nom}] session ${nom} lancée (tmux ${SESSION_TMUX}:${nom}).`);
	return true;
}

function main(): void {
	const commande = parseArgs(process.argv.slice(2));
	const principal = process.env.OUTILS_DEPOT ?? depotPrincipal();
	if (commande.action === 'liste') {
		recupererMain(principal);
		const lots = lireLots(lireSurOrigine(principal, FICHIER));
		afficherLots(lots);
		const ranges = sansLot(principal, lots);
		if (ranges.length > 0) {
			console.log(
				`\nÀ ranger (outils « à faire » sans lot) : ${ranges.map((o) => o.numero).join(', ')} ` +
					'— `pnpm outils lancer` leur crée un lot chacun.'
			);
		}
		return;
	}
	if (commande.action === 'reserver') {
		reserverSurMain(principal, [commande.lot], commande.essai);
		return;
	}
	const pris = reserverSurMain(principal, commande.lots, commande.essai);
	if (pris.length === 0) return;
	if (!commande.essai) recupererMain(principal);
	const ratees = pris.filter((lot) => !ouvrirSession(principal, lot, commande.essai));
	if (ratees.length > 0) {
		console.log(
			`\nRéservés mais sans session : ${ratees.map((l) => l.nom).join(', ')} ` +
				`(les ouvrir à la main : /prendre-outil <lot>).`
		);
		process.exitCode = 1;
	}
}

try {
	main();
} catch (e) {
	if (e instanceof OutilsError || e instanceof LotsError) {
		console.error(e.message);
		process.exit(1);
	}
	throw e;
}
