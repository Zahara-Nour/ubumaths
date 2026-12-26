/**
 * Raccourcis de MathLive coupés dans un champ à case à unité (2026-12-01)
 * =======================================================================
 *
 * « Minutes » s'affichait « M ∈ utes » : les lettres « in » d'un nom de durée déclenchent
 * le raccourci `\in`. Dans un champ qui porte une case à unité, les raccourcis dont les
 * lettres se trouvent dans un nom de durée (en minuscules, avec majuscule, en capitales)
 * sont retirés, sauf `min`, qui s'affiche déjà « min ».
 */

import { describe, it, expect } from 'vitest';
import { withoutDurationWordShortcuts } from '../composite-duration';

// Extrait de la table de MathLive 0.111 (clés mesurées dans `mathlive.mjs`)
const SHORTCUTS = {
	in: '\\in',
	nn: '\\cap',
	ee: '\\exponentialE',
	sec: '\\sec',
	nu: '\\nu',
	min: '\\min',
	sqrt: '\\sqrt{#0}',
	pi: '\\pi',
	AA: '\\forall',
	'>=': '\\ge',
	log: '\\log'
};

describe('withoutDurationWordShortcuts', () => {
	it('retire les raccourcis qui changent un nom de durée, garde min et les autres', () => {
		expect(Object.keys(withoutDurationWordShortcuts(SHORTCUTS)).sort()).toEqual(
			['>=', 'AA', 'log', 'min', 'pi', 'sqrt'].sort()
		);
	});

	it('rend une nouvelle table, sans toucher à celle reçue', () => {
		const table = { ...SHORTCUTS };
		withoutDurationWordShortcuts(table);
		expect(table).toEqual(SHORTCUTS);
	});

	it('retire aussi un raccourci en majuscules pris dans « SEMAINES », « ANNÉES »', () => {
		const kept = withoutDurationWordShortcuts({ IN: 'x', NN: 'y', EM: 'z', ZZ: '\\Z' });
		expect(Object.keys(kept)).toEqual(['ZZ']);
	});
});
