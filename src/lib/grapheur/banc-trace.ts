/**
 * Banc des courbes difficiles (chantier calculatrice, K5, décision 26).
 *
 * Chaque cas est tracé par notre grapheur (page `/dev/banc-trace`) et par le
 * simulateur NumWorks (`scripts/banc-trace-numworks.ts`, captures dans
 * `static/dev/banc-trace/`), sur la même fenêtre. Un défaut vu à côté de la
 * capture devient un écart du registre (`pnpm ecarts ajouter`), pas un
 * correctif sans cas réel.
 */

import type { Viewport } from '#lib/geometry-core/viewport/types.ts';

// =============================================================================
// Types
// =============================================================================

export interface BenchCase {
	/** Nom de la capture NumWorks : `static/dev/banc-trace/<id>.png`. */
	readonly id: string;
	readonly label: string;
	/** Ce que le cas met à l'épreuve. */
	readonly why: string;
	/** L'expression pour notre grapheur. */
	readonly latex: string;
	readonly viewport: Viewport;
	/**
	 * Les touches qui écrivent l'expression dans l'application Grapheur de
	 * NumWorks, une fois l'application ouverte (noms de `events_names.inc`),
	 * validation comprise.
	 */
	readonly numworksKeys: readonly string[];
}

// =============================================================================
// Constantes
// =============================================================================

export const BENCH_CASES: readonly BenchCase[] = [
	{
		id: 'sin-inverse',
		label: 'sin(1/x)',
		why: 'Oscillations sans fin près de 0 : le tracé doit remplir la bande, sans trous ni traits parasites.',
		latex: String.raw`\sin\left(\frac{1}{x}\right)`,
		viewport: { xMin: -1, xMax: 1, yMin: -1.5, yMax: 1.5 },
		numworksKeys: ['Sine', 'One', 'Division', 'XNT', 'Right', 'Right', 'EXE']
	},
	{
		id: 'ln-pres-de-0',
		label: 'ln x près de 0',
		why: 'La courbe plonge vers −∞ au bord de son ensemble de définition : elle doit descendre jusqu’au bas du cadre.',
		latex: String.raw`\ln(x)`,
		viewport: { xMin: -0.5, xMax: 3, yMin: -6, yMax: 2 },
		numworksKeys: ['Ln', 'XNT', 'EXE']
	},
	{
		id: 'racine-au-bord',
		label: '√x au bord',
		why: 'La courbe part de l’origine à la verticale : elle doit toucher (0 ; 0), sans s’arrêter avant.',
		latex: String.raw`\sqrt{x}`,
		viewport: { xMin: -1, xMax: 4, yMin: -1, yMax: 3 },
		numworksKeys: ['Sqrt', 'XNT', 'EXE']
	},
	{
		id: 'x-sin-x',
		label: 'x sin x sur [−100 ; 100]',
		why: 'Grande fenêtre, oscillations serrées et de plus en plus amples : les sommets doivent toucher les droites y = ±x.',
		latex: String.raw`x\sin(x)`,
		viewport: { xMin: -100, xMax: 100, yMin: -100, yMax: 100 },
		numworksKeys: ['XNT', 'Sine', 'XNT', 'EXE']
	},
	{
		id: 'tangente',
		label: 'tan x',
		why: 'Pôles répétés : aucune barre verticale entre deux branches, branches prolongées jusqu’au bord du cadre.',
		latex: String.raw`\tan(x)`,
		viewport: { xMin: -10, xMax: 10, yMin: -10, yMax: 10 },
		numworksKeys: ['Tangent', 'XNT', 'EXE']
	},
	{
		id: 'morceaux',
		label: 'Fonction par morceaux',
		why: 'Saut en 0 : pas de trait vertical, un rond plein et un rond creux aux bons bouts.',
		latex: String.raw`\begin{cases} x+1 & \text{si } x<0 \\ x^2 & \text{si } x\ge 0 \end{cases}`,
		viewport: { xMin: -3, xMax: 3, yMin: -2, yMax: 4 },
		// Modèle « Fonction par morceaux » (−x si x < 0, x si x ≥ 0), dont on
		// réécrit les deux expressions.
		numworksKeys: [
			'EXE',
			'Right',
			'EXE',
			'Down',
			'Down',
			'Down',
			'Down',
			'EXE',
			'Left',
			'Left',
			'Left',
			'Left',
			'Left',
			'Up',
			'Backspace',
			'Backspace',
			'XNT',
			'Plus',
			'One',
			'Down',
			'Backspace',
			'XNT',
			'Square',
			'EXE'
		]
	}
];
