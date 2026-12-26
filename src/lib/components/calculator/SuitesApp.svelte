<!--
	L'application Suites de la calculatrice (K10a du chantier calculatrice)
	=====================================================================

	En haut, les suites de la mémoire (Q-K10-2 (a) : celles de Calculs), chacune
	avec sa couleur, un œil pour la cacher et « Modifier » ; « + Suite » prend
	la lettre libre parmi u, v, w (trois suites au plus, Q-K10-7 (a)).

	Définir une suite : « Par récurrence » (premier terme u₀ ou u₁) ou « Par
	formule », puis la saisie demande la relation, puis le premier terme. La
	suite se range par la ligne de Calculs (`suites.ts`) : mêmes refus, premier
	terme obligatoire (Q-K10-3), « Remplacer u ? » (décision 32).

	Deux onglets, « Tableau » et « Nuage » : le tableau des termes du registre,
	une colonne par suite dont l'œil est ouvert, cases Début / Fin (pas 1) ; le
	nuage reprend ses cases (n ; u(n)). Pas de limite ni de sens de variation
	automatiques (décision 18). Dans une question, un terme touché se copie.

	Sous le tableau (K10b) : la case Seuil (une condition sur u(n), le premier
	rang n où elle est vraie) et la case Somme (une suite, ses rangs De / À),
	calculées par les lignes `seuil …` et `somme …` de Calculs.
