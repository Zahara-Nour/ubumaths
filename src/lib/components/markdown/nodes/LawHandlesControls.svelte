<!--
	LawHandlesControls — sous le dessin d'une loi, ce qui accompagne ses poignées
	============================================================================

	Chantier lois-post-bac, L1g (phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md`
	§ 6g, validée le 2026-12-06).

	- Une réglette par poignée, invisible mais prise au Tab : flèches d'un pas,
	  Page haut / bas de dix, Début / Fin jusqu'au bord ou à l'autre poignée ;
	  le focus se voit sur la poignée du dessin (halo).
	- La probabilité de l'événement réécrit, comme tapée ; « Revenir » remet
	  l'événement écrit ; « Écrire » (l'Atelier seulement, Q-G-2) ajoute la
	  probabilité en bas de l'historique.

	@module components/markdown/nodes/LawHandlesControls
-->
<script lang="ts">
	import type { HandleKey, HandleMark } from '#lib/ubumark/utils/law-handles.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import type { LawHandleState } from '../law-handle-state.svelte';
	import { readLawWriter } from '../law-writer';

	interface Props {
		handleState: LawHandleState;
	}

	let { handleState }: Props = $props();

	const KEYS: Readonly<Record<string, HandleKey>> = {
		ArrowLeft: 'previous',
		ArrowDown: 'previous',
		ArrowRight: 'next',
		ArrowUp: 'next',
		PageDown: 'previous-page',
		PageUp: 'next-page',
		Home: 'first',
		End: 'last'
	};

	const writer = readLawWriter();

	let stops = $derived(handleState.handles.stops);
	let min = $derived(stops.kind === 'grid' ? stops.min : stops.values[0]);
	let max = $derived(stops.kind === 'grid' ? stops.max : stops.values[stops.values.length - 1]);
	let canWrite = $derived(
		writer !== null && writer.canWrite(handleState.handles.variable, handleState.handles.head)
	);

	function written(x: number): string {
		return String(x).replace('-', '−').replace('.', ',');
	}

	function keydown(event: KeyboardEvent, mark: HandleMark) {
		const key = KEYS[event.key];
		if (key === undefined) return;
		event.preventDefault();
		handleState.key(mark.role, key);
	}

	function input(event: Event, mark: HandleMark) {
		const range = event.currentTarget as HTMLInputElement;
		handleState.grab(mark.role, Number(range.value));
		// Une valeur refusée (au-delà de l'autre poignée) : la réglette reprend celle du dessin
		const placed = handleState.marks.find((m) => m.role === mark.role);
		if (placed !== undefined) range.value = String(placed.x);
	}

	function write() {
		if (writer === null || !canWrite) return;
		writer.write(handleState.event);
	}
</script>

<div class="stat-poignees-ligne">
	{#each handleState.marks as mark (mark.role)}
		<input
			class="sr-only"
			type="range"
			{min}
			{max}
			step="any"
			value={mark.x}
			aria-label="Poignée de l’aire : {mark.name}"
			aria-valuetext="{mark.name} {written(mark.x)}, {handleState.probability ?? ''}"
			onkeydown={(event) => keydown(event, mark)}
			oninput={(event) => input(event, mark)}
			onfocus={() => (handleState.focused = mark.role)}
			onblur={() => (handleState.focused = null)}
		/>
	{/each}
	<p class="stat-poignees-texte" aria-live="polite">
		{#if handleState.moved}{handleState.probability}{:else}Fais glisser les poignées pour changer
			l’événement.{/if}
	</p>
	{#if handleState.moved}
		<Button variant="ghost" size="sm" onclick={() => handleState.reset()}>Revenir</Button>
		{#if canWrite}
			<Button variant="outline" size="sm" onclick={write}>Écrire</Button>
		{/if}
	{/if}
</div>

<style>
	.stat-poignees-ligne {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		justify-content: center;
		gap: 0.25rem 0.75rem;
		margin-top: 0.25rem;
	}

	/* Un <p> dans <main> : `main p { font-size … !important }` — la taille vient de là */
	.stat-poignees-texte {
		margin: 0;
		text-align: center;
	}
</style>
