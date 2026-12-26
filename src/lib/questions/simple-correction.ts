/**
 * Résultat attendu — premier niveau de correction (chantier « résultat attendu »)
 * ==============================================================================
 *
 * Construit, depuis une instance (et la réponse de l'élève s'il y en a une), une
 * DESCRIPTION en données de ce que l'élève voit d'abord : la comparaison
 * `3 + 5 ≠ 9` puis `= 8`, l'énoncé rempli par les solutions, « Ta réponse », les
 * choix d'un QCM, les remarques de forme. Spécification R1-R10 :
 * `docs/archive/wip/resultat-attendu-progress.md`.
 *
 * Aucune couleur ici : chaque valeur porte un statut sémantique (`correct`,
 * `unoptimal`, `incorrect`, `empty`, `solution`, `neutral`) que l'écran ou le PDF
 * traduit à sa façon. Les cases restent dans le markdown sous leurs marqueurs
 * habituels (`\placeholder[N]{}` dans une formule, `{{blank:N}}` dans le texte) :
 * `fillMarkdown` les remplace avec le décor choisi par l'appelant.
 *
 * Pur et sans exception (R10) : une instance inattendue donne un résultat réduit.
 */

import {
	getQuestionType,
	isPlaceKind,
	type BuildKind,
	type InstanceBlank,
	type QuestionInstance,
	type ValidationStatus
} from './types';
import { rulesDecide } from './rules-suffice';
import {
	escapeStudentText,
	exceedsMathNestingLimits,
	neutralizeStudentLatex
} from './student-answer-safety';
import { PARAMETRIC_COORDINATES, parseParametricAnswer } from './parametric/parametric-lines';
import { parseResolutionAnswer, RESOLUTION_MAX_LINES } from './resolution/resolution-lines';
import { correctChoiceIndexesOf, isChoiceBlank, parseChoiceAnswer } from './choice-case';
import { replaceChoiceBlocks } from '#lib/ubumark/parser/choix-parser.ts';
import { isWorkFigureBlank } from './graded-part';
import { findBuildCollections } from '#lib/ubumark/parser/collection-parser.ts';
import { findBuildMonnaies } from '#lib/ubumark/parser/monnaie-parser.ts';
import { findLinesToPlace } from '#lib/ubumark/parser/number-line-parser.ts';
import { findHorlogesToPlace } from '#lib/ubumark/parser/horloge-parser.ts';
import { findBarsToPlace, findBoxPlotsToPlace } from '#lib/ubumark/parser/stat-chart-parser.ts';
import { findCourbesToPlace } from '#lib/ubumark/parser/courbe-parser.ts';
import { findTrigCirclesToPlace } from '#lib/ubumark/parser/trig-circle-parser.ts';
import { findTortuesToProgram } from '#lib/ubumark/parser/tortue-parser.ts';
import { findCalculsToProgram } from '#lib/ubumark/parser/calcul-parser.ts';
import { findRobotsToProduce, parseRobotContent } from '#lib/ubumark/parser/robot-parser.ts';
import { findLabyrinthesAParcourir } from '#lib/ubumark/parser/labyrinthe-parser.ts';
import { findGrillesARayer } from '#lib/ubumark/parser/rayer-parser.ts';
import { findGrillesATraverser } from '#lib/ubumark/parser/traverser-parser.ts';
import { findYohakusARemplir } from '#lib/ubumark/parser/yohaku-parser.ts';
import { findTableursARemplir } from '#lib/ubumark/parser/tableur-parser.ts';
import { TABLEUR_AUCUNE_FORMULE } from '#lib/ubumark/utils/tableur-answer.ts';
import { findEchiquiersAConstruire } from '#lib/ubumark/parser/echiquier-parser.ts';
import { findMotifsAConstruire } from '#lib/ubumark/parser/motif-parser.ts';
import { findPythonsAEcrire } from '#lib/ubumark/parser/python-a-ecrire-parser.ts';
import { findSchemasBarresACompleter } from '#lib/ubumark/parser/schema-barres-parser.ts';
import { findRangersToPlace } from '#lib/ubumark/parser/ranger-parser.ts';
import { findAssociersToPlace } from '#lib/ubumark/parser/associer-parser.ts';
import { findTrousToPlace } from '#lib/ubumark/parser/trous-parser.ts';
import { findPartagesToColorier } from '#lib/ubumark/parser/partage-parser.ts';
import { NOTHING_COLORED } from '#lib/ubumark/utils/partage-colorier.ts';
import {
	findCubesToBuild,
	findPatronsToBuild,
	findSolidesToBuild,
	parseEspaceContent
} from '#lib/ubumark/parser/espace-parser.ts';
import { MISSING_HEIGHTS, NOTHING_COLORED_CUBES } from '#lib/ubumark/utils/cubes-gestes.ts';
import { NOTHING_PLACED, NOTHING_TOUCHED } from '#lib/ubumark/utils/patron-gestes.ts';
import { BOTH_MISSING, END_MISSING } from '#lib/ubumark/utils/solide-gestes.ts';
import { buildCaseCount } from './generator/build-answer';
import { findVariationsToFill } from '#lib/ubumark/parser/variation-table-parser.ts';
import type { HiddenCellKind } from '#lib/ubumark/types/variation-table.ts';
import { isSignTableCell, signCellToken } from './sign-table-case';
import { blankErrorGuess, errorGuessSentence } from './error-kinds';
import { expectedErrorsOf } from './expected-errors';
import { judgeRequiredForm } from './required-form-validator';
import { readingOf } from './formula-reading';
import { impossibleAnswerLatex, isImpossibleAnswer } from './impossible-answer';
import { readPlacedAnswer } from '#lib/ubumark/utils/operation-answer.ts';
import {
	validateAnswerDetailed,
	type BlankVerdict,
	type DetailedVerdict,
	type StudentAnswer
} from '#lib/utils/answer-validator.ts';

// Types
/** Statut d'affichage : la couleur est choisie par l'écran ou le PDF */
export type ExpectedStatus =
	'correct' | 'unoptimal' | 'incorrect' | 'empty' | 'solution' | 'neutral';

/** Valeur à mettre dans une case : solution, ou réponse de l'élève */
export interface ExpectedFill {
	index: number;
	/** `math` : LaTeX, dans une formule ; `text` : texte, dans une phrase */
	context: 'math' | 'text';
	/**
	 * LaTeX (math) ou texte. Réponse d'élève : telle que saisie, mais NEUTRALISÉE
	 * (`student-answer-safety`) — elle peut être lue par un autre utilisateur.
	 * `null` : case laissée vide (statut `empty`).
	 */
	value: string | null;
	status: ExpectedStatus;
}

export interface ExpectedChoice {
	/** Indice d'origine (`choices[]`) ; les choix sont rangés dans l'ordre AFFICHÉ */
	originalIndex: number;
	/** Markdown du choix */
	content: string;
	checked: boolean;
	isCorrect: boolean;
	status: ExpectedStatus;
}

/** Case « choix » (bloc ```choix) : ses choix et leurs statuts, ordre AFFICHÉ */
export interface ExpectedChoiceCase {
	/** Case de la question (`case: N` du bloc) */
	index: number;
	multiple: boolean;
	choices: ExpectedChoice[];
	/** Résultat attendu (R4) : le bloc ne montre que les bons choix, lettres d'origine */
	onlyCorrect?: boolean;
}

/** Cellule cachée d'un tableau de signes à compléter, dans sa ligne `sign-table` */
export interface ExpectedSignCell {
	/** Case de la question */
	index: number;
	cellule: HiddenCellKind;
	/**
	 * Réponse attendue, lue dans la case (jamais dans le bloc : énoncé masqué en
	 * évaluation) : LaTeX d'une valeur de x, jeton `+` | `-` | `z` | `||` | `rien` sinon
	 */
	expected: string;
	/**
	 * Réponse de l'élève : LaTeX NEUTRALISÉ d'une valeur de x ; jeton d'un signe ou
	 * d'une marque (`0` ramené à `z`), texte échappé s'il n'en est pas un ; `null` vide
	 */
	student: string | null;
	status: ExpectedStatus;
}

