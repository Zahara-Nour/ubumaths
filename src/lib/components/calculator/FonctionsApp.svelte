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
	import { calculatorMarkup } from '#lib/calculator/markup.ts';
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

	/** Ce que la saisie attend : l'expression d'une fonction, ou une case d'un outil. */
	type Input =
		| { readonly kind: 'define'; readonly name: string }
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
	const prompt = $derived.by(() => {
		if (input === null) return '';
		if (input.kind === 'define') return `${input.name}(x) =`;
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

	function ask(request: CurveRequest) {
		outcome = runCurveTool(request, { engine, memory, angleUnit, viewport: store.viewport });
		shownFor = request.name;
		const windowed = request.tool !== 'tangent' && request.tool !== 'integral';
		askedViewport = windowed ? { ...store.viewport } : null;
	}

	function handleSubmit(typed: string): boolean {
		if (input === null) return false;
		if (input.kind === 'define') return define(input.name, typed, false);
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

	<!-- La courbe -->
	<div class="relative min-h-0 flex-1 overflow-hidden rounded-lg border border-border">
		{#if curves.length === 0}
			<p class="absolute inset-x-0 top-1/3 z-10 px-4 text-center text-muted-foreground">
				Touche « + Fonction » pour tracer une courbe.
			</p>
		{/if}
		<div class="calculatrice-courbe h-full">
			<GraphSVG analysisMarks={false} overlay={marks} />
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
				<p class="text-base">{@render math(outcome.title)}</p>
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
					{/if}
					{prompt}
				</span>
				<Button variant="ghost" size="sm" class="h-7 text-xs" onclick={cancelInput}>Annuler</Button>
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
