<!--
	Fill-in-Blanks Input Component
	===============================

	Renders a statement with fill-in-the-blank inputs using unified AST parsing.
	Supports:
	- Text blanks ({{blank:N}}) via BlankInput
	- Math blanks (\placeholder[N]{}) via MathPrompt
	- Blanks inside table cells (same components, rendered inside TableNode)
	- Expression convention (expressionName + answerFormat)
	- Case « choix » (bloc ```choix) : MultipleChoiceInput à l'endroit du bloc ; valeur
	  de la case = indices d'origine cochés (`formatChoiceAnswer`, « 0;2 »)
	- Tableau de signes à compléter (```variation à `?`) : une case par cellule cachée,
	  valeur de x = petite case MathLive, signe / marque = SignCellPicker
	- Validation state display (correct/incorrect)

	Architecture:
	1. Parse statement → AST (parseMarkdown)
	2. Augment expression nodes (append ` = answerFormat`)
	3. Render AST using existing node components (ParagraphNode, MathPrompt, MathBlock)
	4. Bridge InputState[] ↔ values[]/valuesLatex[] for parent

	Props:
	- statement: ResolvedMarkdown - Resolved statement with \placeholder[N]{} and {{blank:N}}
	- blanks: InstanceBlank[] - Blank definitions with type, expectedAnswer, prefilled, etc.
	- expressions: Expression metadata for expression convention
	- values: Bindable array of user answers (LaTeX for math, text for text)
	- valuesLatex: Bindable array of LaTeX values (for math blanks, empty for text)
	- disabled: Whether inputs are disabled
	- validationResults: Per-blank validation state
	- unoptimalResults: Per-blank « juste mais perfectible » (ambre)
	- blankFeedback: Per-blank message after validation (« Blanc 2 : … »)
	- onSubmit: Callback when Enter is pressed in a blank and every blank is filled
	  (otherwise Enter puts the cursor in the first empty blank)
-->