export type SimpleCorrectionLine =
	/** R1 : `lhs = réponse` (juste, forme) ou `lhs ≠ réponse` (valeur fausse) */
	| { kind: 'comparison'; lhs: string; relation: '=' | '≠'; answer: ExpectedFill }
	/**
	 * R1 : `= solution`, encadrée ; `possible` → « Une réponse possible : » (R7).
	 * Aussi R9 d'un calcul R1 (sans réponse) : `lhs = solution`, seule.
	 */
	| { kind: 'solution'; lhs: string; latex: string; possible: boolean }
	/**
	 * R3/R9 : énoncé rempli par les solutions ; `possible` → « Une réponse possible : ».
	 * Les blocs ```choix y restent À LEUR PLACE : `choiceCases` donne, pour chacun,
	 * ses choix avec les statuts du QCM (l'écran les rend dans le bloc)
	 */
	| {
			kind: 'filled-statement';
			markdown: string;
			/** Des lignes sans case ont été retirées (`keepBlankLines`) : l'énoncé est à montrer ailleurs */
			contextRemoved: boolean;
			fills: ExpectedFill[];
			possible: boolean;
			choiceCases?: ExpectedChoiceCase[];
	  }
	/** « Ta réponse : » — les valeurs de l'élève seules, sans l'énoncé (2026-12-15) */
	| { kind: 'your-answer'; fills: ExpectedFill[] }
	/** R2 : remarque de forme, rattachée à sa case */
	| { kind: 'remark'; index: number | null; text: string }
	/** R8/R10 : réponse attendue seule (case graphique, ou introuvable dans l'énoncé) */
	| {
			kind: 'expected-only';
			index: number;
			context: 'math' | 'text';
			value: string;
			/** R7 : « Une réponse possible : » plutôt que « Réponse attendue : » */
			possible: boolean;
			studentAnswer?: string;
			/**
			 * `math` : `studentAnswer` est du LaTeX NEUTRALISÉ, rendu en formule (opération
			 * posée : `224{,}41`, `\text{(nombre mal placé)}`, V280) ; `text` : texte
			 * échappé (case graphique ou texte), écrit tel quel
			 */
			studentContext?: 'math' | 'text';
			studentStatus?: ExpectedStatus;
	  }
	| { kind: 'empty'; text: string }
	/**
	 * Tableau de signes à compléter (bloc ```variation à `?`) : le tableau lui-même,
	 * chaque cellule cachée avec la réponse de l'élève, son statut et la bonne valeur ;
	 * sans réponse (R9), les cellules remplies des solutions (statut `solution`)
	 */
	| {
			kind: 'sign-table';
			/** Première case du tableau */
			index: number;
			/** Texte du bloc, sans `case:` (cellules cachées gardées, `?`) */
			source: string;
			cells: ExpectedSignCell[];
			status: ExpectedStatus;
	  }
	/**
	 * Case « figure » (bloc ```figure-a-completer) : la figure elle-même, avec les
	 * tracés de l'élève (`answer`, chaîne `droite(…)` lue par le juge, jamais
	 * rendue en markdown) ; `null` sans réponse (R9) : la bonne droite seule
	 */
	| {
			kind: 'figure';
			index: number;
			source: string;
			answer: string | null;
			status: ExpectedStatus;
	  }
	/**
	 * Figure de travail (bloc ```figure-de-travail) : jamais notée, montrée APRÈS
	 * les réponses ; les traits de l'élève en gris (`answer`, chaîne `droite(…)`),
	 * `''` sans tracé, `null` sans réponse (R9) : la figure de départ seule
	 */
	| { kind: 'work-figure'; index: number; source: string; answer: string | null }
	/**
	 * Case à construire (bloc ```collection ou ```monnaie, `construire:`), droite ou
	 * horloge à placer, repère à points à placer (```line, ```horloge, ```courbe,
	 * `placer:`) : le plan
	 * lui-même, verrouillé, avec la construction de l'élève (`answer`, la valeur
	 * posée) ; `null` sans réponse (R9) ou réponse vide : la construction juste seule
	 */
	| {
			kind: 'build';
			index: number;
			buildKind: BuildKind;
			/** Texte du bloc, sans `case:` */
			source: string;
			answer: string | null;
			status: ExpectedStatus;
			/**
			 * Droite à plusieurs points (une case par point) : la réponse et le statut de
			 * chaque point ; `answer` et `status` disent alors la droite entière
			 */
			answers?: { answer: string; status: ExpectedStatus }[];
			/**
			 * Étiquettes à ranger, éléments à associer, texte à trous : la bonne réponse de chaque place
			 * (position affichée) ; le bloc de l'énoncé ne dit pas la réponse. Programme tortue, de calcul :
			 * la réponse attendue de la case (`position | <programme>`, `<essais> | <programme>`)
			 */
			expected?: string[];
	  };

export interface SimpleCorrection {
	/** Statut global (celui de `validateAnswer`) ; `null` sans réponse d'élève (R9) */
	status: ValidationStatus | null;
	lines: SimpleCorrectionLine[];
}

// Constantes
export const EMPTY_ANSWER_TEXT = "Tu n'as rien répondu.";
/** Case à construire laissée vide (plan vide) */
export const EMPTY_BUILD_TEXT = "Tu n'as rien posé.";
/** Tableau de signes laissé vide (aucune cellule remplie) */
export const EMPTY_SIGN_TABLE_TEXT = "Tu n'as rien rempli dans le tableau.";
/** Schéma en barres à compléter laissé vide (aucun nombre écrit) */
export const EMPTY_SCHEMA_TEXT = "Tu n'as rien écrit dans le schéma.";
/** Droite à placer laissée vide (aucun point) */
export const EMPTY_PLACE_TEXT = "Tu n'as rien placé.";
/** Programme tortue, de calcul ou Python laissé vide (aucun bloc, aucun code) */
export const EMPTY_PROGRAM_TEXT = "Tu n'as écrit aucun programme.";
/** Robot à produire laissé vide (aucune instruction) */
export const EMPTY_CODE_TEXT = "Tu n'as écrit aucun code.";
/** Robot à exécuter laissé vide (outil n° 104) */
export const EMPTY_TOUCH_TEXT = "Tu n'as touché aucune case.";
/** Labyrinthe à parcourir ou grille à traverser laissés vides (aucune case touchée) */
export const EMPTY_PATH_TEXT = "Tu n'as tracé aucun chemin.";
/** Grille à rayer laissée telle quelle (aucune case rayée) */
export const EMPTY_RAYER_TEXT = "Tu n'as rayé aucune case.";
/** Échiquier laissé au tableau de départ (rien de choisi) */
export const EMPTY_TABLE_TEXT = "Tu n'as rien construit.";
/** Grille yohaku laissée vide (aucune case remplie) */
export const EMPTY_GRID_TEXT = "Tu n'as rien écrit dans la grille.";
/** Motif à continuer laissé vide (aucune pièce posée) */
export const EMPTY_MOTIF_TEXT = EMPTY_BUILD_TEXT;
/** Texte d'une case de ce genre laissée vide : rien posé, placé, colorié ou rempli */
function emptyBuildText(kind: BuildKind, source: string): string {
	if (kind === 'partage') return NOTHING_COLORED;
	if (kind === 'tortue' || kind === 'calcul' || kind === 'python') return EMPTY_PROGRAM_TEXT;
	if (kind === 'robot') {
		return parseRobotContent(source).spec?.executer ? EMPTY_TOUCH_TEXT : EMPTY_CODE_TEXT;
	}
	if (kind === 'labyrinthe' || kind === 'traverser') return EMPTY_PATH_TEXT;
	if (kind === 'rayer') return EMPTY_RAYER_TEXT;
	if (kind === 'yohaku') return EMPTY_GRID_TEXT;
	if (kind === 'tableur') return TABLEUR_AUCUNE_FORMULE;
	if (kind === 'schema-barres') return EMPTY_SCHEMA_TEXT;
	if (kind === 'echiquier') return EMPTY_TABLE_TEXT;
	if (kind === 'motif') return EMPTY_MOTIF_TEXT;
	if (kind === 'cubes') {
		return parseEspaceContent(source).spec?.task?.kind === 'retrouver'
			? MISSING_HEIGHTS
			: NOTHING_COLORED_CUBES;
	}
	if (kind === 'patron') {
		const spec = parseEspaceContent(source, 'patron').spec;
		return spec?.task?.kind === 'completer' ? NOTHING_PLACED : NOTHING_TOUCHED;
	}
	if (kind === 'solide') {
		// Origine imposée : posée d'office, seule l'extrémité manque
		const task = parseEspaceContent(source, 'solide').spec?.task;
		return task?.kind === 'vecteur' && task.origin !== null ? END_MISSING : BOTH_MISSING;
	}
	return isPlaceKind(kind) ? EMPTY_PLACE_TEXT : EMPTY_BUILD_TEXT;
}

/** Case sans valeur connue : pointillés, comme sur une fiche */
const BLANK_TEXT = '……';

/**
 * Bloc ```figure-a-completer (la case « figure », montrée par sa ligne `figure`) ou
 * ```figure-de-travail (montrée par sa ligne `work-figure`)
 */
const FIGURE_CASE_BLOCK = /^```figure-(?:a-completer|de-travail)\b[\s\S]*?^```[ \t]*$/gm;

/** Une formule : bloc `$$…$$` ou en ligne `$…$` (une seule passe, cf. content-resolver) */
const MATH_ZONE = /\$\$([\s\S]+?)\$\$|\$([^$\n]+?)\$/g;
/** Marqueur de la convention « expression » en tête de formule */
const EXPR_MARKER = /^\s*<<expr:([A-Za-z0-9_]+)>>/;
const PLACEHOLDER = /\\placeholder\[(\d+)\]\{[^}]*\}/g;
const TEXT_BLANK = /\{\{blank:(\d+)\}\}/g;
/** Les deux marqueurs de case en une passe (une valeur insérée n'est jamais relue) */
const ANY_BLANK = new RegExp(`${PLACEHOLDER.source}|${TEXT_BLANK.source}`, 'g');
/** Formule « membre gauche = case » (R1) */
const LHS_EQUALS_BLANK = /^([\s\S]*?)\s*=\s*\\placeholder\[(\d+)\]\{[^}]*\}\s*$/;
/**
 * Relation dans le membre gauche (dont un second `=`) : ce n'est plus R1. Règle
 * large : toute flèche (`…arrow`, `…Arrow`), toute commande d'inégalité ou
 * d'appartenance, et les symboles Unicode de relation.
 */
