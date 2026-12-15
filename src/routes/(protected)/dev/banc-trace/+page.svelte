<!--
	Banc des courbes difficiles (chantier calculatrice, K5, décision 26)
	===================================================================

	Chaque cas de `banc-trace.ts` : notre tracé (en direct, il suit le code) à
	côté de la capture du simulateur NumWorks sur la même fenêtre
	(`scripts/banc-trace-numworks.ts`). Un défaut vu ici devient un écart du
	registre, pas un correctif sans cas réel.
-->
<script lang="ts">
	import { BENCH_CASES } from '#lib/grapheur/banc-trace.ts';
	import BancTraceGraph from './BancTraceGraph.svelte';
	import BackLink from '#lib/components/navigation/BackLink.svelte';

	function windowText(c: (typeof BENCH_CASES)[number]): string {
		const { xMin, xMax, yMin, yMax } = c.viewport;
		return `x de ${xMin} à ${xMax}, y de ${yMin} à ${yMax}`;
	}
</script>

<svelte:head>
	<title>Banc des courbes difficiles</title>
</svelte:head>

<main class="mx-auto max-w-5xl space-y-8 p-6">
	<BackLink href="/dev" label="Retour aux pages de dev" />
	<header class="space-y-2">
		<h1 class="text-2xl font-semibold">Banc des courbes difficiles</h1>
		<p class="text-sm text-muted-foreground">
			À gauche notre grapheur (celui de l’atelier et de la calculatrice), à droite le simulateur
			NumWorks, sur la même fenêtre. NumWorks ajoute quelques pixels de marge autour de la fenêtre
			demandée, et son curseur (point rouge, bandeau du bas) est celui de l’application.
		</p>
	</header>

	{#each BENCH_CASES as bench (bench.id)}
		<section class="space-y-2">
			<h2 class="text-lg font-semibold">{bench.label}</h2>
			<p class="text-sm">{bench.why}</p>
			<p class="text-xs text-muted-foreground">{windowText(bench)}</p>
			<div class="flex flex-wrap gap-4">
				<figure class="space-y-1">
					<BancTraceGraph {bench} />
					<figcaption class="text-xs text-muted-foreground">Chiphre</figcaption>
				</figure>
				<figure class="space-y-1">
					<img
						src="/dev/banc-trace/{bench.id}.png"
						alt="{bench.label} tracé par le simulateur NumWorks"
						width="480"
						height="273"
						class="numworks"
					/>
					<figcaption class="text-xs text-muted-foreground">NumWorks (simulateur)</figcaption>
				</figure>
			</div>
		</section>
	{/each}
</main>

<style>
	.numworks {
		image-rendering: pixelated;
		border: 1px solid var(--color-border);
	}
</style>
