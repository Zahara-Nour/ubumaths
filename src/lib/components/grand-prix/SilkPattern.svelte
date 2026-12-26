<!--
@component
Motif d'une casaque du Grand Prix (à poser dans un `<defs>` SVG) : uni, cerceaux,
bandes, pois, damier, biais. L'appelant donne l'identifiant, unique dans la page.
-->
<script lang="ts">
	import type { Silk } from '#lib/grand-prix/display.ts';

	let { id, silk }: { id: string; silk: Silk } = $props();
</script>

<pattern
	{id}
	width="8"
	height="8"
	patternUnits="userSpaceOnUse"
	patternTransform={silk.pattern === 'sash' ? 'rotate(45)' : undefined}
>
	<rect width="8" height="8" fill={silk.color} />
	{#if silk.pattern === 'hoops'}
		<rect y="5" width="8" height="3" fill={silk.accent} />
	{:else if silk.pattern === 'stripes'}
		<rect x="5" width="3" height="8" fill={silk.accent} />
	{:else if silk.pattern === 'dots'}
		<circle cx="4" cy="4" r="1.8" fill={silk.accent} />
	{:else if silk.pattern === 'checks'}
		<rect width="4" height="4" fill={silk.accent} />
		<rect x="4" y="4" width="4" height="4" fill={silk.accent} />
	{:else if silk.pattern === 'sash'}
		<rect width="3" height="8" fill={silk.accent} />
	{/if}
</pattern>