-->
<script lang="ts">
	import '#lib/utils/mathlive-styles.ts';
	import { onMount } from 'svelte';
	import { on } from 'svelte/events';
	import EyeIcon from '@lucide/svelte/icons/eye';
	import EyeOffIcon from '@lucide/svelte/icons/eye-off';
	import PlusIcon from '@lucide/svelte/icons/plus';
	import ScanIcon from '@lucide/svelte/icons/scan';
	import ClipboardPaste from '@lucide/svelte/icons/clipboard-paste';
	import { Button } from '#lib/components/ui/button/index.ts';
	import NaturalField from '#lib/components/atelier/NaturalField.svelte';
	import GraphSVG from '#lib/components/grapheur/GraphSVG.svelte';
	import CalculatorKeyboard from './CalculatorKeyboard.svelte';
	import { GrapheurStore } from '#lib/stores/grapheur.svelte.ts';
	import { provideGrapheurStore } from '#lib/stores/grapheur-context.ts';
	import { CURVE_COLORS, curveColorValue } from '#lib/grapheur/colors.ts';
	import type { CoordinateTransformer } from '#lib/grapheur/viewport.ts';
	import { answerText, calculatorMarkup } from '#lib/calculator/markup.ts';
	import type { CalculsEngine } from '#lib/calculator/calculs.ts';
	import {
		cloudsOf,
		cloudViewport,
		defineSequence,
		draftOf,
		emptyDraft,
		nextSequenceName,
		runSequenceTable,
		runSum,
		runThreshold,
		sequencesOf,
		sumBoundsShown,
		withFirstTerm,
		type RankBounds,
		type SequenceDraft,
		type SequenceToolOutcome
	} from '#lib/calculator/suites.ts';
	import { savedNamesOf, type NameMemory } from '#lib/calculator/names.ts';
	import { CALCULATOR_SHORTCUTS, type KeyAction } from '#lib/calculator/keyboard.ts';
	import { acceptedCommands, type AppId, type Preset } from '#lib/calculator/presets.ts';
	import type { CopyChoice } from '#lib/calculator/question.ts';
	import type { TableOutcome, TableRow } from '#lib/calculator/tableau.ts';
	import { speakLatexInFrench } from '#lib/utils/formula-speech/french.ts';
	import type { AngleUnit } from '#lib/mathAST/cli/core/angle-unit.ts';

	// Types
	interface Props {
		engine: CalculsEngine;
		preset: Preset;
		/** Les noms de cette calculatrice (K7), partagés avec Calculs */
		memory: NameMemory;
		/** La mémoire a changé : ses lignes, à garder (page publique) */
		onnames?: (saved: string[]) => void;
		angleUnit: AngleUnit;
		/** Les applications d'une question (la ligne de Calculs les lit) */
		apps?: readonly AppId[];
		/** Dans une question : copier une valeur dans la réponse */
		oncopy?: (latex: string) => void;
	}

	/**
	 * Ce que la saisie attend : la relation (ou la formule), le premier terme, une
	 * borne du tableau, la condition du seuil, un rang de la somme.
	 */
	type Input =
		| { readonly kind: 'formula' }
		| { readonly kind: 'first-term' }
		| { readonly kind: 'bound'; readonly key: keyof RankBounds }
		| { readonly kind: 'threshold' }
		| { readonly kind: 'sum-bound'; readonly key: keyof RankBounds };

	let { engine, preset, memory, onnames, angleUnit, apps, oncopy }: Props = $props();

	// Constantes
	const TOUCH_QUERY = '(pointer: coarse)';
	const BOUND_LABELS: Readonly<Record<keyof RankBounds, string>> = { from: 'Début', to: 'Fin' };
	const SUM_LABELS: Readonly<Record<keyof RankBounds, string>> = { from: 'De', to: 'À' };
	const BOUND_KEYS = ['from', 'to'] as const;
	const COPY_LABELS: Readonly<Record<CopyChoice['kind'], string>> = {
		exact: 'exacte',
		approx: 'approchée',
		decimal: 'décimale'
	};

	// Variables
	const store = provideGrapheurStore(new GrapheurStore());
	/** Change à chaque geste de la mémoire : la liste se relit */
	let version = $state(0);
	let hidden = $state<readonly string[]>([]);
	/** La suite en cours de définition (ses cases), ou `null` */
	let draft = $state<SequenceDraft | null>(null);
	let input = $state<Input | null>(null);
	let latex = $state('');
	let message = $state<string | null>(null);
	/** Décision 32 : la saisie attend « Remplacer u » ou « Annuler » */
	let confirming = $state<{ name: string; current: string } | null>(null);
	let field = $state<NaturalField>();
	let touch = $state(false);
	let view = $state<'tableau' | 'nuage'>('tableau');
	/** Les cases Début / Fin (LaTeX), vides = défaut */
	let bounds = $state<RankBounds>({ from: '', to: '' });
	/** La condition de la case Seuil (LaTeX), vide = rien à chercher */
	let threshold = $state('');
	/** La suite de la case Somme, `null` = la première de la liste */
	let sumName = $state<string | null>(null);
	/** Les rangs De / À de la somme (LaTeX), vides = défaut */
	let sumBounds = $state<RankBounds>({ from: '', to: '' });
	/** Le terme touché, à copier : sa suite et son rang */
	let picked = $state<{ name: string; n: string } | null>(null);
	/** Le point du nuage sous la souris ou le doigt (V242) : sa bulle suit le dessin */
	let hovered = $state<{ name: string; n: number; value: number } | null>(null);
	/** Le dernier tableau sans refus : il reste affiché sous un refus */
	let lastTable: Extract<TableOutcome, { kind: 'table' }> | null = null;

	const sequences = $derived.by(() => {
		void version;
		return sequencesOf(memory);
	});
	const nextName = $derived.by(() => {
		void version;
		return nextSequenceName(memory);
	});
	const words = $derived(engine.presetWords[preset]);
	const commands = $derived(
		acceptedCommands(preset, apps).filter((french) => words.some((word) => word.french === french))
	);
	const visibleNames = $derived(
		sequences.filter((entry) => !hidden.includes(entry.name)).map((entry) => entry.name)
	);
	const table = $derived.by((): TableOutcome => {
		void version;
		return runSequenceTable(visibleNames, bounds, { engine, memory, angleUnit });
	});
	/** Le tableau montré : le dernier sans refus, le refus dit au-dessus */
	const shownTable = $derived.by(() => {
		if (table.kind === 'table') lastTable = table;
		if (table.kind === 'empty') return null;
		return lastTable;
	});
	const tableRefusal = $derived(table.kind === 'refusal' ? table.message : null);
	const toolSettings = $derived({ engine, memory, angleUnit, preset, ...(apps && { apps }) });
	const thresholdOutcome = $derived.by((): SequenceToolOutcome => {
		void version;
		return runThreshold(threshold, toolSettings);
	});
	/** La suite sommée : celle choisie si elle existe encore, sinon la première */
	const sumTarget = $derived(
		sequences.find((entry) => entry.name === sumName)?.name ?? sequences[0]?.name ?? null
	);
	const sumOutcome = $derived.by((): SequenceToolOutcome => {
		void version;
		return runSum(sumTarget === null ? null : { name: sumTarget, bounds: sumBounds }, toolSettings);
	});
	const sumShownBounds = $derived.by((): RankBounds => {
		void version;
		return sumBoundsShown(sumTarget === null ? null : { name: sumTarget, bounds: sumBounds }, {
			engine,
			memory,
			angleUnit
		});
	});
	const clouds = $derived(cloudsOf(table));
	/** Ce que le lecteur d'écran entend à chaque recalcul : une phrase, pas 200 lignes */
	const tableStatus = $derived.by(() => {
		if (table.kind !== 'table') return tableRefusal ?? '';
		const rows = table.rows.length;
		return `Termes de ${table.columns.join(', ')} : ${rows} ligne${rows > 1 ? 's' : ''}.`;
	});
	const pickedTerm = $derived(
		picked === null ? null : termOf(picked.name, (row) => row.x === picked?.n)
	);
	/** La bulle du point survolé (V242) : « n = 3 ; u(3) = 7 » */
	const hoveredTerm = $derived.by(() => {
		if (hovered === null) return null;
		const { name, n, value } = hovered;
		const term = termOf(name, (row) => Number(row.x) === n);
		if (term === null) return null;
		return {
			latex: `n = ${term.x}\\ ;\\ ${term.latex}`,
			spoken: `n = ${term.x} ; ${name}(${term.x}) = ${speakLatexInFrench(term.image.exact)}`,
			n,
			value
		};
	});
	/** Ce que la saisie remplit : le tableau, le seuil, la somme ou la suite. */
	const inputTitle = $derived.by(() => {
		if (input?.kind === 'bound') return 'Tableau :';
		if (input?.kind === 'threshold') return 'Seuil :';
		if (input?.kind === 'sum-bound') return 'Somme :';
		return draft === null ? '' : `Suite ${draft.name} :`;
	});
	const prompt = $derived.by(() => {
		if (input?.kind === 'bound') return `${BOUND_LABELS[input.key]} =`;
		if (input?.kind === 'sum-bound') return `${SUM_LABELS[input.key]} =`;
		if (input?.kind === 'threshold') return 'le premier n tel que';
		if (input === null || draft === null) return '';
		if (input.kind === 'first-term') return `${draft.name}(${draft.firstIndex}) =`;
		return draft.mode === 'explicit' ? `${draft.name}(n) =` : `${draft.name}(n+1) =`;
	});

	// Fonctions
	/** Le terme de `name` à la ligne choisie : `u\left(3\right) = 7`, son image et son rang écrit. */
	function termOf(name: string, isRow: (row: TableRow) => boolean) {
		if (table.kind !== 'table') return null;
		const column = table.columns.indexOf(name);
		const row = table.rows.find(isRow);
		const image = column === -1 ? undefined : row?.images[column];
		if (row === undefined || image === undefined || image.kind !== 'value') return null;
		const head = `${name}\\left(${row.x}\\right)`;
		const approx =
			image.approx === undefined
				? ''
				: ` ${image.relation === '=' ? '=' : '\\approx'} ${image.approx}`;
		// Un terme sans écriture exacte s'écrit déjà `\approx 1,4142`
		const sign = image.exact.startsWith('\\approx') ? '' : '= ';
		return { latex: `${head} ${sign}${image.exact}${approx}`, image, x: row.x };
	}

	function colorOf(name: string): string {
		const index = sequences.findIndex((entry) => entry.name === name);
		return index === -1
			? 'currentColor'
			: curveColorValue(CURVE_COLORS[index % CURVE_COLORS.length]);
	}

	function namesChanged() {
		version += 1;
		onnames?.(savedNamesOf(memory));
	}

	/** « + Suite » ou « Modifier u » : les cases de la suite, puis la saisie de sa relation. */
	function startDefinition(name: string) {
		confirming = null;
		message = null;
		picked = null;
		draft = draftOf(memory, name) ?? emptyDraft(name);
		input = { kind: 'formula' };
		latex = draft.formula;
	}

	function setMode(mode: SequenceDraft['mode']) {
		if (draft === null) return;
		// Ce qui est déjà tapé dans la case de la relation reste
		const formula = input?.kind === 'formula' ? latex : draft.formula;
		draft = { ...draft, mode, formula };
		confirming = null;
		message = null;
		input = { kind: 'formula' };
		latex = draft.formula;
	}

	function setFirstIndex(firstIndex: 0 | 1) {
		if (draft === null) return;
		draft = { ...draft, firstIndex };
		confirming = null;
	}

	function toggleHidden(name: string) {
		hidden = hidden.includes(name) ? hidden.filter((other) => other !== name) : [...hidden, name];
		picked = null;
	}

	function cancelInput() {
		input = null;
		draft = null;
		confirming = null;
		message = null;
		latex = '';
	}

	function showView(next: 'tableau' | 'nuage') {
		view = next;
		picked = null;
		hovered = null;
		if (input?.kind === 'bound' || input?.kind === 'threshold' || input?.kind === 'sum-bound') {
			cancelInput();
		}
	}

	/** La case Seuil : la saisie demande la condition, avec ce qui y est déjà tapé. */
	function startThreshold() {
		message = null;
		confirming = null;
		draft = null;
		picked = null;
		input = { kind: 'threshold' };
		latex = threshold;
	}

	/** Un rang De / À de la somme : la saisie le demande. */
	function startSumBound(key: keyof RankBounds) {
		message = null;
		confirming = null;
		draft = null;
		picked = null;
		input = { kind: 'sum-bound', key };
		latex = sumBounds[key];
	}

	/** Une case Début / Fin : la saisie la demande, avec ce qui y est déjà tapé. */
	function startBound(key: keyof RankBounds) {
		message = null;
		confirming = null;
		draft = null;
		picked = null;
		input = { kind: 'bound', key };
		latex = bounds[key];
	}

	function boundShown(key: keyof RankBounds): string {
		if (bounds[key] !== '') return bounds[key];
		return shownTable !== null ? shownTable.bounds[key] : '';
	}

	function handleSubmit(typed: string): boolean {
		if (input === null) return false;
		if (input.kind === 'bound') {
			bounds = { ...bounds, [input.key]: typed.trim() };
			input = null;
			return true;
		}
		if (input.kind === 'sum-bound') {
			sumBounds = { ...sumBounds, [input.key]: typed.trim() };
			input = null;
			return true;
		}
		if (input.kind === 'threshold') {
			// La virgule du clavier de l'ordinateur (`0,01`) s'écrit comme celle du pavé (`0{,}01`)
			threshold = typed.trim().replace(/(\d),(?=\d)/g, '$1{,}');
			input = null;
			return true;
		}
		if (draft === null) return false;
		if (input.kind === 'formula') {
			// « 2v(n) avec v(0) = 2 » : le premier terme est déjà là (V230)
			const complete = withFirstTerm(draft, typed);
			if (complete !== null) {
				draft = complete;
				return save(false);
			}
			draft = { ...draft, formula: typed };
			if (draft.mode === 'recurrence') {
				input = { kind: 'first-term' };
				latex = draft.firstTerm;
				return false;
			}
		} else {
			draft = { ...draft, firstTerm: typed };
		}
		return save(false);
	}

	/** La suite rangée, la question « Remplacer u ? », ou le refus sous la saisie. */
	function save(replace: boolean): boolean {
		if (draft === null) return false;
		const defined = defineSequence(draft, { engine, memory, angleUnit, preset, apps, replace });
		if (defined.kind === 'confirm') {
			confirming = { name: defined.name, current: defined.current };
			return false;
		}
		if (defined.kind === 'refusal') {
			message = defined.message;
			return false;
		}
		const name = draft.name;
		cancelInput();
		hidden = hidden.filter((other) => other !== name);
		namesChanged();
		return true;
	}

	function press(action: KeyAction) {
		field?.press(action);
	}

	function fit() {
		const viewport = cloudViewport(clouds);
		if (viewport === null) message = 'Aucun terme à cadrer.';
		else store.setViewport(viewport);
	}

	onMount(() => {
		const touchQuery = window.matchMedia(TOUCH_QUERY);
		const read = () => (touch = touchQuery.matches);
		read();
		return on(touchQuery, 'change', read);
	});

	// Le nuage se cadre sur ses points à chaque tableau neuf (« Ajuster » au départ, K10-N4)
	$effect(() => {
		if (view !== 'nuage') return;
		const viewport = cloudViewport(clouds);
		if (viewport !== null) store.setViewport(viewport);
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

{#snippet toolAnswer(outcome: SequenceToolOutcome, label: string)}
	{#if outcome.kind === 'refusal'}
		<span class="text-xs text-destructive" role="status">{outcome.message}</span>
	{:else if outcome.kind === 'answer'}
		<span class="flex flex-wrap items-baseline gap-x-1.5" role="status" aria-label={label}>
			{#if outcome.text !== undefined}
				<span>{answerText(outcome.text)}</span>
			{:else}
				{#if outcome.exact !== undefined}{@render math(outcome.exact)}{/if}
				{#if outcome.approx !== undefined}
					<span class={outcome.exact === undefined ? '' : 'text-muted-foreground'}>
						{@render math(`${outcome.relation === '≈' ? '\\approx' : '='} ${outcome.approx}`)}
					</span>
				{/if}
			{/if}
		</span>
	{/if}
{/snippet}

{#snippet points(transformer: CoordinateTransformer)}
	{#each clouds as cloud (cloud.name)}
		{@const color = colorOf(cloud.name)}
		{#each cloud.points as point (point.n)}
			{@const at = transformer.mathToSvg(point.n, point.value)}
			<circle
				cx={at.x}
				cy={at.y}
				r="4"
				style:fill={color}
				stroke="white"
				stroke-width="1.5"
				class="calculatrice-terme"
				aria-hidden="true"
			/>
			<!-- La cible du survol, plus large que le point (V242) -->
			<circle
				cx={at.x}
				cy={at.y}
				r="10"
				fill="transparent"
				class="calculatrice-terme-cible"
				aria-hidden="true"
				onpointerenter={() => (hovered = { name: cloud.name, n: point.n, value: point.value })}
				onpointerdown={() => (hovered = { name: cloud.name, n: point.n, value: point.value })}
				onpointerleave={(event) => {
					// Au doigt, la bulle reste jusqu'au point suivant
					if (event.pointerType === 'mouse') hovered = null;
				}}
			/>
		{/each}
	{/each}
	{#if hoveredTerm !== null}
		<!-- La bulle DANS le dessin : elle suit le point au glisser, au zoom, au redimensionnement -->
		{@const at = transformer.mathToSvg(hoveredTerm.n, hoveredTerm.value)}
		<foreignObject
			x={at.x - 150}
			y={at.y - 52}
			width="300"
			height="42"
			class="pointer-events-none overflow-visible"
		>
			<div class="flex h-full items-end justify-center">
				<div
					class="calculatrice-bulle rounded-md border border-border bg-background px-2 py-1 text-sm whitespace-nowrap shadow"
				>
					{@render math(hoveredTerm.latex)}
				</div>
			</div>
		</foreignObject>
	{/if}
{/snippet}

<div class="calculatrice-suites flex min-h-0 flex-1 flex-col gap-2">
	<!-- Les suites de la mémoire -->
	<div class="flex shrink-0 flex-wrap items-center gap-1.5" role="group" aria-label="Suites">
		{#each sequences as entry (entry.name)}
			{@const isHidden = hidden.includes(entry.name)}
			<span class="flex items-center rounded-full border border-border bg-muted/40">
				<span
					class="flex items-center gap-1.5 py-0.5 pr-1 pl-2.5 text-sm {isHidden
						? 'opacity-50'
						: ''}"
				>
					<span class="size-2.5 shrink-0 rounded-full" style:background={colorOf(entry.name)}
					></span>
					{@render math(entry.latex)}
				</span>
				<button
					type="button"
					class="flex size-7 items-center justify-center text-muted-foreground hover:bg-muted hover:text-foreground focus-visible:outline-2 focus-visible:outline-ring"
					aria-label="{isHidden ? 'Montrer' : 'Cacher'} les termes de {entry.name}"
					aria-pressed={isHidden}
					onclick={() => toggleHidden(entry.name)}
				>
					{#if isHidden}
						<EyeOffIcon class="size-3.5" aria-hidden="true" />
					{:else}
						<EyeIcon class="size-3.5" aria-hidden="true" />
					{/if}
				</button>
				<button
					type="button"
					class="rounded-r-full px-2 py-0.5 text-xs text-muted-foreground hover:bg-muted hover:text-foreground focus-visible:outline-2 focus-visible:outline-ring"
					aria-label="Modifier {entry.name}"
					onclick={() => startDefinition(entry.name)}>Modifier</button
				>
			</span>
		{/each}
		<Button
			variant="outline"
			size="sm"
			class="h-8 gap-1 text-xs"
			disabled={nextName === null}
			title={nextName === null ? 'Trois suites au plus : modifie-en une.' : undefined}
			onclick={() => nextName !== null && startDefinition(nextName)}
		>
			<PlusIcon class="size-3.5" aria-hidden="true" />
			Suite
		</Button>
	</div>

	<!-- Tableau ou nuage (Q-K10-7 (a)) -->
	<div class="flex shrink-0 flex-wrap items-center gap-1" role="group" aria-label="Vue">
		{#each [{ id: 'tableau', label: 'Tableau' }, { id: 'nuage', label: 'Nuage' }] as const as tab (tab.id)}
			<Button
				variant={view === tab.id ? 'secondary' : 'ghost'}
				size="sm"
				class="h-8"
				aria-pressed={view === tab.id}
				onclick={() => showView(tab.id)}>{tab.label}</Button
			>
		{/each}
		<span class="ml-auto flex gap-1.5" role="group" aria-label="Rangs du tableau">
			{#each BOUND_KEYS as key (key)}
				<Button
					variant={input?.kind === 'bound' && input.key === key ? 'secondary' : 'outline'}
					size="sm"
					class="h-8 gap-1.5 text-xs"
					aria-label="{BOUND_LABELS[key]}{boundShown(key) === ''
						? ''
						: ` ${boundShown(key)}`} : modifier"
					onclick={() => startBound(key)}
				>
					<span class="text-muted-foreground">{BOUND_LABELS[key]}</span>
					{#if boundShown(key) !== ''}{@render math(boundShown(key))}{/if}
				</Button>
			{/each}
		</span>
	</div>

	<p class="sr-only" aria-live="polite">{tableStatus}</p>
	{#if tableRefusal !== null && sequences.length > 0}
		<p class="shrink-0 text-sm text-destructive">{tableRefusal}</p>
	{/if}

	{#if view === 'tableau'}
		<!-- Le tableau des termes -->
		<div class="calculatrice-tableau min-h-0 flex-1 overflow-auto rounded-lg border border-border">
			{#if sequences.length === 0}
				<p class="p-4 text-center text-muted-foreground">
					Touche « + Suite » pour calculer les termes d’une suite.
				</p>
			{:else if table.kind === 'empty'}
				<p class="p-4 text-center text-muted-foreground">
					Ouvre l’œil d’une suite pour voir ses termes.
				</p>
			{:else if shownTable !== null}
				{@const shown = shownTable}
				<table class="w-full table-fixed border-collapse text-center">
					<thead class="sticky top-0 z-10 bg-muted">
						<tr>
							<th scope="col" class="border-b border-border px-2 py-1 font-semibold">
								{@render math('n')}
							</th>
							{#each shown.columns as name (name)}
								<th scope="col" class="border-b border-l border-border px-2 py-1 font-semibold">
									{@render math(`${name}\\left(n\\right)`)}
								</th>
							{/each}
						</tr>
					</thead>
					<tbody>
						{#each shown.rows as row (row.x)}
							<tr class="border-b border-border last:border-b-0">
								<th scope="row" class="bg-muted/40 px-2 py-1 font-normal">
									{@render math(row.x)}
								</th>
								{#each row.images as image, column (column)}
									<td class="border-l border-border p-0">
										{#if image.kind === 'missing'}
											<span class="block px-2 py-1">
												—
												<span class="block text-xs text-muted-foreground">{image.reason}</span>
											</span>
										{:else}
											{@const name = shown.columns[column]}
											{@const isPicked = picked?.name === name && picked.n === row.x}
											{#snippet value()}
												{@render math(image.exact)}
												{#if image.approx !== undefined}
													<span class="block text-xs text-muted-foreground">
														{@render math(
															`${image.relation === '=' ? '=' : '\\approx'} ${image.approx}`
														)}
													</span>
												{/if}
											{/snippet}
											{#if oncopy !== undefined}
												<button
													type="button"
													class="block w-full px-2 py-1 hover:bg-muted focus-visible:outline-2 focus-visible:outline-ring {isPicked
														? 'bg-primary/10'
														: ''}"
													aria-pressed={isPicked}
													aria-label="{name} de {row.x} : {speakLatexInFrench(
														image.exact
													)}, choisir pour copier"
													onclick={() => (picked = isPicked ? null : { name, n: row.x })}
												>
													{@render value()}
												</button>
											{:else}
												<span class="block px-2 py-1">{@render value()}</span>
											{/if}
										{/if}
									</td>
								{/each}
							</tr>
						{/each}
					</tbody>
				</table>
			{/if}
		</div>
		{#if pickedTerm !== null && oncopy !== undefined && input === null}
			<div
				class="flex shrink-0 flex-wrap items-center justify-between gap-1 rounded-lg border border-border p-2"
			>
				<span class="text-lg">
					{@render math(pickedTerm.latex)}
				</span>
				<span class="flex gap-1">
					{#each pickedTerm.image.choices as choice (choice.kind)}
						<Button
							variant="ghost"
							size="sm"
							class="h-7 gap-1 px-2 text-xs text-muted-foreground"
							aria-label="Copier la valeur {COPY_LABELS[choice.kind]} dans la réponse"
							title="Copier dans la réponse"
							onclick={() => oncopy(choice.latex)}
						>
							<ClipboardPaste class="size-3.5" aria-hidden="true" />
							{COPY_LABELS[choice.kind]}
						</Button>
					{/each}
				</span>
			</div>
		{/if}
		{#if sequences.length > 0}
			<!-- Seuil et somme (K10b, Q-K10-5 (a), Q-K10-6 (a)) -->
			<div
				class="calculatrice-outils shrink-0 space-y-1 rounded-lg border border-border p-2 text-sm"
				role="group"
				aria-label="Seuil et somme"
			>
				<div class="flex flex-wrap items-center gap-1.5">
					<span class="w-14 shrink-0 text-xs text-muted-foreground">Seuil</span>
					<Button
						variant={input?.kind === 'threshold' ? 'secondary' : 'outline'}
						size="sm"
						class="h-8 gap-1.5 text-xs"
						aria-label={threshold === ''
							? 'Seuil : taper une condition'
							: `Seuil, condition ${speakLatexInFrench(threshold)} : modifier`}
						onclick={startThreshold}
					>
						{#if threshold === ''}
							<span class="text-muted-foreground">Condition</span>
						{:else}
							{@render math(threshold)}
						{/if}
					</Button>
					{@render toolAnswer(thresholdOutcome, 'Seuil')}
				</div>
				{#if thresholdOutcome.kind === 'answer' && thresholdOutcome.note !== undefined}
					<span class="block pl-15.5 text-xs text-muted-foreground"
						>{answerText(thresholdOutcome.note)}</span
					>
				{/if}
				<div class="flex flex-wrap items-center gap-1.5">
					<span class="w-14 shrink-0 text-xs text-muted-foreground">Somme</span>
					{#if sequences.length > 1}
						<span class="flex gap-0.5" role="group" aria-label="Suite sommée">
							{#each sequences as entry (entry.name)}
								<Button
									variant={sumTarget === entry.name ? 'secondary' : 'ghost'}
									size="sm"
									class="h-8 px-2"
									aria-pressed={sumTarget === entry.name}
									aria-label="Sommer les termes de {entry.name}"
									onclick={() => (sumName = entry.name)}>{@render math(entry.name)}</Button
								>
							{/each}
						</span>
					{:else if sumTarget !== null}
						{@render math(sumTarget)}
					{/if}
					{#each BOUND_KEYS as key (key)}
						<Button
							variant={input?.kind === 'sum-bound' && input.key === key ? 'secondary' : 'outline'}
							size="sm"
							class="h-8 gap-1.5 text-xs"
							aria-label="Somme, {SUM_LABELS[key]} {sumShownBounds[key]} : modifier"
							onclick={() => startSumBound(key)}
						>
							<span class="text-muted-foreground">{SUM_LABELS[key]}</span>
							{#if sumShownBounds[key] !== ''}{@render math(sumShownBounds[key])}{/if}
						</Button>
					{/each}
					{@render toolAnswer(sumOutcome, 'Somme')}
				</div>
			</div>
		{/if}
	{:else}
		<!-- Le nuage des termes : les cases du tableau -->
		<div class="relative min-h-0 flex-1 overflow-hidden rounded-lg border border-border">
			{#if sequences.length === 0}
				<p class="absolute inset-x-0 top-1/3 z-10 px-4 text-center text-muted-foreground">
					Touche « + Suite » pour placer les termes d’une suite.
				</p>
			{/if}
			<div class="calculatrice-nuage h-full">
				<GraphSVG analysisMarks={false} overlay={points} xName="n" />
			</div>
			<!-- Le dessin est masqué aux lecteurs d'écran : la bulle y est dite ici -->
			<p class="sr-only" role="status">{hoveredTerm?.spoken ?? ''}</p>
			<div class="absolute top-1 right-1 flex gap-1">
				<Button
					variant="outline"
					size="sm"
					class="h-8 gap-1 bg-background px-2 text-xs"
					onclick={fit}
				>
					<ScanIcon class="size-4" aria-hidden="true" />
					Ajuster
				</Button>
			</div>
		</div>
	{/if}

	{#if message !== null && input === null}
		<p class="shrink-0 text-sm text-destructive">{message}</p>
	{/if}

	<!-- La saisie : la relation, le premier terme, ou une borne du tableau -->
	{#if input !== null}
		<div class="calculatrice-saisie shrink-0 space-y-1 border-t border-border pt-2">
			<div class="flex flex-wrap items-center justify-between gap-2">
				<span class="text-sm font-semibold">
					{`${inputTitle} ${prompt}`.trim()}
				</span>
				<span class="flex gap-1">
					{#if input.kind === 'bound'}
						{@const key = input.key}
						<!-- Une case vide ne se valide pas (NaturalField) : le défaut revient ici -->
						<Button
							variant="ghost"
							size="sm"
							class="h-7 text-xs"
							onclick={() => {
								bounds = { ...bounds, [key]: '' };
								cancelInput();
							}}>Par défaut</Button
						>
					{:else if input.kind === 'sum-bound'}
						{@const key = input.key}
						<Button
							variant="ghost"
							size="sm"
							class="h-7 text-xs"
							onclick={() => {
								sumBounds = { ...sumBounds, [key]: '' };
								cancelInput();
							}}>Par défaut</Button
						>
					{:else if input.kind === 'threshold' && threshold !== ''}
						<Button
							variant="ghost"
							size="sm"
							class="h-7 text-xs"
							onclick={() => {
								threshold = '';
								cancelInput();
							}}>Effacer</Button
						>
					{/if}
					<Button variant="ghost" size="sm" class="h-7 text-xs" onclick={cancelInput}
						>Annuler</Button
					>
				</span>
			</div>
			{#if draft !== null}
				{@const current = draft}
				<div class="flex flex-wrap items-center gap-1.5" role="group" aria-label="Mode">
					{#each [{ id: 'recurrence', label: 'Par récurrence' }, { id: 'explicit', label: 'Par formule' }] as const as mode (mode.id)}
						<Button
							variant={current.mode === mode.id ? 'secondary' : 'outline'}
							size="sm"
							class="h-7 text-xs"
							aria-pressed={current.mode === mode.id}
							onpointerdown={(event: PointerEvent) => event.preventDefault()}
							onclick={() => setMode(mode.id)}>{mode.label}</Button
						>
					{/each}
					{#if current.mode === 'recurrence'}
						<span class="ml-2 text-xs text-muted-foreground">Premier terme :</span>
						{#each [0, 1] as const as index (index)}
							<Button
								variant={current.firstIndex === index ? 'secondary' : 'outline'}
								size="sm"
								class="h-7 text-xs"
								aria-pressed={current.firstIndex === index}
								aria-label="Premier terme {current.name} indice {index}"
								onpointerdown={(event: PointerEvent) => event.preventDefault()}
								onclick={() => setFirstIndex(index)}
							>
								{@render math(`${current.name}_{${index}}`)}
							</Button>
						{/each}
					{/if}
				</div>
				{#if input.kind === 'first-term'}
					<p class="text-sm text-muted-foreground">
						{@render math(`${current.name}\\left(n+1\\right) = ${current.formula}`)}
					</p>
				{/if}
			{/if}
			{#if confirming !== null}
				<div
					class="space-y-2 rounded-lg border border-border bg-muted/40 p-2 text-sm"
					role="group"
					aria-label="Remplacer {confirming.name} ?"
				>
					<p>
						<span class="font-semibold">{confirming.name}</span> est déjà définie :
						{@render math(confirming.current)}.
					</p>
					<div class="flex flex-wrap gap-2">
						<Button
							size="sm"
							onpointerdown={(event: PointerEvent) => event.preventDefault()}
							onclick={() => save(true)}>Remplacer {confirming.name}</Button
						>
						<Button
							variant="outline"
							size="sm"
							onpointerdown={(event: PointerEvent) => event.preventDefault()}
							onclick={() => (confirming = null)}>Annuler</Button
						>
					</div>
				</div>
			{/if}
			{#if message !== null}
				<p class="text-sm text-destructive">{message}</p>
			{/if}
			{#key input}
				<NaturalField
					bind:this={field}
					{words}
					history={() => []}
					bind:latex
					onsubmit={handleSubmit}
					label={prompt}
					focusOnMount
					mathliveKeyboard={false}
					extraShortcuts={CALCULATOR_SHORTCUTS}
				/>
			{/key}
		</div>
		<CalculatorKeyboard
			{preset}
			{commands}
			app="suites"
			mode={touch ? 'full' : 'block'}
			onpress={press}
		/>
	{/if}
</div>

<style>
	/* Le graphe de l'atelier demande 400 px de haut : ici, la place qui reste. */
	.calculatrice-nuage :global(.graph-container) {
		min-height: 14rem;
	}
</style>
