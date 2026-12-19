<!--
	@component ListHistogram

	L'histogramme réglable d'une liste de nombres, sous la grille de la vue
	Données (chantier lois-post-bac, PR L3b ; phase 0 du lot 3 § 3, Q-L3-1 (a)).

	Classes de départ rondes (1, 2 ou 5 × 10ᵏ, au plus 12 classes). Deux curseurs,
	largeur et début de la première classe, ne changent QUE le dessin : rien n'est
	écrit, comme le curseur d'une loi (L1f-b). « Écrire » pose la ligne
	`.classes L pas 2 de 10` qui redonne ces classes dans la console.

	Le réglage vit ici, pas dans l'atelier : il n'entre ni dans l'historique ni
	dans « Annuler », et repart des classes de départ quand la vue est recréée.
-->
<script lang="ts">
	import { useAtelier } from '#lib/atelier/context.ts';
	import { isList } from '#lib/atelier/types.ts';
	import {
		classesLine,
		defaultStart,
		fromUnits,
		groupableValues,
		histogramSettings,
		listHistogram,
		startRange
	} from '#lib/atelier/classes-command.ts';
	import StatChart from '#lib/components/markdown/nodes/StatChart.svelte';
	import { Slider } from '#lib/components/ui/slider/index.ts';

	interface Props {
		/** Le nom de la liste */
		name: string;
		/** Écrire une ligne dans la console ; vrai si elle a réussi. Absent : pas de bouton « Écrire ». */
		write?: (line: string) => boolean;
	}

	let { name, write }: Props = $props();

	const atelier = useAtelier();

	/** Six chiffres significatifs, la virgule, jamais de notation « 1e-7 » */
	const NUMBER_FORMAT = new Intl.NumberFormat('fr-FR', {
		maximumSignificantDigits: 6,
		useGrouping: false
	});

	/** Les valeurs de la liste, ou pourquoi on ne peut pas les regrouper */
	const groupable = $derived.by(() => {
		const list = atelier.get(name);
		return list !== undefined && isList(list) ? groupableValues(list) : null;
	});

	/** Les réglages de départ : ils suivent les valeurs de la liste */
	const settings = $derived(
		groupable !== null && 'values' in groupable ? histogramSettings(groupable.values) : null
	);

	/** Le choix de l'élève, en unités du curseur ; `null` : les classes de départ */
	let chosenWidth = $state<number | null>(null);
	let chosenStart = $state<number | null>(null);

	/** La largeur en unités, ramenée dans ce que permettent les valeurs du moment */
	const width = $derived.by(() => {
		if (settings === null) return 1;
		const wanted = chosenWidth ?? settings.width;
		return Math.min(settings.widthMax, Math.max(settings.widthMin, wanted));
	});

	const starts = $derived(settings === null ? { low: 0, high: 0 } : startRange(settings, width));

	/** Le début en unités : celui choisi s'il reste permis, sinon le multiple de la largeur */
	const start = $derived.by(() => {
		if (settings === null) return 0;
		if (chosenStart !== null && chosenStart >= starts.low && chosenStart <= starts.high) {
			return chosenStart;
		}
		return defaultStart(settings, width);
	});

	const realWidth = $derived(settings === null ? 0 : fromUnits(settings, width));
	const realStart = $derived(settings === null ? 0 : fromUnits(settings, start));

	const drawn = $derived(
		settings === null
			? groupable !== null && 'problem' in groupable
				? ({ ok: false, message: groupable.problem } as const)
				: ({ ok: false, message: `« ${name} » n’est pas une liste.` } as const)
			: listHistogram(atelier, name, realWidth, realStart)
	);

	/** Le message sous « Écrire », après le geste */
	let written = $state('');

	function handleWidth(next: number) {
		chosenWidth = next;
		written = '';
	}

	function handleStart(next: number) {
		chosenStart = next;
		written = '';
	}

	function handleWrite() {
		if (write === undefined) return;
		const ok = write(classesLine(name, realWidth, realStart));
		written = ok ? 'Écrit dans la console.' : 'La ligne n’a pas pu être écrite : voir la console.';
	}

	let widthZone = $state<HTMLElement>();
	let startZone = $state<HTMLElement>();

	// ⚠️ Le curseur partagé (`ui/slider`) ne transmet rien à son pouce : son nom et
	// sa valeur lue se posent sur l'élément `role="slider"` (comme `ValueSlider`)
	$effect(() => {
		const thumb = widthZone?.querySelector('[role="slider"]');
		if (!thumb) return;
		thumb.setAttribute('aria-label', `Largeur des classes de ${name}`);
		thumb.setAttribute('aria-valuetext', `largeur ${NUMBER_FORMAT.format(realWidth)}`);
	});
	$effect(() => {
		const thumb = startZone?.querySelector('[role="slider"]');
		if (!thumb) return;
		thumb.setAttribute('aria-label', `Début de la première classe de ${name}`);
		thumb.setAttribute('aria-valuetext', `début ${NUMBER_FORMAT.format(realStart)}`);
	});
