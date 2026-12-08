<!--
	ScatterDragView — le nuage aux points qu'on déplace, sous `.ajustement`
	=======================================================================

	Chantier lois-post-bac, L3e (phase 0 : `docs/wip/lois-post-bac-phase0-lot3.md`
	§ 6, Q-L3-5 (a), validée le 2026-12-08). On glisse un point au doigt ou à la
	souris, ou au clavier (un bouton invisible par point, pris au Tab : flèches d'un
	cran, Maj + flèche de dix) : la droite, G, r et l'équation suivent sous le
	dessin. La ligne tapée et les listes ne changent pas : « Revenir » remet les
	points, « Écrire » ajoute en bas de l'historique `.ajustement` avec les valeurs
	du dessin.

	@module components/atelier/ScatterDragView
-->
<script lang="ts">
	import type { DragKey } from '#lib/atelier/scatter-drag.ts';
	import { pointSpoken } from '#lib/atelier/scatter-drag.ts';
	import type { ScatterScene } from '#lib/ubumark/utils/stat-chart-scene.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import StatChart from '#lib/components/markdown/nodes/StatChart.svelte';
	import { scatterDragStateFor } from './scatter-drag-state.svelte';

	interface Props {
		scene: ScatterScene;
		/** Ajouter une ligne en bas de l'historique, comme tapée */
		write: (line: string) => void;
	}

	let { scene, write }: Props = $props();

	const KEYS: Readonly<Record<string, DragKey>> = {
		ArrowLeft: 'left',
		ArrowRight: 'right',
		ArrowUp: 'up',
		ArrowDown: 'down'
	};

	// Un autre dessin (une autre ligne) : le parent refait le composant (`{#key}`)
	// svelte-ignore state_referenced_locally
	const dragState = scatterDragStateFor(scene);

	function keydown(event: KeyboardEvent, index: number) {
		const key = KEYS[event.key];
		if (key === undefined) return;
		event.preventDefault();
		dragState.key(index, key, event.shiftKey);
	}
</script>

<StatChart
	scene={dragState.shown.scene}
	points={{
		focused: dragState.focused,
		grab: (index, x, y) => dragState.grab(index, x, y)
	}}
/>
<div class="nuage-glisse">
	<div class="sr-only">
		{#each dragState.values.xs as _, i (i)}
			<button
				type="button"
				aria-label="{pointSpoken(dragState.values, i)}. Flèches pour le déplacer."
				onkeydown={(event) => keydown(event, i)}
				onfocus={() => (dragState.focused = i)}
				onblur={() => (dragState.focused = null)}
			></button>
		{/each}
	</div>
	<div class="nuage-glisse-texte" aria-live="polite">
		{#if dragState.moved}
			{#each dragState.shown.lines as line (line)}
				<p>{line}</p>
			{/each}
		{:else}
			<p>Fais glisser un point : la droite, G et r suivent.</p>
		{/if}
	</div>
	{#if dragState.moved}
		<div class="nuage-glisse-boutons">
			<Button variant="ghost" size="sm" onclick={() => dragState.reset()}>Revenir</Button>
			<Button
				variant="outline"
				size="sm"
				title={dragState.line}
				onclick={() => write(dragState.line)}>Écrire</Button
			>
		</div>
	{/if}
</div>

<style>
	.nuage-glisse {
		display: flex;
		flex-direction: column;
		align-items: center;
		gap: 0.25rem;
		margin-top: 0.25rem;
	}

	/* Un <p> dans <main> : `main p { font-size … !important }` — la taille vient de là */
	.nuage-glisse-texte p {
		margin: 0;
		text-align: center;
	}

	.nuage-glisse-boutons {
		display: flex;
		gap: 0.75rem;
	}
</style>
