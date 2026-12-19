<!--
	Le diagramme en mosaïque d'un tableau croisé (chantier lois-post-bac, PR L2f ;
	phase 0 du lot 2 § 5) : sous `.croiser L M` (bouton « Mosaïque ») et sous un
	test du khi-deux d'indépendance. Le dessin est un diagramme en barres
	empilées (`StatChart`) ; dessous, comment le lire, et les modalités absentes.
-->
<script lang="ts">
	import StatChart from '#lib/components/markdown/nodes/StatChart.svelte';
	import type { MosaicScene } from '#lib/ubumark/utils/mosaic-scene.ts';

	// Types
	interface Props {
		mosaic: MosaicScene;
	}

	// Variables
	let { mosaic }: Props = $props();
</script>

<div class="mosaique">
	<StatChart scene={mosaic.chart} />
	<p class="note">{mosaic.reading}</p>
	{#if mosaic.absent !== null}
		<p class="note">{mosaic.absent}</p>
	{/if}
</div>

<style>
	.mosaique {
		margin-top: 0.75rem;
	}

	.note {
		margin: 0 0 0.5rem;
		font-size: 0.8125rem;
		color: var(--color-muted-foreground);
		text-align: center;
	}
</style>
