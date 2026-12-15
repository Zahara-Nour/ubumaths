/**
 * Résultat attendu — les réponses seules (chantier `corrections-modeles`, 3b, R4)
 * ===============================================================================
 *
 * Ce que montre le dos d'une carte quand l'élève n'a rien répondu (flash-cards,
 * diapositive de correction d'En classe, bilan du prof) : les réponses, sans
 * bruit (vocabulaire R9, `CONTEXT.md`).
 *
 * - une case → la valeur seule (`value`) ;
 * - plusieurs cases → les lignes à case complétées (énoncé rempli, contexte retiré) ;
 * - QCM seul → le ou les bons choix, avec la lettre de leur position AFFICHÉE (`choices`) ;
 * - QCM mêlé à d'autres cases → les lignes complétées, le bloc du QCM réduit à
 *   ses bons choix (`onlyCorrect`) ;
 * - figure, construction, point à placer, tableau de signes → l'objet rempli juste ;
 * - figure de travail → absente (jamais une réponse).
 *
 * Construit à partir de la correction simple sans réponse (`buildSimpleCorrection`,
 * qui sait déjà remplir chaque sorte de case), puis réduit. Pur et sans exception.
 */

import { buildSimpleCorrection, type SimpleCorrectionLine } from './simple-correction';
import { choiceLetter } from './choices';
import type { QuestionInstance } from './types';

// Types
type KeptLine = Extract<
	SimpleCorrectionLine,
	{ kind: 'filled-statement' | 'solution' | 'expected-only' | 'figure' | 'build' | 'sign-table' }
>;

export type ExpectedResultItem =
	/** Une case : sa valeur seule ; `possible` → « Une réponse possible : » (R7) */
	| { kind: 'value'; context: 'math' | 'text'; value: string; possible: boolean }
	/** QCM seul : ses bons choix, lettre de leur position affichée */
	| {
			kind: 'choices';
			index: number;
			multiple: boolean;
			choices: { letter: string; content: string }[];
	  }
	| KeptLine;

export interface ExpectedResult {
	items: ExpectedResultItem[];
}

// Functions
function isKept(line: SimpleCorrectionLine): line is KeptLine {
	return (
		line.kind === 'filled-statement' ||
		line.kind === 'solution' ||
		line.kind === 'expected-only' ||
		line.kind === 'figure' ||
		line.kind === 'build' ||
		line.kind === 'sign-table'
	);
}

/** Une seule ligne qui ne porte qu'une case : sa valeur, ou les bons choix du QCM */
function single(line: KeptLine): ExpectedResultItem {
	if (line.kind === 'solution') {
		return { kind: 'value', context: 'math', value: line.latex, possible: line.possible };
	}
	if (line.kind === 'expected-only') {
		const { context, value, possible } = line;
		return { kind: 'value', context, value, possible };
	}
	if (line.kind !== 'filled-statement') return line;
	const choiceCases = line.choiceCases ?? [];
	const [fill] = line.fills;
	if (line.fills.length === 1 && choiceCases.length === 0 && fill.value !== null) {
		return {
			kind: 'value',
			context: fill.context,
			value: fill.value,
			possible: line.possible
		};
	}
	if (line.fills.length === 0 && choiceCases.length === 1) {
		const [choiceCase] = choiceCases;
		return {
			kind: 'choices',
			index: choiceCase.index,
			multiple: choiceCase.multiple,
			choices: choiceCase.choices.flatMap((choice, position) =>
				choice.isCorrect ? [{ letter: choiceLetter(position), content: choice.content }] : []
			)
		};
	}
	return several(line);
}

/** Parmi d'autres cases : le bloc d'un QCM ne garde que ses bons choix */
function several(line: KeptLine): KeptLine {
	if (line.kind !== 'filled-statement' || !line.choiceCases) return line;
	return {
		...line,
		choiceCases: line.choiceCases.map((choiceCase) => ({ ...choiceCase, onlyCorrect: true }))
	};
}

/**
 * Résultat attendu d'une instance (R4).
 *
 * @param instance - Instance générée ; la réponse de l'élève n'y entre jamais
 */
export function buildExpectedResult(instance: QuestionInstance): ExpectedResult {
	try {
		const lines = buildSimpleCorrection(instance).lines.filter(isKept);
		if (lines.length === 1) return { items: [single(lines[0])] };
		return { items: lines.map(several) };
	} catch {
		return { items: [] };
	}
}
