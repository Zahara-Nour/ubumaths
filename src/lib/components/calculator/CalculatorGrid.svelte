<!--
	La grille à deux colonnes de la calculatrice
	============================================

	Sortie de l'application Statistiques (K11a, décision 27) au K12b, pour servir
	aussi la loi d'un tableau de Probabilités : « Valeur | Effectif » ou
	« Valeur | Probabilité ». La case choisie s'écrit dans la saisie de la
	calculatrice (son `NaturalField` et son clavier : décimaux, fractions).
	Touches : Ligne suivante, Case → (⇥), Effacer la ligne ; ↵ lance le calcul du
	parent (`onsubmit`). Au clavier : Tab = Case →, Maj + Entrée = Ligne suivante,
	Entrée = le calcul.

	Rien n'est calculé ici : la grille remonte au parent telle que tapée, et le
	parent dit la case à marquer (`marked`) et le refus (`message`).
-->
<script lang="ts">
	import '#lib/utils/mathlive-styles.ts';
	import { onMount, tick } from 'svelte';
	import { on } from 'svelte/events';
	import KeyboardIcon from '@lucide/svelte/icons/keyboard';
	import { Button } from '#lib/components/ui/button/index.ts';
	import NaturalField from '#lib/components/atelier/NaturalField.svelte';
	import CalculatorKeyboard from './CalculatorKeyboard.svelte';
	import { calculatorMarkup } from '#lib/calculator/markup.ts';
	import { speakLatexInFrench } from '#lib/utils/formula-speech/french.ts';
	import {
		clearRow,
		EMPTY_HOLE,
		emptyRows,
		MAX_CELL_LENGTH,
		nextCell,
		nextRow,
		type GridMove,
		type GridPosition,
		type StatColumn,
		type StatRow
	} from '#lib/calculator/statistiques.ts';
	import { CALCULATOR_SHORTCUTS, type KeyAction } from '#lib/calculator/keyboard.ts';
	import type { Preset } from '#lib/calculator/presets.ts';

	// Types
	interface Props {
		preset: Preset;
		/** Les commandes acceptées (Outils du clavier) */
		commands: readonly string[];
		/** La grille, telle que tapée ; vide : une ligne vide */
		rows: readonly StatRow[];
		onrows: (rows: readonly StatRow[]) => void;
		/** Le nom de chaque colonne (« Valeur », « Effectif ») */
		columns: Readonly<Record<StatColumn, string>>;
		/** Le nom de la grille, pour un lecteur d'écran (« Données ») */
		label: string;
		maxRows: number;
		/** Le bouton du calcul (« Résumé », « Calculer ») ; ↵ fait de même */
		submitLabel: string;
		onsubmit: () => void;
		/** Une case a changé, ou le curseur : le résultat du parent n'est plus à jour */
		onedit: () => void;
		/** La case où est le curseur ; le parent y met la case refusée */
		at?: GridPosition;
		/** La case à corriger, et le refus du parent */
		marked?: GridPosition | null;
		message?: string | null;
		/** Dit dans la case Effectif vide où est le curseur (« 1 si vide ») */
		countHint?: string | null;
	}

	let {
		preset,
		commands,
		rows: given,
		onrows,
		columns,
		label,
		maxRows,
		submitLabel,
		onsubmit,
		onedit,
		at = $bindable({ row: 0, column: 'value' }),
		marked = null,
		message = null,
		countHint = null
	}: Props = $props();

	// Constantes
	const TOUCH_QUERY = '(pointer: coarse)';
	const TOO_LONG_NOTICE = 'Cette case est trop longue : elle n’est pas gardée.';

	// Variables
	/** Une touche refusée (lignes au plus, case trop longue) */
	let notice = $state<string | null>(null);
	let field = $state<NaturalField>();
	let touch = $state(false);
	/** Au doigt : ⌄ cache le clavier pour voir la grille, « Clavier » ou une case le rend */
	let keyboardHidden = $state(false);
	let grid = $state<HTMLElement>();
	let saisie = $state<HTMLElement>();

	const rows = $derived(given.length === 0 ? emptyRows() : given);
	const fullNotice = $derived(`${maxRows} lignes au plus.`);
	const cellLabel = $derived(`${columns[at.column]}, ligne ${at.row + 1}`);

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
		onedit();
		onrows(rows.map((row, index) => (index === at.row ? { ...row, [at.column]: latex } : row)));
	}

	function apply(move: GridMove) {
		// « Trop longue » reste dit jusqu'à la prochaine saisie gardée (revue)
		if (move.full) notice = fullNotice;
		else if (notice === fullNotice) notice = null;
		if (move.rows !== rows) onrows(move.rows);
		at = move.at;
		onedit();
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

	/** ↵ : la saisie gardée, puis le calcul du parent. */
	function submit() {
		commitField();
		onsubmit();
	}

	function clearAll() {
		apply({ rows: emptyRows(), at: { row: 0, column: 'value' } });
	}

	function press(action: KeyAction) {
		if (action.kind === 'submit') return submit();
		if (action.kind === 'grid') {
			commitField();
			if (action.move === 'next-cell') apply(nextCell(rows, at, maxRows));
			else if (action.move === 'next-row') apply(nextRow(rows, at, maxRows));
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
			submit();
		}
	}

	/** Une case telle qu'affichée : un trou de modèle laissé vide n'y paraît pas. */
	function shownCell(latex: string): string {
		return latex.replace(EMPTY_HOLE, '');
	}

	/** Ce qu'un lecteur d'écran dit d'une case : sa place, puis son contenu. */
	function cellName(row: StatRow, index: number, column: StatColumn, isMarked: boolean): string {
		const content = shownCell(row[column]);
		const said = content.trim() === '' ? ', vide' : ` : ${speakLatexInFrench(content)}`;
		return `${columns[column]}, ligne ${index + 1}${said}${isMarked ? ', à corriger' : ''}`;
	}

	function isMarked(row: number, column: StatColumn): boolean {
		return marked?.row === row && marked.column === column;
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

<!-- La grille -->
<div
	bind:this={grid}
	class="min-h-20 flex-1 overflow-y-auto rounded-lg border border-border"
	role="group"
	aria-label={label}
>
	<table class="w-full text-base tabular-nums">
		<thead class="sticky top-0 z-10 bg-background">
			<tr class="border-b border-border text-left text-sm text-muted-foreground">
				<th scope="col" class="w-10 py-1 pl-2 font-normal"><span class="sr-only">Ligne</span></th>
				<th scope="col" class="py-1 pl-2 font-normal">{columns.value}</th>
				<th scope="col" class="py-1 pl-2 font-normal">{columns.count}</th>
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
						{@const cellMarked = isMarked(index, column)}
						<td class="p-0.5">
							<button
								type="button"
								class="flex h-9 w-full items-center rounded-md px-2 text-left focus-visible:outline-2 focus-visible:outline-ring {current
									? 'bg-primary/10 ring-2 ring-primary'
									: 'hover:bg-muted'} {cellMarked ? 'ring-2 ring-destructive' : ''}"
								aria-current={current ? 'true' : undefined}
								aria-label={cellName(row, index, column, cellMarked)}
								onpointerdown={(event) => event.preventDefault()}
								onclick={() => choose({ row: index, column })}
							>
								{#if shownCell(row[column]).trim() !== ''}
									{@render math(shownCell(row[column]))}
								{:else if column === 'count' && current && countHint !== null}
									<span class="text-sm text-muted-foreground">{countHint}</span>
								{/if}
							</button>
						</td>
					{/each}
				</tr>
			{/each}
		</tbody>
	</table>
</div>

{#if message !== null}
	<p class="shrink-0 text-sm text-destructive" role="alert">{message}</p>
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
				onclick={submit}>{submitLabel}</Button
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
	<!-- Les touches de grille sont celles de Statistiques -->
	<CalculatorKeyboard
		{preset}
		{commands}
		app="statistiques"
		mode={touch ? 'full' : 'block'}
		onpress={press}
		onhide={touch ? () => (keyboardHidden = true) : undefined}
	/>
{/if}
