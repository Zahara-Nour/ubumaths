/**
 * `pnpm classiques` : réserver des chapitres et ouvrir leurs sessions
 * ===================================================================
 *
 *   pnpm classiques                          état des chapitres
 *   pnpm classiques lancer [<lot>…] [--essai]
 *   pnpm classiques reserver <lot> [--essai]
 *
 * Même mécanique que `pnpm outils` : la réservation est un commit de docs/wip/classiques-lots.md
 * poussé sur `main` avant tout travail, sans toucher l'arbre du dépôt principal
 * (`../lots/effets.ts`). `lancer` crée ensuite le worktree `../ubumaths-wt-classiques-<lot>`
 * (branche `feat/classiques-<lot>`) et une fenêtre tmux où Claude commence par
 * `/classiques-chapitre <lot>`.
 */

import {
	LotsError,
	aujourdhui,
	commitSurOrigine,
	depotPrincipal,
	lireSurOrigine,
	ouvrirSessionDeLot,
	pousserSurMain,
	recupererMain
} from '../lots/effets.ts';
import { TableauError, type LigneDeLot } from '../lots/tableau.ts';
import {
	choisir,
	commandeDeSession,
	lireLots,
	messageDeCommit,
	parseArgs,
	reserver,
	sujet
} from './logique.ts';

// Constantes

const FICHIER = 'docs/wip/classiques-lots.md';
const SESSION_TMUX = process.env.CLASSIQUES_TMUX ?? 'main';
const ESSAIS_DE_PUSH = 3;

// Functions

/** Rien n'est écrit tant que le push n'a pas réussi ; `main` a bougé : on relit et on rechoisit. */
function reserverSurMain(principal: string, noms: string[], essai: boolean): LigneDeLot[] {
	for (let essaiDePush = 1; essaiDePush <= ESSAIS_DE_PUSH; essaiDePush++) {
		const base = recupererMain(principal);
		const texte = lireSurOrigine(principal, base, FICHIER);
		const { pris, refus } = choisir(lireLots(texte), noms);
		for (const r of refus) console.log(`- ${r.nom} : ${r.raison}`);
		console.log(
			pris.length === 0
				? 'Aucun chapitre à prendre.'
				: `Chapitres pris : ${pris.map((l) => l.nom).join(', ')}`
		);
		if (essai || pris.length === 0) return pris;
		const commit = commitSurOrigine(
			principal,
			base,
			FICHIER,
			reserver(texte, pris, aujourdhui()),
			messageDeCommit(pris)
		);
		if (pousserSurMain(principal, commit) === 'poussee') {
			console.log('Réservation poussée sur main.');
			return pris;
		}
		console.log('main a bougé pendant la réservation : relecture.');
	}
	throw new LotsError(`Push refusé ${ESSAIS_DE_PUSH} fois, rien n'est réservé : prévenir David.`);
}

function main(): void {
	const commande = parseArgs(process.argv.slice(2));
	const principal = process.env.CLASSIQUES_DEPOT ?? depotPrincipal();
	if (commande.action === 'liste') {
		const base = recupererMain(principal);
		for (const lot of lireLots(lireSurOrigine(principal, base, FICHIER))) {
			const etat = lot.etat === 'libre' ? (lot.attend ? 'attend' : 'libre') : lot.prisPar;
			console.log(`${lot.nom.padEnd(30)} ${etat}`);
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
	const ratees = pris.filter(({ nom }) => {
		const session = {
			lot: nom,
			sujet: sujet(nom),
			branche: `feat/${sujet(nom)}`,
			tmux: SESSION_TMUX,
			commande: (worktree: string) => commandeDeSession(nom, principal, worktree)
		};
		return !ouvrirSessionDeLot(principal, session, commande.essai);
	});
	if (ratees.length > 0) {
		console.log(
			`\nRéservés mais sans session : ${ratees.map((l) => l.nom).join(', ')} ` +
				'(les ouvrir à la main : /classiques-chapitre <lot>).'
		);
		process.exitCode = 1;
	}
}

try {
	main();
} catch (e) {
	if (e instanceof TableauError || e instanceof LotsError) {
		console.error(e.message);
		process.exit(1);
	}
	throw e;
}
