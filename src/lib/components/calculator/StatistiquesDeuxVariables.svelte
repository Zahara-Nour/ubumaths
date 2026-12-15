<!--
	Statistiques à deux variables (K11b du chantier calculatrice)
	=============================================================

	Décision 16, phase 0 K11b-N2 à E1 (validée le 2026-12-06) :

	- « Données » : la grille « x | y » (`CalculatorGrid`, celle de K11a) ;
	  ↵ calcule (décision 28) et ouvre le Résumé.
	- « Résumé » : l'équation de la droite, a, b, le point moyen G, r — chaque
	  ligne copiable dans une question (décision 7) ; la case « Prévoir », dans
	  les deux sens (Q-K11b-1 (b)) ; le nuage, la droite, G et le point prévu.

	Rien n'est calculé ici : `runFit` pose la ligne `.linreg …` au registre.
	Une case touchée s'écrit dans la saisie de la calculatrice (son
	`NaturalField` et son clavier), comme les cases de Probabilités.
-->
<script lang="ts">
	import '#lib/utils/mathlive-styles.ts';
	import { onMount } from 'svelte';
	import { on } from 'svelte/events';
	import ChevronLeft from '@lucide/svelte/icons/chevron-left';
	import ClipboardPaste from '@lucide/svelte/icons/clipboard-paste';
	import { Button } from '#lib/components/ui/button/index.ts';
	import NaturalField from '#lib/components/atelier/NaturalField.svelte';
	import StatChart from '#lib/components/markdown/nodes/StatChart.svelte';
	import CalculatorGrid from './CalculatorGrid.svelte';
	import CalculatorKeyboard from './CalculatorKeyboard.svelte';
	import { calculatorMarkup } from '#lib/calculator/markup.ts';
	import { speakLatexInFrench } from '#lib/utils/formula-speech/french.ts';
	import type { CalculsEngine } from '#lib/calculator/calculs.ts';
	import {
		MAX_GIVEN_LENGTH,
		MAX_PAIRS,
		runFit,
		type FitOutcome,
		type PairedSettings,
		type Prediction
	} from '#lib/calculator/deux-variables.ts';
	import type { GridPosition, StatColumn, StatRow } from '#lib/calculator/statistiques.ts';
	import { CALCULATOR_SHORTCUTS, type KeyAction } from '#lib/calculator/keyboard.ts';
	import type { Preset } from '#lib/calculator/presets.ts';
	import type { CopyChoice } from '#lib/calculator/question.ts';

	// Types
	interface Props {
		engine: CalculsEngine;
		preset: Preset;
		/** Les commandes acceptées (Outils du clavier) */
		commands: readonly string[];
		/** La grille et la case « Prévoir », telles que tapées */
		settings: PairedSettings;
		onsettings: (settings: PairedSettings) => void;
		/** Dans une question : copier une valeur dans la réponse */
		oncopy?: (latex: string) => void;
	}

	let { engine, preset, commands, settings, onsettings, oncopy }: Props = $props();

	// Constantes
	const TOUCH_QUERY = '(pointer: coarse)';
	const COLUMN_LABELS: Readonly<Record<StatColumn, string>> = { value: 'x', count: 'y' };
	const COPY_LABELS: Readonly<Record<CopyChoice['kind'], string>> = {
		exact: 'exacte',
		approx: 'approchée',
		decimal: 'décimale'
	};
	const AXES: readonly Prediction['axis'][] = ['x', 'y'];
	const TOO_LONG_NOTICE = 'Cette case est trop longue : elle n’est pas gardée.';

	// Variables
	let at = $state<GridPosition>({ row: 0, column: 'value' });
	let screen = $state<'data' | 'summary'>('data');
	let outcome = $state<FitOutcome | null>(null);
	/** La case « Prévoir » s'écrit dans la saisie */
	let editing = $state(false);
	let latex = $state('');
	let notice = $state<string | null>(null);
	let field = $state<NaturalField>();
	let touch = $state(false);

	const refusal = $derived(outcome?.kind === 'refusal' ? outcome : null);
	const fitted = $derived(outcome?.kind === 'fit' ? outcome : null);
	const marked = $derived<GridPosition | null>(
		refusal?.row !== undefined && refusal.column !== undefined
			? { row: refusal.row, column: refusal.column }
			: null
	);
	const words = $derived(engine.presetWords[preset]);
	/** La variable prévue : y pour un x donné, x pour un y donné */
	const predicted = $derived(settings.axis === 'x' ? 'y' : 'x');

	// Fonctions
	function compute(next: PairedSettings = settings) {
		outcome = runFit(next.rows, { engine }, { axis: next.axis, given: next.given });
	}

	/** ↵ : le Résumé, ou la case qui ne va pas, marquée et choisie (K11b-E1). */
	function showSummary() {
		compute();
		if (outcome?.kind === 'fit') {
			screen = 'summary';
			return;
		}
		if (refusal?.row !== undefined && refusal.column !== undefined) {
			at = { row: refusal.row, column: refusal.column };
		}
	}

	function backToData() {
		cancelEditing();
		screen = 'data';
		outcome = null;
	}

	function setRows(rows: readonly StatRow[]) {
		onsettings({ ...settings, rows });
	}

	/** x connu ou y connu : la prévision suit, la case garde ce qui est tapé. */
	function chooseAxis(axis: Prediction['axis']) {
		if (axis === settings.axis) return;
		const next = { ...settings, axis };
		onsettings(next);
		compute(next);
	}

	function startEditing() {
		notice = null;
		editing = true;
		latex = settings.given;
	}

	function cancelEditing() {
		editing = false;
		latex = '';
		notice = null;
	}

	/** La case se vide (une case vide ne se valide pas dans la saisie). */
	function clearGiven() {
		const next = { ...settings, given: '' };
		onsettings(next);
		cancelEditing();
		compute(next);
	}

	function handleSubmit(typed: string): boolean {
		if (typed.length > MAX_GIVEN_LENGTH) {
			notice = TOO_LONG_NOTICE;
			return false;
		}
		const next = { ...settings, given: typed.trim() };
		onsettings(next);
		cancelEditing();
		compute(next);
		return true;
	}

	function press(action: KeyAction) {
		field?.press(action);
	}

	onMount(() => {
		const touchQuery = window.matchMedia(TOUCH_QUERY);
		const read = () => (touch = touchQuery.matches);
		read();
		return on(touchQuery, 'change', read);
	});