const ANY_RELATION = new RegExp(
	[
		String.raw`[<>=≠≤≥≈≡∼≃∈∉⊂⊃⊆⊇→←↔⇒⇐⇔⟹⟸⟺↦]`,
		String.raw`\\[a-zA-Z]*(?:arrow|Arrow)[a-zA-Z]*(?![a-zA-Z])`,
		// Liste fermée (pas de `le…` ouvert : `\left` n'est pas une relation)
		String.raw`\\(?:le|leq|leqq|leqslant|lneq|lneqq|lesssim|nle|nleq|nleqq|nleqslant|ge|geq|geqq|geqslant|gneq|gneqq|gtrsim|nge|ngeq|ngeqq|ngeqslant|lt|gt|ll|gg|lll|ggg|ne|neq|eqsim|approx|approxeq|equiv|sim|simeq|nsim|cong|ncong|propto|asymp|doteq|implies|impliedby|iff|to|gets|mapsto|longmapsto|in|notin|ni|owns|subset|subseteq|subsetneq|nsubseteq|supset|supseteq|supsetneq|nsupseteq|sqsubset|sqsubseteq|sqsupset|sqsupseteq|prec|preceq|succ|succeq|parallel|nparallel|perp|models|vdash|dashv|lessgtr|gtrless|nless|ngtr)(?![a-zA-Z])`
	].join('|')
);
/** Ce qui peut suivre la formule R1 sur sa ligne : ponctuation seule (sinon une unité se perdrait) */
const TRAILING_PUNCTUATION = /^[\s.,;:!?…»)]*$/;

// Functions
/** Statut de validation → statut d'affichage */
function toExpectedStatus(status: ValidationStatus): ExpectedStatus {
	if (status === 'correct') return 'correct';
	if (status === 'unoptimal_form') return 'unoptimal';
	if (status === 'empty') return 'empty';
	return 'incorrect';
}

/** Juste en valeur, quelle que soit l'écriture jugée ensuite */
const isAccepted = (status: ValidationStatus) =>
	status === 'correct' || status === 'unoptimal_form';

/**
 * Remplace chaque case du markdown par `decorate(fill)` ; une case sans valeur
 * devient des pointillés (jamais de marqueur brut, qu'aucun rendu ne sait lire).
 */
export function fillMarkdown(
	markdown: string,
	fills: readonly ExpectedFill[],
	decorate: (fill: ExpectedFill, inFormula: boolean) => string
): string {
	const byIndex = new Map(fills.map((f) => [f.index, f]));
	// Formules du markdown : un marqueur n'est « dans une formule » que s'il est
	// entre `$…$` / `$$…$$` (un `\placeholder` peut traîner dans le texte)
	const zones = [...markdown.matchAll(MATH_ZONE)].map((m) => {
		const start = m.index ?? 0;
		return { start, end: start + m[0].length };
	});
	const inFormula = (offset: number) => zones.some((z) => offset > z.start && offset < z.end);
	return markdown.replace(
		ANY_BLANK,
		(_m: string, mathIndex: string | undefined, textIndex: string | undefined, offset: number) => {
			const fill = byIndex.get(Number(mathIndex ?? textIndex));
			const formula = inFormula(offset);
			if (fill) return decorate(fill, formula);
			if (mathIndex === undefined) return BLANK_TEXT;
			return formula ? `\\text{${BLANK_TEXT}}` : `$\\text{${BLANK_TEXT}}$`;
		}
	);
}

/** L'énoncé sans ses blocs ```figure-a-completer et ```figure-de-travail (leur ligne les montre) */
export function withoutFigureCases(statement: string): string {
	return statement.replace(FIGURE_CASE_BLOCK, '');
}

/**
 * Bloc à construire d'un énoncé, repéré par sa case (`case: N`) : genre, texte sans
 * `case:`, lignes ; droite à placer : une case par point, `first` = la case posée
 */
interface BuildCaseBlock {
	kind: BuildKind;
	source: string;
	startIndex: number;
	endIndex: number;
	first: number;
	/** Nombre de cases du bloc (points d'une droite à placer, barres à construire, sinon 1) */
	cases: number;
}

const CASE_LINE = /^case\s*:\s*(\d+)\s*$/i;

/** Blocs à construire numérotés d'un énoncé (premier niveau, fermés : ceux du générateur) */
function buildCaseBlocks(statement: string): Map<number, BuildCaseBlock> {
	const found = [
		...findBuildCollections(statement).map((b) => ({ ...b, kind: 'collection' as const })),
		...findBuildMonnaies(statement).map((b) => ({ ...b, kind: 'monnaie' as const })),
		...findLinesToPlace(statement).map((b) => ({ ...b, kind: 'line' as const })),
		...findHorlogesToPlace(statement).map((b) => ({ ...b, kind: 'horloge' as const })),
		...findBarsToPlace(statement).map((b) => ({ ...b, kind: 'barres' as const })),
		...findBoxPlotsToPlace(statement).map((b) => ({
			...b,
			kind: 'boite-a-moustaches' as const
		})),
		...findRangersToPlace(statement).map((b) => ({ ...b, kind: 'ranger' as const })),
		...findAssociersToPlace(statement).map((b) => ({ ...b, kind: 'associer' as const })),
		...findTrousToPlace(statement).map((b) => ({ ...b, kind: 'trous' as const })),
		...findPartagesToColorier(statement).map((b) => ({ ...b, kind: 'partage' as const })),
		...findCubesToBuild(statement).map((b) => ({ ...b, kind: 'cubes' as const })),
		...findPatronsToBuild(statement).map((b) => ({ ...b, kind: 'patron' as const })),
		...findCourbesToPlace(statement).map((b) => ({ ...b, kind: 'courbe' as const })),
		...findTrigCirclesToPlace(statement).map((b) => ({ ...b, kind: 'trig' as const })),
		...findSolidesToBuild(statement).map((b) => ({ ...b, kind: 'solide' as const })),
		...findTortuesToProgram(statement).map((b) => ({ ...b, kind: 'tortue' as const })),
		...findCalculsToProgram(statement).map((b) => ({ ...b, kind: 'calcul' as const })),
		...findRobotsToProduce(statement).map((b) => ({ ...b, kind: 'robot' as const })),
		...findLabyrinthesAParcourir(statement).map((b) => ({ ...b, kind: 'labyrinthe' as const })),
		...findGrillesARayer(statement).map((b) => ({ ...b, kind: 'rayer' as const })),
		...findGrillesATraverser(statement).map((b) => ({ ...b, kind: 'traverser' as const })),
		...findYohakusARemplir(statement).map((b) => ({ ...b, kind: 'yohaku' as const })),
		...findTableursARemplir(statement).map((b) => ({ ...b, kind: 'tableur' as const })),
		...findEchiquiersAConstruire(statement).map((b) => ({ ...b, kind: 'echiquier' as const })),
		...findMotifsAConstruire(statement).map((b) => ({ ...b, kind: 'motif' as const })),
		...findPythonsAEcrire(statement).map((b) => ({ ...b, kind: 'python' as const })),
		...findSchemasBarresACompleter(statement).map((b) => ({
			...b,
			kind: 'schema-barres' as const
		}))
	];
	const blocks = new Map<number, BuildCaseBlock>();
	for (const block of found) {
		if (block.nested || !block.closed) continue;
		const caseLine = block.body.map((line) => CASE_LINE.exec(line.trim())).find(Boolean);
		if (!caseLine) continue;
		const first = Number(caseLine[1]);
		const source = block.body.filter((line) => !CASE_LINE.test(line.trim())).join('\n');
		const cases = buildCaseCount(block.kind, source);
		const found: BuildCaseBlock = {
			kind: block.kind,
			source,
			startIndex: block.startIndex,
			endIndex: block.startIndex + block.body.length + 1,
			first,
			cases
		};
		for (let k = 0; k < cases; k++) blocks.set(first + k, found);
	}
	return blocks;
}

/** L'énoncé sans ses blocs à construire numérotés (la ligne `build` de chaque case les montre) */
export function withoutBuildCases(statement: string): string {
	const blocks = [...buildCaseBlocks(statement).values()];
	if (blocks.length === 0) return statement;
	return statement
		.split('\n')
		.filter((_, i) => !blocks.some((b) => i >= b.startIndex && i <= b.endIndex))
		.join('\n');
}

/** Tableau de signes à compléter d'un énoncé (premier niveau, fermé, `case:` posée) */
interface SignTableBlock {
	/** Texte du bloc, sans `case:` */
	source: string;
	startIndex: number;
	endIndex: number;
	first: number;
	cases: number;
}

