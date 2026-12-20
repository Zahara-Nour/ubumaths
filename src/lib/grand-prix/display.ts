/**
 * Grand Prix de Phynances — ce que montrent les écrans (PR 3)
 * ===========================================================
 *
 * Fonctions pures partagées par le tableau projeté (prof) et la page du
 * cavalier : casaques, noms des couloirs, classement, commentaires, ordre des
 * questions difficiles. Phase 0 validée par David le 2026-12-10
 * (docs/wip/course-chevaux-progress.md § Phase 0 de la PR 3).
 */

import type { SeriesItem } from '#lib/validation/series.ts';
import {
	MAX_SOLO_RIDERS,
	TEAMS,
	rankStandings,
	type RaceFormat,
	type RaceStanding,
	type RaceStatus
} from './rules.ts';

// Types
/** Casaque d'un couloir : couleur, motif, robe du cheval */
export interface Silk {
	color: string;
	/** Couleur du motif (bandes, pois…) */
	accent: string;
	pattern: 'plain' | 'hoops' | 'stripes' | 'dots' | 'checks' | 'sash';
	/** Couleur de la lettre posée sur la casaque */
	text: string;
	coat: string;
	dark: string;
	mane: string;
}

/** Une classe du prof, pour le choix de la classe qui court */
export interface LaunchClass {
	id: string;
	name: string;
	studentCount: number;
}

/**
 * D'où part la course : une série enregistrée (« Mes séries »), ou la composition
 * du panier, non enregistrée (« Ma série », chantier `grand-prix-panier`)
 */
export type LaunchSource =
	{ kind: 'series'; id: string; title: string } | { kind: 'cart'; items: SeriesItem[] };

/** Une question de la course, vue par le prof après l'arrivée */
export interface QuestionScore {
	position: number;
	correctCount: number;
	wrongCount: number;
}

// Constantes
/** Couloirs : 6 écuries, 8 en course individuelle */
export const SILKS: readonly Silk[] = [
	{
		color: '#e4472f',
		accent: '#e4472f',
		pattern: 'plain',
		text: '#fff',
		coat: '#8a4b2a',
		dark: '#6a3519',
		mane: '#2b1a10'
	},
	{
		color: '#2f6fe4',
		accent: '#fff',
		pattern: 'hoops',
		text: '#fff',
		coat: '#b5652e',
		dark: '#8f4c1f',
		mane: '#5a2e12'
	},
	{
		color: '#f2c230',
		accent: '#1d1d1d',
		pattern: 'stripes',
		text: '#1d1d1d',
		coat: '#9aa0a6',
		dark: '#767c82',
		mane: '#3b3f44'
	},
	{
		color: '#8a4fd6',
		accent: '#fff',
		pattern: 'dots',
		text: '#fff',
		coat: '#2f2a28',
		dark: '#1b1817',
		mane: '#0e0c0b'
	},
	{
		color: '#13a39a',
		accent: '#fff',
		pattern: 'checks',
		text: '#fff',
		coat: '#c9a26b',
		dark: '#a7824f',
		mane: '#f1e6cf'
	},
	{
		color: '#e85a9b',
		accent: '#fff',
		pattern: 'sash',
		text: '#fff',
		coat: '#6b3a22',
		dark: '#4e2915',
		mane: '#1f120a'
	},
	{
		color: '#f08a24',
		accent: '#1d1d1d',
		pattern: 'hoops',
		text: '#1d1d1d',
		coat: '#d8c3a0',
		dark: '#b39d78',
		mane: '#6b5640'
	},
	{
		color: '#1d1d1d',
		accent: '#f6b81c',
		pattern: 'stripes',
		text: '#fff',
		coat: '#7a4a2c',
		dark: '#5a331b',
		mane: '#e8e0d0'
	}
];

/** Réponses en dessous desquelles une question n'est pas classée (score sans valeur) */
export const MIN_ANSWERS_TO_RANK = 2;

