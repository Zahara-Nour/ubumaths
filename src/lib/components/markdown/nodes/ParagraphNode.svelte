<!--
	ParagraphNode Component
	=======================

	Renders a paragraph with inline children (text, math, line breaks, blanks).
	Handles whitespace preservation for math-inline elements.

	Features:
	- Recursive rendering of inline children
	- Whitespace preservation adjacent to math elements
	- Fill-in-the-blank input support
	- Proper styling with Tailwind

	Problem solved:
	`display: inline-block` on math-field elements causes adjacent
	whitespace to collapse. We convert spaces adjacent to math-inline
	elements to non-breaking spaces (en-space) to preserve them.

	@see ExerciseDisplay.svelte for original implementation
	@see HeadingNode.svelte for similar inline rendering
	@see BlankInput.svelte for blank input rendering
-->
<script lang="ts">
	import { sanitizeUrl } from '#lib/utils/sanitize-url.ts';
	import type { InlineNode, InputState, InternalLinkReferenceType } from '#lib/ubumark/index.ts';
	import type { CapitalPairs, GenericFunctionConfig } from '#lib/mathAST/parser/types.ts';
	import type { ExerciseHint } from '#lib/exercises/types.ts';
	import MathInline from './MathInline.svelte';
	import InlineColor from './InlineColor.svelte';
	import MathPrompt from './MathPrompt.svelte';
	import TextNode from './TextNode.svelte';
	import { inlineDetailClass } from '../detail-styles';
	import BlankInput from './BlankInput.svelte';
	import HintReference from './HintReference.svelte';
	import InternalLink from './InternalLink.svelte';
	import type { ViewerRole } from '#lib/resources/index.ts';
	import {
		hasPrompts,
		expressionToFlashLatex,
		expressionToLatex,
		replacePromptsWithValues,
		replacePromptsWithPrefilled
	} from '../utils/math-utils';
	import { readContentLocale } from '../content-locale';
	import { readCapitalPairs } from '../content-capital-pairs';
	import { readDigitGrouping } from '../content-digit-grouping';

	interface Props {
		children: InlineNode[];
		class?: string;
		/** Élément englobant : `span` dans une cellule de tableau (ni marge ni style de paragraphe) */
		element?: 'p' | 'span';
		/** Unified input states for both text blanks and math prompts */
		inputs?: InputState[];
		/** Callback when any input value changes (text or math) */
		onInputChange?: (index: number, value: string) => void;
		/** Callback when user submits a text blank (Enter key) */
		onInputSubmit?: (index: number) => void;
		/** Whether inputs are disabled (e.g., after submission) */
		inputsDisabled?: boolean;
		/** Flash mode: show blanks as static placeholders (______ for text, \boxed{?} for math) */
		flashMode?: boolean;
		/** Correction mode: show blanks filled with correct answers (styled inline text) */
		correctionMode?: boolean;
		/** Pre-fill math prompts with correct values (flash back mode) */
		correctValues?: Record<string, string>;
		/** Pre-fill blanks with initial values in flash mode */
		prefilledValues?: Record<string, string>;
		/** LaTeX to insert when Space is pressed in math mode */
		mathModeSpace?: string;
		/** Sens de `AB` (champs de réponse : raccourcis `AA`, `RR`… coupés en mode longueur) */
		capitalPairs?: CapitalPairs;
		/** Display LaTeX overrides for expression nodes (e.g., with removeSpaces applied) */
		expressionDisplayMap?: Record<string, string>;
		/** Callback when a hashtag is clicked */
		onHashtagClick?: (tag: string) => void;
		/** Callback when a mention is clicked */
		onMentionClick?: (username: string) => void;
		/** Configuration for generic function names (f, g, h, P, Q, etc.) */
		genericFunctions?: GenericFunctionConfig | null;
		/** Available hints for {{hint:id}} references */
		hints?: ExerciseHint[];
		/** Callback when a hint is opened */
		onHintOpen?: (hintId: string) => void;
		/** Viewer role for internal links, used to pick the right route */
		internalLinkRole?: ViewerRole;
		/** Callback when an internal link is clicked */
		onInternalLinkClick?: (referenceType: InternalLinkReferenceType, uuid: string) => void;
	}

	let {
		children,
		class: className = '',
		element = 'p',
		inputs = [],
		onInputChange,
		onInputSubmit,
		inputsDisabled = false,
		flashMode = false,
		correctionMode = false,
		correctValues,
		prefilledValues,
		mathModeSpace,
		capitalPairs,
		expressionDisplayMap,
		onHashtagClick,
		onMentionClick,
		genericFunctions,
		hints = [],
		onHintOpen,
		internalLinkRole,
		onInternalLinkClick
	}: Props = $props();

	// Langue du contenu (séparateur décimal), posée par MarkdownRenderer
	const contentLocale = readContentLocale();
	// Sens de `AB` pour écrire les formules : la prop (champ de réponse) ou, à défaut, celui
	// posé par la carte de la question
	const contextCapitalPairs = readCapitalPairs();
	const writingCapitalPairs = () => capitalPairs ?? contextCapitalPairs();
	// Seuil des espaces de groupement de la question affichée, posé par sa carte
	const digitGrouping = readDigitGrouping();

	/**
	 * Ligne faite d'une seule formule `$…$` (espaces mis à part) : marquée
	 * `data-formula-only`, qu'un parent peut centrer (recto de la carte)
	 */
	const formulaOnly = $derived.by(() => {
		const meaningful = children.filter((c) => !(c.type === 'text' && c.content.trim() === ''));
		return meaningful.length === 1 && meaningful[0].type === 'math-inline';
	});

	/**
	 * Check if adjacent node is inline-block (math, blank, hint, or internal-link) for whitespace handling
	 */
	function isInlineBlockNode(node: InlineNode | undefined): boolean {
		return (
			node?.type === 'math-inline' ||
			node?.type === 'blank' ||
			node?.type === 'hint-reference' ||
			node?.type === 'internal-link'
		);
	}

	/**
	 * Get input state by index
	 */
	function getInputState(index: number): InputState | undefined {
		return inputs.find((i) => i.index === index);
	}

	/**
	 * Handle whitespace preservation for text adjacent to math.
	 * Uses en-space for better visibility.
	 *
	 * We use &ensp; rather than word-joiner (U+2060) because:
	 * - &ensp; is universally supported and well-understood
	 * - Line breaks right before/after math expressions are rarely desirable
	 * - It reliably prevents whitespace collapse in all browsers
	 */
	function adjustTextForMath(
		content: string,
		prevIsMath: boolean,
		nextIsMath: boolean
	): { content: string; hasLeadingSpace: boolean; hasTrailingSpace: boolean } {
		let adjusted = content;
		const hasLeadingSpace = content.startsWith(' ') && prevIsMath;
		const hasTrailingSpace = content.endsWith(' ') && nextIsMath;

		if (hasLeadingSpace) {
			adjusted = adjusted.slice(1);
		}
		if (hasTrailingSpace) {
			adjusted = adjusted.slice(0, -1);
		}

		return { content: adjusted, hasLeadingSpace, hasTrailingSpace };
	}
