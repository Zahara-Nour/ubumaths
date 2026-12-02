<!--
	Case « Calculatrice » de l'éditeur de modèle (K3 du chantier calculatrice)
	=========================================================================

	Le prof règle le préréglage (Collège / Lycée, proposé d'après les niveaux du
	modèle) et les applications utiles, toutes cochées au départ (décision 10,
	K3-N1). Rangé dans `options.calculator` (`question.ts`).

	Les applications pas encore construites restent cochables : l'élève les verra
	quand elles arriveront ; d'ici là, il ne voit que les autres.
-->
<script lang="ts">
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import {
		APP_LABELS,
		PRESET_APPS,
		PRESET_LABELS,
		PRESETS,
		READY_APPS,
		type Preset
	} from '#lib/calculator/presets.ts';
	import {
		defaultCalculatorOption,
		questionApps,
		toggleApp,
		withPreset,
		type CalculatorOption
	} from '#lib/calculator/question.ts';
	import type { GradeCode } from '#lib/types/grades.ts';

	interface Props {
		/** `null` : pas de calculatrice */
		option: CalculatorOption | null;
		/** Niveaux du modèle : le préréglage proposé en dépend */
		grades: readonly GradeCode[];
	}

	let { option = $bindable(null), grades }: Props = $props();

	const shownToStudent = $derived(questionApps(option));

	function handleEnabled(checked: boolean) {
		option = checked ? defaultCalculatorOption(grades) : null;
	}

	function choosePreset(preset: Preset) {
		if (option !== null && option.preset !== preset) option = withPreset(preset);
	}
</script>

<div class="space-y-2" data-testid="calculator-option">
	<MyCheckbox checked={option !== null} onchange={handleEnabled} label="Calculatrice" />
	<p class="text-xs text-muted-foreground">Bouton « Calculatrice » sous l'énoncé, pour l'élève.</p>

	{#if option !== null}
		{@const current = option}
		<div class="space-y-3 rounded-lg border border-border p-3">
			<div class="flex items-center gap-3">
				<span class="text-sm" id="calculator-preset-label">Préréglage</span>
				<div
					class="flex rounded-lg border border-border p-0.5"
					role="group"
					aria-labelledby="calculator-preset-label"
				>
					{#each PRESETS as choice (choice)}
						<button
							type="button"
							class="rounded-md px-2.5 py-1 text-sm focus-visible:outline-2 focus-visible:outline-ring {choice ===
							current.preset
								? 'bg-primary text-primary-foreground'
								: 'text-muted-foreground hover:bg-muted'}"
							aria-pressed={choice === current.preset}
							onclick={() => choosePreset(choice)}
						>
							{PRESET_LABELS[choice]}
						</button>
					{/each}
				</div>
			</div>

			<fieldset class="space-y-1.5">
				<legend class="mb-1 text-sm">Applications</legend>
				{#each PRESET_APPS[current.preset] as app (app)}
					{@const checked = current.apps.includes(app)}
					<MyCheckbox
						{checked}
						disabled={checked && current.apps.length === 1}
						onchange={() => (option = toggleApp(current, app))}
						label={READY_APPS.has(app) ? APP_LABELS[app] : `${APP_LABELS[app]} (bientôt)`}
					/>
				{/each}
			</fieldset>

			{#if shownToStudent.length === 0}
				<p class="text-xs text-warning">
					Aucune de ces applications n'est encore prête : l'élève ne verra pas de bouton.
				</p>
			{/if}
		</div>
	{/if}
</div>