/** Part de piste à partir de laquelle on annonce la dernière ligne droite */
export const LAST_STRAIGHT = 0.8;

// Functions
export function silkOf(index: number): Silk {
	return SILKS[((index % SILKS.length) + SILKS.length) % SILKS.length];
}

/** Lettre d'un couloir : A, B, C… (8 en individuelle) */
export function laneLetter(index: number): string {
	return String.fromCharCode(65 + Math.max(0, Math.min(index, MAX_SOLO_RIDERS - 1)));
}

/**
 * Nom d'un couloir au tableau : l'écurie (« A · Sandomir ») ; en individuelle,
 * le nom de course de son seul cavalier.
 */
export function laneName(
	format: RaceFormat,
	index: number,
	riders: ReadonlyArray<{ teamIndex: number; raceName: string }>
): string {
	if (format === 'teams') return TEAMS[index]?.name ?? laneLetter(index);
	return riders.find((r) => r.teamIndex === index)?.raceName ?? laneLetter(index);
}

/** Part de piste parcourue, entre 0 et 1 (course pas partie : 0) */
export function progressOf(standing: RaceStanding): number {
	if (!standing.finishLine) return 0;
	return Math.min(1, standing.strides / standing.finishLine);
}

/**
 * Annonce de foulées reçue : les annonces peuvent arriver dans le désordre, on
 * garde le MAXIMUM (une écurie ne recule jamais).
 */
export function withStrides(
	teams: readonly RaceStanding[],
	teamIndex: number,
	strides: number
): RaceStanding[] {
	return teams.map((t) =>
		t.teamIndex === teamIndex ? { ...t, strides: Math.max(t.strides, strides) } : t
	);
}

/** Classement d'arrivée : le vainqueur en tête, puis la part de piste parcourue */
export function finalOrder(
	standings: readonly RaceStanding[],
	winnerTeam: number | null
): RaceStanding[] {
	const ranked = rankStandings(standings);
	if (winnerTeam === null) return ranked;
	return [
		...ranked.filter((s) => s.teamIndex === winnerTeam),
		...ranked.filter((s) => s.teamIndex !== winnerTeam)
	];
}

/** Couloir en tête (au moins une foulée), ou null */
export function leaderOf(standings: readonly RaceStanding[]): number | null {
	const [first] = rankStandings(standings);
	return first && first.strides > 0 ? first.teamIndex : null;
}

/** Écart du photo-finish : encolure, longueur, plusieurs longueurs */
export type PhotoFinishGap = 'neck' | 'length' | 'lengths';

/**
 * Écart du photo-finish entre le premier et le second.
 * Individuelle : compté en foulées (V335, David, 2026-12-20). La course s'arrête au
 * premier arrivé, le second a donc au moins une foulée de retard : 1 = encolure,
 * 2 = longueur, 3 et plus = plusieurs longueurs. Par écuries : en part de piste
 * (lignes d'arrivée de longueurs différentes selon le nombre de cavaliers).
 */
export function photoFinishGap(
	format: RaceFormat,
	first: RaceStanding,
	second: RaceStanding
): PhotoFinishGap {
	if (format === 'solo') {
		const strides = first.strides - second.strides;
		if (strides <= 1) return 'neck';
		if (strides === 2) return 'length';
		return 'lengths';
	}
	const gap = progressOf(first) - progressOf(second);
	if (gap < 0.04) return 'neck';
	if (gap < 0.1) return 'length';
	return 'lengths';
}

const GAP_TEXT: Record<PhotoFinishGap, string> = {
	neck: "d'une encolure",
	length: "d'une longueur",
	lengths: 'de plusieurs longueurs'
};

/** Écart du photo-finish en mots (« d'une encolure »…) */
export function gapText(
	format: RaceFormat,
	first: RaceStanding,
	second: RaceStanding | undefined
): string {
	if (!second) return 'seul en piste';
	return GAP_TEXT[photoFinishGap(format, first, second)];
}

/** « 1re », « 2e »… */
export function placeLabel(place: number): string {
	return place === 1 ? '1re' : `${place}e`;
}

