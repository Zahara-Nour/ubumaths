/**
 * `pnpm ecarts lancer` : ranger les écarts neufs, réserver des lots, ouvrir leurs sessions
 * ======================================================================================
 *
 *   pnpm ecarts lancer [<lot>…] [--essai]
 *
 * David ne fait rien (décision du 2026-12-05) :
 * 1. écarts à ranger sur `origin/main` → une fenêtre tmux `ecarts-rangement`
 *    (Claude, Remote Control, `/prendre-lot --ranger`) ; la commande attend que
 *    `main` n'ait plus rien à ranger (toutes les 20 s, 15 min au plus), puis
 *    ferme la fenêtre ; au-delà de 15 min, elle la ferme aussi, lance quand même
 *    et prévient David ;
 * 2. réservation des lots (règles de la skill `prendre-lot`), un commit de
 *    `docs/wip/ecarts-lots.md` sur `origin/main`, poussé avant tout travail ;
 * 3. pour chaque lot pris : worktree `../ubumaths-wt-ecarts-<lot>` (branche
 *    `fix/ecarts-<lot>`) et fenêtre tmux `ecarts-<lot>` qui commence par
 *    `/prendre-lot <lot>`.
 *
 * Le dépôt principal n'est jamais touché (voir `scripts/lots/effets.ts`).
 * Doc : docs/pratiques/registre-des-ecarts.md.
 */

import { spawnSync } from 'node:child_process';
import { resolve } from 'node:path';
import {
	LotsError,
	aujourdhui,
	commitSurOrigine,
	depotPrincipal,
	fenetreExiste,
	lireSurOrigine,
	ouvrirFenetre,
	pousserSurMain,
	preparerWorktree,
	recupererMain,
	tmux
} from '../../lots/effets.ts';
import {
	LancerError,
	SUJET_RANGEMENT,
	choisir,
	commandeDeRangement,
	commandeDeSession,
	ecartsARanger,
	lireLots,
	messageDeCommit,
	parseArgs,
	reserver,
	sujet,
	type Lot
} from './logique.ts';

// Constantes

const LOTS = 'docs/wip/ecarts-lots.md';
const REGISTRE = 'docs/ecarts/registre.md';
const SESSION_TMUX = process.env.ECARTS_TMUX ?? 'main';
const ESSAIS_DE_PUSH = 3;
const ATTENTE_ENTRE_DEUX_LECTURES_MS = 20_000;
const ATTENTE_MAX_MS = 15 * 60_000;

// Functions

function attendre(ms: number): void {
	Atomics.wait(new Int32Array(new SharedArrayBuffer(4)), 0, 0, ms);
}

function aRangerSurOrigine(principal: string): string[] {
	const base = recupererMain(principal);
	return ecartsARanger(
		lireSurOrigine(principal, base, REGISTRE),
		lireSurOrigine(principal, base, LOTS)
	);
}

function prevenirDavid(texte: string, principal: string): void {
	spawnSync('pnpm', ['prevenir', 'geste', texte], { cwd: principal, stdio: 'ignore' });
}

