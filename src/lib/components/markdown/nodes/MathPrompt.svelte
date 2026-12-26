<!--
	MathPrompt Component
	====================

	Renders math expressions with editable \placeholder[N]{} prompts using MathLive.
	Uses <math-field readonly> which allows editing only in designated prompt areas.

	Features:
	- Editable prompts within readonly math expression
	- Validation state styling (correct/unoptimal/incorrect/neutral)
	- Two display modes: inline and block
	- Callbacks for prompt value changes

	@see MathLive fill-in-the-blank: https://mathlive.io/mathfield/guides/fill-in-the-blank/
	@module components/markdown/nodes/MathPrompt
-->
<script lang="ts">
	import '#lib/utils/mathlive-styles.ts';
	import 'mathlive';
	import type { InputState } from '#lib/ubumark/index.ts';
	import type { CapitalPairs, GenericFunctionConfig } from '#lib/mathAST/parser/types.ts';
	import type { MathfieldElement } from 'mathlive';
	import { withoutCapitalPairShortcuts } from '#lib/questions/capital-pairs.ts';
	import { noStrikeSheet } from '../mathlive-no-strike';
	import { expressionToLatex, extractPromptIndices } from '../utils/math-utils';
	import { readContentLocale } from '../content-locale';
	import { readCapitalPairs } from '../content-capital-pairs';
	import { readDigitGrouping } from '../content-digit-grouping';
	import {
		hasUnsafeMathCommand,
		isRefusedRestrictedFormula,
		readProjectMediaOnly,
		readRestrictedRendering
	} from '../restricted-rendering';

	/**
	 * MathLive math-field element interface
	 * MathLive doesn't provide official TypeScript definitions,
	 * so we define the subset of the API we use.
	 */
	interface MathFieldElement extends HTMLElement {
		/** Get current value from a specific prompt by ID */
		getPromptValue(id: string): string | undefined;
		/** Set the value of a specific prompt by ID */
		setPromptValue(id: string, value: string, options?: { silenceNotifications?: boolean }): void;
		/** Set validation state for a prompt */
		setPromptState(id: string, state: 'correct' | 'incorrect' | undefined): void;
	}

	interface Props {
		/** Math expression (custom or LaTeX syntax) */
		expression: string;
		/** Syntax type of the expression */
		syntax: 'latex' | 'custom';
		/** Display mode: inline blends with text, block is centered */
		display?: 'inline' | 'block';
		/** Input states for validation display */
		inputs?: InputState[];
		/** Callback when a prompt value changes */
		onPromptChange?: (index: number, value: string) => void;
		/** Whether prompts are disabled (e.g., after submission) */
		disabled?: boolean;
		/** Pre-fill prompts with correct answer values (flash back mode). Map of prompt ID → LaTeX value */
		correctValues?: Record<string, string>;
		/** Pre-fill prompts with initial values (prefilled blanks). Map of prompt ID → LaTeX value */
		prefilledValues?: Record<string, string>;
		/** Additional CSS classes */
		class?: string;
		/** Configuration for generic function names (f, g, h, P, Q, etc.) */
		genericFunctions?: GenericFunctionConfig | null;
		/** LaTeX to insert when Space is pressed in math mode (e.g. '\\,' for thin space) */
		mathModeSpace?: string;
		/**
		 * Sens de `AB` dans la question : en mode `'length'`, les raccourcis MathLive qui
		 * transforment deux majuscules collées (`AA` → ∀, `RR` → ℝ…) sont coupés (Q-N)
		 */
		capitalPairs?: CapitalPairs;
	}

	let {
		expression,
		syntax,
		display = 'inline',
		inputs = [],
		onPromptChange,
		disabled = false,
		correctValues,
		prefilledValues,
		class: className = '',
		genericFunctions,
		mathModeSpace,
		capitalPairs
	}: Props = $props();

	// Langue du contenu (séparateur décimal), posée par MarkdownRenderer
	const contentLocale = readContentLocale();
	// Sens de `AB` pour écrire les formules : la prop (champ de réponse) ou, à défaut, celui
	// posé par la carte de la question
	const contextCapitalPairs = readCapitalPairs();
	const writingCapitalPairs = () => capitalPairs ?? contextCapitalPairs();
	// Seuil des espaces de groupement de la question affichée, posé par sa carte
	const digitGrouping = readDigitGrouping();

	// Convert to LaTeX for rendering, embedding prefilled values in placeholder syntax
	let latex = $derived.by(() => {
		let base = expressionToLatex(
			expression,
			syntax,
			genericFunctions,
			contentLocale(),
			writingCapitalPairs(),
			digitGrouping()
		);
		if (prefilledValues && !correctValues) {
			for (const [id, value] of Object.entries(prefilledValues)) {
				base = base.replace(
					new RegExp(`\\\\placeholder\\[${id}\\]\\{[^}]*\\}`),
					`\\placeholder[${id}]{${value}}`
				);
			}
		}
		return base;
	});

	// Mode restreint (chat élève) : une commande MathLive de style, classe,
	// identifiant, données ou lien ne part pas dans MathLive — texte (S1) ; une
	// formule trop longue ou trop imbriquée non plus (rendu de plusieurs Mo).
	// `expression` d'abord : hors bornes, `latex` n'est jamais calculé (`$derived`
	// paresseux) — sa conversion lèverait sur une entrée géante.
	const isRestricted = readRestrictedRendering();
	// Cahier de texte (lecteurs anonymes du lien public, décision du 2026-11-08) : une
	// commande à attributs ferait charger une adresse choisie — texte, comme `MathInline`
	const isProjectMediaOnly = readProjectMediaOnly();
	let unsafe = $derived(
		(isRestricted() &&
			(isRefusedRestrictedFormula(expression) || isRefusedRestrictedFormula(latex))) ||
			(isProjectMediaOnly() && (hasUnsafeMathCommand(expression) || hasUnsafeMathCommand(latex)))
	);

	// Extract prompt indices from the expression
	let promptIndices = $derived(extractPromptIndices(expression, syntax, writingCapitalPairs()));

	// Nom lu par un lecteur d'écran : le champ MathLive porte toutes ses cases, qui ne peuvent
	// pas avoir chacune leur nom (elles vivent dans le champ, pas dans le DOM de la page)
	let fieldLabel = $derived(
		promptIndices.length === 0
			? undefined
			: promptIndices.length === 1
				? 'Expression à compléter, une case'
				: `Expression à compléter, ${promptIndices.length} cases`
	);

	let mathField: HTMLElement | undefined = $state();

	/**
	 * Réponse fausse jamais barrée : MathLive trace un trait en travers d'une case
	 * « incorrect », de la couleur `--incorrect-color` ; posée (couleurs de la
	 * correction, David 2026-12-15), elle rendrait la réponse illisible. Le trait
	 * est dans son shadow DOM : retiré par une feuille adoptée (cf. measured-frame.ts).
	 */
	$effect(() => {
		const shadow = mathField?.shadowRoot;
		if (!shadow || !('adoptedStyleSheets' in shadow)) return;
		const sheet = noStrikeSheet();
		if (!sheet || shadow.adoptedStyleSheets.includes(sheet)) return;
		shadow.adoptedStyleSheets = [...shadow.adoptedStyleSheets, sheet];
	});

	// Cases justes mais de forme non optimale (R12, ambre)
	let unoptimalPrompts = $derived(
		promptIndices.filter((idx) =>
			inputs.some((i) => i.index === idx && i.isCorrect === true && i.unoptimal === true)
		)
	);
	// MathLive ne connaît que « correct » / « incorrect » : l'ambre passe par la couleur
	// « correct » de TOUTE la formule. Appliquée seulement si aucune case de la formule
	// n'est pleinement juste (sinon elle virerait à l'ambre à tort).
	let amberField = $derived(
		unoptimalPrompts.length > 0 &&
			!promptIndices.some((idx) =>
				inputs.some((i) => i.index === idx && i.isCorrect === true && i.unoptimal !== true)
			)
	);
	// L'état ne doit pas passer par la seule couleur : un libellé par case corrigée
	const uid = $props.id();
	const statesId = `${uid}-etats`;
	let stateLabels = $derived(
		promptIndices.flatMap((idx) => {
			const input = inputs.find((i) => i.index === idx);
			if (!input || input.isCorrect === null) return [];
			const label =
				input.isCorrect === false
					? 'fausse'
					: input.unoptimal === true
						? 'forme à améliorer'
						: 'juste';
			return [`Case ${idx + 1} : ${label}`];
		})
	);
	let describedBy = $derived(stateLabels.length > 0 ? statesId : undefined);

	let unoptimalAttr = $derived(
		unoptimalPrompts.length > 0 ? unoptimalPrompts.join(' ') : undefined
	);

	/**
	 * Handle input events from the math field
	 * Extracts values from all prompts and notifies parent
	 */
	function handleInput() {
		if (!mathField) return;

		try {
			const field = mathField as MathFieldElement;
			for (const idx of promptIndices) {
				const value = field.getPromptValue(String(idx));
				if (value !== undefined) {
					onPromptChange?.(idx, value);
				}
			}
		} catch (error) {
			console.error('MathPrompt: Error reading prompt values:', error);
		}
	}

	/**
	 * Pre-fill prompts with correct answer values (flash back / correction mode)
	 */
	$effect(() => {
		if (!mathField || !correctValues) return;

		try {
			const field = mathField as MathFieldElement;
			for (const [id, value] of Object.entries(correctValues)) {
				field.setPromptValue(id, value, { silenceNotifications: true });
				field.setPromptState(id, 'correct');
			}
		} catch (error) {
			console.error('MathPrompt: Error setting correct values:', error);
		}
	});

	/** Champ MathLive (garde de type, sans importer mathlive à l'exécution ici) */
	function isMathfield(element: HTMLElement): element is MathfieldElement {
		return element.tagName === 'MATH-FIELD';
	}

	/**
	 * « log » tapé = logarithme décimal, `\log` sans base (convention du dépôt, Tle techno).
	 * Le raccourci de MathLive écrit `\log_{#?}` : sa case de base avale « (7) » et
	 * la réponse est jugée fausse (décision Q27, journal questions-ttechno § 35).
	 * Déclaré AVANT le filtre des majuscules : les raccourcis qu'il garde et remet
	 * contiennent déjà `log`.
	 */
	$effect(() => {
		if (!mathField || !isMathfield(mathField)) return;
		if (mathField.inlineShortcuts.log === '\\log') return;
		mathField.inlineShortcuts = { ...mathField.inlineShortcuts, log: '\\log' };
	});

	/** Raccourcis du champ avant le filtre : remis quand le sens n'est plus « longueur » */
	let originalShortcuts: MathfieldElement['inlineShortcuts'] | undefined;

	/**
	 * Mode longueur (Q-N) : `AA'` reste la longueur AA', pas `∀'`. Posé au montage,
	 * avant toute saisie (une option posée sur un champ focalisé referme le clavier).
	 * L'aperçu de l'éditeur garde le champ quand l'auteur change de sens : les
	 * raccourcis d'origine y sont alors rétablis.
	 */
	$effect(() => {
		if (!mathField || !isMathfield(mathField)) return;
		if (writingCapitalPairs() === 'length') {
			if (originalShortcuts) return;
			originalShortcuts = mathField.inlineShortcuts;
			mathField.inlineShortcuts = withoutCapitalPairShortcuts(originalShortcuts);
		} else if (originalShortcuts) {
			mathField.inlineShortcuts = originalShortcuts;
			originalShortcuts = undefined;
		}
	});

	/**
	 * Configure mathModeSpace on the math-field element
	 */
	$effect(() => {
		if (!mathField || !mathModeSpace) return;
		// Set MathLive custom property on the DOM element (library boundary)
		Object.assign(mathField, { mathModeSpace });
	});

	/**
	 * Update prompt states (correct/incorrect) when inputs prop changes
	 */
	$effect(() => {
		if (!mathField) return;

		try {
			const field = mathField as MathFieldElement;
			for (const idx of promptIndices) {
				const inputState = inputs.find((i) => i.index === idx);
				if (inputState) {
					const state =
						inputState.isCorrect === true
							? 'correct'
							: inputState.isCorrect === false
								? 'incorrect'
								: undefined;
					field.setPromptState(String(idx), state);
				}
			}
		} catch (error) {
			console.error('MathPrompt: Error updating prompt states:', error);
		}
	});
