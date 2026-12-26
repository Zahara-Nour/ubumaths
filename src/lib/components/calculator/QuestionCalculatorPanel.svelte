<!--
	La calculatrice ouverte dans une question (K3 du chantier calculatrice)
	======================================================================

	Rendue hors de la carte (portail vers `body`) : une carte retournable est
	transformée, `position: fixed` y serait relatif à la carte.

	- Ordinateur et tablette à l'horizontale (≥ 1024 px) : panneau fixe à droite,
	  la page se décale, jamais par-dessus la question (décision 8). Chaque ligne
	  de l'historique se copie dans la réponse.
	- Téléphone et tablette à la verticale : plein écran ; « ▾ Question » (ou
	  glisser vers le bas) la réduit en une barre qui montre la dernière ligne ;
	  toucher la barre la remonte telle quelle ; toucher la valeur la copie
	  (exacte ou approchée) dans la réponse (décisions 6 et 7).

	Une calculatrice neuve par question (Q4 bis) : l'état vit dans ce composant,
	jamais dans le navigateur. Il reste monté quand elle est fermée ou repliée :
	la saisie en cours survit.
-->
<script module lang="ts">
	/**
	 * Classes de `body` comptées : deux calculatrices montées (onglets de l'aperçu)
	 * ne s'enlèvent pas leurs classes l'une à l'autre.
	 */
	const bodyClassCount = new Map<string, number>();

	function holdBodyClasses(classNames: readonly string[]): () => void {
		for (const name of classNames) {
			const count = (bodyClassCount.get(name) ?? 0) + 1;
			bodyClassCount.set(name, count);
			if (count === 1) document.body.classList.add(name);
		}
		return () => {
			for (const name of classNames) {
				const count = (bodyClassCount.get(name) ?? 1) - 1;
				bodyClassCount.set(name, count);
				if (count === 0) document.body.classList.remove(name);
			}
		};
	}
</script>

