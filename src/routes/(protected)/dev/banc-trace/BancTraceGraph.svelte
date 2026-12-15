<!--
	Un cas du banc des courbes difficiles, tracé par notre grapheur : un magasin
	à lui (rien de l'atelier n'est lu ni écrit), la fenêtre du cas, la même
	taille que la capture NumWorks agrandie.
-->
<script lang="ts">
	import GraphSVG from '#lib/components/grapheur/GraphSVG.svelte';
	import { GrapheurStore } from '#lib/stores/grapheur.svelte.ts';
	import { provideGrapheurStore } from '#lib/stores/grapheur-context.ts';
	import type { BenchCase } from '#lib/grapheur/banc-trace.ts';

	let { bench }: { bench: BenchCase } = $props();

	// Le cas ne change pas pendant la vie du composant : `{#each}` le garde par son id.
	const store = provideGrapheurStore(new GrapheurStore());
	// svelte-ignore state_referenced_locally
	store.addFunction(bench.latex);
	// svelte-ignore state_referenced_locally
	store.setViewport({ ...bench.viewport });
</script>

<div class="graph">
	<GraphSVG />
</div>

<style>
	.graph {
		width: 480px;
		height: 273px;
		border: 1px solid var(--color-border);
	}

	/* Le graphe de l'atelier demande 400 px de haut : ici, la taille de la capture. */
	.graph :global(.graph-container) {
		min-height: 0;
	}
</style>
