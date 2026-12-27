/**
 * Effets communs aux commandes qui lancent des sessions par lot
 * =============================================================
 *
 * `pnpm outils lancer` (docs/wip/outils-lots.md), `pnpm classiques lancer`
 * (docs/wip/classiques-lots.md) et `pnpm ecarts lancer` (docs/wip/ecarts-lots.md) réservent des lots par un commit sur `main`, puis
 * ouvrent un worktree et une fenêtre tmux par lot. Ce qui touche git et tmux
 * est ici ; ce qui se décide sans eux reste dans la `logique.ts` de chaque
 * commande.
 *
 * Le dépôt principal est partagé par toutes les sessions : son arbre et sa
 * branche `main` locale ne sont **jamais touchés** (une autre session peut y
 * avoir un fichier modifié, un pull ou un rebase serait refusé ou laissé à
 * moitié). Le commit de réservation est construit sur `origin/main` dans un
 * index temporaire (`read-tree`, `update-index`, `commit-tree`) puis poussé
 * vers `main`. Le `main` local le reçoit au prochain `git pull --rebase`.
 */

import { execFileSync, spawnSync } from 'node:child_process';
import { copyFileSync, existsSync, mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { fileURLToPath } from 'node:url';
import { dirname, join, resolve } from 'node:path';
import { lancementZsh } from './commandes.ts';

// Types

export type Poussee = 'poussee' | 'course';

/** La session à ouvrir pour un lot réservé */
export interface SessionDeLot {
	lot: string;
	/** Sujet du chantier : nom de la fenêtre et du worktree `ubumaths-wt-<sujet>` */
	sujet: string;
	branche: string;
	/** Session tmux qui reçoit la fenêtre */
	tmux: string;
	commande: (worktree: string) => string;
}

// Constantes

const FICHIERS_ENV = ['.env', '.env.local'];
const RACINE_DU_SCRIPT = fileURLToPath(new URL('../..', import.meta.url));
const PRETTIER = join(RACINE_DU_SCRIPT, 'node_modules/.bin/prettier');

// Classes

/** Échec attendu (git refusé, push refusé) : message pour David, sortie 1. */
export class LotsError extends Error {}

// Functions

/** `git …` dont l'échec n'est pas une exception : code et sortie. */
export function essayerGit(
	dossier: string,
	args: string[],
	options: { entree?: string; env?: NodeJS.ProcessEnv } = {}
): { ok: boolean; sortie: string; erreur: string } {
	const r = spawnSync('git', ['-C', dossier, ...args], {
		encoding: 'utf8',
		input: options.entree,
		env: options.env ?? process.env
	});
	return { ok: r.status === 0, sortie: r.stdout.trim(), erreur: r.stderr.trim() };
}

export function git(
	dossier: string,
	args: string[],
	options: Parameters<typeof essayerGit>[2] = {}
): string {
	const r = essayerGit(dossier, args, options);
	if (!r.ok) throw new LotsError(`git ${args[0]} refusé :\n${r.erreur}`);
	return r.sortie;
}

export function depotPrincipal(): string {
	const commun = execFileSync('git', ['rev-parse', '--path-format=absolute', '--git-common-dir'], {
		encoding: 'utf8'
	}).trim();
	return dirname(commun);
}

export function aujourdhui(): string {
	return new Date().toLocaleDateString('sv-SE');
}

/**
 * Récupère `main` et rend le commit lu. Toutes les sessions partagent `origin/main` : le push de
 * l'une le déplace pour les autres. Lire le tableau ET construire la réservation sur ce même commit ;
 * relire `origin/main` entre les deux ferait passer le push en effaçant la réservation d'une autre.
 */
export function recupererMain(principal: string): string {
	const r = essayerGit(principal, ['fetch', 'origin', 'main']);
	if (!r.ok) throw new LotsError(`Fetch refusé, rien n'est réservé :\n${r.erreur}`);
	return git(principal, ['rev-parse', 'origin/main']);
}

export function lireSurOrigine(principal: string, base: string, fichier: string): string {
	return git(principal, ['show', `${base}:${fichier}`]);
}

/** Un commit sur `base` (rendu par `recupererMain`) qui remplace ce seul fichier, sans toucher l'arbre ni l'index. */
export function commitSurOrigine(
	principal: string,
	base: string,
	fichier: string,
	contenu: string,
	message: string
): string {
	// Config et plugins de prettier : ceux du dépôt du script (même dépôt que `principal`).
	const formate = execFileSync(PRETTIER, ['--stdin-filepath', fichier], {
		cwd: RACINE_DU_SCRIPT,
		input: contenu,
		encoding: 'utf8'
	});
	const blob = git(principal, ['hash-object', '-w', '--stdin'], { entree: formate });
	const dossier = mkdtempSync(join(tmpdir(), 'lots-index-'));
	try {
		const env = { ...process.env, GIT_INDEX_FILE: join(dossier, 'index') };
		git(principal, ['read-tree', base], { env });
		git(principal, ['update-index', '--cacheinfo', `100644,${blob},${fichier}`], { env });
		const arbre = git(principal, ['write-tree'], { env });
		return git(principal, ['commit-tree', arbre, '-p', base, '-m', message]);
	} finally {
		rmSync(dossier, { recursive: true, force: true });
	}
}

/** Pousse le commit vers `main` : `course` quand une autre session a poussé entre-temps. */
export function pousserSurMain(principal: string, commit: string): Poussee {
	const push = essayerGit(principal, ['push', 'origin', `${commit}:refs/heads/main`]);
	if (push.ok) return 'poussee';
	if (/rejected|fetch first|non-fast-forward/i.test(push.erreur)) return 'course';
	throw new LotsError(`Push refusé, rien n'est réservé : prévenir David.\n${push.erreur}`);
}

export function tmux(args: string[]): boolean {
	return spawnSync('tmux', args, { stdio: 'ignore' }).status === 0;
}

export function fenetreExiste(session: string, nom: string): boolean {
	const r = spawnSync('tmux', ['list-windows', '-t', session, '-F', '#{window_name}'], {
		encoding: 'utf8'
	});
	return r.status === 0 && r.stdout.split('\n').includes(nom);
}

/** Une fenêtre tmux qui lance `commande` (zsh) depuis `dossier`. */
export function ouvrirFenetre(
	session: string,
	nom: string,
	dossier: string,
	commande: string
): boolean {
	const lancement = lancementZsh(commande, Object.keys(process.env));
	return tmux(['has-session', '-t', session])
		? tmux(['new-window', '-d', '-t', `${session}:`, '-n', nom, '-c', dossier, ...lancement])
		: tmux(['new-session', '-d', '-s', session, '-n', nom, '-c', dossier, ...lancement]);
}

/**
 * Worktree sur `origin/main` et copie des fichiers d'environnement. Rend
 * l'erreur à afficher, ou `null` quand le worktree est prêt.
 */
export function preparerWorktree(
	principal: string,
	worktree: string,
	branche: string
): string | null {
	if (existsSync(worktree)) return `${worktree} existe déjà`;
	const ajout = essayerGit(principal, ['worktree', 'add', '-b', branche, worktree, 'origin/main']);
	if (!ajout.ok) return `worktree refusé :\n${ajout.erreur}`;
	for (const f of FICHIERS_ENV) {
		if (existsSync(join(principal, f))) copyFileSync(join(principal, f), join(worktree, f));
	}
	return null;
}

/** Worktree, fichiers d'environnement, fenêtre tmux ; faux si la session n'est pas lancée. */
export function ouvrirSessionDeLot(principal: string, s: SessionDeLot, essai: boolean): boolean {
	const worktree = resolve(principal, '..', `ubumaths-wt-${s.sujet}`);
	const commande = s.commande(worktree);
	if (essai) {
		console.log(`\n[${s.lot}] worktree ${worktree} (branche ${s.branche})`);
		console.log(`  tmux ${s.tmux} : ${commande}`);
		return true;
	}
	const refus = preparerWorktree(principal, worktree, s.branche);
	if (refus !== null) {
		console.log(`[${s.lot}] ${refus} : session non lancée.`);
		return false;
	}
	if (!ouvrirFenetre(s.tmux, s.sujet, principal, commande)) {
		console.log(`[${s.lot}] fenêtre tmux refusée ; worktree prêt : ${worktree}`);
		return false;
	}
	console.log(`[${s.lot}] session ${s.sujet} lancée (tmux ${s.tmux}:${s.sujet}).`);
	return true;
}
