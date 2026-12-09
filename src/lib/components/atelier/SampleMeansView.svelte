<!--
	SampleMeansView — l'histogramme des moyennes de `.échantillons`, à n réglable
	============================================================================

	Chantier lois-post-bac, L3g (phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot3.md`
	§ 7, Q-L3-7 (a), validée le 2026-12-08). Théorème central limite :

	- « Courbe N(μ ; σ²/n) » superpose la densité normale, l'histogramme ramené à
	  une aire de 1 ;
	- le curseur n (de 1 à 100) retire les échantillons à la même graine et refait
	  l'histogramme : une exponentielle à n = 1 prend la forme d'une cloche.

	La ligne tapée ne change pas : « Revenir » remet le n tapé, « Écrire » ajoute
	en bas de l'historique la même commande au n du curseur.

	@module components/atelier/SampleMeansView
-->
<script lang="ts">
	import type { HistogramScene, SampleMeansData } from '#lib/ubumark/utils/stat-chart-scene.ts';
	import { sampleMeansLine, sampleMeansScene, sampleSizeRange } from '#lib/atelier/sample-means.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Slider } from '#lib/components/ui/slider/index.ts';
	import StatChart from '#lib/components/markdown/nodes/StatChart.svelte';

	interface Props {
		/** Le dessin de la ligne, au n tapé */
		scene: HistogramScene;
		/** De quoi retirer ses échantillons (`scene.samples`) */
		samples: SampleMeansData;
		/** Ajouter une ligne en bas de l'historique, comme tapée */
		write: (line: string) => void;
	}

	let { scene, samples, write }: Props = $props();

	const data = $derived(samples);
	const range = $derived(sampleSizeRange(data));

	/** Le n du curseur ; `null` : celui de la ligne */
	let chosen = $state<number | null>(null);
	let curve = $state(false);

	const n = $derived(chosen ?? data.sampleSize);
	const moved = $derived(n !== data.sampleSize);

	/** Au n tapé sans la courbe : le dessin de la ligne, tel quel */
	const shown = $derived(
		!moved && !curve
			? ({ ok: true, scene, caption: '' } as const)
			: sampleMeansScene(data, n, curve)
	);

	let sliderZone = $state<HTMLElement>();

	// ⚠️ Le curseur partagé (`ui/slider`) ne transmet rien à son pouce : son nom et
	// sa valeur lue se posent sur l'élément `role="slider"` (comme `ListHistogram`)
	$effect(() => {
		const thumb = sliderZone?.querySelector('[role="slider"]');
		if (!thumb) return;
		thumb.setAttribute('aria-label', 'Taille n des échantillons');
		thumb.setAttribute('aria-valuetext', `n = ${n}`);
	});
</script>

{#if shown.ok}
	<StatChart scene={shown.scene} />
{:else}
	<p class="moyennes-probleme">{shown.message}</p>
{/if}
<div class="moyennes" data-moyennes-echantillons>
	<div class="moyennes-reglage">
		<span class="moyennes-nom">n</span>
		<div class="moyennes-curseur" bind:this={sliderZone}>
			<Slider
				type="single"
				bind:value={() => n, (next: number) => (chosen = next)}
				min={range.min}
				max={range.max}
				step={1}
			/>
		</div>
		<output class="moyennes-valeur" aria-hidden="true">{n}</output>
	</div>
	<!-- Pas `aria-live` : la phrase changerait à chaque cran ; le pouce dit n (revue) -->
	<p class="moyennes-texte">{shown.ok ? shown.caption : ''}</p>
	<div class="moyennes-boutons">
		{#if data.curve}
			<Button
				variant={curve ? 'secondary' : 'ghost'}
				size="sm"
				aria-pressed={curve}
				onclick={() => (curve = !curve)}>Courbe N(μ ; σ²/n)</Button
			>
		{/if}
		{#if moved}
			<Button variant="ghost" size="sm" onclick={() => (chosen = null)}>Revenir</Button>
			<Button
				variant="outline"
				size="sm"
				title={sampleMeansLine(data, n)}
				onclick={() => write(sampleMeansLine(data, n))}>Écrire</Button
			>
		{/if}
	</div>
</div>

<style>
	.moyennes {
		display: flex;
		flex-direction: column;
		align-items: center;
		gap: 0.25rem;
		margin-top: 0.25rem;
	}

	.moyennes-reglage {
		display: grid;
		grid-template-columns: 1.5rem minmax(10rem, 20rem) 3rem;
		align-items: center;
		gap: 0.75rem;
	}

	.moyennes-nom {
		font-style: italic;
	}

	.moyennes-valeur {
		font-variant-numeric: tabular-nums;
		text-align: right;
	}

	/* Un <p> dans <main> : `main p { font-size … !important }` — la taille vient de là */
	.moyennes-texte {
		margin: 0;
		min-height: 1.25rem;
		text-align: center;
	}

	.moyennes-boutons {
		display: flex;
		flex-wrap: wrap;
		justify-content: center;
		gap: 0.5rem 0.75rem;
	}

	.moyennes-probleme {
		color: var(--color-destructive);
	}
</style>
