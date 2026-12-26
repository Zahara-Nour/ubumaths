/**
 * Jeux de classe lancés du dashboard prof — ce que la fenêtre « Quelle série ? » calcule
 * ======================================================================================
 *
 * Chantier grand-prix-dashboard (phase 0 du 2026-12-18) : boutons « Grand Prix » et
 * « Czar » de la carte « Ma classe ». Sans DOM : lecture de la réponse du serveur,
 * suite à donner au clic, recherche dans les séries.
 */
import { openGameHref, type OpenClassGame } from '#lib/czar/display.ts';

// Types
export type ClassGameKind = 'grand_prix' | 'czar';

export interface LaunchSeriesChoice {
	id: string;
	title: string;
}

export interface ClassGameLaunchContext {
	openGame: OpenClassGame | null;
	series: LaunchSeriesChoice[];
}

/** Suite à donner au clic sur le bouton */
export type LauncherOutcome =
	/** Partie du même jeu ouverte : on y va */
	| { kind: 'goto'; href: string }
	/** Partie de l'autre jeu ouverte : message et lien vers elle */
	| { kind: 'other-game'; game: OpenClassGame; message: string }
	/** Rien d'ouvert : choisir une série (liste vide : aucune série) */
	| { kind: 'choose'; series: LaunchSeriesChoice[] };

// Constantes
const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

export const GAME_TITLES: Record<ClassGameKind, string> = {
	grand_prix: 'Grand Prix',
	czar: 'Bataille contre le Czar'
};

const OTHER_GAME_MESSAGES: Record<ClassGameKind, string> = {
	grand_prix: 'Cette classe a une bataille contre le Czar en cours : la finir avant le Grand Prix.',
	czar: 'Cette classe a un Grand Prix en cours : le finir avant la bataille contre le Czar.'
};

// Functions
function isRecord(value: unknown): value is Record<string, unknown> {
	return typeof value === 'object' && value !== null;
}

function isOpenGame(value: unknown): value is OpenClassGame {
	return (
		isRecord(value) &&
		(value.kind === 'grand_prix' || value.kind === 'czar') &&
		typeof value.id === 'string' &&
		UUID.test(value.id)
	);
}

function isSeriesChoice(value: unknown): value is LaunchSeriesChoice {
	return isRecord(value) && typeof value.id === 'string' && typeof value.title === 'string';
}

/** Réponse du serveur lue sans confiance ; `null` si elle n'a pas la forme attendue */
export function parseLaunchContext(body: unknown): ClassGameLaunchContext | null {
	if (!isRecord(body) || !Array.isArray(body.series)) return null;
	if (body.openGame !== null && !isOpenGame(body.openGame)) return null;
	if (!body.series.every(isSeriesChoice)) return null;
	return { openGame: body.openGame, series: body.series };
}

/** Que faire, pour ce bouton, de ce que le serveur a lu ? */
export function launcherOutcome(
	context: ClassGameLaunchContext,
	game: ClassGameKind
): LauncherOutcome {
	const open = context.openGame;
	if (open && open.kind === game) return { kind: 'goto', href: openGameHref(open) };
	if (open) return { kind: 'other-game', game: open, message: OTHER_GAME_MESSAGES[game] };
	return { kind: 'choose', series: context.series };
}

/** Minuscules, sans accents ni espaces superflus */
function fold(text: string): string {
	return text
		.normalize('NFD')
		.replace(/[\u0300-\u036f]/g, '')
		.toLowerCase()
		.replace(/\s+/g, ' ')
		.trim();
}

/** Séries dont le titre contient la recherche (casse et accents ignorés), ordre gardé */
export function filterSeries(
	series: readonly LaunchSeriesChoice[],
	query: string
): LaunchSeriesChoice[] {
	const needle = fold(query);
	if (!needle) return [...series];
	return series.filter((s) => fold(s.title).includes(needle));
}