</script>

{#if unsafe}
	<code class="restricted-math {className}">${expression}$</code>
{:else if display === 'block'}
	<div class="math-prompt-block-container my-6 flex justify-center {className}">
		<math-field
			readonly
			{disabled}
			bind:this={mathField}
			oninput={handleInput}
			class="math-prompt-block"
			class:math-prompt-unoptimal={amberField}
			data-unoptimal-prompts={unoptimalAttr}
			aria-label={fieldLabel}
			aria-describedby={describedBy}
		>
			{latex}
		</math-field>
		{#if describedBy}<span id={statesId} class="sr-only">{stateLabels.join(' ; ')}</span>{/if}
	</div>
{:else}
	<math-field
		readonly
		{disabled}
		bind:this={mathField}
		oninput={handleInput}
		class="math-prompt-inline {className}"
		class:math-prompt-unoptimal={amberField}
		data-unoptimal-prompts={unoptimalAttr}
		aria-label={fieldLabel}
		aria-describedby={describedBy}
	>
		{latex}
	</math-field>{#if describedBy}<span id={statesId} class="sr-only">{stateLabels.join(' ; ')}</span
		>{/if}
{/if}

<style>
	/* Inline math prompt - blend with text flow */
	:global(.math-prompt-inline) {
		display: inline-block;
		vertical-align: baseline;
		font-size: inherit;
		line-height: 1;
		margin: 0 0.125rem;
	}

	/* Block math prompt - centered display */
	:global(.math-prompt-block) {
		display: inline-block;
		font-size: 1.5rem;
		line-height: 1.4;
	}

	/* Formule figée (après « Valider », réponse enregistrée) : lisible, jamais
	   estompée — MathLive pose `opacity: .5` sur `:host([disabled])` (David, 2026-12-15) */
	:global(math-field.math-prompt-block[disabled]),
	:global(math-field.math-prompt-inline[disabled]) {
		opacity: 1;
	}

	/* Style the prompts (editable areas) */
	:global(math-field[readonly] .ML__prompt) {
		background-color: color-mix(in srgb, var(--color-muted) 30%, transparent);
		border-radius: 0.25rem;
		padding: 0 0.25em;
		min-width: 2em;
	}

	:global(math-field[readonly] .ML__prompt:focus-within) {
		background-color: color-mix(in srgb, var(--color-accent) 30%, transparent);
		outline: 2px solid var(--color-ring);
		outline-offset: 1px;
	}

	/* Cases jugées : couleurs de la correction (`--color-answer-*`), mêmes qu'au verso
	   (David, 2026-12-15). Variables de MathLive, qui traversent son shadow DOM : valeur
	   et cadre de la case. Le trait qui barre une réponse fausse est retiré (script). */
	:global(math-field.math-prompt-block),
	:global(math-field.math-prompt-inline) {
		--correct-color: var(--color-answer-correct);
		--incorrect-color: var(--color-answer-incorrect);
	}

	/* Correct state */
	:global(math-field[readonly] .ML__prompt.ML__correct) {
		background-color: color-mix(in srgb, var(--color-answer-correct) 15%, transparent);
		border: 1px solid var(--color-answer-correct);
	}

	/* Forme non optimale (R12) : la couleur « correct » de MathLive passe à l'ambre */
	:global(math-field.math-prompt-unoptimal) {
		--correct-color: var(--color-answer-unoptimal);
	}

	/* Incorrect state */
	:global(math-field[readonly] .ML__prompt.ML__incorrect) {
		background-color: color-mix(in srgb, var(--color-answer-incorrect) 15%, transparent);
		border: 1px solid var(--color-answer-incorrect);
	}
</style>