/** Tableaux à compléter numérotés d'un énoncé (ceux du générateur, masqués compris) */
function signTableBlocks(statement: string): SignTableBlock[] {
	return findVariationsToFill(statement).flatMap((block) => {
		const first = block.node?.caseIndex;
		const cases = block.node?.cases?.length ?? 0;
		if (block.nested || !block.closed || first === undefined || cases === 0) return [];
		return [
			{
				source: block.body.filter((line) => !CASE_LINE.test(line.trim())).join('\n'),
				startIndex: block.startIndex,
				endIndex: block.startIndex + block.body.length + 1,
				first,
				cases
			}
		];
	});
}

/** L'énoncé sans ses tableaux à compléter numérotés (la ligne `sign-table` les montre) */
export function withoutSignTableCases(statement: string): string {
	const blocks = signTableBlocks(statement);
	if (blocks.length === 0) return statement;
	return statement
		.split('\n')
		.filter((_, i) => !blocks.some((b) => i >= b.startIndex && i <= b.endIndex))
		.join('\n');
}

/** L'énoncé sans ses blocs ```choix (leurs choix sont montrés à part) */
export function withoutChoiceCases(statement: string): string {
	return replaceChoiceBlocks(statement, () => '');
}

/**
 * Consigne seule au-dessus du résultat attendu : calcul R1 (Q104), ou case
 * « figure » ou à construire quand aucun énoncé rempli ne tient lieu d'énoncé
 */
export function showsInstructionOnly(lines: readonly SimpleCorrectionLine[]): boolean {
	if (lines.some((l) => l.kind === 'comparison' || l.kind === 'solution')) return true;
	return (
		lines.some((l) => l.kind === 'figure' || l.kind === 'build' || l.kind === 'sign-table') &&
		!lines.some((l) => l.kind === 'filled-statement' || l.kind === 'your-answer')
	);
}

/**
 * Énoncé prêt à remplir : marqueur `<<expr:NOM>>` retiré, et ` = format` ajouté
 * aux formules de la convention « expression » (comme `augmentASTForExpressions`
 * à l'écran), sauf si la formule a déjà ses propres cases. Exporté pour la page à
 * cocher des lots (`scripts/lib/page-a-cocher.ts`).
 */
export function prepareStatement(statement: string, instance: QuestionInstance): string {
	const expressions = instance.expressions ?? [];
	return statement.replace(MATH_ZONE, (_m, block: string | undefined, inline: string) => {
		const raw = block ?? inline;
		const marker = raw.match(EXPR_MARKER);
		let content = marker ? raw.slice(marker[0].length) : raw;
		if (marker && !new RegExp(PLACEHOLDER.source).test(content)) {
			const expression = expressions.find((e) => e.name === marker[1]);
			// Écriture affichée (espaces de milliers…), comme l'écran de la question
			if (expression?.displayLatex) content = expression.displayLatex;
			if (expression?.answerFormat) content = `${content.trim()} = ${expression.answerFormat}`;
		}
		return block !== undefined ? `$$${content}$$` : `$${content}$`;
	});
}

/** Ouverture ou fermeture d'un bloc de code (```choix, ```python…) */
const FENCE = /^\s*(`{3,}|~{3,})/;

/** Ligne de tirets d'un tableau (`|---|:-:|`, `--|--`) : au moins un « | » */
const TABLE_SEPARATOR = /^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)+\|?\s*$|^\s*\|\s*:?-+:?\s*\|?\s*$/;
/** Élément de liste : son retrait, puis `-`, `*`, `+` ou `1.`, `1)` */
const LIST_ITEM = /^(\s*)(?:[-*+]|\d{1,9}[.)])\s+/;

interface MarkdownUnit {
	from: number;
	to: number;
	/** Élément de liste : son retrait (un sous-élément est plus retiré que son parent) */
	listIndent?: number;
}

/** Ligne qui commence un autre morceau : élément de liste, bloc de code, tableau, formule */
function startsUnit(lines: readonly string[], i: number): boolean {
	const text = lines[i];
	return (
		LIST_ITEM.test(text) ||
		FENCE.test(text) ||
		text.trim().startsWith('|') ||
		isTableHead(lines, i) ||
		(text.match(/\$\$/g) ?? []).length % 2 === 1
	);
}

/** Tableau sans « | » en tête (L201) : une ligne à « | » suivie de sa ligne de tirets */
function isTableHead(lines: readonly string[], i: number): boolean {
	return lines[i].includes('|') && i + 1 < lines.length && TABLE_SEPARATOR.test(lines[i + 1]);
}

/**
 * Morceaux insécables d'un markdown, ligne par ligne : un bloc de code, une
 * formule `$$…$$` sur plusieurs lignes, un tableau (avec ou sans « | » en tête,
 * L201), un élément de liste et ses lignes de suite (L202) sont un seul morceau ;
 * toute autre ligne en est un. Un sous-élément de liste est un morceau à part,
 * marqué de son retrait (`listIndent`).
 */
function markdownUnits(lines: readonly string[]): MarkdownUnit[] {
	const units: MarkdownUnit[] = [];
	let i = 0;
	while (i < lines.length) {
		const from = i;
		const fence = lines[i].match(FENCE);
		const item = lines[i].match(LIST_ITEM);
		let listIndent: number | undefined;
		if (fence) {
			i++;
			while (i < lines.length && !lines[i].trim().startsWith(fence[1])) i++;
		} else if ((lines[i].match(/\$\$/g) ?? []).length % 2 === 1) {
			i++;
			while (i < lines.length && (lines[i].match(/\$\$/g) ?? []).length % 2 === 0) i++;
		} else if (lines[i].trim().startsWith('|')) {
			while (i + 1 < lines.length && lines[i + 1].trim().startsWith('|')) i++;
		} else if (isTableHead(lines, i)) {
			i++;
			while (i + 1 < lines.length && lines[i + 1].trim() !== '' && lines[i + 1].includes('|')) {
				i++;
			}
		} else if (item) {
			listIndent = item[1].length;
			// Lignes de suite : en retrait jusqu'au texte de l'élément (ubumark n'a pas de
			// suite « paresseuse » : une ligne sans retrait est un paragraphe à part)
			const content = item[0].length;
			while (
				i + 1 < lines.length &&
				lines[i + 1].trim() !== '' &&
				(lines[i + 1].match(/^\s*/)?.[0].length ?? 0) >= content &&
				!startsUnit(lines, i + 1)
			) {
				i++;
			}
		}
		const to = Math.min(i, lines.length - 1);
		units.push(listIndent === undefined ? { from, to } : { from, to, listIndent });
		i = to + 1;
	}
	return units;
}

/**
 * Éléments de liste parents d'un morceau (L202) : en remontant la liste, chaque
 * élément moins retiré que le dernier trouvé ; une ligne vide ne coupe pas la liste,
 * tout autre morceau si
 */
function listParents(
	units: readonly MarkdownUnit[],
	lines: readonly string[],
	k: number
): number[] {
	let indent = units[k].listIndent;
	if (indent === undefined) return [];
	const parents: number[] = [];
	for (let j = k - 1; j >= 0 && indent > 0; j--) {
		const unit = units[j];
		if (unit.listIndent === undefined) {
			if (
				lines
					.slice(unit.from, unit.to + 1)
					.join('')
					.trim() === ''
			)
				continue;
			break;
		}
		if (unit.listIndent < indent) {
			parents.push(j);
			indent = unit.listIndent;
		}
	}
	return parents;
}

/**
 * Correction simple (décision « une seule carte », 2026-12-15) : seulement les
 * lignes de l'énoncé qui portent une case — l'énoncé entier est au recto de la
 * carte. Bloc insécable (`markdownUnits`) gardé entier ; un bloc de code porte une
 * case s'il a une ligne `case: N` (```choix). Sous-élément de liste à case : ses
 * éléments parents gardés aussi (L202, David, 2026-12-19). Morceaux non voisins
 * séparés par une ligne vide, sauf dans une même liste. Aucune case repérée : le
 * markdown tel quel.
 */
export function keepBlankLines(markdown: string): string {
	return blankLinesOf(markdown).markdown;
}

/**
 * Markdown d'une ligne `filled-statement` (`keepBlankLines`), et si une ligne non
 * vide sans case a été retirée : l'énoncé est alors à montrer ailleurs
 */
function blankLinesOf(markdown: string): { markdown: string; contextRemoved: boolean } {
	const lines = markdown.split('\n');
	const units = markdownUnits(lines);
	const texts = units.map((unit) => lines.slice(unit.from, unit.to + 1));
	const blank = texts.map((text, k) =>
		text.some(
			(l) =>
				new RegExp(ANY_BLANK.source).test(l) ||
				(units[k].to > units[k].from && CASE_LINE.test(l.trim()))
		)
	);
	if (!blank.some(Boolean)) return { markdown, contextRemoved: false };
	const kept = new Set<number>();
	blank.forEach((b, k) => {
		if (!b) return;
		kept.add(k);
		for (const parent of listParents(units, lines, k)) kept.add(parent);
	});
	let out = '';
	let previous = -1;
	units.forEach((unit, k) => {
		if (!kept.has(k)) return;
		const text = texts[k].join('\n');
		if (previous === -1) out = text;
		else out += (sameBlock(units, previous, k) ? '\n' : '\n\n') + text;
		previous = k;
	});
	const contextRemoved = units.some((_, k) => !kept.has(k) && texts[k].join('').trim() !== '');
	return { markdown: out, contextRemoved };
}

