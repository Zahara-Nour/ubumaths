<!--
@component
Sablier de la bataille : le sable du haut descend avec le temps qui reste
(`fraction` : 1 au départ, 0 à la fin). Décoratif : le temps est écrit à côté.
-->
<script lang="ts">
	let { fraction }: { fraction: number } = $props();

	const uid = $props.id();
	const left = $derived(Math.max(0, Math.min(1, fraction)));
	const topY = $derived(10 + (1 - left) * 30);
	const bottomHeight = $derived((1 - left) * 30);
</script>

<svg viewBox="0 0 60 92" class="block h-auto w-full" aria-hidden="true">
	<defs>
		<clipPath id="hourglass-top-{uid}"><path d="M8 9 H52 L32 46 L28 46Z" /></clipPath>
		<clipPath id="hourglass-bottom-{uid}"><path d="M28 46 H32 L52 83 H8Z" /></clipPath>
	</defs>
	<rect x="2" y="0" width="56" height="9" rx="3" fill="#8a5a1c" />
	<rect x="2" y="83" width="56" height="9" rx="3" fill="#8a5a1c" />
	<path d="M8 9 H52 L32 46 L52 83 H8 L28 46Z" fill="#f3fafd" stroke="#66aacc" stroke-width="2.5" />
	<rect
		x="0"
		y={topY}
		width="60"
		height={46 - topY}
		fill="#e9b43a"
		clip-path="url(#hourglass-top-{uid})"
	/>
	<rect
		x="0"
		y={83 - bottomHeight}
		width="60"
		height={bottomHeight}
		fill="#e9b43a"
		clip-path="url(#hourglass-bottom-{uid})"
	/>
	{#if left > 0 && left < 1}
		<rect x="29" y="44" width="2" height="38" fill="#e9b43a" />
	{/if}
</svg>
