<!--
@component
Le Polonais masqué : une carte telle que l'élève la lit. Un entier en clair ; une fraction avec sa
barre horizontale (D28), lue « 3/4 » par le lecteur d'écran.
-->
<script lang="ts">
	import { cardLabel, fractionOf, type PackId } from '#lib/games/polonais-masque/index.ts';

	interface Props {
		pack: PackId;
		card: number;
	}

	let { pack, card }: Props = $props();

	const fraction = $derived(pack === 'fractions' ? fractionOf(card) : null);
</script>

{#if fraction === null}
	{cardLabel(pack, card)}
{:else}
	<span class="sr-only">{fraction.num}/{fraction.den}</span>
	<span class="inline-flex flex-col items-center align-middle leading-none" aria-hidden="true">
		<span>{fraction.num}</span>
		<span class="my-0.5 h-0.5 w-full min-w-[1.2em] bg-current"></span>
		<span>{fraction.den}</span>
	</span>
{/if}