/** Deux morceaux gardés à recoller sans ligne vide : voisins, ou de la même liste */
function sameBlock(units: readonly MarkdownUnit[], a: number, b: number): boolean {
	if (b === a + 1) return true;
	return units.slice(a, b + 1).every((unit) => unit.listIndent !== undefined);
}

/** Indices des cases présentes dans le markdown préparé */
function markedIndexes(markdown: string): Set<number> {
	return new Set(
		[...markdown.matchAll(PLACEHOLDER), ...markdown.matchAll(TEXT_BLANK)].map((m) => Number(m[1]))
	);
}

/**
 * R1 : la seule case est TOUT le membre de droite d'une égalité (convention
 * expression à une case, ou `$… = ?$`). Rend le membre gauche, sinon `null`.
 */
function wholeRightHandSide(markdown: string, instance: QuestionInstance): string | null {
	// Figures de travail hors compte : jamais une réponse
	const all = instance.blanks ?? [];
	const graded = all.filter((blank) => !isWorkFigureBlank(blank));
	if (graded.length !== 1 || graded[0].type !== 'math') return null;
	const gradedIndex = String(all.indexOf(graded[0]));
	const zones = [...markdown.matchAll(MATH_ZONE)].filter((m) =>
		new RegExp(PLACEHOLDER.source).test(m[1] ?? m[2])
	);
	if (zones.length !== 1) return null;
	const [zone] = zones;
	const match = (zone[1] ?? zone[2]).match(LHS_EQUALS_BLANK);
	if (!match || match[2] !== gradedIndex) return null;
	const lhs = match[1].trim();
	if (lhs === '' || new RegExp(PLACEHOLDER.source).test(lhs) || ANY_RELATION.test(lhs)) {
		return null;
	}
	// Texte après la formule sur sa ligne (`$x = ?$ cm`) : la ligne R1 le perdrait
	const after = markdown.slice((zone.index ?? 0) + zone[0].length).split('\n')[0];
	if (!TRAILING_PUNCTUATION.test(after)) return null;
	return lhs;
}

interface BlankView {
	index: number;
	context: 'math' | 'text';
	graphical: boolean;
	expected: string;
	rulesDecide: boolean;
	/** Réponse de l'élève, neutralisée (R6 + sécurité) ; `null` si la case est vide */
	student: string | null;
	/** Réponse telle que saisie, jamais rendue (jeton d'une case de tableau de signes) */
	typed: string;
	/** Case vide mais commencée (opération posée à trou, E113) : « incomplète » */
	incomplete: boolean;
	status: ValidationStatus | null;
	remarks: string[];
	/** Case « figure » : texte du bloc et réponse brute (la figure la dessine, rien n'est rendu) */
	figure?: { source: string; answer: string };
	/**
	 * Case à construire : son bloc et la valeur posée brute (le plan la redessine, rien
	 * n'est rendu) ; droite à placer : `first`, `cases` pour regrouper ses points
	 */
	build?: { kind: BuildKind; source: string; answer: string; first: number; cases: number };
}

/**
 * Réponse d'une case « droite paramétrique » rendue en système : chaque ligne
 * neutralisée À PART (réponse de l'élève), l'accolade ajoutée ensuite. Ses trois lignes
 * collées (`x=1+2t\\y=2\\…`) ne se rendent pas dans `\textcolor` ; `null` si rien
 * n'est écrit.
 *
 * Bornes de rendu (audit de sécurité de l'outil 64) : mesurées sur la réponse ENTIÈRE,
 * pas ligne par ligne (trois lignes au plafond triplaient la page du professeur) ;
 * au-delà, ou avec un autre nombre de lignes que trois (une 4e ligne serait cachée), la
 * réponse est montrée en texte inerte (son début). `&` rendus inertes : dans `cases`, ils
 * ouvriraient des colonnes.
 */
/** Début montré d'une réponse à plusieurs lignes (paramétrique, résolution) hors bornes */
const MULTILINE_INERT_PREVIEW = 200;

export function parametricStudentLatex(typed: string): string | null {
	const lines = parseParametricAnswer(typed);
	if (lines.every((line) => !line.trim())) return null;
	if (lines.length !== PARAMETRIC_COORDINATES.length || exceedsMathNestingLimits(typed)) {
		return inertStudentPreview(typed);
	}
	const body = PARAMETRIC_COORDINATES.map((name, k) => {
		const safe = neutralizeStudentLatex(lines[k] ?? '').replace(/(?<!\\)&/g, '\\&');
		return `${name}=${safe}`;
	}).join('\\\\');
	return `\\begin{cases}${body}\\end{cases}`;
}

/**
 * Réponse d'une case « résolution » rendue ligne sous ligne (`array`, alignée à
 * gauche) : chaque ligne neutralisée À PART (réponse de l'élève), comme la droite
 * paramétrique. Toute la valeur neutralisée d'un bloc perdait ses `\\` (retirés hors
 * matrice) : `2x=4\\x=2` s'affichait « 2x = 4 = 2 ». `null` si rien n'est écrit.
 *
 * Mêmes bornes que la droite paramétrique : mesurées sur la réponse ENTIÈRE ; au-delà,
 * ou plus de lignes que le juge n'en lit (`RESOLUTION_MAX_LINES`), la réponse est
 * montrée en texte inerte (son début). `&` rendus inertes : ils ouvriraient des colonnes.
 *
 * Plafond cumulé ADMIS : les hauteurs des lignes s'additionnent ; 20 lignes profondes
 * sous la borne de longueur rendent ~97em (une réponse ordinaire : 34em au plus), sans
 * bloquer la page (figé par `simple-correction-resolution.test.ts`).
 */
export function resolutionStudentLatex(typed: string): string | null {
	const lines = parseResolutionAnswer(typed);
	if (lines.length === 0) return null;
	if (lines.length > RESOLUTION_MAX_LINES || exceedsMathNestingLimits(typed)) {
		return inertStudentPreview(typed);
	}
	// Chaque ligne dans un groupe : un `[999em]` en tête de ligne, collé au `\\\\` posé
	// ici, serait lu comme l'espacement du tableau (audit de sécurité : ligne haute de
	// 1 000em, ou remontée par-dessus la page). Sans danger : chaque ligne neutralisée
	// est bien formée (accolades appariées), sinon en texte inerte.
	const body = lines
		.map((line) => `{${neutralizeStudentLatex(line).replace(/(?<!\\)&/g, '\\&')}}`)
		.join('\\\\');
	return `\\begin{array}{l}${body}\\end{array}`;
}

/** Début d'une réponse à plusieurs lignes hors bornes, en texte inerte */
function inertStudentPreview(typed: string): string {
	const ellipsis = typed.length > MULTILINE_INERT_PREVIEW ? '…' : '';
	return String.raw`\text{${escapeStudentText(typed.slice(0, MULTILINE_INERT_PREVIEW))}${ellipsis}}`;
}

/**
 * Opération à placer (outil 119) : le résultat saisi, jamais les décalages de la
 * valeur (`1\,332@0;-2`) ; un nombre mal placé est dit en mots
 */
function operationStudentLatex(typed: string): string {
	const { result, shifts } = readPlacedAnswer(typed);
	if (shifts === null) return neutralizeStudentLatex(typed);
	const misplaced = shifts.some((s) => s !== 0);
	const shown = result === '' ? '' : neutralizeStudentLatex(result);
	if (!misplaced) return shown === '' ? String.raw`\text{(rien calculé)}` : shown;
	const note = String.raw`\text{(nombre mal placé)}`;
	return shown === '' ? note : String.raw`${shown}\ ${note}`;
}

