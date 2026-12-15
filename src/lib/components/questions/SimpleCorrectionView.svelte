<!--
	SimpleCorrectionView
	==================

	Décor écran du résultat attendu (chantier « résultat attendu », lot 2, R13) :
	rend la structure de `buildSimpleCorrection` ligne par ligne.

	- comparaison `3 + 5 ≠ 9` (rouge) / `3 + 5 = 8` encadré vert / forme ambre ;
	- solution `= 8` encadrée, énoncé rempli (solutions en vert), « Ta réponse : »
	  (chaque case colorée selon son statut), QCM, remarques, attendu seul,
	  « Tu n'as rien répondu. » ; case « figure » : la figure (`FigureAnswer`) ;
	  case à construire : le plan verrouillé (`BuildAnswer`) ; tableau de signes à
	  compléter : le tableau, chaque cellule cachée corrigée (`SignTableAnswer`) ;
	  figure de travail : en dernier, traits gris, sans verdict.

	Le statut n'est jamais porté par la couleur seule : chaque ligne colorée a son
	libellé en toutes lettres (« juste », « forme à améliorer », « faux »).

	SÉCURITÉ (audit PR #643) : toute valeur math est rendue en formule
	(`simple-correction-markdown`) ; la réponse de l'élève en texte et les
	remarques sont des nœuds texte, jamais du markdown.

	Couleurs : variables `--expected-*` posées ici, à partir des tokens.
-->
<script lang="ts">
	import { Check, X, TriangleAlert, Info } from '@lucide/svelte';
	import { MarkdownRenderer } from '#lib/components/markdown/index.ts';
	import InlineMarkdown from '#lib/components/markdown/InlineMarkdown.svelte';
	import FigureAnswer from './FigureAnswer.svelte';
	import BuildAnswer from './BuildAnswer.svelte';
	import SignTableAnswer from './SignTableAnswer.svelte';
	import ChoiceCasesScope from './ChoiceCasesScope.svelte';
	import type {
		ExpectedFill,
		SimpleCorrection,
		ExpectedStatus
	} from '#lib/questions/simple-correction.ts';
	import {
		EXPECTED_STATUS_LABEL,
		alignedComparisonMarkdown,
		colorLatex,
		comparisonMarkdown,
		expectedOnlyMarkdown,
		filledMarkdown,
		yourAnswerMarkdown,
		inlineMath,
		remarkSegments,
		solutionMarkdown
	} from '#lib/questions/simple-correction-markdown.ts';

	interface Props {
		result: SimpleCorrection;
		class?: string;
		/**
		 * Statut en toutes lettres sur chaque ligne. `false` quand le statut global est
		 * déjà écrit au-dessus (verso de `FlashCard`) : jamais « Juste » deux fois.
		 */
		showStatus?: boolean;
		/** Lignes centrées (verso de la carte) */
		centered?: boolean;
	}

	let { result, class: className = '', showStatus = true, centered = false }: Props = $props();

	const hasComparison = $derived(result.lines.some((l) => l.kind === 'comparison'));
	// R1 faux / forme : la solution rejoint la comparaison dans UN bloc aligné
	// sur la relation (façon TinyMath) ; elle n'a plus de ligne à elle
	const mergedSolution = $derived.by(() => {
		if (!hasComparison) return undefined;
		const found = result.lines.find((l) => l.kind === 'solution');
		return found?.kind === 'solution' ? found : undefined;
	});

	/** Statut de chaque case remplie par l'élève, en toutes lettres */
	/** Libellé d'une figure de travail : sans réponse (R9), sans tracé, tracée */
	function workFigureLabel(answer: string | null): string {
		if (answer === null) return 'Figure de travail :';
		return answer === '' ? 'Ta figure de travail : aucun tracé.' : 'Ta figure de travail :';
	}

	function fillStatuses(fills: readonly ExpectedFill[]): string {
		return fills.map((f) => `case ${f.index + 1} : ${EXPECTED_STATUS_LABEL[f.status]}`).join(' · ');
	}

	function toneClass(status: ExpectedStatus): string {
		return `tone-${status}`;
	}
</script>

{#snippet statusTag(status: ExpectedStatus)}
	{#if showStatus && EXPECTED_STATUS_LABEL[status]}
		<span class="status-tag {toneClass(status)}" data-status-label>
			{#if status === 'correct' || status === 'solution'}
				<Check class="h-3.5 w-3.5" aria-hidden="true" />
			{:else if status === 'unoptimal'}
				<TriangleAlert class="h-3.5 w-3.5" aria-hidden="true" />
			{:else if status === 'incorrect'}
				<X class="h-3.5 w-3.5" aria-hidden="true" />
			{/if}
			{EXPECTED_STATUS_LABEL[status]}
		</span>
	{/if}
{/snippet}

<div class="simple-correction space-y-3 {className}" class:centered data-testid="simple-correction">
	{#each result.lines as line, i (i)}
		{#if line.kind === 'comparison'}
			<div class="line-row" data-kind="comparison" data-status={line.answer.status}>
				{#if mergedSolution}
					<!-- Bloc aligné : défile seul s'il est trop long (téléphone, tuile) -->
					<span class="aligned-block" data-aligned>
						<InlineMarkdown
							content={alignedComparisonMarkdown(
								line.lhs,
								line.relation,
								line.answer,
								mergedSolution.latex
							)}
						/>
					</span>
				{:else}
					<InlineMarkdown content={comparisonMarkdown(line.lhs, line.relation, line.answer)} />
				{/if}
				<!-- Statut en toutes lettres, hors formule (accessibilité) -->
				{@render statusTag(line.relation === '≠' ? 'incorrect' : line.answer.status)}
			</div>
			{#if mergedSolution?.possible}
				<p class="line-label">La réponse attendue n'est qu'une réponse possible.</p>
			{/if}
		{:else if line.kind === 'solution' && mergedSolution}
			<!-- Déjà rendue dans le bloc aligné de la comparaison -->
		{:else if line.kind === 'solution'}
			<div class="line-row" data-kind="solution" data-status="solution">
				{#if line.possible}<span class="line-label">Une réponse possible :</span>{/if}
				<InlineMarkdown content={solutionMarkdown(line.lhs, line.latex, !hasComparison)} />
			</div>
		{:else if line.kind === 'filled-statement'}
			<div data-kind="filled-statement" data-status="solution">
				{#if line.possible}<p class="line-label">Une réponse possible :</p>{/if}
				<!-- Cases « choix » : leurs choix corrigés À LEUR PLACE dans l'énoncé (ChoiceBlock) -->
				<ChoiceCasesScope choiceCases={line.choiceCases ?? []}>
					<MarkdownRenderer content={filledMarkdown(line.markdown, line.fills)} />
				</ChoiceCasesScope>
			</div>
		{:else if line.kind === 'your-answer'}
			<div class="your-answer" data-kind="your-answer">
				<!-- Les valeurs de l'élève seules, sans l'énoncé (décision du 2026-12-15) -->
				<p>
					<span class="line-label">Ta réponse :</span>
					<InlineMarkdown content={yourAnswerMarkdown(line.fills)} />
				</p>
				{#if showStatus || line.fills.length > 1}
					<p class="text-xs text-muted-foreground" data-fill-statuses>{fillStatuses(line.fills)}</p>
				{/if}
			</div>
		{:else if line.kind === 'remark'}
			<p class="remark" data-kind="remark">
				<Info class="mt-0.5 h-4 w-4 shrink-0" aria-hidden="true" />
				<span>
					<span class="sr-only">Remarque : </span>
					{#each remarkSegments(line.text) as segment, j (j)}
						{#if segment.math}<InlineMarkdown content={segment.value} />{:else}{segment.value}{/if}
					{/each}
				</span>
			</p>
		{:else if line.kind === 'expected-only'}
			<div class="space-y-1" data-kind="expected-only" data-status="solution">
				<div class="line-row">
					<span class="line-label">
						{line.possible ? 'Une réponse possible :' : 'Réponse attendue :'}
					</span>
					<InlineMarkdown content={expectedOnlyMarkdown(line.value, line.context)} />
				</div>
				{#if line.studentAnswer !== undefined && line.studentStatus}
					<div class="line-row">
						<span class="line-label">Ta réponse :</span>
						{#if line.studentContext === 'math' && line.studentAnswer !== ''}
							<!-- LaTeX neutralisé (V280) : en formule, jamais écrit brut -->
							<InlineMarkdown
								content={inlineMath(colorLatex(line.studentAnswer, line.studentStatus))}
							/>
						{:else}
							<span class={toneClass(line.studentStatus)}>
								{line.studentAnswer === '' ? '……' : line.studentAnswer}
							</span>
						{/if}
						{@render statusTag(line.studentStatus)}
					</div>
				{/if}
			</div>
		{:else if line.kind === 'empty'}
			<p class="text-muted-foreground italic" data-kind="empty">{line.text}</p>
		{:else if line.kind === 'figure'}
			<!-- Case « figure » : la figure dit tout (tracés de l'élève, bonne droite en pointillés) -->
			<div class="space-y-1" data-kind="figure" data-status={line.status}>
				<FigureAnswer source={line.source} answer={line.answer} status={line.status} />
				<p class="flex justify-center">{@render statusTag(line.status)}</p>
			</div>
		{:else if line.kind === 'build'}
			<!-- Case à construire : le plan dit tout (construction de l'élève, construction juste) -->
			<div class="space-y-1" data-kind="build" data-status={line.status}>
				<BuildAnswer
					kind={line.buildKind}
					source={line.source}
					answer={line.answer}
					status={line.status}
					answers={line.answers}
					expected={line.expected}
				/>
				{#if line.answer !== null}
					<p class="flex justify-center">{@render statusTag(line.status)}</p>
				{/if}
			</div>
		{:else if line.kind === 'sign-table'}
			<!-- Tableau de signes à compléter : chaque cellule cachée dit sa réponse et son statut -->
			<div class="space-y-1" data-kind="sign-table" data-status={line.status}>
				<SignTableAnswer source={line.source} first={line.index} cells={line.cells} />
				{#if line.status !== 'solution'}
					<p class="flex justify-center">{@render statusTag(line.status)}</p>
				{/if}
			</div>
		{:else if line.kind === 'work-figure'}
			<!-- Figure de travail : jamais notée, après les réponses ; traits gris, aucun verdict -->
			<div class="space-y-1" data-kind="work-figure">
				<p class="line-label">{workFigureLabel(line.answer)}</p>
				<FigureAnswer source={line.source} answer={line.answer} work />
			</div>
		{/if}
	{/each}
</div>

<style>
	/* Couleurs du résultat attendu : palette de TinyMath (`--color-answer-*`, app.css) */
	.simple-correction {
		--expected-correct: var(--color-answer-correct);
		--expected-incorrect: var(--color-answer-incorrect);
		--expected-unoptimal: var(--color-answer-unoptimal);
		--expected-empty: var(--color-muted-foreground);
	}

	.line-row {
		display: flex;
		flex-wrap: wrap;
		align-items: baseline;
		gap: 0.25rem 0.5rem;
	}

	.centered {
		text-align: center;
	}
	.centered .line-row {
		justify-content: center;
	}
	/* Centrée, la réponse n'a pas de filet à gauche (il flotterait loin du texte) */
	.centered .your-answer {
		border-left: none;
		padding-left: 0;
	}
	.aligned-block {
		min-width: 0;
		max-width: 100%;
		overflow-x: auto;
	}

	.line-label {
		font-size: 0.875rem;
		font-weight: 600;
		color: var(--color-muted-foreground);
	}

	.status-tag {
		display: inline-flex;
		align-items: center;
		gap: 0.2rem;
		font-size: 0.75rem;
		font-weight: 600;
		white-space: nowrap;
	}

	.tone-correct,
	.tone-solution {
		color: var(--expected-correct);
	}

	.tone-incorrect {
		color: var(--expected-incorrect);
	}

	.tone-unoptimal {
		color: var(--expected-unoptimal);
	}

	.tone-empty {
		color: var(--expected-empty);
	}

	.your-answer {
		border-left: 3px solid var(--color-border);
		padding-left: 0.75rem;
	}

	.remark {
		display: flex;
		gap: 0.5rem;
		font-size: 0.875rem;
		color: var(--color-foreground);
		border-left: 3px solid var(--expected-unoptimal);
		padding-left: 0.5rem;
	}
</style>
