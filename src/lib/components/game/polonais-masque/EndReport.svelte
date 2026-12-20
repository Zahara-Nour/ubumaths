<!--
@component
Cache-cache : le bilan de fin de partie de l'élève (D4) — les cartes passées à la trappe
alors qu'elles restaient possibles, et pourquoi ; ses réponses fausses à l'ordinateur.
-->
<script lang="ts">
	import {
		DEFAULT_PACK,
		PACK_WORDS,
		questionFact,
		questionText,
		type Exchange,
		type PackId,
		type WrongTrap
	} from '#lib/games/polonais-masque/index.ts';
	import CardFace from './CardFace.svelte';

	interface Props {
		pack?: PackId;
		/** La grille de la partie : elle donne sa lettre à une figure (D34). */
		grid?: readonly number[];
		wrongTraps: readonly WrongTrap[];
		/** Les réponses fausses de l'élève aux questions de l'ordinateur. */
		wrongAnswers: readonly Exchange[];
		/** La carte cachée de l'élève, sur laquelle portaient ses réponses. */
		mySecret: number;
	}

	let { pack = DEFAULT_PACK, grid = [], wrongTraps, wrongAnswers, mySecret }: Props = $props();

	const words = $derived(PACK_WORDS[pack]);
	/** « passé », « passée », « passés » : accordé au nom des cartes du pack */
	const passed = $derived(`passé${words.feminine ? 'e' : ''}`);

	function yesNo(value: boolean): string {
		return value ? 'oui' : 'non';
	}
</script>

<section class="space-y-3" aria-labelledby="bilan-titre">
	<h3 id="bilan-titre" class="text-lg font-semibold">Ton bilan</h3>

	{#if wrongTraps.length === 0}
		<p>
			Tu n'as passé à la trappe que des {words.nouns} déjà
			{words.feminine ? 'éliminées' : 'éliminés'} : sans faute !
		</p>
	{:else}
		<p>
			{wrongTraps.length === 1
				? `${words.feminine ? 'Une' : 'Un'} ${words.noun} est ${passed}`
				: `${wrongTraps.length} ${words.nouns} sont ${passed}s`}
			à la trappe alors {wrongTraps.length === 1
				? words.feminine
					? "qu'elle pouvait"
					: "qu'il pouvait"
				: words.feminine
					? "qu'elles pouvaient"
					: "qu'ils pouvaient"} encore être sa carte cachée :
		</p>
		<ul class="space-y-2">
			{#each wrongTraps as wrongTrap (wrongTrap.card)}
				<li class="rounded-md border border-destructive/40 p-3">
					<p class="font-medium">
						<CardFace {pack} card={wrongTrap.card} {grid} small />
					</p>
					{#if wrongTrap.exchanges.length === 0}
						<p class="text-sm text-muted-foreground">
							{words.feminine ? 'Passée' : 'Passé'} à la trappe avant toute question : rien ne l'éliminait
							encore.
						</p>
					{:else}
						<ul class="list-inside list-disc text-sm text-muted-foreground">
							{#each wrongTrap.exchanges as exchange, i (i)}
								<li>
									{questionText(exchange.question)} Réponse : {yesNo(exchange.truth)}, et
									{questionFact(wrongTrap.card, exchange.question)}.
								</li>
							{/each}
						</ul>
					{/if}
				</li>
			{/each}
		</ul>
	{/if}

	{#if wrongAnswers.length > 0}
		<p>
			{wrongAnswers.length === 1
				? 'Une de tes réponses était fausse :'
				: `${wrongAnswers.length} de tes réponses étaient fausses :`}
		</p>
		<ul class="list-inside list-disc text-sm text-muted-foreground">
			{#each wrongAnswers as exchange, i (i)}
				<li>
					{questionText(exchange.question)} Tu as dit {yesNo(exchange.given)}, or
					{questionFact(mySecret, exchange.question)}.
				</li>
			{/each}
		</ul>
	{/if}
</section>
