/**
 * Les fichiers de test à lancer sur une PR de code (quality.yml, jobs de tests, portée « cible »).
 *
 *   pnpm exec tsx scripts/ci-tests-lies.ts <server|client> --sortie <fichier> [-- <fichiers changés…>]
 *
 * Sans fichiers donnés : ceux de la PR, `git diff --name-only HEAD^1 HEAD` (commit de merge de
 * la CI, `fetch-depth: 2`). Avec : pour essayer en local.
 *
 * Écrit dans `<fichier>` soit `TOUT` (suite entière sur les shards), soit un fichier de test par
 * ligne (aucune ligne : aucun test lié). La sortie passe par un fichier parce que vite et vitest
 * écrivent leurs avertissements sur la sortie standard.
 *
 * Tout échec (diff illisible, vitest qui ne démarre pas) : code de sortie 1, et quality.yml
 * lance la suite entière. Jamais « aucun test » par accident.
 * Logique et raisons : scripts/lib/tests-cibles.ts.
 */

import { spawnSync } from 'node:child_process';
import { existsSync, writeFileSync } from 'node:fs';
import { relative, resolve } from 'node:path';
import { createVitest } from 'vitest/node';
import {
	choisirPortee,
	fichiersDeCode,
	nomsCherchables,
	SEUIL_SUITE_ENTIERE
} from './lib/tests-cibles';

const PROJETS = ['server', 'client'];

function echec(message: string): never {
	console.error(`ci-tests-lies : ${message}`);
	process.exit(1);
}

function git(args: string[]): string {
	const r = spawnSync('git', args, { encoding: 'utf8', maxBuffer: 64 * 1024 * 1024 });
	// `git grep` sans résultat sort en 1, sans erreur.
	if (r.status !== 0 && !(args[0] === 'grep' && r.status === 1 && r.stderr === ''))
		echec(`git ${args.slice(0, 3).join(' ')} → ${r.status} ${r.stderr}`);
	return r.stdout;
}

function lignes(texte: string): string[] {
	return texte.split('\n').filter((l) => l !== '');
}

async function main(): Promise<void> {
	const args = process.argv.slice(2);
	const projet = args[0];
	const iSortie = args.indexOf('--sortie');
	const sortie = iSortie >= 0 ? args[iSortie + 1] : undefined;
	const iFichiers = args.indexOf('--');
	if (!PROJETS.includes(projet) || !sortie)
		echec('usage : ci-tests-lies.ts <server|client> --sortie <fichier> [-- <fichiers…>]');

	const changes =
		iFichiers >= 0
			? args.slice(iFichiers + 1)
			: lignes(git(['diff', '--name-only', 'HEAD^1', 'HEAD']));
	// Un fichier supprimé n'a plus de test à relier : ceux qui l'importaient échouent au typecheck.
	const code = fichiersDeCode(changes).filter((f) => existsSync(f));
	console.error(
		`ci-tests-lies : ${changes.length} fichier(s) changé(s), dont ${code.length} de code présent(s).`
	);

	const vitest = await createVitest('test', {
		watch: false,
		run: true,
		project: [projet],
		related: code.map((f) => resolve(f)),
		passWithNoTests: true
	});
	let lies: string[];
	let duProjet: string[];
	try {
		const racine = vitest.config.root;
		duProjet = (await vitest.globTestSpecifications()).map((s) => relative(racine, s.moduleId));
		lies =
			code.length === 0
				? []
				: (await vitest.getRelevantTestSpecifications()).map((s) => relative(racine, s.moduleId));
	} finally {
		await vitest.close();
	}
	if (duProjet.length === 0)
		echec(`aucun fichier de test dans le projet ${projet} (configuration à revoir)`);

	const noms = nomsCherchables(code);
	const nommes =
		noms.length === 0
			? []
			: lignes(
					git([
						'grep',
						'-l',
						'-F',
						...noms.flatMap((n) => ['-e', n]),
						'--',
						'src/**/*.test.ts',
						'src/**/*.spec.ts',
						'scripts/**/*.test.ts',
						'scripts/**/*.spec.ts',
						'src/**/*.test.js',
						'src/**/*.spec.js',
						'scripts/**/*.test.js',
						'scripts/**/*.spec.js'
					])
				);

	const portee = choisirPortee({ lies, nommes, duProjet });
	if (portee.tout) {
		console.error(
			`ci-tests-lies : plus de ${SEUIL_SUITE_ENTIERE} tests ${projet} liés → suite entière.`
		);
		writeFileSync(sortie, 'TOUT\n');
	} else {
		console.error(
			`ci-tests-lies : ${portee.fichiers.length} test(s) ${projet} lié(s) sur ${duProjet.length} ` +
				`(${lies.length} par les imports, ${nommes.length} qui nomment un fichier changé, tous projets).`
		);
		writeFileSync(sortie, portee.fichiers.map((f) => `${f}\n`).join(''));
	}
}

main().then(
	() => process.exit(0),
	(e: unknown) => echec(e instanceof Error ? (e.stack ?? e.message) : String(e))
);
