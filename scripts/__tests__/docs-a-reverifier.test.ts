/**
 * Docs à revérifier
 * =================
 *
 * Une doc porte `verifie: AAAA-MM-JJ` : le jour de sa dernière revérification
 * complète contre le code. Ensuite, chaque PR qui touche son code la met à jour
 * (garde `docs:check-a-jour`), mais « modifiée » ne veut pas dire « juste ».
 * `pnpm docs:a-reverifier` liste les docs dont le code a changé APRÈS ce jour,
 * de la plus touchée à la moins touchée. Elle signale, elle ne bloque rien
 * (décision du 2026-12-13, chantier page-documentation).
 *
 * Aucun test ne lit docs/ ni git : tout est en chaînes.
 */

import { execFileSync } from 'node:child_process';
import { mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { afterEach, describe, it, expect } from 'vitest';
import {
	parseVerifie,
	parseLog,
	docsToReverify,
	formatReport,
	parseArgs,
	readCommits,
	summarize,
	type VerifiedDoc
} from '../docs-a-reverifier';

const doc = (path: string, verifie: string, couvre: string[]): VerifiedDoc => ({
	doc: path,
	verifie,
	couvre
});

describe('parseVerifie — la date de l’en-tête YAML', () => {
	it('lit la date sous couvre:', () => {
		const md = '---\ncouvre:\n  - src/lib/a/**\nverifie: 2026-12-08\n---\n# Titre\n';
		expect(parseVerifie(md)).toBe('2026-12-08');
	});

	it('sans en-tête, ou sans verifie: → null', () => {
		expect(parseVerifie('# Titre\nverifie: 2026-12-08\n')).toBeNull();
		expect(parseVerifie('---\ncouvre:\n  - a/**\n---\n')).toBeNull();
	});

	it('une date impossible ne compte pas', () => {
		expect(parseVerifie('---\nverifie: 2026-13-45\n---\n')).toBeNull();
		expect(parseVerifie('---\nverifie: demain\n---\n')).toBeNull();
	});

	it('verifie: dans le texte, hors de l’en-tête, ne compte pas', () => {
		expect(parseVerifie('---\ncouvre: [a]\n---\nverifie: 2026-12-08\n')).toBeNull();
	});
});

describe('parseLog — sortie de git log --name-only', () => {
	it('un commit = sa date et ses fichiers', () => {
		const out = '\0' + '2026-12-10\n\nsrc/a.ts\nsrc/b.ts\n' + '\0' + '2026-12-09\n\nsrc/c.ts\n';
		expect(parseLog(out)).toEqual([
			{ date: '2026-12-10', files: ['src/a.ts', 'src/b.ts'] },
			{ date: '2026-12-09', files: ['src/c.ts'] }
		]);
	});

	it('sortie vide → aucun commit', () => {
		expect(parseLog('')).toEqual([]);
	});
});

describe('docsToReverify — le code changé après la date verifie:', () => {
	const docs = [
		doc('docs/systeme/a.md', '2026-12-08', ['src/lib/a/**']),
		doc('docs/systeme/b.md', '2026-12-08', ['src/lib/b/**'])
	];

	it('nominal : la plus touchée d’abord, fichiers sans doublon', () => {
		const commits = [
			{ date: '2026-12-10', files: ['src/lib/a/x.ts', 'src/lib/b/y.ts', 'src/lib/b/z.ts'] },
			{ date: '2026-12-09', files: ['src/lib/b/y.ts'] }
		];
		expect(docsToReverify(docs, commits)).toEqual([
			{
				doc: 'docs/systeme/b.md',
				verifie: '2026-12-08',
				files: ['src/lib/b/y.ts', 'src/lib/b/z.ts']
			},
			{ doc: 'docs/systeme/a.md', verifie: '2026-12-08', files: ['src/lib/a/x.ts'] }
		]);
	});

	it('un commit du jour même de verifie: ne compte pas (la revérification l’a vu)', () => {
		const commits = [{ date: '2026-12-08', files: ['src/lib/a/x.ts'] }];
		expect(docsToReverify(docs, commits)).toEqual([]);
	});

	it('un commit d’avant verifie: ne compte pas', () => {
		const commits = [{ date: '2026-12-01', files: ['src/lib/a/x.ts'] }];
		expect(docsToReverify(docs, commits)).toEqual([]);
	});

	it('chaque doc a sa propre date', () => {
		const late = [doc('docs/systeme/a.md', '2026-12-11', ['src/lib/a/**'])];
		const commits = [{ date: '2026-12-10', files: ['src/lib/a/x.ts'] }];
		expect(docsToReverify(late, commits)).toEqual([]);
	});

	it('un fichier supprimé depuis compte comme modifié (git log le nomme)', () => {
		const commits = [{ date: '2026-12-10', files: ['src/lib/a/supprime.ts'] }];
		expect(docsToReverify(docs, commits)[0].files).toEqual(['src/lib/a/supprime.ts']);
	});

	it('code hors de couvre: → doc non listée', () => {
		const commits = [{ date: '2026-12-10', files: ['src/lib/c/x.ts', 'docs/systeme/a.md'] }];
		expect(docsToReverify(docs, commits)).toEqual([]);
	});

	it('à égalité, ordre alphabétique des docs', () => {
		const commits = [{ date: '2026-12-10', files: ['src/lib/b/y.ts', 'src/lib/a/x.ts'] }];
		expect(docsToReverify(docs, commits).map((d) => d.doc)).toEqual([
			'docs/systeme/a.md',
			'docs/systeme/b.md'
		]);
	});
});

describe('formatReport — ce que la commande et le bilan de nuit affichent', () => {
	const list = [
		{ doc: 'docs/systeme/b.md', verifie: '2026-12-08', count: 2 },
		{ doc: 'docs/systeme/a.md', verifie: '2026-12-09', count: 1 }
	];

	it('une ligne par doc : chemin court, date, nombre de fichiers', () => {
		expect(formatReport(list)).toEqual([
			'systeme/b.md — revérifiée le 2026-12-08, 2 fichiers modifiés depuis',
			'systeme/a.md — revérifiée le 2026-12-09, 1 fichier modifié depuis'
		]);
	});

	it('total plus grand que la liste : le reste compté', () => {
		expect(formatReport(list.slice(0, 1), 2)).toEqual([
			'systeme/b.md — revérifiée le 2026-12-08, 2 fichiers modifiés depuis',
			'… et 1 autre'
		]);
	});

	it('liste vide → aucune ligne', () => {
		expect(formatReport([])).toEqual([]);
	});

	it('summarize garde le nombre de fichiers, pas leur liste', () => {
		expect(summarize({ doc: 'd.md', verifie: '2026-12-08', files: ['x', 'y'] })).toEqual({
			doc: 'd.md',
			verifie: '2026-12-08',
			count: 2
		});
	});
});

describe('parseArgs — options de la commande', () => {
	it('sans option : tout, en texte', () => {
		expect(parseArgs([])).toEqual({ max: Infinity, json: false });
	});

	it('--max N et --json', () => {
		expect(parseArgs(['--max', '10', '--json'])).toEqual({ max: 10, json: true });
	});

	it('option inconnue ou --max invalide → null (usage)', () => {
		expect(parseArgs(['--tout'])).toBeNull();
		expect(parseArgs(['--max'])).toBeNull();
		expect(parseArgs(['--max', '0'])).toBeNull();
		expect(parseArgs(['--max', 'dix'])).toBeNull();
	});
});

describe('readCommits — une PR compte à la date de son MERGE (petit dépôt git jetable)', () => {
	let repo = '';
	afterEach(() => {
		if (repo !== '') rmSync(repo, { recursive: true, force: true });
		repo = '';
	});

	const run = (date: string, ...args: string[]): void => {
		const at = `${date}T12:00:00`;
		execFileSync('git', args, {
			cwd: repo,
			env: {
				...process.env,
				GIT_AUTHOR_DATE: at,
				GIT_COMMITTER_DATE: at,
				GIT_AUTHOR_NAME: 'Essai',
				GIT_AUTHOR_EMAIL: 'essai@example.test',
				GIT_COMMITTER_NAME: 'Essai',
				GIT_COMMITTER_EMAIL: 'essai@example.test'
			},
			stdio: 'ignore'
		});
	};
	const write = (file: string): void => writeFileSync(join(repo, file), file);

	it('commit de branche du 12-09, mergé le 12-11 : daté du 12-11, conflits et renommages compris', () => {
		repo = mkdtempSync(join(tmpdir(), 'a-reverifier-'));
		run('2026-12-01', 'init', '-q', '-b', 'main');
		write('vieux.ts');
		run('2026-12-01', 'add', '.');
		run('2026-12-01', 'commit', '-q', '-m', 'depart');
		run('2026-12-09', 'checkout', '-q', '-b', 'pr');
		write('branche.ts');
		run('2026-12-09', 'add', '.');
		run('2026-12-09', 'mv', 'vieux.ts', 'neuf.ts');
		run('2026-12-09', 'commit', '-q', '-m', 'branche');
		run('2026-12-10', 'checkout', '-q', 'main');
		write('direct.ts');
		run('2026-12-10', 'add', '.');
		run('2026-12-10', 'commit', '-q', '-m', 'direct');
		run('2026-12-11', 'merge', '-q', '--no-ff', '-m', 'merge', 'pr');

		const commits = readCommits(repo, '2026-12-01');
		expect(commits.map((c) => c.date)).toEqual(['2026-12-11', '2026-12-10', '2026-12-01']);
		expect([...commits[0].files].sort()).toEqual(['branche.ts', 'neuf.ts', 'vieux.ts']);
		expect(commits[1].files).toEqual(['direct.ts']);

		// Doc revérifiée le 12-10 : la PR mergée le 12-11 la signale
		const docs = [doc('docs/systeme/a.md', '2026-12-10', ['branche.ts'])];
		expect(docsToReverify(docs, commits).map((d) => d.files)).toEqual([['branche.ts']]);
	});
});
