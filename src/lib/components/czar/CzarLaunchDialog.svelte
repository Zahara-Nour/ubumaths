<!--
@component
Lancer une bataille contre le Czar (prof) depuis « Mes séries » ou depuis le
panier : classe, longueur, sablier, et les PV que le Czar aura si toute la
classe rejoint. Une classe qui a déjà une bataille non finie y est ramenée ; un
Grand Prix ouvert dans la classe : message et lien vers lui (409 `openGame`).
Phase 0 de la PR 4 (docs/wip/boss-progress.md).
-->
<script lang="ts">
	import { goto } from '$app/navigation';
	import * as Dialog from '#lib/components/ui/dialog/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import MySelect from '#lib/components/MySelect.svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import {
		CZAR_DURATIONS_MINUTES,
		HITS_BY_LENGTH,
		type CzarDurationMinutes,
		type CzarLength
	} from '#lib/czar/rules.ts';
	import {
		czarFailureMessage,
		openGameHref,
		openGameLabel,
		openGameOf,
		plannedHp,
		type OpenClassGame
	} from '#lib/czar/display.ts';
	import type { LaunchClass, LaunchSource } from '#lib/grand-prix/display.ts';
	import { totalQuestions } from '#lib/validation/series.ts';
	import CzarFigure from './CzarFigure.svelte';

	// Types
	interface Props {
		open: boolean;
		/** Série enregistrée ou panier ; `null` : rien à lancer */
		source: LaunchSource | null;
		classes: LaunchClass[];
		/** Classe déjà choisie (bouton de la carte « Ma classe » du dashboard) */
		initialClassId?: string;
	}

	// Constantes
	const LENGTHS: Array<{ value: CzarLength; label: string }> = [
		{ value: 'short', label: 'Courte' },
		{ value: 'normal', label: 'Normale' },
		{ value: 'long', label: 'Longue' }
	];

	let { open = $bindable(), source, classes, initialClassId = '' }: Props = $props();

	// Variables
	// Valeur de départ seulement : la fenêtre est montée pour une classe donnée
	// svelte-ignore state_referenced_locally
	let classId = $state(initialClassId);
	let length = $state<CzarLength>('normal');
	let minutes = $state<CzarDurationMinutes>(8);
	let submitting = $state(false);
	/** Lancement refusé : un Grand Prix est ouvert dans la classe */
	let openGame = $state<{ game: OpenClassGame; message: string } | null>(null);

	const sourceLabel = $derived(
		!source
			? ''
			: source.kind === 'series'
				? `« ${source.title} »`
				: `« Ma série » (${questionCount(totalQuestions(source.items))})`
	);
	const selectedClass = $derived(classes.find((c) => c.id === classId) ?? null);
	const hits = $derived(HITS_BY_LENGTH[length]);
	const classItems = $derived(
		classes.map((c) => ({
			value: c.id,
			label: `${c.name} (${c.studentCount} élève${c.studentCount > 1 ? 's' : ''})`
		}))
	);

	// Functions
	function questionCount(n: number): string {
		return `${n} question${n > 1 ? 's' : ''}`;
	}

	/** Corps de la requête : la série par son identifiant, ou le panier tel quel */
	function launchBody(from: LaunchSource) {
		const options = { classId, length, minutes };
		return from.kind === 'series'
			? { seriesId: from.id, ...options }
			: { items: from.items, ...options };
	}

	async function launch() {
		if (!source || !classId || submitting) return;
		submitting = true;
		openGame = null;
		try {
			const response = await fetch('/api/czar', {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify(launchBody(source))
			});
			const body: unknown = await response.json().catch(() => null);
			if (!response.ok || !body || typeof body !== 'object' || !('battleId' in body)) {
				const game = response.status === 409 ? openGameOf(body) : null;
				const message = czarFailureMessage(response.status, body, 'prof');
				if (game) openGame = { game, message };
				else toaster.error(message);
				return;
			}
			if ('existing' in body && body.existing === true) {
				toaster.info('Cette classe a déjà une bataille en cours : la voici.');
			}
			open = false;
			await goto(`/dashboard/teacher/czar/${String(body.battleId)}`);
		} catch {
			toaster.error(czarFailureMessage(0, null, 'prof'));
		} finally {
			submitting = false;
		}
	}

	// Autre classe choisie : le message de l'autre partie ne la concerne plus
	function onClassChange() {
		openGame = null;
	}
