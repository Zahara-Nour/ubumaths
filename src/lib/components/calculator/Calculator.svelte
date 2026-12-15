<!--
	La calculatrice de Chiphre (chantier calculatrice, K1)
	=====================================================

	Un moteur, deux préréglages (décision 3) : le choix Collège / Lycée la
	première fois, puis l'accueil à tuiles (décision 9) et l'application ouverte.
	Elle rouvre là où l'élève l'a laissée : l'état reste dans le navigateur
	(décision 25, `storage.ts`), jamais sur le serveur.

	K1 : Calculs ; K4 : Hasard ; K8 : Fonctions ; K11a : Statistiques ; K12a :
	Probabilités ; K9a : Résoudre ; K10a : Suites.
-->
<script lang="ts">
	import { onMount } from 'svelte';
	import ChevronLeft from '@lucide/svelte/icons/chevron-left';
	import { Button } from '#lib/components/ui/button/index.ts';
	import CalculsApp from './CalculsApp.svelte';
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
	import {
		APP_LABELS,
		PRESET_APPS,
		PRESET_LABELS,
		PRESETS,
		READY_APPS,
		startingAngleUnit,
		type AppId,
		type Preset
	} from '#lib/calculator/presets.ts';
	import {
		addLine,
		clearLines,
		emptyState,
		loadState,
		openApp,
		saveState,
		setHasard,
		setNames,
		setProbabilites,
		setResoudre,
		setStatistiques,
		setDeuxVariables,
		type CalculatorState,
		type CalculsLine,
		type StateStorage
	} from '#lib/calculator/storage.ts';
	import type { AngleUnit } from '#lib/mathAST/cli/core/angle-unit.ts';
	import { restoreNames, type NameMemory } from '#lib/calculator/names.ts';

	// Variables
	let calculator = $state<CalculatorState>(emptyState());
	let engine = $state<CalculsEngine | null>(null);
	let angleUnit = $state<AngleUnit>('rad');
	/** Les noms de chaque préréglage (K7), relus de l'état gardé à l'ouverture */
	let memories = $state.raw<Record<Preset, NameMemory> | null>(null);
	let storage: StateStorage | null = null;

	const preset = $derived(calculator.preset);
	const current = $derived(preset === null ? null : calculator.calculators[preset]);

	// Fonctions
	function update(next: CalculatorState) {
		calculator = next;
		saveState(next, storage);
	}

	function choosePreset(chosen: Preset) {
		angleUnit = startingAngleUnit(chosen);
		update({ ...calculator, preset: chosen });
	}

	function open(app: AppId | null) {
		if (preset === null) return;
		update(openApp(calculator, preset, app));
	}

	function addCalculsLine(line: CalculsLine, ans: string | null) {
		if (preset === null) return;
		update(addLine(calculator, preset, line, ans));
	}

	function changeHasard(settings: HasardSettings) {
		if (preset === null) return;
		update(setHasard(calculator, preset, settings));
	}

	function changeStatistiques(rows: readonly StatRow[]) {
		if (preset === null) return;
		update(setStatistiques(calculator, preset, rows));
	}

	function changeDeuxVariables(settings: PairedSettings) {
		if (preset === null) return;
		update(setDeuxVariables(calculator, preset, settings));
	}

	function changeProbabilites(settings: ProbabilitesSettings) {
		if (preset === null) return;
		update(setProbabilites(calculator, preset, settings));
	}

	function changeResoudre(settings: ResoudreSettings) {
		if (preset === null) return;
		update(setResoudre(calculator, preset, settings));
	}

	/** La mémoire des noms a changé : ses lignes sont gardées avec l'état (Q-K7-3). */
	function changeNames(saved: string[]) {
		if (preset === null) return;
		update(setNames(calculator, preset, saved));
	}

	function clear() {
		if (preset === null) return;
		update(clearLines(calculator, preset));
	}

	onMount(() => {
		try {
			storage = window.localStorage;
		} catch {
			// Stockage refusé : la calculatrice marche sans rouvrir son état (K1-L4)
			storage = null;
		}
		calculator = loadState(storage);
		if (calculator.preset !== null) angleUnit = startingAngleUnit(calculator.preset);
		engine = createCalculsEngine();
		memories = {
			college: restoreNames(calculator.calculators.college.names ?? [], 'college'),
			lycee: restoreNames(calculator.calculators.lycee.names ?? [], 'lycee')
		};
	});
</script>

<!-- Tablette à l'horizontale : deux colonnes (K2), la calculatrice s'élargit -->
<section
	class="mx-auto flex h-full w-full max-w-xl flex-col gap-3 [@media(pointer:coarse)_and_(orientation:landscape)_and_(min-width:768px)_and_(min-height:600px)]:max-w-5xl"
	aria-label="Calculatrice"
