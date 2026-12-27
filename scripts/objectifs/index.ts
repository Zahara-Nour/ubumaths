/**
 * `pnpm objectifs` : réserver des chapitres et ouvrir leurs sessions
 * ===================================================================
 *
 *   pnpm objectifs [<niveau>]                état des chapitres
 *   pnpm objectifs reserver <niveau|lot> [--essai]
 *   pnpm objectifs lancer <niveau>|<lot>… [--essai]
 *
 * Même mécanique que `pnpm classiques` : la réservation est un commit de docs/wip/objectifs-lots.md
 * poussé sur `main` avant tout travail, sans toucher l'arbre du dépôt principal
 * (`../lots/effets.ts`). Deux sessions qui demandent le même niveau en même temps : le push de la
 * seconde est refusé, elle relit le tableau et prend le chapitre suivant. `lancer` crée ensuite le
 * worktree `../ubumaths-wt-objectifs-<lot>` (branche `feat/objectifs-<lot>`) et une fenêtre tmux où
 * Claude commence par `/objectifs-chapitre <lot>`.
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
	niveauDe,
	parseArgs,
	reserver,
	sujet,
	type CommandeObjectifs
} from './logique.ts';

// Constantes

const FICHIER = 'docs/wip/objectifs-lots.md';
const SESSION_TMUX = process.env.OBJECTIFS_TMUX ?? 'main';
const ESSAIS_DE_PUSH = 3;

// Functions

/** Rien n'est écrit tant que le push n'a pas réussi ; `main` a bougé : on relit et on rechoisit. */
function reserverSurMain(
	principal: string,
	commande: CommandeObjectifs,
	essai: boolean
): LigneDeLot[] {
	for (let essaiDePush = 1; essaiDePush <= ESSAIS_DE_PUSH; essaiDePush++) {
		recupererMain(principal);
		const texte = lireSurOrigine(principal, FICHIER);
		const { pris, refus } = choisir(lireLots(texte), commande);
		for (const r of refus) console.log(`- ${r.nom} : ${r.raison}`);
		if (pris.length === 0) {
			console.log('Aucun chapitre à prendre.');
			return pris;
		}
		const noms = pris.map((l) => l.nom).join(', ');
		if (essai) {
			console.log(`Seraient pris : ${noms}`);
			return pris;
		}
		const commit = commitSurOrigine(
			principal,
			FICHIER,
			reserver(texte, pris, aujourdhui()),
			messageDeCommit(pris)
		);
		if (pousserSurMain(principal, commit) === 'poussee') {
			console.log(`Réservé, poussé sur main : ${noms}`);
			return pris;
		}
		console.log('main a bougé pendant la réservation : relecture.');
	}
	throw new LotsError(`Push refusé ${ESSAIS_DE_PUSH} fois, rien n'est réservé : prévenir David.`);
}

function lister(principal: string, niveau: string | undefined): void {
	recupererMain(principal);
	const lots = lireLots(lireSurOrigine(principal, FICHIER)).filter(
		(l) => niveau === undefined || niveauDe(l.nom) === niveau
	);
	for (const lot of lots) {
		const etat = lot.etat === 'libre' ? (lot.attend ? 'attend' : 'libre') : lot.prisPar;
		console.log(`${lot.nom.padEnd(40)} ${etat}`);
	}
	const compte = (etat: LigneDeLot['etat']) => lots.filter((l) => l.etat === etat).length;
	console.log(
		`\n${lots.length} chapitres : ${compte('fait')} faits, ${compte('en-cours')} en cours, ${compte('libre')} libres`
	);
}

function main(): void {
	const commande = parseArgs(process.argv.slice(2));
	const principal = process.env.OBJECTIFS_DEPOT ?? depotPrincipal();
	if (commande.action === 'liste') {
		lister(principal, commande.niveau);
		return;
	}
	const pris = reserverSurMain(principal, commande, commande.essai);
	if (commande.action === 'reserver') {
		if (pris.length === 0) process.exitCode = 1;
		return;
	}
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
				'(les ouvrir à la main : /objectifs-chapitre <lot>).'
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