</script>

<Dialog.Root bind:open>
	<Dialog.Content class="max-h-[90vh] max-w-2xl overflow-y-auto">
		<Dialog.Header>
			<Dialog.Title>Bataille contre le Czar</Dialog.Title>
			<Dialog.Description>
				{#if source}
					{sourceLabel} : toute la classe affronte le Czar Alexis, projeté au tableau. Chaque bonne réponse
					lui retire un point de vie.
				{/if}
			</Dialog.Description>
		</Dialog.Header>

		<div class="grid gap-6 py-2 md:grid-cols-[minmax(0,1.2fr)_minmax(0,1fr)]">
			<div class="space-y-5">
				<p class="text-sm text-muted-foreground">
					Les cartes de cours de la série sont retirées : elles ne se corrigent pas. Une erreur ne
					rend aucun point de vie au Czar : l'élève voit la correction et attend 3 secondes.
				</p>

				<div class="space-y-2">
					<Label for="czar-classe">Classe</Label>
					{#if classes.length === 0}
						<p class="text-sm text-muted-foreground">
							Aucune classe : créez-en une pour lancer une bataille.
						</p>
					{:else}
						<MySelect
							type="single"
							id="czar-classe"
							bind:value={classId}
							items={classItems}
							placeholder="Choisir une classe"
							triggerAriaLabel="Classe qui affronte le Czar"
							onValueChange={onClassChange}
						/>
					{/if}
				</div>

				<fieldset class="space-y-2">
					<legend class="text-sm font-medium">Longueur</legend>
					<div class="flex flex-wrap gap-2">
						{#each LENGTHS as l (l.value)}
							<Button
								type="button"
								variant={length === l.value ? 'default' : 'outline'}
								aria-pressed={length === l.value}
								onclick={() => (length = l.value)}
							>
								{l.label}
							</Button>
						{/each}
					</div>
					<p class="text-sm text-muted-foreground">
						{hits} bonnes réponses par élève en moyenne pour faire tomber le Czar.
					</p>
				</fieldset>

				<fieldset class="space-y-2">
					<legend class="text-sm font-medium">Sablier</legend>
					<div class="flex flex-wrap gap-2">
						{#each CZAR_DURATIONS_MINUTES as m (m)}
							<Button
								type="button"
								variant={minutes === m ? 'default' : 'outline'}
								aria-pressed={minutes === m}
								onclick={() => (minutes = m)}
							>
								{m} min
							</Button>
						{/each}
					</div>
				</fieldset>
			</div>

			<div class="flex flex-col items-center gap-2 rounded-lg bg-muted/50 p-4 text-center">
				<div class="h-36"><CzarFigure /></div>
				<div class="text-lg font-bold">Le Czar Alexis</div>
				{#if selectedClass}
					<div class="text-4xl font-black text-[#e0442b]">
						{plannedHp(selectedClass.studentCount, hits)} PV
					</div>
					<p class="text-sm text-muted-foreground">
						si les {selectedClass.studentCount} élèves rejoignent ({selectedClass.studentCount} × {hits})
						· {minutes} minutes. Les points de vie sont fixés au départ, d'après les élèves présents.
					</p>
				{:else}
					<p class="text-sm text-muted-foreground">
						Ses points de vie : élèves présents au départ × {hits}.
					</p>
				{/if}
			</div>
		</div>

		{#if openGame}
			<div
				role="alert"
				class="flex flex-wrap items-center gap-3 rounded-md border border-amber-300 bg-amber-50 p-3 text-sm text-amber-900 dark:border-amber-700 dark:bg-amber-950 dark:text-amber-100"
			>
				<p class="mr-auto">{openGame.message}</p>
				<Button size="sm" variant="outline" href={openGameHref(openGame.game)}>
					{openGameLabel(openGame.game)}
				</Button>
			</div>
		{/if}

		<Dialog.Footer>
			<Button type="button" variant="outline" onclick={() => (open = false)}>Annuler</Button>
			<Button type="button" disabled={!classId || submitting} onclick={launch}>
				Ouvrir la bataille
			</Button>
		</Dialog.Footer>
	</Dialog.Content>
</Dialog.Root>
