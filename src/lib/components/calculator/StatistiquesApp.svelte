<!--
	L'application Statistiques à une variable (K11a du chantier calculatrice)
	=========================================================================

	Décision 16, phase 0 K11a-N1 à E1 :

	- « Données » : la grille « Valeur | Effectif » (colonne Effectif vide = liste
	  simple). La case choisie s'écrit dans la saisie de la calculatrice (son
	  `NaturalField` et son clavier : décimaux, fractions). Touches de la
	  décision 27 : Ligne suivante, Case → (⇥), Effacer la ligne ; ↵ calcule
	  (décision 28) et ouvre le Résumé. Au clavier : Tab = Case →, Maj + Entrée =
	  Ligne suivante, Entrée = Résumé.
	- « Résumé » : les grandeurs du préréglage, chacune copiable dans une
	  question (K11a-N4), le tableau valeur / effectif / fréquence / effectif
	  cumulé, le diagramme en bâtons, la boîte à moustaches au lycée.

	Rien n'est calculé ici : `runStatistics` pose la ligne `.stats …` au registre.
	La grille remonte au parent telle que tapée (page publique : gardée dans le
	navigateur ; question : le temps qu'on y est).
-->
<script lang="ts">
	import '#lib/utils/mathlive-styles.ts';
	import { onMount, tick } from 'svelte';
	import { on } from 'svelte/events';
	import ChevronLeft from '@lucide/svelte/icons/chevron-left';
	import ClipboardPaste from '@lucide/svelte/icons/clipboard-paste';
	import KeyboardIcon from '@lucide/svelte/icons/keyboard';
	import { Button } from '#lib/components/ui/button/index.ts';
	import NaturalField from '#lib/components/atelier/NaturalField.svelte';
	import StatChart from '#lib/components/markdown/nodes/StatChart.svelte';
	import CalculatorKeyboard from './CalculatorKeyboard.svelte';
	import { calculatorMarkup } from '#lib/calculator/markup.ts';
	import { speakLatexInFrench } from '#lib/utils/formula-speech/french.ts';
	import type { CalculsEngine } from '#lib/calculator/calculs.ts';
	import {
		clearRow,
		EMPTY_HOLE,
		emptyRows,
		MAX_CELL_LENGTH,
		MAX_ROWS,
		nextCell,
		nextRow,
		runStatistics,
		type GridMove,
		type GridPosition,
		type StatColumn,
		type StatRow,
		type StatsOutcome
	} from '#lib/calculator/statistiques.ts';
	import { CALCULATOR_SHORTCUTS, type KeyAction } from '#lib/calculator/keyboard.ts';
	import { acceptedCommands, type AppId, type Preset } from '#lib/calculator/presets.ts';
	import type { CopyChoice } from '#lib/calculator/question.ts';

	// Types
	interface Props {
		engine: CalculsEngine;
		preset: Preset;
		/** La grille, telle que tapée ; vide : une ligne vide */
		rows: readonly StatRow[];
		onrows: (rows: readonly StatRow[]) => void;
		/** Les applications que l'élève voit (une question) */
		apps?: readonly AppId[];
		/** Dans une question : copier une valeur dans la réponse (K11a-N4) */
		oncopy?: (latex: string) => void;
	}

	let { engine, preset, rows: given, onrows, apps, oncopy }: Props = $props();

	// Constantes
	const TOUCH_QUERY = '(pointer: coarse)';
	const COLUMN_LABELS: Readonly<Record<StatColumn, string>> = {
		value: 'Valeur',
		count: 'Effectif'
	};
	const FULL_NOTICE = `${MAX_ROWS} lignes au plus.`;
	const TOO_LONG_NOTICE = 'Cette case est trop longue : elle n’est pas gardée.';
	const COPY_LABELS: Readonly<Record<CopyChoice['kind'], string>> = {
		exact: 'exacte',
		approx: 'approchée',
		decimal: 'décimale'
	};

	// Variables
	let at = $state<GridPosition>({ row: 0, column: 'value' });
	let screen = $state<'data' | 'summary'>('data');
	let outcome = $state<StatsOutcome | null>(null);
	/** Une touche refusée (200 lignes, case trop longue) */
	let notice = $state<string | null>(null);
	let field = $state<NaturalField>();
	let touch = $state(false);
	/** Au doigt : ⌄ cache le clavier pour voir la grille, « Clavier » ou une case le rend */
	let keyboardHidden = $state(false);
	let grid = $state<HTMLElement>();
	let saisie = $state<HTMLElement>();

	const rows = $derived(given.length === 0 ? emptyRows() : given);
	const commands = $derived(acceptedCommands(preset, apps));
	const refusal = $derived(outcome?.kind === 'refusal' ? outcome : null);
	const summary = $derived(outcome?.kind === 'summary' ? outcome : null);
	const cellLabel = $derived(`${COLUMN_LABELS[at.column]}, ligne ${at.row + 1}`);
	/** Colonne Effectif entièrement vide : une liste simple, chaque valeur compte 1 */
	const simpleList = $derived(rows.every((row) => row.count.trim() === ''));

	// Fonctions
	function mathField(): (HTMLElement & { value: string }) | null {
		return saisie?.querySelector<HTMLElement & { value: string }>('math-field') ?? null;
	}

	/** Le curseur revient dans la saisie (une touche ne prend pas le focus). */
	function focusField() {
		mathField()?.focus();
	}

	/**
	 * La saisie écrite dans sa case AVANT de changer de case : Tab frappé juste
	 * après un chiffre arrive avant l'`input` du champ (sonde Playwright).
	 */
	function commitField() {
		const value = mathField()?.value;
		if (value !== undefined) writeCell(value);
	}

	function cellOf(position: GridPosition): string {
		return rows[position.row]?.[position.column] ?? '';
	}

	/** La saisie écrit la case choisie (getter / setter de `bind:latex`). */
	function writeCell(latex: string) {
		if (latex === cellOf(at)) return;
		if (latex.length > MAX_CELL_LENGTH) {
			notice = TOO_LONG_NOTICE;
			return;
		}
		notice = null;
		outcome = null;
		onrows(rows.map((row, index) => (index === at.row ? { ...row, [at.column]: latex } : row)));
	}

	function apply(move: GridMove) {
		// « Trop longue » reste dit jusqu'à la prochaine saisie gardée (revue)
		if (move.full) notice = FULL_NOTICE;
		else if (notice === FULL_NOTICE) notice = null;
		if (move.rows !== rows) onrows(move.rows);
		at = move.at;
		outcome = null;
		void tick().then(() => {
			grid?.querySelector('[aria-current="true"]')?.scrollIntoView({ block: 'nearest' });
		});
	}

	function choose(position: GridPosition) {
		commitField();
		at = position;
		keyboardHidden = false;
		focusField();
	}

	/** ↵ : le Résumé, ou la case qui ne va pas, marquée et choisie (K11a-E1). */
	function showSummary() {
		commitField();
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

	function clearAll() {
		apply({ rows: emptyRows(), at: { row: 0, column: 'value' } });
	}

	function press(action: KeyAction) {
		if (action.kind === 'submit') return showSummary();
		if (action.kind === 'grid') {
			commitField();
			if (action.move === 'next-cell') apply(nextCell(rows, at));
			else if (action.move === 'next-row') apply(nextRow(rows, at));
			else apply(clearRow(rows, at));
			focusField();
			return;
		}
		field?.press(action);
	}

	/** Le clavier de l'ordinateur, avant le champ : Tab, Maj + Entrée, Entrée. */
	function handleKeydown(event: KeyboardEvent) {
		if (event.isComposing || event.ctrlKey || event.metaKey || event.altKey) return;
		const take = () => {
			event.preventDefault();
			event.stopPropagation();
		};
		// Échap rend Tab au navigateur : la saisie se quitte au clavier (WCAG 2.1.2, revue)
		if (event.key === 'Escape') {
			take();
			mathField()?.blur();
			return;
		}
		if (event.key === 'Tab' && !event.shiftKey) {
			take();
			press({ kind: 'grid', move: 'next-cell' });
		} else if (event.key === 'Enter' && event.shiftKey) {
			take();
			press({ kind: 'grid', move: 'next-row' });
		} else if (event.key === 'Enter') {
			take();
			showSummary();
		}
	}

	/** Une case telle qu'affichée : un trou de modèle laissé vide n'y paraît pas. */
	function shownCell(latex: string): string {
		return latex.replace(EMPTY_HOLE, '');
	}

	/** Ce qu'un lecteur d'écran dit d'une case : sa place, puis son contenu. */
	function cellName(row: StatRow, index: number, column: StatColumn, marked: boolean): string {
		const content = shownCell(row[column]);
		const said = content.trim() === '' ? ', vide' : ` : ${speakLatexInFrench(content)}`;
		return `${COLUMN_LABELS[column]}, ligne ${index + 1}${said}${marked ? ', à corriger' : ''}`;
	}

	function isMarked(row: number, column: StatColumn): boolean {
		return refusal?.row === row && refusal.column === column;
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

<div class="calculatrice-statistiques flex min-h-0 flex-1 flex-col gap-2">
	{#if screen === 'summary' && summary !== null}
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
					<StatChart node={summary.bars} />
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
		<!-- La grille -->
		<div
			bind:this={grid}
			class="min-h-20 flex-1 overflow-y-auto rounded-lg border border-border"
			role="group"
			aria-label="Données"
		>
			<table class="w-full text-base tabular-nums">
				<thead class="sticky top-0 z-10 bg-background">
					<tr class="border-b border-border text-left text-sm text-muted-foreground">
						<th scope="col" class="w-10 py-1 pl-2 font-normal"
							><span class="sr-only">Ligne</span></th
						>
						<th scope="col" class="py-1 pl-2 font-normal">Valeur</th>
						<th scope="col" class="py-1 pl-2 font-normal">Effectif</th>
					</tr>
				</thead>
				<tbody>
					{#each rows as row, index (index)}
						<tr class="border-b border-border/60">
							<th scope="row" class="pl-2 text-left text-xs font-normal text-muted-foreground">
								{index + 1}
							</th>
							{#each ['value', 'count'] as const as column (column)}
								{@const current = at.row === index && at.column === column}
								{@const marked = isMarked(index, column)}
								<td class="p-0.5">
									<button
										type="button"
										class="flex h-9 w-full items-center rounded-md px-2 text-left focus-visible:outline-2 focus-visible:outline-ring {current
											? 'bg-primary/10 ring-2 ring-primary'
											: 'hover:bg-muted'} {marked ? 'ring-2 ring-destructive' : ''}"
										aria-current={current ? 'true' : undefined}
										aria-label={cellName(row, index, column, marked)}
										onpointerdown={(event) => event.preventDefault()}
										onclick={() => choose({ row: index, column })}
									>
										{#if shownCell(row[column]).trim() !== ''}
											{@render math(shownCell(row[column]))}
										{:else if column === 'count' && current && simpleList}
											<span class="text-sm text-muted-foreground">1 si vide</span>
										{/if}
									</button>
								</td>
							{/each}
						</tr>
					{/each}
				</tbody>
			</table>
		</div>

		{#if refusal !== null}
			<p class="shrink-0 text-sm text-destructive" role="alert">{refusal.message}</p>
		{:else if notice !== null}
			<p class="shrink-0 text-sm text-destructive" role="status">{notice}</p>
		{/if}

		<!-- La saisie de la case choisie -->
		<div class="calculatrice-saisie shrink-0 space-y-1 border-t border-border pt-2">
			<div class="flex items-center justify-between gap-2">
				<span class="text-sm font-semibold">{cellLabel}</span>
				<span class="flex items-center gap-1">
					{#if touch && keyboardHidden}
						<Button
							variant="outline"
							size="sm"
							class="h-8 text-xs"
							onclick={() => (keyboardHidden = false)}
						>
							<KeyboardIcon class="size-4" aria-hidden="true" />
							Clavier
						</Button>
					{/if}
					<Button
						variant="ghost"
						size="sm"
						class="h-8 text-xs"
						onpointerdown={(event: PointerEvent) => event.preventDefault()}
						onclick={clearAll}>Tout effacer</Button
					>
					<Button
						size="sm"
						class="h-8"
						onpointerdown={(event: PointerEvent) => event.preventDefault()}
						onclick={showSummary}>Résumé</Button
					>
				</span>
			</div>
			<!-- svelte-ignore a11y_no_static_element_interactions -->
			<div
				bind:this={saisie}
				onkeydowncapture={handleKeydown}
				onpointerdown={() => (keyboardHidden = false)}
			>
				<NaturalField
					bind:this={field}
					words={[]}
					history={() => []}
					bind:latex={() => cellOf(at), writeCell}
					onsubmit={() => false}
					label={cellLabel}
					focusOnMount
					mathliveKeyboard={false}
					extraShortcuts={CALCULATOR_SHORTCUTS}
				/>
			</div>
		</div>
		{#if !(touch && keyboardHidden)}
			<CalculatorKeyboard
				{preset}
				{commands}
				app="statistiques"
				mode={touch ? 'full' : 'block'}
				onpress={press}
				onhide={touch ? () => (keyboardHidden = true) : undefined}
			/>
		{/if}
	{/if}
</div>
