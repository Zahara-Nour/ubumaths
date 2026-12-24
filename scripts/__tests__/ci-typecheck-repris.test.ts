/**
 * Le Type Check d'un commit de version peut-il être repris de main ?
 * ==================================================================
 *
 * `scripts/ci-typecheck-repris.sh` (quality.yml, job `version`) dit si le job
 * Type Check d'un commit de version peut être sauté : le commit de version ne
 * change que `CHANGELOG.md`, la ligne `version` de `package.json` et
 * `scripts/docs-index/a-reverifier.json`, aucun ne peut changer le verdict de
 * `pnpm check`. Le verdict est donc celui du dernier commit de main qui a une
 * CI, les commits de doc (sans CI) enjambés.
 *
 * Gardé ici :
 * - repris seulement sur un Type Check VERT de ce commit-là ; en cours, rouge,
 *   sauté, annulé, absent ou illisible : le Type Check tourne ;
 * - jamais plus loin qu'un commit de code : sur main, un run en attente peut
 *   être remplacé par le suivant, son commit n'a alors aucun verdict ;
 * - un quatrième fichier, ou une autre ligne de `package.json` : il tourne ;
 * - hors commit de version poussé sur main : il tourne.
 *
 * Dépôt jetable ; `gh` est un bouchon qui lit l'état de chaque commit dans un
 * fichier. git ne tourne jamais hors du dossier jetable.
 */

import { describe, it, expect, beforeEach, afterEach } from 'vitest';
import { spawnSync } from 'node:child_process';
import {
	appendFileSync,
	chmodSync,
	existsSync,
	mkdtempSync,
	mkdirSync,
	realpathSync,
	rmSync,
	writeFileSync
} from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join, resolve } from 'node:path';

const SCRIPT = resolve(__dirname, '../ci-typecheck-repris.sh');

let racine: string;
let depot: string;
let etats: string;
let numero = 0;

function env(extra: NodeJS.ProcessEnv = {}): NodeJS.ProcessEnv {
	return {
		...process.env,
		PATH: `${join(racine, 'bin')}:${process.env.PATH}`,
		HOME: racine,
		XDG_CONFIG_HOME: racine,
		GIT_CONFIG_NOSYSTEM: '1',
		GIT_CEILING_DIRECTORIES: dirname(racine),
		GIT_AUTHOR_NAME: 'test',
		GIT_AUTHOR_EMAIL: 'test@example.com',
		GIT_COMMITTER_NAME: 'test',
		GIT_COMMITTER_EMAIL: 'test@example.com',
		GITHUB_REPOSITORY: 'exemple/depot',
		GITHUB_EVENT_NAME: 'push',
		GITHUB_REF: 'refs/heads/main',
		ETATS_CI: etats,
		...extra
	};
}

function git(...args: string[]): string {
	const r = spawnSync('git', args, { cwd: depot, env: env(), encoding: 'utf8' });
	if (r.status !== 0) throw new Error(`git ${args.join(' ')} → ${r.status}\n${r.stderr}`);
	return r.stdout.trim();
}

function ecrire(chemin: string, contenu: string) {
	mkdirSync(dirname(join(depot, chemin)), { recursive: true });
	writeFileSync(join(depot, chemin), contenu);
}

function paquet(version: string, extra = ''): string {
	return `{\n\t"name": "exemple",\n\t"version": "${version}",${extra}\n\t"private": true\n}\n`;
}

/** Un commit qui change ces fichiers ; `ci` = l'état de son job Type Check. */
function commit(message: string, fichiers: string[], ci?: string): string {
	for (const f of fichiers) ecrire(f, `${++numero}\n`);
	git('add', '-A');
	git('commit', '-q', '-m', message);
	const sha = git('rev-parse', 'HEAD');
	if (ci) appendFileSync(etats, `${sha} ${ci}\n`);
	return sha;
}

const code = (ci?: string) => commit(`code ${numero}`, ['src/a.ts'], ci);
const doc = () => commit(`docs: note ${numero}`, ['docs/wip/note.md']);

/** Le commit de version, tel que `pnpm release` l'écrit. */
function version(numeroVersion = '0.2.0', autres: string[] = [], extraPaquet = ''): string {
	ecrire('package.json', paquet(numeroVersion, extraPaquet));
	return commit(`chore(release): ${numeroVersion}`, [
		'CHANGELOG.md',
		'scripts/docs-index/a-reverifier.json',
		...autres
	]);
}

function repris(extra: NodeJS.ProcessEnv = {}) {
	const r = spawnSync('bash', [SCRIPT], { cwd: depot, env: env(extra), encoding: 'utf8' });
	return { status: r.status, sortie: r.stdout.trim(), raison: r.stderr };
}

