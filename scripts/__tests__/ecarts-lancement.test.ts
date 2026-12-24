/**
 * Lancer une preuve d'écart (scripts/ecarts/lancement.ts)
 * =======================================================
 *
 * Gardé ici : la sortie et le signal sont rendus tels quels ; au délai, la commande ET
 * sa descendance sont tuées, même un petit-enfant qui boucle et ignore SIGTERM (L249 :
 * le processus de test restait, orphelin, et gardait un cœur occupé).
 */

import { mkdtempSync, readFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { runBounded } from '../ecarts/lancement.ts';

function isAlive(pid: number): boolean {
	try {
		process.kill(pid, 0);
		return true;
	} catch {
		return false;
	}
}

describe('runBounded', { timeout: 30_000 }, () => {
	let dir = '';
	let looping: number | undefined;

	beforeEach(() => {
		dir = mkdtempSync(join(tmpdir(), 'ecarts-lancement-'));
		looping = undefined;
	});

	afterEach(() => {
		if (looping !== undefined && isAlive(looping)) process.kill(looping, 'SIGKILL');
		rmSync(dir, { recursive: true, force: true });
	});

	it('rend la sortie de la commande', async () => {
		const run = await runBounded('sh', ['-c', 'exit 3'], { cwd: dir, timeoutMs: 20_000 });
		expect(run).toEqual({ status: 3, signal: null, timedOut: false });
	});

	it('commande introuvable : sortie 127', async () => {
		const run = await runBounded('commande-qui-n-existe-pas', [], { cwd: dir, timeoutMs: 20_000 });
		expect(run).toEqual({ status: 127, signal: null, timedOut: false });
	});

	it('au délai : la commande et le petit-enfant qui boucle sont tués', async () => {
		const script = `
			process.on('SIGTERM', () => {});
			require('node:fs').writeFileSync('pid', String(process.pid));
			for (;;) {}
		`;
		// `; true` : le shell reste le parent, il ne se remplace pas par node.
		const run = await runBounded('sh', ['-c', '"$NODE" -e "$SCRIPT"; true'], {
			cwd: dir,
			timeoutMs: 4_000,
			env: { NODE: process.execPath, SCRIPT: script }
		});
		looping = Number(readFileSync(join(dir, 'pid'), 'utf8'));
		expect(looping).toBeGreaterThan(0);

		expect(run).toEqual({ status: null, signal: 'SIGKILL', timedOut: true });
		const pid = looping;
		await vi.waitFor(() => expect(isAlive(pid)).toBe(false), { timeout: 5_000 });
	});
});
