<svelte:options namespace="svg" />

<script lang="ts">
	import { splitPrimes } from '#lib/geometry-core/rendering/label-primes.ts';

	interface Props {
		label: string;
	}

	let { label }: Props = $props();

	let parts = $derived(splitPrimes(label));
</script>

<!-- Contenu d'un <text> de figure : le nom, puis ses primes en vrais signes
     « ′ », plus petits et remontés (comme \prime dans une formule) -->
{parts.base}{#if parts.primes}<tspan font-size="0.8em" baseline-shift="35%">{parts.primes}</tspan
	>{/if}
