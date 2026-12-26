<!--
	L'application Fonctions de la calculatrice (K8 du chantier calculatrice)
	=======================================================================

	En haut, les fonctions de la mémoire (Q-K8-1 : celles de Calculs), chacune
	avec sa couleur et un œil pour la cacher ; toucher une fonction la choisit.
	« + Fonction » ouvre la case `g(x) = ▢` (lettre suivante libre), rangée par
	la lecture de Calculs (mêmes refus, « Remplacer f ? » de la décision 32).

	En dessous, la courbe (moteur du grapheur, gestes de K5), cadrée par
	« Ajuster » au premier tracé, sans aucune marque d'office (Q-K8-4, K8-L3) :
	la fonction choisie porte le point glissant de l'Atelier, qui lit l'image
	(K8-N2).

	Lycée : le menu « Sur la courbe » (décision 15). L'outil s'applique à la
	fonction choisie ; ses cases (k, a, b) se tapent l'une après l'autre dans la
	saisie, avec le clavier de la calculatrice. Le résultat vient du registre
	(`fonctions.ts`), marqué sur le dessin et écrit en lignes sous la courbe ;
	dans une question, une ligne se copie dans la réponse (Q-K8-5).

	Deux onglets, « Courbe » et « Tableau » (Q-TV-1 (a)) : le tableau de valeurs
	(collège et lycée) a une colonne par fonction dont l'œil est ouvert (Q-TV-2
	(a)) ; ses cases Début / Fin / Pas se tapent dans la saisie, vides = bornes du
	registre (`tableau.ts`). Dans une question, une image touchée se copie.
