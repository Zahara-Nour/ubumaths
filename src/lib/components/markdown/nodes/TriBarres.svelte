<!--
	TriBarres — les barres et les boutons du bloc ```tri
	====================================================

	Déroulé : `sortSteps` (`ubumark/utils/tri-moteur.ts`). `Tri.svelte` recrée ce
	composant quand les nombres changent : l'avancement repart alors du départ.

	- Rien ne démarre tout seul.
	- Un pas = la paire comparée se colore, puis l'échange glisse s'il a lieu.
	- Mouvement réduit demandé : les barres changent de place sans glisser.
	- La phrase sous les barres est annoncée aux lecteurs d'écran pour un pas fait
	  à la main et à la fin, pas pendant la lecture (un pas par seconde).

	@module components/markdown/nodes/TriBarres
-->
<script lang="ts">
	import { sortStateAt, sortSteps } from '#lib/ubumark/utils/tri-moteur.ts';

	interface Props {
		/** Nombres dans l'ordre de départ */
		values: number[];
		caption: string | null;
		class?: string;
	}

	let { values, caption, class: className = '' }: Props = $props();

	/** Dessin, en unités du SVG (1 unité = 1 px à pleine largeur) */
	const SLOT = 44;
	const BAR_WIDTH = 34;
	const MAX_BAR_HEIGHT = 140;
	const NUMBER_HEIGHT = 22;
	const HEIGHT = NUMBER_HEIGHT + MAX_BAR_HEIGHT + 2;

	/** Durée d'un pas : plus courte quand le tri est long (40 s visées au plus) */
	const MAX_STEP_MS = 1000;
	const MIN_STEP_MS = 600;
	const TARGET_MS = 40_000;

	let steps = $derived(sortSteps(values));
	let stepMs = $derived(
		Math.min(MAX_STEP_MS, Math.max(MIN_STEP_MS, TARGET_MS / Math.max(1, steps.length)))
	);

	/** Pas terminés */
	let done = $state(0);
	/** Paire colorée, son échange pas encore fait */
	let comparing = $state(false);
	let playing = $state(false);
	let timer: ReturnType<typeof setTimeout> | null = null;

	let sorted = $derived(sortStateAt(values, steps, done));
	let finished = $derived(done === steps.length);
	let atStart = $derived(done === 0 && !comparing);
	/** Dernier pas commencé : sa paire reste colorée jusqu'au suivant */
	let current = $derived(comparing ? steps[done] : finished || done === 0 ? null : steps[done - 1]);
	let comparisons = $derived(done + (comparing ? 1 : 0));
	let swaps = $derived(steps.slice(0, done).filter((s) => s.swapped).length);
	let highest = $derived(Math.max(...values));

	const count = (n: number, word: string) => `${n} ${word}${n > 1 ? 's' : ''}`;

	let sentence = $derived.by(() => {
		if (finished)
			return `Rangé : ${count(comparisons, 'comparaison')} et ${count(swaps, 'échange')}.`;
		if (!current) return '';
		const [left, right] = current.pair;
		return `${values[left]} et ${values[right]} : ${current.swapped ? 'échange' : 'pas d’échange'}`;
	});

	function clearTimer() {
		if (timer !== null) clearTimeout(timer);
		timer = null;
	}

	/** Colorer la paire suivante, puis faire son échange une demi-durée plus tard */
	function beginStep() {
		comparing = true;
		timer = setTimeout(endStep, stepMs / 2);
	}

	function endStep() {
		clearTimer();
		comparing = false;
		done += 1;
		if (!playing) return;
		if (done === steps.length) playing = false;
		else timer = setTimeout(beginStep, stepMs / 2);
	}

	function handlePlay() {
		if (finished) return;
		if (playing) {
			// Pause : le pas commencé se termine, le suivant ne part pas
			playing = false;
			if (!comparing) clearTimer();
			return;
		}
		playing = true;
		if (!comparing) beginStep();
	}

	function handleNext() {
		if (finished) return;
		playing = false;
		// Appui avant la fin du pas en cours : ce pas se termine d'abord
		if (comparing) endStep();
		clearTimer();
		if (done < steps.length) beginStep();
	}

	function handleRestart() {
		clearTimer();
		playing = false;
		comparing = false;
		done = 0;
	}

	$effect(() => clearTimer);

	/** `aria-disabled`, pas `disabled` : le bouton pressé garde le focus du clavier */
	const buttonClass =
		'rounded-md border border-border px-3 py-1 font-medium text-primary hover:bg-muted focus-visible:ring-2 focus-visible:ring-ring focus-visible:outline-none aria-disabled:cursor-default aria-disabled:opacity-50 aria-disabled:hover:bg-transparent';
</script>

<figure class="tri-bloc mx-auto my-2 flex w-fit max-w-full flex-col items-center gap-2 {className}">
	<svg
		xmlns="http://www.w3.org/2000/svg"
		viewBox="0 0 {values.length * SLOT} {HEIGHT}"
		width={values.length * SLOT}
		class="h-auto max-w-full"
		role="img"
		aria-label="Barres, de gauche à droite : {sorted.order.map((id) => values[id]).join(' ; ')}"
	>
		{#each values as value, id (id)}
			{@const place = sorted.order.indexOf(id)}
			{@const barHeight = (value / highest) * MAX_BAR_HEIGHT}
			<g
				class="tri-barre"
				class:tri-comparee={current?.pair.includes(id)}
				class:tri-rangee={place >= values.length - sorted.sortedCount}
				style:transform="translateX({place * SLOT}px)"
				style:transition-duration="{stepMs / 2}ms"
			>
				<rect
					x={(SLOT - BAR_WIDTH) / 2}
					y={NUMBER_HEIGHT + MAX_BAR_HEIGHT - barHeight}
					width={BAR_WIDTH}
					height={barHeight}
				/>
				<text
					x={SLOT / 2}
					y={NUMBER_HEIGHT + MAX_BAR_HEIGHT - barHeight - 6}
					font-size="16"
					text-anchor="middle">{value}</text
				>
			</g>
		{/each}
	</svg>

	<p class="tri-phrase min-h-6 text-center text-sm" aria-hidden="true">{sentence}</p>
	<p class="sr-only" aria-live="polite">{playing ? '' : sentence}</p>
	<div class="flex flex-wrap justify-center gap-2 text-sm">
		<button type="button" class={buttonClass} aria-disabled={finished} onclick={handlePlay}>
			{playing ? 'Pause' : 'Lecture'}
		</button>
		<button type="button" class={buttonClass} aria-disabled={finished} onclick={handleNext}>
			Pas suivant
		</button>
		<button type="button" class={buttonClass} aria-disabled={atStart} onclick={handleRestart}>
			Recommencer
		</button>
	</div>
	<p class="flex flex-wrap justify-center gap-x-4 text-sm text-muted-foreground tabular-nums">
		<span>Comparaisons : {comparisons}</span>
		<span>Échanges : {swaps}</span>
	</p>
	{#if caption}
		<figcaption class="text-center text-sm text-muted-foreground">{caption}</figcaption>
	{/if}
</figure>

<style>
	.tri-barre {
		transition-property: transform;
		transition-timing-function: ease-in-out;
	}
	.tri-barre rect {
		fill: color-mix(in oklab, var(--color-fig-bleu) 25%, var(--color-background));
		stroke: var(--color-foreground);
		stroke-width: 1;
	}
	.tri-barre text {
		fill: var(--color-foreground);
	}
	.tri-rangee rect {
		fill: color-mix(in oklab, var(--color-fig-vert) 45%, var(--color-background));
	}
	/* Après « rangée » : la paire comparée l'emporte ; trait épais, pas la couleur seule */
	.tri-comparee rect {
		fill: color-mix(in oklab, var(--color-fig-orange) 65%, var(--color-background));
		stroke-width: 2.5;
	}
	@media (prefers-reduced-motion: reduce) {
		.tri-barre {
			transition-property: none;
		}
	}
</style>