<script lang="ts">
	import '#lib/utils/mathlive-styles.ts';
	import { parseMarkdown } from '#lib/ubumark/index.ts';
	import { withoutFinalBlanks } from './recto-sans-case-finale.ts';
	import { lexiconRuntime, loadLexiconRuntime } from '#lib/dictionary/runtime-store.svelte.ts';
	import { readLexicon } from '#lib/components/markdown/lexicon-context.ts';
	import type { ResolvedMarkdown } from '#lib/ubumark/index.ts';
	import type { GradeLevel, InstanceBlank, QuestionInstance } from '#lib/questions/types.ts';
	import type { MathfieldElement } from 'mathlive';
	import {
		hasPrompts,
		expressionToFlashLatex,
		expressionToLatex,
		replacePromptsWithValues,
		replacePromptsWithPrefilled
	} from '#lib/components/markdown/utils/math-utils.ts';
	import { toFrenchDecimal } from '#lib/utils/french-math.ts';
	import { operationCaseCount } from '#lib/ubumark/utils/operation-division-answer.ts';
	import { barsCaseCount } from '#lib/ubumark/utils/barres-placer.ts';
	import { boxPlotCaseCount } from '#lib/ubumark/utils/boxplot-placer.ts';
	import { buildUnitsKeyboardLayout, unitKeysFor } from '#lib/questions/units/keyboard-units.ts';
	import { withoutDurationWordShortcuts } from '#lib/questions/units/composite-duration.ts';
	import { buildIntervalsKeyboardLayout } from '#lib/questions/intervals/keyboard-intervals.ts';
	import { buildVectorsKeyboardLayout } from '#lib/questions/vectors/keyboard-vectors.ts';
	import { buildMatricesKeyboardLayout } from '#lib/questions/matrices/keyboard-matrices.ts';
	import {
		buildCombinatoricsKeyboardLayout,
		hasCombinatoricsKeyboard
	} from '#lib/questions/combinatorics/keyboard-combinatorics.ts';
	import type { BlockNode, InlineNode, TableCellNode } from '#lib/ubumark/index.ts';
	import type { Snippet } from 'svelte';
	import type { GenericFunctionConfig } from '#lib/mathAST/index.ts';
	import type { CapitalPairs } from '#lib/mathAST/parser/types.ts';

	// Node components (reuse from MarkdownRenderer)
	import ParagraphNode from '#lib/components/markdown/nodes/ParagraphNode.svelte';
	import MathBlock from '#lib/components/markdown/nodes/MathBlock.svelte';
	import { IMPOSSIBLE_ANSWER, isImpossibleAnswer } from '#lib/questions/impossible-answer.ts';
	import MathPrompt from '#lib/components/markdown/nodes/MathPrompt.svelte';
	import HeadingNode from '#lib/components/markdown/nodes/HeadingNode.svelte';
	import StaticBlockNode from '#lib/components/markdown/nodes/StaticBlockNode.svelte';
	import TableNode from '#lib/components/markdown/nodes/TableNode.svelte';
	import ImageDisplay from '#lib/components/markdown/nodes/ImageDisplay.svelte';
	import Operation from '#lib/components/markdown/nodes/Operation.svelte';
	import Collection from '#lib/components/markdown/nodes/Collection.svelte';
	import NumberLine from '#lib/components/markdown/nodes/NumberLine.svelte';
	import Courbe from '#lib/components/markdown/nodes/Courbe.svelte';
	import HorlogePlacer from '#lib/components/markdown/nodes/HorlogePlacer.svelte';
	import TrigPlacer from '#lib/components/markdown/nodes/TrigPlacer.svelte';
	import BarresPlacer from '#lib/components/markdown/nodes/BarresPlacer.svelte';
	import BoxPlotPlacer from '#lib/components/markdown/nodes/BoxPlotPlacer.svelte';
	import RangerPlacer from '#lib/components/markdown/nodes/RangerPlacer.svelte';
	import AssocierPlacer from '#lib/components/markdown/nodes/AssocierPlacer.svelte';
	import TrousEtiquettes from '#lib/components/markdown/nodes/TrousEtiquettes.svelte';
	import TortueProgramme from '#lib/components/markdown/nodes/TortueProgramme.svelte';
	import RobotCode from '#lib/components/markdown/nodes/RobotCode.svelte';
	import Labyrinthe from '#lib/components/markdown/nodes/Labyrinthe.svelte';
	import Rayer from '#lib/components/markdown/nodes/Rayer.svelte';
	import Traverser from '#lib/components/markdown/nodes/Traverser.svelte';
	import Yohaku from '#lib/components/markdown/nodes/Yohaku.svelte';
	import Tableur from '#lib/components/markdown/nodes/Tableur.svelte';
	import Echiquier from '#lib/components/markdown/nodes/Echiquier.svelte';
	import Motif from '#lib/components/markdown/nodes/Motif.svelte';
	import CalculProgramme from '#lib/components/markdown/nodes/CalculProgramme.svelte';
	import PythonCaseInput from './PythonCaseInput.svelte';
	import PartageColorier from '#lib/components/markdown/nodes/PartageColorier.svelte';
	import CubesGeste from '#lib/components/markdown/nodes/CubesGeste.svelte';
	import PatronGeste from '#lib/components/markdown/nodes/PatronGeste.svelte';
	import SolideGeste from '#lib/components/markdown/nodes/SolideGeste.svelte';
	import Monnaie from '#lib/components/markdown/nodes/Monnaie.svelte';
	import BuildAnswer from '#lib/components/questions/BuildAnswer.svelte';
	import FigureBlock from '#lib/components/markdown/nodes/FigureBlock.svelte';
	import ChoiceBlock from '#lib/components/markdown/nodes/ChoiceBlock.svelte';
	import VariationTable from '#lib/components/markdown/nodes/VariationTable.svelte';
	import SchemaBarres from '#lib/components/markdown/nodes/SchemaBarres.svelte';
	import type { SchemaBarresNode } from '#lib/ubumark/types/schema-barres.ts';
	import SignCellPicker from './SignCellPicker.svelte';
	import ResolutionInput from './ResolutionInput.svelte';
	import ParametricLineInput from './ParametricLineInput.svelte';
	import type { HiddenCell, VariationTableNode } from '#lib/ubumark/types/variation-table.ts';
	import MultipleChoiceInput from './MultipleChoiceInput.svelte';
	import type { ChoiceNode } from '#lib/ubumark/types/choix.ts';
	import {
		correctChoiceIndexesOf,
		formatChoiceAnswer,
		parseChoiceAnswer
	} from '#lib/questions/choice-case.ts';
	import InlineMarkdown from '#lib/components/markdown/InlineMarkdown.svelte';
	import {
		provideCapitalPairs,
		readCapitalPairs
	} from '#lib/components/markdown/content-capital-pairs.ts';
	import { readDigitGrouping } from '#lib/components/markdown/content-digit-grouping.ts';
	import {
		isIncompleteRepresentation,
		isLineToRepresentBlank
	} from '#lib/ubumark/utils/number-line-representer.ts';

	// Utility functions
	import {
		augmentASTForExpressions,
		buildInputStates,
		buildInputStatesForCorrection,
		applyValidationToInputStates,
		cellHasBlanks,
		inlineNodesHaveBlanks,
		tableCellInlineNodes,
		tableHasBlanks
	} from './fill-blanks-utils';

	interface Props {
		/** Statement as resolved markdown (with \placeholder[N]{} and {{blank:N}}) */
		statement: ResolvedMarkdown;
		/** Blank definitions from the instance */
		blanks: InstanceBlank[];
		/** Expression metadata for expression convention */
		expressions?: QuestionInstance['expressions'];
		/** User answers: LaTeX for math blanks, text for text blanks */
		values?: string[];
		/** LaTeX values for math blanks (empty string for text blanks) */
		valuesLatex?: string[];
		/** Cases commencées mais incomplètes (opération posée à trou, E113), pour le verso */
		incompleteCases?: number[];
		/** Whether inputs are disabled */
		disabled?: boolean;
		/** Flash mode: show blanks as static placeholders instead of inputs */
		flashMode?: boolean;
		/** Show correct answers in blanks (correction mode) */
		showCorrectAnswers?: boolean;
		/** Only show paragraphs/blocks that contain blanks (for correction display) */
		onlyBlanks?: boolean;
		/** Per-blank validation: true=correct, false=incorrect, null=not validated */
		validationResults?: (boolean | null)[];
		/** Case juste mais perfectible (ambre), seulement avec `validationResults[i] === true` */
		unoptimalResults?: boolean[];
		/**
		 * Message propre à chaque trou après correction (index = index du trou),
		 * cf. ValidationResult.blankFeedback. Ne rien passer = aucun message affiché.
		 */
		blankFeedback?: (string | undefined)[];
		/** Entrée dans une case, toutes les cases remplies (sinon : curseur dans la première vide) */
		onSubmit?: () => void;
		/** LaTeX to insert when Space is pressed in math mode */
		mathModeSpace?: string;
		/** Sens de `AB` de l'instance : en mode longueur, raccourcis `AA`, `RR`… coupés (Q-N) */
		capitalPairs?: CapitalPairs;
		/**
		 * Touches de l'onglet « Unités » fournies par l'appelant. Évaluation : le
		 * navigateur n'a pas la réponse attendue pour les déduire (le serveur les
		 * calcule, cf. `public-question.ts`).
		 */
		unitKeys?: string[];
		/** Fonctions déclarées par le modèle (`P(x)`), pour les formules `~…~` ; absent : défauts */
		genericFunctions?: GenericFunctionConfig;
		/** Niveaux de la carte : Terminale → onglet « n! » (factorielle, coefficient binomial) */
		grades?: readonly GradeLevel[];
		/**
		 * Séries (Contrôle blanc, Course aux nombres, Saisie) : chaque paragraphe qui
		 * porte une case est centré sous l'énoncé (panier-test-ux, décision 5) ;
		 * ailleurs, aligné au début
		 */
		centerBlanks?: boolean;
	}

	let {
		statement,
		blanks,
		expressions,
		values = $bindable([]),
		valuesLatex = $bindable([]),
		incompleteCases = $bindable([]),
		disabled = false,
		flashMode = false,
		centerBlanks = false,
		showCorrectAnswers = false,
		onlyBlanks = false,
		validationResults = [],
		unoptimalResults = [],
		blankFeedback = [],
		onSubmit,
		mathModeSpace,
		capitalPairs,
		unitKeys: providedUnitKeys,
		genericFunctions,
		grades = []
	}: Props = $props();

	// Sens de `AB` pour les formules de l'énoncé rendues sous ce champ (lot 5)
	const parentCapitalPairs = readCapitalPairs();
	provideCapitalPairs(() => capitalPairs);
	/** Sens qui repère les cases : la prop, sinon celui de la carte (`~A'B'=?~`) */
	const blanksCapitalPairs = () => capitalPairs ?? parentCapitalPairs();
	// Seuil des espaces de groupement de la question, posé par sa carte (« Espaces dès 4 chiffres »)
	const digitGrouping = readDigitGrouping();
	const digitGroupingOptions = () => {
		const minDigits = digitGrouping();
		return minDigits === undefined ? {} : { minDigits };
	};

	// When showing correct answers, force disabled
	let effectiveDisabled = $derived(disabled || showCorrectAnswers);

	/** Check if a block node contains blanks or math prompts */
	function nodeHasBlanks(node: BlockNode): boolean {
		if (node.type === 'paragraph') {
			return inlineNodesHaveBlanks(node.children, blanksCapitalPairs());
		}
		if (node.type === 'table') {
			return tableHasBlanks(node, blanksCapitalPairs());
		}
		if (node.type === 'math-block') {
			return (
				!!node.expressionName || hasPrompts(node.expression, node.syntax, blanksCapitalPairs())
			);
		}
		if (node.type === 'operation') return node.caseIndex !== undefined;
		if (node.type === 'collection') return node.caseIndex !== undefined;
		if (node.type === 'number-line') return node.caseIndex !== undefined;
		if (node.type === 'horloge') return node.caseIndex !== undefined;
		if (node.type === 'courbe') return node.caseIndex !== undefined;
		if (node.type === 'trig-circle') return node.caseIndex !== undefined;
		if (node.type === 'partage') return node.caseIndex !== undefined;
		if (node.type === 'espace') return node.caseIndex !== undefined;
		if (node.type === 'stat-chart') return node.caseIndex !== undefined;
		if (node.type === 'monnaie') return node.caseIndex !== undefined;
		if (node.type === 'figure') return node.construction?.caseIndex !== undefined;
		if (node.type === 'choice') return node.caseIndex !== undefined;
		if (node.type === 'ranger') return node.caseIndex !== undefined;
		if (node.type === 'associer') return node.caseIndex !== undefined;
		if (node.type === 'trous') return node.caseIndex !== undefined;
		if (node.type === 'tortue') return node.caseIndex !== undefined;
		if (node.type === 'calcul') return node.caseIndex !== undefined;
		if (node.type === 'robot') return node.caseIndex !== undefined;
		if (node.type === 'labyrinthe') return node.caseIndex !== undefined;
		if (node.type === 'rayer') return node.caseIndex !== undefined;
		if (node.type === 'traverser') return node.caseIndex !== undefined;
		if (node.type === 'yohaku') return node.caseIndex !== undefined;
		if (node.type === 'tableur') return node.caseIndex !== undefined;
		if (node.type === 'echiquier') return node.caseIndex !== undefined;
		if (node.type === 'motif') return node.caseIndex !== undefined;
		if (node.type === 'python-a-ecrire') return node.caseIndex !== undefined;
		if (node.type === 'variation-table') return isTableToFill(node);
		if (node.type === 'schema-barres') return isSchemaToFill(node);
		return false;
	}

	/** Schéma en barres à compléter : des nombres cachés et leur première case posée */
	function isSchemaToFill(node: SchemaBarresNode): node is SchemaBarresNode & {
		caseIndex: number;
	} {
		return node.caseIndex !== undefined && (node.spec?.cases.length ?? 0) > 0;
	}

	/** Tableau de signes à compléter : des cellules cachées et leur première case posée */
	function isTableToFill(node: VariationTableNode): node is VariationTableNode & {
		caseIndex: number;
	} {
		return node.caseIndex !== undefined && (node.cases?.length ?? 0) > 0;
	}

	/** Filter paragraph children to only keep sentences containing blanks */
	function filterSentencesForBlanks(children: InlineNode[]): InlineNode[] {
		const sentences: InlineNode[][] = [[]];

		for (const child of children) {
			if (child.type !== 'text') {
				sentences[sentences.length - 1].push(child);
				continue;
			}

			// Split text at sentence boundaries: ". " followed by uppercase letter
			const parts = child.content.split(/(?<=\.\s)(?=[A-ZÀ-ÿ])/);

			for (let j = 0; j < parts.length; j++) {
				if (j > 0) {
					sentences.push([]);
				}
				if (parts[j]) {
					sentences[sentences.length - 1].push({ ...child, content: parts[j] });
				}
			}
		}

		// Keep only sentences containing blanks or math prompts
		return sentences
			.filter((sentence) =>
				sentence.some(
					(node) =>
						node.type === 'blank' ||
						(node.type === 'math-inline' &&
							hasPrompts(node.expression, node.syntax, blanksCapitalPairs()))
				)
			)
			.flat();
	}

	// Mots cliquables : repérés au niveau de lecture posé par le cadre de la question
	// (le dictionnaire est chargé au premier besoin)
	const lexicon = readLexicon();
	$effect(() => {
		if (lexicon()) loadLexiconRuntime();
	});

	// Parse statement to AST and augment expression nodes
	// In flash mode, skip augmentation (no "= ?" appended to expressions)
	// Recto sans saisie : la case finale (`x = ?`, `3+4=?`) ne sert qu'à taper, on la retire
	let structuredAST = $derived.by(() => {
		const ast = parseMarkdown(statement);
		if (flashMode) {
			if (showCorrectAnswers) return ast;
			const prefilled = new Set(blanks.flatMap((blank, index) => (blank.prefilled ? [index] : [])));
			return withoutFinalBlanks(ast, prefilled);
		}
		const augmented = augmentASTForExpressions(ast, expressions, blanksCapitalPairs());
		if (onlyBlanks) {
			const blanksOnly = augmented.children.filter(nodeHasBlanks);
			return {
				type: 'document' as const,
				children: blanksOnly.map((block) =>
					block.type === 'paragraph'
						? { ...block, children: filterSentencesForBlanks(block.children) }
						: block
				)
			};
		}
		return augmented;
	});

	// Mots repérés en dernier : les positions portent sur le texte affiché (après le
	// découpage en phrases de `onlyBlanks`)
	let augmentedAST = $derived.by(() => {
		const reading = lexicon();
		const runtime = lexiconRuntime();
		return reading && runtime
			? runtime.linkDocument(structuredAST, reading.linkGrade, reading.link)
			: structuredAST;
	});

	// Build InputState[] from blanks + validationResults (or correction mode)
	let inputStates = $derived.by(() => {
		if (showCorrectAnswers) {
			return buildInputStatesForCorrection(blanks);
		}
		const base = buildInputStates(blanks, digitGrouping());
		const withValues = base.map((s, i) => ({
			...s,
			value: values[i] ?? s.value
		}));
		return applyValidationToInputStates(withValues, validationResults, unoptimalResults);
	});

	// Messages par trou, listés sous l'énoncé : un trou MathLive (\placeholder) vit
	// dans le math-field, on ne peut ni y accrocher une légende ni un aria-describedby.
	// Avec un seul trou, le message est déjà le feedback global de l'écran → pas de doublon.
	// De même pour une case « figure » : son message (le juge) est le feedback global, et elle
	// ne compte pas dans les numéros (l'élève ne voit que les autres cases).
	let blankMessages = $derived.by(() => {
		// Cases « figure » hors compte : le message d'une seule autre case est déjà le feedback global
		if (flashMode || showCorrectAnswers || blanks.filter((b) => !b.construction).length < 2) {
			return [];
		}
		return blankFeedback.flatMap((message, index) => {
			if (!message || blanks[index]?.construction) return [];
			const blankNumber = blanks.slice(0, index + 1).filter((b) => !b.construction).length;
			return [{ blankNumber, message }];
		});
	});

	// Touches de l'onglet « Unités » : seulement quand l'élève peut répondre à un trou à unité
	let unitKeys = $derived.by(() => {
		if (flashMode || effectiveDisabled) return [];
		if (providedUnitKeys) return providedUnitKeys;
		const unitBlanks = blanks.filter((blank) => blank.type === 'math' && blank.unit?.expected);
		return unitKeysFor(
			unitBlanks.map((blank) => blank.expectedAnswer),
			unitBlanks.map((blank) => blank.unit?.required)
		);
	});

	// Cases à unité à remplir (identifiants de leurs \placeholder) : raccourcis de MathLive
	// qui changent un nom de durée coupés dans LEURS champs seulement (« Minutes » restait
	// « M ∈ utes », 2026-12-01)
	let unitPromptIds = $derived(
		flashMode || effectiveDisabled
			? []
			: blanks.flatMap((blank, index) =>
					blank.type === 'math' && blank.unit?.expected ? [String(index)] : []
				)
	);

	// Cases « intervalles » à remplir (identifiants de leurs \placeholder) : onglet
	// « Intervalles » et smartFence coupé dans LEURS champs seulement
	let intervalPromptIds = $derived(
		flashMode || effectiveDisabled
			? []
			: blanks.flatMap((blank, index) =>
					blank.type === 'math' && blank.answerKind === 'intervalles' ? [String(index)] : []
				)
	);
	let hasIntervalBlank = $derived(intervalPromptIds.length > 0);
	// Case « vecteur » à remplir : onglet « Vecteur » (colonne, coordonnées en ligne)
	let hasVectorBlank = $derived(
		!flashMode &&
			!effectiveDisabled &&
			blanks.some((blank) => blank.type === 'math' && blank.answerKind === 'vecteur')
	);
	// Case « matrice » à remplir : onglet « Matrice » (gabarits, ajout de ligne / colonne)
	let hasMatrixBlank = $derived(
		!flashMode &&
			!effectiveDisabled &&
			blanks.some((blank) => blank.type === 'math' && blank.answerKind === 'matrice')
	);
	// Carte de Terminale à remplir : onglet « n! » (d'après le niveau, jamais la réponse)
	let hasCombinatoricsTab = $derived(
		!flashMode && !effectiveDisabled && hasCombinatoricsKeyboard(grades)
	);

	let container: HTMLDivElement | undefined = $state();

	/**
	 * Cases ordinaires à bouton « impossible » (index de la case + texte du bouton) : seulement
	 * une vraie case de formule, écrite `\placeholder[N]{}` dans l'énoncé. Une grille d'opération,
	 * un choix, une construction ou un geste n'en ont pas, même si `blankDefaults` porte un texte.
	 */
	let impossibleBlanks = $derived(
		blanks.flatMap((blank, index) =>
			blank.type === 'math' &&
			!blank.answerKind &&
			!blank.choice &&
			!blank.construction &&
			!blank.construire &&
			blank.impossibleLabel &&
			new RegExp(`\\\\placeholder\\[${index}\\]`).test(statement)
				? [{ index, label: blank.impossibleLabel }]
				: []
		)
	);

	/**
	 * Bouton enfoncé = valeur de la case égale à la marque réservée `IMPOSSIBLE_ANSWER`, que rien
	 * de tapé ne produit : l'état du bouton est à part (décision de David, 2026-11-23).
	 */
	function isImpossiblePressed(index: number): boolean {
		return isImpossibleAnswer(values[index]);
	}

	/** Champ MathLive qui porte la case `index` (MathLive chargé seulement) */
	function mathFieldOfBlank(index: number): MathfieldElement | undefined {
		const fields = container?.querySelectorAll<MathfieldElement>('math-field') ?? [];
		return Array.from(fields).find(
			(field) =>
				typeof field.getPrompts === 'function' && field.getPrompts().includes(String(index))
		);
	}

	/** Case du bouton : vidée et verrouillée (grisée par MathLive) quand il est enfoncé, libre sinon */
	function syncImpossiblePrompt(index: number, pressed: boolean) {
		const field = mathFieldOfBlank(index);
		if (!field) return;
		const id = String(index);
		if (pressed && field.getPromptValue(id) !== '') {
			field.setPromptValue(id, '', { silenceNotifications: true });
		}
		if (field.getPromptState(id)[1] !== pressed) field.setPromptState(id, undefined, pressed);
	}

	/** Clic : bouton enfoncé, case vidée et verrouillée ; second clic : case libre et vide */
	function toggleImpossible(index: number) {
		if (effectiveDisabled) return;
		const pressed = !isImpossiblePressed(index);
		values[index] = pressed ? IMPOSSIBLE_ANSWER : '';
		valuesLatex[index] = values[index];
		syncImpossiblePrompt(index, pressed);
	}

	// Garde défensive : valeur qui porte déjà la marque (aucun parent ne la remonte aujourd'hui ;
	// clic avant le chargement de MathLive) → case verrouillée dès que MathLive est là
	$effect(() => {
		const states = impossibleBlanks.map(({ index }) => ({
			index,
			pressed: isImpossiblePressed(index)
		}));
		if (!container || states.length === 0 || showCorrectAnswers) return;
		let cancelled = false;
		void customElements.whenDefined('math-field').then(() => {
			// Les champs se montent après la définition : un tour de plus
			requestAnimationFrame(() => {
				if (cancelled) return;
				for (const { index, pressed } of states) syncImpossiblePrompt(index, pressed);
			});
		});
		return () => {
			cancelled = true;
		};
	});

	/** Champ MathLive (sans importer mathlive à l'exécution : le composant est rendu côté serveur) */
	function isMathField(target: EventTarget | null): target is MathfieldElement {
		return target instanceof HTMLElement && target.tagName === 'MATH-FIELD';
	}

	/**
	 * Onglets « Unités » / « Intervalles » / « Vecteur » / « Matrice » du clavier virtuel MathLive,
	 * et « n! » (factorielle, coefficient binomial) pour une carte de Terminale.
	 *
	 * Le clavier est un singleton global (`window.mathVirtualKeyboard`) partagé
	 * par tous les champs de la page : les onglets sont ajoutés quand le focus ENTRE
	 * dans cette question et retirés quand il en SORT (ou au démontage). Une autre
	 * question, un autre champ MathLive, retrouvent ainsi le clavier par défaut.
	 * `focusin`/`focusout` remontent depuis le shadow DOM du math-field ; les
	 * touches du clavier virtuel ne prennent pas le focus, donc ne le font pas sortir.
	 *
	 * Case « intervalles » : le champ qui la contient passe en `smartFence = false`
	 * (mesuré au vrai clavier le 2026-10-01 : avec `smartFence`, taper `[` ouvre une
	 * paire `\left\lbrack…\right\rbrack` refermée d'office, et `[2;3[` devient
	 * illisible — docs/archive/wip/reponse-intervalles-progress.md). Il retrouve son réglage
	 * au démontage seulement.
	 *
	 * Case à unité : de même, le champ qui la contient perd les raccourcis de MathLive dont
	 * les lettres se trouvent dans un nom de durée (`withoutDurationWordShortcuts` :
	 * « Minutes » ne devient plus `M\in utes`, « années » plus `a\capées`), une fois, et
	 * ne les retrouve pas.
	 *
	 * ⚠️ Le réglage se pose AVANT que le clavier ne s'ouvre (`pointerdown` en capture,
	 * puis `focusin` pour le Tab), une seule fois, et jamais au `focusout` : toute
	 * affectation d'option sur un math-field `readonly` focalisé, clavier visible,
	 * appelle `hideVirtualKeyboard` (MathLive, `setOptions`). Or en ouvrant le clavier,
	 * le bouton de MathLive fait sortir puis rentrer le focus du champ : l'ancien
	 * va-et-vient du réglage refermait le clavier aussitôt ouvert (bug de prod du
	 * 2026-10-01, modèle n° 11 : « rien n'apparaît »).
	 */
	$effect(() => {
		const element = container;
		const layouts = [
			...(unitKeys.length > 0 ? [buildUnitsKeyboardLayout(unitKeys)] : []),
			...(hasIntervalBlank ? [buildIntervalsKeyboardLayout()] : []),
			...(hasVectorBlank ? [buildVectorsKeyboardLayout()] : []),
			...(hasMatrixBlank ? [buildMatricesKeyboardLayout()] : []),
			...(hasCombinatoricsTab ? [buildCombinatoricsKeyboardLayout()] : [])
		];
		const unitIds = unitPromptIds;
		if (!element || (layouts.length === 0 && unitIds.length === 0)) return;

		const promptIds = intervalPromptIds;
		let applied = false;
		// Champs dont smartFence a été coupé → leur réglage d'origine
		const smartFenceBefore = new Map<MathfieldElement, boolean>();

		const restoreFieldOptions = () => {
			for (const [field, value] of smartFenceBefore) {
				if (field.smartFence !== value) field.smartFence = value;
			}
			smartFenceBefore.clear();
		};
		const restoreDefault = () => {
			if (!applied) return;
			applied = false;
			const keyboard = window.mathVirtualKeyboard;
			if (keyboard) keyboard.layouts = 'default';
		};
		/** smartFence coupé sur un champ à case « intervalles », s'il ne l'est pas déjà */
		const disableSmartFence = (target: EventTarget | null) => {
			if (!isMathField(target) || target.smartFence === false) return;
			if (!target.getPrompts().some((id) => promptIds.includes(id))) return;
			if (!smartFenceBefore.has(target)) smartFenceBefore.set(target, target.smartFence);
			target.smartFence = false;
		};
		/**
		 * Raccourcis qui changent un nom de durée coupés sur un champ à case à unité. Jamais
		 * rendus (le champ disparaît avec la question), et rien n'est affecté quand il n'y a
		 * plus rien à retirer : une relance de l'effet sur un champ focalisé ne referme pas
		 * le clavier.
		 */
		const removeDurationWordShortcuts = (target: EventTarget | null) => {
			if (!isMathField(target)) return;
			if (!target.getPrompts().some((id) => unitIds.includes(id))) return;
			const filtered = withoutDurationWordShortcuts(target.inlineShortcuts);
			if (Object.keys(filtered).length === Object.keys(target.inlineShortcuts).length) return;
			target.inlineShortcuts = filtered;
		};
		const beforeKeyboardOpens = (event: PointerEvent) => {
			disableSmartFence(event.target);
			removeDurationWordShortcuts(event.target);
		};
		const addTabs = (event?: FocusEvent) => {
			const target = event?.target ?? document.activeElement;
			disableSmartFence(target);
			removeDurationWordShortcuts(target);
			if (layouts.length === 0) return;
			const keyboard = window.mathVirtualKeyboard;
			if (!keyboard) return;
			keyboard.layouts = ['default', ...layouts];
			applied = true;
		};

		element.addEventListener('pointerdown', beforeKeyboardOpens, true);
		element.addEventListener('focusin', addTabs);
		element.addEventListener('focusout', restoreDefault);
		// Déjà focalisé quand l'onglet change (unités recalculées) : l'appliquer tout de suite
		if (element.contains(document.activeElement)) addTabs();

		return () => {
			element.removeEventListener('pointerdown', beforeKeyboardOpens, true);
			element.removeEventListener('focusin', addTabs);
			element.removeEventListener('focusout', restoreDefault);
			restoreDefault();
			restoreFieldOptions();
		};
	});

	/**
	 * Une case à remplir, dans l'ordre de l'écran : prompt d'un champ MathLive, champ texte,
	 * ou grille d'un bloc ```operation (ses cases forment UNE réponse ; division
	 * euclidienne : deux, le quotient puis le reste), ou plan d'une collection ou d'une monnaie à construire,
	 * ou droite ou horloge à placer, ou diagramme en barres à construire, ou figure à colorier
	 */
	type Slot =
		| { field: MathfieldElement; promptId: string }
		| { input: HTMLInputElement }
		| { operation: HTMLElement; index: number }
		| { build: HTMLElement; index: number; count: number };

	/**
	 * Cases dans l'ordre du DOM, qui est l'ordre visuel : un tableau `:table-h` est
	 * rendu déjà transposé, ses cellules sont donc lues telles qu'affichées. Cet ordre
	 * ne sert qu'au focus ; l'index des réponses reste celui du modèle (id du prompt).
	 */
	function slotsInOrder(): Slot[] {
		if (!container) return [];
		const elements = container.querySelectorAll<HTMLElement>(
			'math-field, input[type="text"]:not([data-operation-cell]), [data-operation-case], [data-construire-case]'
		);
		return [...elements].flatMap((element): Slot[] => {
			if (element instanceof HTMLInputElement) return element.disabled ? [] : [{ input: element }];
			if (element.dataset.construireCase !== undefined) {
				const index = Number(element.dataset.construireCase);
				return [{ build: element, index, count: Number(element.dataset.construireCases ?? 1) }];
			}
			if (element.dataset.operationCase !== undefined) {
				return [{ operation: element, index: Number(element.dataset.operationCase) }];
			}
			if (!isMathField(element)) return [];
			return element
				.getPrompts({ locked: false })
				.map((promptId) => ({ field: element, promptId }));
		});
	}

	function slotValue(slot: Slot): string {
		if ('build' in slot) {
			// Droite à plusieurs points : vide tant qu'un point manque
			const cases = Array.from({ length: slot.count }, (_, k) => values[slot.index + k] ?? '');
			if (cases.some((value) => value === '')) return '';
			// Droite à représenter : vide tant que le côté ou la seconde borne manque
			if (isLineToRepresentBlank(blanks[slot.index]) && isIncompleteRepresentation(cases[0])) {
				return '';
			}
			return cases.join(' ');
		}
		if ('operation' in slot) return values[slot.index] ?? '';
		return 'input' in slot ? slot.input.value : (slot.field.getPromptValue(slot.promptId) ?? '');
	}

	/** Curseur dans la case */
	function focusSlot(slot: Slot) {
		if ('build' in slot) {
			// Plan vide : le premier bouton de la réserve ; droite à placer : la droite
			slot.build
				.querySelector<HTMLElement>(
					'.construire-ajouter:not(:disabled), [data-signe-case]:not(:disabled), [role="slider"], [data-ranger-focus]:not(:disabled), [data-associer-focus]:not(:disabled), [data-trous-focus]:not(:disabled), [data-tortue-focus]:not(:disabled), [data-robot-focus]:not(:disabled), [data-labyrinthe-focus]:not(:disabled), [data-rayer-focus]:not(:disabled), [data-traverser-focus]:not(:disabled), math-field[data-yohaku-focus]:not([read-only]), input[data-tableur-focus]:not(:disabled), [data-echiquier-colonne="0"] button:not(:disabled), [data-calcul-focus]:not(:disabled), [data-graduer-focus]:not(:disabled), math-field[data-resolution-focus], math-field[data-parametrique-focus], [data-python-case] .cm-content, .partage-colorier [role="button"]:not([aria-disabled="true"]), .cubes-geste [role="button"]:not([aria-disabled="true"]), .motif-grille [role="button"]:not([aria-disabled="true"]), .cubes-saisie input:not(:disabled), .motif-piles input:not(:disabled), .patron-geste [role="button"]:not([aria-disabled="true"]), .solide-geste [role="button"]:not([aria-disabled="true"])'
				)
				?.focus();
			return;
		}
		if ('operation' in slot) {
			// Quotient d'une division, écrit de gauche à droite : la case vide la plus à gauche
			const quotient = [
				...slot.operation.querySelectorAll<HTMLInputElement>(
					'input[data-operation-cell="quotient"]'
				)
			];
			if (quotient.length > 0) {
				(quotient.find((cell) => cell.value === '') ?? quotient[0]).focus();
				return;
			}
			// Saisie de droite à gauche (résultat, reste) : la case vide la plus à droite
			const cells = [
				...slot.operation.querySelectorAll<HTMLInputElement>(
					'input[data-operation-cell="résultat"], input[data-operation-cell="reste"]'
				)
			];
			(cells.findLast((cell) => cell.value === '') ?? cells.at(-1))?.focus();
			return;
		}
		if ('input' in slot) {
			slot.input.focus();
			return;
		}
		slot.field.focus();
		selectPrompt(slot.field, slot.promptId);
	}

	/** Sélectionne tout le prompt : la saisie remplace son contenu */
	function selectPrompt(field: MathfieldElement, promptId: string) {
		const range = field.getPromptRange(promptId);
		if (range) field.selection = { ranges: [range] };
	}

	/**
	 * Entrée (clavier physique, touche « Entrée » du clavier virtuel, champ texte) :
	 * toutes les cases remplies → validation ; sinon curseur dans la première case vide.
	 */
	function submitOrFocusFirstEmpty() {
		if (effectiveDisabled) return;
		const slots = slotsInOrder();
		// MathLive notifie `input` après un setTimeout : relire les prompts avant de valider
		for (const slot of slots) {
			if (!('field' in slot)) continue;
			const index = Number(slot.promptId);
			if (Number.isInteger(index)) handleInputChange(index, slotValue(slot));
		}
		const firstEmpty = slots.find((slot) => slotValue(slot).trim() === '');
		if (firstEmpty) {
			focusSlot(firstEmpty);
			return;
		}
		onSubmit?.();
	}

	/**
	 * Navigation au clavier entre les cases.
	 *
	 * Tab / Maj+Tab : MathLive passe déjà d'un prompt à l'autre, puis à l'élément
	 * suivant de la page (et le navigateur fait de même depuis un champ texte). Seul
	 * défaut : en revenant par Maj+Tab dans une formule à plusieurs cases, le curseur
	 * tombait sur la PREMIÈRE case au lieu de la dernière. On le replace.
	 *
	 * Entrée dans une formule : MathLive émet `beforeinput` (`insertLineBreak`) avant
	 * son événement `change`, pour la touche physique comme pour la commande `commit`
	 * du clavier virtuel. On l'annule et on applique la règle d'Entrée.
	 */
	$effect(() => {
		const element = container;
		if (!element || flashMode || effectiveDisabled) return;

		let backwardTab = false;
		const trackTab = (event: KeyboardEvent) => {
			backwardTab = event.key === 'Tab' && event.shiftKey;
		};
		// Sur tout le document : Maj+Tab peut venir d'un bouton situé après la question
		const onFocusIn = (event: FocusEvent) => {
			const target = event.target;
			const fromBackwardTab = backwardTab;
			backwardTab = false;
			if (!fromBackwardTab || !isMathField(target) || !element.contains(target)) return;
			const prompts = target.getPrompts({ locked: false });
			if (prompts.length < 2) return;
			selectPrompt(target, prompts[prompts.length - 1]);
		};
		const onBeforeInput = (event: InputEvent) => {
			if (!isMathField(event.target)) return;
			// WebKit retire parfois `inputType` : MathLive le recopie dans `data`
			if (event.inputType !== 'insertLineBreak' && event.data !== 'insertLineBreak') return;
			event.preventDefault();
			submitOrFocusFirstEmpty();
		};

		document.addEventListener('keydown', trackTab, true);
		document.addEventListener('focusin', onFocusIn);
		element.addEventListener('beforeinput', onBeforeInput);
		return () => {
			document.removeEventListener('keydown', trackTab, true);
			document.removeEventListener('focusin', onFocusIn);
			element.removeEventListener('beforeinput', onBeforeInput);
		};
	});

	// Build correctValues map for MathPrompt pre-fill (flash back mode)
	let mathCorrectValues = $derived.by(() => {
		if (!showCorrectAnswers) return undefined;
		const result: Record<string, string> = {};
		for (let i = 0; i < blanks.length; i++) {
			if (blanks[i].type === 'math') {
				result[String(i)] = blanks[i].expectedAnswerLatex ?? blanks[i].expectedAnswer;
			}
		}
		return Object.keys(result).length > 0 ? result : undefined;
	});

	// Build prefilled values map for flash mode (show prefilled instead of ?)
	let mathPrefilledValues = $derived.by(() => {
		if (!flashMode) return undefined;
		const result: Record<string, string> = {};
		for (let i = 0; i < blanks.length; i++) {
			if (blanks[i].prefilled) {
				result[String(i)] = blanks[i].prefilled!;
			}
		}
		return Object.keys(result).length > 0 ? result : undefined;
	});

	// Build prefilled values map for interactive mode (math blanks with prefilled values).
	// Separate from inputStates so MathPrompt receives a static prop that doesn't
	// change on every keystroke (avoids cursor-jump from setPromptValue re-runs).
	let interactivePrefilledValues = $derived.by(() => {
		if (flashMode || showCorrectAnswers) return undefined;
		const result: Record<string, string> = {};
		for (let i = 0; i < blanks.length; i++) {
			if (blanks[i].prefilled && blanks[i].type === 'math') {
				result[String(i)] = toFrenchDecimal(blanks[i].prefilled!, digitGroupingOptions());
			}
		}
		return Object.keys(result).length > 0 ? result : undefined;
	});

	// Map expression names to their displayLatex (for flash mode rendering with removeSpaces, etc.)
	let expressionDisplayMap = $derived.by(() => {
		if (!flashMode || !expressions) return undefined;
		const result: Record<string, string> = {};
		for (const expr of expressions) {
			if (expr.displayLatex) {
				result[expr.name] = expr.displayLatex;
			}
		}
		return Object.keys(result).length > 0 ? result : undefined;
	});

	/**
	 * Handle input changes from BlankInput (text) or MathPrompt (math)
	 */
	/** Opération posée : case commencée mais incomplète, ou plus (E113) */
	function markIncomplete(index: number, incomplete: boolean) {
		if (effectiveDisabled || incompleteCases.includes(index) === incomplete) return;
		incompleteCases = incomplete
			? [...incompleteCases, index]
			: incompleteCases.filter((i) => i !== index);
	}

	function handleInputChange(index: number, value: string) {
		if (effectiveDisabled) return;

		// Bouton « impossible » enfoncé : la case verrouillée relue vide (frappe dans une autre case
		// de la formule) ne l'efface pas ; seul un second clic sur le bouton le relâche
		if (isImpossiblePressed(index)) return;

		// Update values array
		if (index >= 0 && index < blanks.length) {
			values[index] = value;

			// For math blanks, value is LaTeX (from MathLive's getPromptValue)
			if (blanks[index].type === 'math') {
				valuesLatex[index] = value;
			}
		}
	}

	/**
	 * Case « résolution » posée seule dans un bloc `$$\placeholder[N]{}$$` : son index,
	 * undefined pour tout autre bloc (formule ordinaire, autre case)
	 */
	function resolutionCaseOf(expression: string): number | undefined {
		const match = /^\s*\\placeholder\[(\d+)\]\{\}\s*$/.exec(expression);
		if (!match) return undefined;
		const index = Number(match[1]);
		return blanks[index]?.answerKind === 'resolution' ? index : undefined;
	}

	/**
	 * Case « droite paramétrique » posée seule dans un bloc `$$\placeholder[N]{}$$` : son
	 * index, undefined pour tout autre bloc
	 */
	function parametricCaseOf(expression: string): number | undefined {
		const match = /^\s*\\placeholder\[(\d+)\]\{\}\s*$/.exec(expression);
		if (!match) return undefined;
		const index = Number(match[1]);
		return blanks[index]?.answerKind === 'droite-parametrique' ? index : undefined;
	}

	// ============================================================================
	// CASE « CHOIX »
	// ============================================================================

	/** Ordre affiché de la case choix : `order[position]` = indice d'origine */
	function choiceOrder(caseIndex: number): number[] {
		return blanks[caseIndex]?.choice?.order ?? [];
	}

	/** Positions affichées cochées, lues dans la valeur de la case (indices d'origine) */
	function checkedPositions(caseIndex: number, value: string): number[] {
		const order = choiceOrder(caseIndex);
		return (parseChoiceAnswer(value, order.length) ?? []).map((index) => order.indexOf(index));
	}

	/** Positions affichées des bons choix (correction ; vide si la réponse n'est pas connue) */
	function correctPositions(caseIndex: number): number[] {
		const blank = blanks[caseIndex];
		if (!blank?.choice) return [];
		const order = blank.choice.order;
		return correctChoiceIndexesOf({ ...blank, choice: blank.choice }).map((index) =>
			order.indexOf(index)
		);
	}

	/** Choix affichés pour la saisie, marqués justes si la réponse est connue */
	function choiceInputItems(node: ChoiceNode, caseIndex: number) {
		const correct = new Set(correctPositions(caseIndex));
		return node.choices.map((content, position) => ({
			content: content as ResolvedMarkdown,
			isCorrect: correct.has(position)
		}));
	}

	/** Positions cochées → valeur de la case (indices d'origine, triés) */
	function handleChoiceChange(caseIndex: number, positions: number[]) {
		const order = choiceOrder(caseIndex);
		handleInputChange(caseIndex, formatChoiceAnswer(positions.map((position) => order[position])));
	}

	/**
	 * Handle submit from text blank (Enter key)
	 */
	function handleInputSubmit(_index: number) {
		submitOrFocusFirstEmpty();
	}
