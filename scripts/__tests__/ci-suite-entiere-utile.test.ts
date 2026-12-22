/**
 * La suite entière doit-elle tourner sur main ? (suite-entiere-main.yml)
 * =====================================================================
 *
 * `scripts/ci-suite-entiere-utile.sh` dit `utile=false` seulement quand aucun code n'a
 * changé depuis le dernier commit dont la suite entière est connue (dernier verdict du
 * workflow, ou commit de version plus récent). Dans le doute : `utile=true`.
 *
 * Dépôt jetable : git ne tourne jamais hors du dossier temporaire.
 */

import { describe, it, expect, beforeEach, afterEach } from 'vitest';
import { spawnSync } from 'node:child_process';
import { mkdirSync, mkdtempSync, realpathSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join, resolve, sep } from 'node:path';

const SCRIPT = resolve(__dirname, '../ci-suite-entiere-utile.sh');

let racine: string;
let n = 0;

function env(): NodeJS.ProcessEnv {
	return {
		...process.env,
		HOME: racine,
		XDG_CONFIG_HOME: racine,
		GIT_CONFIG_NOSYSTEM: '1',
		GIT_CEILING_DIRECTORIES: dirname(racine),
		GIT_AUTHOR_NAME: 'test',
		GIT_AUTHOR_EMAIL: 'test@example.com',
		GIT_COMMITTER_NAME: 'test',
		GIT_COMMITTER_EMAIL: 'test@example.com'
	};
}

function git(...args: string[]): string {
	const r = spawnSync('git', args, { cwd: racine, env: env(), encoding: 'utf8' });
	if (r.status !== 0) throw new Error(`git ${args.join(' ')} → ${r.status}\n${r.stderr}`);
	return r.stdout.trim();
}

/** Un commit qui change `fichier` ; rend son identifiant. */
function commit(fichier: string, message = 'feat: x'): string {
	mkdirSync(join(racine, dirname(fichier)), { recursive: true });
	writeFileSync(join(racine, fichier), `${n++}\n`);
	git('add', fichier);
	git('commit', '-q', '-m', message);
	return git('rev-parse', 'HEAD');
}

function utile(verdict = ''): string {
	const r = spawnSync('bash', [SCRIPT, verdict], { cwd: racine, env: env(), encoding: 'utf8' });
	expect(r.status).toBe(0);
	return r.stdout.trim();
}

beforeEach(() => {
	racine = realpathSync(mkdtempSync(join(tmpdir(), 'ci-suite-')));
	if (!racine || racine === sep) throw new Error('dossier jetable invalide');
	git('init', '-q', '-b', 'main');
	commit('src/app.ts', 'init');
});

afterEach(() => {
	if (racine && racine.startsWith(realpathSync(tmpdir())))
		rmSync(racine, { recursive: true, force: true });
});

describe('ci-suite-entiere-utile', () => {
	it('du code a changé depuis le dernier verdict : utile', () => {
		const verdict = git('rev-parse', 'HEAD');
		commit('src/lib/a.ts');
		expect(utile(verdict)).toBe('utile=true');
	});

	it('rien, ou seulement de la doc, depuis le dernier verdict : inutile', () => {
		const verdict = git('rev-parse', 'HEAD');
		expect(utile(verdict)).toBe('utile=false');
		commit('docs/wip/x-progress.md', 'docs: journal');
		commit('README.md', 'docs: readme');
		expect(utile(verdict)).toBe('utile=false');
	});

	it('un modèle JSON, une config, un .md servi ou des données : utile', () => {
		for (const f of [
			'scripts/questions/lot/01.json',
			'package.json',
			'.github/workflows/quality.yml',
			'src/lib/server/shtam/articles/a.md',
			'data/corrections/a.md',
			'static/a.md'
		]) {
			const verdict = git('rev-parse', 'HEAD');
			commit(f);
			expect(utile(verdict), f).toBe('utile=true');
		}
	});

	it('commit de version plus récent que le dernier verdict : il sert de référence', () => {
		const verdict = git('rev-parse', 'HEAD');
		commit('src/lib/a.ts');
		commit('package.json', 'chore(release): 0.200.0');
		commit('docs/wip/x-progress.md', 'docs: journal');
		expect(utile(verdict)).toBe('utile=false');
		commit('src/lib/b.ts');
		expect(utile(verdict)).toBe('utile=true');
	});

	it('verdict plus récent que le commit de version : le verdict sert de référence', () => {
		commit('package.json', 'chore(release): 0.200.0');
		commit('src/lib/a.ts');
		const verdict = git('rev-parse', 'HEAD');
		expect(utile(verdict)).toBe('utile=false');
	});

	it('pas de verdict : le commit de version seul sert de référence', () => {
		commit('package.json', 'chore(release): 0.200.0');
		expect(utile()).toBe('utile=false');
		commit('src/lib/a.ts');
		expect(utile()).toBe('utile=true');
	});

	it('un fichier de code déplacé vers docs/ : utile (il a disparu de src/)', () => {
		commit('src/lib/a.ts');
		const verdict = git('rev-parse', 'HEAD');
		mkdirSync(join(racine, 'docs'), { recursive: true });
		git('mv', 'src/lib/a.ts', 'docs/a.ts');
		git('commit', '-q', '-m', 'refactor: déplacé');
		expect(utile(verdict)).toBe('utile=true');
	});

	it('dans le doute (aucune référence, commit inconnu) : utile', () => {
		expect(utile()).toBe('utile=true');
		expect(utile('0123456789abcdef0123456789abcdef01234567')).toBe('utile=true');
		expect(utile('pas-un-commit')).toBe('utile=true');
	});
});
