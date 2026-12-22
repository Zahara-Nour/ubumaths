/**
 * Tests ciblés sur les PR : quels fichiers de test lancer pour les fichiers qu'une PR change.
 *
 * Avant le 2026-12-22, chaque PR lançait la suite entière (3 100 fichiers de test serveur,
 * 700 client) : 60 % des minutes de runner du dépôt, alors que sur 13 PR mesurées les tests
 * liés aux fichiers changés faisaient le plus souvent moins de 1 % de la suite. Les runners
 * saturés ralentissaient jusqu'à la CI du commit de version, donc les mises en prod.
 *
 * Deux façons de relier un test à un fichier changé :
 *  - les imports (`related` de vitest) : le test importe le fichier, directement ou non ;
 *  - le nom : le test écrit le nom du fichier dans sa source sans l'importer (il le lit, ou
 *    le lance par `spawnSync`). Cherché par `git grep`.
 * Un fichier chargé par TOUS les tests (importé par un fichier de setup de vitest ou par
 * vite.config.ts) n'est relié à aucun par `related`, qui ne suit que les imports du fichier de
 * test : s'il change, suite entière (`touchentLeSocle`).
 * Ce qui échappe à tout cela (un test qui parcourt tout un dossier) est rattrapé par la suite
 * entière de main toutes les 2 heures (suite-entiere-main.yml) et par celle du commit de version.
 *
 * Ici la logique pure ; git et vitest sont interrogés par scripts/ci-tests-lies.ts.
 * Tests : scripts/__tests__/tests-cibles.test.ts.
 */

import { basename, dirname } from 'node:path';

/** Au-delà de ce nombre de fichiers de test liés, pour un projet, la suite entière tourne sur ses shards. */
export const SEUIL_SUITE_ENTIERE = 200;

/** Le code que les imports suivent (mêmes motifs que scripts/ci-nature-changement.sh). */
const CODE = /^(src|scripts)\/.+\.(ts|js|mjs|svelte)$/;

const TEST = /\.(test|spec)\.[jt]s$/;

/**
 * Noms portés par trop de fichiers pour en désigner un : cherchés avec leur dossier
 * (`atelier/index.ts`). Les fichiers de route (`+page.svelte`, `+layout.svelte`…) n'en font PAS
 * partie : des tests les lisent par un chemin relatif (`'../+page.svelte'`), on cherche donc le
 * nom seul, quitte à ramener les tests d'autres routes (trop nombreux : suite entière).
 */
const NOM_TROP_COMMUN = /^(index|types|utils|constants|config|helpers)\.[a-z.]+$/;

export interface Portee {
	/** Vrai : lancer la suite entière du projet, sur ses shards habituels. */
	tout: boolean;
	/** Sinon : les fichiers de test à lancer (chemins relatifs à la racine, triés). Vide : aucun test lié. */
	fichiers: string[];
}

/** Parmi les fichiers changés, ceux que vitest peut suivre par les imports. */
export function fichiersDeCode(fichiers: string[]): string[] {
	return fichiers.filter((f) => CODE.test(f) && !f.endsWith('.d.ts'));
}

/**
 * Les noms de fichier à chercher dans la source des tests (un test lit ou lance un fichier en le
 * nommant). À appeler avec TOUS les fichiers de code changés, supprimés compris : un test qui
 * lit un fichier disparu doit tourner.
 */
export function nomsCherchables(fichiers: string[]): string[] {
	const noms = fichiers
		.filter((f) => !TEST.test(f))
		.map((f) =>
			NOM_TROP_COMMUN.test(basename(f)) ? `${basename(dirname(f))}/${basename(f)}` : basename(f)
		);
	return [...new Set(noms)];
}

/** Un fichier changé fait-il partie du socle chargé par tous les tests (setup de vitest, vite.config.ts) ? */
export function touchentLeSocle(fichiers: string[], socle: Iterable<string>): string | undefined {
	const s = new Set(socle);
	return fichiers.find((f) => s.has(f));
}

/**
 * La portée des tests d'un projet.
 * @param lies tests reliés par les imports (déjà ceux du projet)
 * @param nommes tests qui nomment un fichier changé (tous projets confondus)
 * @param duProjet tous les fichiers de test du projet
 */
export function choisirPortee(entree: {
	lies: string[];
	nommes: string[];
	duProjet: string[];
}): Portee {
	const duProjet = new Set(entree.duProjet);
	const fichiers = [
		...new Set([...entree.lies, ...entree.nommes.filter((f) => duProjet.has(f))])
	].sort();
	if (fichiers.length > SEUIL_SUITE_ENTIERE) return { tout: true, fichiers: [] };
	return { tout: false, fichiers };
}
