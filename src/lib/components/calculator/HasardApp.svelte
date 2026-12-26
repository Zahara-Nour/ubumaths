<!--
	L'application Hasard de la calculatrice du collège (K4, décision 17)
	===================================================================

	Deux parties l'une sous l'autre, sans onglets (décision 9) :
	- « Tirer au hasard » : un entier entre a et b, raccourcis dé et pièce ;
	- « Simuler » : n répétitions d'un dé, d'une pièce, de la somme de deux dés
	  ou d'une urne → effectifs et fréquences observées, et la fréquence d'une
	  issue au fil des répétitions (touchée dans le tableau).

	Aucune probabilité théorique (ce serait l'exercice). Les réglages remontent
	au parent tels que tapés (page publique : gardés dans le navigateur ;
	question : le temps qu'on y est) ; les tirages restent dans ce composant.
-->
<script lang="ts">
	import Plus from '@lucide/svelte/icons/plus';
	import X from '@lucide/svelte/icons/x';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import StatChart from '#lib/components/markdown/nodes/StatChart.svelte';
	import {
		EXPERIMENT_LABELS,
		EXPERIMENTS,
		MAX_FIELD_LENGTH,
		MAX_URN_COLORS,
		REPETITION_CHOICES,
		drawBetween,
		flipCoin,
		formatFrequency,
		grouped,
		readWholeNumber,
		simulate,
		type Experiment,
		type HasardSettings,
		type Simulation,
		type UrnColor
	} from '#lib/calculator/hasard.ts';
	import { answerText } from '#lib/calculator/markup.ts';
	import { buildRunningFrequencyScene } from '#lib/ubumark/utils/simulation-scene.ts';
	import type { RandomSource } from '#lib/utils/random.ts';

	// Types
	interface Props {
		settings: HasardSettings;
		onsettings: (settings: HasardSettings) => void;
		/** Une source à graine dans les tests ; `Math.random` sinon */
		random?: RandomSource;
	}

	interface Draw {
		readonly id: number;
		readonly value: string;
		/** D'où il vient : « dé », « pièce », « entre 1 et 10 » */
		readonly source: string;
	}

	let { settings, onsettings, random = Math.random }: Props = $props();

	// Constantes
	/** Tirages gardés à l'écran, le plus récent en tête */
	const KEPT_DRAWS = 8;

	// Variables
	let draws = $state<Draw[]>([]);
	let drawCount = 0;
	let drawError = $state<string | null>(null);
	let simulation = $state<{ result: Simulation; experiment: Experiment } | null>(null);
	let simulationError = $state<string | null>(null);
	/** L'issue dont on suit la fréquence */
	let followed = $state(0);

	const chosenRepetitions = $derived(readWholeNumber(settings.repetitions));
	const scene = $derived.by(() => {
		if (simulation === null) return null;
		const { result, experiment } = simulation;
		const issue = result.issues[followed];
		if (issue === undefined) return null;
		return buildRunningFrequencyScene(
			result.steps,
			result.tracks[followed],
			`« ${issue.label} »`,
			noun(experiment, 2)
		);
	});

	// Fonctions
	function change(next: Partial<HasardSettings>) {
		onsettings({ ...settings, ...next });
	}

	function changeUrn(index: number, next: Partial<UrnColor>) {
		change({ urn: settings.urn.map((color, k) => (k === index ? { ...color, ...next } : color)) });
	}

	function addColor() {
		if (settings.urn.length >= MAX_URN_COLORS) return;
		change({ urn: [...settings.urn, { name: '', count: '1' }] });
	}

	function removeColor(index: number) {
		change({ urn: settings.urn.filter((_, k) => k !== index) });
	}

	function keep(value: string, source: string) {
		drawError = null;
		draws = [{ id: drawCount++, value, source }, ...draws].slice(0, KEPT_DRAWS);
	}

	function drawInteger() {
		const outcome = drawBetween(settings.low, settings.high, random);
		if (!outcome.ok) {
			drawError = outcome.message;
			return;
		}
		keep(
			String(outcome.value).replace('-', '−'),
			`entre ${settings.low.trim()} et ${settings.high.trim()}`
		);
	}

	function rollDie() {
		const outcome = drawBetween('1', '6', random);
		if (outcome.ok) keep(String(outcome.value), 'dé');
	}

	function flip() {
		keep(flipCoin(random), 'pièce');
	}

	function runSimulation() {
		const outcome = simulate(settings, random);
		if (!outcome.ok) {
			simulationError = outcome.message;
			return;
		}
		simulationError = null;
		// On suit la même issue d'une simulation à l'autre, si elle existe encore
		const previous = simulation?.result.issues[followed]?.label;
		const kept = outcome.value.issues.findIndex((issue) => issue.label === previous);
		followed = kept === -1 ? 0 : kept;
		simulation = { result: outcome.value, experiment: settings.experiment };
	}

	/** « lancers », « tirages », au singulier pour une seule répétition */
	function noun(experiment: Experiment, n: number): string {
		const word = experiment === 'urn' ? 'tirage' : 'lancer';
		return n === 1 ? word : `${word}s`;
	}

	function caption(experiment: Experiment, n: number): string {
		const count = `${grouped(n)} ${noun(experiment, n)}`;
		switch (experiment) {
			case 'die':
				return `${count} d’un dé`;
			case 'coin':
				return `${count} d’une pièce`;
			case 'two-dice':
				return `${count} de deux dés : la somme des deux faces`;
			case 'urn':
				return `${count} avec remise dans l’urne`;
		}
	}
</script>

<div class="flex min-h-0 flex-1 flex-col gap-6 overflow-y-auto pb-4" data-testid="hasard">
	<section class="space-y-3" aria-labelledby="hasard-tirer">
		<h3 id="hasard-tirer" class="text-base font-semibold">Tirer au hasard</h3>
		<div class="flex flex-wrap items-center gap-2">
			<span>Un entier entre</span>
			<Input
				class="w-20 text-base"
				inputmode="numeric"
				maxlength={MAX_FIELD_LENGTH}
				aria-label="Plus petit entier"
				value={settings.low}
				oninput={(event) => change({ low: event.currentTarget.value })}
			/>
			<span>et</span>
			<Input
				class="w-20 text-base"
				inputmode="numeric"
				maxlength={MAX_FIELD_LENGTH}
				aria-label="Plus grand entier"
				value={settings.high}
				oninput={(event) => change({ high: event.currentTarget.value })}
			/>
			<Button onclick={drawInteger}>Tirer</Button>
		</div>
		<div class="flex flex-wrap gap-2">
			<Button variant="outline" onclick={rollDie}>Lancer un dé</Button>
			<Button variant="outline" onclick={flip}>Lancer une pièce</Button>
		</div>
		{#if drawError !== null}
			<p class="text-sm text-destructive" role="alert">{drawError}</p>
		{/if}
		<!-- Seul le dernier tirage est annoncé ; {#key} le fait relire même s'il est égal au précédent -->
		<p class="sr-only" aria-live="polite">
			{#if draws.length > 0}
				{#key draws[0].id}<span>{answerText(draws[0].value)} ({answerText(draws[0].source)})</span
					>{/key}
			{/if}
		</p>
		<div>
			{#if draws.length > 0}
				<ol class="flex flex-wrap items-baseline gap-x-4 gap-y-1" aria-label="Tirages">
					{#each draws as draw, index (draw.id)}
						<!-- La valeur dans un span : `main li` impose sa taille (app.css) -->
						<li class={index === 0 ? '' : 'text-muted-foreground'}>
							<span class={index === 0 ? 'text-3xl font-semibold' : ''}
								>{answerText(draw.value)}</span
							>
							<span class="text-xs text-muted-foreground">{answerText(draw.source)}</span>
						</li>
					{/each}
				</ol>
			{/if}
		</div>
	</section>

	<section class="space-y-3" aria-labelledby="hasard-simuler">
		<h3 id="hasard-simuler" class="text-base font-semibold">Simuler</h3>
		<div class="grid grid-cols-2 gap-2 sm:grid-cols-4" role="group" aria-label="Expérience">
			{#each EXPERIMENTS as experiment (experiment)}
				<button
					type="button"
					class="min-h-11 rounded-lg border px-2 text-sm focus-visible:outline-2 focus-visible:outline-ring {experiment ===
					settings.experiment
						? 'border-primary bg-primary text-primary-foreground'
						: 'border-border hover:bg-muted'}"
					aria-pressed={experiment === settings.experiment}
					onclick={() => change({ experiment })}
				>
					{EXPERIMENT_LABELS[experiment]}
				</button>
			{/each}
		</div>

		{#if settings.experiment === 'urn'}
			<fieldset class="space-y-2">
				<legend class="mb-1 text-sm text-muted-foreground">
					Les boules de l’urne (tirées avec remise)
				</legend>
				{#each settings.urn as color, index (index)}
					<div class="flex items-center gap-2">
						<Input
							class="min-w-0 flex-1 text-base"
							maxlength={MAX_FIELD_LENGTH}
							aria-label="Couleur {index + 1}"
							placeholder="couleur"
							value={color.name}
							oninput={(event) => changeUrn(index, { name: event.currentTarget.value })}
						/>
						<Input
							class="w-20 text-base"
							inputmode="numeric"
							maxlength={MAX_FIELD_LENGTH}
							aria-label="Nombre de boules {color.name.trim() || `de la couleur ${index + 1}`}"
							value={color.count}
							oninput={(event) => changeUrn(index, { count: event.currentTarget.value })}
						/>
						<span class="text-sm text-muted-foreground">boules</span>
						<Button
							variant="ghost"
							size="icon"
							class="size-10 shrink-0"
							aria-label="Retirer la couleur {color.name.trim() || index + 1}"
							disabled={settings.urn.length <= 1}
							onclick={() => removeColor(index)}
						>
							<X class="size-4" aria-hidden="true" />
						</Button>
					</div>
				{/each}
				{#if settings.urn.length < MAX_URN_COLORS}
					<Button variant="ghost" size="sm" onclick={addColor}>
						<Plus class="size-4" aria-hidden="true" />
						Ajouter une couleur
					</Button>
				{/if}
			</fieldset>
		{/if}

		<div class="flex flex-wrap items-center gap-2" role="group" aria-label="Nombre de répétitions">
			<span class="text-sm text-muted-foreground">Répétitions</span>
			{#each REPETITION_CHOICES as choice (choice)}
				<button
					type="button"
					class="min-h-10 rounded-lg border px-3 text-sm tabular-nums focus-visible:outline-2 focus-visible:outline-ring {choice ===
					chosenRepetitions
						? 'border-primary bg-primary text-primary-foreground'
						: 'border-border hover:bg-muted'}"
					aria-pressed={choice === chosenRepetitions}
					onclick={() => change({ repetitions: String(choice) })}
				>
					{grouped(choice)}
				</button>
			{/each}
			<Input
				class="w-28 text-base"
				inputmode="numeric"
				maxlength={MAX_FIELD_LENGTH}
				aria-label="Nombre de répétitions"
				value={settings.repetitions}
				oninput={(event) => change({ repetitions: event.currentTarget.value })}
			/>
		</div>

		<Button onclick={runSimulation}>Simuler</Button>
		<!-- Annonce courte ; le tableau se lit ensuite à son rythme -->
		<p class="sr-only" aria-live="polite">
			{#if simulation !== null}
				{#key simulation}<span
						>Simulation faite : {caption(simulation.experiment, simulation.result.n)}.</span
					>{/key}
			{/if}
		</p>
		{#if simulationError !== null}
			<p class="text-sm text-destructive" role="alert">{simulationError}</p>
		{/if}

		{#if simulation !== null}
			{@const { result, experiment } = simulation}
			<div class="space-y-3">
				<table class="w-full text-sm tabular-nums">
					<caption class="mb-2 text-left text-sm font-medium">
						{caption(experiment, result.n)}
					</caption>
					<thead>
						<tr class="border-b border-border text-left text-muted-foreground">
							<th scope="col" class="py-1 font-normal">Issue</th>
							<th scope="col" class="py-1 text-right font-normal">Effectif</th>
							<th scope="col" class="py-1 text-right font-normal">Fréquence</th>
						</tr>
					</thead>
					<tbody>
						{#each result.issues as issue, index (issue.label)}
							<tr class="border-b border-border/60 {index === followed ? 'bg-muted' : ''}">
								<th scope="row" class="py-0 text-left font-normal">
									<button
										type="button"
										class="flex min-h-9 w-full items-center gap-2 text-left focus-visible:outline-2 focus-visible:outline-ring"
										aria-pressed={index === followed}
										aria-label="Suivre la fréquence de {issue.label}"
										onclick={() => (followed = index)}
									>
										<span
											class="size-2 rounded-full {index === followed
												? 'bg-primary'
												: 'bg-transparent'}"
											aria-hidden="true"
										></span>
										{issue.label}
									</button>
								</th>
								<td class="py-1 text-right">{grouped(issue.count)}</td>
								<td class="py-1 text-right">{formatFrequency(issue.count, result.n)}</td>
							</tr>
						{/each}
					</tbody>
					<tfoot>
						<tr class="font-medium">
							<th scope="row" class="py-1 pl-4 text-left">Total</th>
							<td class="py-1 text-right">{grouped(result.n)}</td>
							<td class="py-1 text-right">1</td>
						</tr>
					</tfoot>
				</table>
				{#if result.issues.length > 1}
					<div class="text-sm text-muted-foreground">
						Touche une issue du tableau pour suivre sa fréquence.
					</div>
				{/if}
				{#if scene !== null}
					<StatChart {scene} />
				{/if}
			</div>
		{/if}
	</section>
</div>
