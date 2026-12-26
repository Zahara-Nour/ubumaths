<!--
@component
Bouclier d'un Galopin : un par élève inscrit, au tableau (jamais un nom) et en
en-tête du téléphone. Couleur héritée (`currentColor`). Décoratif.
-->
<script lang="ts">
	import { cn } from '#lib/utils.ts';

	let { class: className }: { class?: string } = $props();
</script>

<svg viewBox="0 0 40 46" class={cn('block', className)} aria-hidden="true">
	<path d="M20 2 37 8v14c0 11-8 18-17 22C11 40 3 33 3 22V8Z" fill="currentColor" />
	<path d="M20 2 37 8v14c0 11-8 18-17 22Z" fill="#000" opacity=".14" />
	<path d="m20 12 3 7h7l-6 4 2 7-6-4-6 4 2-7-6-4h7Z" fill="#fff" />
</svg>
