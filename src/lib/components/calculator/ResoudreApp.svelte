<!--
	L'application Résoudre de la calculatrice (K9a du chantier calculatrice)
	=======================================================================

	Décision 20, phase 0 de K9 (validée par David le 2026-12-06) : équations et
	inéquations à une inconnue, au lycée. La saisie prend l'équation ; les
	cases « de » et « à » (Q-K9-3 (a)), facultatives, bornes comprises, la
	restreignent. ↵ envoie au registre la ligne `résoudre … dans [de ; à]`, la
	même que dans Calculs (`solveLineOf`, `runCalculsLine`) : la réponse et ses
	refus sont les siens. Les résolutions s'empilent comme les calculs
	(Q-K9-6 (a)) ; en toucher une la remet dans la saisie, bornes comprises.

	K9b (phase 0 validée le 2026-12-06) : le bouton « + une équation » ouvre
	une deuxième équation (Q-K9b-2 (a)) ; deux équations font un système 2 × 2,
	sans intervalle (les cases « de » et « à » disparaissent) ; « − » revient à
	une seule. La ligne envoyée : `résoudre … et …`.

	Une case touchée s'écrit dans la saisie (son `NaturalField` et son clavier),
	comme dans Probabilités ; l'équation en cours attend, puis revient.
-->
<script lang="ts">
	import '#lib/utils/mathlive-styles.ts';
	import { onMount, tick } from 'svelte';
	import { on } from 'svelte/events';
	import ClipboardPaste from '@lucide/svelte/icons/clipboard-paste';
	import KeyboardIcon from '@lucide/svelte/icons/keyboard';
	import Minus from '@lucide/svelte/icons/minus';
	import Plus from '@lucide/svelte/icons/plus';
	import { Button } from '#lib/components/ui/button/index.ts';
	import NaturalField from '#lib/components/atelier/NaturalField.svelte';
	import CalculatorKeyboard from './CalculatorKeyboard.svelte';
	import { calculatorMarkup } from '#lib/calculator/markup.ts';
	import { speakLatexInFrench } from '#lib/utils/formula-speech/french.ts';
	import { runCalculsLine, type CalculsEngine } from '#lib/calculator/calculs.ts';
	import type { NameMemory } from '#lib/calculator/names.ts';
	import {
		MAX_BOUND_LENGTH,
		requestOf,
		solveLineOf,
		withSolveLine,
		type ResoudreSettings
	} from '#lib/calculator/resoudre.ts';
	import {
		CALCULATOR_SHORTCUTS,
		isRepeatedRefusal,
		type KeyAction
	} from '#lib/calculator/keyboard.ts';
	import { acceptedCommands, type AppId, type Preset } from '#lib/calculator/presets.ts';
	import { copyChoices, type CopyChoice } from '#lib/calculator/question.ts';
	import type { CalculsLine } from '#lib/calculator/storage.ts';
	import type { AngleUnit } from '#lib/mathAST/cli/core/angle-unit.ts';

	// Types
	type Editing = 'equation' | 'second' | 'from' | 'to';

	interface Props {
		engine: CalculsEngine;
		preset: Preset;
		/** Les noms de Calculs (K7) : `a`, `f` servent dans l'équation */
		memory: NameMemory;
		angleUnit: AngleUnit;
		onangleunit: (unit: AngleUnit) => void;
		/** Les résolutions et les bornes, telles que tapées */
		settings: ResoudreSettings;
		onsettings: (settings: ResoudreSettings) => void;
		/** Les applications que l'élève voit (une question) */
		apps?: readonly AppId[];
		/** Dans une question : copier une valeur dans la réponse */
		oncopy?: (latex: string) => void;
	}

	let {
		engine,
		preset,
		memory,
		angleUnit,
		onangleunit,
		settings,
		onsettings,
		apps,
		oncopy
	}: Props = $props();

	// Constantes
	const TOUCH_QUERY = '(pointer: coarse)';
	const LABELS: Readonly<Record<Editing, string>> = {
		equation: 'Équation ou inéquation',
		second: 'Deuxième équation',
		from: 'De',
		to: 'À'
	};
	const COPY_LABELS: Readonly<Record<CopyChoice['kind'], string>> = {
		exact: 'exacte',
		approx: 'approchée',
		decimal: 'décimale'
	};

	// Variables
	let editing = $state<Editing>('equation');
	let latex = $state('');
	/** L'équation en cours, le temps qu'une borne (ou la deuxième équation) s'écrive */
	let draft = $state('');
	/** Un système : deux équations (K9b) */
	let system = $state(false);
	/** La deuxième équation, le temps que la première s'écrive */
	let secondDraft = $state('');
	let notice = $state<string | null>(null);
	let field = $state<NaturalField>();
	let historyElement = $state<HTMLOListElement>();
	let touch = $state(false);
	/** Au doigt : clavier caché par ⌄ ; à la souris : « Pavé » ouvert */
	let keyboardHidden = $state(false);
	let padOpen = $state(false);

	const words = $derived(engine.presetWords[preset]);
	const commands = $derived(acceptedCommands(preset, apps));
	const hasInterval = $derived(settings.from !== '' || settings.to !== '');
	const fieldLabel = $derived(
		editing === 'equation' && system ? 'Première équation' : LABELS[editing]
	);
	const keyboardMode = $derived<'full' | 'block' | null>(
		touch ? (keyboardHidden ? null : 'full') : padOpen ? 'full' : 'block'
	);

	// Fonctions
	function handleSubmit(typed: string): boolean {
		notice = null;
		if (editing === 'from' || editing === 'to') return submitBound(editing, typed.trim());
		if (system) return submitSystem(typed);
		const line = solveLineOf({ equation: typed, from: settings.from, to: settings.to });
		if (!line.ok) {
			notice = line.message;
			return false;
		}
		return solveLine(line.latex);
	}

	/**
	 * Un système (K9b) : la première équation validée appelle la deuxième si elle
	 * est vide ; sinon les deux partent ensemble, et la saisie se vide.
	 */
	function submitSystem(typed: string): boolean {
		const first = editing === 'equation' ? typed : draft;
		const second = editing === 'second' ? typed : secondDraft;
		if (editing === 'equation' && first.trim() !== '' && second.trim() === '') {
			draft = typed;
			editing = 'second';
			latex = '';
			return false;
		}
		const line = solveLineOf({ equation: first, second, from: '', to: '' });
		if (!line.ok) {
			notice = line.message;
			// La première manque : la saisie y revient, la deuxième attend (V234)
			if (editing === 'second' && first.trim() === '') {
				secondDraft = typed;
				editing = 'equation';
				latex = '';
			}
			return false;
		}
		if (!solveLine(line.latex)) return false;
		draft = '';
		secondDraft = '';
		if (editing === 'equation') return true;
		editing = 'equation';
		latex = '';
		return false;
	}

	/** La ligne au registre, gardée dans l'historique ; `true` : la saisie se vide. */
	function solveLine(source: string): boolean {
		const outcome = runCalculsLine(source, {
			engine,
			preset,
			memory,
			angleUnit,
			ans: null,
			apps
		});
		// Une ligne `résoudre` ne définit rien : ni « Remplacer f ? », ni nom gardé
		if (outcome.kind === 'confirm' || outcome.kind === 'stored') return false;
		const shown: CalculsLine =
			outcome.kind === 'answer'
				? { input: source, outcome: withoutAns(outcome) }
				: { input: source, outcome };
		if (isRepeatedRefusal(settings.lines, shown)) return false;
		onsettings(withSolveLine(settings, shown));
		// Après un refus, l'équation reste dans la saisie, à corriger
		return outcome.kind !== 'refusal';
	}

	function withoutAns<T extends { ans: string | null }>(outcome: T): Omit<T, 'ans'> {
		const { ans: _ans, ...shown } = outcome;
		return shown;
	}

	/** Une borne validée : « de » appelle « à » s'il est vide, sinon l'équation revient. */
	function submitBound(key: 'from' | 'to', typed: string): boolean {
		if (typed.length > MAX_BOUND_LENGTH) {
			notice = 'Cette borne est trop longue.';
			return false;
		}
		onsettings({ ...settings, [key]: typed });
		if (key === 'from' && settings.to === '') {
			editing = 'to';
			latex = '';
		} else {
			backToEquation();
		}
		// `false` : le champ ne se vide pas derrière nous, l'équation reprise y reste
		return false;
	}

	function startBound(key: 'from' | 'to') {
		notice = null;
		if (editing === 'equation') draft = latex;
		editing = key;
		latex = settings[key];
	}

	function backToEquation() {
		notice = null;
		editing = 'equation';
		latex = draft;
	}

	/**
	 * « + une équation » : la deuxième équation s'écrit, la première attend ; la
	 * première vide, elle reste à écrire.
	 */
	function addEquation() {
		notice = null;
		system = true;
		// La première est vide : elle s'écrit d'abord (V234)
		if (latex.trim() === '') return;
		draft = latex;
		editing = 'second';
		latex = secondDraft;
	}

	/** « − » : une seule équation, la première revient. */
	function removeEquation() {
		notice = null;
		system = false;
		secondDraft = '';
		if (editing !== 'equation') {
			editing = 'equation';
			latex = draft;
		}
	}

	/** Passer d'une équation du système à l'autre. */
	function switchEquation() {
		notice = null;
		if (editing === 'equation') {
			draft = latex;
			editing = 'second';
			latex = secondDraft;
		} else {
			secondDraft = latex;
			editing = 'equation';
			latex = draft;
		}
	}

	function clearInterval() {
		onsettings({ ...settings, from: '', to: '' });
		if (editing !== 'equation') backToEquation();
	}

	function clearLines() {
		onsettings({ ...settings, lines: [] });
	}

	/** Toucher une résolution : son équation dans la saisie, ses bornes dans les cases. */
	function resume(line: CalculsLine) {
		const request = requestOf(line.input);
		if (request === null) return;
		onsettings({ ...settings, from: request.from, to: request.to });
		notice = null;
		editing = 'equation';
		latex = request.equation;
		system = (request.second ?? '') !== '';
		secondDraft = request.second ?? '';
		document.querySelector<HTMLElement>('.calculatrice-resoudre math-field')?.focus();
	}

	function press(action: KeyAction) {
		field?.press(action);
	}

	function spoken(value: string): string {
		return value === '' ? 'vide' : speakLatexInFrench(value);
	}

	onMount(() => {
		const touchQuery = window.matchMedia(TOUCH_QUERY);
		const read = () => (touch = touchQuery.matches);
		read();
		return on(touchQuery, 'change', read);
	});

	// La dernière résolution reste visible
	$effect(() => {
		void settings.lines.at(-1);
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

{#snippet boundButton(key: 'from' | 'to')}
	<Button
		variant={editing === key ? 'secondary' : 'outline'}
		size="sm"
		class="h-8 min-w-12 gap-1.5 text-xs"
		aria-label="{LABELS[key]} : {spoken(settings[key])}, modifier"
		onpointerdown={(event: PointerEvent) => event.preventDefault()}
		onclick={() => startBound(key)}
	>
		{#if settings[key] === ''}
			<span class="text-muted-foreground">{key === 'from' ? 'de' : 'à'}</span>
		{:else}
			{@render math(settings[key])}
		{/if}
	</Button>
{/snippet}

<div class="calculatrice-resoudre flex min-h-0 flex-1 flex-col gap-2">
	{#if settings.lines.length === 0}
		<p class="flex-1 px-1 py-6 text-center text-muted-foreground">
			Tape une équation ou une inéquation, comme x² − 4x + 1 = 3, puis Entrée.
		</p>
	{:else}
		<ol
			bind:this={historyElement}
			class="min-h-0 flex-1 space-y-1 overflow-y-auto py-2"
			aria-label="Résolutions"
		>
			{#each settings.lines as line, index (index)}
				{@const request = requestOf(line.input)}
				{@const choices = oncopy === undefined ? [] : copyChoices(line.outcome)}
				<li>
					<button
						type="button"
						class="w-full rounded-lg px-2 py-1.5 text-left hover:bg-muted focus-visible:outline-2 focus-visible:outline-ring"
						title="Reprendre"
						onclick={() => resume(line)}
					>
						<span class="sr-only">Reprendre : </span>
						<span class="block text-lg">
							{#if request?.second !== undefined}
								<!-- Un système : ses deux équations l'une sous l'autre -->
								<span class="inline-flex flex-col border-l-2 border-foreground/60 pl-2">
									<span>{@render math(request.equation)}</span>
									<span>{@render math(request.second)}</span>
								</span>
							{:else}
								{@render math(request?.equation ?? line.input)}
							{/if}
							{#if request !== null && request.from !== ''}
								<span class="text-sm text-muted-foreground">
									sur {@render math(`[${request.from} ; ${request.to}]`)}</span
								>
							{/if}
						</span>
						{#if line.outcome.kind === 'answer'}
							{@const { exact, relation, approx, note } = line.outcome}
							<span class="block text-right text-lg font-semibold">
								{#if exact !== undefined}{@render math(exact)}{/if}
								{#if approx !== undefined}
									<!-- Seule, la valeur est LA réponse : le même style qu’une exacte (essais de David, 2026-12-06) -->
									<span
										class={exact === undefined ? undefined : 'font-normal text-muted-foreground'}
									>
										{relation}
										{@render math(approx)}</span
									>
								{/if}
							</span>
							{#if note !== undefined}
								<span class="block text-right text-sm text-muted-foreground">{note}</span>
							{/if}
						{:else if line.outcome.kind === 'refusal'}
							<span class="block text-right text-sm text-destructive">{line.outcome.message}</span>
						{/if}
					</button>
					{#if choices.length > 0 && oncopy !== undefined}
						<div class="flex justify-end gap-1 px-2">
							{#each choices as choice (choice.kind)}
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
						</div>
					{/if}
				</li>
			{/each}
		</ol>
	{/if}

	<div class="calculatrice-saisie shrink-0 space-y-1 border-t border-border pt-2">
		<div class="flex flex-wrap items-center justify-between gap-2">
			<span class="flex items-center gap-1">
				<Button
					variant="outline"
					size="sm"
					class="h-7 px-2 font-mono text-xs"
					aria-label={angleUnit === 'rad'
						? 'Angles en radians : passer en degrés'
						: 'Angles en degrés : passer en radians'}
					onpointerdown={(event: PointerEvent) => event.preventDefault()}
					onclick={() => onangleunit(angleUnit === 'rad' ? 'deg' : 'rad')}
				>
					{angleUnit === 'rad' ? 'RAD' : 'DEG'}
				</Button>
				{#if settings.lines.length > 0}
					<Button
						variant="ghost"
						size="sm"
						class="h-7 text-xs"
						onpointerdown={(event: PointerEvent) => event.preventDefault()}
						onclick={clearLines}>Tout effacer</Button
					>
				{/if}
			</span>
			{#if touch && keyboardHidden}
				<Button
					variant="outline"
					size="sm"
					class="h-7 text-xs"
					onclick={() => (keyboardHidden = false)}
				>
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

		<!-- L'intervalle, facultatif, bornes comprises (Q-K9-3 (a)) ; pas pour un système (K9b) -->
		{#if system}
			<!-- L'autre équation du système, à toucher pour la modifier -->
			<div class="flex flex-wrap items-center gap-1.5 text-sm">
				<span class="text-muted-foreground"
					>{editing === 'second' ? 'Première équation' : 'Deuxième équation'}</span
				>
				<Button
					variant="outline"
					size="sm"
					class="h-8 min-w-12 text-xs"
					aria-label="{editing === 'second' ? 'Première équation' : 'Deuxième équation'} : {spoken(
						editing === 'second' ? draft : secondDraft
					)}, modifier"
					onpointerdown={(event: PointerEvent) => event.preventDefault()}
					onclick={switchEquation}
				>
					{#if (editing === 'second' ? draft : secondDraft) === ''}
						<span class="text-muted-foreground">vide</span>
					{:else}
						{@render math(editing === 'second' ? draft : secondDraft)}
					{/if}
				</Button>
				<Button
					variant="ghost"
					size="sm"
					class="h-7 gap-1 text-xs"
					aria-label="Retirer la deuxième équation"
					onpointerdown={(event: PointerEvent) => event.preventDefault()}
					onclick={removeEquation}
				>
					<Minus class="size-3.5" aria-hidden="true" />
					une équation
				</Button>
			</div>
		{:else}
			<div class="flex flex-wrap items-center gap-1.5 text-sm" role="group" aria-label="Intervalle">
				<span class="text-muted-foreground">Intervalle</span>
				<span aria-hidden="true">[</span>
				{@render boundButton('from')}
				<span aria-hidden="true">;</span>
				{@render boundButton('to')}
				<span aria-hidden="true">]</span>
				{#if hasInterval}
					<Button
						variant="ghost"
						size="sm"
						class="h-7 text-xs"
						onpointerdown={(event: PointerEvent) => event.preventDefault()}
						onclick={clearInterval}>Vider l’intervalle</Button
					>
				{:else}
					<span class="text-xs text-muted-foreground">(vide : sur ℝ)</span>
				{/if}
			</div>
		{/if}

		<div class="flex items-center justify-between gap-2">
			<span class="text-sm font-semibold"
				>{fieldLabel}{editing === 'from' || editing === 'to' ? ' =' : ''}</span
			>
			{#if editing === 'from' || editing === 'to'}
				<Button variant="ghost" size="sm" class="h-7 text-xs" onclick={backToEquation}
					>Annuler</Button
				>
			{:else if !system}
				<Button
					variant="ghost"
					size="sm"
					class="h-7 gap-1 text-xs"
					aria-label="Ajouter une deuxième équation (système)"
					onpointerdown={(event: PointerEvent) => event.preventDefault()}
					onclick={addEquation}
				>
					<Plus class="size-3.5" aria-hidden="true" />
					une équation
				</Button>
			{/if}
		</div>
		{#if notice !== null}
			<p class="text-sm text-destructive" role="alert">{notice}</p>
		{/if}
		<!-- svelte-ignore a11y_no_static_element_interactions -->
		<div onpointerdown={() => (keyboardHidden = false)}>
			{#key editing}
				<NaturalField
					bind:this={field}
					{words}
					history={() =>
						editing === 'equation'
							? settings.lines.map((line) => requestOf(line.input)?.equation ?? line.input)
							: []}
					bind:latex
					onsubmit={handleSubmit}
					label={fieldLabel}
					focusOnMount
					mathliveKeyboard={false}
					extraShortcuts={CALCULATOR_SHORTCUTS}
				/>
			{/key}
		</div>
	</div>
	{#if keyboardMode !== null}
		<CalculatorKeyboard
			{preset}
			{commands}
			mode={keyboardMode}
			onpress={press}
			onhide={touch ? () => (keyboardHidden = true) : undefined}
			app="resoudre"
		/>
	{/if}
</div>