</script>

<div class="histogramme" data-histogramme={name}>
	{#if drawn.ok}
		<StatChart node={drawn.node} />
	{:else}
		<p class="probleme">{drawn.message}</p>
	{/if}

	{#if settings !== null}
		<div class="reglages">
			<div class="reglage">
				<span class="nom">Largeur</span>
				<div class="curseur" bind:this={widthZone}>
					<Slider
						type="single"
						bind:value={() => width, handleWidth}
						min={settings.widthMin}
						max={settings.widthMax}
						step={1}
					/>
				</div>
				<output class="valeur" aria-hidden="true">{NUMBER_FORMAT.format(realWidth)}</output>
			</div>
			<div class="reglage">
				<span class="nom">Début</span>
				<div class="curseur" bind:this={startZone}>
					<Slider
						type="single"
						bind:value={() => start, handleStart}
						min={starts.low}
						max={starts.high}
						step={1}
						disabled={starts.low === starts.high}
					/>
				</div>
				<output class="valeur" aria-hidden="true">{NUMBER_FORMAT.format(realStart)}</output>
			</div>
			{#if write !== undefined}
				<div class="ecrire">
					<button type="button" onclick={handleWrite} disabled={!drawn.ok}>Écrire</button>
					<code>{classesLine(name, realWidth, realStart)}</code>
				</div>
				<p class="note" role="status">{written}</p>
			{/if}
		</div>
	{/if}
</div>

<style>
	.histogramme {
		display: flex;
		flex-direction: column;
		gap: 0.5rem;
	}

	.reglages {
		display: flex;
		flex-direction: column;
		gap: 0.5rem;
		max-width: 32rem;
	}

	.reglage {
		display: grid;
		grid-template-columns: 4.5rem 1fr 4rem;
		align-items: center;
		gap: 0.75rem;
	}

	.nom {
		font-size: 0.875rem;
	}

	.valeur {
		font-variant-numeric: tabular-nums;
		text-align: right;
		font-size: 0.875rem;
	}

	.ecrire {
		display: flex;
		align-items: center;
		gap: 0.75rem;
		flex-wrap: wrap;
	}

	.ecrire button {
		padding: 0.25rem 0.75rem;
		border: 1px solid var(--color-border);
		border-radius: 0.375rem;
		background: var(--color-background);
		font-size: 0.875rem;
	}

	.ecrire button:disabled {
		opacity: 0.5;
	}

	.ecrire code {
		font-size: 0.8125rem;
		color: var(--color-muted-foreground);
	}

	.note {
		font-size: 0.8125rem;
		color: var(--color-muted-foreground);
		min-height: 1rem;
	}

	.probleme {
		color: var(--color-destructive);
		font-size: 0.875rem;
	}
</style>
