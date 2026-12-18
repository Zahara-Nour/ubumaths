<!--
@component
Bouton « Grand Prix » ou « Czar » de la carte « Ma classe » (dashboard prof, chantier
grand-prix-dashboard, phase 0 du 2026-12-18). Monté au clic, pour une classe :
- partie du même jeu ouverte dans la classe → on y va ;
- partie de l'autre jeu ouverte → message et lien vers elle ;
- sinon « Quelle série ? » (récentes en premier, recherche sur le titre), puis la
  fenêtre de lancement habituelle, classe déjà choisie.

Props :
- game - 'grand_prix' | 'czar'
- klass - la classe choisie dans la carte « Ma classe »
- onclose - tout est refermé (le parent démonte le composant)
-->
<script lang="ts">
	import { onMount } from 'svelte';
	import { goto } from '$app/navigation';
	import * as Dialog from '#lib/components/ui/dialog/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import GrandPrixLaunchDialog from '#lib/components/grand-prix/GrandPrixLaunchDialog.svelte';
	import CzarLaunchDialog from '#lib/components/czar/CzarLaunchDialog.svelte';
	import { openGameHref, openGameLabel } from '#lib/czar/display.ts';
	import type { LaunchClass, LaunchSource } from '#lib/grand-prix/display.ts';
	import {
		GAME_TITLES,
		filterSeries,
		launcherOutcome,
		parseLaunchContext,
		type ClassGameKind,
		type LauncherOutcome,
		type LaunchSeriesChoice
	} from '#lib/class-game/launcher.ts';

	// Types
	interface Props {
		game: ClassGameKind;
		klass: LaunchClass;
		onclose: () => void;
	}

	// Constantes
	const FAILURE = 'Impossible de lire les séries, réessayer dans un instant.';

	let { game, klass, onclose }: Props = $props();

	// Variables
	let pickerOpen = $state(true);
	let launchOpen = $state(false);
	let loading = $state(true);
	let failure = $state<string | null>(null);
	let outcome = $state<LauncherOutcome | null>(null);
	let query = $state('');
	let source = $state<LaunchSource | null>(null);
	/** Fenêtre refermée ou composant démonté : une lecture en retard ne fait plus rien */
	let closed = false;

	const shown = $derived(outcome?.kind === 'choose' ? filterSeries(outcome.series, query) : []);

	// Functions
	async function load() {
		try {
			const response = await fetch(`/api/teacher/classes/${klass.id}/class-game?game=${game}`);
			const body: unknown = await response.json().catch(() => null);
			// Fenêtre refermée pendant la lecture : on ne va nulle part
			if (closed) return;
			const context = response.ok ? parseLaunchContext(body) : null;
			if (!context) {
				failure = FAILURE;
				return;
			}
			const next = launcherOutcome(context, game);
			if (next.kind === 'goto') {
				// « Chargement… » reste affiché jusqu'à l'arrivée ; en échec, le message s'affiche
				await goto(next.href);
				if (!closed) onclose();
				return;
			}
			outcome = next;
		} catch {
			if (!closed) failure = FAILURE;
		} finally {
			loading = false;
		}
	}

	function setPickerOpen(value: boolean) {
		pickerOpen = value;
		if (!value && !launchOpen) {
			closed = true;
			onclose();
		}
	}

	function setLaunchOpen(value: boolean) {
		launchOpen = value;
		if (!value) onclose();
	}

	function choose(series: LaunchSeriesChoice) {
		source = { kind: 'series', id: series.id, title: series.title };
		launchOpen = true;
		pickerOpen = false;
	}

	onMount(() => {
		void load();
		return () => {
			closed = true;
		};
	});
</script>

<Dialog.Root bind:open={() => pickerOpen, setPickerOpen}>
	<Dialog.Content class="max-h-[90vh] max-w-lg overflow-y-auto">
		<Dialog.Header>
			<Dialog.Title>{GAME_TITLES[game]} — {klass.name}</Dialog.Title>
			<Dialog.Description>
				{outcome?.kind === 'other-game' ? 'Une autre partie est ouverte.' : 'Quelle série ?'}
			</Dialog.Description>
		</Dialog.Header>

		{#if loading}
			<p class="py-4 text-sm text-muted-foreground">Chargement…</p>
		{:else if failure}
			<p role="alert" class="py-4 text-sm text-destructive">{failure}</p>
		{:else if outcome?.kind === 'other-game'}
			<div
				role="alert"
				class="flex flex-wrap items-center gap-3 rounded-md border border-amber-300 bg-amber-50 p-3 text-sm text-amber-900 dark:border-amber-700 dark:bg-amber-950 dark:text-amber-100"
			>
				<p class="mr-auto">{outcome.message}</p>
				<Button size="sm" variant="outline" href={openGameHref(outcome.game)}>
					{openGameLabel(outcome.game)}
				</Button>
			</div>
		{:else if outcome?.kind === 'choose' && outcome.series.length === 0}
			<div class="space-y-3 py-2 text-sm">
				<p class="text-muted-foreground">Tu n'as pas encore de série.</p>
				<Button size="sm" variant="outline" href="/dashboard/teacher/series">
					Aller à « Mes séries »
				</Button>
			</div>
		{:else if outcome?.kind === 'choose'}
			<div class="space-y-3">
				<Input
					type="search"
					bind:value={query}
					placeholder="Chercher une série"
					aria-label="Chercher une série"
				/>
				{#if shown.length === 0}
					<p class="text-sm text-muted-foreground">Aucune série ne correspond.</p>
				{:else}
					<ul class="max-h-[50vh] divide-y divide-border overflow-y-auto rounded-md border">
						{#each shown as series (series.id)}
							<li>
								<button
									type="button"
									class="w-full px-3 py-2 text-left text-sm hover:bg-accent focus-visible:bg-accent focus-visible:outline-none"
									onclick={() => choose(series)}
								>
									{series.title}
								</button>
							</li>
						{/each}
					</ul>
				{/if}
			</div>
		{/if}

		<Dialog.Footer>
			<Button type="button" variant="outline" onclick={() => setPickerOpen(false)}>Annuler</Button>
		</Dialog.Footer>
	</Dialog.Content>
</Dialog.Root>

{#if source}
	{#if game === 'grand_prix'}
		<GrandPrixLaunchDialog
			bind:open={() => launchOpen, setLaunchOpen}
			{source}
			classes={[klass]}
			initialClassId={klass.id}
		/>
	{:else}
		<CzarLaunchDialog
			bind:open={() => launchOpen, setLaunchOpen}
			{source}
			classes={[klass]}
			initialClassId={klass.id}
		/>
	{/if}
{/if}
