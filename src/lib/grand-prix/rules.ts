/**
 * Grand Prix de Phynances — règles communes au serveur et aux écrans
 * ==================================================================
 *
 * ADR 0051 (et son complément du 2026-12-10), ADR 0052. Deux formes de course :
 * - `teams` (écuries, 2 à 6) : la ligne d'une écurie vaut la longueur choisie
 *   × le nombre de ses cavaliers (bonnes réponses par cavalier, en moyenne) ;
 * - `solo` (individuelle, 8 cavaliers au plus) : un couloir par cavalier, la
 *   ligne vaut la longueur choisie.
 * La base garde la forme générale : en individuelle, chaque couloir est une
 * « écurie » d'un seul cavalier.
 */

// Types
export type RaceFormat = 'teams' | 'solo';
export type RaceLength = 'short' | 'normal' | 'long';
export type RaceStatus = 'lobby' | 'running' | 'finished';

/** Une écurie (ou un couloir) au classement */
export interface RaceStanding {
	teamIndex: number;
	strides: number;
	finishLine: number | null;
}

/** Annonces du serveur sur le canal privé `grand-prix:<id>` (jamais un prénom) */
export interface RaceEvents {
	rider_joined: { teamIndex: number; raceName: string; riderCount: number };
	started: { teams: Array<{ teamIndex: number; finishLine: number }> };
	strides: { teamIndex: number; strides: number };
	finished: { winnerTeam: number | null; stopped: boolean; standings: RaceStanding[] };
	abandoned: Record<string, never>;
	/** Une question signalée : le nombre de signalements de la course, sans rang ni nom */
	flagged: { flagCount: number };
}
export type RaceEventName = keyof RaceEvents;

// Constantes
export const MIN_TEAMS = 2;
export const MAX_TEAMS = 6;
/** Course individuelle : 8 couloirs lisibles au tableau */
export const MAX_SOLO_RIDERS = 8;
/** Départ refusé en dessous */
export const MIN_RIDERS = 2;
/** Durée du trébuchement après une mauvaise réponse */
export const STUMBLE_SECONDS = 3;

/** Bonnes réponses pour franchir la ligne (écuries : par cavalier, en moyenne) */
export const STRIDES_BY_LENGTH: Record<RaceFormat, Record<RaceLength, number>> = {
	teams: { short: 3, normal: 5, long: 8 },
	solo: { short: 5, normal: 10, long: 15 }
};

/** Questions tirées au lancement : des tours de la série (autres nombres à chaque tour) jusqu'à ce seuil ; au-delà, la liste reprend au début */
export const MIN_RACE_QUESTIONS = 120;
/** Borne de la base (`grand_prix_races.question_count`) */
export const MAX_RACE_QUESTIONS = 500;

/** Code affiché au tableau : 4 signes sans ambiguïté (ni I, O, 0, 1) */
export const JOIN_CODE_ALPHABET = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
export const JOIN_CODE_LENGTH = 4;
export const JOIN_CODE_PATTERN = /^[A-HJ-NP-Z2-9]{4}$/;

/** Écuries, dans l'ordre des index 0 à 5 (lettre, nom ; casaques : écrans) */
export const TEAMS = [
	{ letter: 'A', name: 'Sandomir' },
	{ letter: 'B', name: 'Sinusborg' },
	{ letter: 'C', name: 'Turingrad' },
	{ letter: 'D', name: 'Lobatchevsk' },
	{ letter: 'E', name: 'Cracovenn' },
	{ letter: 'F', name: 'Empoche-les-Bains' }
] as const;

/** Noms de course, tirés au hasard : jamais un prénom au tableau (ADR 0051, point 6) */
export const RACE_NAMES = [
	'Comète Pifométrique',
	'Gidouille Volante',
	'Éclair de Sandomir',
	'Trotteur Polonais',
	'Phynance Folle',
	'Galop d’Achras',
	'Tempête de Zéros',
	'Sabot d’Or',
	'Crinière Logique',
	'Fer à Quatre',
	'Pégase Décimal',
	'Flèche de Pologne',
	'Tonnerre de Gidouille',
	'Pompon Royal',
	'Cosinus Fougueux',
	'Carré Magique',
	'Petit Palotin',
	'Bourrasque Ubu',
	'Virgule Rapide',
	'Zèbre Rationnel',
	'Trot Infini',
	'Fougue Algébrique',
	'Mustang Modulo',
	'Turbo Fraction',
	'Licorne Paire',
	'Étalon Pi',
	'Pouliche Prime',
	'Canasson Premier',
	'Vent de Bedonstan',
	'Sabot Carré',
	'Hypoténuse Ailée',
	'Racine Sauvage',
	'Bolide Binaire',
	'Mistral Vectoriel',
	'Rafale de Sinus',
	'Galop Géométrique',
	'Cavale Exponentielle',
	'Vif Argent Logarithme',
	'Sprint Pythagore',
	'Météore Médiane',
	'Comète Cubique',
	'Étoile de Turingrad',
	'Sabre de Lobatchevsk',
	'Plume de Cracovenn',
	'Fringant Facteur',
	'Fusée Fibonacci',
	'Ouragan Ordonné',
	'Galopin Graduel',
	'Jument Jacobienne',
	'Poulain Parallèle',
	'Destrier Diagonal',
	'Coursier Cosinus',
	'Tornade Tangente',
	'Bai Barycentre',
	'Alezan Asymptote',
	'Pur-Sang Premier',
	'Hongre Hexagonal',
	'Mulet Multiple',
	'Zéphyr Zéro',
	'Tourbillon Trigonométrique'
] as const;

// Functions
/** Ligne d'arrivée d'une écurie : longueur × cavaliers (individuelle : longueur) */
export function finishLineOf(format: RaceFormat, stridesPerRider: number, riders: number): number {
	return format === 'solo' ? stridesPerRider : stridesPerRider * riders;
}

/** Canal privé d'une course */
export function raceTopic(raceId: string): string {
	return `grand-prix:${raceId}`;
}

/**
 * Classement : part de piste parcourue, puis foulées, puis ordre des écuries.
 * Une écurie sans ligne (course pas partie) compte pour 0.
 */
export function rankStandings(standings: readonly RaceStanding[]): RaceStanding[] {
	const share = (s: RaceStanding) => (s.finishLine ? s.strides / s.finishLine : 0);
	return [...standings].sort(
		(a, b) => share(b) - share(a) || b.strides - a.strides || a.teamIndex - b.teamIndex
	);
}