/**
 * Questions difficiles : de la moins réussie à la plus réussie (à égalité, le
 * plus de réponses fausses, puis l'ordre de la course). Une question avec moins
 * de `MIN_ANSWERS_TO_RANK` réponses n'est pas classée.
 */
export function hardestFirst<T extends QuestionScore>(
	questions: readonly T[]
): {
	ranked: T[];
	unranked: T[];
} {
	const answered = (q: T) => q.correctCount + q.wrongCount;
	const rate = (q: T) => q.correctCount / answered(q);
	const ranked = questions
		.filter((q) => answered(q) >= MIN_ANSWERS_TO_RANK)
		.sort((a, b) => rate(a) - rate(b) || b.wrongCount - a.wrongCount || a.position - b.position);
	const unranked = questions
		.filter((q) => answered(q) < MIN_ANSWERS_TO_RANK)
		.sort((a, b) => a.position - b.position);
	return { ranked, unranked };
}

/** « 4 justes sur 11 » */
export function scoreLabel(q: QuestionScore): string {
	const total = q.correctCount + q.wrongCount;
	return `${q.correctCount} juste${q.correctCount > 1 ? 's' : ''} sur ${total}`;
}

/** Qui lit le message : l'élève (tutoiement) ou le prof (infinitif, comme le reste de son écran) */
export type RaceVoice = 'eleve' | 'prof';

const SIGNED_OUT: Record<RaceVoice, string> = {
	eleve: 'Tu as été déconnecté : reconnecte-toi, puis rouvre la course.',
	prof: 'Session expirée : se reconnecter, puis rouvrir la course.'
};
const RACE_UNAVAILABLE: Record<RaceVoice, string> = {
	eleve: 'Le Grand Prix est indisponible, réessaie dans un instant.',
	prof: 'Le Grand Prix est indisponible, réessayer dans un instant'
};

/**
 * Message d'une requête refusée par une API du Grand Prix.
 *
 * Un 401 (session perdue) disait « indisponible » : le prof réessayait en vain
 * d'arrêter la course (2026-12-11). Le corps `{ error }` du serveur prime (503 « le serveur
 * est lent », 409, 400…) ; sinon, message par défaut.
 */
export function raceFailureMessage(status: number, body: unknown, voice: RaceVoice): string {
	if (status === 401) return SIGNED_OUT[voice];
	if (body && typeof body === 'object' && 'error' in body && typeof body.error === 'string') {
		return body.error;
	}
	return RACE_UNAVAILABLE[voice];
}

/** Ordre des statuts : une relecture ne fait jamais reculer l'écran */
const STATUS_RANK: Record<RaceStatus, number> = { lobby: 0, running: 1, finished: 2 };

/**
 * État du cavalier relu (`/me`, toutes les 12 s et au retour au premier plan) :
 * `null` si la relecture est en retard (statut ou question plus anciens), sinon
 * l'état à afficher.
 *
 * Même question : l'objet déjà affiché est GARDÉ (et la page met à jour les autres
 * champs sur place, sans réaffecter l'état entier, qui recalculerait l'instance
 * affichée). Un objet neuf, même identique, remet à zéro les réponses de
 * `QuestionCard` : un tableau de signes de 7 à 10
 * cases, plus long à remplir que 12 s, se vidait sans cesse et l'élève ne
 * pouvait plus répondre (B3, chantier grand-prix, 2026-12-11).
 */
export function refreshedRider<
	T extends { status: RaceStatus; question: { position: number } | null }
>(current: T, fresh: T): T | null {
	if (STATUS_RANK[fresh.status] < STATUS_RANK[current.status]) return null;
	if (fresh.status !== 'running' || current.status !== 'running') return fresh;
	if (!fresh.question || !current.question) return fresh;
	if (fresh.question.position < current.question.position) return null;
	if (fresh.question.position > current.question.position) return fresh;
	return { ...fresh, question: current.question };
}
