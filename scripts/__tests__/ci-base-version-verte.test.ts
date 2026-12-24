/**
 * La base du lint d'un commit de version
 * ======================================
 *
 * `scripts/ci-base-version-verte.sh` donne au job Lint de la CI d'une version la
 * dernière version dont « CI Summary » est vert. Depuis que `pnpm deploy:prod`
 * avance `production` AVANT la CI, `origin/production` ne peut plus servir de
 * base : elle vaut le commit de version lui-même (diff vide, rien de relu), ou
 * une version rouge que Vercel retient (jamais vérifiée).
 *
 * Gardé ici :
 * - la base est la version verte la plus récente, jamais le commit en cours ;
 * - une version rouge, en cours ou sans CI est enjambée ;
 * - rien de sûr (aucune version verte, GitHub illisible, dépôt inconnu) : rien
 *   n'est écrit, et quality.yml fait relire tout l'arbre.
 *
 * Dépôt jetable ; `gh` est un bouchon qui lit l'état de chaque commit dans un
 * fichier. git ne tourne jamais hors du dossier jetable.
 */

import { describe, it, expect, beforeEach, afterEach } from 'vitest';
import { spawnSync } from 'node:child_process';
import {
	appendFileSync,
	chmodSync,
	mkdtempSync,
	mkdirSync,
	realpathSync,
	rmSync,
	writeFileSync
} from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join, resolve } from 'node:path';

const SCRIPT = resolve(__dirname, '../ci-base-version-verte.sh');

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
		ETATS_CI: etats,
		...extra
	};
}

function git(...args: string[]): string {
	const r = spawnSync('git', args, { cwd: depot, env: env(), encoding: 'utf8' });
	if (r.status !== 0) throw new Error(`git ${args.join(' ')} → ${r.status}\n${r.stderr}`);
	return r.stdout.trim();
}

/** Un commit ; `tag` en fait une version, `ci` l'état de son « CI Summary ». */
function commit(tag?: string, ci?: string): string {
	writeFileSync(join(depot, 'f.txt'), `${++numero}\n`);
	git('add', '-A');
	git('commit', '-q', '-m', tag ? `chore(release): ${tag}` : `code ${numero}`);
	const sha = git('rev-parse', 'HEAD');
	if (tag) git('tag', tag);
	if (ci) appendFileSync(etats, `${sha} ${ci}\n`);
	return sha;
}

function base(extra: NodeJS.ProcessEnv = {}) {
	const r = spawnSync('bash', [SCRIPT], { cwd: depot, env: env(extra), encoding: 'utf8' });
	return { status: r.status, sha: r.stdout.trim(), raison: r.stderr };
}

beforeEach(() => {
	racine = realpathSync(mkdtempSync(join(tmpdir(), 'base-version-')));
	depot = join(racine, 'depot');
	etats = join(racine, 'etats');
	writeFileSync(etats, '');
	mkdirSync(depot);
	mkdirSync(join(racine, 'bin'));
	// Bouchon de `gh api …/commits/<sha>/check-runs…` : l'état du commit dans $ETATS_CI
	// (« absent » sans ligne) ; $GH_EN_PANNE le fait échouer.
	writeFileSync(
		join(racine, 'bin/gh'),
		`#!/bin/bash
[ -n "\${GH_EN_PANNE:-}" ] && { echo "HTTP 403" >&2; exit 1; }
sha=$(printf '%s\\n' "$@" | grep -oE 'commits/[0-9a-f]+' | head -1 | cut -d/ -f2)
etat=$(grep "^$sha " "$ETATS_CI" | tail -1 | cut -d' ' -f2)
echo "\${etat:-absent}"
`
	);
	chmodSync(join(racine, 'bin/gh'), 0o755);
	git('init', '-q');
	git('symbolic-ref', 'HEAD', 'refs/heads/main');
});

afterEach(() => {
	rmSync(racine, { recursive: true, force: true });
});

describe('ci-base-version-verte.sh — la base du lint d’une version', () => {
	it('la version précédente, verte : c’est elle', () => {
		const v1 = commit('v0.1.0', 'success');
		commit();
		commit('v0.2.0', 'pending');
		const r = base();
		expect(r.status, r.raison).toBe(0);
		expect(r.sha).toBe(v1);
	});

	it('jamais le commit de version en cours, même si GitHub le dit vert', () => {
		const v1 = commit('v0.1.0', 'success');
		commit();
		commit('v0.2.0', 'success');
		expect(base().sha).toBe(v1);
	});

	it.each(['failure', 'cancelled', 'pending'])(
		'version précédente %s (retenue par Vercel) : enjambée, la verte d’avant est prise',
		(etat) => {
			const v1 = commit('v0.1.0', 'success');
			commit();
			commit('v0.2.0', etat);
			commit();
			commit('v0.3.0', 'pending');
			const r = base();
			expect(r.sha).toBe(v1);
			expect(r.raison).toContain('v0.2.0 enjambée');
		}
	);

	it('version précédente sans aucune CI : enjambée', () => {
		const v1 = commit('v0.1.0', 'success');
		commit('v0.2.0');
		commit('v0.3.0', 'pending');
		expect(base().sha).toBe(v1);
	});

	it('la plus récente des vertes, par numéro de version (v0.10 après v0.9)', () => {
		commit('v0.9.0', 'success');
		const v10 = commit('v0.10.0', 'success');
		commit('v0.11.0', 'pending');
		expect(base().sha).toBe(v10);
	});

	it('aucune version verte : rien n’est écrit', () => {
		commit('v0.1.0', 'failure');
		commit('v0.2.0', 'pending');
		const r = base();
		expect(r.status).toBe(0);
		expect(r.sha).toBe('');
		expect(r.raison).toContain('aucune version à la CI verte');
	});

	it('GitHub illisible : rien n’est écrit', () => {
		commit('v0.1.0', 'success');
		commit('v0.2.0', 'pending');
		const r = base({ GH_EN_PANNE: '1' });
		expect(r.status).toBe(0);
		expect(r.sha).toBe('');
	});

	it('dépôt inconnu (GITHUB_REPOSITORY vide) : rien n’est écrit', () => {
		commit('v0.1.0', 'success');
		commit('v0.2.0', 'pending');
		expect(base({ GITHUB_REPOSITORY: '' }).sha).toBe('');
	});
});
