/**
 * Les fichiers de test à lancer sur une PR de code (quality.yml, jobs de tests, portée « cible »).
 *
 *   pnpm exec tsx scripts/ci-tests-lies.ts <server|client> --sortie <fichier> [-- <fichiers changés…>]
 *
 * Sans fichiers donnés : ceux de la PR, `git diff --name-only HEAD^1 HEAD` (commit de merge de
 * la CI, `fetch-depth: 2`). Avec : pour essayer en local.
 *
 * Écrit dans `<fichier>` soit `TOUT` (suite entière sur les shards), soit un fichier de test par
 * ligne (aucune ligne : aucun test lié), puis toujours une dernière ligne `FIN` : sans elle,
 * scripts/ci-lancer-tests-cibles.sh tient la liste pour incomplète et finit en rouge.
 * La sortie passe par un fichier parce que vite et vitest écrivent leurs avertissements sur la
 * sortie standard.
 *
 * Tout échec (diff illisible, vitest qui ne démarre pas) : code de sortie 1, et le job de tests
 * finit en rouge sans rien lancer (à relancer). Jamais « aucun test » par accident.
 * Logique et raisons : scripts/lib/tests-cibles.ts.
 */

import { spawnSync } from 'node:child_process';
import { existsSync, readFileSync, writeFileSync } from 'node:fs';
import { join, relative, resolve } from 'node:path';
import { createVitest, type TestProject } from 'vitest/node';
import {
	choisirPortee,
	fichiersDeCode,
	nomsCherchables,
	SEUIL_SUITE_ENTIERE,
	touchentLeSocle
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

/** Les fichiers que la configuration de vite et de vitest importe par un chemin relatif. */
function importsDeLaConfig(racine: string): string[] {
	const trouves: string[] = [];
	for (const config of ['vite.config.ts', 'vitest.base.config.ts']) {
		const chemin = join(racine, config);
		if (!existsSync(chemin)) continue;
		trouves.push(chemin);
		for (const m of readFileSync(chemin, 'utf8').matchAll(/from\s+['"](\.{1,2}\/[^'"]+)['"]/g)) {
			const cible = resolve(racine, m[1]);
			const reel = [cible, `${cible}.ts`, `${cible}.js`, `${cible}.mjs`].find((c) => existsSync(c));
			if (reel) trouves.push(reel);
		}
	}
	return trouves;
}

/**
 * Le socle : les fichiers que TOUS les tests du projet chargent sans les importer eux-mêmes
 * (fichiers de setup de vitest, modules importés par vite.config.ts) et tout ce qu'ils importent.
 * `related` ne les relie à aucun test. Même parcours que `getTestDependencies` de vitest 4.
 */
async function socleDuProjet(project: TestProject): Promise<string[]> {
	const racine = project.config.root;
	const vus = new Set<string>();
	const suivre = async (fichier: string): Promise<void> => {
		if (vus.has(fichier)) return;
		vus.add(fichier);
		const env = project.vite.environments.ssr;
		const transforme =
			env.moduleGraph.getModuleById(fichier)?.transformResult ??
			(await env.transformRequest(fichier));
		if (!transforme) return;
		for (const dep of [...(transforme.deps ?? []), ...(transforme.dynamicDeps ?? [])]) {
			const chemin = dep.startsWith('/@fs/') ? dep.slice(4) : join(racine, dep);
			if (!chemin.includes('node_modules') && existsSync(chemin)) await suivre(chemin);
		}
	};
	for (const depart of [...project.config.setupFiles, ...importsDeLaConfig(racine)])
		await suivre(depart);
	return [...vus].map((f) => relative(racine, f));
}

async function main(): Promise<void> {
	const args = process.argv.slice(2);
	const projet = args[0];
	const iSortie = args.indexOf('--sortie');
	const sortie = iSortie >= 0 ? args[iSortie + 1] : undefined;
	const iFichiers = args.indexOf('--');
	if (!PROJETS.includes(projet) || !sortie)
		echec('usage : ci-tests-lies.ts <server|client> --sortie <fichier> [-- <fichiers…>]');

	// `--no-renames` : un fichier renommé compte comme un supprimé et un ajouté, pour que son
	// ancien nom soit cherché dans les tests.
	const changes =
		iFichiers >= 0
			? args.slice(iFichiers + 1)
			: lignes(git(['diff', '--name-only', '--no-renames', 'HEAD^1', 'HEAD']));
	const tousLesCodes = fichiersDeCode(changes);
	// Un fichier supprimé ne peut plus être relié par les imports (les tests qui l'importaient
	// échouent au typecheck) ; il l'est encore par son nom, plus bas.
	const code = tousLesCodes.filter((f) => existsSync(f));
	console.error(
		`ci-tests-lies : ${changes.length} fichier(s) changé(s), dont ${tousLesCodes.length} de code (${code.length} présent(s)).`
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
	let socle: string[];
	try {
		const racine = vitest.config.root;
		// En mode navigateur, vitest nomme le projet d'après son navigateur : « client (chromium) ».
		const projets = vitest.projects.filter(
			(p) => p.name === projet || p.name.startsWith(`${projet} (`)
		);
		if (projets.length === 0) echec(`projet ${projet} introuvable dans la configuration de vitest`);
		socle = [...new Set((await Promise.all(projets.map(socleDuProjet))).flat())];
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
	// Au moins un fichier de setup et vite.config.ts : moins, c'est que le parcours a échoué.
	if (socle.length < 2)
		echec(`socle du projet ${projet} introuvable (fichiers de setup, vite.config.ts)`);

	const duSocle = touchentLeSocle(tousLesCodes, socle);
	if (duSocle) {
		console.error(
			`ci-tests-lies : ${duSocle} est chargé par tous les tests ${projet} → suite entière.`
		);
		writeFileSync(sortie, 'TOUT\nFIN\n');
		return;
	}

	const noms = nomsCherchables(tousLesCodes);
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
		writeFileSync(sortie, 'TOUT\nFIN\n');
	} else {
		console.error(
			`ci-tests-lies : ${portee.fichiers.length} test(s) ${projet} lié(s) sur ${duProjet.length} ` +
				`(${lies.length} par les imports, ${nommes.length} qui nomment un fichier changé, tous projets ; socle : ${socle.length} fichier(s)).`
		);
		writeFileSync(sortie, `${portee.fichiers.map((f) => `${f}\n`).join('')}FIN\n`);
	}
}

main().then(
	() => process.exit(0),
	(e: unknown) => echec(e instanceof Error ? (e.stack ?? e.message) : String(e))
);
