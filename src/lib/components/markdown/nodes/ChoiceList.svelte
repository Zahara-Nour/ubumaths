<!--
	ChoiceList — liste des choix A, B, C (QCM corrigé, case « choix », bloc seul)
	=============================================================================

	- `corrected` : la réponse de l'élève face à la bonne (David, 2026-12-27, façon
	  TinyMath). Montrés : les bons choix et ceux cochés à tort, avec la lettre de leur
	  position ; un mauvais choix non coché ne l'est pas. Cadre vert = bonne réponse ;
	  pastille ✓ / ✕ dans le coin = coché par l'élève. Le statut n'est écrit que pour les
	  lecteurs d'écran : à côté d'une formule longue, il la recouvrait au téléphone (V431).
	- `onlyCorrect` : résultat attendu (R4, 3b) — les bons choix seuls, chacun avec
	  la lettre de sa position affichée (« B. 12 »), encadrés comme une solution.
	- sinon : liste A, B, C non cliquable (bloc ```choix hors question : cours,
	  aperçu).

	Choix en bloc (```horloge, ```collection, ```monnaie) : dessinés à la taille
	d'un choix de QCM (monnaie : même échelle pour tous).

	@module components/markdown/nodes/ChoiceList
-->
<script lang="ts">
	import { Check, X } from '@lucide/svelte';
	import MarkdownRenderer from '../MarkdownRenderer.svelte';
	import InlineMarkdown from '../InlineMarkdown.svelte';
	import { provideFigureInChoice } from '../figure-in-choice.ts';
	import { parseMarkdown } from '#lib/ubumark/index.ts';
	import { monnaieChoiceSize } from '#lib/ubumark/utils/monnaie-choix.ts';
	import { choiceLetter } from '#lib/questions/choices.ts';
	import type { ExpectedStatus } from '#lib/questions/simple-correction.ts';

	interface Item {
		/** Markdown du choix */
		content: string;
		/** Corrigé seulement */
		status?: ExpectedStatus;
		/** Bon choix (résultat attendu) */
		isCorrect?: boolean;
		/** Lettre affichée, si la liste n'a pas toutes ses positions (bons choix seuls) */
		letter?: string;
	}

	interface Props {
		items: readonly Item[];
		/** Correction (statuts) : bons choix et choix cochés à tort ; sinon liste non cliquable */
		corrected?: boolean;
		/** Résultat attendu : les bons choix seuls, lettre de leur position affichée */
		onlyCorrect?: boolean;
	}

	let { items, corrected = false, onlyCorrect = false }: Props = $props();

	/** Bons choix et leur lettre : celle donnée, sinon celle de leur position dans `items` */
	const correctItems = $derived(
		items.flatMap((item, position) =>
			item.isCorrect === false ? [] : [{ item, letter: item.letter ?? choiceLetter(position) }]
		)
	);

	/** Choix montrés au corrigé, avec leur lettre : ni les neutres, ni les mauvais non cochés */
	const correctedItems = $derived(
		items.flatMap((item, position) =>
			item.status && choiceLabel(item.status)
				? [{ item, status: item.status, letter: choiceLetter(position) }]
				: []
		)
	);

	// Une figure dans un choix n'y pose pas de bouton à elle (« Agrandir » du bloc solide)
	provideFigureInChoice();

	const monnaieSize = $derived(monnaieChoiceSize(items.map((c) => c.content)));

	/** Choix qui est un bloc : InlineMarkdown n'en garderait que le texte brut */
	function isBlockChoice(content: string): boolean {
		return content.trimStart().startsWith('```');
	}

	/**
	 * Choix qui tient sur une ligne de texte (un seul paragraphe). Sinon (formule seule
	 * `$$<$$`, plusieurs paragraphes…), InlineMarkdown ne trouverait pas de paragraphe et
	 * afficherait le code : rendu complet, comme à la saisie (`MultipleChoiceInput`).
	 */
	function isInlineChoice(content: string): boolean {
		const nodes = parseMarkdown(content).children;
		return nodes.length === 1 && nodes[0].type === 'paragraph';
	}

	/** Statut d'un choix corrigé, en toutes lettres ; vide : choix qui n'est pas montré */
	function choiceLabel(status: ExpectedStatus): string {
		if (status === 'correct') return 'coché, juste';
		if (status === 'incorrect') return 'coché à tort';
		if (status === 'unoptimal') return 'bonne réponse oubliée';
		if (status === 'solution') return 'bonne réponse';
		return '';
	}
