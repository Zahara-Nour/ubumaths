import { spawnSync } from 'node:child_process';
import { mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { lancementZsh } from '../lots/commandes.ts';

const ZSH_PRESENT = spawnSync('zsh', ['--version']).status === 0;

describe('lancementZsh', () => {
	it('retire les variables CLAUDE* de la session qui lance, et elles seules', () => {
		expect(lancementZsh('pwd', ['PATH', 'CLAUDECODE', 'CLAUDE_X', 'HOME'])).toEqual([
			'env',
			'-u',
			'CLAUDECODE',
			'-u',
			'CLAUDE_X',
			'zsh',
			'-ilc',
			'pwd'
		]);
	});

	// La CI n'a pas forcément zsh : le test des arguments ci-dessus y suffit
	describe.skipIf(!ZSH_PRESENT)('avec un vrai zsh', () => {
		let dossier: string;

		beforeEach(() => {
			dossier = mkdtempSync(join(tmpdir(), 'lots-zsh-'));
			writeFileSync(join(dossier, '.zshrc'), 'export JETON_FICTIF=recu\n');
		});

		afterEach(() => {
			rmSync(dossier, { recursive: true, force: true });
		});

		it('la commande reçoit ce que .zshrc exporte (L240)', () => {
			const [programme, ...args] = lancementZsh('echo "jeton:$JETON_FICTIF"', []);
			const r = spawnSync(programme, args, {
				encoding: 'utf8',
				env: { PATH: process.env.PATH, HOME: dossier, ZDOTDIR: dossier }
			});
			expect(r.stdout).toContain('jeton:recu');
		});
	});
});
