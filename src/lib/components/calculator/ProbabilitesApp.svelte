<!--
	L'application Probabilités de la calculatrice (K12a du chantier calculatrice)
	============================================================================

	Décision 19, phase 0 K12 (validée le 2026-12-06) : Binomiale ou Géométrique ;
	les cases n et p (p seul pour la géométrique) donnent d'office la loi :
	E, V, σ, le tableau et les bâtons. La case « Question » prend P(X ⩽ 4),
	P(X = 5), P(X ⩾ 3), P(2 ⩽ X ⩽ 5) ; la case « Seuil » prend 0,95 → le plus
	petit k tel que P(X ⩽ k) ⩾ 0,95.

	« Tableau » (K12b) : la grille Valeur | Probabilité (`CalculatorGrid`, celle
	de Statistiques) ; ↵ pose la ligne `.distribution …` au registre (`runTableLaw`)
	et montre E, V, σ, exactes quand elles le sont, copiables dans une question.
	La case « Question » sous la réponse (K12c) : P(X ⩾ 2), calculée avec la loi ;
	la toucher remplace la grille par la saisie et ses modèles.

	Une case touchée s'écrit dans la saisie de la calculatrice (son `NaturalField`
	et son clavier) ; ↵ la valide. Rien n'est calculé ici : `runLaw` pose la
	ligne `.binomial …` au registre et écrit ses valeurs à 7 chiffres
	(Q-K12-1 (a)). Dans une question, la réponse et le seuil se copient.