function blankViews(
	instance: QuestionInstance,
	answer: StudentAnswer | undefined,
	verdict: DetailedVerdict | undefined
): BlankView[] {
	const builds = buildCaseBlocks(typeof instance.statement === 'string' ? instance.statement : '');
	return (instance.blanks ?? []).flatMap((blank, index) => {
		// Figure de travail : jamais une réponse, sa ligne à part (`workFigureLines`)
		if (!blank || isWorkFigureBlank(blank)) return [];
		// Case choix : sa réponse (indices) n'est jamais rendue en texte, cf. choiceCaseLines
		const context = blank.type === 'text' || blank.type === 'choice' ? 'text' : 'math';
		const detail = verdict?.blanks[index];
		const value = answer?.values?.[index] ?? blank.prefilled ?? '';
		// Réponse retenue par le validateur (sans « x = » recopié), sinon telle que saisie
		const raw = detail?.answer ?? (context === 'math' ? answer?.latex?.[index] || value : value);
		// Bouton « impossible » enfoncé : montré en texte du bouton, jamais sa marque
		const typed =
			blank.impossibleLabel !== undefined && (isImpossibleAnswer(raw) || isImpossibleAnswer(value))
				? impossibleAnswerLatex(blank.impossibleLabel)
				: raw;
		// Neutralisée : la réponse peut être lue par le professeur (autre utilisateur).
		// Case graphique : réponse montrée en texte (R8)
		const student =
			typed.trim() === ''
				? null
				: blank.answerKind === 'droite-parametrique'
					? parametricStudentLatex(typed)
					: blank.answerKind === 'resolution'
						? resolutionStudentLatex(typed)
						: blank.operation
							? operationStudentLatex(typed)
							: context === 'math' && blank.type !== 'graphical'
								? neutralizeStudentLatex(typed)
								: escapeStudentText(typed);
		return [
			{
				index,
				context,
				graphical: blank.type === 'graphical',
				expected:
					context === 'math'
						? (blank.expectedAnswerLatex ?? blank.expectedAnswer)
						: blank.expectedAnswer,
				rulesDecide: rulesDecide(blank),
				student,
				typed,
				incomplete: student === null && (answer?.incomplete?.includes(index) ?? false),
				status: detail?.status ?? null,
				remarks: detail ? blankRemarks(instance, detail) : [],
				...(blank.construction && {
					figure: { source: blank.construction.source, answer: detail?.answer ?? value }
				}),
				...(blank.construire &&
					builds.has(index) && {
						build: {
							kind: blank.construire,
							source: builds.get(index)!.source,
							answer: value,
							first: builds.get(index)!.first,
							cases: builds.get(index)!.cases
						}
					})
			}
		];
	});
}

/**
 * Remarques d'une case : le message de l'erreur prévue que fait l'élève
 * (chantier `idees-format`, idée 3) en tête, puis celles du validateur (unité,
 * arrondi…) ; sans erreur prévue, celles du validateur, sinon la phrase du type
 * d'erreur deviné (chantier `type-erreur`, PR 3)
 */
function blankRemarks(instance: QuestionInstance, detail: BlankVerdict): string[] {
	const errors = expectedErrorsOf(instance, detail);
	// Case choix : seulement les messages des choix cochés (erreurs prévues : idée 4,
	// outil 124), chacun une fois ; jamais de type deviné sur des numéros de choix
	if (isChoiceBlank(instance.blanks?.[detail.index])) {
		return [...new Set(errors.map((error) => error.message))];
	}
	const expected = errors[0];
	if (expected) {
		// Mauvaise forme (n° 75) : le message de l'erreur prévue REMPLACE celui de la forme
		const requiredForm = instance.blanks?.[detail.index]?.requiredForm;
		const formFeedback =
			detail.status === 'bad_form' && requiredForm
				? judgeRequiredForm(detail.answer, requiredForm, readingOf(instance)).feedback
				: undefined;
		return [
			expected.message,
			...detail.remarks.filter((remark) => remark !== expected.message && remark !== formFeedback)
		];
	}
	if (detail.remarks.length > 0) return detail.remarks;
	const guess = blankErrorGuess(instance, detail);
	return guess ? [errorGuessSentence(guess)] : [];
}

/** Solution montrée : sa réponse juste pour une case `rulesSuffice` (R7), sinon l'attendu */
function solutionFill(view: BlankView, status: ExpectedStatus): ExpectedFill {
	const own = view.rulesDecide && view.status !== null && isAccepted(view.status);
	return {
		index: view.index,
		context: view.context,
		value: own ? (view.student ?? view.expected) : view.expected,
		status
	};
}

/** La solution n'est qu'un exemple : case `rulesSuffice` que l'élève n'a pas réussie */
const isOnlyPossible = (view: BlankView) =>
	view.rulesDecide && (view.status === null || !isAccepted(view.status));

function studentFill(view: BlankView): ExpectedFill {
	return {
		index: view.index,
		context: view.context,
		value: view.student,
		status: toExpectedStatus(view.status ?? 'empty')
	};
}

function remarkLines(views: readonly BlankView[]): SimpleCorrectionLine[] {
	return views.flatMap((v) =>
		v.remarks.map((text) => ({ kind: 'remark' as const, index: v.index, text }))
	);
}

/** R1 avec réponse : comparaison, remarques, solution */
function comparisonLines(lhs: string, view: BlankView): SimpleCorrectionLine[] {
	const status = view.status ?? 'empty';
	const solution: SimpleCorrectionLine = {
		kind: 'solution',
		lhs,
		latex: solutionFill(view, 'solution').value ?? view.expected,
		possible: isOnlyPossible(view)
	};
	if (status === 'empty') return [solution, { kind: 'empty', text: EMPTY_ANSWER_TEXT }];
	const comparison: SimpleCorrectionLine = {
		kind: 'comparison',
		lhs,
		// `≠` seulement quand c'est vrai : une valeur fausse ; une mauvaise forme reste `=`
		relation: status === 'incorrect' ? '≠' : '=',
		answer: studentFill(view)
	};
	if (status === 'correct') return [comparison];
	return [comparison, ...remarkLines([view]), solution];
}

/** Cases choix de l'énoncé rempli (absentes : aucune clé) */
const withChoiceCases = (choiceCases: readonly ExpectedChoiceCase[]) =>
	choiceCases.length > 0 ? { choiceCases: [...choiceCases] } : {};

/**
 * R3 avec réponse : énoncé rempli (cases choix à leur place), puis « Ta réponse »
 * et remarques. « Ta réponse » sans les blocs choix (déjà montrés, cochés de
 * l'élève compris), et absente s'il ne reste aucune case à y remplir.
 */
function statementLines(
	markdown: string,
	views: readonly BlankView[],
	status: ValidationStatus,
	choiceCases: readonly ExpectedChoiceCase[],
	choiceViews: readonly BlankView[] = []
): SimpleCorrectionLine[] {
	if (status === 'correct') {
		return [
			{
				kind: 'filled-statement',
				...blankLinesOf(markdown),
				fills: views.map(studentFill),
				possible: false,
				...withChoiceCases(choiceCases)
			}
		];
	}
	const filled: SimpleCorrectionLine = {
		kind: 'filled-statement',
		...blankLinesOf(markdown),
		fills: views.map((v) => solutionFill(v, 'solution')),
		possible: views.some(isOnlyPossible),
		...withChoiceCases(choiceCases)
	};
	if (status === 'empty') return [filled, { kind: 'empty', text: EMPTY_ANSWER_TEXT }];
	// Case choix : le choix coché se lit dans son bloc, seules ses remarques suivent
	if (views.length === 0) return [filled, ...remarkLines(choiceViews)];
	return [
		filled,
		{ kind: 'your-answer', fills: views.map(studentFill) },
		...remarkLines(views),
		...remarkLines(choiceViews)
	];
}

/** Case « figure » : la figure (tracés de l'élève, bonne droite), ses remarques, « rien répondu » */
function figureLines(
	view: BlankView,
	figure: NonNullable<BlankView['figure']>,
	withAnswer: boolean
): SimpleCorrectionLine[] {
	const status = toExpectedStatus(view.status ?? 'empty');
	const line: SimpleCorrectionLine = {
		kind: 'figure',
		index: view.index,
		source: figure.source,
		answer: withAnswer ? figure.answer : null,
		status: withAnswer ? status : 'solution'
	};
	if (!withAnswer) return [line];
	if (status === 'empty') return [line, { kind: 'empty', text: EMPTY_ANSWER_TEXT }];
	return [line, ...remarkLines([view])];
}

/** Figures de travail : une ligne chacune, après les réponses notées */
function workFigureLines(
	instance: QuestionInstance,
	answer: StudentAnswer | undefined
): SimpleCorrectionLine[] {
	return (instance.blanks ?? []).flatMap((blank, index) =>
		blank?.construction && isWorkFigureBlank(blank)
			? [
					{
						kind: 'work-figure' as const,
						index,
						source: blank.construction.source,
						answer: answer ? (answer.values?.[index] ?? '').trim() : null
					}
				]
			: []
	);
}

/** Case à construire : le plan (construction de l'élève, ou juste), « rien répondu » */
function buildLines(
	view: BlankView,
	build: NonNullable<BlankView['build']>,
	withAnswer: boolean
): SimpleCorrectionLine[] {
	const status = toExpectedStatus(view.status ?? 'empty');
	const answered = withAnswer && status !== 'empty' && build.answer.trim() !== '';
	const line: SimpleCorrectionLine = {
		kind: 'build',
		index: view.index,
		buildKind: build.kind,
		source: build.source,
		answer: answered ? build.answer : null,
		status: answered ? status : 'solution',
		// Programme tortue ou de calcul : la réponse attendue porte le programme de référence (le
		// bloc d'un énoncé masqué ne le dit plus, `attendu: ?`) ; robot : la scène et un code juste ;
		// labyrinthe : la grille et le bon chemin ; grille à rayer : les nombres et la solution ;
		// grille à traverser : la grille et le bon chemin
		...((build.kind === 'tortue' ||
			build.kind === 'calcul' ||
			build.kind === 'robot' ||
			build.kind === 'labyrinthe' ||
			build.kind === 'rayer' ||
			build.kind === 'traverser' ||
			build.kind === 'yohaku' ||
			build.kind === 'tableur' ||
			build.kind === 'echiquier' ||
			build.kind === 'motif' ||
			build.kind === 'python' ||
			build.kind === 'schema-barres') && {
			expected: [view.expected]
		})
	};
	// Propre à la case : une autre case de l'énoncé peut avoir sa réponse
	if (withAnswer && status === 'empty') {
		const text = emptyBuildText(build.kind, build.source);
		return [line, { kind: 'empty', text }];
	}
	return [line];
}