beforeEach(() => {
	racine = realpathSync(mkdtempSync(join(tmpdir(), 'typecheck-repris-')));
	depot = join(racine, 'depot');
	etats = join(racine, 'etats');
	writeFileSync(etats, '');
	mkdirSync(depot);
	mkdirSync(join(racine, 'bin'));
	// Bouchon de `gh api …/commits/<sha>/check-runs…` : l'état du commit dans $ETATS_CI
	// (« absent » sans ligne) ; $GH_EN_PANNE le fait échouer. Chaque appel est noté.
	writeFileSync(
		join(racine, 'bin/gh'),
		`#!/bin/bash
echo "$*" >> "\${ETATS_CI}.appels"
[ -n "\${GH_EN_PANNE:-}" ] && { echo "HTTP 403" >&2; exit 1; }
sha=$(printf '%s\\n' "$@" | grep -oE 'commits/[0-9a-f]+' | head -1 | cut -d/ -f2)
etat=$(grep "^$sha " "$ETATS_CI" | tail -1 | cut -d' ' -f2)
echo "\${etat:-absent}"
`
	);
	chmodSync(join(racine, 'bin/gh'), 0o755);
	git('init', '-q');
	git('symbolic-ref', 'HEAD', 'refs/heads/main');
	ecrire('package.json', paquet('0.1.0'));
	commit('début', ['src/a.ts'], 'success');
});

afterEach(() => {
	rmSync(racine, { recursive: true, force: true });
});

describe('ci-typecheck-repris.sh — le Type Check d’une version repris de main', () => {
	it('version posée sur un commit de code au Type Check vert : repris', () => {
		const c = code('success');
		version();
		const r = repris();
		expect(r.status, r.raison).toBe(0);
		expect(r.sortie).toBe('typecheck_repris=true');
		expect(r.raison).toContain(c.slice(0, 10));
	});

	it('commits de doc entre le code et la version : enjambés, repris', () => {
		const c = code('success');
		doc();
		doc();
		version();
		const r = repris();
		expect(r.sortie).toBe('typecheck_repris=true');
		expect(r.raison).toContain(c.slice(0, 10));
	});

	it.each(['pending', 'failure', 'cancelled', 'skipped', 'absent'])(
		'Type Check de main %s : le Type Check de la version tourne',
		(etat) => {
			code(etat === 'absent' ? undefined : etat);
			version();
			expect(repris().sortie).toBe('typecheck_repris=false');
		}
	);

	it('jamais plus loin qu’un commit de code sans verdict, même si celui d’avant est vert', () => {
		code('success');
		code();
		doc();
		version();
		expect(repris().sortie).toBe('typecheck_repris=false');
	});

	it('un .md sous src/ a une CI (article du Shtam) : ce n’est pas un commit de doc', () => {
		code('success');
		commit('feat(shtam): article', ['src/lib/server/shtam/articles/a.md']);
		version();
		expect(repris().sortie).toBe('typecheck_repris=false');
	});

	it('le commit de version touche un quatrième fichier : il tourne, sans rien lire chez GitHub', () => {
		code('success');
		version('0.2.0', ['src/b.ts']);
		const r = repris();
		expect(r.sortie).toBe('typecheck_repris=false');
		expect(r.raison).toContain('src/b.ts');
		expect(existsSync(`${etats}.appels`)).toBe(false);
	});

	it('package.json change ailleurs que sur sa ligne version : il tourne', () => {
		code('success');
		version('0.2.0', [], '\n\t"type": "module",');
		const r = repris();
		expect(r.sortie).toBe('typecheck_repris=false');
		expect(r.raison).toContain('package.json');
	});

	it('pas un commit de version : il tourne', () => {
		code('success');
		expect(repris().sortie).toBe('typecheck_repris=false');
	});

	it.each([
		{ GITHUB_EVENT_NAME: 'pull_request', GITHUB_REF: 'refs/pull/12/merge' },
		{ GITHUB_EVENT_NAME: 'workflow_dispatch', GITHUB_REF: 'refs/heads/main' },
		{ GITHUB_EVENT_NAME: 'push', GITHUB_REF: 'refs/heads/autre' }
	])('hors push de main ($GITHUB_EVENT_NAME, $GITHUB_REF) : il tourne', (evenement) => {
		code('success');
		version();
		expect(repris(evenement).sortie).toBe('typecheck_repris=false');
	});

	it('GitHub illisible : il tourne', () => {
		code('success');
		version();
		const r = repris({ GH_EN_PANNE: '1' });
		expect(r.status).toBe(0);
		expect(r.sortie).toBe('typecheck_repris=false');
	});

	it('dépôt inconnu (GITHUB_REPOSITORY vide) : il tourne', () => {
		code('success');
		version();
		expect(repris({ GITHUB_REPOSITORY: '' }).sortie).toBe('typecheck_repris=false');
	});

	it('version sans parent (historique coupé) : il tourne', () => {
		git('checkout', '-q', '--orphan', 'seul');
		version();
		expect(repris({ GITHUB_REF: 'refs/heads/main' }).sortie).toBe('typecheck_repris=false');
	});

	it('la version précédente, au Type Check sauté, ne prête pas son verdict', () => {
		code('success');
		const v1 = version('0.2.0');
		appendFileSync(etats, `${v1} skipped\n`);
		doc();
		version('0.3.0');
		expect(repris().sortie).toBe('typecheck_repris=false');
	});
});
