<!--
	Le clavier virtuel de la calculatrice (K2 du chantier calculatrice)
	==================================================================

	Décisions 27 à 29 et 31, maquettes C, C collège, C Outils et Ordinateur (b) :

	- `full` (téléphone, tablette, « Pavé » à l'ordinateur) : barre fine (◀ ▶ ▢→
	  et cacher), les 12 touches de l'application, puis le pavé fixe 4 × 6 ;
	- `block` (ordinateur) : les 12 touches seules, chacune avec ce qu'on tape au
	  clavier pour l'obtenir ; chiffres et opérations au clavier physique.

	Téléphone couché (`wide`) : l'écran est bas, la barre fine et les 12 touches
	à gauche, le pavé à droite ; quatre rangées de touches de 44 px de chaque côté.

	« Outils » remplace les touches par une liste par familles ; toucher une
	entrée l'insère et ramène le clavier. Les touches ne prennent pas le focus
	(`pointerdown` empêché) : le curseur reste dans la saisie.
-->
<script lang="ts">
	import type { Snippet } from 'svelte';
	import ChevronDown from '@lucide/svelte/icons/chevron-down';
	import {
		appBlock,
		fixedPad,
		toolFamilies,
		type CalculatorKey,
		type KeyAction
	} from '#lib/calculator/keyboard.ts';
	import type { AppId, Preset } from '#lib/calculator/presets.ts';

	// Types
	interface Props {
		preset: Preset;
		/** Les commandes acceptées dans ce préréglage (`acceptedCommands`) */
		commands: readonly string[];
		mode: 'full' | 'block';
		onpress: (action: KeyAction) => void;
		/** Cacher le clavier (barre fine, mode `full`) */
		onhide?: () => void;
		/** Le début de la barre fine (RAD / DEG, « Tout effacer ») */
		barStart?: Snippet;
		/** Téléphone couché : les 12 touches à gauche, le pavé à droite (mode `full`) */
		wide?: boolean;
		/** Le bloc et la touche de l’application : Calculs (et Fonctions), Statistiques (⇥) ou Résoudre */
		app?: AppId;
	}

	let {
		preset,
		commands,
		mode,
		onpress,
		onhide,
		barStart,
		wide = false,
		app = 'calculs'
	}: Props = $props();

	// Constantes
	const BAR_KEYS: readonly CalculatorKey[] = [
		{
			label: '◀',
			name: 'Curseur à gauche',
			action: { kind: 'command', command: 'moveToPreviousChar' }
		},
		{
			label: '▶',
			name: 'Curseur à droite',
			action: { kind: 'command', command: 'moveToNextChar' }
		},
		{
			label: '▢→',
			name: 'Case suivante',
			action: { kind: 'command', command: 'moveToNextPlaceholder' }
		}
	];

	// Variables
	let toolsOpen = $state(false);

	const block = $derived(appBlock(preset, app));
	const pad = $derived(fixedPad(preset, app));
	const families = $derived(toolFamilies(preset, commands, app));

	// Fonctions
	function press(key: CalculatorKey) {
		if (key.action.kind === 'tools') {
			toolsOpen = true;
			return;
		}
		onpress(key.action);
		toolsOpen = false;
	}

	/** Le curseur reste dans la saisie : la touche ne prend pas le focus. */
	function keepFocus(event: PointerEvent) {
		event.preventDefault();
	}

	/** Le fond d'une touche : chiffres en blanc, opérations en gris clair, l'action en accent. */
	function tone(key: CalculatorKey): string {
		if (key.action.kind === 'submit') return 'bg-primary text-primary-foreground font-semibold';
		if (key.action.kind === 'tools') return 'calc-key-tools font-semibold';
		if (key.action.kind === 'command' || key.action.kind === 'grid') return 'calc-key-action';
		if (key.accent) return 'bg-background text-primary font-semibold';
		return /^[\d,]$/.test(key.label) ? 'bg-background' : 'calc-key-operator';
	}
</script>