</script>

<svelte:element
	this={element}
	class="{element === 'p' ? 'mb-4' : ''} text-foreground {className}"
	data-formula-only={formulaOnly || undefined}
>
	{#each children as child, index (index)}
		{#if child.type === 'text'}
			{@const prevIsInlineBlock = isInlineBlockNode(children[index - 1])}
			{@const nextIsInlineBlock = isInlineBlockNode(children[index + 1])}
			{@const adjusted = adjustTextForMath(child.content, prevIsInlineBlock, nextIsInlineBlock)}
			{#if adjusted.hasLeadingSpace}&ensp;{/if}<TextNode
				content={adjusted.content}
				bold={child.bold}
				italic={child.italic}
				code={child.code}
				detail={child.detail}
				color={child.color}
				unknownClasses={child.unknownClasses}
				terms={child.terms}
				termOffset={adjusted.hasLeadingSpace ? 1 : 0}
			/>{#if adjusted.hasTrailingSpace}&ensp;{/if}
		{:else if child.type === 'math-inline'}
			{#if hasPrompts(child.expression, child.syntax, writingCapitalPairs())}
				{#if flashMode}
					{@const displayExpr = child.expressionName
						? expressionDisplayMap?.[child.expressionName]
						: undefined}
					{@const baseLatex =
						displayExpr ??
						expressionToLatex(
							child.expression,
							child.syntax,
							genericFunctions,
							contentLocale(),
							writingCapitalPairs(),
							digitGrouping()
						)}
					{@const flashLatex = prefilledValues
						? replacePromptsWithPrefilled(baseLatex, prefilledValues)
						: (displayExpr ??
							expressionToFlashLatex(
								child.expression,
								child.syntax,
								genericFunctions,
								contentLocale(),
								writingCapitalPairs(),
								digitGrouping()
							))}
					{#key flashLatex}
						<MathInline expression={flashLatex} syntax="latex" bold={child.bold} />
					{/key}
				{:else if correctionMode && correctValues}
					{@const latex = expressionToLatex(
						child.expression,
						child.syntax,
						genericFunctions,
						contentLocale(),
						writingCapitalPairs(),
						digitGrouping()
					)}
					{@const filledLatex = replacePromptsWithValues(latex, correctValues)}
					{#key filledLatex}
						<MathInline expression={filledLatex} syntax="latex" bold={child.bold} />
					{/key}
				{:else}
					{#key child.expression}
						<MathPrompt
							expression={child.expression}
							syntax={child.syntax}
							display="inline"
							inputs={inputs.filter((i) => i.type === 'math')}
							onPromptChange={onInputChange}
							disabled={inputsDisabled}
							{correctValues}
							{prefilledValues}
							{genericFunctions}
							{mathModeSpace}
							{capitalPairs}
						/>
					{/key}
				{/if}
			{:else if child.detail}
				<!-- Formule d'un détail en ligne `[…]{.rappel}` (ADR 0017) -->
				<span class={inlineDetailClass(child.detail)}>
					<InlineColor color={child.color}>
						{#key child.expression}
							<MathInline
								expression={child.expression}
								syntax={child.syntax}
								{genericFunctions}
								bold={child.bold}
							/>
						{/key}
					</InlineColor>
				</span>
			{:else}
				<!-- Formule d'un texte coloré `[…]{.orange}` (ADR 0042) -->
				<InlineColor color={child.color}>
					{#key child.expression}
						<MathInline
							expression={child.expression}
							syntax={child.syntax}
							{genericFunctions}
							bold={child.bold}
						/>
					{/key}
				</InlineColor>
			{/if}
		{:else if child.type === 'blank'}
			{#if flashMode}
				{@const prefilled = prefilledValues?.[String(child.index)]}
				{#if prefilled}
					<span class="flash-blank flash-prefilled">{prefilled}</span>
				{:else}
					<span class="flash-blank">______</span>
				{/if}
			{:else if correctionMode}
				{@const state = getInputState(child.index)}
				<span class="correction-answer">{state?.value ?? ''}</span>
			{:else}
				{@const state = getInputState(child.index)}
				<BlankInput
					index={child.index}
					value={state?.value ?? ''}
					disabled={inputsDisabled}
					isCorrect={state?.isCorrect ?? null}
					unoptimal={state?.unoptimal ?? false}
					suggestions={state?.suggestions}
					onValueChange={(value) => onInputChange?.(child.index, value)}
					onSubmit={() => onInputSubmit?.(child.index)}
				/>
			{/if}
		{:else if child.type === 'link'}
			<a
				href={sanitizeUrl(child.url)}
				title={child.title}
				class="text-primary underline hover:text-primary/80"
				target="_blank"
				rel="noopener noreferrer"
			>
				{child.text}
			</a>
		{:else if child.type === 'hashtag'}
			{#if onHashtagClick}
				<button
					type="button"
					class="hashtag cursor-pointer font-medium text-primary hover:text-primary/80"
					onclick={() => onHashtagClick?.(child.tag)}
				>
					#{child.tag}
				</button>
			{:else}
				<!-- Pas de page de recherche par étiquette : du texte, pas un lien mort -->
				<span class="hashtag font-medium text-primary">#{child.tag}</span>
			{/if}
		{:else if child.type === 'mention'}
			{#if onMentionClick}
				<button
					type="button"
					class="mention cursor-pointer font-medium text-primary hover:text-primary/80"
					onclick={() => onMentionClick?.(child.username)}
				>
					@{child.username}
				</button>
			{:else}
				<!-- Pas de page de profil public : du texte, pas un lien mort -->
				<span class="mention font-medium text-primary">@{child.username}</span>
			{/if}
		{:else if child.type === 'hint-reference'}
			<HintReference hintId={child.hintId} {hints} {onHintOpen} />
		{:else if child.type === 'curriculum-point'}
			<!-- Pastille de point du programme : invisible hors de l'éditeur du prof -->
		{:else if child.type === 'internal-link'}
			<InternalLink
				referenceType={child.referenceType}
				uuid={child.uuid}
				label={child.label}
				role={internalLinkRole}
				onClick={onInternalLinkClick}
			/>
		{:else if child.type === 'line-break'}
			{#if child.hard}<br />{/if}
		{/if}
	{/each}
</svelte:element>

<style>
	.flash-blank {
		display: inline-block;
		font-weight: 600;
		letter-spacing: 0.05em;
		color: var(--color-muted-foreground);
		vertical-align: baseline;
	}

	.correction-answer {
		font-weight: 600;
		color: hsl(142.1 76.2% 36.3%);
	}
</style>