>
	{#if preset === null}
		<div class="space-y-4 py-6 text-center">
			<p class="text-lg">Quelle calculatrice ?</p>
			<div class="flex justify-center gap-3">
				{#each PRESETS as choice (choice)}
					<Button size="lg" class="min-w-32" onclick={() => choosePreset(choice)}>
						{PRESET_LABELS[choice]}
					</Button>
				{/each}
			</div>
			<p class="text-sm text-muted-foreground">Tu pourras changer ensuite.</p>
		</div>
	{:else if current !== null}
		<div class="flex items-center justify-between gap-2">
			{#if current.app !== null}
				<Button variant="ghost" size="sm" class="-ml-2" onclick={() => open(null)}>
					<ChevronLeft class="size-4" aria-hidden="true" />
					Applications
				</Button>
			{:else}
				<span class="text-sm text-muted-foreground">Applications</span>
			{/if}
			<div class="flex rounded-lg border border-border p-0.5" role="group" aria-label="Préréglage">
				{#each PRESETS as choice (choice)}
					<button
						type="button"
						class="rounded-md px-2.5 py-1 text-sm focus-visible:outline-2 focus-visible:outline-ring {choice ===
						preset
							? 'bg-primary text-primary-foreground'
							: 'text-muted-foreground hover:bg-muted'}"
						aria-pressed={choice === preset}
						onclick={() => choice !== preset && choosePreset(choice)}
					>
						{PRESET_LABELS[choice]}
					</button>
				{/each}
			</div>
		</div>

		{#if current.app === null}
			<ul class="grid grid-cols-2 gap-3 sm:grid-cols-3" aria-label="Applications">
				{#each PRESET_APPS[preset] as app (app)}
					{@const ready = READY_APPS.has(app)}
					<li>
						<button
							type="button"
							class="flex h-24 w-full flex-col items-center justify-center gap-1 rounded-xl border border-border text-base font-semibold focus-visible:outline-2 focus-visible:outline-ring {ready
								? 'bg-background hover:border-primary hover:bg-muted'
								: 'cursor-not-allowed bg-muted/40 text-muted-foreground'}"
							disabled={!ready}
							onclick={() => open(app)}
						>
							{APP_LABELS[app]}
							{#if !ready}
								<span class="text-xs font-normal">Bientôt</span>
							{/if}
						</button>
					</li>
				{/each}
			</ul>
		{:else if current.app === 'hasard'}
			<h2 class="sr-only">{APP_LABELS[current.app]}</h2>
			<HasardApp settings={current.hasard ?? DEFAULT_HASARD} onsettings={changeHasard} />
		{:else if engine === null || memories === null}
			<p class="py-6 text-center text-muted-foreground">Chargement…</p>
		{:else if current.app === 'statistiques'}
			<h2 class="sr-only">{APP_LABELS[current.app]}</h2>
			<StatistiquesApp
				{engine}
				{preset}
				rows={current.statistiques ?? emptyRows()}
				onrows={changeStatistiques}
				paired={current.deuxVariables ?? DEFAULT_PAIRED}
				onpaired={changeDeuxVariables}
			/>
		{:else if current.app === 'probabilites'}
			<h2 class="sr-only">{APP_LABELS[current.app]}</h2>
			<ProbabilitesApp
				{engine}
				{preset}
				memory={memories[preset]}
				{angleUnit}
				settings={current.probabilites ?? DEFAULT_PROBABILITES}
				onsettings={changeProbabilites}
			/>
		{:else if current.app === 'resoudre'}
			<h2 class="sr-only">{APP_LABELS[current.app]}</h2>
			<ResoudreApp
				{engine}
				{preset}
				memory={memories[preset]}
				{angleUnit}
				onangleunit={(unit) => (angleUnit = unit)}
				settings={current.resoudre ?? DEFAULT_RESOUDRE}
				onsettings={changeResoudre}
			/>
		{:else if current.app === 'suites'}
			<h2 class="sr-only">{APP_LABELS[current.app]}</h2>
			<SuitesApp {engine} {preset} memory={memories[preset]} onnames={changeNames} {angleUnit} />
		{:else if current.app === 'fonctions'}
			<h2 class="sr-only">{APP_LABELS[current.app]}</h2>
			<FonctionsApp
				{engine}
				{preset}
				memory={memories[preset]}
				onnames={changeNames}
				{angleUnit}
				onangleunit={(unit) => (angleUnit = unit)}
			/>
		{:else}
			<h2 class="sr-only">{APP_LABELS[current.app]}</h2>
			<CalculsApp
				{engine}
				{preset}
				memory={memories[preset]}
				onnames={changeNames}
				{angleUnit}
				lines={current.lines}
				ans={current.ans}
				online={addCalculsLine}
				onclear={clear}
				onangleunit={(unit) => (angleUnit = unit)}
			/>
		{/if}
	{/if}
</section>
