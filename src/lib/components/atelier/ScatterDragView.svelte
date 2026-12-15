<!--
	ScatterDragView — le nuage aux points qu'on déplace, sous `.ajustement`
	=======================================================================

	Chantier lois-post-bac, L3e (phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot3.md`
	§ 6, Q-L3-5 (a), validée le 2026-12-08), puis L3f (§ 6, Q-L3-6 (a)). On glisse
	un point au doigt ou à la souris, ou au clavier : la droite, G, r et l'équation
	suivent sous le dessin. La ligne tapée et les listes ne changent pas : « Revenir »
	remet les points, « Écrire » ajoute en bas de l'historique `.ajustement` avec les
	valeurs du dessin.

	L3f : « Carrés des écarts » dessine le carré de chaque écart vertical et écrit
	leur somme ; « Droite à la main » ajoute une droite à deux poignées, sa somme à
	côté de celle des moindres carrés.

	Clavier (décidé le 2026-12-08) : UN seul arrêt de Tab pour tout le nuage ;
	flèches pour déplacer (Maj : dix crans), Tab / Maj + Tab d'un point à l'autre
	(puis les poignées), Échap rend la main (le Tab suivant sort, un second Échap
	remonte) ; la droite, G et r relus une demi-seconde après le dernier cran.

	@module components/atelier/ScatterDragView
-->
<script lang="ts">
	import type { DragKey } from '#lib/atelier/scatter-drag.ts';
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

	/** Ce que lit le lecteur d'écran sur l'arrêt du clavier */
	let label = $derived.by(() => {
		const onHand = dragState.target.kind === 'hand';
		const how = dragState.captured
			? `${onHand ? 'Flèches haut et bas pour la déplacer' : 'Flèches pour le déplacer'}, Tab pour passer au suivant, Échap pour sortir.`
			: 'Flèches pour reprendre la main, Tab pour sortir.';
		return `${dragState.targetText}. ${how}`;
	});

	/** Les textes sous le dessin : dès qu'un point a bougé ou qu'un bouton est pressé */
	let showLines = $derived(dragState.moved || dragState.squares || dragState.hand !== null);

	function keydown(event: KeyboardEvent) {
		const key = KEYS[event.key];
		if (key !== undefined) {
			event.preventDefault();
			dragState.key(key, event.shiftKey);
			return;
		}
		if (!dragState.captured) return;
		if (event.key === 'Tab') {
			event.preventDefault();
			dragState.tab(event.shiftKey ? -1 : 1);
		} else if (event.key === 'Escape') {
			// La main rendue : la console ne se ferme pas sur CET Échap, sur le suivant oui
			event.preventDefault();
			event.stopPropagation();
			dragState.captured = false;
		}
	}

	function focus() {
		dragState.focused = true;
		dragState.captured = true;
	}

	function blur() {
		dragState.focused = false;
		dragState.captured = false;
	}
</script>

<StatChart
	scene={dragState.shown.scene}
	points={{
		focused: dragState.focused ? dragState.target : null,
		grab: (target, x, y) => dragState.grab(target, x, y)
	}}
/>
<div class="nuage-glisse">
	<div class="nuage-glisse-points sr-only">
		<button
			type="button"
			data-nuage-points
			aria-label={label}
			onkeydown={keydown}
			onfocus={focus}
			onblur={blur}
		></button>
	</div>
	<p class="sr-only" aria-live="polite" data-nuage-annonce>{dragState.spoken}</p>
	<div class="nuage-glisse-texte">
		{#if showLines}
			{#each dragState.shown.lines as line (line)}
				<p>{line}</p>
			{/each}
		{:else}
			<p>Fais glisser un point : la droite, G et r suivent.</p>
		{/if}
	</div>
	<div class="nuage-glisse-boutons">
		<Button
			variant={dragState.squares ? 'secondary' : 'ghost'}
			size="sm"
			aria-pressed={dragState.squares}
			onclick={() => dragState.toggleSquares()}>Carrés des écarts</Button
		>
		<Button
			variant={dragState.hand !== null ? 'secondary' : 'ghost'}
			size="sm"
			aria-pressed={dragState.hand !== null}
			onclick={() => dragState.toggleHand()}>Droite à la main</Button
		>
		{#if dragState.moved}
			<Button variant="ghost" size="sm" onclick={() => dragState.reset()}>Revenir</Button>
			<Button
				variant="outline"
				size="sm"
				title={dragState.line}
				onclick={() => write(dragState.line)}>Écrire</Button
			>
		{/if}
	</div>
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
		flex-wrap: wrap;
		justify-content: center;
		gap: 0.5rem 0.75rem;
	}
</style>
