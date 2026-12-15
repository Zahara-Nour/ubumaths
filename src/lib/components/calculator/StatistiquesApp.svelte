<!--
	L'application Statistiques à une variable (K11a du chantier calculatrice)
	=========================================================================

	Décision 16, phase 0 K11a-N1 à E1 :

	- « Données » : la grille « Valeur | Effectif » (colonne Effectif vide = liste
	  simple), `CalculatorGrid` (sortie d'ici au K12b) : touches de la décision 27,
	  ↵ calcule (décision 28) et ouvre le Résumé.
	- « Résumé » : les grandeurs du préréglage, chacune copiable dans une
	  question (K11a-N4), le tableau valeur / effectif / fréquence / effectif
	  cumulé, le diagramme en bâtons, la boîte à moustaches au lycée.

	Au lycée, « Une variable » / « Deux variables » (K11b-N1) : la seconde ouvre
	`StatistiquesDeuxVariables` (nuage, droite d'ajustement, prévisions), sa grille
	gardée à part de celle-ci.

	Rien n'est calculé ici : `runStatistics` pose la ligne `.stats …` au registre.
	La grille remonte au parent telle que tapée (page publique : gardée dans le
	navigateur ; question : le temps qu'on y est).
-->
<script lang="ts">
	import '#lib/utils/mathlive-styles.ts';
	import ChevronLeft from '@lucide/svelte/icons/chevron-left';
	import ClipboardPaste from '@lucide/svelte/icons/clipboard-paste';
	import { Button } from '#lib/components/ui/button/index.ts';
	import StatChart from '#lib/components/markdown/nodes/StatChart.svelte';
	import CalculatorGrid from './CalculatorGrid.svelte';
	import StatistiquesDeuxVariables from './StatistiquesDeuxVariables.svelte';
	import type { PairedSettings } from '#lib/calculator/deux-variables.ts';
	import { calculatorMarkup } from '#lib/calculator/markup.ts';
	import type { CalculsEngine } from '#lib/calculator/calculs.ts';
	import {
		emptyRows,
		MAX_ROWS,
		runStatistics,
		type GridPosition,
		type StatColumn,
		type StatRow,
		type StatsOutcome
	} from '#lib/calculator/statistiques.ts';
	import { acceptedCommands, type AppId, type Preset } from '#lib/calculator/presets.ts';
	import type { CopyChoice } from '#lib/calculator/question.ts';

	// Types
	interface Props {
		engine: CalculsEngine;
		preset: Preset;
		/** La grille, telle que tapée ; vide : une ligne vide */
		rows: readonly StatRow[];
		onrows: (rows: readonly StatRow[]) => void;
		/** Deux variables (lycée, K11b) : la bascule, la grille x | y, la case « Prévoir » */
		paired: PairedSettings;
		onpaired: (settings: PairedSettings) => void;
		/** Les applications que l'élève voit (une question) */
		apps?: readonly AppId[];
		/** Dans une question : copier une valeur dans la réponse (K11a-N4) */
		oncopy?: (latex: string) => void;
	}

	let { engine, preset, rows: given, onrows, paired, onpaired, apps, oncopy }: Props = $props();

	// Constantes
	const COLUMN_LABELS: Readonly<Record<StatColumn, string>> = {
		value: 'Valeur',
		count: 'Effectif'
	};
	const MODES = [
		{ open: false, label: 'Une variable' },
		{ open: true, label: 'Deux variables' }
	] as const;
	const COPY_LABELS: Readonly<Record<CopyChoice['kind'], string>> = {
		exact: 'exacte',
		approx: 'approchée',
		decimal: 'décimale'
	};

	// Variables
	let at = $state<GridPosition>({ row: 0, column: 'value' });
	let screen = $state<'data' | 'summary'>('data');
	let outcome = $state<StatsOutcome | null>(null);

	const rows = $derived(given.length === 0 ? emptyRows() : given);
	/** Deux variables : au lycée seulement (décision 11) */
	const twoVariables = $derived(preset === 'lycee' && paired.open);
	const commands = $derived(acceptedCommands(preset, apps));
	const refusal = $derived(outcome?.kind === 'refusal' ? outcome : null);
	const summary = $derived(outcome?.kind === 'summary' ? outcome : null);
	/** Colonne Effectif entièrement vide : une liste simple, chaque valeur compte 1 */
	const simpleList = $derived(rows.every((row) => row.count.trim() === ''));
	const marked = $derived<GridPosition | null>(
		refusal?.row !== undefined && refusal.column !== undefined
			? { row: refusal.row, column: refusal.column }
			: null
	);

	// Fonctions
	/** ↵ : le Résumé, ou la case qui ne va pas, marquée et choisie (K11a-E1). */
	function showSummary() {
		const next = runStatistics(rows, { engine, preset });
		outcome = next;
		if (next.kind === 'summary') {
			screen = 'summary';
			return;
		}
		if (next.row !== undefined && next.column !== undefined) {
			at = { row: next.row, column: next.column };
		}
	}

	function backToData() {
		screen = 'data';
		outcome = null;
	}

	function chooseMode(open: boolean) {
		if (open === paired.open) return;
		onpaired({ ...paired, open });
	}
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

<div class="calculatrice-statistiques flex min-h-0 flex-1 flex-col gap-2">
	{#if preset === 'lycee'}
		<div
			class="flex shrink-0 self-start rounded-lg border border-border p-0.5"
			role="group"
			aria-label="Nombre de variables"
		>
			{#each MODES as mode (mode.label)}
				<button
					type="button"
					class="rounded-md px-3 py-1 text-sm focus-visible:outline-2 focus-visible:outline-ring {mode.open ===
					twoVariables
						? 'bg-primary text-primary-foreground'
						: 'text-muted-foreground hover:bg-muted'}"
					aria-pressed={mode.open === twoVariables}
					onclick={() => chooseMode(mode.open)}
				>
					{mode.label}
				</button>
			{/each}
		</div>
	{/if}
	{#if twoVariables}
		<StatistiquesDeuxVariables
			{engine}
			{preset}
			{commands}
			settings={paired}
			onsettings={onpaired}
			{oncopy}
		/>
	{:else if screen === 'summary' && summary !== null}
		<div class="flex shrink-0 items-center justify-between gap-2">
			<Button variant="ghost" size="sm" class="-ml-2" onclick={backToData}>
				<ChevronLeft class="size-4" aria-hidden="true" />
				Données
			</Button>
			<span class="text-sm font-semibold">Résumé</span>
		</div>

		<div class="min-h-0 flex-1 space-y-4 overflow-y-auto pb-2">
			<dl class="divide-y divide-border rounded-lg border border-border" aria-label="Résumé">
				{#each summary.lines as entry (entry.id)}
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

			<div class="overflow-x-auto">
				<table class="w-full text-sm tabular-nums">
					<caption class="mb-1 text-left text-sm font-semibold">Effectifs et fréquences</caption>
					<thead>
						<tr class="border-b border-border text-left text-muted-foreground">
							<th scope="col" class="py-1 pr-2 font-normal">Valeur</th>
							<th scope="col" class="py-1 pr-2 font-normal">Effectif</th>
							<th scope="col" class="py-1 pr-2 font-normal">Fréquence</th>
							<th scope="col" class="py-1 font-normal">Effectif cumulé</th>
						</tr>
					</thead>
					<tbody>
						{#each summary.table as row, index (index)}
							<tr class="border-b border-border/60">
								<td class="py-1 pr-2">{@render math(row.value.latex)}</td>
								<td class="py-1 pr-2">{@render math(row.count.latex)}</td>
								<td class="py-1 pr-2 whitespace-nowrap">
									{#if row.frequency.relation === '≈'}<span class="text-muted-foreground">≈</span
										>{/if}
									{@render math(row.frequency.latex)} %
								</td>
								<td class="py-1">{@render math(row.cumulative.latex)}</td>
							</tr>
						{/each}
					</tbody>
				</table>
			</div>

			{#if summary.bars !== null}
				<section class="space-y-1" aria-label="Diagramme en bâtons">
					<div class="text-sm font-semibold">Diagramme en bâtons</div>
					<StatChart node={summary.bars} sticks />
				</section>
			{:else}
				<p class="text-sm text-muted-foreground">
					Trop de valeurs différentes pour le diagramme en bâtons.
				</p>
			{/if}
			{#if preset === 'lycee' && summary.box === null}
				<p class="text-sm text-muted-foreground">
					Valeurs trop petites ou trop grandes pour dessiner la boîte à moustaches.
				</p>
			{/if}
			{#if summary.box !== null}
				<section class="space-y-1" aria-label="Boîte à moustaches">
					<div class="text-sm font-semibold">Boîte à moustaches</div>
					<StatChart node={summary.box} />
				</section>
			{/if}
		</div>
	{:else}
		<CalculatorGrid
			{preset}
			{commands}
			{rows}
			{onrows}
			columns={COLUMN_LABELS}
			label="Données"
			maxRows={MAX_ROWS}
			submitLabel="Résumé"
			onsubmit={showSummary}
			onedit={() => (outcome = null)}
			bind:at
			{marked}
			message={refusal?.message ?? null}
			countHint={simpleList ? '1 si vide' : null}
		/>
	{/if}
</div>
