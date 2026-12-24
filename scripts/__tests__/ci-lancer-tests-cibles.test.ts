/**
 * Tests d'un shard sur une PR de code ciblée (quality.yml, jobs de tests)
 * ======================================================================
 *
 * `scripts/ci-lancer-tests-cibles.sh` lance les tests liés sur le shard 1 et rien sur les
 * autres tant qu'il y en a 50 au plus, les partage entre tous les shards au-delà, lance la
 * suite entière quand la liste le demande (`TOUT`), et finit en rouge sans rien lancer quand
 * la liste est introuvable ou incomplète.
 *
 * `pnpm` est remplacé par un faux, dans un dossier jetable : il écrit la liste voulue à la
 * place de scripts/ci-tests-lies.ts et affiche la commande vitest au lieu de la lancer.
 */

import { describe, it, expect, beforeEach, afterEach } from 'vitest';
import { spawnSync } from 'node:child_process';
import { chmodSync, mkdtempSync, realpathSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve, sep } from 'node:path';

const SCRIPT = resolve(__dirname, '../ci-lancer-tests-cibles.sh');

const FAUX_PNPM = `#!/bin/bash
# exec tsx scripts/ci-tests-lies.ts <projet> --sortie <fichier>
if [ "$2" = tsx ]; then
	[ "$FAUSSE_LISTE" != ECHEC ] || exit 1
	printf '%s' "$FAUSSE_LISTE" > "$6"
	[ -z "$FAUX_CODE_TSX" ] || exit "$FAUX_CODE_TSX"
	exit 0
fi
echo "LANCE : $*"
`;

let dossier: string;

function fichiers(n: number): string[] {
	return Array.from({ length: n }, (_, i) => `src/t${i + 1}.test.ts`);
}

/** Une liste de `n` tests liés, telle que l'écrit scripts/ci-tests-lies.ts. */
function listeDe(n: number): string {
	return fichiers(n).join('\n') + '\nFIN\n';
}

function lancer(liste: string, shard: number, projet = 'server', nombre = 4, codeTsx = '') {
	const r = spawnSync('bash', [SCRIPT, projet, String(shard), String(nombre)], {
		cwd: dossier,
		env: {
			...process.env,
			PATH: `${dossier}:${process.env.PATH}`,
			FAUSSE_LISTE: liste,
			FAUX_CODE_TSX: codeTsx
		},
		encoding: 'utf8'
	});
	return { code: r.status, sortie: r.stdout + r.stderr };
}

beforeEach(() => {
	dossier = realpathSync(mkdtempSync(join(tmpdir(), 'ci-lancer-')));
	if (!dossier || dossier === sep) throw new Error('dossier jetable invalide');
	writeFileSync(join(dossier, 'pnpm'), FAUX_PNPM);
	chmodSync(join(dossier, 'pnpm'), 0o755);
});

afterEach(() => {
	if (dossier && dossier.startsWith(realpathSync(tmpdir())))
		rmSync(dossier, { recursive: true, force: true });
});

describe('ci-lancer-tests-cibles', () => {
	it('shard 1 : lance les tests liés, et eux seuls, sans --shard', () => {
		const r = lancer('src/a.test.ts\nscripts/__tests__/b.test.ts\nFIN\n', 1);
		expect(r.code).toBe(0);
		expect(r.sortie).toContain(
			'LANCE : exec vitest run --project server src/a.test.ts scripts/__tests__/b.test.ts\n'
		);
		expect(r.sortie).toContain('2 fichier(s) de test server');
	});

	it('autres shards : rien à lancer', () => {
		const r = lancer('src/a.test.ts\nFIN\n', 3);
		expect(r.code).toBe(0);
		expect(r.sortie).not.toContain('LANCE');
		expect(r.sortie).toContain('Le shard 1 lance');
	});

	it('50 tests liés : encore le shard 1 seul, sans --shard', () => {
		const un = lancer(listeDe(50), 1, 'client', 2);
		expect(un.code).toBe(0);
		expect(un.sortie).toContain(
			`LANCE : exec vitest run --project client ${fichiers(50).join(' ')}\n`
		);
		const deux = lancer(listeDe(50), 2, 'client', 2);
		expect(deux.code).toBe(0);
		expect(deux.sortie).not.toContain('LANCE');
	});

	it('51 tests liés : chaque shard lance sa part des tests liés, et eux seuls', () => {
		for (const shard of [1, 2]) {
			const r = lancer(listeDe(51), shard, 'client', 2);
			expect(r.code).toBe(0);
			expect(r.sortie).toContain(
				`LANCE : exec vitest run --project client --shard=${shard}/2 ${fichiers(51).join(' ')}\n`
			);
			expect(r.sortie).toContain('51 fichier(s) de test client');
			expect(r.sortie).toContain(`partagés entre les 2 shards`);
			expect(r.sortie).not.toContain('Le shard 1 lance');
		}
	});

	it('partage : le code de sortie de vitest est celui du job', () => {
		writeFileSync(join(dossier, 'pnpm'), FAUX_PNPM + 'exit 7\n');
		expect(lancer(listeDe(60), 3).code).toBe(7);
	});

	it('aucun test lié : vert sans rien lancer, sur tous les shards, et le dit', () => {
		for (const shard of [1, 2]) {
			const r = lancer('FIN\n', shard, 'client', 2);
			expect(r.code).toBe(0);
			expect(r.sortie).not.toContain('LANCE');
			expect(r.sortie).toContain('Aucun test client lié');
		}
	});

	it('TOUT : chaque shard lance sa part de la suite entière', () => {
		for (const shard of [1, 4]) {
			const r = lancer('TOUT\nFIN\n', shard);
			expect(r.code).toBe(0);
			expect(r.sortie).toContain(`LANCE : exec vitest run --project server --shard=${shard}/4\n`);
		}
	});

	// Un shard qui passerait seul en suite entière ne lancerait pas sa part des tests liés que
	// les autres shards se partagent : des tests liés ne tourneraient nulle part, tout vert.
	it('script des tests liés en échec : rouge sur ce shard, rien de lancé, et dit quoi faire', () => {
		for (const shard of [1, 2]) {
			const r = lancer('ECHEC', shard, 'client', 2);
			expect(r.code).toBe(1);
			expect(r.sortie).not.toContain('LANCE');
			expect(r.sortie).toContain('::error title=Tests client::');
			expect(r.sortie).toContain('relancer le job');
			expect(r.sortie).toContain('ci-complete');
			expect(r.sortie).toContain('Re-run all jobs');
		}
	});

	it('liste complète mais script sorti en erreur : rouge quand même, rien de lancé', () => {
		const r = lancer('src/a.test.ts\nFIN\n', 1, 'server', 4, '1');
		expect(r.code).toBe(1);
		expect(r.sortie).not.toContain('LANCE');
		expect(r.sortie).toContain('Calcul des tests liés en échec');
	});

	it('liste sans ligne FIN (script coupé, fichier vide) : rouge, rien de lancé', () => {
		for (const liste of ['', 'src/a.test.ts\n', 'TOUT\n']) {
			const r = lancer(liste, 1);
			expect(r.code).toBe(1);
			expect(r.sortie).not.toContain('LANCE');
			expect(r.sortie).toContain('::error title=Tests server::');
		}
	});

	it('le code de sortie de vitest est celui du job', () => {
		writeFileSync(join(dossier, 'pnpm'), FAUX_PNPM + 'exit 7\n');
		expect(lancer('src/a.test.ts\nFIN\n', 1).code).toBe(7);
		expect(lancer('TOUT\nFIN\n', 2).code).toBe(7);
	});
});
