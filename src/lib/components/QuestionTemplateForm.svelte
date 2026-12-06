<!--
	Question Template Form Component
	=================================

	Main orchestrator for creating/editing question templates.

	FEATURES:
	- Type selection (fill-in-blanks, course card ; un QCM est une case choix)
	- Dynamic form fields based on question type
	- Variable editor with syntax helpers
	- Content field editor for statement/correction
	- Answer editor (varies by type)
	- Grade level multi-select
	- Live preview of generated instances
	- JSON viewer for debugging

	PROPS:
	- template?: QuestionTemplate (for editing)
	- onSave: (template) => void | Promise<boolean> (`false` = refusé par le serveur)
	- onCancel: () => void
	- isSubmitting: boolean
	- serverErrors?: string[] (raisons du dernier refus, dans « Erreurs à corriger »)

	BOUTONS : brouillon → « Enregistrer brouillon », « Publier » ; publié → « Enregistrer »
	(reste publié, contrôle complet du serveur), « Repasser en brouillon » (confirmation).
-->

<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	import type {
		QuestionTemplate,
		QuestionVariation,
		QuestionCorrection,
		QuestionType,
		QuestionVariable,
		TemplateBlank,
		GradeLevel,
		RequiredForm,
		BlankDefaults,
		SharedVariationDefaults,
		ConstraintMode,
		TestSpec
	} from '#lib/questions/types.ts';
	import {
		COMPLEX_FORMS,
		EQUATION_FORMS,
		PRIME_FACTOR_FORMS,
		EXACT_FORMS,
		getQuestionType
	} from '#lib/questions/types.ts';
	import type { DisplayOptions } from '#lib/ubumark/parameterization/display-options.ts';
	import { questionTemplateSchema } from '#lib/questions/template-schema.ts';
	import {
		formatGenericFunctionNames,
		genericFunctionNamesSchema,
		parseGenericFunctionNames
	} from '#lib/questions/generic-functions.ts';
	import {
		capitalPairsChoiceItems,
		capitalPairsContextOf,
		capitalPairsToWrite,
		capitalPairsChoiceOf,
		type CapitalPairsChoice
	} from '#lib/questions/capital-pairs.ts';
	import { figureNameWarnings } from '#lib/questions/figure-name-check.ts';
	import { CONSTRAINT_IDS } from '#lib/questions/constraint-constants.ts';
	import {
		ACCEPTABLE_PLACEHOLDER,
		FORM_MESSAGE_PLACEHOLDER,
		REQUIRED_FORM_OPTIONS,
		acceptableOf,
		customRequiredForm,
		messageOf
	} from '#lib/questions/form-options.ts';
	import {
		applyCourseQuestionOption,
		readCourseQuestionOption
	} from '#lib/questions/course-question.ts';
	import { GRADE_CODES, GRADES } from '#lib/types/grades.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';

	import VariableEditor from './VariableEditor.svelte';
	import { MarkdownEditor } from '#lib/components/markdown/index.ts';
	import AnswerEditor from './AnswerEditor.svelte';
	import MySelect from './MySelect.svelte';
	import MyCheckbox from './MyCheckbox.svelte';
	import CourseQuestionToggle from './CourseQuestionToggle.svelte';
	import CalculatorOptionEditor from './calculator/CalculatorOptionEditor.svelte';
	import {
		applyCalculatorOption,
		readCalculatorOption,
		type CalculatorOption
	} from '#lib/calculator/question.ts';
	import { CALCULATOR_IN_QUESTIONS_OPEN } from '#lib/calculator/question-open.ts';
	import PrecisionEditor from './PrecisionEditor.svelte';
	import { templateMarkdown, type TemplateMarkdown } from '#lib/ubumark/index.ts';
	import ClassificationNodePicker from './questions/ClassificationNodePicker.svelte';
	import { indexNodes, placeOfNode, type TreeNode } from '#lib/questions/classification-tree.ts';
	import * as Dialog from '#lib/components/ui/dialog/index.ts';
	import * as Collapsible from '#lib/components/ui/collapsible/index.ts';
	import { onMount } from 'svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';

	// Lazy-loaded heavy components to reduce initial bundle size
	let RichTextEditor = $state<any>(null); // eslint-disable-line @typescript-eslint/no-explicit-any
	let QuestionPreview = $state<any>(null); // eslint-disable-line @typescript-eslint/no-explicit-any

	let JsonEditorComponent = $state<any>(null); // eslint-disable-line @typescript-eslint/no-explicit-any
	let loadedComponents = $state({
		richText: false,
		preview: false,

		jsonEditor: false
	});
	import {
		X,
		Plus,
		Trash2,
		Copy,
		FileText,
		CheckCircle2,
		ChevronDown,
		CircleQuestionMark,
		Braces,
		FlaskConical,
		BookOpen
	} from '@lucide/svelte';
	import QuestionTemplateHelpDialogs from './QuestionTemplateHelpDialogs.svelte';
	import { page } from '$app/state';
	import { resolvePath } from '#lib/navigation/resolve-path.ts';
	import DisplayOptionsEditor from './DisplayOptionsEditor.svelte';
	import ValidationOptionsEditor from './ValidationOptionsEditor.svelte';
	import SharedFieldsEditor from './SharedFieldsEditor.svelte';
	import {
		calculusBlankDefaults,
		calculusEditorState
	} from '#lib/questions/calculus/calculus-editor.ts';
	import TestSpecEditor from './questions/TestSpecEditor.svelte';
	import AnswerAssumptionsEditor from './questions/AnswerAssumptionsEditor.svelte';
	import { DEFAULT_IMPOSSIBLE_LABEL } from '#lib/questions/impossible-answer.ts';
	import { choiceAnswerCountErrors } from '#lib/questions/validators/choice-answer-count.ts';
	import {
		assumptionsToRows,
		duplicateAssumptionMessage,
		rowsToAssumptions,
		templateDrawnVariableNames,
		validateAssumptionRows,
		type AnswerAssumptionRow
	} from '#lib/questions/answer-assumptions.ts';

	interface Props {
		template?: QuestionTemplate;
		onSave: (
			template: Omit<QuestionTemplate, 'id' | 'created_at' | 'updated_at' | 'created_by'>,
			options?: { silent?: boolean }
			// `false` = refusé par le serveur : la publication est annulée côté formulaire
		) => void | Promise<boolean>;
		onCancel: () => void;
		isSubmitting: boolean;
		/** Nœuds non archivés de l'arbre des notions (champ « Rangé dans ») */
		nodes?: TreeNode[];
		/** Raisons du dernier refus du serveur (contrôle de publication), affichées avec les erreurs */
		serverErrors?: string[];
	}

	let { template, onSave, onCancel, isSubmitting, nodes = [], serverErrors = [] }: Props = $props();

	// Snapshot of the initial template prop for $state initializers.
	// This form initializes once from the prop and then evolves independently;
	// using a non-reactive alias avoids state_referenced_locally warnings.
	// svelte-ignore state_referenced_locally
	const initialTemplate = template;

	// Shared configuration state
	// Infer type from structure when editing existing template
	let questionType = $state<QuestionType>(
		initialTemplate ? getQuestionType({ options: initialTemplate.options }) : 'fill_in_blanks'
	);
	let grades = $state<GradeLevel[]>(initialTemplate?.grades || []);
	let delay = $state<number | undefined>(initialTemplate?.delay);

	// Exercise instruction (shared, optional)
	let exerciseInstruction = $state<string | undefined>(initialTemplate?.exerciseInstruction);

	// Title and description (shared)
	let title = $state<string>(initialTemplate?.title || '');
	let description = $state<string>(initialTemplate?.description || '');

	// Rangement : nœud de l'arbre des notions (notion ou sous-notion), facultatif.
	let classificationNodeId = $state<string | null>(initialTemplate?.classification_node_id ?? null);
	// Ancien thème / domaine d'un modèle existant : jamais modifiés ni envoyés (ils restent
	// en base pour les anciens liens), mais le contexte de certaines aides en dépend encore.
	let level = $state<number>(initialTemplate?.level || 1);
	let status = $state<'draft' | 'published'>(initialTemplate?.status || 'draft');

	// Test specs
	let testSpecs = $state<TestSpec[]>(initialTemplate?.testSpecs ?? []);
	let testSpecMode = $state(false);

	// Branche et notion du nœud choisi : contexte de la suggestion « n ∈ ℕ » (Suites)
	const nodesById = $derived(indexNodes(nodes));
	const chosenPlace = $derived(placeOfNode(classificationNodeId, nodesById));

	// Lazy loading functions for heavy components
	async function loadRichTextEditor() {
		if (!loadedComponents.richText) {
			const module = await import('./rich-text/RichTextEditor.svelte');
			RichTextEditor = module.default;
			loadedComponents.richText = true;
		}
	}

	async function loadQuestionPreview() {
		if (!loadedComponents.preview) {
			const module = await import('./QuestionPreview.svelte');
			QuestionPreview = module.default;
			loadedComponents.preview = true;
		}
	}

	async function loadJsonEditor() {
		if (!loadedComponents.jsonEditor) {
			const module = await import('#lib/components/JsonEditor.svelte');
			JsonEditorComponent = module.default;
			loadedComponents.jsonEditor = true;
		}
	}

	// JSON raw editing mode
	let jsonMode = $state(false);
	let jsonString = $state('');
	let jsonValid = $state(true);
	let _jsonErrors = $state<string[]>([]);

	// Load preview component on mount
	onMount(() => {
		loadQuestionPreview();
	});

	// Default display options state
	let displayShuffleTerms = $state(initialTemplate?.defaultDisplayOptions?.shuffleTerms ?? false);
	let displayShuffleFactors = $state(
		initialTemplate?.defaultDisplayOptions?.shuffleFactors ?? false
	);
	let displayShuffleTermsAndFactors = $state(
		initialTemplate?.defaultDisplayOptions?.shuffleTermsAndFactors ?? false
	);
	let displayShallowShuffleTerms = $state(
		initialTemplate?.defaultDisplayOptions?.shallowShuffleTerms ?? false
	);
	let displayShallowShuffleFactors = $state(
		initialTemplate?.defaultDisplayOptions?.shallowShuffleFactors ?? false
	);
	let displayRemoveNullTerms = $state(
		initialTemplate?.defaultDisplayOptions?.removeNullTerms ?? false
	);
	let displayRemoveUnnecessaryBrackets = $state(
		initialTemplate?.defaultDisplayOptions?.removeUnnecessaryBrackets ?? false
	);
	let displayRemoveSpaces = $state(initialTemplate?.defaultDisplayOptions?.removeSpaces ?? false);

	// Template options state
	let optOrderIndependent = $state(initialTemplate?.options?.orderIndependent ?? false);
	// Question de cours (Q110 b) : marqueur d'intention, forcé pour une carte de cours
	let optCourseQuestion = $state(readCourseQuestionOption(initialTemplate?.options));
	// Calculatrice (chantier calculatrice, K3) : préréglage et applications, `null` sans elle
	let optCalculator = $state<CalculatorOption | null>(
		readCalculatorOption(initialTemplate?.options)
	);
	let optAllowBracketsInFirstNegativeTerm = $state(
		initialTemplate?.options?.constraints?.allowBracketsInFirstNegativeTerm ?? false
	);
	// Espaces de groupement exigées dès 4 chiffres (règle de l'école, numération)
	let optSpacesFromFourDigits = $state(
		initialTemplate?.options?.constraints?.spacesFromFourDigits ?? false
	);

	// Constraint states
	let constraintModes = $state<Record<string, string>>(
		Object.fromEntries(
			CONSTRAINT_IDS.map((id) => [id, initialTemplate?.options?.constraints?.[id] || ''])
		)
	);

	// Hypothèses de l'énoncé (ADR 0012) : lignes de l'éditeur
	let assumptionRows = $state<AnswerAssumptionRow[]>(
		assumptionsToRows(initialTemplate?.options?.answerAssumptions)
	);

	// Current options (derived for TestSpecEditor)
	let currentOptions = $derived.by(() => {
		const opts: QuestionTemplate['options'] = {};
		if (optOrderIndependent) opts.orderIndependent = true;
		// Les specs doivent être jugées avec les hypothèses, comme les élèves
		const answerAssumptions = rowsToAssumptions(assumptionRows);
		if (answerAssumptions) opts.answerAssumptions = answerAssumptions;
		const constraints: NonNullable<NonNullable<QuestionTemplate['options']>['constraints']> = {};
		for (const id of CONSTRAINT_IDS) {
			if (constraintModes[id]) {
				(constraints as Record<string, string>)[id] = constraintModes[id];
			}
		}
		if (optAllowBracketsInFirstNegativeTerm) constraints.allowBracketsInFirstNegativeTerm = true;
		if (optSpacesFromFourDigits) constraints.spacesFromFourDigits = true;
		if (Object.keys(constraints).length > 0) opts.constraints = constraints;
		return Object.keys(opts).length > 0 ? opts : undefined;
	});

	// Shared variables (resolved before per-variation variables)
	let sharedVariables = $state<QuestionVariable[]>(initialTemplate?.shared?.variables || []);
	let sharedStatement = $state(templateMarkdown(initialTemplate?.shared?.statement || ''));
	let sharedCorrectionString = $state(correctionToString(initialTemplate?.shared?.correction));
	// La correction partagée telle que chargée : ce que le formulaire n'édite pas
	// (`feedback`, `generatedSteps`) est rendu tel quel à l'enregistrement
	let sharedCorrectionLoaded: QuestionCorrection | undefined = initialTemplate?.shared?.correction;
	let sharedRequiredFormSelect = $state<string>(
		initialTemplate?.shared?.requiredForm
			? typeof initialTemplate.shared.requiredForm === 'string'
				? initialTemplate.shared.requiredForm
				: 'custom'
			: ''
	);
	let sharedRequiredFormPattern = $state(
		initialTemplate?.shared?.requiredForm && typeof initialTemplate.shared.requiredForm === 'object'
			? initialTemplate.shared.requiredForm.pattern
			: ''
	);
	let sharedRequiredFormAcceptable = $state(acceptableOf(initialTemplate?.shared?.requiredForm));
	let sharedRequiredFormMessage = $state(messageOf(initialTemplate?.shared?.requiredForm));
	let sharedBlankPrecision = $state(
		initialTemplate?.shared?.blankDefaults?.precision ?? { type: 'none' as const }
	);
	let sharedBlankRequiredFormSelect = $state<string>(
		initialTemplate?.shared?.blankDefaults?.requiredForm
			? typeof initialTemplate.shared.blankDefaults.requiredForm === 'string'
				? initialTemplate.shared.blankDefaults.requiredForm
				: 'custom'
			: ''
	);
	let sharedBlankRequiredFormPattern = $state(
		initialTemplate?.shared?.blankDefaults?.requiredForm &&
			typeof initialTemplate.shared.blankDefaults.requiredForm === 'object'
			? initialTemplate.shared.blankDefaults.requiredForm.pattern
			: ''
	);
	let sharedBlankRequiredFormAcceptable = $state(
		acceptableOf(initialTemplate?.shared?.blankDefaults?.requiredForm)
	);
	let sharedBlankRequiredFormMessage = $state(
		messageOf(initialTemplate?.shared?.blankDefaults?.requiredForm)
	);
	let sharedBlankUnitExpected = $state(
		initialTemplate?.shared?.blankDefaults?.unit?.expected ?? false
	);
	let sharedBlankUnitRequired = $state(
		initialTemplate?.shared?.blankDefaults?.unit?.required || ''
	);
	// Pas de contrôle dans le formulaire : conservé tel quel pour ne pas le perdre à la sauvegarde
	let sharedBlankRulesSuffice = $state(
		initialTemplate?.shared?.blankDefaults?.rulesSuffice ?? false
	);
	let sharedBlankAcceptDecimal = $state(
		initialTemplate?.shared?.blankDefaults?.acceptDecimal ?? false
	);
	// Argument d'un complexe : une réponse juste à 2kπ près est juste
	let sharedBlankAngleModulo = $state(
		initialTemplate?.shared?.blankDefaults?.angleModulo === '2pi'
	);
	let sharedBlankAcceptCombinatorial = $state(
		initialTemplate?.shared?.blankDefaults?.acceptCombinatorialNotation ?? false
	);
	let sharedBlankAcceptPercent = $state(
		initialTemplate?.shared?.blankDefaults?.acceptPercent ?? false
	);
	let sharedBlankIntervals = $state(
		initialTemplate?.shared?.blankDefaults?.answerKind === 'intervalles'
	);
	// Intervalle de croissance, de convexité : une borne fermée attendue peut être ouverte
	let sharedBlankOpenableBounds = $state(
		initialTemplate?.shared?.blankDefaults?.openableBounds === true
	);
	let sharedBlankEquation = $state(
		initialTemplate?.shared?.blankDefaults?.answerKind === 'equation'
	);
	let sharedBlankVector = $state(initialTemplate?.shared?.blankDefaults?.answerKind === 'vecteur');
	let sharedBlankVectorCollinear = $state(
		initialTemplate?.shared?.blankDefaults?.vectorMode === 'colineaire'
	);
	let sharedBlankMatrix = $state(initialTemplate?.shared?.blankDefaults?.answerKind === 'matrice');
	// Bouton « impossible » d'une case ordinaire (la réponse peut ne pas exister)
	let sharedBlankImpossible = $state(
		initialTemplate?.shared?.blankDefaults?.impossibleLabel !== undefined
	);
	let sharedBlankImpossibleLabel = $state(
		initialTemplate?.shared?.blankDefaults?.impossibleLabel ?? DEFAULT_IMPOSSIBLE_LABEL
	);
	// Primitive, solution d'équation différentielle : nature et champs de la case
	let sharedBlankCalculus = $state(calculusEditorState(initialTemplate?.shared?.blankDefaults));
	let sharedValidationRulesJson = $state(
		JSON.stringify(initialTemplate?.shared?.validationRules || [], null, 2)
	);
	let sharedAnswerFormatsJson = $state(
		JSON.stringify(initialTemplate?.shared?.answerFormats || {}, null, 2)
	);
	// Fonctions déclarées (`P, C`) : complètent f, g, h… dans tout le modèle
	let genericFunctionsText = $state(
		formatGenericFunctionNames(initialTemplate?.shared?.genericFunctions)
	);
	// Coefficients nettoyés après le tirage (shared.cleanCoefficients) : 1x → x, +0 retiré
	let cleanCoefficients = $state(initialTemplate?.shared?.cleanCoefficients === true);
	// Sens de deux majuscules collées (shared.capitalPairs) : `auto` = le contexte décide
	let capitalPairsChoice = $state<CapitalPairsChoice>(
		capitalPairsChoiceOf(initialTemplate?.shared?.capitalPairs)
	);
	// Contexte : branche de « Rangé dans » (ADR 0035)
	const capitalPairsContext = $derived(capitalPairsContextOf(chosenPlace?.branch.name));
	// Options de la liste : la première dit ce que donne le contexte
	let capitalPairsItems = $derived(capitalPairsChoiceItems(capitalPairsContext));
	let genericFunctionsError = $derived.by(() => {
		const result = genericFunctionNamesSchema.safeParse(
			parseGenericFunctionNames(genericFunctionsText)
		);
		return result.success ? null : result.error.issues[0].message;
	});

	// Valid required form values (used in buildTemplate)
	const VALID_REQUIRED_FORMS = [
		'product',
		'sum',
		'additionOnly',
		'fraction',
		'reducedFraction',
		'power',
		...EQUATION_FORMS,
		...COMPLEX_FORMS,
		...PRIME_FACTOR_FORMS,
		...EXACT_FORMS
	] as const;

	// Help dialog states
	let titleDescriptionHelpOpen = $state(false);
	let sharedVariableHelpOpen = $state(false);
	let variableHelpOpen = $state(false);
	let exerciseInstructionHelpOpen = $state(false);
	let categorizationHelpOpen = $state(false);
	let variationsHelpOpen = $state(false);
	let statementHelpOpen = $state(false);
	// L'aide à l'écriture est réservée au prof (`reservedAreasHandle`) : un vrai admin y serait refusé
	let isTeacher = $derived(page.data.profile?.role === 'teacher');
	let answerHelpOpen = $state(false);
	let correctionHelpOpen = $state(false);

	// Collapsible states
	let descriptionOpen = $state(false);
	let categorizationOpen = $state(true); // Open by default as it's required
	let correctionOpen = $state(false);
	let statementSectionOpen = $state(true); // Open by default as it's required
	let displayOptionsOpen = $state(false);
	let optionsSectionOpen = $state(false);
	let sharedFieldsOpen = $state(false);
	let variablesOpen = $state(true); // Open by default for ease of use
	let answerSectionOpen = $state(true); // Open by default as it's required

	// Le texte des étapes de la correction, seul champ que le formulaire édite
	function correctionToString(correction: QuestionCorrection | undefined): string {
		return correction?.steps?.join('\n\n') ?? '';
	}

	// Le texte édité redevient les étapes (une par paragraphe, inverse de
	// correctionToString) ; le reste de la correction chargée (`feedback`,
	// `generatedSteps`) est gardé tel quel — l'enregistrement l'effaçait (Q33)
	function stringToCorrection(
		str: string,
		loaded: QuestionCorrection | undefined
	): QuestionCorrection | undefined {
		const { steps: _loadedSteps, ...kept } = loaded ?? {};
		const steps = str
			.trim()
			.split(/\n\n+/)
			.map((s) => templateMarkdown(s.trim()))
			.filter((s) => s);
		const correction: QuestionCorrection = { ...kept, ...(steps.length > 0 ? { steps } : {}) };
		return Object.keys(correction).length > 0 ? correction : undefined;
	}

	// Variations state (NEW)
	// Note: correction is optional, only used if provided
	let variations = $state<QuestionVariation[]>(
		initialTemplate?.variations.map((v) => ({
			...v,
			variables: v.variables || [],
			blanks: v.blanks || [],
			correction: v.correction,
			blankDefaults: { precision: { type: 'none' as const }, ...v.blankDefaults }
		})) || [
			{
				statement: templateMarkdown(''),
				variables: [],
				blanks: [],
				blankDefaults: { precision: { type: 'none' as const } }
			}
		]
	);
	// Garde auteur (Q-A) : un nom de figure attendu en mode longueur ne serait jamais accepté
	let capitalPairsWarnings = $derived(
		figureNameWarnings({
			shared: { capitalPairs: capitalPairsToWrite(capitalPairsChoice, capitalPairsContext) },
			variations
		})
	);

	// Per-variation extra state (correction, overrides, etc.)
	interface VariationExtra {
		correctionString: string;
		validationRulesJson: string;
		answerFormatsJson: string;
		requiredFormSelect: string;
		requiredFormPattern: string;
		requiredFormAcceptable: string;
		requiredFormMessage: string;
		overridesOpen: boolean;
	}

	const DEFAULT_VARIATION_EXTRA: VariationExtra = {
		correctionString: '',
		validationRulesJson: '[]',
		answerFormatsJson: '{}',
		requiredFormSelect: '',
		requiredFormPattern: '',
		requiredFormAcceptable: '',
		requiredFormMessage: '',
		overridesOpen: false
	};

	let variationExtras = $state<VariationExtra[]>(
		initialTemplate?.variations.map((v) => ({
			correctionString: correctionToString(v.correction),
			validationRulesJson: JSON.stringify(v.validationRules || [], null, 2),
			answerFormatsJson: JSON.stringify(v.answerFormats || {}, null, 2),
			requiredFormSelect: v.requiredForm
				? typeof v.requiredForm === 'string'
					? v.requiredForm
					: 'custom'
				: '',
			requiredFormPattern:
				v.requiredForm && typeof v.requiredForm === 'object' ? v.requiredForm.pattern : '',
			requiredFormAcceptable: acceptableOf(v.requiredForm),
			requiredFormMessage: messageOf(v.requiredForm),
			overridesOpen: false
		})) || [{ ...DEFAULT_VARIATION_EXTRA }]
	);

	// Current variation index for editing
	let currentVariationIndex = $state(0);

	// Available grade levels - use GRADE_CODES from unified system
	// GRADE_CODES is already imported from '#lib/types/grades.ts'

	// Question type options
	const QUESTION_TYPES: { value: QuestionType; label: string }[] = [
		{ value: 'fill_in_blanks', label: 'Texte à trous' },
		{ value: 'course_card', label: 'Carte de cours' }
	];

	// Handle grade toggle
	function toggleGrade(grade: GradeLevel) {
		if (grades.includes(grade)) {
			grades = grades.filter((g) => g !== grade);
		} else {
			grades = [...grades, grade];
		}
	}

	// Variation management
	function addVariation() {
		variations = [
			...variations,
			{
				statement: templateMarkdown(''),
				variables: [],
				blanks: [],
				blankDefaults: { precision: { type: 'none' as const } }
			}
		];
		variationExtras = [...variationExtras, { ...DEFAULT_VARIATION_EXTRA }];
		currentVariationIndex = variations.length - 1;
	}

	function removeVariation(index: number) {
		if (variations.length <= 1) return; // Must have at least 1 variation
		variations = variations.filter((_, i) => i !== index);
		variationExtras = variationExtras.filter((_, i) => i !== index);
		if (currentVariationIndex >= variations.length) {
			currentVariationIndex = variations.length - 1;
		}
	}

	function selectVariation(index: number) {
		currentVariationIndex = index;
	}

	// Duplicate variation dialog state
	let showDuplicateDialog = $state(false);
	let duplicateSourceIndex = $state(0);

	function openDuplicateDialog() {
		duplicateSourceIndex = 0; // Default to first variation
		showDuplicateDialog = true;
	}

	function duplicateVariation() {
		if (duplicateSourceIndex < 0 || duplicateSourceIndex >= variations.length) return;
		if (currentVariationIndex < 0 || currentVariationIndex >= variations.length) return;

		// Deep copy the source variation. `variations` is $state, so its entries are
		// state proxies: structuredClone throws DataCloneError on those, while
		// $state.snapshot deep-copies proxies and plain values alike.
		const sourceVariation = variations[duplicateSourceIndex];
		const duplicatedVariation: QuestionVariation = {
			// statement is now a branded string (TemplateMarkdown), so no deep copy needed
			statement: templateMarkdown(sourceVariation.statement ?? ''),
			variables: $state.snapshot(sourceVariation.variables ?? []) as QuestionVariable[],
			// Les étapes viennent de variationExtras ; le reste de la correction est copié
			correction: sourceVariation.correction
				? ($state.snapshot(sourceVariation.correction) as QuestionCorrection)
				: undefined,
			blanks: sourceVariation.blanks
				? ($state.snapshot(sourceVariation.blanks) as TemplateBlank[])
				: [],
			blankDefaults: {
				precision: { type: 'none' as const },
				...(sourceVariation.blankDefaults
					? ($state.snapshot(sourceVariation.blankDefaults) as BlankDefaults)
					: {})
			},
			// Coup de pouce (idée 5)
			...(sourceVariation.hint !== undefined && { hint: sourceVariation.hint }),
			...(sourceVariation.hintFromFirstStep && { hintFromFirstStep: true })
		};

		// Replace the current variation with the duplicated content
		variations = variations.map((v, i) => (i === currentVariationIndex ? duplicatedVariation : v));
		// Also copy the variation extras (correction, overrides)
		variationExtras = variationExtras.map((extra, i) =>
			i === currentVariationIndex ? { ...variationExtras[duplicateSourceIndex] } : extra
		);
		showDuplicateDialog = false;
	}

	// Coup de pouce (idée 5) : texte de l'indice, vide = pas d'indice
	function setHint(index: number, text: string) {
		variations[index].hint = text === '' ? undefined : templateMarkdown(text);
	}

	// Coup de pouce = première étape de la correction (le texte écrit est gardé, ignoré)
	function setHintFromFirstStep(index: number, checked: boolean) {
		variations[index].hintFromFirstStep = checked ? true : undefined;
	}

	// Build template object
	function buildTemplate(): Omit<
		QuestionTemplate,
		'id' | 'created_at' | 'updated_at' | 'created_by'
	> {
		// Build variations with corrections and per-variation overrides
		const cleanedVariations = variations.map((variation, index) => {
			const extra = variationExtras[index] || DEFAULT_VARIATION_EXTRA;

			// Filter out empty variables
			const filteredVars = variation.variables?.filter((v) => v.name && v.expression);

			// Clean blankDefaults: exclude default precision, omit if empty
			let cleanedBlankDefaults: QuestionVariation['blankDefaults'] | undefined;
			if (variation.blankDefaults) {
				const { precision, ...rest } = variation.blankDefaults;
				const withPrecision =
					precision && precision.type !== 'none' ? { precision, ...rest } : rest;
				cleanedBlankDefaults = Object.keys(withPrecision).length > 0 ? withPrecision : undefined;
			}

			// Build cleaned variation without mutating reactive state
			const cleaned: QuestionVariation = {
				...(variation.statement?.trim() ? { statement: variation.statement } : {}),
				...(filteredVars && filteredVars.length > 0 ? { variables: filteredVars } : {}),
				// Copie profonde : elle lit chaque champ des cases (bonne réponse comprise), donc
				// l'aperçu se recalcule quand seule une bonne réponse change (écart E101)
				...(questionType === 'fill_in_blanks' && variation.blanks && variation.blanks.length > 0
					? { blanks: $state.snapshot(variation.blanks) as QuestionVariation['blanks'] }
					: {}),
				...(cleanedBlankDefaults ? { blankDefaults: cleanedBlankDefaults } : {}),
				// Coup de pouce (idée 5) : la case « première étape » l'emporte sur un texte resté
				...(variation.hintFromFirstStep
					? { hintFromFirstStep: true }
					: variation.hint?.trim()
						? { hint: templateMarkdown(variation.hint.trim()) }
						: {}),
				correction: stringToCorrection(
					extra.correctionString,
					variation.correction
						? ($state.snapshot(variation.correction) as QuestionCorrection)
						: undefined
				)
			};

			// Per-variation required form
			if (extra.requiredFormSelect) {
				if (extra.requiredFormSelect === 'custom' && extra.requiredFormPattern.trim()) {
					cleaned.requiredForm = customRequiredForm(
						extra.requiredFormPattern,
						extra.requiredFormAcceptable,
						extra.requiredFormMessage
					);
				} else if (
					VALID_REQUIRED_FORMS.includes(
						extra.requiredFormSelect as (typeof VALID_REQUIRED_FORMS)[number]
					)
				) {
					cleaned.requiredForm = extra.requiredFormSelect as RequiredForm;
				}
			}

			// Per-variation validation rules
			try {
				const rules = JSON.parse(extra.validationRulesJson);
				if (Array.isArray(rules) && rules.length > 0) cleaned.validationRules = rules;
			} catch {
				/* ignore */
			}

			// Per-variation answer formats
			try {
				const fmts = JSON.parse(extra.answerFormatsJson);
				if (Object.keys(fmts).length > 0) cleaned.answerFormats = fmts;
			} catch {
				/* ignore */
			}

			// Preserve conditions (generation guards)
			if (variation.conditions && variation.conditions.length > 0) {
				cleaned.conditions = variation.conditions;
			}

			return cleaned;
		});

		// Build shared defaults
		const shared: SharedVariationDefaults = {};
		if (sharedStatement.trim()) shared.statement = sharedStatement;
		if (sharedVariables.length > 0) {
			const filtered = sharedVariables.filter((v) => v.name && v.expression);
			if (filtered.length > 0) shared.variables = filtered;
		}
		const sharedCorrectionObj = stringToCorrection(sharedCorrectionString, sharedCorrectionLoaded);
		if (sharedCorrectionObj) shared.correction = sharedCorrectionObj;
		if (sharedRequiredFormSelect) {
			if (sharedRequiredFormSelect === 'custom' && sharedRequiredFormPattern.trim()) {
				shared.requiredForm = customRequiredForm(
					sharedRequiredFormPattern,
					sharedRequiredFormAcceptable,
					sharedRequiredFormMessage
				);
			} else if (
				VALID_REQUIRED_FORMS.includes(
					sharedRequiredFormSelect as (typeof VALID_REQUIRED_FORMS)[number]
				)
			) {
				shared.requiredForm = sharedRequiredFormSelect as RequiredForm;
			}
		}
		const blankDefaults: BlankDefaults = {};
		if (sharedBlankPrecision && sharedBlankPrecision.type !== 'none') {
			blankDefaults.precision = sharedBlankPrecision;
		}
		if (sharedBlankRequiredFormSelect) {
			if (sharedBlankRequiredFormSelect === 'custom' && sharedBlankRequiredFormPattern.trim()) {
				blankDefaults.requiredForm = customRequiredForm(
					sharedBlankRequiredFormPattern,
					sharedBlankRequiredFormAcceptable,
					sharedBlankRequiredFormMessage
				);
			} else if (
				VALID_REQUIRED_FORMS.includes(
					sharedBlankRequiredFormSelect as (typeof VALID_REQUIRED_FORMS)[number]
				)
			) {
				blankDefaults.requiredForm = sharedBlankRequiredFormSelect as RequiredForm;
			}
		}
		if (sharedBlankUnitExpected) {
			blankDefaults.unit = { expected: true };
			if (sharedBlankUnitRequired.trim())
				blankDefaults.unit.required = sharedBlankUnitRequired.trim();
		}
		if (sharedBlankRulesSuffice) blankDefaults.rulesSuffice = true;
		if (sharedBlankAcceptDecimal) blankDefaults.acceptDecimal = true;
		if (sharedBlankAngleModulo) blankDefaults.angleModulo = '2pi';
		if (sharedBlankAcceptCombinatorial) blankDefaults.acceptCombinatorialNotation = true;
		if (sharedBlankAcceptPercent) blankDefaults.acceptPercent = true;
		// Une seule nature de réponse : « intervalles » l'emporte si les deux sont cochées
		if (sharedBlankIntervals) {
			blankDefaults.answerKind = 'intervalles';
			if (sharedBlankOpenableBounds) blankDefaults.openableBounds = true;
		} else if (sharedBlankEquation) blankDefaults.answerKind = 'equation';
		else if (sharedBlankVector) {
			blankDefaults.answerKind = 'vecteur';
			// Colinéaire : tout vecteur colinéaire non nul est juste
			if (sharedBlankVectorCollinear) blankDefaults.vectorMode = 'colineaire';
		} else if (sharedBlankMatrix) blankDefaults.answerKind = 'matrice';
		else {
			// Primitive ou solution d'équation différentielle, avec leurs champs
			const calculus = calculusBlankDefaults(sharedBlankCalculus);
			if (calculus) Object.assign(blankDefaults, calculus);
		}
		// Case ordinaire seulement (aucune nature de réponse)
		if (!blankDefaults.answerKind && sharedBlankImpossible && sharedBlankImpossibleLabel.trim())
			blankDefaults.impossibleLabel = sharedBlankImpossibleLabel.trim();
		if (Object.keys(blankDefaults).length > 0) shared.blankDefaults = blankDefaults;
		try {
			const rules = JSON.parse(sharedValidationRulesJson);
			if (Array.isArray(rules) && rules.length > 0) shared.validationRules = rules;
		} catch {
			/* ignore invalid JSON */
		}
		try {
			const fmts = JSON.parse(sharedAnswerFormatsJson);
			if (Object.keys(fmts).length > 0) shared.answerFormats = fmts;
		} catch {
			/* ignore invalid JSON */
		}
		// Noms invalides transmis tels quels : la route les refuse avec leur message
		const genericFunctionNames = parseGenericFunctionNames(genericFunctionsText);
		if (genericFunctionNames.length > 0) shared.genericFunctions = genericFunctionNames;
		// Absente quand décochée : un modèle sans l'option reste identique
		if (cleanCoefficients) shared.cleanCoefficients = true;
		// « Selon le contexte » + contexte « produit » (branche Matrices, Graphes…) : déclaré
		// explicitement, le générateur ne lit pas l'arbre. Sinon absente (longueur par défaut).
		const capitalPairsWritten = capitalPairsToWrite(capitalPairsChoice, capitalPairsContext);
		if (capitalPairsWritten) shared.capitalPairs = capitalPairsWritten;

		// Build defaultDisplayOptions
		const displayOpts: DisplayOptions = {};
		if (displayShuffleTerms) displayOpts.shuffleTerms = true;
		if (displayShuffleFactors) displayOpts.shuffleFactors = true;
		if (displayShuffleTermsAndFactors) displayOpts.shuffleTermsAndFactors = true;
		if (displayShallowShuffleTerms) displayOpts.shallowShuffleTerms = true;
		if (displayShallowShuffleFactors) displayOpts.shallowShuffleFactors = true;
		if (displayRemoveNullTerms) displayOpts.removeNullTerms = true;
		if (displayRemoveUnnecessaryBrackets) displayOpts.removeUnnecessaryBrackets = true;
		if (displayRemoveSpaces) displayOpts.removeSpaces = true;
		const defaultDisplayOptions = Object.keys(displayOpts).length > 0 ? displayOpts : undefined;

		// Build options
		const options: QuestionTemplate['options'] = {};
		if (optOrderIndependent) options.orderIndependent = true;
		// Build constraints
		const constraints: NonNullable<NonNullable<QuestionTemplate['options']>['constraints']> = {};
		for (const id of CONSTRAINT_IDS) {
			if (constraintModes[id]) {
				(constraints as Record<string, ConstraintMode>)[id] = constraintModes[id] as ConstraintMode;
			}
		}
		if (optAllowBracketsInFirstNegativeTerm) constraints.allowBracketsInFirstNegativeTerm = true;
		if (optSpacesFromFourDigits) constraints.spacesFromFourDigits = true;
		if (Object.keys(constraints).length > 0) options.constraints = constraints;
		// Carte de cours : marqueur explicite, lu par getQuestionType()
		if (questionType === 'course_card') options.courseCard = true;
		// Question de cours : case cochée, ou carte de cours (forcée)
		applyCourseQuestionOption(options, { checked: optCourseQuestion, questionType });
		// Calculatrice : case cochée seulement
		applyCalculatorOption(options, optCalculator);
		// Hypothèses de l'énoncé : lignes telles quelles, le schéma refuse les invalides
		const answerAssumptions = rowsToAssumptions(assumptionRows);
		if (answerAssumptions) options.answerAssumptions = answerAssumptions;
		const finalOptions = Object.keys(options).length > 0 ? options : undefined;

		const base = {
			title,
			description: description.trim() ? description : undefined,
			shared: Object.keys(shared).length > 0 ? shared : undefined,
			defaultDisplayOptions,
			variations: cleanedVariations,
			exerciseInstruction,
			options: finalOptions,
			grades,
			classification_node_id: classificationNodeId,
			level,
			status,
			delay,
			// Une carte de cours n'a pas de réponse, donc pas de spec
			testSpecs: questionType !== 'course_card' && testSpecs.length > 0 ? testSpecs : undefined
		};

		return base;
	}

	// Load all form state from a template object (inverse of buildTemplate)
	function loadFromTemplate(
		t: Omit<QuestionTemplate, 'id' | 'created_at' | 'updated_at' | 'created_by'>
	) {
		// Metadata
		title = t.title || '';
		description = t.description || '';
		classificationNodeId = t.classification_node_id ?? null;
		level = t.level || 1;
		status = t.status || 'draft';
		grades = t.grades || [];
		delay = t.delay;
		exerciseInstruction = t.exerciseInstruction;

		// Type
		questionType = getQuestionType({ options: t.options });

		// Display options
		displayShuffleTerms = t.defaultDisplayOptions?.shuffleTerms ?? false;
		displayShuffleFactors = t.defaultDisplayOptions?.shuffleFactors ?? false;
		displayShuffleTermsAndFactors = t.defaultDisplayOptions?.shuffleTermsAndFactors ?? false;
		displayShallowShuffleTerms = t.defaultDisplayOptions?.shallowShuffleTerms ?? false;
		displayShallowShuffleFactors = t.defaultDisplayOptions?.shallowShuffleFactors ?? false;
		displayRemoveNullTerms = t.defaultDisplayOptions?.removeNullTerms ?? false;
		displayRemoveUnnecessaryBrackets = t.defaultDisplayOptions?.removeUnnecessaryBrackets ?? false;
		displayRemoveSpaces = t.defaultDisplayOptions?.removeSpaces ?? false;

		// Validation options
		optOrderIndependent = t.options?.orderIndependent ?? false;
		optCourseQuestion = readCourseQuestionOption(t.options);
		optCalculator = readCalculatorOption(t.options);
		optAllowBracketsInFirstNegativeTerm =
			t.options?.constraints?.allowBracketsInFirstNegativeTerm ?? false;
		optSpacesFromFourDigits = t.options?.constraints?.spacesFromFourDigits ?? false;
		constraintModes = Object.fromEntries(
			CONSTRAINT_IDS.map((id) => [id, t.options?.constraints?.[id] || ''])
		);
		assumptionRows = assumptionsToRows(t.options?.answerAssumptions);

		// Shared fields
		sharedVariables = t.shared?.variables || [];
		sharedStatement = templateMarkdown(t.shared?.statement || '');
		sharedCorrectionString = correctionToString(t.shared?.correction);
		sharedCorrectionLoaded = t.shared?.correction;
		sharedRequiredFormSelect = t.shared?.requiredForm
			? typeof t.shared.requiredForm === 'string'
				? t.shared.requiredForm
				: 'custom'
			: '';
		sharedRequiredFormPattern =
			t.shared?.requiredForm && typeof t.shared.requiredForm === 'object'
				? t.shared.requiredForm.pattern
				: '';
		sharedRequiredFormAcceptable = acceptableOf(t.shared?.requiredForm);
		sharedRequiredFormMessage = messageOf(t.shared?.requiredForm);
		sharedBlankPrecision = t.shared?.blankDefaults?.precision ?? { type: 'none' as const };
		sharedBlankRequiredFormSelect = t.shared?.blankDefaults?.requiredForm
			? typeof t.shared.blankDefaults.requiredForm === 'string'
				? t.shared.blankDefaults.requiredForm
				: 'custom'
			: '';
		sharedBlankRequiredFormPattern =
			t.shared?.blankDefaults?.requiredForm &&
			typeof t.shared.blankDefaults.requiredForm === 'object'
				? t.shared.blankDefaults.requiredForm.pattern
				: '';
		sharedBlankRequiredFormAcceptable = acceptableOf(t.shared?.blankDefaults?.requiredForm);
		sharedBlankRequiredFormMessage = messageOf(t.shared?.blankDefaults?.requiredForm);
		sharedBlankUnitExpected = t.shared?.blankDefaults?.unit?.expected ?? false;
		sharedBlankUnitRequired = t.shared?.blankDefaults?.unit?.required || '';
		sharedBlankRulesSuffice = t.shared?.blankDefaults?.rulesSuffice ?? false;
		sharedBlankAcceptDecimal = t.shared?.blankDefaults?.acceptDecimal ?? false;
		sharedBlankAngleModulo = t.shared?.blankDefaults?.angleModulo === '2pi';
		sharedBlankAcceptCombinatorial = t.shared?.blankDefaults?.acceptCombinatorialNotation ?? false;
		sharedBlankAcceptPercent = t.shared?.blankDefaults?.acceptPercent ?? false;
		sharedBlankIntervals = t.shared?.blankDefaults?.answerKind === 'intervalles';
		sharedBlankOpenableBounds = t.shared?.blankDefaults?.openableBounds === true;
		sharedBlankEquation = t.shared?.blankDefaults?.answerKind === 'equation';
		sharedBlankVector = t.shared?.blankDefaults?.answerKind === 'vecteur';
		sharedBlankVectorCollinear = t.shared?.blankDefaults?.vectorMode === 'colineaire';
		sharedBlankMatrix = t.shared?.blankDefaults?.answerKind === 'matrice';
		sharedBlankImpossible = t.shared?.blankDefaults?.impossibleLabel !== undefined;
		sharedBlankImpossibleLabel =
			t.shared?.blankDefaults?.impossibleLabel ?? DEFAULT_IMPOSSIBLE_LABEL;
		sharedBlankCalculus = calculusEditorState(t.shared?.blankDefaults);
		sharedValidationRulesJson = JSON.stringify(t.shared?.validationRules || [], null, 2);
		sharedAnswerFormatsJson = JSON.stringify(t.shared?.answerFormats || {}, null, 2);
		genericFunctionsText = formatGenericFunctionNames(t.shared?.genericFunctions);
		cleanCoefficients = t.shared?.cleanCoefficients === true;
		capitalPairsChoice = capitalPairsChoiceOf(t.shared?.capitalPairs);

		// Variations
		variations = t.variations?.map((v) => ({
			...v,
			statement: v.statement || templateMarkdown(''),
			variables: v.variables || [],
			blanks: v.blanks || [],
			correction: v.correction,
			blankDefaults: { precision: { type: 'none' as const }, ...v.blankDefaults }
		})) || [
			{
				statement: templateMarkdown(''),
				variables: [],
				blanks: [],
				blankDefaults: { precision: { type: 'none' as const } }
			}
		];

		variationExtras = t.variations?.map((v) => ({
			correctionString: correctionToString(v.correction),
			validationRulesJson: JSON.stringify(v.validationRules || [], null, 2),
			answerFormatsJson: JSON.stringify(v.answerFormats || {}, null, 2),
			requiredFormSelect: v.requiredForm
				? typeof v.requiredForm === 'string'
					? v.requiredForm
					: 'custom'
				: '',
			requiredFormPattern:
				v.requiredForm && typeof v.requiredForm === 'object' ? v.requiredForm.pattern : '',
			requiredFormAcceptable: acceptableOf(v.requiredForm),
			requiredFormMessage: messageOf(v.requiredForm),
			overridesOpen: false
		})) || [{ ...DEFAULT_VARIATION_EXTRA }];

		// Test specs
		testSpecs = (t as QuestionTemplate).testSpecs ?? [];

		currentVariationIndex = 0;
	}

	// Toggle between form and JSON mode
	async function toggleJsonMode() {
		if (jsonMode) {
			// JSON → Form: parse and load
			try {
				const parsed = JSON.parse(jsonString);
				loadFromTemplate(parsed);
				jsonMode = false;
			} catch {
				// Should not happen if jsonValid is true, but just in case
				_jsonErrors = ['JSON invalide'];
				jsonValid = false;
			}
		} else {
			// Doublon d'hypothèse : le JSON perdrait la première ligne en silence
			const duplicate = duplicateAssumptionMessage(assumptionRows);
			if (duplicate) {
				toaster.error(duplicate);
				return;
			}
			// Form → JSON: serialize current state
			const built = buildTemplate();
			jsonString = JSON.stringify(built, null, 2);
			await loadJsonEditor();
			jsonMode = true;
			testSpecMode = false;
			jsonValid = true;
			_jsonErrors = [];
		}
	}

	function handleJsonValidate(isValid: boolean, errors: string[]) {
		jsonValid = isValid;
		_jsonErrors = errors;
	}

	// Énoncé effectif d'une variation (le sien, sinon le partagé) : l'éditeur de
	// cases y lit ses blocs choix et les réécrit là où ils sont
	function effectiveStatement(v: QuestionVariation): TemplateMarkdown {
		return v.statement?.trim() ? v.statement : sharedStatement;
	}

	function setEffectiveStatement(v: QuestionVariation, value: TemplateMarkdown) {
		if (!v.statement?.trim() && sharedStatement.trim()) sharedStatement = value;
		else v.statement = value;
	}

	// Handle save

	// Save as draft (no category validation)
	function handleSaveDraft(options?: { silent?: boolean }) {
		if (jsonMode) {
			try {
				const parsed = JSON.parse(jsonString);
				onSave(parsed, options);
			} catch {
				_jsonErrors = ['JSON invalide'];
				jsonValid = false;
			}
			return;
		}
		// Doublon d'hypothèse : l'enregistrement perdrait la première ligne en silence
		const duplicate = duplicateAssumptionMessage(assumptionRows);
		if (duplicate) {
			if (!options?.silent) toaster.error(duplicate);
			return;
		}
		const templateData = buildTemplate();
		// Case choix (V1) : plusieurs bonnes réponses sans `plusieurs: oui` → refusé,
		// même en brouillon (le serveur refuserait aussi)
		// Toast même en silencieux : sinon la modification (ex. un test supprimé)
		// n'est pas enregistrée et rien ne le dit
		const countErrors = choiceAnswerCountErrors(templateData, { draft: true });
		if (countErrors.length > 0) {
			toaster.error(countErrors[0]);
			return;
		}
		onSave(templateData, options);
	}

	// Cancel with dirty state confirmation
	function handleCancel() {
		if (
			isDirty &&
			!confirm('Vous avez des modifications non sauvegardées. Voulez-vous vraiment annuler ?')
		) {
			return;
		}
		onCancel();
	}

	/**
	 * Publie : `status` passe à `published` pour construire le modèle, et revient
	 * à sa valeur si le serveur refuse — sinon chaque enregistrement suivant
	 * (silencieux compris) renverrait `published` et serait refusé à son tour.
	 */
	async function publish() {
		const previousStatus = status;
		status = 'published';
		const saved = await onSave(buildTemplate());
		if (saved === false) status = previousStatus;
	}

	/**
	 * « Enregistrer » d'un modèle publié : il reste publié, donc mêmes contrôles
	 * que « Publier » (le serveur repasse le contrôle complet).
	 */
	function handleSavePublished() {
		if (jsonMode) {
			handleSaveDraft();
			return;
		}
		hasAttemptedPublish = true;
		if (!isValid) return;
		// Doublon d'hypothèse : l'enregistrement perdrait la première ligne en silence
		const duplicate = duplicateAssumptionMessage(assumptionRows);
		if (duplicate) {
			toaster.error(duplicate);
			return;
		}
		onSave(buildTemplate());
	}

	// Même texte que la confirmation de la liste (onglet « Publiés »)
	const UNPUBLISH_CONFIRM_TEXT =
		'Ce modèle ne sera plus proposé aux élèves. Le republier repassera le contrôle complet.';
	let showUnpublishDialog = $state(false);

	/**
	 * Repasse en brouillon, modifications en cours comprises ; on reste sur la page
	 * (`silent`) pour voir le nouveau statut. Refus du serveur → le statut revient.
	 */
	async function confirmUnpublish() {
		showUnpublishDialog = false;
		if (jsonMode) {
			let parsed: Parameters<typeof onSave>[0];
			try {
				parsed = JSON.parse(jsonString);
			} catch {
				_jsonErrors = ['JSON invalide'];
				jsonValid = false;
				return;
			}
			parsed.status = 'draft';
			const saved = await onSave(parsed, { silent: true });
			if (saved === false) return;
			// Le JSON affiché dit le nouveau statut : repasser en mode formulaire le relit
			jsonString = JSON.stringify(parsed, null, 2);
			status = 'draft';
			hasAttemptedPublish = false;
			savedSnapshot = computeSnapshot();
			return;
		}
		// Mêmes gardes qu'« Enregistrer brouillon » : sinon perte silencieuse ou refus sans raison
		const duplicate = duplicateAssumptionMessage(assumptionRows);
		if (duplicate) {
			toaster.error(duplicate);
			return;
		}
		status = 'draft';
		const templateData = buildTemplate();
		const countErrors = choiceAnswerCountErrors(templateData, { draft: true });
		if (countErrors.length > 0) {
			status = 'published';
			toaster.error(countErrors[0]);
			return;
		}
		// Instantané de ce qui part, pris avant l'envoi : une saisie faite pendant
		// l'enregistrement reste « non sauvegardée »
		const sentSnapshot = computeSnapshot();
		const saved = await onSave(templateData, { silent: true });
		if (saved === false) {
			status = 'published';
			return;
		}
		hasAttemptedPublish = false;
		savedSnapshot = sentSnapshot;
	}

	// Publish question (with category validation)
	function handlePublish() {
		if (jsonMode) {
			try {
				const parsed = JSON.parse(jsonString);
				parsed.status = 'published';
				onSave(parsed);
			} catch {
				_jsonErrors = ['JSON invalide'];
				jsonValid = false;
			}
			return;
		}
		hasAttemptedPublish = true;
		if (!isValid) return;
		publish();
	}

	// Memoize buildTemplate() for preview (avoid recalculating on every render).
	let previewTemplate = $derived(buildTemplate());

	// Dirty state: protect against accidental data loss
	function computeSnapshot(): string {
		return JSON.stringify({
			title,
			description,
			classificationNodeId,
			level,
			status,
			grades,
			delay,
			questionType,
			exerciseInstruction,
			genericFunctionsText,
			cleanCoefficients,
			capitalPairsChoice,
			variations: variations.map((v) => ({
				statement: v.statement,
				variables: v.variables?.length,
				blanks: v.blanks?.length,
				hint: v.hint,
				hintFromFirstStep: v.hintFromFirstStep
			})),
			sharedVariables: sharedVariables.length,
			variationExtras,
			assumptionRows
		});
	}

	// Capture initial snapshot once (all $state vars are already initialized above)
	// Repris après un enregistrement qui garde la page ouverte (retour en brouillon)
	let savedSnapshot = $state(computeSnapshot());

	let isDirty = $derived(computeSnapshot() !== savedSnapshot);

	// Warn before leaving with unsaved changes
	$effect(() => {
		function handleBeforeUnload(e: BeforeUnloadEvent) {
			if (isDirty) {
				e.preventDefault();
			}
		}
		window.addEventListener('beforeunload', handleBeforeUnload);
		return () => window.removeEventListener('beforeunload', handleBeforeUnload);
	});

	// Validation: show errors only after first publish attempt
	let hasAttemptedPublish = $state(false);

	// Individual field errors (visible only after first publish attempt)
	let titleError = $derived(hasAttemptedPublish && !title.trim() ? 'Le titre est obligatoire' : '');
	let gradesError = $derived(
		hasAttemptedPublish && grades.length === 0 ? 'Sélectionnez au moins un niveau scolaire' : ''
	);
	let levelError = $derived(
		hasAttemptedPublish && level <= 0 ? 'Le niveau doit être supérieur à 0' : ''
	);

	// Pas de contrôle « réponse manquante » ici : les réponses peuvent être écrites dans
	// le texte (`?4`, `?flèche`), que seul le serveur (`checkTemplate`) sait lire ; il
	// refuse une version sans réponse et ses raisons arrivent par `serverErrors`.
	function getVariationErrors(v: QuestionVariation, index: number): string[] {
		if (!hasAttemptedPublish) return [];
		const errors: string[] = [];
		if (!(v.statement ?? '').trim() && !sharedStatement.trim())
			errors.push(`Variation ${index + 1} : énoncé manquant`);
		return errors;
	}
	// Case choix (V1) : exactement une bonne réponse, au moins une avec `plusieurs: oui`
	let answerCountErrors = $derived(choiceAnswerCountErrors(previewTemplate));
	let variationErrors = $derived([
		...variations.flatMap((v, i) => getVariationErrors(v, i)),
		...(hasAttemptedPublish ? answerCountErrors : []),
		...serverErrors
	]);

	// Variables tirées (partagées + variations) : une hypothèse ne peut pas les viser
	let drawnVariableNames = $derived(
		templateDrawnVariableNames({ shared: { variables: sharedVariables }, variations })
	);
	let assumptionsAreValid = $derived(
		validateAssumptionRows(assumptionRows, drawnVariableNames).errors.every(
			(error) => error === undefined
		)
	);

	// Global validity (used to disable the Publish button)
	let isValid = $derived(
		title.trim().length > 0 &&
			variations.length > 0 &&
			variations.every(
				(v) => (v.statement ?? '').trim().length > 0 || sharedStatement.trim().length > 0
			) &&
			grades.length > 0 &&
			level > 0 &&
			assumptionsAreValid &&
			answerCountErrors.length === 0
	);
