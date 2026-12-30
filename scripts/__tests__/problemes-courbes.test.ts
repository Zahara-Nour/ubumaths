/**
 * Problèmes des blocs ```courbe d'un texte (`scripts/lib/problemes-courbes.ts`)
 * ============================================================================
 *
 * La sonde des modèles doit dire tout ce que l'élève verrait sous le graphique : les messages du
 * parseur, et ceux du dessin (L284).
 */
import { describe, expect, it } from 'vitest';
import { problemesDesCourbes } from '../lib/problemes-courbes';

const bloc = (...lignes: string[]): string => ['```courbe', ...lignes, '```'].join('\n');

describe('problemesDesCourbes', () => {
	it('courbe correcte : un bloc, aucun problème', () => {
		const r = problemesDesCourbes(bloc('f(x) = x^2', 'x: -2 ; 2', 'y: -1 ; 5'));
		expect(r).toEqual({ blocs: 1, problemes: [] });
	});

	it('avertissement du dessin : termes d’une suite hors de la fenêtre (L284)', () => {
		const r = problemesDesCourbes(bloc('u(n) = 2n pour n de 0 à 5', 'x: 0 ; 6', 'y: 0 ; 5'));
		expect(r.blocs).toBe(1);
		expect(r.problemes.map((p) => p.message).join('\n')).toMatch(/hors de la fenêtre/);
	});

	it('erreur du parseur : toujours signalée', () => {
		const r = problemesDesCourbes(bloc('f(x) = ', 'x: 0 ; 5', 'y: 0 ; 5'));
		expect(r.problemes.length).toBeGreaterThan(0);
	});

	it('texte sans courbe : rien', () => {
		expect(problemesDesCourbes('Calcule $2+3$.')).toEqual({ blocs: 0, problemes: [] });
	});
});
