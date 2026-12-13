<!--
	TestModeDialog Component
	========================
	Dialog for selecting test mode from the cart page

	Modes:
	- Display (« En classe ») : projection question par question, sans score
	- Interactive (« Contrôle blanc ») : une question à la fois, chronométrée, score à la fin
	- Typing (« Saisie ») : l'élève tape, la carte se retourne après « Valider », sans chrono
	- Course aux nombres: All questions at once with time limit
	- Flash (« Flash-cards ») : l'élève retourne chaque carte et s'auto-évalue, sans chrono
	- Grand Prix de Phynances (prof, « Mes séries » et panier, `onGrandPrix`) : course de
	  chevaux en classe, réglée dans sa propre fenêtre (ADR 0051)
	- Bataille contre le Czar (prof, `onCzar`) : toute la classe contre le Czar, projeté au
	  tableau, réglée dans sa propre fenêtre (ADR 0056)

	Un clic sur une carte lance la série, sauf la Course aux nombres : elle
	affiche d'abord le temps imparti, puis « Commencer le test » la lance.

	Props:
	- open: boolean - Dialog open state
	- onSelect: (mode: TestMode, timeLimit?: number) => void - Callback when mode selected
	- onGrandPrix?: () => void - présent : carte « Grand Prix » (prof), qui ouvre sa fenêtre
	- onCzar?: () => void - présent : carte « Bataille contre le Czar » (prof), qui ouvre sa fenêtre
	- classGameDisabledReason?: string | null - présent : cartes « Grand Prix » et « Czar » indisponibles, et pourquoi
-->

<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	import * as Dialog from '#lib/components/ui/dialog/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import {
		Eye,
		BrainCircuit,
		Timer,
		Rocket,
		Layers,
		Keyboard,
		Trophy,
		Shield
	} from '@lucide/svelte';
	import type { TestMode } from '#lib/types/test.ts';

	// Props
	interface Props {
		open: boolean;
		onSelect: (mode: TestMode, timeLimit?: number) => void;
		/** Carte « Grand Prix » (prof) : ouvre sa fenêtre de réglages */
		onGrandPrix?: () => void;
		/** Carte « Bataille contre le Czar » (prof) : ouvre sa fenêtre de réglages */
		onCzar?: () => void;
		/** Cartes des jeux de classe indisponibles (que des cartes de cours) : la raison montrée */
		classGameDisabledReason?: string | null;
	}

	let {
		open = $bindable(),
		onSelect,
		onGrandPrix,
		onCzar,
		classGameDisabledReason = null
	}: Props = $props();

	// State
	let selectedMode = $state<TestMode | null>(null);
	let timeLimit = $state(5); // Default 5 minutes

	// Derived
	let canStart = $derived(
		selectedMode !== null && (selectedMode !== 'course' || (timeLimit > 0 && timeLimit <= 60))
	);

	const GRAND_PRIX_FEATURES = [
		'Piste projetée au tableau',
		'Les élèves rejoignent par un code',
		'Par écuries ou en individuelle'
	];
	const CZAR_FEATURES = [
		'Le Czar projeté au tableau',
		'Toute la classe ensemble, sans classement',
		'Sablier de 5, 8 ou 12 minutes'
	];

	// Mode configurations
	const modeConfigs = [
		{
			mode: 'display' as TestMode,
			title: 'En classe',
			icon: Eye,
			description: 'Les questions défilent une à une, à projeter devant la classe.',
			features: [
				'Minuteur par question, pause',
				'Retour en arrière possible',
				'Grilles des questions et des corrections'
			]
		},
		{
			mode: 'interactive' as TestMode,
			title: 'Contrôle blanc',
			icon: BrainCircuit,
			description: 'Pour préparer un contrôle : les questions une par une, chacune chronométrée.',
			features: ['Une question à la fois', 'Score sur 10', 'Correction détaillée à la fin']
		},
		{
			mode: 'course' as TestMode,
			title: 'Course aux nombres',
			icon: Timer,
			description: 'Toutes les questions en même temps avec un temps limité.',
			features: ['Temps imparti', 'Toutes questions visibles', 'Score final']
		},
		{
			mode: 'flash' as TestMode,
			title: 'Flash-cards',
			icon: Layers,
			description: 'Retourne chaque carte et dis si tu avais trouvé. Sans chrono.',
			features: [
				'Une carte à la fois',
				"Tu t'auto-évalues après avoir vu la réponse",
				'Revoir les cartes non trouvées'
			]
		},
		{
			mode: 'typing' as TestMode,
			title: 'Saisie',
			icon: Keyboard,
			description: 'Tape ta réponse, la carte se retourne pour te corriger. Sans chrono.',
			features: [
				'Une question à la fois',
				'Ta réponse face à la bonne, puis la correction',
				'Revoir les questions ratées'
			]
		}
	];

	/**
	 * Clic sur une carte : lance la série, sauf la Course (temps à régler d'abord)
	 */
	function handleModeSelect(mode: TestMode) {
		selectedMode = mode;
		if (mode !== 'course') handleStart();
	}

	/**
	 * Handle start test
	 */
	function handleStart() {
		if (!canStart || !selectedMode) return;

		const timeLimitSeconds = selectedMode === 'course' ? timeLimit * 60 : undefined;
		onSelect(selectedMode, timeLimitSeconds);

		// Reset state
		selectedMode = null;
		timeLimit = 5;
	}

	/**
	 * Handle dialog close
	 */
	function handleClose() {
		open = false;
		selectedMode = null;
		timeLimit = 5;
	}
</script>

