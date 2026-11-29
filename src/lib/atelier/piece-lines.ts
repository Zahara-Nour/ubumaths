/**
 * La carte d'une fonction par morceaux, AU REPOS : un morceau par ligne,
 * derrière l'accolade du manuel (chantier `carte-morceaux-lignes`, phase 0
 * validée par David le 2026-11-29).
 *
 * Sur une ligne, `sin(x)/x pour x ≠ 0, 1 pour x = 0` se lisait « x ≠ 0,1 ».
 * Pendant la modification, le champ reste sur une ligne (`fieldLatexOf`).
 *
 * ⚠️ Le LaTeX est REGÉNÉRÉ par `toLatex` depuis l'arbre, jamais le texte rangé :
 * il part dans `{@html}` (même règle que les autres cartes, voir `ObjectCard`).
 * Écrit comme le champ (`coordinateLatex`) : `2,5x`, pas le `2.5` de `toLatex`
 * (revue) — sinon le clic changerait l'écriture des nombres.
 */

import type { AtelierObject } from './types';
import { astOf } from './parse';
import { coordinateLatex } from './mathfield';
import { INTERNAL_LETTER, renameVariableIn } from './letter';
import { speakLatexInFrench } from '#lib/utils/formula-speech/french.ts';

// =============================================================================
// Types
// =============================================================================

export interface RestingLines {
	/** `\begin{cases} … & \text{pour } … \\ … \end{cases}` */
	latex: string;
	/** Pour le lecteur d'écran : les morceaux un par un, séparés par « ; ». */
	spoken: string;
}

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Les lignes d'une fonction par morceaux, ou `null` : une seule ligne (fonction
 * ordinaire, un seul morceau, carte vide, définition illisible), rien ne change.
 *
 * Une fonction par morceaux qui porte en plus un ensemble (`sur …`) reste sur
 * une ligne : le champ l'écrit à la suite, l'accolade ne saurait où le mettre.
 */
export function restingLinesOf(
	object: AtelierObject,
	functionNames: readonly string[],
	letter: string = INTERNAL_LETTER
): RestingLines | null {
	if (object.kind !== 'function' || object.interval !== undefined) return null;
	if (object.definition.trim() === '') return null;
	const read = astOf(object.definition, object.provenance ?? 'url', functionNames);
	if (read === null) return null;
	const ast = letter !== INTERNAL_LETTER ? renameVariableIn(read, INTERNAL_LETTER, letter) : read;
	if (ast.type !== 'piecewise') return null;
	const rows = ast.pieces.map((piece) => ({
		formula: coordinateLatex(piece.value),
		condition: coordinateLatex(piece.condition)
	}));
	const otherwise = ast.otherwise !== undefined ? coordinateLatex(ast.otherwise) : null;
	if (rows.length + (otherwise !== null ? 1 : 0) < 2) return null;

	const written = rows.map((row) => `${row.formula} & \\text{pour } ${row.condition}`);
	const spoken = rows.map(
		(row) => `${speakLatexInFrench(row.formula)} pour ${speakLatexInFrench(row.condition)}`
	);
	if (otherwise !== null) {
		written.push(`${otherwise} & \\text{sinon}`);
		spoken.push(`${speakLatexInFrench(otherwise)} sinon`);
	}
	return {
		latex: `\\begin{cases} ${written.join(' \\\\ ')} \\end{cases}`,
		spoken: spoken.join(' ; ')
	};
}