</script>

{#snippet content(item: Item)}
	{#if isBlockChoice(item.content)}
		<div
			class="@container min-w-0 flex-1 [--collection-taille:3cm] [--espace-taille:3cm] [--horloge-taille:3cm]"
			style:--monnaie-taille={monnaieSize}
		>
			<MarkdownRenderer content={item.content} />
		</div>
	{:else if isInlineChoice(item.content)}
		<span class="min-w-0 flex-1"><InlineMarkdown content={item.content} /></span>
	{:else}
		<div class="choice-formula min-w-0 flex-1"><MarkdownRenderer content={item.content} /></div>
	{/if}
{/snippet}

{#if onlyCorrect}
	<ul class="choice-list space-y-2" data-kind="correct-choices">
		{#each correctItems as { item, letter } (letter)}
			<li class="choice tone-solution">
				<span class="font-semibold" data-letter>{letter}</span>
				{@render content(item)}
			</li>
		{/each}
	</ul>
{:else if corrected}
	<ul class="choice-list with-badges" data-kind="choices">
		{#each correctedItems as { item, status, letter } (letter)}
			<li class={['choice', status !== 'incorrect' && 'tone-solution']} data-status={status}>
				<span class="font-semibold" data-letter>{letter}</span>
				{@render content(item)}
				<span class="sr-only" data-choice-label>{choiceLabel(status)}</span>
				{#if status === 'correct' || status === 'incorrect'}
					<!-- Ce que l'élève a coché ; dit en toutes lettres juste au-dessus -->
					<span class="choice-badge badge-{status}" data-choice-badge={status} aria-hidden="true">
						{#if status === 'correct'}
							<Check class="h-3.5 w-3.5" strokeWidth={3} />
						{:else}
							<X class="h-3.5 w-3.5" strokeWidth={3} />
						{/if}
					</span>
				{/if}
			</li>
		{/each}
	</ul>
{:else}
	<ol class="choice-list space-y-2" data-kind="choice-static">
		{#each items as item, position (position)}
			<li class="choice">
				<span class="font-semibold" data-letter>{choiceLetter(position)}</span>
				{@render content(item)}
			</li>
		{/each}
	</ol>
{/if}

<style>
	/* Couleurs du résultat attendu (mêmes valeurs que `SimpleCorrectionView`) */
	.choice-list {
		--choice-correct: var(--expected-correct, var(--color-answer-correct));
		--choice-incorrect: var(--expected-incorrect, var(--color-answer-incorrect));
		list-style: none;
		padding: 0;
		margin: 0.5rem 0;
	}

	/* Place des pastilles, qui dépassent du coin : le verso de la carte coupe ce qui sort
	   de la liste (`overflow-x: auto`) */
	.with-badges {
		display: grid;
		grid-template-columns: minmax(0, 1fr);
		gap: 0.875rem;
		padding: 0.75rem 0.5rem 0;
	}

	.choice {
		position: relative;
		display: flex;
		align-items: center;
		gap: 0.5rem;
		border: 2px solid var(--color-border);
		border-radius: 0.5rem;
		padding: 0.375rem 0.75rem;
		color: var(--color-foreground);
	}

	.choice.tone-solution {
		border-color: var(--choice-correct);
	}

	/* Même pastille que le statut de la carte (`FlashCard`), en plus petit */
	.choice-badge {
		position: absolute;
		top: -0.75rem;
		right: -0.5rem;
		display: inline-flex;
		align-items: center;
		justify-content: center;
		width: 1.5rem;
		height: 1.5rem;
		border-radius: 9999px;
		color: light-dark(#ffffff, #1a1a1a);
		box-shadow: 0 1px 3px rgb(0 0 0 / 0.2);
	}

	.badge-correct {
		background: var(--choice-correct);
	}

	.badge-incorrect {
		background: var(--choice-incorrect);
	}

	/* Formule seule ($$<$$) : contre la lettre, comme un choix de texte, pas centrée au
	   milieu de la ligne (l'écran de réponse, lui, la garde centrée) */
	.choice-formula :global(.math-block-container) {
		justify-content: flex-start;
		margin: 0;
	}
</style>
