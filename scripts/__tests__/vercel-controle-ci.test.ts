/**
 * La garde « Vercel retient la version » de `pnpm deploy:prod`
 * ============================================================
 *
 * `scripts/vercel-controle-ci.py` relit, avant chaque mise en prod, le réglage du
 * projet Vercel : un contrôle « CI Summary », lu chez GitHub, qui bloque le
 * domaine de production. `deploy-prod.sh` n'avance `production` dès le tag que
 * s'il sort en 0 ; sinon la version serait en ligne avant la fin de ses tests.
 *
 * Gardé ici : sortie 0 seulement sur ce contrôle exact ; tout le reste (contrôle
 * absent, autre nom, autre cible, ne bloque pas le domaine, CLI absente ou en
 * échec, réponse illisible, projet non lié) sort en 1 avec la raison.
 *
 * La CLI `vercel` est un bouchon qui écrit $VERCEL_REPONSE ; rien ne sort du
 * dossier jetable.
 */

import { describe, it, expect, beforeEach, afterEach } from 'vitest';
import { spawnSync } from 'node:child_process';
import {
	chmodSync,
	existsSync,
	mkdtempSync,
	mkdirSync,
	readFileSync,
	realpathSync,
	rmSync,
	writeFileSync
} from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';

const SCRIPT = resolve(__dirname, '../vercel-controle-ci.py');

const BON = {
	name: 'CI Summary',
	source: { kind: 'git-provider', provider: 'github', externalCheckName: 'CI Summary' },
	blocks: 'deployment-alias',
	targets: ['production']
};

let racine: string;

function garde(reponse: string, extra: NodeJS.ProcessEnv = {}) {
	const r = spawnSync('python3', [SCRIPT], {
		cwd: racine,
		env: {
			...process.env,
			PATH: `${join(racine, 'bin')}:/usr/bin:/bin`,
			VERCEL_REPONSE: reponse,
			VERCEL_APPELS: join(racine, 'appels'),
			...extra
		},
		encoding: 'utf8'
	});
	return { status: r.status, sortie: `${r.stdout}${r.stderr}` };
}

function controles(...liste: object[]): string {
	return JSON.stringify({ checks: liste, availableNativeChecks: [] });
}

beforeEach(() => {
	racine = realpathSync(mkdtempSync(join(tmpdir(), 'vercel-controle-')));
	mkdirSync(join(racine, 'bin'));
	mkdirSync(join(racine, '.vercel'));
	writeFileSync(
		join(racine, '.vercel/project.json'),
		JSON.stringify({ projectId: 'prj_test', orgId: 'team_test' })
	);
	// Bouchon de la CLI : note ses arguments, écrit $VERCEL_REPONSE, sort en $VERCEL_CODE.
	writeFileSync(
		join(racine, 'bin/vercel'),
		`#!/bin/bash
echo "$*" >> "$VERCEL_APPELS"
printf '\\n%s\\n' "$VERCEL_REPONSE"
exit "\${VERCEL_CODE:-0}"
`
	);
	chmodSync(join(racine, 'bin/vercel'), 0o755);
});

afterEach(() => {
	rmSync(racine, { recursive: true, force: true });
});

describe('vercel-controle-ci.py — Vercel retient-il la version ?', () => {
	it('contrôle « CI Summary » de GitHub qui bloque le domaine de production : oui', () => {
		const r = garde(controles(BON));
		expect(r.status, r.sortie).toBe(0);
		expect(r.sortie).toContain('Vercel retient la version');
		// lecture seule, sur le projet lié
		expect(readFileSync(join(racine, 'appels'), 'utf8').trim()).toBe(
			'api /v2/projects/prj_test/checks?teamId=team_test'
		);
	});

	it('le bon contrôle parmi d’autres : oui', () => {
		const autre = { ...BON, name: 'Autre', source: { ...BON.source, externalCheckName: 'Lint' } };
		expect(garde(controles(autre, BON)).status).toBe(0);
	});

	it.each([
		['aucun contrôle', controles()],
		[
			'un contrôle d’un autre nom',
			controles({ ...BON, source: { ...BON.source, externalCheckName: 'Lint' } })
		],
		['un contrôle qui ne bloque pas le domaine', controles({ ...BON, blocks: 'none' })],
		['un contrôle sur les aperçus seulement', controles({ ...BON, targets: ['preview'] })],
		[
			'un contrôle qui ne vient pas de GitHub',
			controles({ ...BON, source: { ...BON.source, provider: 'gitlab' } })
		]
	])('%s : non, et la raison est dite', (_nom, reponse) => {
		const r = garde(reponse);
		expect(r.status, r.sortie).toBe(1);
		expect(r.sortie).toContain('aucun contrôle « CI Summary »');
	});

	it.each([
		['du texte', 'Error: Not authorized'],
		['un JSON sans la liste', '{"error":{"code":"forbidden"}}'],
		['une liste qui n’en est pas une', '{"checks":"oui"}']
	])('réponse illisible (%s) : non', (_nom, reponse) => {
		const r = garde(reponse);
		expect(r.status, r.sortie).toBe(1);
		expect(r.sortie).toContain('⛔ Garde Vercel');
	});

	it('la CLI sort en erreur, même avec une bonne réponse : non', () => {
		const r = garde(controles(BON), { VERCEL_CODE: '1' });
		expect(r.status, r.sortie).toBe(1);
		expect(r.sortie).toContain('illisible');
	});

	it('CLI vercel introuvable : non', () => {
		rmSync(join(racine, 'bin/vercel'));
		const r = garde(controles(BON));
		expect(r.status, r.sortie).toBe(1);
		expect(r.sortie).toContain('introuvable');
	});

	it('dossier non lié au projet Vercel : non, sans appeler la CLI', () => {
		rmSync(join(racine, '.vercel'), { recursive: true });
		const r = garde(controles(BON));
		expect(r.status, r.sortie).toBe(1);
		expect(r.sortie).toContain('.vercel/project.json');
		expect(existsSync(join(racine, 'appels'))).toBe(false);
	});
});
