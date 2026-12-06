/**
 * Les deux préréglages de la calculatrice (décisions 3, 11, 13 et 22 du
 * chantier calculatrice) : un seul moteur, deux listes d'applications et de
 * commandes. Rien ne calcule ici : le registre répond (D1).
 *
 * @module calculator/presets
 */

import type { AngleUnit } from '#lib/mathAST/cli/core/angle-unit.ts';

// Types

export type Preset = 'college' | 'lycee';

export type AppId =
	'calculs' | 'fonctions' | 'suites' | 'statistiques' | 'probabilites' | 'hasard' | 'resoudre';

/** Ce que devient une commande en mots dans un préréglage. */
export type CommandStatus = 'accepted' | 'app-missing' | 'unknown';

// Constantes

export const PRESETS: readonly Preset[] = ['college', 'lycee'];

export const PRESET_LABELS: Readonly<Record<Preset, string>> = {
	college: 'Collège',
	lycee: 'Lycée'
};

/** Les applications de chaque préréglage, dans l'ordre de l'accueil (décision 11). */
export const PRESET_APPS: Readonly<Record<Preset, readonly AppId[]>> = {
	college: ['calculs', 'fonctions', 'statistiques', 'hasard'],
	lycee: ['calculs', 'fonctions', 'suites', 'statistiques', 'probabilites', 'resoudre']
};

export const APP_LABELS: Readonly<Record<AppId, string>> = {
	calculs: 'Calculs',
	fonctions: 'Fonctions',
	suites: 'Suites',
	statistiques: 'Statistiques',
	probabilites: 'Probabilités',
	hasard: 'Hasard',
	resoudre: 'Résoudre'
};

/**
 * Les applications déjà construites (K1 : Calculs, K4 : Hasard, K8 : Fonctions,
 * K11a : Statistiques à une variable, K12a : Probabilités, K9a : Résoudre, K10a : Suites).
 */
export const READY_APPS: ReadonlySet<AppId> = new Set([
	'calculs',
	'fonctions',
	'hasard',
	'statistiques',
	'probabilites',
	'resoudre',
	'suites'
]);

/**
 * Les commandes en mots qui n'ont pas d'application à elles (décision 22,
 * révisée le 2026-12-02) : le calcul littéral au collège et au lycée ;
 * l'analyse au lycée seulement (hors programme au collège) ; la division
 * euclidienne et les facteurs premiers au collège seulement (décision 13, K6).
 */
export const PRESET_COMMANDS: Readonly<Record<Preset, readonly string[]>> = {
	college: ['factoriser', 'développer', 'simplifier', 'diviser', 'décomposer'],
	lycee: ['factoriser', 'développer', 'simplifier', 'dériver', 'limite', 'domaine', 'réciproque']
};

/**
 * Les commandes qui font ce que fait une application : acceptées seulement si
 * l'une de ces applications est là (décision 22). `intégrer` : Fonctions du
 * lycée seulement ; `ajustement` (deux variables) : Statistiques du lycée
 * seulement (décisions 11 et 16).
 */
const APP_COMMANDS: ReadonlyMap<string, readonly AppId[]> = new Map([
	['résoudre', ['resoudre']],
	['tabuler', ['fonctions', 'suites']],
	['évaluer', ['fonctions', 'suites']],
	// Seuil et somme d'une suite (K10b)
	['seuil', ['suites']],
	['somme', ['suites']],
	['intégrer', ['fonctions']],
	['stats', ['statistiques']],
	['ajustement', ['statistiques']],
	['binomiale', ['probabilites']],
	['géométrique', ['probabilites']],
	// La loi donnée par un tableau (K12b)
	['loi', ['probabilites']]
]);

/** Des commandes d'application que le collège n'a pas : l'analyse, les deux variables. */
const LYCEE_ONLY_COMMANDS: ReadonlySet<string> = new Set(['intégrer', 'ajustement']);

/**
 * `simuler` (décision 22) : le tirage reste à l'application Hasard (décision
 * 17) ; le registre ne simule qu'avec des listes nommées, que la calculatrice
 * n'a pas. Tapée dans Calculs, la commande renvoie vers Hasard.
 */
export const SIMULATE_COMMAND = 'simuler';

/** Toujours là. */
export const HELP_COMMAND = 'aide';

// Fonctions

/** Collège : degrés toujours ; lycée : radians au départ (décision 23). */
export function startingAngleUnit(preset: Preset): AngleUnit {
	return preset === 'college' ? 'deg' : 'rad';
}

/**
 * Les applications présentes ET construites, celles dont les commandes sont
 * acceptées. `apps` : celles que l'élève voit (une question n'en coche que
 * certaines, décision 22) ; absent : toutes celles du préréglage.
 */
function presentApps(preset: Preset, apps: readonly AppId[] = PRESET_APPS[preset]): AppId[] {
	return PRESET_APPS[preset].filter((app) => READY_APPS.has(app) && apps.includes(app));
}

/** L'application `app` est-elle présente et construite (`apps` : celles d'une question) ? */
export function hasApp(app: AppId, preset: Preset, apps?: readonly AppId[]): boolean {
	return presentApps(preset, apps).includes(app);
}

/**
 * Ce que devient la commande `french` (nom du catalogue de l'Atelier) dans ce
 * préréglage. `aide` est traitée à part (la calculatrice a son aide).
 */
export function commandStatus(
	french: string,
	preset: Preset,
	apps?: readonly AppId[]
): CommandStatus {
	if (PRESET_COMMANDS[preset].includes(french)) return 'accepted';
	const owners = APP_COMMANDS.get(french);
	if (owners === undefined)
		return PRESET_COMMANDS.lycee.includes(french) ? 'app-missing' : 'unknown';
	if (LYCEE_ONLY_COMMANDS.has(french) && preset !== 'lycee') return 'app-missing';
	return owners.some((app) => presentApps(preset, apps).includes(app)) ? 'accepted' : 'app-missing';
}

/** Les commandes acceptées dans ce préréglage, `aide` comprise : la complétion ne propose qu'elles. */
export function acceptedCommands(preset: Preset, apps?: readonly AppId[]): string[] {
	const fromApps = [...APP_COMMANDS.keys()].filter(
		(french) => commandStatus(french, preset, apps) === 'accepted'
	);
	return [...PRESET_COMMANDS[preset], ...fromApps, HELP_COMMAND];
}
