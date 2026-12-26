/**
 * Répartition des fichiers de test entre les shards de la CI (`scripts/lib/shards-equilibres.ts`).
 */

import { describe, it, expect } from 'vitest';
import { existsSync } from 'node:fs';
import { resolve } from 'node:path';
import { FICHIERS_LOURDS, fichiersDuShard } from '../lib/shards-equilibres.ts';

const legers = Array.from({ length: 40 }, (_, i) => `src/lib/a/__tests__/leger-${i}.test.ts`);

function tousLesShards(fichiers: string[], nombre: number, poids: Record<string, number>) {
	return Array.from({ length: nombre }, (_, i) => fichiersDuShard(fichiers, i + 1, nombre, poids));
}

describe('fichiersDuShard', () => {
	it('chaque fichier tombe dans un shard et un seul', () => {
		const poids = { 'src/x/lourd-a.test.ts': 100, 'src/x/lourd-b.test.ts': 90 };
		const fichiers = [...legers, ...Object.keys(poids)];
		const shards = tousLesShards(fichiers, 4, poids);
		expect(shards.flat().sort()).toEqual([...fichiers].sort());
	});

	it('les fichiers lourds sont séparés : un par shard tant qu’il reste des shards vides', () => {
		const poids = {
			'src/x/lourd-a.test.ts': 120,
			'src/x/lourd-b.test.ts': 90,
			'src/x/lourd-c.test.ts': 90,
			'src/x/lourd-d.test.ts': 90
		};
		const shards = tousLesShards([...legers, ...Object.keys(poids)], 4, poids);
		for (const shard of shards) {
			expect(shard.filter((f) => f in poids)).toHaveLength(1);
		}
	});

	it('le poids des lourds est équilibré : le suivant va au shard le moins chargé', () => {
		const poids = {
			'src/x/a.test.ts': 180,
			'src/x/b.test.ts': 120,
			'src/x/c.test.ts': 90,
			'src/x/d.test.ts': 90,
			'src/x/e.test.ts': 50,
			'src/x/f.test.ts': 50
		};
		const shards = tousLesShards(Object.keys(poids), 2, poids);
		const charges = shards.map((s) => s.reduce((somme, f) => somme + (poids[f] ?? 0), 0));
		// 580 s à partager. Sans équilibrage (ordre de la liste, parts égales) : 390 et 190.
		expect(charges).toEqual([270, 310]);
	});

	it('les fichiers légers sont partagés en parts égales', () => {
		const shards = tousLesShards(legers, 4, {});
		expect(shards.map((s) => s.length)).toEqual([10, 10, 10, 10]);
	});

	it('même entrée, même répartition, quel que soit l’ordre des fichiers', () => {
		const poids = { 'src/x/lourd-a.test.ts': 100 };
		const fichiers = [...legers, 'src/x/lourd-a.test.ts'];
		expect(fichiersDuShard([...fichiers].reverse(), 2, 3, poids).sort()).toEqual(
			fichiersDuShard(fichiers, 2, 3, poids).sort()
		);
	});

	it('un fichier lourd absent de la liste des fichiers est ignoré', () => {
		const shards = tousLesShards(legers, 2, { 'src/x/disparu.test.ts': 500 });
		expect(shards.flat()).toHaveLength(legers.length);
	});

	it('un seul shard : tout y est', () => {
		expect(fichiersDuShard(legers, 1, 1, {}).sort()).toEqual([...legers].sort());
	});
});

describe('FICHIERS_LOURDS', () => {
	it('chaque fichier de la liste existe encore (sinon le retirer ou le renommer)', () => {
		const racine = resolve(import.meta.dirname, '../..');
		const disparus = Object.keys(FICHIERS_LOURDS).filter((f) => !existsSync(resolve(racine, f)));
		expect(disparus).toEqual([]);
	});
});
