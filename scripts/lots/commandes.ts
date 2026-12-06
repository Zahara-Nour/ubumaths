/**
 * Commandes de lancement d'une session Claude dans une fenêtre tmux
 * =================================================================
 *
 * Communes à `pnpm ecarts lancer`, `pnpm outils lancer` et au tri du matin de
 * la tâche de nuit (`scripts/nuit/`). Rien ne s'y exécute : ce sont des
 * chaînes pour `zsh -lc`, testées par les tests de chaque commande.
 */

// Types

export interface SessionClaude {
	/** Worktree du chantier : `pnpm install` y tourne. */
	worktree: string;
	/** Dépôt principal : Claude y démarre (même mémoire que les autres sessions). */
	principal: string;
	/** Premier message de la session (`/prendre-lot <lot>`…). */
	argument: string;
	/** Nom de la session et de Remote Control. */
	nom: string;
	/** Dossiers mis en tête du `PATH` (launchd ne charge pas `.zshrc`). */
	chemins?: string[];
}

// Functions

/** Guillemets simples pour zsh, sans rien laisser interpréter. */
export function citer(texte: string): string {
	return `'${texte.replaceAll("'", `'\\''`)}'`;
}

/** Claude sur `argument`, nommé `nom`, avec Remote Control. */
export function commandeClaude(argument: string, nom: string): string {
	return ['claude', citer(argument), '-n', citer(nom), '--remote-control', citer(nom)].join(' ');
}

/** Un échec avant Claude laisse la fenêtre ouverte sur un shell, l'erreur visible. */
export function avecRepli(etapes: string, nom: string): string {
	return `${etapes}; echo ${citer(`⛔ lancement de ${nom} raté`)}; exec zsh -l`;
}

/**
 * La commande de la fenêtre tmux : installer les dépendances dans le worktree,
 * puis Claude depuis le dépôt principal, avec Remote Control.
 */
export function commandeDeSessionClaude(session: SessionClaude): string {
	const chemin =
		session.chemins === undefined || session.chemins.length === 0
			? []
			: [`export PATH=${citer(session.chemins.join(':'))}:"$PATH"`];
	const etapes = [
		...chemin,
		`cd ${citer(session.worktree)}`,
		'pnpm install --prefer-offline',
		`cd ${citer(session.principal)}`,
		`exec ${commandeClaude(session.argument, session.nom)}`
	].join(' && ');
	return avecRepli(etapes, session.nom);
}