-->
<script lang="ts">
	import '#lib/utils/mathlive-styles.ts';
	import { onMount } from 'svelte';
	import { on } from 'svelte/events';
	import ClipboardPaste from '@lucide/svelte/icons/clipboard-paste';
	import { Button } from '#lib/components/ui/button/index.ts';
	import NaturalField from '#lib/components/atelier/NaturalField.svelte';
	import StatChart from '#lib/components/markdown/nodes/StatChart.svelte';
	import CalculatorGrid from './CalculatorGrid.svelte';
	import CalculatorKeyboard from './CalculatorKeyboard.svelte';
	import { calculatorMarkup, withMinusSigns } from '#lib/calculator/markup.ts';
	import { speakLatexInFrench } from '#lib/utils/formula-speech/french.ts';
	import type { CalculsEngine } from '#lib/calculator/calculs.ts';
	import type { NameMemory } from '#lib/calculator/names.ts';
	import {
		LAW_KINDS,
		LAW_LABELS,
		MAX_PROBABILITES_FIELD_LENGTH,
		MAX_TABLE_ROWS,
		runLaw,
		runTableLaw,
		type LawKind,
		type LawLine,
		type ProbabilitesField,
		type ProbabilitesSettings,
		type TableLawOutcome
	} from '#lib/calculator/probabilites.ts';
	import {
		emptyRows,
		type GridPosition,
		type StatColumn,
		type StatRow
	} from '#lib/calculator/statistiques.ts';
	import { CALCULATOR_SHORTCUTS, type KeyAction } from '#lib/calculator/keyboard.ts';
	import { acceptedCommands, type AppId, type Preset } from '#lib/calculator/presets.ts';
	import type { CopyChoice } from '#lib/calculator/question.ts';
	import type { AngleUnit } from '#lib/mathAST/cli/core/angle-unit.ts';

	// Types
	interface Props {
		engine: CalculsEngine;
		preset: Preset;
		/** Les noms de Calculs (K7) : `p` défini là se lit dans une case */
		memory: NameMemory;
		angleUnit: AngleUnit;
		/** Les cases, telles que tapées */
		settings: ProbabilitesSettings;
		onsettings: (settings: ProbabilitesSettings) => void;
		/** Les applications que l'élève voit (une question) */
		apps?: readonly AppId[];
		/** Dans une question : copier une valeur dans la réponse */
		oncopy?: (latex: string) => void;
	}

	let { engine, preset, memory, angleUnit, settings, onsettings, apps, oncopy }: Props = $props();

	// Constantes
	const TOUCH_QUERY = '(pointer: coarse)';
	const FIELD_LABELS: Readonly<Record<ProbabilitesField, string>> = {
		n: 'n',
		p: 'p',
		question: 'Question',
		threshold: 'Seuil'
	};
	/** Les modèles à trous de la question (décision 21) */
	const QUESTION_TEMPLATES: readonly { readonly label: string; readonly latex: string }[] = [
		{ label: 'P(X = ▢)', latex: 'P\\left(X=#0\\right)' },
		{ label: 'P(X ⩽ ▢)', latex: 'P\\left(X\\le#0\\right)' },
		{ label: 'P(X ⩾ ▢)', latex: 'P\\left(X\\ge#0\\right)' },
		{ label: 'P(▢ ⩽ X ⩽ ▢)', latex: 'P\\left(#0\\le X\\le#?\\right)' }
	];
	const COPY_LABELS: Readonly<Record<CopyChoice['kind'], string>> = {
		exact: 'exacte',
		approx: 'approchée',
		decimal: 'décimale'
	};
	const TOO_LONG_NOTICE = 'Cette case est trop longue : elle n’est pas gardée.';
	const TABLE_COLUMNS: Readonly<Record<StatColumn, string>> = {
		value: 'Valeur',
		count: 'Probabilité'
	};

	// Variables
	/** La case qui s'écrit dans la saisie ; `null` : aucune */
	let editing = $state<ProbabilitesField | null>(null);
	let latex = $state('');
	let notice = $state<string | null>(null);
	let field = $state<NaturalField>();
	let touch = $state(false);
	/** La loi de la grille, après ↵ ; `null` : rien de calculé depuis la dernière case */
	let tableOutcome = $state<TableLawOutcome | null>(null);
	let tableAt = $state<GridPosition>({ row: 0, column: 'value' });

	const table = $derived(settings.law === 'tableau');
	const fields = $derived<readonly ProbabilitesField[]>(
		settings.law === 'binomiale'
			? ['n', 'p', 'question', 'threshold']
			: settings.law === 'geometrique'
				? ['p', 'question', 'threshold']
				: []
	);
	const tableRows = $derived(settings.rows ?? emptyRows());
	const tableLaw = $derived(tableOutcome?.kind === 'law' ? tableOutcome : null);
	const tableRefusal = $derived(tableOutcome?.kind === 'refusal' ? tableOutcome : null);
	/** Le refus qui porte sur la case Question, pas sur la grille */
	const tableQuestionRefused = $derived(tableRefusal?.field === 'question');
	const tableMarked = $derived<GridPosition | null>(
		tableRefusal?.row !== undefined && tableRefusal.column !== undefined
			? { row: tableRefusal.row, column: tableRefusal.column }
			: null
	);
	const outcome = $derived(runLaw(settings, { engine, memory, angleUnit }));
	const law = $derived(outcome.kind === 'law' ? outcome : null);
	const refusal = $derived(outcome.kind === 'refusal' ? outcome : null);
	const words = $derived(engine.presetWords[preset]);
	const commands = $derived(acceptedCommands(preset, apps));

	// Fonctions
	function chooseLaw(kind: LawKind) {
		if (kind === settings.law) return;
		// La case n n'est plus là en géométrique (revue de K12a) ; en tableau, la Question seule
		if (editing !== null && ((kind === 'tableau' && editing !== 'question') || editing === 'n')) {
			cancelEditing();
		}
		onsettings({ ...settings, law: kind });
	}

	function startEditing(key: ProbabilitesField) {
		notice = null;
		editing = key;
		latex = settings[key];
	}

	function cancelEditing() {
		editing = null;
		latex = '';
		notice = null;
	}

	/** Une question ou un seuil s'efface (une case vide ne se valide pas dans la saisie). */
	function clearField(key: ProbabilitesField) {
		onsettings({ ...settings, [key]: '' });
		cancelEditing();
		if (key === 'question') refreshTable('');
	}

	/**
	 * La loi de la grille déjà calculée suit la nouvelle question (K12c), même changée
	 * depuis une autre loi : la question est commune aux trois (revue).
	 */
	function refreshTable(question: string) {
		if (tableOutcome !== null) computeTable(question);
	}

	function handleSubmit(typed: string): boolean {
		if (editing === null) return false;
		if (typed.length > MAX_PROBABILITES_FIELD_LENGTH) {
			notice = TOO_LONG_NOTICE;
			return false;
		}
		onsettings({ ...settings, [editing]: typed.trim() });
		if (editing === 'question') refreshTable(typed.trim());
		// La case suivante encore vide (n puis p), sinon la saisie se ferme
		const next = fields.find(
			(key) => key !== editing && (key === 'n' || key === 'p') && settings[key] === ''
		);
		if (next !== undefined && editing !== 'question' && editing !== 'threshold') {
			editing = next;
			latex = '';
		} else {
			cancelEditing();
		}
		return true;
	}

	function setTableRows(rows: readonly StatRow[]) {
		onsettings({ ...settings, rows });
	}

	/** ↵ dans la grille : la loi, ou la case qui ne va pas, marquée et choisie. */
	function computeTable(question = settings.question) {
		const next = runTableLaw(tableRows, { engine, memory, angleUnit }, question);
		tableOutcome = next;
		if (next.kind === 'refusal' && next.row !== undefined && next.column !== undefined) {
			tableAt = { row: next.row, column: next.column };
		}
	}

	function press(action: KeyAction) {
		field?.press(action);
	}

	function spoken(key: ProbabilitesField): string {
		const value = settings[key];
		return value === '' ? 'vide' : speakLatexInFrench(value);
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

{#snippet answerLine(line: LawLine, label: string)}
	<li class="flex flex-wrap items-center justify-between gap-1">
		<span class="text-base">{withMinusSigns(line.text)}</span>
		{#if oncopy !== undefined && line.choices.length > 0}
			<span class="flex gap-1">
				{#each line.choices as choice (choice.kind)}
					<Button
						variant="ghost"
						size="sm"
						class="h-7 gap-1 px-2 text-xs text-muted-foreground"
						aria-label="Copier {label} dans la réponse"
						title="Copier dans la réponse"
						onclick={() => oncopy(choice.latex)}
					>
						<ClipboardPaste class="size-3.5" aria-hidden="true" />
						{choice.label === 'k' ? 'k' : COPY_LABELS[choice.kind]}
					</Button>
				{/each}
			</span>
		{/if}
	</li>
{/snippet}

{#snippet fieldButton(key: ProbabilitesField, marked: boolean)}
	<Button
		variant={editing === key ? 'secondary' : 'outline'}
		size="sm"
		class="h-8 gap-1.5 text-xs {marked ? 'border-destructive' : ''}"
		aria-label="{FIELD_LABELS[key]} : {spoken(key)}, modifier"
		aria-invalid={marked}
		onclick={() => startEditing(key)}
	>
		<span class="text-muted-foreground">{FIELD_LABELS[key]}</span>
		{#if settings[key] !== ''}{@render math(settings[key])}{/if}
	</Button>
{/snippet}

<!-- La saisie : la case choisie -->
{#snippet saisie(key: ProbabilitesField)}
	<div class="calculatrice-saisie shrink-0 space-y-1 border-t border-border pt-2">
		<div class="flex items-center justify-between gap-2">
			<span class="text-sm font-semibold">{FIELD_LABELS[key]} =</span>
			<span class="flex gap-1">
				{#if (key === 'question' || key === 'threshold') && settings[key] !== ''}
					<Button variant="ghost" size="sm" class="h-7 text-xs" onclick={() => clearField(key)}
						>Vider la case</Button
					>
				{/if}
				<Button variant="ghost" size="sm" class="h-7 text-xs" onclick={cancelEditing}
					>Annuler</Button
				>
			</span>
		</div>
		{#if key === 'question'}
			<div class="flex flex-wrap gap-1" role="group" aria-label="Modèles de question">
				{#each QUESTION_TEMPLATES as template (template.label)}
					<Button
						variant="outline"
						size="sm"
						class="h-7 px-2 text-xs"
						onpointerdown={(event: PointerEvent) => event.preventDefault()}
						onclick={() => press({ kind: 'insert', latex: template.latex })}
						>{template.label}</Button
					>
				{/each}
			</div>
		{/if}
		{#if notice !== null}
			<p class="text-sm text-destructive">{notice}</p>
		{/if}
		{#key key}
			<NaturalField
				bind:this={field}
				{words}
				history={() => []}
				bind:latex
				onsubmit={handleSubmit}
				label="{FIELD_LABELS[key]} ="
				focusOnMount
				mathliveKeyboard={false}
				extraShortcuts={CALCULATOR_SHORTCUTS}
			/>
		{/key}
	</div>
	<CalculatorKeyboard {preset} {commands} mode={touch ? 'full' : 'block'} onpress={press} />
{/snippet}

<div class="calculatrice-probabilites flex min-h-0 flex-1 flex-col gap-2">
	<!-- La loi -->
	<div
		class="flex shrink-0 self-start rounded-lg border border-border p-0.5"
		role="group"
		aria-label="Loi"
	>
		{#each LAW_KINDS as kind (kind)}
			<button
				type="button"
				class="rounded-md px-3 py-1 text-sm focus-visible:outline-2 focus-visible:outline-ring {kind ===
				settings.law
					? 'bg-primary text-primary-foreground'
					: 'text-muted-foreground hover:bg-muted'}"
				aria-pressed={kind === settings.law}
				onclick={() => chooseLaw(kind)}
			>
				{LAW_LABELS[kind]}
			</button>
		{/each}
	</div>

	{#if table}
		<!-- La loi de la grille, après ↵ -->
		{#if tableLaw !== null}
			<div class="shrink-0 space-y-1 rounded-lg border border-border p-2" aria-live="polite">
				<p class="font-semibold">{withMinusSigns(tableLaw.sentence)}</p>
				<ul class="space-y-0.5">
					{#each tableLaw.moments as moment (moment.text)}
						{@render answerLine(moment, moment.text.slice(0, 4))}
					{/each}
					{#if tableLaw.answer !== null}
						{@render answerLine(tableLaw.answer, 'la probabilité')}
					{/if}
				</ul>
			</div>
		{:else if tableOutcome === null}
			<p class="shrink-0 text-sm text-muted-foreground">
				Écris chaque valeur et sa probabilité, puis touche Calculer.
			</p>
		{/if}
		<!-- La question, calculée avec la loi (K12c) -->
		<div class="flex shrink-0 flex-wrap items-center gap-1.5" role="group" aria-label="Question">
			{@render fieldButton('question', tableQuestionRefused)}
		</div>
		{#if tableQuestionRefused}
			<p class="shrink-0 text-sm text-destructive">Question : {tableRefusal?.message}</p>
		{/if}
		{#if editing === 'question'}
			{@render saisie('question')}
		{:else}
			<CalculatorGrid
				{preset}
				{commands}
				rows={tableRows}
				onrows={setTableRows}
				columns={TABLE_COLUMNS}
				label="Loi de X"
				maxRows={MAX_TABLE_ROWS}
				submitLabel="Calculer"
				onsubmit={() => computeTable()}
				onedit={() => (tableOutcome = null)}
				bind:at={tableAt}
				marked={tableMarked}
				message={tableQuestionRefused ? null : (tableRefusal?.message ?? null)}
			/>
		{/if}
	{:else}
		<!-- Les cases -->
		<div
			class="flex shrink-0 flex-wrap items-center gap-1.5"
			role="group"
			aria-label="Cases de la loi"
		>
			{#each fields as key (key)}
				{@render fieldButton(key, refusal?.field === key)}
			{/each}
		</div>

		<!-- La loi des cases, ou la case qui ne va pas -->
		<div class="min-h-0 flex-1 space-y-2 overflow-y-auto" aria-live="polite">
			{#if refusal !== null}
				<p class="text-sm text-destructive">
					{refusal.field === undefined ? '' : `${FIELD_LABELS[refusal.field]} : `}{refusal.message}
				</p>
			{:else if law === null}
				<p class="text-sm text-muted-foreground">
					{settings.law === 'binomiale'
						? 'Touche n puis p pour définir la loi B(n ; p).'
						: 'Touche p pour définir la loi G(p).'}
				</p>
			{:else}
				<div class="space-y-1 rounded-lg border border-border p-2">
					<p class="font-semibold">{withMinusSigns(law.sentence)}</p>
					<ul class="space-y-0.5">
						{#each law.moments as moment (moment)}
							<li>{withMinusSigns(moment)}</li>
						{/each}
						{#if law.answer !== null}
							{@render answerLine(law.answer, 'la probabilité')}
						{/if}
						{#if law.threshold !== null}
							{@render answerLine(law.threshold, 'k')}
						{/if}
					</ul>
				</div>
				<!-- Le titre du tableau sur une ligne, quitte à élargir le tableau (V238) -->
				<div class="[&_caption]:whitespace-nowrap">
					<StatChart scene={law.chart} />
				</div>
			{/if}
		</div>

		{#if editing !== null}
			{@render saisie(editing)}
		{/if}
	{/if}
</div>