</script>

<!--
	Cellule d'un tableau à trous : mêmes champs que dans un paragraphe (index N du
	trou, flash, correction, états) ; une cellule sans trou garde le rendu du tableau.
-->
{#snippet blankCell(cell: TableCellNode, defaultCell: Snippet<[string]>)}
	{#if cellHasBlanks(cell.content, blanksCapitalPairs())}
		<ParagraphNode
			element="span"
			class="table-blank-cell"
			children={tableCellInlineNodes(cell.content)}
			inputs={inputStates}
			onInputChange={handleInputChange}
			onInputSubmit={handleInputSubmit}
			inputsDisabled={effectiveDisabled}
			{flashMode}
			correctionMode={showCorrectAnswers}
			correctValues={mathCorrectValues}
			prefilledValues={flashMode ? mathPrefilledValues : interactivePrefilledValues}
			{expressionDisplayMap}
			{mathModeSpace}
			{capitalPairs}
			{genericFunctions}
		/>
	{:else}
		{@render defaultCell(cell.content)}
	{/if}
{/snippet}

<!--
	Cellule cachée d'un tableau de signes, case `first + index` de la question : valeur
	de x = petite case MathLive (prompt N), signe / marque = case à menu
-->
{#snippet signTableCellContent(first: number, hidden: HiddenCell)}
	{@const caseIndex = first + hidden.index}
	{@const state = inputStates[caseIndex]}
	{#if hidden.kind === 'valeur'}
		<MathPrompt
			expression={`\\placeholder[${caseIndex}]{}`}
			syntax="latex"
			inputs={inputStates.filter((s) => s.type === 'math')}
			onPromptChange={handleInputChange}
			disabled={effectiveDisabled}
			prefilledValues={interactivePrefilledValues}
			{mathModeSpace}
			{capitalPairs}
			{genericFunctions}
		/>
	{:else}
		<span data-construire-case={caseIndex}>
			<SignCellPicker
				kind={hidden.kind}
				value={state?.value ?? ''}
				caseNumber={caseIndex + 1}
				isCorrect={state?.isCorrect ?? null}
				disabled={effectiveDisabled}
				onChange={(value) => handleInputChange(caseIndex, value)}
			/>
		</span>
	{/if}
{/snippet}

<!--
	Nombre caché d'un schéma en barres, case `caseIndex` de la question : petite case
	MathLive (prompt N), posée dans le dessin
-->
{#snippet schemaCellContent(caseIndex: number)}
	<MathPrompt
		expression={`\\placeholder[${caseIndex}]{}`}
		syntax="latex"
		inputs={inputStates.filter((s) => s.type === 'math')}
		onPromptChange={handleInputChange}
		disabled={effectiveDisabled}
		prefilledValues={interactivePrefilledValues}
		{mathModeSpace}
		{capitalPairs}
		{genericFunctions}
	/>
{/snippet}

<div class="fill-blanks-container" class:center-blanks={centerBlanks} bind:this={container}>
	{#if augmentedAST}
		{#each augmentedAST.children as node, i (i)}
			{#if node.type === 'paragraph'}
				<ParagraphNode
					children={node.children}
					inputs={inputStates}
					onInputChange={handleInputChange}
					onInputSubmit={handleInputSubmit}
					inputsDisabled={effectiveDisabled}
					{flashMode}
					correctionMode={showCorrectAnswers}
					correctValues={mathCorrectValues}
					prefilledValues={flashMode ? mathPrefilledValues : interactivePrefilledValues}
					{expressionDisplayMap}
					{mathModeSpace}
					{capitalPairs}
					{genericFunctions}
				/>
			{:else if node.type === 'math-block'}
				{#if node.expressionName || hasPrompts(node.expression, node.syntax, blanksCapitalPairs())}
					{#if flashMode}
						{@const displayExpr = node.expressionName
							? expressionDisplayMap?.[node.expressionName]
							: undefined}
						{@const baseLatex =
							displayExpr ??
							expressionToLatex(
								node.expression,
								node.syntax,
								genericFunctions,
								undefined,
								capitalPairs,
								digitGrouping()
							)}
						{@const flashLatex = mathPrefilledValues
							? replacePromptsWithPrefilled(baseLatex, mathPrefilledValues)
							: (displayExpr ??
								expressionToFlashLatex(
									node.expression,
									node.syntax,
									genericFunctions,
									undefined,
									capitalPairs,
									digitGrouping()
								))}
						{#key flashLatex}
							<MathBlock expression={flashLatex} syntax="latex" />
						{/key}
					{:else if showCorrectAnswers && mathCorrectValues}
						{@const latex = expressionToLatex(
							node.expression,
							node.syntax,
							genericFunctions,
							undefined,
							capitalPairs,
							digitGrouping()
						)}
						{@const filledLatex = replacePromptsWithValues(latex, mathCorrectValues)}
						{#key filledLatex}
							<MathBlock expression={filledLatex} syntax="latex" />
						{/key}
					{:else if parametricCaseOf(node.expression) !== undefined}
						<!-- Case « droite paramétrique » : trois lignes x =, y =, z = -->
						{@const caseIndex = parametricCaseOf(node.expression) ?? 0}
						<ParametricLineInput
							value={inputStates[caseIndex]?.value ?? ''}
							isCorrect={inputStates[caseIndex]?.isCorrect ?? null}
							disabled={effectiveDisabled}
							caseNumber={caseIndex + 1}
							onChange={(value) => handleInputChange(caseIndex, value)}
						/>
					{:else if resolutionCaseOf(node.expression) !== undefined}
						<!-- Case « résolution » : une colonne de lignes à la place du champ -->
						{@const caseIndex = resolutionCaseOf(node.expression) ?? 0}
						{@const blank = blanks[caseIndex]}
						<ResolutionInput
							value={inputStates[caseIndex]?.value ?? ''}
							isCorrect={inputStates[caseIndex]?.isCorrect ?? null}
							disabled={effectiveDisabled}
							caseNumber={caseIndex + 1}
							fields={{
								equation: blank?.equation,
								variable: blank?.variable,
								minLines: blank?.minLines
							}}
							onChange={(value) => handleInputChange(caseIndex, value)}
						/>
					{:else}
						{#key node.expression}
							<MathPrompt
								expression={node.expression}
								syntax={node.syntax}
								display="block"
								inputs={inputStates.filter((s) => s.type === 'math')}
								onPromptChange={handleInputChange}
								disabled={effectiveDisabled}
								correctValues={mathCorrectValues}
								prefilledValues={interactivePrefilledValues}
								{mathModeSpace}
								{capitalPairs}
								{genericFunctions}
							/>
						{/key}
					{/if}
				{:else}
					{#key node.expression}
						<MathBlock expression={node.expression} syntax={node.syntax} {genericFunctions} />
					{/key}
				{/if}
			{:else if node.type === 'operation' && node.caseIndex !== undefined}
				{@const caseIndex = node.caseIndex}
				{@const state = inputStates[caseIndex]}
				{@const euclidean = node.spec !== null && operationCaseCount(node.spec) === 2}
				{#if flashMode}
					<Operation {node} />
				{:else if showCorrectAnswers}
					<!-- Bonne réponse : l'opération résolue, retenues comprises -->
					<Operation node={{ ...node, spec: node.spec && { ...node.spec, cells: 'aucune' } }} />
				{:else}
					<!-- Division euclidienne : le reste est la case suivante de la question -->
					<Operation
						{node}
						answer={{
							value: state?.value ?? '',
							isCorrect: state?.isCorrect ?? null,
							disabled: effectiveDisabled,
							onChange: (value) => handleInputChange(caseIndex, value),
							onIncomplete: (incomplete) => markIncomplete(caseIndex, incomplete),
							onSubmit: submitOrFocusFirstEmpty,
							minDigits: digitGrouping()
						}}
						remainder={euclidean
							? {
									value: inputStates[caseIndex + 1]?.value ?? '',
									isCorrect: inputStates[caseIndex + 1]?.isCorrect ?? null,
									disabled: effectiveDisabled,
									onChange: (value) => handleInputChange(caseIndex + 1, value),
									onIncomplete: (incomplete) => markIncomplete(caseIndex + 1, incomplete),
									onSubmit: submitOrFocusFirstEmpty,
									minDigits: digitGrouping()
								}
							: undefined}
					/>
				{/if}
			{:else if node.type === 'number-line' && node.caseIndex !== undefined && node.graduer !== undefined}
				<!-- Droite à graduer : la case N est le nombre de parts, le point k a la case N + 1 + k -->
				{@const firstCase = node.caseIndex}
				{@const caseCount = 1 + (node.placer?.length ?? 0)}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : la droite partagée, les points justes -->
					<BuildAnswer kind="line" source={node.source ?? ''} answer={null} status="solution" />
				{:else}
					<div data-construire-case={firstCase} data-construire-cases={caseCount}>
						<NumberLine
							{node}
							answers={Array.from({ length: caseCount }, (_, k) => ({
								value: inputStates[firstCase + k]?.value ?? '',
								isCorrect: flashMode ? null : (inputStates[firstCase + k]?.isCorrect ?? null),
								disabled: flashMode || effectiveDisabled,
								onChange: (value: string) => handleInputChange(firstCase + k, value)
							}))}
						/>
					</div>
				{/if}
			{:else if node.type === 'number-line' && node.caseIndex !== undefined && node.placer !== undefined}
				<!-- Droite à placer : l'élève pose ses points, une case par point (N, N + 1…),
				     la graduation de chacun est sa réponse -->
				{@const firstCase = node.caseIndex}
				{@const caseCount = node.placer.length}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : la droite avec les points justes -->
					<BuildAnswer kind="line" source={node.source ?? ''} answer={null} status="solution" />
				{:else}
					<div data-construire-case={firstCase} data-construire-cases={caseCount}>
						<NumberLine
							{node}
							answers={node.placer.map((_, k) => ({
								value: inputStates[firstCase + k]?.value ?? '',
								isCorrect: flashMode ? null : (inputStates[firstCase + k]?.isCorrect ?? null),
								disabled: flashMode || effectiveDisabled,
								onChange: (value: string) => handleInputChange(firstCase + k, value)
							}))}
						/>
					</div>
				{/if}
			{:else if node.type === 'number-line' && node.caseIndex !== undefined && node.representer !== undefined}
				<!-- Droite à représenter : l'élève dessine l'intervalle, une case (`[2 ; +∞[`) -->
				{@const lineCase = node.caseIndex}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : la droite avec l'intervalle juste -->
					<BuildAnswer kind="line" source={node.source ?? ''} answer={null} status="solution" />
				{:else}
					<div data-construire-case={lineCase} data-construire-cases={1}>
						<NumberLine
							{node}
							answers={[
								{
									value: inputStates[lineCase]?.value ?? '',
									isCorrect: flashMode ? null : (inputStates[lineCase]?.isCorrect ?? null),
									disabled: flashMode || effectiveDisabled,
									onChange: (value: string) => handleInputChange(lineCase, value)
								}
							]}
						/>
					</div>
				{/if}
			{:else if node.type === 'courbe' && node.caseIndex !== undefined && (node.spec?.tracer !== undefined || node.spec?.vecteur !== undefined || node.spec?.courbeTracee !== undefined)}
				<!-- Droite ou vecteur à tracer : l'élève pose deux points, une case (x1;y1/x2;y2) ;
				     courbe à tracer : ses points, une case (x1;y1/x2;y2/…) -->
				{@const lineCase = node.caseIndex}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : le repère avec la droite ou la flèche juste -->
					<BuildAnswer kind="courbe" source={node.source} answer={null} status="solution" />
				{:else}
					<div data-construire-case={lineCase} data-construire-cases={1}>
						<Courbe
							{node}
							answers={[
								{
									value: inputStates[lineCase]?.value ?? '',
									isCorrect: flashMode ? null : (inputStates[lineCase]?.isCorrect ?? null),
									disabled: flashMode || effectiveDisabled,
									onChange: (value: string) => handleInputChange(lineCase, value)
								}
							]}
						/>
					</div>
				{/if}
			{:else if node.type === 'courbe' && node.caseIndex !== undefined && node.spec?.construire !== undefined}
				<!-- Escalier à construire : l'élève pose u₁…u_N sur l'axe, une case par terme
				     (N, N + 1…), la chaîne de ses termes jusqu'à k est la réponse de la case k -->
				{@const firstCase = node.caseIndex}
				{@const caseCount = node.spec.construire.terms.length}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : le repère avec le vrai escalier -->
					<BuildAnswer kind="courbe" source={node.source} answer={null} status="solution" />
				{:else}
					<div data-construire-case={firstCase} data-construire-cases={caseCount}>
						<Courbe
							{node}
							answers={node.spec.construire.terms.map((_, k) => ({
								value: inputStates[firstCase + k]?.value ?? '',
								isCorrect: flashMode ? null : (inputStates[firstCase + k]?.isCorrect ?? null),
								disabled: flashMode || effectiveDisabled,
								onChange: (value: string) => handleInputChange(firstCase + k, value)
							}))}
						/>
					</div>
				{/if}
			{:else if node.type === 'courbe' && node.caseIndex !== undefined && node.spec?.placer !== undefined}
				<!-- Repère à points à placer : l'élève pose ses points, une case par point
				     (N, N + 1…), les coordonnées de chacun sont sa réponse -->
				{@const firstCase = node.caseIndex}
				{@const caseCount = node.spec.placer.length}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : le repère avec les points justes -->
					<BuildAnswer kind="courbe" source={node.source} answer={null} status="solution" />
				{:else}
					<div data-construire-case={firstCase} data-construire-cases={caseCount}>
						<Courbe
							{node}
							answers={node.spec.placer.map((_, k) => ({
								value: inputStates[firstCase + k]?.value ?? '',
								isCorrect: flashMode ? null : (inputStates[firstCase + k]?.isCorrect ?? null),
								disabled: flashMode || effectiveDisabled,
								onChange: (value: string) => handleInputChange(firstCase + k, value)
							}))}
						/>
					</div>
				{/if}
			{:else if node.type === 'trig-circle' && node.caseIndex !== undefined && node.placer !== undefined}
				<!-- Cercle trigonométrique à points à placer : l'élève pose ses points, une case
				     par point (N, N + 1…), le cran de chacun est sa réponse -->
				{@const firstCase = node.caseIndex}
				{@const caseCount = node.placer.length}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : le cercle avec les points justes -->
					<BuildAnswer kind="trig" source={node.source ?? ''} answer={null} status="solution" />
				{:else}
					<div data-construire-case={firstCase} data-construire-cases={caseCount}>
						<TrigPlacer
							{node}
							answers={node.placer.map((_, k) => ({
								value: inputStates[firstCase + k]?.value ?? '',
								isCorrect: flashMode ? null : (inputStates[firstCase + k]?.isCorrect ?? null),
								disabled: flashMode || effectiveDisabled,
								onChange: (value: string) => handleInputChange(firstCase + k, value)
							}))}
						/>
					</div>
				{/if}
			{:else if node.type === 'stat-chart' && node.caseIndex !== undefined && node.spec?.toPlace}
				<!-- Diagramme en barres à construire : l'élève monte ses barres, une case par
				     barre (N, N + 1…), la hauteur de chacune est sa réponse ; `axe: à choisir` :
				     la case N est l'échelle, les barres suivent -->
				{@const firstCase = node.caseIndex}
				{@const caseCount = barsCaseCount(node.spec)}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : le diagramme juste -->
					<BuildAnswer kind="barres" source={node.source} answer={null} status="solution" />
				{:else}
					<div data-construire-case={firstCase} data-construire-cases={caseCount}>
						<BarresPlacer
							{node}
							answers={Array.from({ length: caseCount }, (_, k) => ({
								value: inputStates[firstCase + k]?.value ?? '',
								isCorrect: flashMode ? null : (inputStates[firstCase + k]?.isCorrect ?? null),
								disabled: flashMode || effectiveDisabled,
								onChange: (value: string) => handleInputChange(firstCase + k, value)
							}))}
						/>
					</div>
				{/if}
			{:else if node.type === 'stat-chart' && node.caseIndex !== undefined && node.spec?.boxPlot?.toPlace}
				<!-- Boîte à moustaches à construire : cinq cases par boîte (minimum, Q1, médiane,
				     Q3, maximum), la valeur posée de chaque trait est sa réponse -->
				{@const firstCase = node.caseIndex}
				{@const caseCount = boxPlotCaseCount(node.spec)}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : la boîte juste -->
					<BuildAnswer
						kind="boite-a-moustaches"
						source={node.source}
						answer={null}
						status="solution"
					/>
				{:else}
					<div data-construire-case={firstCase} data-construire-cases={caseCount}>
						<BoxPlotPlacer
							{node}
							answers={Array.from({ length: caseCount }, (_, k) => ({
								value: inputStates[firstCase + k]?.value ?? '',
								isCorrect: flashMode ? null : (inputStates[firstCase + k]?.isCorrect ?? null),
								disabled: flashMode || effectiveDisabled,
								onChange: (value: string) => handleInputChange(firstCase + k, value)
							}))}
						/>
					</div>
				{/if}
			{:else if node.type === 'ranger' && node.caseIndex !== undefined && node.errors.length === 0}
				<!-- Étiquettes à ranger : l'élève pose une étiquette par place, une case par place
				     (N, N + 1…), la position affichée de l'étiquette posée est la réponse -->
				{@const firstCase = node.caseIndex}
				{@const caseCount = node.labels.length}
				{@const expected = node.labels.map((_, k) => blanks[firstCase + k]?.expectedAnswer ?? '')}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : les étiquettes rangées -->
					<BuildAnswer
						kind="ranger"
						source={node.source}
						answer={null}
						status="solution"
						{expected}
					/>
				{:else}
					<div data-construire-case={firstCase} data-construire-cases={caseCount}>
						<RangerPlacer
							{node}
							expected={flashMode ? undefined : expected}
							answers={node.labels.map((_, k) => ({
								value: inputStates[firstCase + k]?.value ?? '',
								isCorrect: flashMode ? null : (inputStates[firstCase + k]?.isCorrect ?? null),
								disabled: flashMode || effectiveDisabled,
								onChange: (value: string) => handleInputChange(firstCase + k, value)
							}))}
						/>
					</div>
				{/if}
			{:else if node.type === 'associer' && node.caseIndex !== undefined && node.errors.length === 0}
				<!-- Éléments à associer : l'élève relie (ou pose une étiquette sur) chaque élément, une case par
				     élément (N, N + 1…), la position affichée de l'étiquette posée est la réponse -->
				{@const firstCase = node.caseIndex}
				{@const caseCount = node.items.length}
				{@const expected = node.items.map((_, k) => blanks[firstCase + k]?.expectedAnswer ?? '')}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : chaque élément avec sa bonne étiquette -->
					<BuildAnswer
						kind="associer"
						source={node.source}
						answer={null}
						status="solution"
						{expected}
					/>
				{:else}
					<div data-construire-case={firstCase} data-construire-cases={caseCount}>
						<AssocierPlacer
							{node}
							expected={flashMode ? undefined : expected}
							answers={node.items.map((_, k) => ({
								value: inputStates[firstCase + k]?.value ?? '',
								isCorrect: flashMode ? null : (inputStates[firstCase + k]?.isCorrect ?? null),
								disabled: flashMode || effectiveDisabled,
								onChange: (value: string) => handleInputChange(firstCase + k, value)
							}))}
						/>
					</div>
				{/if}
			{:else if node.type === 'trous' && node.caseIndex !== undefined && node.errors.length === 0}
				<!-- Texte à trous : l'élève pose une étiquette dans chaque trou, une case par trou
				     (N, N + 1…), la position affichée de l'étiquette posée est la réponse -->
				{@const firstCase = node.caseIndex}
				{@const caseCount = node.answers.length}
				{@const expected = node.answers.map((_, k) => blanks[firstCase + k]?.expectedAnswer ?? '')}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : chaque trou avec sa bonne étiquette -->
					<BuildAnswer
						kind="trous"
						source={node.source}
						answer={null}
						status="solution"
						{expected}
					/>
				{:else}
					<div data-construire-case={firstCase} data-construire-cases={caseCount}>
						<TrousEtiquettes
							{node}
							expected={flashMode ? undefined : expected}
							answers={node.answers.map((_, k) => ({
								value: inputStates[firstCase + k]?.value ?? '',
								isCorrect: flashMode ? null : (inputStates[firstCase + k]?.isCorrect ?? null),
								disabled: flashMode || effectiveDisabled,
								onChange: (value: string) => handleInputChange(firstCase + k, value)
							}))}
						/>
					</div>
				{/if}
			{:else if node.type === 'tortue' && node.caseIndex !== undefined && node.spec !== null}
				<!-- Programme tortue : l'élève assemble des blocs, son programme écrit en texte est la réponse -->
				{@const caseIndex = node.caseIndex}
				{@const state = inputStates[caseIndex]}
				{@const expected = blanks[caseIndex]?.expectedAnswer}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : le tracé juste et un programme juste -->
					<BuildAnswer
						kind="tortue"
						source={node.source}
						answer={null}
						status="solution"
						expected={expected === undefined ? undefined : [expected]}
					/>
				{:else}
					<div data-construire-case={caseIndex}>
						<!-- Autre question, autre bloc : la carte est recréée (les blocs sont chargés au montage) -->
						{#key node.source}
							<TortueProgramme
								{node}
								expected={flashMode ? undefined : expected}
								answer={{
									value: state?.value ?? '',
									isCorrect: flashMode ? null : (state?.isCorrect ?? null),
									disabled: flashMode || effectiveDisabled,
									onChange: (value) => handleInputChange(caseIndex, value)
								}}
							/>
						{/key}
					</div>
				{/if}
			{:else if node.type === 'robot' && node.caseIndex !== undefined && node.spec !== null}
				<!-- Robot à produire : l'élève compose un code avec des cartes, son code en texte est la réponse -->
				{@const caseIndex = node.caseIndex}
				{@const state = inputStates[caseIndex]}
				{@const expected = blanks[caseIndex]?.expectedAnswer}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : le trajet d'un code juste et ce code -->
					<BuildAnswer
						kind="robot"
						source={node.source}
						answer={null}
						status="solution"
						expected={expected === undefined ? undefined : [expected]}
					/>
				{:else}
					<div data-construire-case={caseIndex}>
						<!-- Autre question (même bloc compris), autre bloc : les cartes repartent de la case.
						     `blanks` : un « avance de » sans chiffre donne '' — la case vide de la question
						     suivante ne doit pas garder ses cartes -->
						{#key node.source}
							{#key blanks}
								<RobotCode
									{node}
									expected={flashMode ? undefined : expected}
									answer={{
										value: state?.value ?? '',
										isCorrect: flashMode ? null : (state?.isCorrect ?? null),
										disabled: flashMode || effectiveDisabled,
										onChange: (value) => handleInputChange(caseIndex, value)
									}}
								/>
							{/key}
						{/key}
					</div>
				{/if}
			{:else if node.type === 'labyrinthe' && node.caseIndex !== undefined && node.spec !== null}
				<!-- Labyrinthe à parcourir : l'élève trace le chemin, son chemin en texte est la réponse -->
				{@const caseIndex = node.caseIndex}
				{@const state = inputStates[caseIndex]}
				{@const expected = blanks[caseIndex]?.expectedAnswer}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : le bon chemin et sa sortie -->
					<BuildAnswer
						kind="labyrinthe"
						source={node.source}
						answer={null}
						status="solution"
						expected={expected === undefined ? undefined : [expected]}
					/>
				{:else}
					<div data-construire-case={caseIndex}>
						{#key node.source}
							<Labyrinthe
								{node}
								expected={flashMode ? undefined : expected}
								answer={{
									value: state?.value ?? '',
									isCorrect: flashMode ? null : (state?.isCorrect ?? null),
									disabled: flashMode || effectiveDisabled,
									onChange: (value) => handleInputChange(caseIndex, value)
								}}
							/>
						{/key}
					</div>
				{/if}
			{:else if node.type === 'rayer' && node.caseIndex !== undefined && node.spec !== null}
				<!-- Grille à rayer : l'élève raye des nombres, ses cases rayées en texte sont la réponse -->
				{@const caseIndex = node.caseIndex}
				{@const state = inputStates[caseIndex]}
				{@const expected = blanks[caseIndex]?.expectedAnswer}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : la grille rayée et le calcul de chaque ligne -->
					<BuildAnswer
						kind="rayer"
						source={node.source}
						answer={null}
						status="solution"
						expected={expected === undefined ? undefined : [expected]}
					/>
				{:else}
					<div data-construire-case={caseIndex}>
						{#key node.source}
							<Rayer
								{node}
								expected={flashMode ? undefined : expected}
								answer={{
									value: state?.value ?? '',
									isCorrect: flashMode ? null : (state?.isCorrect ?? null),
									disabled: flashMode || effectiveDisabled,
									onChange: (value) => handleInputChange(caseIndex, value)
								}}
							/>
						{/key}
					</div>
				{/if}
			{:else if node.type === 'traverser' && node.caseIndex !== undefined && node.spec !== null}
				<!-- Grille à traverser : l'élève trace son chemin, en texte c'est la réponse -->
				{@const caseIndex = node.caseIndex}
				{@const state = inputStates[caseIndex]}
				{@const expected = blanks[caseIndex]?.expectedAnswer}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : le bon chemin et la valeur après chaque case -->
					<BuildAnswer
						kind="traverser"
						source={node.source}
						answer={null}
						status="solution"
						expected={expected === undefined ? undefined : [expected]}
					/>
				{:else}
					<div data-construire-case={caseIndex}>
						{#key node.source}
							<Traverser
								{node}
								expected={flashMode ? undefined : expected}
								answer={{
									value: state?.value ?? '',
									isCorrect: flashMode ? null : (state?.isCorrect ?? null),
									disabled: flashMode || effectiveDisabled,
									onChange: (value) => handleInputChange(caseIndex, value)
								}}
							/>
						{/key}
					</div>
				{/if}
			{:else if node.type === 'motif' && node.caseIndex !== undefined && node.spec !== null}
				<!-- Motif à continuer : l'élève pose jetons ou allumettes, sa grille est la réponse -->
				{@const caseIndex = node.caseIndex}
				{@const state = inputStates[caseIndex]}
				{@const expected = blanks[caseIndex]?.expectedAnswer}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : l'étape attendue dessinée -->
					<BuildAnswer
						kind="motif"
						source={node.source}
						answer={null}
						status="solution"
						expected={expected === undefined ? undefined : [expected]}
					/>
				{:else}
					<div data-construire-case={caseIndex}>
						{#key node.source}
							<Motif
								{node}
								expected={flashMode ? undefined : expected}
								answer={{
									value: state?.value ?? '',
									isCorrect: flashMode ? null : (state?.isCorrect ?? null),
									disabled: flashMode || effectiveDisabled,
									onChange: (value) => handleInputChange(caseIndex, value)
								}}
							/>
						{/key}
					</div>
				{/if}
			{:else if node.type === 'tableur' && node.caseIndex !== undefined && node.spec !== null}
				<!-- Formule de tableur : une case par cellule ? (N, N + 1…), la formule tapée est la réponse -->
				{@const firstCase = node.caseIndex}
				{@const caseCount = node.spec.cases.length}
				{@const expected = node.spec.cases.map(
					(_, k) => blanks[firstCase + k]?.expectedAnswer ?? ''
				)}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : la feuille avec les formules de l'auteur -->
					<BuildAnswer
						kind="tableur"
						source={node.source}
						answer={null}
						status="solution"
						{expected}
					/>
				{:else}
					<div data-construire-case={firstCase} data-construire-cases={caseCount}>
						{#key node.source}
							<Tableur
								{node}
								expected={flashMode ? undefined : expected}
								answers={node.spec.cases.map((_, k) => ({
									value: inputStates[firstCase + k]?.value ?? '',
									isCorrect: flashMode ? null : (inputStates[firstCase + k]?.isCorrect ?? null),
									disabled: flashMode || effectiveDisabled,
									onChange: (value: string) => handleInputChange(firstCase + k, value)
								}))}
							/>
						{/key}
					</div>
				{/if}
			{:else if node.type === 'yohaku' && node.caseIndex !== undefined && node.spec !== null}
				<!-- Grille yohaku : l'élève remplit des champs, ses valeurs en tableau sont la réponse -->
				{@const caseIndex = node.caseIndex}
				{@const state = inputStates[caseIndex]}
				{@const expected = blanks[caseIndex]?.expectedAnswer}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : une grille juste et la mention des autres -->
					<BuildAnswer
						kind="yohaku"
						source={node.source}
						answer={null}
						status="solution"
						expected={expected === undefined ? undefined : [expected]}
					/>
				{:else}
					<div data-construire-case={caseIndex}>
						{#key node.source}
							<Yohaku
								{node}
								expected={flashMode ? undefined : expected}
								answer={{
									value: state?.value ?? '',
									isCorrect: flashMode ? null : (state?.isCorrect ?? null),
									disabled: flashMode || effectiveDisabled,
									onChange: (value) => handleInputChange(caseIndex, value)
								}}
							/>
						{/key}
					</div>
				{/if}
			{:else if node.type === 'echiquier' && node.caseIndex !== undefined && node.spec !== null}
				<!-- Échiquier : l'élève construit le tableau avec des listes, le tableau en JSON est la réponse -->
				{@const caseIndex = node.caseIndex}
				{@const state = inputStates[caseIndex]}
				{@const expected = blanks[caseIndex]?.expectedAnswer}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : le tableau de l'auteur, l'ordre ne compte pas -->
					<BuildAnswer
						kind="echiquier"
						source={node.source}
						answer={null}
						status="solution"
						expected={expected === undefined ? undefined : [expected]}
					/>
				{:else}
					<div data-construire-case={caseIndex}>
						{#key node.source}
							<Echiquier
								{node}
								expected={flashMode ? undefined : expected}
								answer={{
									value: state?.value ?? '',
									isCorrect: flashMode ? null : (state?.isCorrect ?? null),
									disabled: flashMode || effectiveDisabled,
									onChange: (value) => handleInputChange(caseIndex, value)
								}}
							/>
						{/key}
					</div>
				{/if}
			{:else if node.type === 'python-a-ecrire' && node.caseIndex !== undefined && node.spec !== null}
				<!-- Programme Python : l'élève écrit sa fonction ; « Valider » la fait tourner avant de juger -->
				{@const caseIndex = node.caseIndex}
				{@const state = inputStates[caseIndex]}
				{@const expected = blanks[caseIndex]?.expectedAnswer}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : la solution de l'auteur en bloc de code -->
					<BuildAnswer
						kind="python"
						source={node.source}
						answer={null}
						status="solution"
						expected={expected === undefined ? undefined : [expected]}
					/>
				{:else}
					<div data-construire-case={caseIndex}>
						<!-- Autre question, autre bloc : l'éditeur est recréé avec son départ -->
						{#key node.source}
							<PythonCaseInput
								spec={node.spec}
								expected={flashMode ? undefined : expected}
								value={state?.value ?? ''}
								isCorrect={flashMode ? null : (state?.isCorrect ?? null)}
								disabled={flashMode || effectiveDisabled}
								onChange={(value) => handleInputChange(caseIndex, value)}
							/>
						{/key}
					</div>
				{/if}
			{:else if node.type === 'calcul' && node.caseIndex !== undefined && node.spec !== null}
				<!-- Programme de calcul : l'élève assemble des blocs, son programme écrit en texte est la réponse -->
				{@const caseIndex = node.caseIndex}
				{@const state = inputStates[caseIndex]}
				{@const expected = blanks[caseIndex]?.expectedAnswer}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : un programme juste et ce qu'il affiche -->
					<BuildAnswer
						kind="calcul"
						source={node.source}
						answer={null}
						status="solution"
						expected={expected === undefined ? undefined : [expected]}
					/>
				{:else}
					<div data-construire-case={caseIndex}>
						<!-- Autre question, autre bloc : la carte est recréée (les blocs sont chargés au montage) -->
						{#key node.source}
							<CalculProgramme
								{node}
								answer={{
									value: state?.value ?? '',
									isCorrect: flashMode ? null : (state?.isCorrect ?? null),
									disabled: flashMode || effectiveDisabled,
									onChange: (value) => handleInputChange(caseIndex, value)
								}}
							/>
						{/key}
					</div>
				{/if}
			{:else if node.type === 'horloge' && node.caseIndex !== undefined && node.spec?.placer !== undefined}
				<!-- Horloge à placer : l'élève pose les deux aiguilles, leurs crans sont la réponse -->
				{@const caseIndex = node.caseIndex}
				{@const state = inputStates[caseIndex]}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : le cadran à l'heure juste -->
					<BuildAnswer kind="horloge" source={node.source} answer={null} status="solution" />
				{:else}
					<div data-construire-case={caseIndex}>
						<HorlogePlacer
							{node}
							answer={{
								value: state?.value ?? '',
								isCorrect: flashMode ? null : (state?.isCorrect ?? null),
								disabled: flashMode || effectiveDisabled,
								onChange: (value) => handleInputChange(caseIndex, value)
							}}
						/>
					</div>
				{/if}
			{:else if node.type === 'partage' && node.caseIndex !== undefined && node.spec?.colorier !== undefined}
				<!-- Figure à colorier : l'élève colorie des parts, leurs rangs sont la réponse -->
				{@const caseIndex = node.caseIndex}
				{@const state = inputStates[caseIndex]}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : la figure juste, les premières parts coloriées -->
					<BuildAnswer kind="partage" source={node.source} answer={null} status="solution" />
				{:else}
					<div data-construire-case={caseIndex}>
						<PartageColorier
							{node}
							answer={{
								value: state?.value ?? '',
								isCorrect: flashMode ? null : (state?.isCorrect ?? null),
								disabled: flashMode || effectiveDisabled,
								onChange: (value) => handleInputChange(caseIndex, value)
							}}
						/>
					</div>
				{/if}
			{:else if node.type === 'espace' && node.genre === 'patron' && node.caseIndex !== undefined && node.spec?.task !== undefined && node.errors.length === 0}
				<!-- Patron à geste : l'élève touche des faces, ou pose les faces manquantes -->
				{@const caseIndex = node.caseIndex}
				{@const state = inputStates[caseIndex]}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : les faces attendues, ou le patron du prof -->
					<BuildAnswer kind="patron" source={node.source} answer={null} status="solution" />
				{:else}
					<div data-construire-case={caseIndex}>
						<PatronGeste
							{node}
							answer={{
								value: state?.value ?? '',
								isCorrect: flashMode ? null : (state?.isCorrect ?? null),
								disabled: flashMode || effectiveDisabled,
								onChange: (value) => handleInputChange(caseIndex, value)
							}}
						/>
					</div>
				{/if}
			{:else if node.type === 'espace' && node.genre === 'solide' && node.caseIndex !== undefined && node.spec?.task !== undefined && node.errors.length === 0}
				<!-- Vecteur à tracer sur un solide : l'élève touche l'origine puis l'extrémité -->
				{@const caseIndex = node.caseIndex}
				{@const state = inputStates[caseIndex]}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : la flèche attendue -->
					<BuildAnswer kind="solide" source={node.source} answer={null} status="solution" />
				{:else}
					<div data-construire-case={caseIndex}>
						<SolideGeste
							{node}
							answer={{
								value: state?.value ?? '',
								isCorrect: flashMode ? null : (state?.isCorrect ?? null),
								disabled: flashMode || effectiveDisabled,
								onChange: (value) => handleInputChange(caseIndex, value)
							}}
						/>
					</div>
				{/if}
			{:else if node.type === 'espace' && node.genre === 'cubes' && node.caseIndex !== undefined && node.spec?.task !== undefined && node.errors.length === 0}
				<!-- Assemblage de cubes à geste : l'élève colorie une vue ou écrit les hauteurs -->
				{@const caseIndex = node.caseIndex}
				{@const state = inputStates[caseIndex]}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : la vue coloriée, ou les hauteurs du bloc -->
					<BuildAnswer kind="cubes" source={node.source} answer={null} status="solution" />
				{:else}
					<div data-construire-case={caseIndex}>
						<CubesGeste
							{node}
							answer={{
								value: state?.value ?? '',
								isCorrect: flashMode ? null : (state?.isCorrect ?? null),
								disabled: flashMode || effectiveDisabled,
								onChange: (value) => handleInputChange(caseIndex, value)
							}}
						/>
					</div>
				{/if}
			{:else if node.type === 'collection' && node.caseIndex !== undefined && node.spec?.build !== undefined}
				<!-- Collection à construire : l'élève pose barres et cubes, la valeur posée est la réponse -->
				{@const caseIndex = node.caseIndex}
				{@const state = inputStates[caseIndex]}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : une construction juste (le moins d'objets), sans réserve -->
					<BuildAnswer kind="collection" source={node.source} answer={null} status="solution" />
				{:else}
					<div data-construire-case={caseIndex}>
						<Collection
							{node}
							answer={{
								value: state?.value ?? '',
								isCorrect: flashMode ? null : (state?.isCorrect ?? null),
								disabled: flashMode || effectiveDisabled,
								onChange: (value) => handleInputChange(caseIndex, value)
							}}
						/>
					</div>
				{/if}
			{:else if node.type === 'monnaie' && node.caseIndex !== undefined && node.spec?.build !== undefined && node.spec.reserve !== undefined}
				<!-- Monnaie à construire : l'élève pose pièces et billets, la somme posée est la réponse -->
				{@const caseIndex = node.caseIndex}
				{@const state = inputStates[caseIndex]}
				{#if showCorrectAnswers}
					<!-- Bonne réponse : une construction juste (le moins d'objets avec la réserve), sans réserve -->
					<BuildAnswer kind="monnaie" source={node.source} answer={null} status="solution" />
				{:else}
					<div data-construire-case={caseIndex}>
						<Monnaie
							{node}
							answer={{
								value: state?.value ?? '',
								isCorrect: flashMode ? null : (state?.isCorrect ?? null),
								disabled: flashMode || effectiveDisabled,
								onChange: (value) => handleInputChange(caseIndex, value)
							}}
						/>
					</div>
				{/if}
			{:else if node.type === 'figure' && node.construction?.caseIndex !== undefined}
				<!-- Case « figure » (```figure-a-completer) : l'élève trace sur la figure de départ.
				     Figure de travail (```figure-de-travail) : jamais notée, ni verte ni rouge -->
				{@const caseIndex = node.construction.caseIndex}
				{@const state = inputStates[caseIndex]}
				{@const work = node.construction.work === true}
				{#if flashMode}
					<FigureBlock {node} />
				{:else if showCorrectAnswers}
					<FigureBlock {node} showSolution />
				{:else}
					<FigureBlock
						{node}
						answer={{
							value: state?.value ?? '',
							isCorrect: work ? null : (state?.isCorrect ?? null),
							disabled: effectiveDisabled,
							onChange: (value) => handleInputChange(caseIndex, value)
						}}
					/>
				{/if}
			{:else if node.type === 'choice' && node.caseIndex !== undefined && blanks[node.caseIndex]?.choice}
				<!-- Case « choix » : les choix à l'endroit du bloc, ronds (une réponse) ou carrés -->
				{@const caseIndex = node.caseIndex}
				{@const state = inputStates[caseIndex]}
				{@const validated = (state?.isCorrect ?? null) !== null}
				{@const answerKnown = correctPositions(caseIndex).length > 0}
				{#if flashMode}
					<ChoiceBlock {node} />
				{:else}
					<MultipleChoiceInput
						choices={choiceInputItems(node, caseIndex)}
						selectedIndexes={showCorrectAnswers
							? correctPositions(caseIndex)
							: checkedPositions(caseIndex, state?.value ?? '')}
						multipleAnswers={node.multiple}
						disabled={effectiveDisabled || validated}
						showValidation={answerKnown && (showCorrectAnswers || validated)}
						label={`Case ${caseIndex + 1} : choix`}
						onSelectionChange={(positions) => handleChoiceChange(caseIndex, positions)}
						{genericFunctions}
					/>
				{/if}
			{:else if node.type === 'variation-table' && isTableToFill(node)}
				<!-- Tableau de signes à compléter : une case par cellule cachée (N, N + 1…, ordre
				     de lecture). Flash : cellules vides ; bonne réponse : cellules remplies -->
				{#if flashMode}
					<VariationTable {node} />
				{:else if showCorrectAnswers}
					<!-- Réponses lues dans les cases : un énoncé masqué ne les porte pas -->
					<VariationTable
						{node}
						hiddenCells="filled"
						answers={(node.cases ?? []).map(
							(_, k) => blanks[node.caseIndex + k]?.expectedAnswer ?? ''
						)}
					/>
				{:else}
					{@const first = node.caseIndex}
					<VariationTable {node}>
						{#snippet cell(hidden: HiddenCell)}
							{@render signTableCellContent(first, hidden)}
						{/snippet}
					</VariationTable>
				{/if}
			{:else if node.type === 'schema-barres' && isSchemaToFill(node)}
				<!-- Schéma en barres à compléter : une case par nombre caché (N, N + 1…, ordre
				     de lecture), posée dans le dessin. Flash : cadres vides ; bonne réponse :
				     nombres écrits -->
				{#if flashMode}
					<SchemaBarres {node} />
				{:else if showCorrectAnswers}
					<SchemaBarres
						{node}
						fill={(node.spec?.cases ?? []).map(
							(_, k) =>
								blanks[node.caseIndex + k]?.expectedAnswerLatex ??
								blanks[node.caseIndex + k]?.expectedAnswer ??
								''
						)}
					/>
				{:else}
					{@const first = node.caseIndex}
					<SchemaBarres {node}>
						{#snippet cell(rank: number)}
							{@render schemaCellContent(first + rank)}
						{/snippet}
					</SchemaBarres>
				{/if}
			{:else if node.type === 'image'}
				<ImageDisplay
					src={node.src}
					alt={node.alt}
					title={node.title}
					sizeClass={node.sizeClass}
					widthPercent={node.widthPercent}
					alignment={node.alignment}
					caption={node.caption}
				/>
			{:else if node.type === 'heading'}
				<HeadingNode level={node.level} children={node.children} />
			{:else if node.type === 'table' && tableHasBlanks(node, blanksCapitalPairs())}
				<!-- `relative` : les éléments en position absolue des champs MathLive (libellés
				     pour lecteur d'écran) restent dans le cadre défilant, sinon la page déborde ;
				     `table-with-blanks` : cellules resserrées au téléphone (style plus bas) -->
				<TableNode
					header={node.header}
					rows={node.rows}
					alignments={node.alignments}
					transpose={node.transpose}
					cross={node.cross}
					{genericFunctions}
					customCell={blankCell}
					class="table-with-blanks relative"
				/>
			{:else}
				<!-- Blocs sans trou (courbe, tableau, code, liste…) : rendus tels quels -->
				<StaticBlockNode {node} />
			{/if}
		{/each}
	{/if}

	<!-- Cases « expression, ou bien : impossible » : un bouton par case, état = marque de la case -->
	{#if impossibleBlanks.length > 0 && !flashMode}
		<div class="mt-2 flex flex-wrap gap-2">
			{#each impossibleBlanks as { index, label } (index)}
				{@const pressed = isImpossiblePressed(index)}
				<button
					type="button"
					class="impossible-toggle"
					aria-pressed={pressed}
					disabled={effectiveDisabled}
					onclick={() => toggleImpossible(index)}
				>
					{impossibleBlanks.length > 1 ? `Case ${index + 1} : ${label}` : label}
				</button>
			{/each}
		</div>
	{/if}

	<!-- Messages par blanc (après correction) -->
	<div role="status" aria-live="polite" aria-label="Messages par blanc">
		{#if blankMessages.length > 0}
			<ul class="mt-2 space-y-1 text-sm text-destructive">
				{#each blankMessages as { blankNumber, message } (blankNumber)}
					<li>
						<span class="font-semibold">Blanc {blankNumber}&nbsp;:</span>
						<!-- Message écrit par un auteur (règle) : peut contenir une formule `$x>0$` -->
						<InlineMarkdown content={message} {genericFunctions} />
					</li>
				{/each}
			</ul>
		{/if}
	</div>
</div>

<style>
	/* Bouton « impossible » : contour sobre, plein quand il est enfoncé ; cible tactile ≥ 44 px */
	.impossible-toggle {
		min-height: 2.75rem;
		padding: 0.25rem 1rem;
		border: 1px solid var(--color-border);
		border-radius: var(--radius-md, 0.5rem);
		background: var(--color-background);
		color: var(--color-foreground);
		font-size: 0.95rem;
		cursor: pointer;
	}

	.impossible-toggle[aria-pressed='true'] {
		border-color: var(--color-primary);
		background: var(--color-primary);
		color: var(--color-primary-foreground);
	}

	.impossible-toggle:focus-visible {
		outline: 2px solid var(--color-ring);
		outline-offset: 2px;
	}

	.impossible-toggle:disabled {
		opacity: 0.5;
		cursor: not-allowed;
	}

	.fill-blanks-container {
		width: 100%;
	}

	/* Séries : la ligne de réponse centrée sous l'énoncé, la consigne sans case non */
	.center-blanks :global(p:has(math-field)) {
		text-align: center;
	}

	/* Case dans une cellule étroite : largeur minimale lisible, sans retour à la ligne */
	:global(.table-blank-cell) {
		white-space: nowrap;
	}

	:global(.table-blank-cell math-field) {
		min-width: 2.5em;
	}

	/* Cases à écrire : sans le bouton ☰ de MathLive, partout (panier-test-ux,
	   décision 5) ; le clic droit ouvre toujours le menu */
	.fill-blanks-container :global(math-field::part(menu-toggle)) {
		display: none;
	}

	/* Tableau à cases sur écran étroit (outil n° 57) : cellules et cases resserrées, comme
	   le tableau de variations à compléter (5 colonnes de 5e tiennent dans un iPhone) */
	@media (max-width: 30rem) {
		:global(.table-with-blanks :is(th, td)) {
			padding-inline: 0.25em;
		}

		:global(.table-blank-cell math-field) {
			padding: 2px;
			margin: 0;
		}
	}

	/* Écran tactile : pas de bouton clavier dans la case — la toucher ouvre le clavier,
	   « Fermer le clavier » (MathKeyboardClose) le referme. Gagne 60 px par case. */
	@media (pointer: coarse) {
		:global(.table-blank-cell math-field::part(virtual-keyboard-toggle)) {
			display: none;
		}
	}
</style>
