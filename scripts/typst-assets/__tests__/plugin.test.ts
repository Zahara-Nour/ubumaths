/**
 * Fichiers de Typst servis par Chiphre (D59) : les adresses portent `TYPST_VERSION`, gardées
 * sans limite par le navigateur. Une montée de version des paquets sans changer la constante
 * servirait de nouveaux fichiers sous l'ancienne adresse : la garde l'interdit.
 */
import { readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import { versionMismatches } from '../plugin.ts';
import { TYPST_PACKAGES, TYPST_VERSION } from '../../../src/lib/typst/compiler/typst-assets.ts';

describe('versionMismatches', () => {
	it('nominal : les trois paquets en TYPST_VERSION, rien à dire', () => {
		expect(versionMismatches(() => TYPST_VERSION)).toEqual([]);
	});

	it('un paquet monté seul : nommé avec sa version', () => {
		const mismatches = versionMismatches((pkg) =>
			pkg === '@myriaddreamin/typst-ts-renderer' ? '0.7.0' : TYPST_VERSION
		);
		expect(mismatches).toHaveLength(1);
		expect(mismatches[0]).toContain('@myriaddreamin/typst-ts-renderer installé en 0.7.0');
	});
});

describe('package.json', () => {
	it('épingle les trois paquets en TYPST_VERSION', () => {
		const pkg: {
			dependencies: Record<string, string>;
			devDependencies: Record<string, string>;
		} = JSON.parse(readFileSync('package.json', 'utf8'));
		const all = { ...pkg.dependencies, ...pkg.devDependencies };
		for (const name of TYPST_PACKAGES) expect(all[name]).toBe(TYPST_VERSION);
	});
});
