/**
 * Tests ciblés sur les PR : la logique de `scripts/ci-tests-lies.ts` (quality.yml, jobs de tests).
 * La partie qui interroge vitest et git n'est pas testée ici : elle se vérifie par
 * `pnpm exec tsx scripts/ci-tests-lies.ts server --sortie <fichier> -- <fichiers>`.
 */

import { describe, it, expect } from 'vitest';
import {
	SEUIL_SUITE_ENTIERE,
	choisirPortee,
	fichiersDeCode,
	nomsCherchables,
	touchentLeSocle
} from '../lib/tests-cibles';

describe('fichiersDeCode', () => {
	it('garde le code sous src/ et scripts/, écarte le reste', () => {
		expect(
			fichiersDeCode([
				'src/lib/a.ts',
				'src/lib/B.svelte',
				'src/lib/c.svelte.ts',
				'scripts/d.mjs',
				'scripts/e.js',
				'docs/wip/x.md',
				'README.md',
				'src/app.d.ts',
				'scripts/questions/lot/01.json'
			])
		).toEqual([
			'src/lib/a.ts',
			'src/lib/B.svelte',
			'src/lib/c.svelte.ts',
			'scripts/d.mjs',
			'scripts/e.js'
		]);
	});
});

describe('nomsCherchables', () => {
	it('rend le nom de fichier, sans doublon', () => {
		expect(
			nomsCherchables(['scripts/release.ts', 'src/lib/x/release.ts', 'src/lib/Carte.svelte'])
		).toEqual(['release.ts', 'Carte.svelte']);
	});

	it('nom trop commun : cherché avec son dossier', () => {
		expect(
			nomsCherchables(['src/lib/atelier/index.ts', 'src/lib/y/types.ts', 'src/lib/y/utils.ts'])
		).toEqual(['atelier/index.ts', 'y/types.ts', 'y/utils.ts']);
	});

	it('fichier de route : cherché par son nom seul (des tests le lisent par chemin relatif)', () => {
		expect(
			nomsCherchables([
				'src/routes/+layout.svelte',
				'src/routes/a/+page.svelte',
				'src/routes/b/+page.svelte',
				'src/routes/api/b/+server.ts'
			])
		).toEqual(['+layout.svelte', '+page.svelte', '+server.ts']);
	});

	it('écarte les fichiers de test eux-mêmes (vitest les prend déjà)', () => {
		expect(nomsCherchables(['src/lib/__tests__/a.test.ts', 'src/lib/B.svelte.test.ts'])).toEqual(
			[]
		);
	});
});

describe('touchentLeSocle', () => {
	it('rend le premier fichier changé que tous les tests chargent, sinon rien', () => {
		const socle = [
			'vitest-setup-server.ts',
			'src/lib/zod-locale.ts',
			'scripts/lib/shards-equilibres.ts'
		];
		expect(touchentLeSocle(['src/lib/a.ts', 'src/lib/zod-locale.ts'], socle)).toBe(
			'src/lib/zod-locale.ts'
		);
		expect(touchentLeSocle(['src/lib/a.ts'], socle)).toBeUndefined();
		expect(touchentLeSocle([], socle)).toBeUndefined();
	});
});

describe('choisirPortee', () => {
	const tests = (n: number, prefixe = 't') =>
		Array.from({ length: n }, (_, i) => `src/${prefixe}${i}.test.ts`);

	it('aucun test lié : liste vide', () => {
		expect(choisirPortee({ lies: [], nommes: [], duProjet: tests(10) })).toEqual({
			tout: false,
			fichiers: []
		});
	});

	it('réunit les tests liés par les imports et ceux qui nomment un fichier changé, triés, sans doublon', () => {
		expect(
			choisirPortee({
				lies: ['src/b.test.ts', 'src/a.test.ts'],
				nommes: ['src/c.test.ts', 'src/a.test.ts'],
				duProjet: ['src/a.test.ts', 'src/b.test.ts', 'src/c.test.ts', 'src/d.test.ts']
			})
		).toEqual({ tout: false, fichiers: ['src/a.test.ts', 'src/b.test.ts', 'src/c.test.ts'] });
	});

	it('un test qui nomme un fichier changé mais appartient à un autre projet est écarté', () => {
		expect(
			choisirPortee({
				lies: ['src/a.test.ts'],
				nommes: ['src/Autre.svelte.test.ts'],
				duProjet: ['src/a.test.ts']
			})
		).toEqual({ tout: false, fichiers: ['src/a.test.ts'] });
	});

	it('au seuil : encore ciblé ; au-delà : suite entière', () => {
		const juste = tests(SEUIL_SUITE_ENTIERE);
		expect(choisirPortee({ lies: juste, nommes: [], duProjet: juste }).tout).toBe(false);
		const trop = tests(SEUIL_SUITE_ENTIERE + 1);
		expect(choisirPortee({ lies: trop, nommes: [], duProjet: trop })).toEqual({
			tout: true,
			fichiers: []
		});
	});

	it('le seuil compte la réunion, pas chaque liste', () => {
		const a = tests(150, 'a');
		const b = tests(150, 'b');
		expect(choisirPortee({ lies: a, nommes: b, duProjet: [...a, ...b] }).tout).toBe(true);
	});
});
