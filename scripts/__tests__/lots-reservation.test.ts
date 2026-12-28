/**
 * Réservation d'un lot quand deux sessions partagent le même dépôt
 * ================================================================
 *
 * Toutes les sessions passent par le dépôt principal, donc par le même `origin/main` local : le push
 * de l'une le fait avancer sous les pieds de l'autre. Gardé ici, sur un vrai dépôt git jetable : la
 * réservation part du commit où le tableau a été LU, sinon le second push passe et efface le premier.
 */

import { spawnSync } from 'node:child_process';
import { mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { afterEach, beforeEach, expect, it } from 'vitest';
import {
	commitSurOrigine,
	git,
	lireSurOrigine,
	pousserSurMain,
	recupererMain
} from '../lots/effets.ts';

const FICHIER = 'lots.md';
let racine: string;
let principal: string;

beforeEach(() => {
	racine = mkdtempSync(join(tmpdir(), 'lots-reservation-'));
	principal = join(racine, 'principal');
	const origine = join(racine, 'origine.git');
	spawnSync('git', ['init', '-q', '--bare', '-b', 'main', origine]);
	spawnSync('git', ['init', '-q', '-b', 'main', principal]);
	git(principal, ['config', 'user.name', 'Essai']);
	git(principal, ['config', 'user.email', 'essai@example.com']);
	git(principal, ['remote', 'add', 'origin', origine]);
	writeFileSync(join(principal, FICHIER), 'libre\n');
	git(principal, ['add', FICHIER]);
	git(principal, ['commit', '-q', '-m', 'depart']);
	git(principal, ['push', '-q', 'origin', 'main']);
});

afterEach(() => {
	rmSync(racine, { recursive: true, force: true });
});

it('la seconde session est refusée, relit, et voit la réservation de la première', () => {
	const baseA = recupererMain(principal);
	const baseB = recupererMain(principal);
	expect(lireSurOrigine(principal, baseA, FICHIER)).toBe('libre');
	expect(lireSurOrigine(principal, baseB, FICHIER)).toBe('libre');

	const a = commitSurOrigine(principal, baseA, FICHIER, 'pris par A\n', 'A');
	expect(pousserSurMain(principal, a)).toBe('poussee');

	// Le push de A a déjà fait avancer `origin/main` dans le dépôt que B partage
	const b = commitSurOrigine(principal, baseB, FICHIER, 'pris par B\n', 'B');
	expect(pousserSurMain(principal, b)).toBe('course');

	const relu = recupererMain(principal);
	expect(lireSurOrigine(principal, relu, FICHIER)).toBe('pris par A');
}, 30_000);
