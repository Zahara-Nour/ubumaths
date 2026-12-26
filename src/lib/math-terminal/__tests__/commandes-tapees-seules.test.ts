/**
 * V247 (lot `ecarts-mathast-commandes-2`, phrases validées par David le 2026-12-08) :
 * une commande tapée seule dit ce qu'il faut écrire après elle, sur le modèle de
 * `.dériver` (V217), au lieu de « Je n’ai pas su lire cette expression ». Par la
 * conduite de l'Atelier (`pnpm math`), qui fait foi.
 */

import { describe, it, expect } from 'vitest';
import { createSession, runLine } from '../session';

// =============================================================================
// Constants
// =============================================================================

/** La commande tapée seule et la phrase validée. */
const PHRASES: ReadonlyArray<readonly [string, string]> = [
	[
		'.simplifier',
		'Rien à simplifier : écris une expression après « simplifier », comme simplifier (x^2-1)/(x+1).'
	],
	[
		'.évaluer',
		'Rien à évaluer : écris une expression après « évaluer », comme évaluer x^2 en x=3.'
	],
	[
		'.équivalent',
		'Rien à comparer : écris deux expressions après « équivalent », comme équivalent (x+1)^2 et x^2+2x+1.'
	],
	[
		'.résoudre',
		'Rien à résoudre : écris une équation après « résoudre », comme résoudre x^2-3x+1=0.'
	],
	[
		'.variations',
		'Il manque la fonction : écris-la après « variations », comme variations x^2-3x+1.'
	],
	['.domaine', 'Il manque l’expression : écris-la après « domaine », comme domaine 1/x.'],
	[
		'.tangente',
		'Il manque la fonction : écris-la après « tangente », avec le point, comme tangente x^2-4x+1 en 1.'
	],
	[
		'.asymptotes',
		'Il manque la fonction : écris-la après « asymptotes », comme asymptotes (2x+1)/(x-1).'
	],
	[
		'.intégrer',
		'Rien à intégrer : écris une expression après « intégrer », comme intégrer x^2 de 0 à 1.'
	],
	[
		'.taylor',
		'Il manque la fonction : écris-la après « taylor », comme taylor sin(x) ordre 5 en 0.'
	]
];

// =============================================================================
// Functions
// =============================================================================

/** Jouer les lignes dans `pnpm math` ; le texte de la dernière. */
function last(...lines: string[]): string {
	const session = createSession();
	return lines.map((line) => runLine(session, line).text).at(-1) ?? '';
}

// =============================================================================
// Tests
// =============================================================================

describe('V247 — une commande tapée seule dit quoi écrire après elle', () => {
	it.each(PHRASES)('`%s` seule', (command, phrase) => {
		expect(last(command)).toBe(phrase);
	});

	it('`.dériver` seule garde sa phrase (V217)', () => {
		expect(last('.dériver')).toBe(
			'Rien à dériver : écris une expression après « dériver », comme dériver x^3.'
		);
	});
});

describe('V247 — témoin : une commande suivie de son expression répond', () => {
	it('`.simplifier (x+1)(x-1)/(x+1)` simplifie', () => {
		expect(last('.simplifier (x+1)(x-1)/(x+1)')).not.toContain('Rien à');
	});

	it('`.domaine 1/x` répond le domaine', () => {
		expect(last('.domaine 1/x')).not.toContain('Il manque');
	});
});