</script>

{#snippet math(source: string)}
	{@const html = calculatorMarkup(source)}
	{#if html}
		<!-- eslint-disable-next-line svelte/no-at-html-tags -- liste blanche `isSafeLatex` (calculatorMarkup) -->
		{@html html}
	{:else}
		<span class="font-mono text-sm">{source}</span>
	{/if}
{/snippet}

{#snippet copyButtons(choices: readonly CopyChoice[], label: string)}
	{#if oncopy}
		{#each choices as choice (choice.kind)}
			<Button
				variant="ghost"
				size="sm"
				class="h-7 gap-1 px-2 text-xs text-muted-foreground"
				aria-label="Copier {label} dans la réponse"
				title="Copier dans la réponse"
				onclick={() => oncopy(choice.latex)}
			>
				<ClipboardPaste class="size-3.5" aria-hidden="true" />
				{COPY_LABELS[choice.kind]}
			</Button>
		{/each}
	{/if}
{/snippet}

{#if screen === 'summary' && fitted !== null}
	<div class="flex shrink-0 items-center justify-between gap-2">
		<Button variant="ghost" size="sm" class="-ml-2" onclick={backToData}>
			<ChevronLeft class="size-4" aria-hidden="true" />
			Données
		</Button>
		<span class="text-sm font-semibold">Résumé</span>
	</div>

	<div class="min-h-0 flex-1 space-y-4 overflow-y-auto pb-2">
		<dl class="divide-y divide-border rounded-lg border border-border" aria-label="Résumé">
			<div class="flex flex-wrap items-center justify-between gap-x-3 px-3 py-1.5">
				<dt class="text-sm text-muted-foreground">Droite d’ajustement</dt>
				<dd class="flex items-center gap-1">
					{@render math(fitted.equation.latex)}
					{@render copyButtons(fitted.equation.choices, 'l’équation')}
				</dd>
			</div>
			{#each fitted.lines as entry (entry.id)}
				<div class="flex flex-wrap items-center justify-between gap-x-3 px-3 py-1.5">
					<dt class="text-sm text-muted-foreground">{entry.label}</dt>
					<dd class="flex items-center gap-1">
						<span class="text-muted-foreground">{entry.relation}</span>
						{@render math(entry.latex)}
						{@render copyButtons(entry.choices, entry.label.toLowerCase())}
					</dd>
				</div>
			{/each}
		</dl>

		<!-- Prévoir (K11b-N4), dans les deux sens (Q-K11b-1 (b)) -->
		<section class="space-y-2 rounded-lg border border-border p-2" aria-label="Prévoir">
			<div class="flex flex-wrap items-center gap-2">
				<span class="text-sm font-semibold">Prévoir</span>
				<div
					class="flex rounded-lg border border-border p-0.5"
					role="group"
					aria-label="Je connais"
				>
					{#each AXES as axis (axis)}
						<button
							type="button"
							class="rounded-md px-2.5 py-0.5 text-sm focus-visible:outline-2 focus-visible:outline-ring {axis ===
							settings.axis
								? 'bg-primary text-primary-foreground'
								: 'text-muted-foreground hover:bg-muted'}"
							aria-pressed={axis === settings.axis}
							onclick={() => chooseAxis(axis)}
						>
							{axis} connu
						</button>
					{/each}
				</div>
				<Button
					variant={editing ? 'secondary' : 'outline'}
					size="sm"
					class="h-8 gap-1.5 text-xs {fitted.prediction?.kind === 'refusal'
						? 'border-destructive'
						: ''}"
					aria-label="{settings.axis} = {settings.given === ''
						? 'vide'
						: speakLatexInFrench(settings.given)}, modifier"
					aria-invalid={fitted.prediction?.kind === 'refusal'}
					onclick={startEditing}
				>
					<span class="text-muted-foreground">{settings.axis} =</span>
					{#if settings.given !== ''}{@render math(settings.given)}{/if}
				</Button>
			</div>
			<div aria-live="polite">
				{#if fitted.prediction === null}
					<p class="text-sm text-muted-foreground">
						Touche la case pour écrire {settings.axis} : la calculatrice donne {predicted}.
					</p>
				{:else if fitted.prediction.kind === 'refusal'}
					<p class="text-sm text-destructive">{fitted.prediction.message}</p>
				{:else if fitted.prediction.kind === 'sentence'}
					<p class="text-sm">{fitted.prediction.sentence}</p>
				{:else}
					<p class="flex flex-wrap items-center gap-1">
						<span>{fitted.prediction.label}</span>
						<span class="text-muted-foreground">{fitted.prediction.relation}</span>
						{@render math(fitted.prediction.latex)}
						<span class="text-sm text-muted-foreground">
							({fitted.prediction.interpolation ? 'interpolation' : 'extrapolation'})
						</span>
						{@render copyButtons(fitted.prediction.choices, `${fitted.prediction.label} prévu`)}
					</p>
				{/if}
			</div>
		</section>

		{#if fitted.chart !== null}
			<section class="space-y-1" aria-label="Nuage de points">
				<div class="text-sm font-semibold">Nuage de points</div>
				<StatChart node={fitted.chart} />
			</section>
		{:else}
			<p class="text-sm text-muted-foreground">
				Valeurs trop petites ou trop grandes pour dessiner le nuage.
			</p>
		{/if}
	</div>

	{#if editing}
		<div class="calculatrice-saisie shrink-0 space-y-1 border-t border-border pt-2">
			<div class="flex items-center justify-between gap-2">
				<span class="text-sm font-semibold">{settings.axis} =</span>
				<span class="flex gap-1">
					{#if settings.given !== ''}
						<Button variant="ghost" size="sm" class="h-7 text-xs" onclick={clearGiven}
							>Vider la case</Button
						>
					{/if}
					<Button variant="ghost" size="sm" class="h-7 text-xs" onclick={cancelEditing}
						>Annuler</Button
					>
				</span>
			</div>
			{#if notice !== null}
				<p class="text-sm text-destructive">{notice}</p>
			{/if}
			<NaturalField
				bind:this={field}
				{words}
				history={() => []}
				bind:latex
				onsubmit={handleSubmit}
				label="{settings.axis} ="
				focusOnMount
				mathliveKeyboard={false}
				extraShortcuts={CALCULATOR_SHORTCUTS}
			/>
		</div>
		<CalculatorKeyboard {preset} {commands} mode={touch ? 'full' : 'block'} onpress={press} />
	{/if}
{:else}
	<CalculatorGrid
		{preset}
		{commands}
		rows={settings.rows}
		onrows={setRows}
		columns={COLUMN_LABELS}
		label="Données à deux variables"
		maxRows={MAX_PAIRS}
		submitLabel="Résumé"
		onsubmit={showSummary}
		onedit={() => (outcome = null)}
		bind:at
		{marked}
		message={refusal?.message ?? null}
	/>
{/if}