<Dialog.Root bind:open>
	<Dialog.Content class="max-h-[90vh] max-w-3xl overflow-y-auto">
		<Dialog.Header>
			<Dialog.Title>Choisissez un mode de test</Dialog.Title>
			<Dialog.Description>
				Cliquez sur une forme pour lancer la série avec les questions de votre série.
			</Dialog.Description>
		</Dialog.Header>

		<!-- Mode selection -->
		<div class="grid gap-4 py-4 sm:grid-cols-2">
			{#each modeConfigs as config (config.mode)}
				{@const Icon = config.icon}
				<button
					type="button"
					onclick={() => handleModeSelect(config.mode)}
					class="text-left transition-all"
				>
					<Card.Root
						class="h-full cursor-pointer transition-all hover:shadow-lg {selectedMode ===
						config.mode
							? 'border-primary ring-2 ring-primary ring-offset-2'
							: 'hover:border-primary/50'}"
					>
						<Card.Header>
							<div class="flex items-center gap-3">
								<div
									class="rounded-lg p-2 {selectedMode === config.mode
										? 'bg-primary text-primary-foreground'
										: 'bg-muted'}"
								>
									<Icon class="h-6 w-6" />
								</div>
								<Card.Title class="text-base">{config.title}</Card.Title>
							</div>
						</Card.Header>
						<Card.Content>
							<p class="mb-3 text-sm text-muted-foreground">{config.description}</p>
							<ul class="space-y-1 text-xs text-muted-foreground">
								{#each config.features as feature (feature)}
									<li class="flex items-center gap-2">
										<span class="h-1 w-1 rounded-full bg-primary"></span>
										{feature}
									</li>
								{/each}
							</ul>
						</Card.Content>
					</Card.Root>
				</button>
			{/each}
			{#if onGrandPrix}
				<button
					type="button"
					onclick={onGrandPrix}
					disabled={classGameDisabledReason !== null}
					aria-describedby={classGameDisabledReason ? 'jeu-de-classe-indisponible' : undefined}
					class="text-left transition-all disabled:cursor-not-allowed disabled:opacity-60"
				>
					<Card.Root
						class={classGameDisabledReason
							? 'h-full'
							: 'h-full cursor-pointer transition-all hover:border-primary/50 hover:shadow-lg'}
					>
						<Card.Header>
							<div class="flex items-center gap-3">
								<div class="rounded-lg bg-muted p-2">
									<Trophy class="h-6 w-6" />
								</div>
								<Card.Title class="text-base">Grand Prix</Card.Title>
							</div>
						</Card.Header>
						<Card.Content>
							<p class="mb-3 text-sm text-muted-foreground">
								Course de chevaux en classe : chaque bonne réponse fait avancer un cheval.
							</p>
							{#if classGameDisabledReason}
								<p id="jeu-de-classe-indisponible" class="mb-3 text-sm font-medium">
									{classGameDisabledReason}
								</p>
							{/if}
							<ul class="space-y-1 text-xs text-muted-foreground">
								{#each GRAND_PRIX_FEATURES as feature (feature)}
									<li class="flex items-center gap-2">
										<span class="h-1 w-1 rounded-full bg-primary"></span>
										{feature}
									</li>
								{/each}
							</ul>
						</Card.Content>
					</Card.Root>
				</button>
			{/if}
			{#if onCzar}
				<button
					type="button"
					onclick={onCzar}
					disabled={classGameDisabledReason !== null}
					aria-describedby={classGameDisabledReason ? 'czar-indisponible' : undefined}
					class="text-left transition-all disabled:cursor-not-allowed disabled:opacity-60"
				>
					<Card.Root
						class={classGameDisabledReason
							? 'h-full'
							: 'h-full cursor-pointer transition-all hover:border-primary/50 hover:shadow-lg'}
					>
						<Card.Header>
							<div class="flex items-center gap-3">
								<div class="rounded-lg bg-muted p-2">
									<Shield class="h-6 w-6" />
								</div>
								<Card.Title class="text-base">Bataille contre le Czar</Card.Title>
							</div>
						</Card.Header>
						<Card.Content>
							<p class="mb-3 text-sm text-muted-foreground">
								Toute la classe contre le Czar : chaque bonne réponse lui retire un point de vie.
							</p>
							{#if classGameDisabledReason}
								<p id="czar-indisponible" class="mb-3 text-sm font-medium">
									{classGameDisabledReason}
								</p>
							{/if}
							<ul class="space-y-1 text-xs text-muted-foreground">
								{#each CZAR_FEATURES as feature (feature)}
									<li class="flex items-center gap-2">
										<span class="h-1 w-1 rounded-full bg-primary"></span>
										{feature}
									</li>
								{/each}
							</ul>
						</Card.Content>
					</Card.Root>
				</button>
			{/if}
		</div>

		<!-- Time limit input (for course mode) -->
		{#if selectedMode === 'course'}
			<div class="space-y-2 rounded-lg border bg-muted/50 p-4">
				<Label for="time-limit">Temps imparti (minutes)</Label>
				<div class="flex items-center gap-4">
					<Input
						id="time-limit"
						type="number"
						bind:value={timeLimit}
						min="1"
						max="60"
						class="max-w-32"
					/>
					<p class="text-sm text-muted-foreground">
						{timeLimit} minute{timeLimit > 1 ? 's' : ''}
						({timeLimit * 60} secondes)
					</p>
				</div>
				<p class="text-xs text-muted-foreground">
					Recommandation : comptez environ 20-30 secondes par question.
				</p>
			</div>
		{/if}

		<Dialog.Footer>
			<Button variant="outline" onclick={handleClose}>{lore.actions.cancel}</Button>
			{#if selectedMode === 'course'}
				<Button onclick={handleStart} disabled={!canStart}>
					<Rocket class="mr-2 h-4 w-4" />
					Commencer le test
				</Button>
			{/if}
		</Dialog.Footer>
	</Dialog.Content>
</Dialog.Root>
