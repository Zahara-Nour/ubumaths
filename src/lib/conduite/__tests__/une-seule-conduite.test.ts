/**
 * Garde : UNE conduite pour tous les outils (chantier `conduite-commune`).
 *
 * L'Atelier et `pnpm math` lancent leurs lignes par `#lib/conduite/line.ts` ;
 * aucun autre fichier ne réécrit `runInput`. La calculatrice s'y branche en B1
 * (chantier `calculatrice`) : elle s'ajoutera ici.
 */

import { describe, it, expect } from 'vitest';
import { readdirSync, readFileSync } from 'node:fs';

// =============================================================================
// Constantes
// =============================================================================

const CONDUITE = "from '#lib/conduite/line.ts'";

/** Les outils et ce qui, chez eux, lance une ligne. */
const TOOLS = ['src/lib/atelier/desk.svelte.ts', 'src/lib/math-terminal/session.ts'];

// =============================================================================
// Tests
// =============================================================================

describe('une seule conduite', () => {
	it.each(TOOLS)('%s lance ses lignes par la conduite commune', (file) => {
		const source = readFileSync(file, 'utf8');
		expect(source).toContain(CONDUITE);
		expect(source).toMatch(/\brunInput\b/);
	});

	it('`runInput` n’est écrit qu’une fois, dans la conduite', () => {
		const found = readdirSync('src', { recursive: true, encoding: 'utf8' })
			.filter((file) => /\.(ts|svelte)$/.test(file) && !file.includes('__tests__'))
			.map((file) => `src/${file}`)
			.filter((file) => readFileSync(file, 'utf8').includes('export function runInput('));
		expect(found).toEqual(['src/lib/conduite/line.ts']);
	});
});