<script lang="ts">
	import { onMount, tick } from 'svelte';
	import { on } from 'svelte/events';
	import { Portal } from 'bits-ui';
	import ChevronDown from '@lucide/svelte/icons/chevron-down';
	import ChevronLeft from '@lucide/svelte/icons/chevron-left';
	import ClipboardPaste from '@lucide/svelte/icons/clipboard-paste';
	import X from '@lucide/svelte/icons/x';
	import { Button } from '#lib/components/ui/button/index.ts';
	import CalculsApp from './CalculsApp.svelte';
	import { createNameMemory } from '#lib/calculator/names.ts';
	import HasardApp from './HasardApp.svelte';
	import FonctionsApp from './FonctionsApp.svelte';
	import StatistiquesApp from './StatistiquesApp.svelte';
	import ProbabilitesApp from './ProbabilitesApp.svelte';
	import ResoudreApp from './ResoudreApp.svelte';
	import SuitesApp from './SuitesApp.svelte';
	import { DEFAULT_RESOUDRE, type ResoudreSettings } from '#lib/calculator/resoudre.ts';
	import { DEFAULT_PROBABILITES, type ProbabilitesSettings } from '#lib/calculator/probabilites.ts';
	import { emptyRows, type StatRow } from '#lib/calculator/statistiques.ts';
	import { DEFAULT_PAIRED, type PairedSettings } from '#lib/calculator/deux-variables.ts';
	import { DEFAULT_HASARD, type HasardSettings } from '#lib/calculator/hasard.ts';
	import { createCalculsEngine, type CalculsEngine } from '#lib/calculator/calculs.ts';
	import { calculatorMarkup } from '#lib/calculator/markup.ts';
	import {
		APP_LABELS,
		startingAngleUnit,
		type AppId,
		type Preset
	} from '#lib/calculator/presets.ts';
	import { copyChoices, type CopyChoice } from '#lib/calculator/question.ts';
	import { MAX_LINES, type CalculsLine } from '#lib/calculator/storage.ts';
	import type { AngleUnit } from '#lib/mathAST/cli/core/angle-unit.ts';

	// Types
	interface Props {
		preset: Preset;
		/** Celles que l'élève voit (au moins une) */
		apps: readonly AppId[];
		/** Ouverte (panneau, plein écran ou barre) */
		open: boolean;
		/** Téléphone : réduite en barre */
		collapsed: boolean;
		/** Panneau à droite (ordinateur, tablette à l'horizontale) */
		wide: boolean;
		/** Un champ réponse où copier ; `false` : QCM, carte de cours (K3-L1) */
		canCopy: boolean;
		oncopy: (latex: string) => void;
		/** `open` et `collapsed` changent chez le parent, qui les repasse */
		onclose: () => void;
		oncollapse: () => void;
		onexpand: () => void;
	}

	let {
		preset,
		apps,
		open,
		collapsed,
		wide,
		canCopy,
		oncopy,
		onclose,
		oncollapse,
		onexpand
	}: Props = $props();

	// Constantes
	const COPY_LABELS: Readonly<Record<CopyChoice['kind'], string>> = {
		exact: 'la valeur exacte',
		approx: 'la valeur approchée',
		decimal: "l'écriture décimale"
	};
	/** Glisser vers le bas de plus que cela (px) sur l'en-tête : réduire */
	const SWIPE_DOWN = 60;

	// Variables
	let engine = $state<CalculsEngine | null>(null);
	let lines = $state<CalculsLine[]>([]);
	/** Les noms (K7) : le temps de la question, comme l'historique (Q-K7-3) */
	const memory = createNameMemory();
	let ans = $state<string | null>(null);
	let hasard = $state<HasardSettings>(DEFAULT_HASARD);
	/** La grille de Statistiques (K11a-L1) : le temps de la question */
	let statRows = $state.raw<readonly StatRow[]>(emptyRows());
	/** Statistiques à deux variables (K11b) : le temps de la question */
	let paired = $state.raw<PairedSettings>(DEFAULT_PAIRED);
	/** Les cases de Probabilités (K12a) : le temps de la question */
	let probabilites = $state.raw<ProbabilitesSettings>(DEFAULT_PROBABILITES);
	/** Résoudre (K9a) : le temps de la question */
	let resoudre = $state.raw<ResoudreSettings>(DEFAULT_RESOUDRE);
	// Une seule application : ouverte directement, sans accueil (décision 9)
	// svelte-ignore state_referenced_locally
	let app = $state<AppId | null>(apps.length === 1 ? apps[0] : null);
	// svelte-ignore state_referenced_locally
	let angleUnit = $state<AngleUnit>(startingAngleUnit(preset));
	/** Barre repliée : le choix exacte / approchée est ouvert */
	let choosing = $state(false);
	let swipeStart: number | null = null;

	const lastLine = $derived(lines.at(-1));
	const lastChoices = $derived(lastLine === undefined ? [] : copyChoices(lastLine.outcome));
	/** Ce que la barre montre à droite : la dernière valeur (l'approchée s'il y en a une) */
	const barValue = $derived(lastChoices.at(-1));
	const fullScreen = $derived(open && !wide && !collapsed);
	const bar = $derived(open && !wide && collapsed);

	// Fonctions
	function addLine(line: CalculsLine, nextAns: string | null) {
		lines = [...lines, line].slice(-MAX_LINES);
		ans = nextAns;
	}

	function clear() {
		lines = [];
		ans = null;
	}

	function collapse() {
		choosing = false;
		oncollapse();
	}

	function expand() {
		choosing = false;
		onexpand();
	}

	function close() {
		choosing = false;
		onclose();
	}

	function copy(choice: CopyChoice) {
		choosing = false;
		oncopy(choice.latex);
	}

	/** Barre repliée : une valeur → copiée ; deux → le choix s'ouvre. */
	function touchValue() {
		if (lastChoices.length === 1) copy(lastChoices[0]);
		else choosing = !choosing;
	}

	function swipeDown(event: PointerEvent) {
		if (swipeStart !== null && event.clientY - swipeStart > SWIPE_DOWN) collapse();
		swipeStart = null;
	}

	function shortLabel(choice: CopyChoice): string {
		return choice.kind === 'exact' ? 'exacte' : choice.kind === 'approx' ? 'approchée' : 'décimale';
	}

	onMount(() => {
		engine = createCalculsEngine();
	});

	// La page laisse la place : panneau à droite, ou barre en bas ; les boutons
	// flottants de la page (signaler un bug…) s'effacent tant qu'elle est ouverte
	$effect(() => {
		if (!open) return;
		const classNames = [
			'calculatrice-ouverte',
			...(wide ? ['calculatrice-panneau'] : bar ? ['calculatrice-barre'] : [])
		];
		return holdBodyClasses(classNames);
	});

	// Rouverte (Ctrl + K, « Calculatrice », barre touchée) : le curseur revient dans la saisie
	$effect(() => {
		if (!open || (!wide && collapsed)) return;
		void tick().then(() =>
			document.querySelector<HTMLElement>('.calculatrice-question:not(.hidden) math-field')?.focus()
		);
	});

	// Plein écran : Échap réduit, comme « ▾ Question »
	$effect(() => {
		if (!fullScreen) return;
		return on(window, 'keydown', (event) => {
			if (event.key === 'Escape') collapse();
		});
	});
