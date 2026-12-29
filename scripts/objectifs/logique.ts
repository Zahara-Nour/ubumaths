/**
 * `pnpm objectifs` : ce qui se décide sans git ni tmux
 * ====================================================
 *
 * Un lot = un chapitre d'un niveau (docs/wip/objectifs-lots.md) : ses objectifs et leurs modèles de
 * questions. Lecture, choix et réservation : `../lots/tableau.ts`. Propre à cette commande : on peut
 * donner un NIVEAU (`1spe`) au lieu d'un lot, elle prend alors les prochains chapitres de ce niveau,
 * dans l'ordre de l'année. Tests : `scripts/__tests__/objectifs-lots.test.ts`.
 */

import { commandeDeSessionClaude } from '../lots/commandes.ts';
import {
	TableauError,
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

/** `reserver 1spe` : un chapitre ; `lancer 1spe` : autant que de places libres */
export type CommandeObjectifs = Commande & { niveau?: Niveau };

export type Niveau = (typeof NIVEAUX)[number];

// Constantes

/** Six sessions à la fois (David, 2026-12-29) : chacune fait rédiger des modèles et attend ses validations */
export const MAX_EN_COURS = 6;
export const PREFIXE_SUJET = 'objectifs-';
export const NIVEAUX = ['6e', '5e', '4e', '3e', '2de', '1gen', '1spe', 'tcomp', 'tspe'] as const;

export const USAGE = [
	'Usage :',
	'  pnpm objectifs [<niveau>]               état des chapitres (docs/wip/objectifs-lots.md)',
	'  pnpm objectifs reserver <niveau|lot> [--essai]',
	'      réserve le prochain chapitre du niveau, ou le chapitre nommé, sans rien lancer',
	'  pnpm objectifs lancer <niveau> [--essai]',
	`      réserve les prochains chapitres du niveau, jusqu’à ${MAX_EN_COURS} en cours tous niveaux confondus,`,
	'      puis ouvre une session par chapitre (worktree, tmux, Remote Control)',
	'  pnpm objectifs lancer <lot>… [--essai]  de même, pour les chapitres nommés',
	`Niveaux : ${NIVEAUX.join(', ')}. Un lot : 1spe-derivation.`
].join('\n');

// Functions

function estNiveau(mot: string): mot is Niveau {
	return (NIVEAUX as readonly string[]).includes(mot);
}

export function niveauDe(lot: string): Niveau {
	const niveau = lot.split('-')[0];
	if (!estNiveau(niveau)) throw new TableauError(`Lot ${lot} : niveau inconnu (${niveau}).`);
	return niveau;
}

export function lireLots(texte: string): LigneDeLot[] {
	const lots = lireTableau(texte, PREFIXE_SUJET);
	for (const { nom } of lots) niveauDe(nom);
	return lots;
}

export function parseArgs(args: string[]): CommandeObjectifs {
	if (args.length === 1 && estNiveau(args[0])) return { action: 'liste', niveau: args[0] };
	const commande = lireArguments(args, USAGE);
	if (commande.action === 'liste') return commande;
	const noms = commande.action === 'lancer' ? commande.lots : [commande.lot];
	if (noms.length === 0) throw new TableauError(`lancer demande un niveau ou des lots.\n${USAGE}`);
	const niveau = noms.find(estNiveau);
	if (niveau === undefined) return commande;
	if (noms.length > 1) {
		throw new TableauError(`Un seul niveau à la fois, et pas de lot avec.\n${USAGE}`);
	}
	return { ...commande, niveau };
}

/** Les chapitres à prendre ; la limite compte les sessions de TOUS les niveaux. */
export function choisir(lots: LigneDeLot[], commande: CommandeObjectifs): Choix<LigneDeLot> {
	if (commande.action === 'liste') return { pris: [], refus: [] };
	const { niveau } = commande;
	if (niveau === undefined) {
		const noms = commande.action === 'lancer' ? commande.lots : [commande.lot];
		return choisirLots(lots, noms, { maxEnCours: MAX_EN_COURS });
	}
	const enCours = lots.filter((l) => l.etat === 'en-cours');
	const places = Math.max(0, MAX_EN_COURS - enCours.length);
	if (places === 0) {
		const pris = enCours.map((l) => l.nom).join(', ');
		return { pris: [], refus: [{ nom: niveau, raison: `${MAX_EN_COURS} en cours (${pris})` }] };
	}
	const duNiveau = lots.filter((l) => niveauDe(l.nom) === niveau);
	const voulus = commande.action === 'reserver' ? 1 : places;
	const choix = choisirLots(duNiveau, [], {
		maxEnCours: duNiveau.filter((l) => l.etat === 'en-cours').length + voulus
	});
	if (choix.pris.length > 0 || choix.refus.length > 0) return choix;
	return { pris: [], refus: [{ nom: niveau, raison: 'plus aucun chapitre libre' }] };
}

export function reserver(texte: string, lots: LigneDeLot[], date: string): string {
	return reserverLots(texte, lots, date, PREFIXE_SUJET);
}

export function sujet(lot: string): string {
	return `${PREFIXE_SUJET}${lot}`;
}

export function messageDeCommit(lots: LigneDeLot[]): string {
	return `docs(wip): objectifs-lots, ${lotsPris(lots)}`;
}

/** Comme `pnpm outils` : dépendances dans le worktree, Claude depuis le dépôt principal. */
export function commandeDeSession(lot: string, principal: string, worktree: string): string {
	return commandeDeSessionClaude({
		worktree,
		principal,
		argument: `/objectifs-chapitre ${lot}`,
		nom: sujet(lot)
	});
}
