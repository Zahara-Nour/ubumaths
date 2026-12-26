<!--
@component
Pastille ronde aux couleurs de la casaque d'un couloir (décorative : le nom du
couloir est écrit à côté).
-->
<script lang="ts">
	import { silkOf } from '#lib/grand-prix/display.ts';
	import { cn } from '#lib/utils.ts';
	import SilkPattern from './SilkPattern.svelte';

	let { index, class: className }: { index: number; class?: string } = $props();

	const uid = $props.id();
	const silk = $derived(silkOf(index));
</script>

<svg viewBox="0 0 24 24" aria-hidden="true" class={cn('size-6 shrink-0 rounded-full', className)}>
	<defs><SilkPattern id="silk-{uid}" {silk} /></defs>
	<circle cx="12" cy="12" r="12" fill="url(#silk-{uid})" />
	<circle cx="12" cy="12" r="11" fill="none" stroke="#fff" stroke-width="2" />
</svg>
