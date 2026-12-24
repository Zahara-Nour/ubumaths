/**
 * Registre des écarts : lancer une preuve, bornée dans le temps
 * =============================================================
 *
 * Une preuve qui boucle est arrêtée au délai avec toute sa descendance : le délai de
 * `spawnSync` n'arrête que `pnpm`, et le processus de test survivait, orphelin (L249).
 * SIGKILL d'emblée : un processus qui boucle ne traite aucun autre signal.
 * Tests : `scripts/__tests__/ecarts-lancement.test.ts`.
 */

import { spawn, spawnSync } from 'node:child_process';
import { processTree } from '../nuit/logique.ts';

export interface BoundedRun {
	/** `null` : arrêtée par un signal (délai compris). */
	status: number | null;
	signal: NodeJS.Signals | null;
	timedOut: boolean;
}

function killTree(root: number): void {
	const ps = spawnSync('ps', ['-axo', 'pid=,ppid='], { encoding: 'utf8' }).stdout ?? '';
	for (const pid of processTree(ps, root)) {
		try {
			process.kill(pid, 'SIGKILL');
		} catch {
			// Déjà parti.
		}
	}
}

/** Lance une commande, sans garder sa sortie ; au délai, elle et sa descendance sont tuées. */
export function runBounded(
	command: string,
	args: string[],
	options: { cwd: string; timeoutMs: number; env?: NodeJS.ProcessEnv }
): Promise<BoundedRun> {
	return new Promise((done) => {
		let timedOut = false;
		const child = spawn(command, args, {
			cwd: options.cwd,
			stdio: 'ignore',
			env: { ...process.env, ...options.env }
		});
		const kill = (): void => {
			if (child.pid !== undefined) killTree(child.pid);
		};
		// Ctrl-C, ou la tâche de nuit qui arrête `pnpm ecarts` : la preuve ne reste pas derrière.
		const interrupted = (signal: NodeJS.Signals): void => {
			kill();
			process.exit(signal === 'SIGINT' ? 130 : 143);
		};
		process.once('SIGINT', interrupted);
		process.once('SIGTERM', interrupted);
		const timer = setTimeout(() => {
			timedOut = true;
			kill();
		}, options.timeoutMs);

		const finish = (status: number | null, signal: NodeJS.Signals | null): void => {
			clearTimeout(timer);
			process.off('SIGINT', interrupted);
			process.off('SIGTERM', interrupted);
			done({ status, signal, timedOut });
		};
		child.once('error', () => finish(127, null));
		child.once('exit', finish);
	});
}
