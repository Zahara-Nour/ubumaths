/**
 * `pnpm release` — rendre son niveau à une fonctionnalité
 * =======================================================
 *
 * En dessous de 1.0.0, commit-and-tag-version (fork maintenu de standard-version,
 * abandonné en 2022 ; remplacé le 2026-10-10) force `preMajor` et rétrograde chaque
 * niveau d'un cran : une fonctionnalité ne vaut plus qu'un patch. Ce n'est pas
 * configurable — la ligne est écrite en dur, APRÈS la lecture de
 * `.versionrc.json` :
 *
 *   // node_modules/commit-and-tag-version/lib/lifecycles/bump.js:280
 *   if (semver.lt(currentVersion, '1.0.0')) presetOptions.preMajor = true
 *
 * Résultat vécu : la v0.14.2 est sortie avec dix `feat:` dedans, annoncée
 * comme un simple correctif. Un numéro de version faux ne fait rien rougir —
 * on ne s'en aperçoit qu'en relisant le CHANGELOG.
 *
 * Ce script décide donc le niveau lui-même et le passe en `--release-as`.
 * ⚠️ Version 12, pas 13 : la 13 (conventional-changelog 8) plante sur notre
 * configuration (« headerPartial is not a function », essai à blanc du
 * 2026-10-10). Et le champ `repository` de package.json est requis : sans lui,
 * les liens du CHANGELOG sortent en `///compare/…` (standard-version lisait le
 * remote git).
 *
 * Tout le reste (CHANGELOG, commit de release, tag) reste à commit-and-tag-version,
 * qui lit toujours `.versionrc.json`.
 *
 * Le commit de version emporte aussi la liste « À revérifier » de la page Documentation
 * (`scripts/docs-index/a-reverifier.json`, chantier accueil-doc) : le build de Vercel n'a pas
 * l'historique git qui la calcule, le Mac l'a. `--commit-all` la fait entrer dans le commit ;
 * rien d'autre n'y entre, puisque la liste n'est écrite que si rien n'était indexé avant.
 *
 *   feat / feature   → MINEUR  (au lieu de patch)
 *   rupture `!` ou BREAKING CHANGE → MINEUR  (inchangé : on reste en 0.x)
 *   tout le reste    → patch   (inchangé)
 *
 * ⚠️ Le 1.0.0 n'est pas la conséquence d'un `!` dans un message de commit,
 * c'est une décision de produit : il se pose à la main, `pnpm release:major`.
 * C'est pourquoi une rupture s'arrête ici au mineur.
 *
 * Un argument explicite (`--release-as`, `--prerelease`, `--first-release`)
 * l'emporte : `pnpm release:minor` et consorts continuent de fonctionner tels
 * quels.
 */

import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import path from 'node:path';
import { writeSnapshot } from './docs-index/a-reverifier.ts';

/** Ce que `addReverifySnapshot` fait au dépôt (remplacé dans les tests). */
export interface SnapshotSteps {
	/** Des fichiers sont-ils déjà indexés (`git add`) ? */
	hasStaged: () => boolean;
	/** Écrit la liste ; rend le chemin du fichier. */
	write: () => string;
	/** L'indexe. */
	add: (file: string) => void;
}

export type Bump = 'minor' | 'patch';

/** `type(portée)!:` — le `!` annonce une rupture dès l'en-tête. */
const HEADER = /^([a-z]+)(?:\([^)]*\))?(!)?:/;

/** Les deux orthographes admises par la spec, en pied de message. */
const BREAKING_FOOTER = /^BREAKING[ -]CHANGE:/m;

/** Options qui désignent déjà le niveau : on ne se met pas en travers. */
const EXPLICIT = ['-r', '--release-as', '-p', '--prerelease', '--first-release'];

/**
 * Le niveau de version qu'appellent ces messages de commit bruts (en-tête +
 * corps). Le type se lit en TÊTE : un correctif qui raconte dans son corps la
 * fonctionnalité qu'il répare reste un correctif.
 */