/**
 * Droite à placer à plusieurs points (diagramme à plusieurs barres) : une seule
 * figure, la réponse de chaque point (barre) ; juste quand tous le sont, « rien
 * placé » (« rien posé ») quand aucun ne l'est
 */
function placeLines(
	first: BlankView,
	build: NonNullable<BlankView['build']>,
	points: BlankView[],
	withAnswer: boolean
): SimpleCorrectionLine[] {
	const statuses = points.map((p) => toExpectedStatus(p.status ?? 'empty'));
	const answers = points.map((p, k) => ({
		answer: p.build?.answer.trim() ?? '',
		status: statuses[k]
	}));
	const answered = withAnswer && answers.some((a) => a.answer !== '');
	const allAccepted = statuses.every((s) => s === 'correct' || s === 'unoptimal');
	const line: SimpleCorrectionLine = {
		kind: 'build',
		index: first.index,
		buildKind: build.kind,
		source: build.source,
		answer: answered ? answers.map((a) => a.answer).join(' ; ') : null,
		status: answered ? (allAccepted ? 'correct' : 'incorrect') : 'solution',
		...(answered && { answers }),
		// Schéma à compléter : l'énoncé masqué d'une évaluation ne dit plus les nombres (`??`)
		...((build.kind === 'ranger' ||
			build.kind === 'associer' ||
			build.kind === 'trous' ||
			build.kind === 'tableur' ||
			build.kind === 'schema-barres') && {
			expected: points.map((p) => p.expected)
		})
	};
	if (withAnswer && !answered) {
		const text = emptyBuildText(build.kind, build.source);
		return [line, { kind: 'empty', text }];
	}
	return [line];
}

/** Jetons d'un signe, d'une marque ou d'une flèche, montrés tels quels (le rendu les dessine) */
const SIGN_TOKENS = new Set(['+', '-', 'z', '||', 'rien', '↗', '↘']);

/** Réponse de l'élève dans une cellule : jeton connu, sinon texte neutralisé */
function signCellStudent(view: BlankView, blank: InstanceBlank): string | null {
	if (view.student === null) return null;
	if (!isSignTableCell(blank)) return view.student;
	const token = signCellToken(view.typed);
	return SIGN_TOKENS.has(token) ? token : view.student;
}

/**
 * Tableau de signes à compléter : le tableau, ses cellules (réponse de l'élève,
 * statut, bonne valeur), puis les remarques de ses cases ; juste quand toutes le
 * sont ; aucune cellule remplie : le tableau juste et « rien rempli », sans verdict
 * (comme une case à construire laissée vide). Une cellule sans case de tableau
 * (instance inattendue) : les réponses attendues seules (R10).
 */
function signTableLines(
	instance: QuestionInstance,
	table: SignTableBlock,
	cells: readonly BlankView[],
	withAnswer: boolean
): SimpleCorrectionLine[] {
	const blanks = cells.map((view) => instance.blanks?.[view.index]);
	if (cells.length !== table.cases || blanks.some((blank) => !blank?.cellule)) {
		return cells.map((view) => expectedOnlyLine(view, withAnswer));
	}
	const expectedCells: ExpectedSignCell[] = cells.map((view, k) => {
		const blank = blanks[k]!;
		return {
			index: view.index,
			cellule: blank.cellule!,
			expected: blank.expectedAnswer,
			student: withAnswer ? signCellStudent(view, blank) : null,
			status: withAnswer ? toExpectedStatus(view.status ?? 'empty') : 'solution'
		};
	});
	const nothingFilled = expectedCells.every((c) => c.student === null);
	const allCorrect = expectedCells.every((c) => c.status === 'correct');
	const allAccepted = expectedCells.every(
		(c) => c.status === 'correct' || c.status === 'unoptimal'
	);
	let status: ExpectedStatus = 'solution';
	if (withAnswer && !nothingFilled) {
		status = allCorrect ? 'correct' : allAccepted ? 'unoptimal' : 'incorrect';
	}
	const line: SimpleCorrectionLine = {
		kind: 'sign-table',
		index: table.first,
		source: table.source,
		cells: expectedCells,
		status
	};
	if (withAnswer && nothingFilled) return [line, { kind: 'empty', text: EMPTY_SIGN_TABLE_TEXT }];
	return [line, ...(withAnswer ? remarkLines(cells) : [])];
}

/** Réponse d'une case commencée mais incomplète (E113, David, 2026-12-19) */
export const INCOMPLETE_ANSWER_TEXT = 'incomplète';

/**
 * Case hors du texte de l'énoncé (opération posée, case graphique…) : la réponse
 * attendue, puis « Ta réponse : … » ; laissée vide, « Tu n'as rien répondu. » à la
 * place, comme les autres cases (E113)
 */
function expectedOnlyLines(view: BlankView, withAnswer: boolean): SimpleCorrectionLine[] {
	const line = expectedOnlyLine(view, withAnswer && (view.student !== null || view.incomplete));
	if (!withAnswer || view.student !== null || view.incomplete) return [line];
	return [line, { kind: 'empty', text: EMPTY_ANSWER_TEXT }];
}

function expectedOnlyLine(view: BlankView, withAnswer: boolean): SimpleCorrectionLine {
	return {
		kind: 'expected-only',
		index: view.index,
		context: view.context,
		value: view.expected,
		// R7 : la réponse montrée n'est qu'un exemple (case `rulesSuffice` non réussie)
		possible: isOnlyPossible(view),
		...(withAnswer && {
			studentAnswer: view.incomplete ? INCOMPLETE_ANSWER_TEXT : (view.student ?? ''),
			studentContext:
				view.context === 'math' && !view.graphical && !view.incomplete ? 'math' : 'text',
			studentStatus: toExpectedStatus(view.status ?? 'empty')
		})
	};
}

/**
 * Case « choix » : ses choix avec les statuts du QCM, ordre AFFICHÉ, réponse de
 * l'élève lue dans la case (indices d'origine). Rien coché : bons choix encadrés.
 */
function choiceCaseOf(
	instance: QuestionInstance,
	index: number,
	verdict: DetailedVerdict | undefined
): ExpectedChoiceCase | null {
	const blank = instance.blanks?.[index];
	if (!isChoiceBlank(blank)) return null;
	const { choices, order, multiple } = blank.choice;
	const correct = new Set(correctChoiceIndexesOf(blank));
	const answer = verdict?.blanks[index]?.answer ?? '';
	const checked = new Set(parseChoiceAnswer(answer, choices.length) ?? []);
	const nothingChecked = checked.size === 0;
	return {
		index,
		multiple,
		choices: order.flatMap((originalIndex) => {
			const content = choices[originalIndex];
			if (content === undefined) return [];
			const isCorrect = correct.has(originalIndex);
			const isChecked = checked.has(originalIndex);
			let status: ExpectedStatus = isCorrect ? 'solution' : 'neutral';
			if (verdict && !nothingChecked) {
				if (isChecked) status = isCorrect ? 'correct' : 'incorrect';
				// Bon choix oublié : ambre à plusieurs réponses (R5), encadré sinon
				else if (isCorrect && multiple) status = 'unoptimal';
			}
			return [{ originalIndex, content, checked: isChecked, isCorrect, status }];
		})
	};
}

/** Cases des blocs ```choix présents dans le markdown (`case: N`) */
function choiceBlockIndexes(markdown: string): Set<number> {
	const indexes = new Set<number>();
	replaceChoiceBlocks(markdown, (block) => {
		if (block.caseIndex !== undefined) indexes.add(block.caseIndex);
		return '';
	});
	return indexes;
}

function build(
	instance: QuestionInstance,
	answer: StudentAnswer | undefined,
	given: DetailedVerdict | undefined
): SimpleCorrection {
	const result = singleEmptyLine(buildAnswers(instance, answer, given));
	const work = workFigureLines(instance, answer);
	return work.length === 0 ? result : { ...result, lines: [...result.lines, ...work] };
}

/**
 * Rien répondu du tout : « Tu n'as rien répondu. » une seule fois, à la fin (énoncé
 * et cases hors du texte le diraient chacun) ; une réponse en partie : une par case
 */