-->
<script lang="ts">
	import '#lib/utils/mathlive-styles.ts';
	import { onMount, untrack } from 'svelte';
	import { on } from 'svelte/events';
	import { SvelteMap } from 'svelte/reactivity';
	import EyeIcon from '@lucide/svelte/icons/eye';
	import EyeOffIcon from '@lucide/svelte/icons/eye-off';
	import PlusIcon from '@lucide/svelte/icons/plus';
	import ZoomInIcon from '@lucide/svelte/icons/zoom-in';
	import ZoomOutIcon from '@lucide/svelte/icons/zoom-out';
	import HouseIcon from '@lucide/svelte/icons/house';
	import ScanIcon from '@lucide/svelte/icons/scan';
	import ClipboardPaste from '@lucide/svelte/icons/clipboard-paste';
	import { Button } from '#lib/components/ui/button/index.ts';
	import NaturalField from '#lib/components/atelier/NaturalField.svelte';
	import GraphSVG from '#lib/components/grapheur/GraphSVG.svelte';
	import CalculatorKeyboard from './CalculatorKeyboard.svelte';
	import { GrapheurStore } from '#lib/stores/grapheur.svelte.ts';
	import { provideGrapheurStore } from '#lib/stores/grapheur-context.ts';
	import { curveColorValue } from '#lib/grapheur/colors.ts';
	import { isExplicitFunction } from '#lib/grapheur/types.ts';
	import type { CoordinateTransformer } from '#lib/grapheur/viewport.ts';
	import type { Viewport } from '#lib/grapheur/types.ts';
	import { answerText, calculatorMarkup } from '#lib/calculator/markup.ts';
	import type { CalculsEngine } from '#lib/calculator/calculs.ts';
	import {
		curveFunctionsOf,
		defineFunction,
		nextFunctionName,
		runCurveTool,
		type CurveOutcome,
		type CurveRequest,
		type CurveTool
	} from '#lib/calculator/fonctions.ts';
	import { savedNamesOf, type NameMemory } from '#lib/calculator/names.ts';
	import { CALCULATOR_SHORTCUTS, type KeyAction } from '#lib/calculator/keyboard.ts';
	import { acceptedCommands, type Preset } from '#lib/calculator/presets.ts';
	import type { CopyChoice } from '#lib/calculator/question.ts';
	import { runTable, type TableBounds, type TableOutcome } from '#lib/calculator/tableau.ts';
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
		onangleunit: (unit: AngleUnit) => void;
		/** Dans une question : copier une valeur dans la réponse (Q-K8-5) */
		oncopy?: (latex: string) => void;
	}

	/** Ce que la saisie attend : l'expression d'une fonction, une case d'un outil ou du tableau. */
	type Input =
		| { readonly kind: 'define'; readonly name: string }
		| { readonly kind: 'bound'; readonly key: keyof TableBounds }
		| {
				readonly kind: 'parameter';
				readonly tool: CurveTool;
				/** Les cases à taper, dans l'ordre (`k` ; `a` ; `a`, `b`) */
				readonly labels: readonly string[];
				/** Celles déjà tapées */
				readonly typed: readonly string[];
		  };

	let { engine, preset, memory, onnames, angleUnit, onangleunit, oncopy }: Props = $props();

	// Constantes
	const TOUCH_QUERY = '(pointer: coarse)';
	const TOOLS: readonly { readonly tool: CurveTool; readonly label: string }[] = [
		{ tool: 'zeros', label: 'Zéros' },
		{ tool: 'extrema', label: 'Minimum / maximum' },
		{ tool: 'antecedents', label: 'Antécédents de k' },
		{ tool: 'intersection', label: 'Intersection' },
		{ tool: 'tangent', label: 'Nombre dérivé et tangente' },
		{ tool: 'integral', label: 'Intégrale' }
	];
	const PARAMETERS: Readonly<Partial<Record<CurveTool, readonly string[]>>> = {
		antecedents: ['k'],
		tangent: ['a'],
		integral: ['a', 'b']
	};
	const BOUND_LABELS: Readonly<Record<keyof TableBounds, string>> = {
		from: 'Début',
		to: 'Fin',
		step: 'Pas'
	};
	const BOUND_KEYS = ['from', 'to', 'step'] as const;
	const COPY_LABELS: Readonly<Record<CopyChoice['kind'], string>> = {
		exact: 'exacte',
		approx: 'approchée',
		decimal: 'décimale'
	};

	// Variables
	const store = provideGrapheurStore(new GrapheurStore());
	/** L'identifiant de chaque fonction dans le grapheur, par nom */
	const plotted = new SvelteMap<string, string>();
	/** Change à chaque geste de la mémoire : la liste se relit */
	let version = $state(0);
	let hidden = $state<readonly string[]>([]);
	let selected = $state<string | null>(null);
	let input = $state<Input | null>(null);
	let latex = $state('');
	let message = $state<string | null>(null);
	/** Décision 32 : la case attend « Remplacer f » ou « Annuler » */
	let confirming = $state<{ name: string; body: string; current: string } | null>(null);
	let menuOpen = $state(false);
	/** Intersection : la seconde courbe à choisir */
	let choosingOther = $state(false);
	let outcome = $state<CurveOutcome | null>(null);
	/** La fonction du résultat montré */
	let shownFor = $state<string | null>(null);
	/** Zéros, extremums, antécédents, intersection : la fenêtre où ils ont été cherchés */
	let askedViewport = $state<Viewport | null>(null);
	let field = $state<NaturalField>();
	let touch = $state(false);
	let fitted = false;
	let view = $state<'courbe' | 'tableau'>('courbe');
	/** Les cases du tableau (LaTeX), vides = bornes du registre */
	let bounds = $state<TableBounds>({ from: '', to: '', step: '' });
	/** L'image touchée, à copier : sa fonction et son abscisse (pas des indices, l'œil les décale) */
	let picked = $state<{ name: string; x: string } | null>(null);
	/** Le dernier tableau sans refus : il reste affiché sous un refus (TV-L3) */
	let lastTable: Extract<TableOutcome, { kind: 'table' }> | null = null;

	const curves = $derived.by(() => {
		void version;
		return curveFunctionsOf(memory, angleUnit);
	});
	const current = $derived(curves.find((curve) => curve.name === selected) ?? curves.at(0) ?? null);
	const others = $derived(curves.filter((curve) => curve.name !== current?.name));
	const words = $derived(engine.presetWords[preset]);
	const commands = $derived(
		acceptedCommands(preset).filter((french) => words.some((word) => word.french === french))
	);
	/** Les points d'une fenêtre qui a changé (zoom, déplacement) ne valent plus : à relancer */
	const stale = $derived(
		askedViewport !== null &&
			(askedViewport.xMin !== store.viewport.xMin ||
				askedViewport.xMax !== store.viewport.xMax ||
				askedViewport.yMin !== store.viewport.yMin ||
				askedViewport.yMax !== store.viewport.yMax)
	);
	const result = $derived(outcome?.kind === 'result' && !stale ? outcome : null);
	const visibleNames = $derived(
		curves.filter((curve) => !hidden.includes(curve.name)).map((curve) => curve.name)
	);
	const table = $derived.by((): TableOutcome | null => {
		if (view !== 'tableau') return null;
		return runTable(visibleNames, bounds, { engine, memory, angleUnit });
	});
	/** Le tableau montré : le dernier sans refus, le refus dit au-dessus (TV-L3, TV-E1) */
	const shownTable = $derived.by(() => {
		if (table?.kind === 'table') lastTable = table;
		if (table === null || table.kind === 'empty') return null;
		return lastTable;
	});
	const tableRefusal = $derived(table?.kind === 'refusal' ? table.message : null);
	/** Ce que le lecteur d'écran entend à chaque recalcul : une phrase, pas 200 lignes */
	const tableStatus = $derived.by(() => {
		if (table?.kind !== 'table') return tableRefusal ?? '';
		const rows = table.rows.length;
		return `Tableau de ${table.columns.join(', ')} : ${rows} ligne${rows > 1 ? 's' : ''}.`;
	});
	const pickedImage = $derived.by(() => {
		if (picked === null || table?.kind !== 'table') return null;
		const { name, x } = picked;
		const column = table.columns.indexOf(name);
		const row = table.rows.find((candidate) => candidate.x === x);
		const image = column === -1 ? undefined : row?.images[column];
		if (row === undefined || image === undefined || image.kind !== 'value') return null;
		const head = `${name}\\left(${row.x}\\right)`;
		const approx =
			image.approx === undefined
				? ''
				: ` ${image.relation === '=' ? '=' : '\\approx'} ${image.approx}`;
		// En DEG, une exacte qui garde un sinus s'écrit déjà `\approx 0,1736` (Q8)
		const sign = image.exact.startsWith('\\approx') ? '' : '= ';
		return { latex: `${head} ${sign}${image.exact}${approx}`, image };
	});
	const prompt = $derived.by(() => {
		if (input === null) return '';
		if (input.kind === 'define') return `${input.name}(x) =`;
		if (input.kind === 'bound') return `${BOUND_LABELS[input.key]} =`;
		return `${input.labels[input.typed.length]} =`;
	});

	// Fonctions
	function colorOf(name: string): string {
		const id = plotted.get(name);
		const plot = id === undefined ? undefined : store.getFunction(id);
		return plot === undefined ? 'currentColor' : curveColorValue(plot.color);
	}

	function namesChanged() {
		version += 1;
		onnames?.(savedNamesOf(memory));
	}

	function startDefinition(name: string) {
		closeMenu();
		confirming = null;
		message = null;
		input = { kind: 'define', name };
		latex = '';
	}

	function toggleHidden(name: string) {
		hidden = hidden.includes(name) ? hidden.filter((other) => other !== name) : [...hidden, name];
	}

	function choose(name: string) {
		selected = name;
		if (shownFor !== name) clearResult();
	}

	function closeMenu() {
		menuOpen = false;
		choosingOther = false;
	}

	function clearResult() {
		outcome = null;
		shownFor = null;
		askedViewport = null;
	}

	function cancelInput() {
		input = null;
		confirming = null;
		latex = '';
	}

	/** Un outil choisi : sans case, il répond ; sinon la saisie demande la première. */
	function startTool(tool: CurveTool) {
		closeMenu();
		message = null;
		if (current === null) return;
		if (tool === 'intersection') {
			if (others.length === 1) ask({ tool, name: current.name, other: others[0].name });
			else choosingOther = true;
			return;
		}
		const labels = PARAMETERS[tool];
		if (labels === undefined) {
			ask(
				tool === 'zeros' ? { tool, name: current.name } : { tool: 'extrema', name: current.name }
			);
			return;
		}
		input = { kind: 'parameter', tool, labels, typed: [] };
		latex = '';
	}

	function showView(next: 'courbe' | 'tableau') {
		view = next;
		closeMenu();
		cancelInput();
		message = null;
		picked = null;
	}

	/** Une case Début / Fin / Pas : la saisie la demande, avec ce qui y est déjà tapé. */
	function startBound(key: keyof TableBounds) {
		message = null;
		confirming = null;
		picked = null;
		input = { kind: 'bound', key };
		latex = bounds[key];
	}

	function boundShown(key: keyof TableBounds): string {
		if (bounds[key] !== '') return bounds[key];
		return shownTable !== null
			? shownTable.bounds[key].replaceAll('π', '\\pi').replace(',', '{,}')
			: '';
	}

	function ask(request: CurveRequest) {
		outcome = runCurveTool(request, { engine, memory, angleUnit, viewport: store.viewport });
		shownFor = request.name;
		const windowed = request.tool !== 'tangent' && request.tool !== 'integral';
		askedViewport = windowed ? { ...store.viewport } : null;
	}

	function handleSubmit(typed: string): boolean {
		if (input === null) return false;
		if (input.kind === 'define') return define(input.name, typed, false);
		if (input.kind === 'bound') {
			bounds = { ...bounds, [input.key]: typed.trim() };
			input = null;
			return true;
		}
		const typedNow = [...input.typed, typed];
		if (typedNow.length < input.labels.length) {
			input = { ...input, typed: typedNow };
			return true;
		}
		const { tool } = input;
		input = null;
		if (current === null) return true;
		if (tool === 'antecedents') ask({ tool, name: current.name, k: typedNow[0] });
		else if (tool === 'tangent') ask({ tool, name: current.name, at: typedNow[0] });
		else ask({ tool: 'integral', name: current.name, from: typedNow[0], to: typedNow[1] });
		return true;
	}

	/** La case `g(x) = …` : rangée, question « Remplacer g ? », ou refus sous la saisie. */
	function define(name: string, body: string, replace: boolean): boolean {
		const defined = defineFunction(name, body, { engine, preset, memory, angleUnit, replace });
		if (defined.kind === 'confirm') {
			confirming = { name, body, current: defined.current };
			return false;
		}
		if (defined.kind === 'refusal') {
			message = defined.message;
			return false;
		}
		confirming = null;
		message = null;
		input = null;
		selected = name;
		clearResult();
		namesChanged();
		return true;
	}

	function confirmReplace() {
		if (confirming === null) return;
		const { name, body } = confirming;
		if (define(name, body, true)) latex = '';
	}

	function press(action: KeyAction) {
		field?.press(action);
	}

	function fit() {
		if (!store.fitViewport()) message = 'Aucune courbe à cadrer entre ces abscisses.';
	}

	onMount(() => {
		const touchQuery = window.matchMedia(TOUCH_QUERY);
		const read = () => (touch = touchQuery.matches);
		read();
		return on(touchQuery, 'change', read);
	});

	// Le grapheur suit la mémoire : une courbe par fonction, cachée par l'œil ; la
	// fonction choisie porte le point glissant (K8-N2), l'outil sa tangente ou son aire
	$effect(() => {
		const names = new Set(curves.map((curve) => curve.name));
		const tangentAt = result?.tangentAt ?? null;
		const integral = result?.integral ?? null;
		const readingName = current?.name ?? null;
		const hiddenNow = hidden;
		const owner = shownFor;
		untrack(() => {
			for (const [name, id] of plotted) {
				if (!names.has(name)) {
					store.removeFunction(id);
					plotted.delete(name);
				}
			}
			for (const curve of curves) {
				const id = plotted.get(curve.name) ?? store.addFunction(curve.plotLatex);
				plotted.set(curve.name, id);
				const mine = curve.name === owner;
				store.updateFunction(id, {
					latex: curve.plotLatex,
					visible: !hiddenNow.includes(curve.name),
					reading: curve.name === readingName ? { name: curve.name, at: [] } : undefined,
					tangentAt: mine ? tangentAt : null,
					integral: mine ? integral : null
				});
			}
			// « Ajuster » au premier tracé
			if (!fitted && store.functions.some(isExplicitFunction)) {
				fitted = true;
				store.fitViewport();
			}
		});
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

{#snippet marks(transformer: CoordinateTransformer, width: number)}
	{#if result !== null && shownFor !== null && !hidden.includes(shownFor)}
		{@const color = colorOf(shownFor)}
		{#if result.level !== undefined}
			{@const y = transformer.mathToSvg(0, result.level).y}
			<line
				x1="0"
				x2={width}
				y1={y}
				y2={y}
				style:stroke={color}
				stroke-width="1.5"
				stroke-dasharray="6 4"
				class="calculatrice-niveau"
				aria-hidden="true"
			/>
		{/if}
		{#each result.marks as mark, index (index)}
			{@const point = transformer.mathToSvg(mark.x, mark.y)}
			<circle
				cx={point.x}
				cy={point.y}
				r="5"
				style:fill={color}
				stroke="white"
				stroke-width="2"
				class="calculatrice-point"
				aria-hidden="true"
			/>
		{/each}
	{/if}
{/snippet}

<div class="calculatrice-fonctions flex min-h-0 flex-1 flex-col gap-2">
	<!-- Les fonctions de la mémoire -->
	<div class="flex shrink-0 flex-wrap items-center gap-1.5" role="group" aria-label="Fonctions">
		{#each curves as curve (curve.name)}
			{@const isHidden = hidden.includes(curve.name)}
			<span
				class="flex items-center rounded-full border {curve.name === current?.name
					? 'border-primary bg-primary/10'
					: 'border-border bg-muted/40'}"
			>
				<button
					type="button"
					class="flex items-center gap-1.5 rounded-l-full py-0.5 pr-1 pl-2.5 text-sm hover:bg-muted focus-visible:outline-2 focus-visible:outline-ring {isHidden
						? 'opacity-50'
						: ''}"
					aria-pressed={curve.name === current?.name}
					title="Choisir {curve.name}"
					onclick={() => choose(curve.name)}
				>
					<span class="size-2.5 shrink-0 rounded-full" style:background={colorOf(curve.name)}
					></span>
					<span class="sr-only">Choisir {curve.name} : </span>{@render math(curve.latex)}
				</button>
				<button
					type="button"
					class="flex size-7 items-center justify-center text-muted-foreground hover:bg-muted hover:text-foreground focus-visible:outline-2 focus-visible:outline-ring"
					aria-label="{isHidden ? 'Montrer' : 'Cacher'} la courbe de {curve.name}"
					aria-pressed={isHidden}
					onclick={() => toggleHidden(curve.name)}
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
					aria-label="Modifier {curve.name}"
					onclick={() => startDefinition(curve.name)}>Modifier</button
				>
			</span>
		{/each}
		<Button
			variant="outline"
			size="sm"
			class="h-8 gap-1 text-xs"
			onclick={() => startDefinition(nextFunctionName(memory))}
		>
			<PlusIcon class="size-3.5" aria-hidden="true" />
			Fonction
		</Button>
	</div>

	<!-- Courbe ou tableau (Q-TV-1 (a)) -->
	<div class="flex shrink-0 gap-1" role="group" aria-label="Vue">
		{#each [{ id: 'courbe', label: 'Courbe' }, { id: 'tableau', label: 'Tableau' }] as const as tab (tab.id)}
			<Button
				variant={view === tab.id ? 'secondary' : 'ghost'}
				size="sm"
				class="h-8"
				aria-pressed={view === tab.id}
				onclick={() => showView(tab.id)}>{tab.label}</Button
			>
		{/each}
	</div>

	{#if view === 'tableau'}
		<!-- Le tableau de valeurs -->
		<div
			class="flex shrink-0 flex-wrap items-center gap-1.5"
			role="group"
			aria-label="Bornes du tableau"
		>
			{#each BOUND_KEYS as key (key)}
				<Button
					variant={input?.kind === 'bound' && input.key === key ? 'secondary' : 'outline'}
					size="sm"
					class="h-8 gap-1.5 text-xs"
					aria-label="{BOUND_LABELS[key]}{boundShown(key) === ''
						? ''
						: ` ${speakLatexInFrench(boundShown(key))}`} : modifier"
					onclick={() => startBound(key)}
				>
					<span class="text-muted-foreground">{BOUND_LABELS[key]}</span>
					{#if boundShown(key) !== ''}{@render math(boundShown(key))}{/if}
				</Button>
			{/each}
		</div>
		<p class="sr-only" aria-live="polite">{tableStatus}</p>
		{#if tableRefusal !== null && curves.length > 0}
			<p class="shrink-0 text-sm text-destructive">{tableRefusal}</p>
		{/if}
		<div class="calculatrice-tableau min-h-0 flex-1 overflow-auto rounded-lg border border-border">
			{#if curves.length === 0}
				<p class="p-4 text-center text-muted-foreground">
					Touche « + Fonction » pour tabuler une fonction.
				</p>
			{:else if table === null || table.kind === 'empty'}
				<p class="p-4 text-center text-muted-foreground">
					Ouvre l’œil d’une fonction pour la tabuler.
				</p>
			{:else if shownTable !== null}
				{@const shown = shownTable}
				<table class="w-full table-fixed border-collapse text-center">
					<thead class="sticky top-0 z-10 bg-muted">
						<tr>
							<th scope="col" class="border-b border-border px-2 py-1 font-semibold">
								{@render math('x')}
							</th>
							{#each shown.columns as name (name)}
								<th scope="col" class="border-b border-l border-border px-2 py-1 font-semibold">
									{@render math(`${name}\\left(x\\right)`)}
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
											{@const isPicked = picked?.name === name && picked.x === row.x}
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
													aria-label="{name} de {speakLatexInFrench(row.x)} : {speakLatexInFrench(
														image.exact
													)}, choisir pour copier"
													onclick={() => (picked = isPicked ? null : { name, x: row.x })}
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
		{#if tableRefusal === null && shownTable !== null && shownTable.note !== null}
			<p class="shrink-0 text-sm text-muted-foreground">{answerText(shownTable.note)}</p>
		{/if}
		{#if pickedImage !== null && oncopy !== undefined && input === null}
			<div
				class="flex shrink-0 flex-wrap items-center justify-between gap-1 rounded-lg border border-border p-2"
			>
				<span class="text-lg">
					{@render math(pickedImage.latex)}
				</span>
				<span class="flex gap-1">
					{#each pickedImage.image.choices as choice (choice.kind)}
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
	{:else}
		<!-- La courbe -->
		<div class="relative min-h-0 flex-1 overflow-hidden rounded-lg border border-border">
			{#if curves.length === 0}
				<p class="absolute inset-x-0 top-1/3 z-10 px-4 text-center text-muted-foreground">
					Touche « + Fonction » pour tracer une courbe.
				</p>
			{/if}
			<div class="calculatrice-courbe h-full">
				<GraphSVG analysisMarks={false} readingOnTouch overlay={marks} />
			</div>
			<div class="absolute top-1 right-1 flex gap-1">
				{#if preset === 'lycee'}
					<Button
						variant="outline"
						size="sm"
						class="h-8 bg-background px-2 font-mono text-xs"
						aria-label={angleUnit === 'rad'
							? 'Angles en radians : passer en degrés'
							: 'Angles en degrés : passer en radians'}
						onclick={() => {
							clearResult();
							onangleunit(angleUnit === 'rad' ? 'deg' : 'rad');
						}}>{angleUnit === 'rad' ? 'RAD' : 'DEG'}</Button
					>
				{/if}
				<Button
					variant="outline"
					size="icon"
					class="size-8 bg-background"
					aria-label="Agrandir"
					onclick={() => store.zoom(1 / 1.5)}
				>
					<ZoomInIcon class="size-4" aria-hidden="true" />
				</Button>
				<Button
					variant="outline"
					size="icon"
					class="size-8 bg-background"
					aria-label="Réduire"
					onclick={() => store.zoom(1.5)}
				>
					<ZoomOutIcon class="size-4" aria-hidden="true" />
				</Button>
				<Button
					variant="outline"
					size="icon"
					class="size-8 bg-background"
					aria-label="Fenêtre de départ"
					onclick={() => store.resetViewport()}
				>
					<HouseIcon class="size-4" aria-hidden="true" />
				</Button>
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

		<!-- « Sur la courbe » (lycée) et son résultat -->
		{#if preset === 'lycee' && current !== null && input === null}
			<div class="shrink-0 space-y-2">
				<Button
					variant={menuOpen ? 'secondary' : 'outline'}
					size="sm"
					aria-expanded={menuOpen}
					onclick={() => (menuOpen ? closeMenu() : (menuOpen = true))}
				>
					Sur la courbe de {current.name}
				</Button>
				{#if menuOpen && !choosingOther}
					<div
						class="grid grid-cols-2 gap-1.5 sm:grid-cols-3"
						role="group"
						aria-label="Sur la courbe"
					>
						{#each TOOLS as { tool, label } (tool)}
							<Button
								variant="outline"
								size="sm"
								class="h-auto min-h-9 text-xs whitespace-normal"
								disabled={tool === 'intersection' && others.length === 0}
								onclick={() => startTool(tool)}>{label}</Button
							>
						{/each}
					</div>
				{:else if choosingOther}
					<div class="flex flex-wrap items-center gap-1.5" role="group" aria-label="Seconde courbe">
						<span class="text-sm text-muted-foreground">Avec quelle courbe ?</span>
						{#each others as other (other.name)}
							<Button
								variant="outline"
								size="sm"
								onclick={() => {
									closeMenu();
									if (current !== null)
										ask({ tool: 'intersection', name: current.name, other: other.name });
								}}>{other.name}</Button
							>
						{/each}
					</div>
				{/if}
			</div>
		{/if}

		{#if outcome !== null && input === null}
			<div class="shrink-0 rounded-lg border border-border p-2" aria-live="polite">
				{#if stale}
					<p class="text-sm text-muted-foreground">La fenêtre a changé : relance l’outil.</p>
				{:else if outcome.kind === 'refusal'}
					<p class="text-sm text-destructive">{outcome.message}</p>
				{:else}
					{#if outcome.title !== ''}
						<p class="text-base">{@render math(outcome.title)}</p>
					{/if}
					<ul class="max-h-40 space-y-0.5 overflow-y-auto">
						{#each outcome.lines as line, index (index)}
							<li class="flex flex-wrap items-center justify-between gap-1">
								<span class="text-lg">{@render math(line.latex)}</span>
								{#if oncopy !== undefined && line.choices.length > 0}
									<span class="flex gap-1">
										{#each line.choices as choice (choice.kind)}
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
								{/if}
							</li>
						{/each}
					</ul>
				{/if}
			</div>
		{/if}
	{/if}

	{#if message !== null && input === null}
		<p class="shrink-0 text-sm text-destructive">{message}</p>
	{/if}

	<!-- La saisie : l'expression d'une fonction, ou une case d'un outil -->
	{#if input !== null}
		<div class="calculatrice-saisie shrink-0 space-y-1 border-t border-border pt-2">
			<div class="flex items-center justify-between gap-2">
				<span class="text-sm font-semibold">
					{#if input.kind === 'parameter'}
						{@const tool = input.tool}
						{TOOLS.find((entry) => entry.tool === tool)?.label} de {current?.name} :
					{:else if input.kind === 'bound'}
						Tableau :
					{/if}
					{prompt}
				</span>
				<span class="flex gap-1">
					{#if input.kind === 'bound'}
						{@const key = input.key}
						<!-- Une case vide ne se valide pas (NaturalField) : la borne du registre revient ici -->
						<Button
							variant="ghost"
							size="sm"
							class="h-7 text-xs"
							onclick={() => {
								bounds = { ...bounds, [key]: '' };
								cancelInput();
							}}>Par défaut</Button
						>
					{/if}
					<Button variant="ghost" size="sm" class="h-7 text-xs" onclick={cancelInput}
						>Annuler</Button
					>
				</span>
			</div>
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
							onclick={confirmReplace}>Remplacer {confirming.name}</Button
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
		<CalculatorKeyboard {preset} {commands} mode={touch ? 'full' : 'block'} onpress={press} />
	{/if}
</div>

<style>
	/* Le graphe de l'atelier demande 400 px de haut : ici, la place qui reste. */
	.calculatrice-courbe :global(.graph-container) {
		min-height: 14rem;
	}
</style>