</script>

<div class="space-y-6">
	<!-- Status Badge (Informational) -->
	<div class="flex items-center justify-between rounded-lg border border-border bg-card p-4">
		<div class="flex items-center gap-3">
			{#if status === 'draft'}
				<FileText class="h-5 w-5 text-amber-600 dark:text-amber-400" />
			{:else}
				<CheckCircle2 class="h-5 w-5 text-green-600 dark:text-green-400" />
			{/if}
			<div>
				<p class="text-sm font-medium">
					<Badge
						variant={status === 'draft' ? 'secondary' : 'default'}
						class={status === 'draft'
							? 'bg-amber-100 text-amber-900 dark:bg-amber-900 dark:text-amber-100'
							: 'bg-green-100 text-green-900 dark:bg-green-900 dark:text-green-100'}
					>
						{status === 'draft' ? 'Brouillon' : 'Publié'}
					</Badge>
				</p>
			</div>
		</div>
		<Button
			variant="outline"
			size="sm"
			onclick={() => {
				testSpecMode = !testSpecMode;
				if (testSpecMode) jsonMode = false;
			}}
			disabled={isSubmitting || questionType === 'course_card'}
			title={questionType === 'course_card'
				? 'Une carte de cours n’a pas de réponse à tester'
				: undefined}
		>
			<FlaskConical class="mr-2 h-4 w-4" />
			{#if testSpecMode}
				Formulaire
			{:else}
				Tests{testSpecs.length > 0 ? ` (${testSpecs.length})` : ''}
			{/if}
		</Button>
		<Button
			variant="outline"
			size="sm"
			onclick={toggleJsonMode}
			disabled={isSubmitting || (jsonMode && !jsonValid)}
		>
			{#if jsonMode}
				<svg
					xmlns="http://www.w3.org/2000/svg"
					class="mr-2 h-4 w-4"
					viewBox="0 0 24 24"
					fill="none"
					stroke="currentColor"
					stroke-width="2"
					stroke-linecap="round"
					stroke-linejoin="round"
					><rect x="3" y="3" width="18" height="18" rx="2" /><path d="M9 3v18" /><path
						d="M14 9h7"
					/><path d="M14 15h7" /></svg
				>
				Formulaire
			{:else}
				<Braces class="mr-2 h-4 w-4" />
				JSON
			{/if}
		</Button>
	</div>

	{#if jsonMode}
		<!-- JSON Raw Editor -->
		{#if JsonEditorComponent}
			<div class="relative rounded-lg border border-border">
				<Button
					variant="secondary"
					size="sm"
					class="absolute top-2 right-2 z-10 gap-1"
					onclick={async () => {
						await navigator.clipboard.writeText(jsonString);
						toaster.success('JSON copié');
					}}
				>
					<Copy class="h-3.5 w-3.5" />
					Copier
				</Button>
				<JsonEditorComponent
					bind:value={jsonString}
					height="600px"
					schema={questionTemplateSchema}
					onValidate={handleJsonValidate}
				/>
			</div>
		{:else}
			<div class="flex items-center justify-center p-8">
				<p class="text-muted-foreground">Chargement de l'éditeur JSON...</p>
			</div>
		{/if}
	{:else if testSpecMode}
		<!-- TestSpec Editor (inline) -->
		<TestSpecEditor
			bind:testSpecs
			{variations}
			shared={sharedStatement || sharedVariables.length > 0
				? {
						statement: sharedStatement || undefined,
						variables: sharedVariables.length > 0 ? sharedVariables : undefined
					}
				: undefined}
			options={currentOptions}
			onSave={() => handleSaveDraft({ silent: true })}
		/>
	{:else}
		<!-- Title and Description -->
		<Card.Root>
			<Card.Header>
				<Card.Title class="flex items-center gap-2">
					Informations générales
					<button
						type="button"
						onclick={() => (titleDescriptionHelpOpen = true)}
						class="text-muted-foreground transition-colors hover:text-foreground"
						aria-label="Aide sur le titre et la description"
					>
						<CircleQuestionMark class="h-5 w-5" />
					</button>
				</Card.Title>
			</Card.Header>
			<Card.Content class="space-y-4">
				<!-- Title (Required, with LaTeX support) -->
				<div class="space-y-2">
					<Label for="title" class="flex items-center gap-1">
						Titre <span class="text-destructive">*</span>
					</Label>
					<Input id="title" type="text" bind:value={title} />
					{#if titleError}
						<p class="text-xs text-destructive">{titleError}</p>
					{/if}
				</div>

				<!-- Description (Optional, with rich text and LaTeX support) -->
				<Collapsible.Root
					bind:open={descriptionOpen}
					onOpenChange={async (open) => {
						if (open) await loadRichTextEditor();
					}}
				>
					<div class="space-y-2">
						<Collapsible.Trigger
							class="flex w-full items-center justify-between rounded-md p-2 transition-colors hover:bg-muted/50"
						>
							<Label for="description" class="cursor-pointer">Description</Label>
							<ChevronDown
								class="h-4 w-4 transition-transform duration-200 {descriptionOpen
									? 'rotate-180'
									: ''}"
							/>
						</Collapsible.Trigger>
						<Collapsible.Content class="space-y-2">
							{#if RichTextEditor}
								<RichTextEditor
									bind:value={description}
									placeholder="Description ou contexte supplémentaire pour ce template..."
								/>
							{/if}
						</Collapsible.Content>
					</div>
				</Collapsible.Root>
			</Card.Content>
		</Card.Root>

		<!-- Type Selection -->
		<div class="grid gap-4 md:grid-cols-2">
			<div class="space-y-2">
				<Label for="question-type">Type de question</Label>
				<MySelect
					id="question-type"
					type="single"
					bind:value={questionType}
					items={QUESTION_TYPES}
				/>
			</div>

			<div class="space-y-2">
				<Label for="delay">Délai (secondes)</Label>
				<Input id="delay" type="number" min="0" bind:value={delay} />
			</div>
		</div>

		<CourseQuestionToggle
			bind:checked={optCourseQuestion}
			isCourseCard={questionType === 'course_card'}
		/>

		<!-- Masquée en production jusqu'à l'essai de David (Q2 du chantier calculatrice) -->
		{#if CALCULATOR_IN_QUESTIONS_OPEN || optCalculator !== null}
			<CalculatorOptionEditor bind:option={optCalculator} {grades} />
		{/if}

		<!-- Rangement -->
		<!--
		Un modèle est rangé dans l'arbre des notions (« Rangé dans », facultatif) ;
		le niveau ordonne les modèles d'une même rubrique. Plus de thème, domaine ni
		sous-domaine (ADR 0035).
	-->
		<Card.Root>
			<Card.Header>
				<Collapsible.Root bind:open={categorizationOpen}>
					<Collapsible.Trigger
						class="flex w-full items-center justify-between rounded-md p-2 transition-colors hover:bg-muted/50"
					>
						<Card.Title class="flex items-center gap-2">
							Rangement
							<button
								type="button"
								onclick={(e) => {
									e.stopPropagation();
									categorizationHelpOpen = true;
								}}
								class="text-muted-foreground transition-colors hover:text-foreground"
								aria-label="Aide sur le rangement"
							>
								<CircleQuestionMark class="h-5 w-5" />
							</button>
						</Card.Title>
						<ChevronDown
							class="h-4 w-4 transition-transform duration-200 {categorizationOpen
								? 'rotate-180'
								: ''}"
						/>
					</Collapsible.Trigger>
					<Collapsible.Content>
						<Card.Content class="space-y-4">
							<!-- Rangé dans : branche → notion → sous-notion, tout facultatif -->
							<div class="space-y-2">
								<Label>Rangé dans</Label>
								<ClassificationNodePicker {nodes} bind:value={classificationNodeId} />
							</div>

							<div class="grid gap-4 md:grid-cols-2">
								<!-- Difficulty Level (Required, positive integer, no max) -->
								<div class="space-y-2">
									<Label for="level">
										Niveau de difficulté
										<span class="text-destructive">*</span>
									</Label>
									<Input
										id="level"
										type="number"
										min="1"
										bind:value={level}
										placeholder="1, 2, 3..."
										required
									/>
									{#if levelError}
										<p class="text-xs text-destructive">{levelError}</p>
									{/if}
								</div>
							</div>
						</Card.Content>
					</Collapsible.Content>
				</Collapsible.Root>
			</Card.Header>
		</Card.Root>

		<!-- Grade Levels -->
		<div class="space-y-2">
			<Label>Niveaux scolaires<span class="text-destructive">*</span></Label>
			<div class="flex flex-wrap gap-2">
				{#each GRADE_CODES as grade (grade)}
					<Badge
						class={grades.includes(grade)
							? 'cursor-pointer bg-primary text-primary-foreground hover:bg-primary/80'
							: 'cursor-pointer bg-muted text-muted-foreground hover:bg-muted/80'}
						onclick={() => toggleGrade(grade)}
					>
						{GRADES[grade].displayName}
					</Badge>
				{/each}
			</div>
			{#if gradesError}
				<p class="text-xs text-destructive">{gradesError}</p>
			{/if}
		</div>

		<!-- Exercise Instruction (Optional, Shared) -->
		<div class="space-y-2">
			<div class="flex items-center gap-2">
				<Label for="exercise-instruction">Consigne de {lore.learning.exercise}</Label>
				<button
					type="button"
					onclick={() => (exerciseInstructionHelpOpen = true)}
					class="text-muted-foreground transition-colors hover:text-foreground"
					aria-label="Aide sur la consigne de {lore.learning.exercise}"
				>
					<CircleQuestionMark class="h-4 w-4" />
				</button>
			</div>
			<Input id="exercise-instruction" type="text" bind:value={exerciseInstruction} />
		</div>

		<!-- Fonctions déclarées (shared.genericFunctions) -->
		<div class="space-y-2">
			<Label for="generic-functions">Fonctions</Label>
			<Input
				id="generic-functions"
				type="text"
				placeholder="P, C"
				bind:value={genericFunctionsText}
				aria-describedby="generic-functions-help"
				aria-invalid={genericFunctionsError !== null}
			/>
			<p id="generic-functions-help" class="text-xs text-muted-foreground">
				Lettres lues comme des fonctions dans tout le modèle, en plus de f, g, h, u, v, w, F, G, H :
				avec « P », P(x) est une fonction et P'(2) sa dérivée en 2.
			</p>
			{#if genericFunctionsError}
				<p class="text-xs text-destructive" role="alert">{genericFunctionsError}</p>
			{/if}
		</div>

		<!-- Sens de deux majuscules collées (shared.capitalPairs) -->
		<div class="space-y-2">
			<Label for="capital-pairs">Deux majuscules collées (AB) désignent :</Label>
			<MySelect
				id="capital-pairs"
				type="single"
				bind:value={capitalPairsChoice}
				items={capitalPairsItems}
				triggerAriaLabel="Deux majuscules collées (AB) désignent : {capitalPairsItems.find(
					(item) => item.value === capitalPairsChoice
				)?.label ?? ''}"
			/>
			<p id="capital-pairs-help" class="text-xs text-muted-foreground">
				Lecture de AB dans les réponses (élève et attendue) : la longueur du segment [AB] (BA = AB,
				AB² = BA²), ou le produit A × B (matrices, graphes). Rien de choisi : produit pour les
				branches « Matrices » et « Graphes », longueur sinon.
			</p>
			{#each capitalPairsWarnings as warning (warning)}
				<p class="text-xs text-destructive" role="alert">{warning}</p>
			{/each}
		</div>

		<!-- Coefficients nettoyés (shared.cleanCoefficients) -->
		<div class="space-y-1">
			<MyCheckbox
				bind:checked={cleanCoefficients}
				label="Nettoyer les coefficients (1x → x, +0)"
				aria-describedby="clean-coefficients-help"
			/>
			<p id="clean-coefficients-help" class="text-xs text-muted-foreground">
				Après le tirage, dans l'énoncé, la correction, les choix et les réponses attendues : 1x → x,
				-1x → -x, 0x et +0 retirés, + (-3) → - 3. Les fonctions (f(1), P(-3)) ne sont jamais
				touchées.
			</p>
		</div>

		<!-- Display Options -->
		<DisplayOptionsEditor
			bind:open={displayOptionsOpen}
			bind:shuffleTerms={displayShuffleTerms}
			bind:shuffleFactors={displayShuffleFactors}
			bind:shuffleTermsAndFactors={displayShuffleTermsAndFactors}
			bind:shallowShuffleTerms={displayShallowShuffleTerms}
			bind:shallowShuffleFactors={displayShallowShuffleFactors}
			bind:removeNullTerms={displayRemoveNullTerms}
			bind:removeUnnecessaryBrackets={displayRemoveUnnecessaryBrackets}
			bind:removeSpaces={displayRemoveSpaces}
		/>

		<!-- Hypothèses de l'énoncé (ADR 0012) -->
		<AnswerAssumptionsEditor
			bind:rows={assumptionRows}
			drawnNames={drawnVariableNames}
			branch={chosenPlace?.branch.name ?? ''}
			notion={chosenPlace?.notion.name ?? ''}
		/>

		<!-- Options de validation -->
		<ValidationOptionsEditor
			bind:open={optionsSectionOpen}
			bind:orderIndependent={optOrderIndependent}
			bind:allowBracketsInFirstNegativeTerm={optAllowBracketsInFirstNegativeTerm}
			bind:spacesFromFourDigits={optSpacesFromFourDigits}
			bind:constraintModes
		/>

		<!-- Champs partagés (shared defaults for all variations) -->
		<SharedFieldsEditor
			bind:open={sharedFieldsOpen}
			bind:sharedStatement
			bind:sharedVariables
			bind:sharedCorrectionString
			bind:sharedRequiredFormSelect
			bind:sharedRequiredFormPattern
			bind:sharedRequiredFormAcceptable
			bind:sharedRequiredFormMessage
			bind:sharedBlankPrecision
			bind:sharedBlankRequiredFormSelect
			bind:sharedBlankRequiredFormPattern
			bind:sharedBlankRequiredFormAcceptable
			bind:sharedBlankRequiredFormMessage
			bind:sharedBlankUnitExpected
			bind:sharedBlankUnitRequired
			bind:sharedBlankAcceptDecimal
			bind:sharedBlankAngleModulo
			bind:sharedBlankAcceptCombinatorial
			bind:sharedBlankAcceptPercent
			bind:sharedBlankIntervals
			bind:sharedBlankOpenableBounds
			bind:sharedBlankEquation
			bind:sharedBlankVector
			bind:sharedBlankVectorCollinear
			bind:sharedBlankMatrix
			bind:sharedBlankImpossible
			bind:sharedBlankImpossibleLabel
			bind:sharedBlankCalculus
			bind:sharedValidationRulesJson
			bind:sharedAnswerFormatsJson
			bind:sharedVariableHelpOpen
		/>

		<!-- Variations Management -->
		<Card.Root>
			<Card.Header>
				<div class="flex items-center justify-between">
					<div>
						<Card.Title class="flex items-center gap-2">
							Variations de la question
							<button
								type="button"
								onclick={() => (variationsHelpOpen = true)}
								class="text-muted-foreground transition-colors hover:text-foreground"
								aria-label="Aide sur les variations"
							>
								<CircleQuestionMark class="h-5 w-5" />
							</button>
						</Card.Title>
					</div>
					<Button onclick={addVariation} variant="outline" size="sm" type="button">
						<Plus class="mr-2 h-4 w-4" />
						Ajouter une variation
					</Button>
				</div>
			</Card.Header>
			<Card.Content class="space-y-4">
				<!-- Variation Tabs -->
				<div class="flex gap-2 overflow-x-auto border-b">
					{#each variations as _, index (index)}
						<div class="flex flex-shrink-0 items-center">
							<button
								type="button"
								class="flex items-center gap-2 border-b-2 px-4 py-2 whitespace-nowrap transition-colors {currentVariationIndex ===
								index
									? 'border-primary text-primary'
									: 'border-transparent text-muted-foreground hover:text-foreground'}"
								onclick={() => selectVariation(index)}
							>
								Variation {index + 1}
							</button>
							{#if variations.length > 1}
								<button
									type="button"
									onclick={() => removeVariation(index)}
									class="ml-1 rounded-sm opacity-70 ring-offset-background transition-opacity hover:opacity-100 focus:ring-2 focus:ring-ring focus:ring-offset-2 focus:outline-none"
									title="Supprimer cette variation"
								>
									<Trash2 class="h-3 w-3" />
								</button>
							{/if}
						</div>
					{/each}
				</div>

				<!-- Current Variation Content -->
				{#each variations as variation, index (index)}
					{#if currentVariationIndex === index}
						<div class="space-y-6 pt-4">
							<!-- Duplicate Button (only for variations after the first) -->
							{#if index > 0}
								<div class="flex justify-end">
									<Button type="button" variant="outline" size="sm" onclick={openDuplicateDialog}>
										<Copy class="mr-2 h-4 w-4" />
										Dupliquer depuis une autre variation
									</Button>
								</div>
							{/if}

							<!-- Statement -->
							<Card.Root>
								<Card.Header>
									<Collapsible.Root bind:open={statementSectionOpen}>
										<Collapsible.Trigger
											class="flex w-full items-center justify-between rounded-md p-2 transition-colors hover:bg-muted/50"
										>
											<Card.Title class="flex items-center gap-2">
												{questionType === 'course_card' ? 'Recto' : 'Énoncé'}
												<span class="text-destructive">*</span>
												<button
													type="button"
													onclick={(e) => {
														e.stopPropagation();
														statementHelpOpen = true;
													}}
													class="text-muted-foreground transition-colors hover:text-foreground"
													aria-label="Aide sur l'énoncé"
												>
													<CircleQuestionMark class="h-5 w-5" />
												</button>
											</Card.Title>
											<ChevronDown
												class="h-4 w-4 transition-transform duration-200 {statementSectionOpen
													? 'rotate-180'
													: ''}"
											/>
										</Collapsible.Trigger>
										<Collapsible.Content>
											<Card.Content>
												{#if isTeacher}
													<!-- Nouvel onglet : le modèle en cours d'écriture reste ouvert -->
													<a
														href={resolvePath('/aide-ecriture/blocs')}
														target="_blank"
														rel="noopener"
														class="mb-2 inline-flex items-center gap-1.5 text-sm text-muted-foreground underline-offset-4 hover:text-foreground hover:underline"
													>
														<BookOpen class="h-4 w-4" />
														Aide à l’écriture : les blocs et les outils (nouvel onglet)
													</a>
												{/if}
												<MarkdownEditor
													bind:value={variation.statement}
													showParameterization={true}
													variables={variation.variables}
													placeholder="Ecrivez l'enonce de la question en markdown..."
													rows={6}
												/>
											</Card.Content>
										</Collapsible.Content>
									</Collapsible.Root>
								</Card.Header>
							</Card.Root>

							<!-- Variables -->
							<Card.Root>
								<Card.Header>
									<Collapsible.Root bind:open={variablesOpen}>
										<Collapsible.Trigger
											class="flex w-full items-center justify-between rounded-md p-2 transition-colors hover:bg-muted/50"
										>
											<Card.Title class="flex items-center gap-2">
												Variables
												<button
													type="button"
													onclick={(e) => {
														e.stopPropagation();
														variableHelpOpen = true;
													}}
													class="text-muted-foreground transition-colors hover:text-foreground"
													aria-label="Aide sur les variables"
												>
													<CircleQuestionMark class="h-5 w-5" />
												</button>
											</Card.Title>
											<ChevronDown
												class="h-4 w-4 transition-transform duration-200 {variablesOpen
													? 'rotate-180'
													: ''}"
											/>
										</Collapsible.Trigger>
										<Collapsible.Content>
											<Card.Content>
												<VariableEditor
													bind:variables={variation.variables}
													bind:helpDialogOpen={variableHelpOpen}
												/>
											</Card.Content>
										</Collapsible.Content>
									</Collapsible.Root>
								</Card.Header>
							</Card.Root>

							<!-- Answer (une carte de cours n'en a pas : recto = énoncé, verso = correction) -->
							{#if questionType !== 'course_card'}
								<Card.Root>
									<Card.Header>
										<Collapsible.Root bind:open={answerSectionOpen}>
											<Collapsible.Trigger
												class="flex w-full items-center justify-between rounded-md p-2 transition-colors hover:bg-muted/50"
											>
												<Card.Title class="flex items-center gap-2">
													Réponse <span class="text-destructive">*</span>
													<button
														type="button"
														onclick={(e) => {
															e.stopPropagation();
															answerHelpOpen = true;
														}}
														class="text-muted-foreground transition-colors hover:text-foreground"
														aria-label="Aide sur la réponse"
													>
														<CircleQuestionMark class="h-5 w-5" />
													</button>
												</Card.Title>
												<ChevronDown
													class="h-4 w-4 transition-transform duration-200 {answerSectionOpen
														? 'rotate-180'
														: ''}"
												/>
											</Collapsible.Trigger>
											<Collapsible.Content>
												<Card.Content>
													<AnswerEditor
														{questionType}
														bind:blanks={variation.blanks}
														bind:statement={
															() => effectiveStatement(variation),
															(v) => setEffectiveStatement(variation, v)
														}
														statementShared={!variation.statement?.trim() &&
															sharedStatement.trim().length > 0}
													/>
												</Card.Content>
											</Collapsible.Content>
										</Collapsible.Root>
									</Card.Header>
								</Card.Root>
							{/if}

							<!-- Correction (optional) -->
							<Card.Root>
								<Card.Header>
									<Collapsible.Root bind:open={correctionOpen}>
										<Collapsible.Trigger
											class="flex w-full items-center justify-between rounded-md p-2 transition-colors hover:bg-muted/50"
										>
											<Card.Title class="flex items-center gap-2">
												{#if questionType === 'course_card'}
													Verso <span class="text-destructive">*</span>
												{:else}
													Correction (optionnel)
												{/if}
												<button
													type="button"
													onclick={(e) => {
														e.stopPropagation();
														correctionHelpOpen = true;
													}}
													class="text-muted-foreground transition-colors hover:text-foreground"
													aria-label="Aide sur la correction"
												>
													<CircleQuestionMark class="h-5 w-5" />
												</button>
											</Card.Title>
											<ChevronDown
												class="h-4 w-4 transition-transform duration-200 {correctionOpen
													? 'rotate-180'
													: ''}"
											/>
										</Collapsible.Trigger>
										<Collapsible.Content>
											<Card.Content>
												<MarkdownEditor
													bind:value={variationExtras[index].correctionString}
													showParameterization={true}
													variables={variation.variables}
													placeholder={questionType === 'course_card'
														? 'Verso de la carte : ce que l’élève doit savoir...'
														: 'Explication de la solution (optionnel)...'}
													rows={6}
												/>
											</Card.Content>
										</Collapsible.Content>
									</Collapsible.Root>
								</Card.Header>
							</Card.Root>

							<!-- Coup de pouce (idée 5) : indice que l'élève ouvre s'il est bloqué -->
							{#if questionType === 'fill_in_blanks'}
								<Card.Root>
									<Card.Header>
										<Card.Title>Coup de pouce (optionnel)</Card.Title>
										<Card.Description id="hint-help-{index}">
											Un indice que l’élève ouvre s’il est bloqué, jamais en évaluation. Il ne donne
											pas la réponse : {'{{solution}}'} y est refusé.
										</Card.Description>
									</Card.Header>
									<Card.Content class="space-y-3">
										<MyCheckbox
											bind:checked={
												() => variation.hintFromFirstStep === true,
												(checked) => setHintFromFirstStep(index, checked)
											}
											label="La première étape de la correction sert de coup de pouce"
											aria-describedby="hint-help-{index}"
										/>
										{#if !variation.hintFromFirstStep}
											<MarkdownEditor
												bind:value={() => variation.hint ?? '', (text) => setHint(index, text)}
												showParameterization={true}
												variables={variation.variables}
												placeholder="Indice (optionnel) : par exemple « Pense à la table de {'{{a}}'}. »"
												rows={3}
											/>
										{/if}
									</Card.Content>
								</Card.Root>
							{/if}

							<!-- Per-variation overrides -->
							<Card.Root>
								<Card.Header>
									<Collapsible.Root bind:open={variationExtras[index].overridesOpen}>
										<Collapsible.Trigger
											class="flex w-full items-center justify-between rounded-md p-2 transition-colors hover:bg-muted/50"
										>
											<Card.Title>Surcharges (cette variation)</Card.Title>
											<ChevronDown
												class="h-4 w-4 transition-transform duration-200 {variationExtras[index]
													.overridesOpen
													? 'rotate-180'
													: ''}"
											/>
										</Collapsible.Trigger>
										<Card.Description
											>Surcharger les champs partagés pour cette variation</Card.Description
										>
										<Collapsible.Content>
											<Card.Content class="space-y-4">
												<!-- Forme requise (per-variation) -->
												<div class="space-y-2">
													<Label class="text-sm font-medium">Forme requise</Label>
													<MySelect
														type="single"
														bind:value={variationExtras[index].requiredFormSelect}
														items={[...REQUIRED_FORM_OPTIONS]}
													/>
													{#if variationExtras[index].requiredFormSelect === 'custom'}
														<Input
															type="text"
															bind:value={variationExtras[index].requiredFormPattern}
															placeholder="Pattern personnalise (ex: a:integer * b:integer)"
														/>
														<Input
															type="text"
															bind:value={variationExtras[index].requiredFormAcceptable}
															placeholder={ACCEPTABLE_PLACEHOLDER}
														/>
														<Input
															type="text"
															bind:value={variationExtras[index].requiredFormMessage}
															placeholder={FORM_MESSAGE_PLACEHOLDER}
															aria-label="Message si la forme n’est pas respectée"
														/>
													{/if}
												</div>

												<!-- Parametres des trous (per-variation blankDefaults) -->
												<div class="space-y-2">
													<Label class="text-sm font-medium">Paramètres des trous</Label>
													<PrecisionEditor bind:precision={variation.blankDefaults!.precision} />
												</div>

												<!-- Regles de validation -->
												<div class="space-y-2">
													<Label class="text-sm font-medium">Règles de validation</Label>
													<textarea
														class="flex min-h-[60px] w-full rounded-md border border-input bg-background px-3 py-2 font-mono text-sm"
														bind:value={variationExtras[index].validationRulesJson}
														rows={3}
														placeholder="[]"></textarea>
													<p class="text-xs text-muted-foreground">
														Format JSON (tableau de regles)
													</p>
												</div>

												<!-- Formats de reponse -->
												<div class="space-y-2">
													<Label class="text-sm font-medium">Formats de réponse</Label>
													<textarea
														class="flex min-h-[60px] w-full rounded-md border border-input bg-background px-3 py-2 font-mono text-sm"
														bind:value={variationExtras[index].answerFormatsJson}
														rows={3}
														placeholder={'{}'}></textarea>
													<p class="text-xs text-muted-foreground">
														Format JSON (cle = nom de variable, valeur = format)
													</p>
												</div>
											</Card.Content>
										</Collapsible.Content>
									</Collapsible.Root>
								</Card.Header>
							</Card.Root>
						</div>
					{/if}
				{/each}
			</Card.Content>
		</Card.Root>

		<!-- Preview -->
		{#if QuestionPreview}
			<QuestionPreview template={previewTemplate} />
		{:else}
			<Button variant="outline" onclick={loadQuestionPreview}>Charger l'aperçu</Button>
		{/if}
	{/if}

	<!-- Validation Errors Summary -->
	{#if (hasAttemptedPublish || serverErrors.length > 0) && variationErrors.length > 0}
		<div class="rounded-lg border border-destructive/50 bg-destructive/5 p-3">
			<p class="mb-1 text-sm font-medium text-destructive">Erreurs à corriger :</p>
			<ul class="space-y-1 text-xs text-destructive">
				{#each variationErrors as err, i (i)}
					<li>• {err}</li>
				{/each}
			</ul>
		</div>
	{/if}

	<!-- Action Buttons -->
	<div class="flex items-center gap-3">
		<div class="flex flex-1 items-center justify-end gap-3">
			{#if isDirty}
				<span class="text-xs text-amber-600 dark:text-amber-400"
					>Modifications non sauvegardées</span
				>
			{/if}
			<Button variant="outline" onclick={handleCancel} disabled={isSubmitting}>
				<X class="mr-2 h-4 w-4" />{lore.actions.cancel}</Button
			>
			{#if status === 'published'}
				<Button
					variant="secondary"
					onclick={() => (showUnpublishDialog = true)}
					disabled={isSubmitting || (jsonMode && !jsonValid)}
					class="bg-amber-100 text-amber-900 hover:bg-amber-200 dark:bg-amber-900 dark:text-amber-100"
				>
					<FileText class="mr-2 h-4 w-4" />
					Repasser en brouillon
				</Button>
				<Button
					onclick={handleSavePublished}
					disabled={isSubmitting || (jsonMode && !jsonValid)}
					class="bg-green-600 hover:bg-green-700 dark:bg-green-700 dark:hover:bg-green-800"
				>
					<CheckCircle2 class="mr-2 h-4 w-4" />
					{isSubmitting ? 'Enregistrement...' : 'Enregistrer'}
				</Button>
			{:else}
				<Button
					variant="secondary"
					onclick={() => handleSaveDraft()}
					disabled={isSubmitting || (jsonMode && !jsonValid)}
					class="bg-amber-100 text-amber-900 hover:bg-amber-200 dark:bg-amber-900 dark:text-amber-100"
				>
					<FileText class="mr-2 h-4 w-4" />
					{isSubmitting ? 'Enregistrement...' : 'Enregistrer brouillon'}
				</Button>
				<Button
					onclick={handlePublish}
					disabled={isSubmitting || (jsonMode && !jsonValid)}
					class="bg-green-600 hover:bg-green-700 dark:bg-green-700 dark:hover:bg-green-800"
				>
					<CheckCircle2 class="mr-2 h-4 w-4" />
					{isSubmitting ? 'Publication...' : 'Publier'}
				</Button>
			{/if}
		</div>
	</div>
</div>

<!-- Confirmation du retour en brouillon (même texte que la liste) -->
<Dialog.Root bind:open={showUnpublishDialog}>
	<Dialog.Content>
		<Dialog.Header>
			<Dialog.Title>Repasser en brouillon</Dialog.Title>
			<Dialog.Description>{UNPUBLISH_CONFIRM_TEXT}</Dialog.Description>
		</Dialog.Header>
		<div class="flex justify-end gap-2">
			<Button variant="outline" onclick={() => (showUnpublishDialog = false)}>Annuler</Button>
			<Button variant="destructive" onclick={confirmUnpublish} disabled={isSubmitting}
				>Repasser en brouillon</Button
			>
		</div>
	</Dialog.Content>
</Dialog.Root>

<!-- Duplicate Variation Dialog -->
<Dialog.Root bind:open={showDuplicateDialog}>
	<Dialog.Content>
		<Dialog.Header>
			<Dialog.Title>Dupliquer une variation</Dialog.Title>
			<Dialog.Description>
				Choisissez la variation source à copier dans la variation actuelle (Variation {currentVariationIndex +
					1}).
			</Dialog.Description>
		</Dialog.Header>

		<div class="space-y-4 py-4">
			<div class="space-y-2">
				<Label for="source-variation">Variation source</Label>
				<MySelect
					id="source-variation"
					type="single"
					value={String(duplicateSourceIndex)}
					onValueChange={(v) => (duplicateSourceIndex = Number(v))}
					items={variations.map((_, index) => ({
						value: String(index),
						label: `Variation ${index + 1}${index === 0 ? ' (Référence)' : ''}`
					}))}
				/>
				<p class="text-xs text-muted-foreground">
					Le contenu de cette variation sera copié et écrasera le contenu actuel de la Variation {currentVariationIndex +
						1}.
				</p>
			</div>
		</div>

		<Dialog.Footer>
			<Button variant="outline" onclick={() => (showDuplicateDialog = false)}
				>{lore.actions.cancel}</Button
			>
			<Button onclick={duplicateVariation}>
				<Copy class="mr-2 h-4 w-4" />
				Dupliquer
			</Button>
		</Dialog.Footer>
	</Dialog.Content>
</Dialog.Root>

<!-- Help Dialogs -->
<QuestionTemplateHelpDialogs
	bind:titleDescriptionHelpOpen
	bind:exerciseInstructionHelpOpen
	bind:categorizationHelpOpen
	bind:variationsHelpOpen
	bind:statementHelpOpen
	bind:answerHelpOpen
	bind:correctionHelpOpen
/>