</script>

{#snippet barResult()}
	{#if barValue !== undefined}
		{#if barValue.kind === 'approx'}<span class="font-normal text-muted-foreground">≈</span>{/if}
		{@render math(barValue.latex)}
	{/if}
{/snippet}

{#snippet math(source: string)}
	{@const html = calculatorMarkup(source)}
	{#if html}
		<!-- eslint-disable-next-line svelte/no-at-html-tags -- liste blanche `isSafeLatex` (calculatorMarkup) -->
		{@html html}
	{:else}
		<span class="font-mono text-sm">{source}</span>
	{/if}
{/snippet}

<!-- Ordinateur : sous chaque ligne, au survol ; la dernière toujours -->
{#snippet lineActions(line: CalculsLine, last: boolean)}
	{@const choices = canCopy ? copyChoices(line.outcome) : []}
	{#if choices.length > 0}
		<div
			class="flex justify-end gap-1 px-2 {last
				? ''
				: 'opacity-0 group-focus-within:opacity-100 group-hover:opacity-100'}"
		>
			{#each choices as choice (choice.kind)}
				<Button
					variant="ghost"
					size="sm"
					class="h-7 gap-1 px-2 text-xs text-muted-foreground"
					aria-label="Copier {COPY_LABELS[choice.kind]} dans la réponse"
					title="Copier dans la réponse"
					onclick={() => copy(choice)}
				>
					<ClipboardPaste class="size-3.5" aria-hidden="true" />
					{shortLabel(choice)}
				</Button>
			{/each}
		</div>
	{/if}
{/snippet}

{#snippet body()}
	{#if app === null}
		<ul class="grid grid-cols-2 gap-3" aria-label="Applications">
			{#each apps as choice (choice)}
				<li>
					<button
						type="button"
						class="flex h-24 w-full items-center justify-center rounded-xl border border-border bg-background text-base font-semibold hover:border-primary hover:bg-muted focus-visible:outline-2 focus-visible:outline-ring"
						onclick={() => (app = choice)}
					>
						{APP_LABELS[choice]}
					</button>
				</li>
			{/each}
		</ul>
	{:else if app === 'hasard'}
		<h2 class="sr-only">{APP_LABELS[app]}</h2>
		<HasardApp settings={hasard} onsettings={(next) => (hasard = next)} />
	{:else if engine === null}
		<p class="py-6 text-center text-muted-foreground">Chargement…</p>
	{:else if app === 'statistiques'}
		<h2 class="sr-only">{APP_LABELS[app]}</h2>
		<StatistiquesApp
			{engine}
			{preset}
			rows={statRows}
			onrows={(next) => (statRows = next)}
			{paired}
			onpaired={(next) => (paired = next)}
			{apps}
			oncopy={canCopy ? (latex) => oncopy(latex) : undefined}
		/>
	{:else if app === 'probabilites'}
		<h2 class="sr-only">{APP_LABELS[app]}</h2>
		<ProbabilitesApp
			{engine}
			{preset}
			{memory}
			{angleUnit}
			settings={probabilites}
			onsettings={(next) => (probabilites = next)}
			{apps}
			oncopy={canCopy ? (latex) => oncopy(latex) : undefined}
		/>
	{:else if app === 'resoudre'}
		<h2 class="sr-only">{APP_LABELS[app]}</h2>
		<ResoudreApp
			{engine}
			{preset}
			{memory}
			{angleUnit}
			onangleunit={(unit) => (angleUnit = unit)}
			settings={resoudre}
			onsettings={(next) => (resoudre = next)}
			{apps}
			oncopy={canCopy ? (latex) => oncopy(latex) : undefined}
		/>
	{:else if app === 'suites'}
		<h2 class="sr-only">{APP_LABELS[app]}</h2>
		<SuitesApp
			{engine}
			{preset}
			{memory}
			{angleUnit}
			{apps}
			oncopy={canCopy ? (latex) => oncopy(latex) : undefined}
		/>
	{:else if app === 'fonctions'}
		<h2 class="sr-only">{APP_LABELS[app]}</h2>
		<FonctionsApp
			{engine}
			{preset}
			{memory}
			{angleUnit}
			onangleunit={(unit) => (angleUnit = unit)}
			oncopy={canCopy ? (latex) => oncopy(latex) : undefined}
		/>
	{:else}
		<CalculsApp
			{engine}
			{preset}
			{angleUnit}
			{lines}
			{ans}
			{memory}
			online={addLine}
			onclear={clear}
			onangleunit={(unit) => (angleUnit = unit)}
			lineActions={wide ? lineActions : undefined}
			allowTwoColumns={false}
			{apps}
		/>
	{/if}
{/snippet}

<Portal>
	<!-- Reste monté fermé ou replié : la saisie en cours survit -->
	<div
		class={wide
			? 'calculatrice-question fixed inset-y-0 right-0 z-40 flex w-96 flex-col gap-2 border-l border-border bg-background p-3 shadow-lg'
			: 'calculatrice-question fixed inset-0 z-50 flex flex-col gap-2 bg-background px-3 pt-2 pb-[max(0.5rem,env(safe-area-inset-bottom))]'}
		class:hidden={!open || (!wide && collapsed)}
		role={wide ? 'complementary' : 'dialog'}
		aria-label="Calculatrice"
		data-testid="calculatrice-question"
	>
		<!-- svelte-ignore a11y_no_static_element_interactions -->
		<div
			class="flex items-center justify-between gap-2"
			onpointerdown={(event) => (swipeStart = event.clientY)}
			onpointerup={swipeDown}
		>
			{#if wide}
				<span class="text-sm font-semibold">Calculatrice</span>
			{:else}
				<Button variant="outline" size="sm" class="h-9" onclick={collapse}>
					<ChevronDown class="size-4" aria-hidden="true" />
					Question
				</Button>
			{/if}
			<span class="flex items-center gap-1">
				{#if app !== null && apps.length > 1}
					<Button variant="ghost" size="sm" onclick={() => (app = null)}>
						<ChevronLeft class="size-4" aria-hidden="true" />
						Applications
					</Button>
				{/if}
				{#if wide}
					<Button
						variant="ghost"
						size="icon"
						class="size-8"
						aria-label="Fermer la calculatrice (Ctrl + K)"
						title="Fermer (Ctrl + K)"
						onclick={close}
					>
						<X class="size-4" aria-hidden="true" />
					</Button>
				{/if}
			</span>
		</div>
		<div class="flex min-h-0 flex-1 flex-col">
			{@render body()}
		</div>
	</div>

	{#if bar}
		<!-- Barre repliée (téléphone) : la dernière ligne ; toucher la remonte. z-50 comme le
		     plein écran : par-dessus le calque d'une séance (`.series-fullscreen`, E121) -->
		<div
			class="fixed inset-x-0 bottom-0 z-50 border-t border-border bg-background pb-[env(safe-area-inset-bottom)] shadow-[0_-2px_8px_rgb(0_0_0/0.08)]"
			data-testid="calculatrice-barre"
		>
			{#if choosing}
				<div
					class="flex flex-col gap-1 border-b border-border p-2"
					role="group"
					aria-label="Copier dans la réponse"
				>
					{#each lastChoices as choice (choice.kind)}
						<button
							type="button"
							class="flex min-h-11 items-center justify-between gap-3 rounded-lg px-3 text-left hover:bg-muted focus-visible:outline-2 focus-visible:outline-ring"
							onclick={() => copy(choice)}
						>
							<span class="text-sm text-muted-foreground">{choice.label}</span>
							<span class="text-lg">{@render math(choice.latex)}</span>
						</button>
					{/each}
				</div>
			{/if}
			<div class="flex h-14 items-stretch">
				<button
					type="button"
					class="flex min-w-0 flex-1 items-center gap-2 px-3 text-left focus-visible:outline-2 focus-visible:outline-ring"
					aria-label="Rouvrir la calculatrice"
					onclick={expand}
				>
					{#if lastLine === undefined}
						<span class="text-muted-foreground">Calculatrice</span>
					{:else}
						<span class="min-w-0 overflow-hidden text-lg whitespace-nowrap text-muted-foreground"
							>{@render math(lastLine.input)}</span
						>
					{/if}
				</button>
				{#if canCopy && lastChoices.length > 0}
					<button
						type="button"
						class="flex shrink-0 items-center gap-1 border-l border-border px-3 text-lg font-semibold hover:bg-muted focus-visible:outline-2 focus-visible:outline-ring"
						aria-label="Copier le résultat dans la réponse"
						aria-expanded={lastChoices.length > 1 ? choosing : undefined}
						onclick={touchValue}
					>
						<ClipboardPaste class="size-4 text-muted-foreground" aria-hidden="true" />
						{@render barResult()}
					</button>
				{:else if barValue !== undefined}
					<span class="flex shrink-0 items-center px-3 text-lg font-semibold">
						{@render barResult()}
					</span>
				{/if}
				<button
					type="button"
					class="flex w-12 shrink-0 items-center justify-center text-muted-foreground hover:bg-muted focus-visible:outline-2 focus-visible:outline-ring"
					aria-label="Fermer la calculatrice"
					onclick={close}
				>
					<X class="size-4" aria-hidden="true" />
				</button>
			</div>
		</div>
	{/if}
</Portal>

<style>
	/* La page laisse la place : jamais par-dessus la question (décision 8) */
	:global(body.calculatrice-panneau) {
		padding-right: 24rem;
	}
	:global(body.calculatrice-barre) {
		padding-bottom: calc(4rem + env(safe-area-inset-bottom));
	}
	/* En séance, la série est un calque fixe (`/automaths/test`) : les marges du `body` ne la
	   bougent pas, c'est le calque qui laisse la place (E121). En bas, il garde aussi celle
	   du clavier de maths (`--keyboard-space`) */
	:global(body.calculatrice-panneau .series-fullscreen) {
		right: 24rem;
	}
	:global(body.calculatrice-barre .series-fullscreen) {
		padding-bottom: calc(4rem + env(safe-area-inset-bottom) + var(--keyboard-space, 0px));
	}
	:global(body.calculatrice-ouverte [data-sous-calculatrice]) {
		display: none;
	}
	/* « Signaler » du serveur de dev : au-dessus de la barre repliée */
	:global(body.calculatrice-barre [data-au-dessus-de-la-barre]) {
		bottom: calc(4.5rem + env(safe-area-inset-bottom));
	}
</style>
