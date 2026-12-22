<!--
	L'application Calculs de la calculatrice (K1 du chantier calculatrice)
	=====================================================================

	L'historique au-dessus, la saisie en bas : le champ « Écriture mathématique »
	de l'Atelier (décision 24), borné par le préréglage (décisions 13 et 22). La
	réponse vient du registre (`calculs.ts`), habillée exacte et approchée
	(décision 14). Toucher une ligne la remet dans la saisie (décision 21) ;
	↑ ↓ rappellent les lignes tapées.

	Le clavier (K2, décisions 6, 8, 27 à 31) : au doigt (téléphone, tablette),
	le clavier entier sous la saisie, jamais celui de MathLive ; tablette à
	l'horizontale, la saisie à gauche et le clavier à droite, sans que le champ
	soit refait (la saisie survit à la rotation). À la souris, les 12 touches de
	l'application sous la saisie, « Pavé » ouvre le clavier entier.

	Les noms (K7) : `a = 5`, `f(x) = …` vont dans la mémoire de la calculatrice,
	montrée en bande « Mémoire » au-dessus de l'historique (Q-K7-2) : toucher un
	nom l'insère dans la saisie, ✕ l'efface. `f(x) = …` sur une f qui existe
	demande avant de la remplacer (décision 32), sous la saisie, sans fenêtre.

	Téléphone couché (le clavier entier est plus haut que l'écran) : clavier
	replié au départ, saisie et historique seuls ; « Clavier » l'ouvre à la
	place de l'historique, la saisie reste visible ; Entrée le replie, pour
	que la réponse se voie. Couché
	en cours de route, le clavier se replie ; redressé, il revient.
-->
<script lang="ts">
	import '#lib/utils/mathlive-styles.ts';
	import { onMount, tick, type Snippet } from 'svelte';
	import { on } from 'svelte/events';
	import KeyboardIcon from '@lucide/svelte/icons/keyboard';
	import XIcon from '@lucide/svelte/icons/x';
	import { Button } from '#lib/components/ui/button/index.ts';
	import NaturalField from '#lib/components/atelier/NaturalField.svelte';
	import CalculatorKeyboard from './CalculatorKeyboard.svelte';
	import { answerText, calculatorMarkup } from '#lib/calculator/markup.ts';
	import {
		runCalculsLine,
		type CalculsEngine,
		type CalculsOutcome
	} from '#lib/calculator/calculs.ts';
	import { nameChipsOf, removeName, savedNamesOf, type NameMemory } from '#lib/calculator/names.ts';
	import {
		CALCULATOR_SHORTCUTS,
		isRepeatedRefusal,
		type KeyAction
	} from '#lib/calculator/keyboard.ts';
	import type { CalculsLine } from '#lib/calculator/storage.ts';
	import {
		acceptedCommands,
		commandStatus,
		type AppId,
		type Preset
	} from '#lib/calculator/presets.ts';
	import { SOLVE_COMMAND } from '#lib/calculator/resoudre.ts';
	import type { AngleUnit } from '#lib/mathAST/cli/core/angle-unit.ts';

	// Types
	interface Props {
		engine: CalculsEngine;
		preset: Preset;
		/** Les noms de cette calculatrice (K7) */
		memory: NameMemory;
		/** La mémoire a changé : ses lignes, à garder (page publique) */
		onnames?: (saved: string[]) => void;
		angleUnit: AngleUnit;
		lines: readonly CalculsLine[];
		ans: string | null;
		/** Une ligne validée, et `Ans` après elle */
		online: (line: CalculsLine, ans: string | null) => void;
		onclear: () => void;
		onangleunit: (unit: AngleUnit) => void;
		/** Sous chaque ligne (K3 : copier dans la réponse) ; `last` : la plus récente */
		lineActions?: Snippet<[line: CalculsLine, last: boolean]>;
		/** Tablette à l'horizontale : deux colonnes ; `false` dans le panneau d'une question */
		allowTwoColumns?: boolean;
		/** Les applications que l'élève voit (une question) : leurs commandes seules sont acceptées */
		apps?: readonly AppId[];
	}

	let {
		engine,
		preset,
		memory,
		onnames,
		angleUnit,
		lines,
		ans,
		online,
		onclear,
		onangleunit,
		lineActions,
		allowTwoColumns = true,
		apps
	}: Props = $props();

	// Constantes
	/** Au doigt : téléphone et tablette */
	const TOUCH_QUERY = '(pointer: coarse)';
	/** Tablette à l'horizontale : deux colonnes (décision 8) ; pas un téléphone couché (hauteur) */
	const TWO_COLUMNS_QUERY =
		'(pointer: coarse) and (orientation: landscape) and (min-width: 768px) and (min-height: 600px)';
	/** Téléphone couché : l'écran trop bas pour l'historique et le clavier ensemble */
	const LYING_QUERY = '(pointer: coarse) and (orientation: landscape) and (max-height: 599px)';

	// Variables
	let latex = $state('');
	let historyElement = $state<HTMLOListElement>();
	let field = $state<NaturalField>();
	let touch = $state(false);
	let twoColumns = $state(false);
	let lying = $state(false);
	/** Au doigt : clavier caché par ⌄ ; à la souris : « Pavé » ouvert */
	let keyboardHidden = $state(false);
	let padOpen = $state(false);
	/** Change à chaque geste de la mémoire : la bande se relit */
	let namesVersion = $state(0);
	/** Décision 32 : f existe déjà, la ligne attend « Remplacer f » ou « Annuler » */
	let confirming = $state<{ input: string; name: string; current: string } | null>(null);

	const words = $derived(engine.presetWords[preset]);
	const commands = $derived(
		acceptedCommands(preset, apps).filter((french) => words.some((word) => word.french === french))
	);
	/** Décision 32 : « Résoudre » s'ajoute à la question quand l'application est là (K9-N4) */
	const canSolve = $derived(commandStatus(SOLVE_COMMAND, preset, apps) === 'accepted');
	/** La question « Remplacer f ? » ne vaut que pour la ligne du champ : corrigée, elle se ferme */
	const pending = $derived(
		confirming !== null && latex.trim() === confirming.input.trim() ? confirming : null
	);
	// Au doigt, la question « Remplacer f ? » replie le clavier entier : sinon il
	// recouvre la saisie (sonde iPhone de K7) ; il revient une fois qu'on a choisi
	const keyboardMode = $derived<'full' | 'block' | null>(
		touch ? (keyboardHidden || pending !== null ? null : 'full') : padOpen ? 'full' : 'block'
	);
	/** Au doigt, RAD / DEG et « Tout effacer » vont dans la barre fine : l'historique garde sa place */
	const keyboardInBar = $derived(touch && keyboardMode === 'full');
	/** Couché, clavier ouvert : il prend la place de l'historique */
	const historyHidden = $derived(lying && keyboardMode !== null);
	const chips = $derived.by(() => {
		void namesVersion;
		return nameChipsOf(memory);
	});

	// Fonctions
	function handleSubmit(typed: string): boolean {
		confirming = null;
		const outcome = runCalculsLine(typed, { engine, preset, memory, angleUnit, ans, apps });
		if (outcome.kind === 'confirm') {
			// Rien n'est rangé ni écrit : la ligne reste dans le champ, la question dessous
			confirming = { input: typed, name: outcome.name, current: outcome.current };
			return false;
		}
		// Couché, le clavier cache l'historique : il se replie pour montrer la réponse ou le
		// refus (David, 2026-12-03) ; « Clavier » le rouvre pour le calcul suivant
		if (lying) keyboardHidden = true;
		return record(typed, outcome);
	}

	/** Écrire la ligne dans l'historique ; `false` : elle reste dans le champ. */
	function record(typed: string, outcome: Exclude<CalculsOutcome, { kind: 'confirm' }>): boolean {
		// Entrée répétée sur une ligne refusée : l'historique ne se remplit pas
		if (outcome.kind === 'refusal' && isRepeatedRefusal(lines, { input: typed, outcome })) {
			return false;
		}
		if (outcome.kind === 'answer') {
			const { ans: nextAns, ...shown } = outcome;
			online({ input: typed, outcome: shown }, nextAns);
		} else {
			online({ input: typed, outcome }, ans);
		}
		if (outcome.kind === 'stored') namesChanged();
		// Q11 : après un refus, la ligne reste dans le champ, à corriger
		return outcome.kind !== 'refusal';
	}

	function namesChanged() {
		namesVersion += 1;
		onnames?.(savedNamesOf(memory));
	}

	/** « Remplacer f » : la ligne rejouée, qui remplace cette fois. */
	function confirmReplace() {
		if (pending === null) return;
		const { input } = pending;
		confirming = null;
		const outcome = runCalculsLine(input, {
			engine,
			preset,
			memory,
			angleUnit,
			ans,
			replace: true,
			apps
		});
		if (outcome.kind === 'confirm') return;
		if (lying) keyboardHidden = true;
		if (record(input, outcome)) latex = '';
	}

	/** « Résoudre » (décision 32, K9-N4) : la ligne devient `résoudre f(x) = 0`, f gardée. */
	function confirmSolve() {
		if (pending === null) return;
		const input = `\\text{${SOLVE_COMMAND} }${pending.input.trim()}`;
		confirming = null;
		const outcome = runCalculsLine(input, { engine, preset, memory, angleUnit, ans, apps });
		if (outcome.kind === 'confirm') return;
		if (lying) keyboardHidden = true;
		if (record(input, outcome)) latex = '';
	}

	/** ✕ d'un nom : effacé, avec ce qui le cite. */
	function forget(name: string) {
		removeName(memory, name);
		confirming = null;
		namesChanged();
	}

	/** Toucher un nom : il entre dans la saisie (`f(▢)` pour une fonction). */
	function insertName(insert: string) {
		press({ kind: 'insert', latex: insert });
	}

	function press(action: KeyAction) {
		field?.press(action);
	}

	/** Au doigt, toucher la saisie rouvre un clavier caché. */
	function showKeyboard() {
		keyboardHidden = false;
	}

	/** « Reprendre le calcul » : la ligne revient dans la saisie. */
	function resume(line: CalculsLine) {
		latex = line.input;
		document.querySelector<HTMLElement>('.calculatrice-saisie math-field')?.focus();
	}

	onMount(() => {
		const touchQuery = window.matchMedia(TOUCH_QUERY);
		const columnsQuery = window.matchMedia(TWO_COLUMNS_QUERY);
		const lyingQuery = window.matchMedia(LYING_QUERY);
		const read = () => {
			touch = touchQuery.matches;
			twoColumns = allowTwoColumns && columnsQuery.matches;
			// Le clavier se replie en se couchant, revient en se redressant
			if (lyingQuery.matches !== lying) keyboardHidden = lyingQuery.matches;
			lying = lyingQuery.matches;
		};
		read();
		const stops = [
			on(touchQuery, 'change', read),
			on(columnsQuery, 'change', read),
			on(lyingQuery, 'change', read)
		];
		return () => stops.forEach((stop) => stop());
	});

	// La dernière ligne reste visible ; lue par la DERNIÈRE ligne, pas la longueur,
	// qui ne bouge plus une fois les 100 lignes atteintes (revue de K1)
	$effect(() => {
		void lines.at(-1);
		tick().then(() => {
			historyElement?.lastElementChild?.scrollIntoView({ block: 'nearest' });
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

{#snippet barStart()}
	{@render angleAndClear('h-11')}
{/snippet}

{#snippet angleAndClear(height: string)}
	<span class="flex items-center gap-1">
		{#if preset === 'lycee'}
			<Button
				variant="outline"
				size="sm"
				class="{height} px-2 font-mono text-xs"
				aria-label={angleUnit === 'rad'
					? 'Angles en radians : passer en degrés'
					: 'Angles en degrés : passer en radians'}
				onpointerdown={(event: PointerEvent) => event.preventDefault()}
				onclick={() => onangleunit(angleUnit === 'rad' ? 'deg' : 'rad')}
			>
				{angleUnit === 'rad' ? 'RAD' : 'DEG'}
			</Button>
		{/if}
		{#if lines.length > 0}
			<Button
				variant="ghost"
				size="sm"
				class="{height} text-xs"
				onpointerdown={(event: PointerEvent) => event.preventDefault()}
				onclick={onclear}>Tout effacer</Button
			>
		{/if}
	</span>
{/snippet}

<div
	class="calculatrice-calculs min-h-0 flex-1 {twoColumns && keyboardMode !== null
		? 'grid grid-cols-2 items-end gap-4'
		: 'flex flex-col gap-2'}"
	data-colonnes={twoColumns && keyboardMode !== null ? 2 : 1}
>
	<div class="flex min-h-0 flex-1 flex-col {twoColumns ? 'h-full' : ''}">
		{#if chips.length > 0}
			<div
				class="flex shrink-0 items-center gap-1.5 overflow-x-auto border-b border-border pb-2 {historyHidden
					? 'hidden'
					: ''}"
				role="group"
				aria-label="Mémoire"
			>
				<span class="shrink-0 text-xs text-muted-foreground">Mémoire</span>
				{#each chips as chip (chip.name)}
					<span
						class="calculatrice-nom flex shrink-0 items-center rounded-full border border-border bg-muted/40"
					>
						<button
							type="button"
							class="rounded-l-full py-0.5 pr-1 pl-2.5 text-sm hover:bg-muted focus-visible:outline-2 focus-visible:outline-ring"
							title="Insérer {chip.name}"
							onpointerdown={(event: PointerEvent) => event.preventDefault()}
							onclick={() => insertName(chip.insert)}
						>
							<span class="sr-only">Insérer {chip.name} : </span>{@render math(chip.latex)}
						</button>
						<button
							type="button"
							class="flex size-7 items-center justify-center rounded-r-full text-muted-foreground hover:bg-muted hover:text-foreground focus-visible:outline-2 focus-visible:outline-ring"
							aria-label="Effacer {chip.name}"
							onpointerdown={(event: PointerEvent) => event.preventDefault()}
							onclick={() => forget(chip.name)}
						>
							<XIcon class="size-3.5" aria-hidden="true" />
						</button>
					</span>
				{/each}
			</div>
		{/if}
		<!-- Couché, clavier ouvert : l'historique se cache (sa place et son défilement restent) -->
		{#if lines.length === 0}
			<p class="flex-1 {historyHidden ? 'hidden' : ''} px-1 py-6 text-center text-muted-foreground">
				Tape un calcul, puis Entrée. <span class="whitespace-nowrap"
					>« aide » pour en savoir plus.</span
				>
			</p>
		{:else}
			<ol
				bind:this={historyElement}
				class="min-h-0 flex-1 space-y-1 overflow-y-auto py-2 {historyHidden ? 'hidden' : ''}"
				aria-label="Historique des calculs"
			>
				{#each lines as line, index (index)}
					<li class="group">
						<button
							type="button"
							class="w-full rounded-lg px-2 py-1.5 text-left hover:bg-muted focus-visible:outline-2 focus-visible:outline-ring"
							title="Reprendre le calcul"
							onclick={() => resume(line)}
						>
							<span class="sr-only">Reprendre le calcul : </span>
							<span class="block text-lg">{@render math(line.input)}</span>
							{#if line.outcome.kind === 'answer'}
								{@const { exact, relation, approx, text, note } = line.outcome}
								<span class="block text-right text-lg font-semibold">
									{#if text !== undefined}
										<span class="font-mono text-base font-normal whitespace-pre-wrap"
											>{answerText(text)}</span
										>
									{:else}
										{#if exact !== undefined}{@render math(exact)}{/if}
										{#if approx !== undefined}
											<!-- Seule, la valeur est LA réponse : le même style qu’une exacte (essais de David, 2026-12-06) -->
											<span
												class={exact === undefined
													? undefined
													: 'font-normal text-muted-foreground'}
											>
												{exact === undefined && relation === '=' ? '' : relation}
												{@render math(approx)}</span
											>
										{/if}
									{/if}
								</span>
								{#if note !== undefined}
									<span class="block text-right text-sm text-muted-foreground"
										>{answerText(note)}</span
									>
								{/if}
							{:else if line.outcome.kind === 'stored'}
								<span class="block text-right text-sm text-muted-foreground"
									>{line.outcome.message}</span
								>
							{:else if line.outcome.kind === 'refusal'}
								<span class="block text-right text-sm text-destructive">{line.outcome.message}</span
								>
							{:else}
								<span class="block space-y-0.5 text-sm text-muted-foreground">
									{#each line.outcome.lines as helpLine, helpIndex (helpIndex)}
										<span class="block">{helpLine}</span>
									{/each}
								</span>
							{/if}
						</button>
						{@render lineActions?.(line, index === lines.length - 1)}
					</li>
				{/each}
			</ol>
		{/if}

		<div class="calculatrice-saisie space-y-1 {historyHidden ? '' : 'border-t border-border pt-2'}">
			{#if !keyboardInBar}
				<div class="flex items-center justify-between gap-2">
					{@render angleAndClear('h-7')}
					{#if touch && keyboardHidden}
						<Button variant="outline" size="sm" class="h-7 text-xs" onclick={showKeyboard}>
							<KeyboardIcon class="size-4" aria-hidden="true" />
							Clavier
						</Button>
					{:else if !touch}
						<Button
							variant={padOpen ? 'secondary' : 'outline'}
							size="sm"
							class="h-7 text-xs"
							aria-pressed={padOpen}
							onclick={() => (padOpen = !padOpen)}
						>
							<KeyboardIcon class="size-4" aria-hidden="true" />
							Pavé
						</Button>
					{/if}
				</div>
			{/if}
			{#if pending !== null}
				<div
					class="space-y-2 rounded-lg border border-border bg-muted/40 p-2 text-sm"
					role="group"
					aria-label="Remplacer {pending.name} ?"
				>
					<p>
						<span class="font-semibold">{pending.name}</span> est déjà définie :
						{@render math(pending.current)}.
					</p>
					<div class="flex flex-wrap gap-2">
						<Button
							size="sm"
							onpointerdown={(event: PointerEvent) => event.preventDefault()}
							onclick={confirmReplace}>Remplacer {pending.name}</Button
						>
						{#if canSolve}
							<Button
								variant="secondary"
								size="sm"
								onpointerdown={(event: PointerEvent) => event.preventDefault()}
								onclick={confirmSolve}>Résoudre</Button
							>
						{/if}
						<Button
							variant="outline"
							size="sm"
							onpointerdown={(event: PointerEvent) => event.preventDefault()}
							onclick={() => (confirming = null)}>Annuler</Button
						>
					</div>
				</div>
			{/if}
			<!-- Couché, seul « Clavier » l'ouvre : ouvert au toucher de la saisie, il remontait
			     la saisie sous le doigt et le même toucher tapait la touche arrivée là (revue) -->
			<!-- svelte-ignore a11y_no_static_element_interactions -->
			<div onpointerdown={() => !lying && showKeyboard()}>
				<NaturalField
					bind:this={field}
					{words}
					history={() => lines.map((line) => line.input)}
					bind:latex
					onsubmit={handleSubmit}
					label="Saisie de la calculatrice"
					focusOnMount
					mathliveKeyboard={false}
					extraShortcuts={CALCULATOR_SHORTCUTS}
				/>
			</div>
		</div>
	</div>
	{#if keyboardMode !== null}
		<CalculatorKeyboard
			{preset}
			{commands}
			mode={keyboardMode}
			onpress={press}
			onhide={touch ? () => (keyboardHidden = true) : undefined}
			barStart={keyboardInBar ? barStart : undefined}
			wide={lying}
		/>
	{/if}
</div>
