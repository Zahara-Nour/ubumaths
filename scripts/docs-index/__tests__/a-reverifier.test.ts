/**
 * « À revérifier » sur la page Documentation (chantier accueil-doc) : calculée sur l'historique
 * complet, sinon lue dans le fichier de la version, sinon indisponible, sans jamais casser.
 */
import { describe, expect, it, vi } from 'vitest';
import { parseSnapshot, reverifyState, type ReverifySources } from '../a-reverifier.ts';

// Constantes

const LIGNE = { doc: 'systeme/srs.md', verifie: '2026-12-08', count: 3 };
const FICHIER = JSON.stringify({ calculeLe: '2026-12-18', docs: [LIGNE] });

// Functions

function sources(overrides: Partial<ReverifySources>): ReverifySources {
	return {
		hasFullHistory: () => false,
		compute: () => [LIGNE],
		readSnapshot: () => null,
		today: () => '2026-12-20',
		...overrides
	};
}

describe('reverifyState', () => {
	it('historique complet (le Mac) : calculée sur place, datée du jour', () => {
		expect(reverifyState(sources({ hasFullHistory: () => true }))).toEqual({
			source: 'historique',
			calculeLe: '2026-12-20',
			docs: [LIGNE]
		});
	});

	it('clone superficiel (Vercel) : lue dans le fichier de la version', () => {
		const compute = vi.fn(() => []);
		expect(reverifyState(sources({ compute, readSnapshot: () => FICHIER }))).toEqual({
			source: 'version',
			calculeLe: '2026-12-18',
			docs: [LIGNE]
		});
		expect(compute).not.toHaveBeenCalled();
	});

	it('ni historique ni fichier : null (« indisponible »)', () => {
		expect(reverifyState(sources({}))).toBeNull();
	});

	it('fichier illisible ou calcul en échec : null, sans lever', () => {
		const warn = vi.spyOn(console, 'warn').mockImplementation(() => {});
		expect(reverifyState(sources({ readSnapshot: () => '{pas du json' }))).toBeNull();
		expect(
			reverifyState(
				sources({
					hasFullHistory: () => true,
					compute: () => {
						throw new Error('git absent');
					}
				})
			)
		).toBeNull();
		warn.mockRestore();
	});
});

describe('parseSnapshot', () => {
	it('la bonne forme, liste vide comprise', () => {
		expect(parseSnapshot(FICHIER)?.docs).toEqual([LIGNE]);
		expect(parseSnapshot('{"calculeLe":"2026-12-18","docs":[]}')?.docs).toEqual([]);
	});

	it('date absente ou fausse, ligne mal formée : null', () => {
		expect(parseSnapshot('{"docs":[]}')).toBeNull();
		expect(parseSnapshot('{"calculeLe":"hier","docs":[]}')).toBeNull();
		expect(
			parseSnapshot(JSON.stringify({ calculeLe: '2026-12-18', docs: [{ ...LIGNE, count: '3' }] }))
		).toBeNull();
		expect(parseSnapshot('[]')).toBeNull();
	});
});