export function decideBump(commits: string[]): Bump {
	for (const commit of commits) {
		const header = commit.split('\n', 1)[0]?.trim() ?? '';
		const match = HEADER.exec(header);

		if (match?.[2]) return 'minor';
		if (BREAKING_FOOTER.test(commit)) return 'minor';
		if (match?.[1] === 'feat' || match?.[1] === 'feature') return 'minor';
	}

	return 'patch';
}

/** Le dernier tag de version atteignable, ou `null` à la toute première release. */
function lastVersionTag(): string | null {
	const res = spawnSync('git', ['describe', '--tags', '--abbrev=0', '--match', 'v[0-9]*'], {
		encoding: 'utf8'
	});
	return res.status === 0 ? res.stdout.trim() : null;
}

/** Les messages de commit depuis ce tag — le même intervalle que le CHANGELOG. */
export function readCommitsSinceLastTag(tag: string | null): string[] {
	const res = spawnSync('git', ['log', '--format=%B%x00', tag ? `${tag}..HEAD` : 'HEAD'], {
		encoding: 'utf8'
	});
	if (res.status !== 0) throw new Error(`git log a échoué : ${res.stderr?.trim()}`);

	return res.stdout
		.split('\0')
		.map((message) => message.trim())
		.filter(Boolean);
}

/**
 * Écrit et indexe la liste « À revérifier » ; rend les options à passer à commit-and-tag-version
 * (`--commit-all`), ou rien si la liste n'a pas pu être écrite : la version part quand même, la
 * page montrera la liste de la version précédente (datée) ou « indisponible ».
 */
export function addReverifySnapshot(steps: SnapshotSteps): string[] {
	if (steps.hasStaged()) {
		console.warn(
			'⚠️  Des fichiers sont déjà indexés : la liste « À revérifier » n’est pas écrite (elle les emporterait dans la version).'
		);
		return [];
	}
	try {
		steps.add(steps.write());
		return ['--commit-all'];
	} catch (cause) {
		console.warn('⚠️  Liste « À revérifier » non écrite :', cause);
		return [];
	}
}

function realSnapshotSteps(root: string): SnapshotSteps {
	const git = (args: string[]) => spawnSync('git', args, { cwd: root, encoding: 'utf8' });
	return {
		// `git diff --cached --quiet` : 0 rien d'indexé, 1 quelque chose ; autre chose : prudence
		hasStaged: () => git(['diff', '--cached', '--quiet']).status !== 0,
		write: () => writeSnapshot(root),
		add: (file) => {
			const res = git(['add', '--', file]);
			if (res.status !== 0) throw new Error(`git add a échoué : ${res.stderr?.trim()}`);
		}
	};
}

function main(): void {
	const passthrough = process.argv.slice(2);
	const forced = passthrough.some(
		(arg) => EXPLICIT.includes(arg) || EXPLICIT.some((option) => arg.startsWith(`${option}=`))
	);

	let args = passthrough;
	if (!forced) {
		const tag = lastVersionTag();
		const commits = readCommitsSinceLastTag(tag);
		const bump = decideBump(commits);

		console.log(
			`ℹ️  ${commits.length} commit(s) depuis ${tag ?? 'le début'} → version ${bump === 'minor' ? 'MINEURE' : 'de correctif'}`
		);
		args = ['--release-as', bump, ...passthrough];
	}

	const root = fileURLToPath(new URL('..', import.meta.url));
	// Un essai à blanc ne crée pas de commit : rien à écrire ni à indexer
	if (!passthrough.includes('--dry-run')) {
		args = [...args, ...addReverifySnapshot(realSnapshotSteps(root))];
	}

	const cli = fileURLToPath(
		new URL('../node_modules/commit-and-tag-version/bin/cli.js', import.meta.url)
	);
	const res = spawnSync(process.execPath, [cli, ...args], { stdio: 'inherit' });
	process.exit(res.status ?? 1);
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
	main();
}