function singleEmptyLine(result: SimpleCorrection): SimpleCorrection {
	if (result.status !== 'empty') return result;
	const isEmptyAnswer = (l: SimpleCorrectionLine) =>
		l.kind === 'empty' && l.text === EMPTY_ANSWER_TEXT;
	const count = result.lines.filter(isEmptyAnswer).length;
	if (count < 2) return result;
	const lines = result.lines.filter((l) => !isEmptyAnswer(l));
	return { ...result, lines: [...lines, { kind: 'empty', text: EMPTY_ANSWER_TEXT }] };
}

/**
 * L'énoncé en morceaux, dans l'ordre : le texte entre les tableaux (sans les lignes
 * vides en bord), et chaque tableau à compléter à sa place
 */
function statementPieces(
	markdown: string,
	tables: readonly SignTableBlock[]
): (string | SignTableBlock)[] {
	const lines = markdown.split('\n');
	const pieces: (string | SignTableBlock)[] = [];
	let from = 0;
	const pushText = (to: number) => {
		const text = lines.slice(from, to).join('\n').trim();
		if (text !== '') pieces.push(text);
	};
	for (const table of [...tables].sort((a, b) => a.startIndex - b.startIndex)) {
		pushText(table.startIndex);
		pieces.push(table);
		from = table.endIndex + 1;
	}
	pushText(lines.length);
	return pieces;
}

/** Statut d'un morceau d'énoncé, d'après ses cases : juste, vide ou faux */
function pieceStatus(statuses: readonly ValidationStatus[]): ValidationStatus {
	if (statuses.every((s) => s === 'correct')) return 'correct';
	if (statuses.every((s) => s === 'empty')) return 'empty';
	return 'incorrect';
}

/** Résultat attendu des cases notées (les figures de travail viennent après, cf. `build`) */
function buildAnswers(
	instance: QuestionInstance,
	answer: StudentAnswer | undefined,
	given: DetailedVerdict | undefined
): SimpleCorrection {
	const type = getQuestionType(instance);
	if (type === 'course_card') return { status: null, lines: [] };
	const verdict = given ?? (answer ? validateAnswerDetailed(instance, answer) : undefined);
	const status = verdict?.status ?? null;

	const statement = typeof instance.statement === 'string' ? instance.statement : '';
	// Case « figure » : hors de l'énoncé rempli, sa figure est dans sa ligne. Case
	// « choix » : son bloc reste À SA PLACE dans l'énoncé rempli (`choiceCases`)
	// Tableau de signes à compléter : hors de l'énoncé rempli, il est dans sa ligne,
	// À SA PLACE parmi les morceaux de l'énoncé (« En déduire… » vient après lui)
	const withTables = prepareStatement(withoutBuildCases(withoutFigureCases(statement)), instance);
	const markdown = withoutSignTableCases(withTables);
	const tables = signTableBlocks(withTables);
	const tableOf = (v: BlankView) =>
		tables.find((t) => v.index >= t.first && v.index < t.first + t.cases);
	const marked = markedIndexes(markdown);
	const choiceBlocks = choiceBlockIndexes(markdown);
	const views = blankViews(instance, answer, verdict);
	const isChoiceView = (v: BlankView) => isChoiceBlank(instance.blanks?.[v.index]);
	const choiceViews = views.filter((v) => isChoiceView(v) && choiceBlocks.has(v.index));
	const inStatement = views.filter((v) => !v.graphical && !isChoiceView(v) && marked.has(v.index));
	// R8 / R10 : case graphique, ou case introuvable dans l'énoncé
	const outside = views.filter(
		(v) => !inStatement.includes(v) && !choiceViews.includes(v) && !tableOf(v)
	);
	// La figure avant l'énoncé rempli, comme dans l'énoncé (CP-058 : la droite, puis « oui »)
	const figures = outside.flatMap((v) =>
		v.figure ? figureLines(v, v.figure, verdict !== undefined) : []
	);
	// Case à construire : son plan, comme une figure, mais APRÈS l'énoncé rempli : la
	// phrase qui le demande (« Paie le ballon à 35 €. ») vient d'abord
	const builds = outside.flatMap((v) => {
		if (!v.build) return [];
		if (v.build.cases === 1) return buildLines(v, v.build, verdict !== undefined);
		// Droite à plusieurs points, diagramme à plusieurs barres : UNE figure, à la
		// place de sa première case
		if (v.index !== v.build.first) return [];
		const points = outside.filter(
			(other) => other.build?.first === v.build!.first && other.build.kind === v.build!.kind
		);
		return placeLines(v, v.build, points, verdict !== undefined);
	});
	const tableLinesOf = (table: SignTableBlock) =>
		signTableLines(
			instance,
			table,
			views.filter((v) => tableOf(v) === table),
			verdict !== undefined
		);
	const apart = [
		...builds,
		...outside.flatMap((v) =>
			v.figure || v.build ? [] : expectedOnlyLines(v, verdict !== undefined)
		)
	];
	const choiceCases = choiceViews.flatMap((v) => choiceCaseOf(instance, v.index, verdict) ?? []);

	if (inStatement.length === 0 && choiceCases.length === 0) {
		// Tableau seul : la consigne est montrée à part (`showsInstructionOnly`)
		return { status, lines: [...figures, ...tables.flatMap(tableLinesOf), ...apart] };
	}

	// Tableau ET autres cases : l'énoncé rempli découpé autour de chaque tableau
	if (tables.length > 0) {
		// Morceau sans case (« En déduire… ») : retiré comme toute ligne sans case
		let droppedPiece = false;
		const ordered = statementPieces(withTables, tables).flatMap((piece) => {
			if (typeof piece !== 'string') return tableLinesOf(piece);
			const pieceMarked = markedIndexes(piece);
			const pieceChoices = choiceBlockIndexes(piece);
			const pieceViews = inStatement.filter((v) => pieceMarked.has(v.index));
			const pieceChoiceCases = choiceCases.filter((c) => pieceChoices.has(c.index));
			if (pieceMarked.size === 0 && pieceChoices.size === 0) {
				droppedPiece = true;
				return [];
			}
			if (!verdict || status === null) {
				const filled: SimpleCorrectionLine = {
					kind: 'filled-statement',
					...blankLinesOf(piece),
					fills: pieceViews.map((v) => solutionFill(v, 'solution')),
					possible: pieceViews.some((v) => v.rulesDecide),
					...withChoiceCases(pieceChoiceCases)
				};
				return [filled];
			}
			const judged = [...pieceViews, ...choiceViews.filter((v) => pieceChoices.has(v.index))].map(
				(v) => v.status ?? 'empty'
			);
			return statementLines(
				piece,
				pieceViews,
				pieceStatus(judged),
				pieceChoiceCases,
				choiceViews.filter((v) => pieceChoices.has(v.index))
			);
		});
		// Un morceau retiré : chaque énoncé rempli le dit (l'énoncé est à montrer ailleurs)
		const flagged = ordered.map((l) =>
			droppedPiece && l.kind === 'filled-statement' ? { ...l, contextRemoved: true } : l
		);
		return { status, lines: [...figures, ...flagged, ...apart] };
	}

	const lhs = wholeRightHandSide(markdown, instance);

	// R9 : sans réponse, l'énoncé rempli seul ; calcul R1 : la solution
	// `3 + 5 = 8` encadrée, comme la ligne de solution d'une réponse vide (lot 3)
	if (!verdict || status === null) {
		if (lhs !== null && inStatement.length === 1) {
			const [view] = inStatement;
			const solution: SimpleCorrectionLine = {
				kind: 'solution',
				lhs,
				latex: view.expected,
				possible: view.rulesDecide
			};
			return { status, lines: [...figures, solution, ...apart] };
		}
		const filled: SimpleCorrectionLine = {
			kind: 'filled-statement',
			...blankLinesOf(markdown),
			fills: inStatement.map((v) => solutionFill(v, 'solution')),
			possible: inStatement.some((v) => v.rulesDecide),
			...withChoiceCases(choiceCases)
		};
		return { status, lines: [...figures, filled, ...apart] };
	}

	const main =
		lhs !== null && inStatement.length === 1
			? comparisonLines(lhs, inStatement[0])
			: statementLines(markdown, inStatement, status, choiceCases, choiceViews);
	return { status, lines: [...figures, ...main, ...apart] };
}

/**
 * Résultat attendu d'une instance (R1-R10).
 *
 * @param instance - Instance générée
 * @param answer - Réponse de l'élève ; absente → énoncé rempli seul, ou solution
 *   `3 + 5 = 8` d'un calcul R1 (R9)
 * @param verdict - Verdict déjà calculé (`validateAnswerDetailed`), pour ne pas
 *   valider deux fois ; recalculé depuis `answer` sinon
 */
export function buildSimpleCorrection(
	instance: QuestionInstance,
	answer?: StudentAnswer,
	verdict?: DetailedVerdict
): SimpleCorrection {
	try {
		return build(instance, answer, verdict);
	} catch {
		// R10 : jamais d'exception ; au pire, les réponses attendues seules
		try {
			const lines = blankViews(instance, undefined, undefined).map((v) =>
				expectedOnlyLine(v, false)
			);
			return { status: verdict?.status ?? null, lines };
		} catch {
			return { status: null, lines: [] };
		}
	}
}
