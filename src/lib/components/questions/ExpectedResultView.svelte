<!--
	ExpectedResultView
	==================

	Décor écran du résultat attendu (chantier `corrections-modeles`, 3b, R4) : les
	réponses seules, rendues depuis `buildExpectedResult`.

	- une case : la valeur seule, en grand ;
	- plusieurs cases : les lignes à case complétées (bloc d'un QCM réduit à ses bons choix) ;
	- QCM seul : les bons choix, chacun avec sa lettre (« B. 12 ») ;
	- figure, construction, point à placer, tableau de signes : l'objet rempli juste.

	Aucune réponse d'élève ici : seulement les solutions du modèle, toute valeur
	math en formule (`simple-correction-markdown`).
-->
<script lang="ts">
	import { MarkdownRenderer } from '#lib/components/markdown/index.ts';
	import InlineMarkdown from '#lib/components/markdown/InlineMarkdown.svelte';
	import ChoiceList from '#lib/components/markdown/nodes/ChoiceList.svelte';
	import FigureAnswer from './FigureAnswer.svelte';
	import BuildAnswer from './BuildAnswer.svelte';
	import SignTableAnswer from './SignTableAnswer.svelte';
	import ChoiceCasesScope from './ChoiceCasesScope.svelte';
	import type { ExpectedResult } from '#lib/questions/expected-result.ts';
	import {
		colorLatex,
		expectedOnlyMarkdown,
		filledMarkdown,
		inlineMath,
		solutionMarkdown,
		textToLatex
	} from '#lib/questions/simple-correction-markdown.ts';

	interface Props {
		result: ExpectedResult;
		class?: string;
		/** Lignes centrées (verso de la carte), comme la correction simple */
		centered?: boolean;
	}

	let { result, class: className = '', centered = false }: Props = $props();

	/** La valeur seule : formule, ou texte en formule, couleur des solutions */
	function valueMarkdown(value: string, context: 'math' | 'text'): string {
		return inlineMath(colorLatex(context === 'math' ? value : textToLatex(value), 'solution'));
	}
</script>

<div class="expected-result space-y-3 {className}" class:centered data-testid="expected-result">
	{#each result.items as item, i (i)}
		{#if item.kind === 'value'}
			<div class="space-y-1 text-center" data-kind="value">
				{#if item.possible}<p class="line-label">Une réponse possible :</p>{/if}
				<!-- Un `div`, pas un `p` : `main p` impose la taille du texte (app.css, !important) -->
				<div class="expected-value">
					<InlineMarkdown content={valueMarkdown(item.value, item.context)} />
				</div>
			</div>
		{:else if item.kind === 'choices'}
			<div data-kind="choices">
				<ChoiceList onlyCorrect multiple={item.multiple} items={item.choices} />
			</div>
		{:else if item.kind === 'filled-statement'}
			<div data-kind="filled-statement">
				{#if item.possible}<p class="line-label">Une réponse possible :</p>{/if}
				<ChoiceCasesScope choiceCases={item.choiceCases ?? []}>
					<MarkdownRenderer content={filledMarkdown(item.markdown, item.fills)} />
				</ChoiceCasesScope>
			</div>
		{:else if item.kind === 'solution'}
			<div data-kind="solution">
				{#if item.possible}<p class="line-label">Une réponse possible :</p>{/if}
				<InlineMarkdown content={solutionMarkdown(item.lhs, item.latex, true)} />
			</div>
		{:else if item.kind === 'expected-only'}
			<div class="line-row" data-kind="expected-only">
				<span class="line-label">
					{item.possible ? 'Une réponse possible :' : 'Réponse attendue :'}
				</span>
				<InlineMarkdown content={expectedOnlyMarkdown(item.value, item.context)} />
			</div>
		{:else if item.kind === 'figure'}
			<div data-kind="figure">
				<FigureAnswer source={item.source} answer={null} status="solution" />
			</div>
		{:else if item.kind === 'build'}
			<div data-kind="build">
				<BuildAnswer
					kind={item.buildKind}
					source={item.source}
					answer={null}
					status="solution"
					answers={item.answers}
					expected={item.expected}
				/>
			</div>
		{:else if item.kind === 'sign-table'}
			<div data-kind="sign-table">
				<SignTableAnswer source={item.source} first={item.index} cells={item.cells} />
			</div>
		{/if}
	{/each}
</div>

<style>
	/* Couleurs des solutions : palette de TinyMath (`--color-answer-*`, app.css) */
	.expected-result {
		--expected-correct: var(--color-answer-correct);
	}

	/* La valeur seule, en grand (R4), au zoom de lecture du site */
	.expected-value {
		font-size: calc(1.875rem * var(--font-scale, 1));
		line-height: 1.3;
	}

	/* Centrée (verso de la carte) : énoncé rempli et lignes ; les choix d'un QCM
	   gardent leur alignement de liste */
	.centered :is([data-kind='filled-statement'], [data-kind='solution']) {
		text-align: center;
	}
	.centered .line-row {
		justify-content: center;
	}

	.line-row {
		display: flex;
		flex-wrap: wrap;
		align-items: baseline;
		gap: 0.25rem 0.5rem;
	}

	.line-label {
		font-size: 0.875rem;
		font-weight: 600;
		color: var(--color-muted-foreground);
	}
</style>