/** Étape 1 : une session Claude range, la commande attend que `main` n'ait plus rien à ranger. */
function ranger(principal: string, essai: boolean): void {
	const aRanger = aRangerSurOrigine(principal);
	if (aRanger.length === 0) {
		console.log('À ranger : rien.');
		return;
	}
	console.log(`À ranger : ${aRanger.join(' ')}`);
	if (essai) {
		console.log(`  tmux ${SESSION_TMUX}:${SUJET_RANGEMENT} : ${commandeDeRangement(principal)}`);
		console.log('  (essai : les lots ci-dessous sont choisis sans ce rangement)');
		return;
	}
	if (fenetreExiste(SESSION_TMUX, SUJET_RANGEMENT)) {
		console.log(`Une session ${SUJET_RANGEMENT} tourne déjà : on attend la sienne.`);
	} else if (
		!ouvrirFenetre(SESSION_TMUX, SUJET_RANGEMENT, principal, commandeDeRangement(principal))
	) {
		throw new LotsError('Fenêtre tmux de rangement refusée : rien n’est réservé.');
	} else {
		console.log(`Session ${SUJET_RANGEMENT} lancée (tmux ${SESSION_TMUX}:${SUJET_RANGEMENT}).`);
	}

	const debut = Date.now();
	while (Date.now() - debut < ATTENTE_MAX_MS) {
		attendre(ATTENTE_ENTRE_DEUX_LECTURES_MS);
		const reste = aRangerSurOrigine(principal);
		if (reste.length === 0) {
			console.log('Rangement poussé sur main.');
			// Laisser à la session le temps de finir son message avant de fermer sa fenêtre.
			attendre(ATTENTE_ENTRE_DEUX_LECTURES_MS);
			tmux(['kill-window', '-t', `${SESSION_TMUX}:${SUJET_RANGEMENT}`]);
			return;
		}
	}
	const reste = aRangerSurOrigine(principal);
	// Fermée, pour qu'elle ne pousse plus rien pendant que les lots travaillent et
	// qu'elle ne bloque pas le lancement suivant (qui attendrait « la sienne »).
	tmux(['kill-window', '-t', `${SESSION_TMUX}:${SUJET_RANGEMENT}`]);
	console.log(
		`Rangement pas fini en 15 min (reste : ${reste.join(' ')}) : fenêtre ${SUJET_RANGEMENT} fermée, lots lancés quand même.`
	);
	prevenirDavid(
		`rangement des écarts pas fini en 15 min (reste ${reste.join(' ')}) ; session fermée, lots lancés quand même`,
		principal
	);
}

/**
 * Étape 2 : choisit et réserve. Rien n'est écrit tant que le push n'a pas
 * réussi ; push refusé par une course → relecture et nouveau choix.
 */
function reserverSurMain(principal: string, noms: string[], essai: boolean): Lot[] {
	for (let essaiDePush = 1; essaiDePush <= ESSAIS_DE_PUSH; essaiDePush++) {
		const base = recupererMain(principal);
		const texte = lireSurOrigine(principal, base, LOTS);
		const { pris, refus } = choisir(lireLots(texte), noms);
		for (const r of refus) console.log(`- ${r.nom} : ${r.raison}`);
		if (pris.length === 0) {
			console.log('Aucun lot à prendre.');
			return [];
		}
		console.log(`Lots pris : ${pris.map((l) => l.nom).join(', ')}`);
		if (essai) return pris;

		const commit = commitSurOrigine(
			principal,
			base,
			LOTS,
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

/** Étape 3 : worktree et fenêtre tmux. Un lot qui échoue n'arrête pas les autres. */
function ouvrirSession(principal: string, lot: Lot, essai: boolean): boolean {
	const nom = sujet(lot.nom);
	const worktree = resolve(principal, '..', `ubumaths-wt-${nom}`);
	const branche = `fix/${nom}`;
	const commande = commandeDeSession(lot.nom, principal, worktree);
	if (essai) {
		console.log(`\n[${lot.nom}] worktree ${worktree} (branche ${branche})`);
		console.log(`  tmux ${SESSION_TMUX}:${nom} : ${commande}`);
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

/** Appelée par `scripts/ecarts/index.ts` pour `pnpm ecarts lancer …`. */
export function lancer(args: string[]): void {
	try {
		const commande = parseArgs(args);
		const principal = process.env.ECARTS_DEPOT ?? depotPrincipal();
		ranger(principal, commande.essai);
		const pris = reserverSurMain(principal, commande.lots, commande.essai);
		if (pris.length === 0) return;
		if (!commande.essai) recupererMain(principal);
		const ratees = pris.filter((lot) => !ouvrirSession(principal, lot, commande.essai));
		if (ratees.length > 0) {
			console.log(
				`\nRéservés mais sans session : ${ratees.map((l) => l.nom).join(', ')} ` +
					`(les ouvrir à la main : /prendre-lot <lot>).`
			);
			process.exitCode = 1;
		}
	} catch (e) {
		if (e instanceof LancerError || e instanceof LotsError) {
			console.error(e.message);
			process.exit(1);
		}
		throw e;
	}
}
