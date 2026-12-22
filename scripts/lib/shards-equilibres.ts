/**
 * Répartition des fichiers de test entre les shards de la CI (`vitest run --shard=i/n`).
 *
 * Vitest range les fichiers par empreinte de leur chemin puis coupe en parts égales en NOMBRE
 * de fichiers : rien ne tient compte de leur durée. Le 2026-12-22 (v0.168.0), le shard serveur
 * 4/4 a reçu `recalcul-equivalence` (123 s), trois `answer-complexity-corpus` (90 s chacun,
 * 50 s quand ils sont seuls) et `lots-ci` (55 s) : 488 s de tests contre ~300 s pour les trois
 * autres, et c'est le job le plus long qui fait la durée de la CI.
 *
 * Ici, les fichiers connus pour être lourds sont d'abord distribués un à un, du plus lourd au
 * plus léger, chacun au shard le moins chargé ; les autres gardent le découpage de vitest
 * (empreinte du chemin, parts égales).
 *
 * Branché par `vite.config.ts` (`test.sequence.sequencer`). Sans `--shard`, rien ne change.
 * Tests : scripts/__tests__/shards-equilibres.test.ts.
 */

import { createHash } from 'node:crypto';
import { relative } from 'node:path';
import type { BaseSequencer, TestSpecification } from 'vitest/node';

/**
 * Durée en secondes sur un runner de la CI, relevée dans les logs de la v0.168.0 et de #4446
 * (2026-12-22), pour les fichiers de 15 s et plus ; d'un runner à l'autre elle varie du simple
 * au double. Un ordre de grandeur suffit : la liste sert à SÉPARER les
 * gros fichiers, pas à prédire la durée d'un shard. Un fichier renommé ou supprimé fait rougir
 * le test de la liste ; un nouveau fichier lourd oublié retombe dans le découpage de vitest.
 */
export const FICHIERS_LOURDS: Record<string, number> = {
	// projet `server`
	'src/lib/atelier/__tests__/recalcul-equivalence.test.ts': 110,
	'src/lib/mathAST/variations/__tests__/periodique-non-borne.test.ts': 105,
	'src/lib/questions/review/__tests__/corpus-relecture.test.ts': 65,
	'src/lib/questions/__tests__/student-answer-safety.corpus-part1.test.ts': 60,
	'src/lib/questions/__tests__/student-answer-safety.corpus-part2.test.ts': 60,
	'src/lib/questions/__tests__/student-answer-safety.corpus-part3.test.ts': 60,
	'src/lib/questions/__tests__/student-answer-safety.corpus-part4.test.ts': 60,
	'src/lib/questions/__tests__/answer-complexity-corpus-part1.test.ts': 60,
	'src/lib/questions/__tests__/answer-complexity-corpus-part2.test.ts': 60,
	'src/lib/questions/__tests__/answer-complexity-corpus-part3.test.ts': 60,
	'src/lib/questions/__tests__/answer-complexity-corpus-part4.test.ts': 60,
	'src/lib/questions/__tests__/answer-complexity-corpus-part5.test.ts': 60,
	'src/lib/questions/__tests__/answer-complexity-corpus-part6.test.ts': 60,
	'src/lib/questions/__tests__/answer-complexity-corpus-part7.test.ts': 60,
	'src/lib/questions/__tests__/answer-complexity-corpus-part8.test.ts': 60,
	'scripts/corrections/__tests__/lots-ci.test.ts': 55,
	'scripts/__tests__/deploy-prod.test.ts': 36,
	'scripts/__tests__/surveillance-machine.test.ts': 20,
	'scripts/__tests__/pr-merger.test.ts': 20,
	'src/lib/server/google/__tests__/drive-api.test.ts': 16,
	// projet `client`
	'src/lib/components/buddy/__tests__/PalotinPresence.svelte.test.ts': 49,
	'src/lib/components/buddy/__tests__/BuddyWidget-retour.svelte.test.ts': 26
};

function empreinte(chemin: string): string {
	return createHash('sha1').update(chemin).digest('hex');
}

/**
 * Les fichiers du shard `index` (à partir de 1) sur `nombre`. `fichiers` et les clés de `poids`
 * sont des chemins relatifs à la racine du dépôt, avec des `/`.
 */
export function fichiersDuShard(
	fichiers: readonly string[],
	index: number,
	nombre: number,
	poids: Readonly<Record<string, number>> = FICHIERS_LOURDS
): string[] {
	const lourds = fichiers
		.filter((f) => f in poids)
		.sort((a, b) => poids[b] - poids[a] || (a < b ? -1 : 1));
	const charges = Array.from({ length: nombre }, () => 0);
	const choisis: string[] = [];
	for (const fichier of lourds) {
		const moinsCharge = charges.indexOf(Math.min(...charges));
		charges[moinsCharge] += poids[fichier];
		if (moinsCharge === index - 1) choisis.push(fichier);
	}

	const legers = fichiers
		.filter((f) => !(f in poids))
		.map((f) => ({ f, e: empreinte(f) }))
		.sort((a, b) => (a.e < b.e ? -1 : a.e > b.e ? 1 : a.f < b.f ? -1 : 1));
	const part = legers.length / nombre;
	const debut = Math.round((index - 1) * part);
	const fin = Math.round(index * part);
	return [...choisis, ...legers.slice(debut, fin).map(({ f }) => f)];
}

/**
 * Le séquenceur de vitest, avec ce découpage à la place du sien. La classe de base est passée
 * par l'appelant (`vite.config.ts`, sous vitest seulement) : importée ici, `vitest/node` serait
 * chargé aussi par `pnpm dev` et par le build, Vite regroupant la config en un seul fichier.
 * `--sequence.shuffle` ne mélange plus l'ordre des FICHIERS (vitest ne prend son séquenceur
 * aléatoire que si aucun n'est posé) ; les tests d'un fichier restent mélangés.
 */
export function creerSequenceur(Base: typeof BaseSequencer): typeof BaseSequencer {
	return class SequenceurEquilibre extends Base {
		override async shard(specs: TestSpecification[]): Promise<TestSpecification[]> {
			const { root, shard } = this.ctx.config;
			if (!shard) return specs;
			const chemin = (spec: TestSpecification) =>
				relative(root, spec.moduleId).replaceAll('\\', '/');
			const gardes = new Set(fichiersDuShard(specs.map(chemin), shard.index, shard.count));
			return specs.filter((spec) => gardes.has(chemin(spec)));
		}
	};
}
