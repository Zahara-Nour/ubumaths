/**
 * `pnpm classiques` : ce qui se décide sans git ni tmux
 * =====================================================
 *
 * Un lot = un chapitre d'un niveau (docs/wip/classiques-lots.md) : ses fiches « Grands
 * classiques » et « Pour aller plus loin ». Lecture, choix et réservation : `../lots/tableau.ts`.
 * Tests : `scripts/__tests__/classiques-lots.test.ts`.
 */

import { commandeDeSessionClaude } from '../lots/commandes.ts';
import {
	choisirLots,
	lireArguments,
	lireTableau,
	lotsPris,
	reserverLots,
	type Choix,
	type Commande,
	type LigneDeLot
} from '../lots/tableau.ts';

// Constantes

/** Trois sessions à la fois (David, 2026-12-24) : chacune fait rédiger des agents en Opus */
export const MAX_EN_COURS = 3;
export const PREFIXE_SUJET = 'classiques-';

export const USAGE = [
	'Usage :',
	'  pnpm classiques                         état des chapitres (docs/wip/classiques-lots.md)',
	'  pnpm classiques lancer [<lot>…] [--essai]',
	'      réserve les chapitres nommés, ou les premiers libres jusqu’à',
	`      ${MAX_EN_COURS} en cours, puis ouvre une session par chapitre (worktree, tmux, Remote Control)`,
	'  pnpm classiques reserver <lot> [--essai]   réserve un seul chapitre, sans rien lancer',
	'Un chapitre dont les notes commencent par « attend » ne part pas (liste du niveau à valider).'
].join('\n');

// Functions

export function lireLots(texte: string): LigneDeLot[] {
	return lireTableau(texte, PREFIXE_SUJET);
}

export function parseArgs(args: string[]): Commande {
	return lireArguments(args, USAGE);
}

export function choisir(lots: LigneDeLot[], noms: string[]): Choix<LigneDeLot> {
	return choisirLots(lots, noms, { maxEnCours: MAX_EN_COURS });
}

export function reserver(texte: string, lots: LigneDeLot[], date: string): string {
	return reserverLots(texte, lots, date, PREFIXE_SUJET);
}

export function sujet(lot: string): string {
	return `${PREFIXE_SUJET}${lot}`;
}

export function messageDeCommit(lots: LigneDeLot[]): string {
	return `docs(wip): classiques-lots, ${lotsPris(lots)}`;
}

/** Comme `pnpm outils` : dépendances dans le worktree, Claude depuis le dépôt principal. */
export function commandeDeSession(lot: string, principal: string, worktree: string): string {
	return commandeDeSessionClaude({
		worktree,
		principal,
		argument: `/classiques-chapitre ${lot}`,
		nom: sujet(lot)
	});
}