{#snippet keycap(key: CalculatorKey, height: string, shortcut: boolean)}
	<button
		type="button"
		class="calc-key flex flex-col items-center justify-center rounded-lg px-0.5 leading-tight focus-visible:outline-2 focus-visible:outline-ring {height} {tone(
			key
		)} {key.wide ? 'col-span-2' : ''}"
		aria-label={key.name}
		title={shortcut && key.shortcut ? `${key.name} (${key.shortcut})` : undefined}
		onpointerdown={keepFocus}
		onclick={() => press(key)}
	>
		<span class="whitespace-nowrap {[...key.label].length > 3 ? 'text-sm' : ''}">{key.label}</span>
		{#if shortcut && key.shortcut}
			<span class="font-mono text-[0.6875rem] text-muted-foreground">{key.shortcut}</span>
		{/if}
	</button>
{/snippet}

{#snippet bar()}
	<!-- Couché, la colonne est étroite : RAD / DEG et « Tout effacer » au-dessus des flèches -->
	<div class="flex items-center gap-1.5 {wide ? 'flex-wrap justify-end' : ''}">
		<span class={wide ? 'basis-full' : 'mr-auto'}>{@render barStart?.()}</span>
		{#each BAR_KEYS as key (key.label)}
			{@render keycap(key, 'h-11 w-12', false)}
		{/each}
		{#if onhide}
			<button
				type="button"
				class="flex h-11 w-11 items-center justify-center rounded-lg text-muted-foreground hover:bg-muted focus-visible:outline-2 focus-visible:outline-ring"
				aria-label="Cacher le clavier"
				onpointerdown={keepFocus}
				onclick={onhide}
			>
				<ChevronDown class="size-5" aria-hidden="true" />
			</button>
		{/if}
	</div>
{/snippet}

{#snippet appKeys()}
	<div
		class="grid grid-cols-6 gap-x-1.5 gap-y-1"
		role="group"
		aria-label="Touches de l’application"
	>
		{#each block as key (key.label)}
			{@render keycap(key, mode === 'full' ? 'h-11' : 'h-12', mode === 'block')}
		{/each}
	</div>
{/snippet}

{#snippet padKeys()}
	<div class="grid grid-cols-6 gap-x-1.5 gap-y-1" role="group" aria-label="Pavé">
		{#each pad as key (key.label)}
			{@render keycap(key, 'h-11', false)}
		{/each}
	</div>
{/snippet}

<div
	class="calc-keyboard flex flex-col gap-1 rounded-xl {wide ? 'p-1.5' : 'p-2'} {mode === 'full'
		? 'calc-keyboard-full'
		: ''} {mode === 'full' && wide ? 'calc-keyboard-wide' : ''}"
	role="group"
	aria-label="Clavier de la calculatrice"
	data-mode={mode}
>
	{#if toolsOpen}
		<div class="flex items-center justify-between gap-2">
			<button
				type="button"
				class="calc-key-tools h-11 rounded-full px-3 text-sm font-semibold focus-visible:outline-2 focus-visible:outline-ring"
				onpointerdown={keepFocus}
				onclick={() => (toolsOpen = false)}
			>
				‹ Clavier
			</button>
			<span class="text-xs text-muted-foreground">Toucher insère et revient au clavier</span>
		</div>
		<div
			class="calc-tools min-h-0 space-y-3 overflow-y-auto pb-1"
			role="group"
			aria-label="Liste des outils"
		>
			{#each families as family (family.title)}
				{#if family.keys.length > 0}
					<section class="space-y-1" aria-label={family.title}>
						<p
							class="text-[0.6875rem] font-bold tracking-wide text-muted-foreground uppercase"
							aria-hidden="true"
						>
							{family.title}
						</p>
						<div class="flex flex-wrap gap-1.5">
							{#each family.keys as key (key.label)}
								<button
									type="button"
									class="calc-key h-11 min-w-11 rounded-lg bg-background px-3 focus-visible:outline-2 focus-visible:outline-ring"
									aria-label={key.name}
									onpointerdown={keepFocus}
									onclick={() => press(key)}
								>
									{key.label}
								</button>
							{/each}
						</div>
					</section>
				{/if}
			{/each}
		</div>
	{:else}
		{#if mode === 'full' && wide}
			<div class="grid grid-cols-2 items-start gap-3">
				<div class="flex min-w-0 flex-col gap-1">
					{@render bar()}
					{@render appKeys()}
				</div>
				{@render padKeys()}
			</div>
		{:else}
			{#if mode === 'full'}
				{@render bar()}
			{/if}
			{@render appKeys()}
			{#if mode === 'full'}
				<div class="mx-1 h-px bg-border"></div>
				{@render padKeys()}
			{/if}
		{/if}
	{/if}
</div>

<style>
	.calc-keyboard {
		background: color-mix(in oklab, var(--color-muted) 80%, var(--color-border));
	}
	.calc-key {
		touch-action: manipulation;
		user-select: none;
		-webkit-user-select: none;
		font-size: 1.0625rem;
	}
	.calc-key:active {
		filter: brightness(0.92);
	}
	.calc-key-operator {
		background: color-mix(in oklab, var(--color-background) 60%, var(--color-muted));
	}
	.calc-key-action {
		background: color-mix(in oklab, var(--color-muted) 40%, var(--color-border));
	}
	.calc-key-tools {
		background: color-mix(in oklab, var(--color-primary) 14%, var(--color-background));
		color: var(--color-primary);
		font-size: 0.875rem;
	}
	/* Les Outils gardent la hauteur du clavier : la saisie ne saute pas */
	.calc-keyboard-full .calc-tools {
		height: 21rem;
	}
	/* Ordinateur (clavier en bloc) : la liste défile sous la saisie au lieu de l'écraser (V229) */
	.calc-keyboard:not(.calc-keyboard-full) .calc-tools {
		max-height: min(21rem, 40dvh);
	}
	/* Couché : quatre rangées de touches, moins la ligne « ‹ Clavier » */
	.calc-keyboard-wide .calc-tools {
		height: 8.75rem;
	}
</style>
