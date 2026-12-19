<!--
@component
Lancer un Grand Prix (prof) depuis « Mes séries » ou depuis le panier (« Ma série »,
non enregistrée) : classe, forme de course, écuries, longueur. Une classe qui a déjà
une course non finie y est ramenée ; une bataille contre le Czar ouverte dans la classe :
message et lien vers elle (409 `openGame`).
Phase 0 de la PR 3 (docs/archive/course-chevaux-progress.md) ; panier : chantier
`grand-prix-panier`.
-->
<script lang="ts">
	import { goto } from '$app/navigation';
	import * as Dialog from '#lib/components/ui/dialog/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import MySelect from '#lib/components/MySelect.svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import {
		MAX_SOLO_RIDERS,
		MAX_TEAMS,
		MIN_TEAMS,
		STRIDES_BY_LENGTH,
		TEAMS,
		type RaceFormat,
		type RaceLength
	} from '#lib/grand-prix/rules.ts';
	import { raceFailureMessage } from '#lib/grand-prix/display.ts';
	import {
		openGameHref,
		openGameLabel,
		openGameOf,
		type OpenClassGame
	} from '#lib/czar/display.ts';
	import type { LaunchClass, LaunchSource } from '#lib/grand-prix/display.ts';
	import { totalQuestions } from '#lib/validation/series.ts';
	import SilkBadge from './SilkBadge.svelte';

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
	const TEAM_COUNTS = Array.from({ length: MAX_TEAMS - MIN_TEAMS + 1 }, (_, i) => MIN_TEAMS + i);
	const LENGTHS: Array<{ value: RaceLength; label: string }> = [
		{ value: 'short', label: 'Courte' },
		{ value: 'normal', label: 'Normale' },
		{ value: 'long', label: 'Longue' }
	];
	const FORMATS: Array<{ value: RaceFormat; label: string }> = [
		{ value: 'teams', label: 'Par écuries' },
		{ value: 'solo', label: 'Individuelle' }
	];

	let { open = $bindable(), source, classes, initialClassId = '' }: Props = $props();

	// Variables
	// Valeur de départ seulement : la fenêtre est montée pour une classe donnée
	// svelte-ignore state_referenced_locally
	let classId = $state(initialClassId);
	let format = $state<RaceFormat>('teams');
	let teamCount = $state(4);
	let length = $state<RaceLength>('normal');
	let submitting = $state(false);
	/** Lancement refusé : une bataille contre le Czar est ouverte dans la classe */
	let openGame = $state<{ game: OpenClassGame; message: string } | null>(null);

	/** Nom montré : le titre de la série, ou « Ma série » et son nombre de questions */
	const sourceLabel = $derived(
		!source
			? ''
			: source.kind === 'series'
				? `« ${source.title} »`
				: `« Ma série » (${questionCount(totalQuestions(source.items))})`
	);
	const selectedClass = $derived(classes.find((c) => c.id === classId) ?? null);
	const strides = $derived(STRIDES_BY_LENGTH[format][length]);
	const tooManyForSolo = $derived(
		format === 'solo' && (selectedClass?.studentCount ?? 0) > MAX_SOLO_RIDERS
	);
	const perTeam = $derived(
		selectedClass ? Math.ceil(selectedClass.studentCount / teamCount) : null
	);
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
		const options = { classId, format, teamCount, length };
		return from.kind === 'series'
			? { seriesId: from.id, ...options }
			: { items: from.items, ...options };
	}

	async function launch() {
		if (!source || !classId || submitting) return;
		submitting = true;
		openGame = null;
		try {
			const response = await fetch('/api/grand-prix', {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify(launchBody(source))
			});
			const body: unknown = await response.json().catch(() => null);
			if (!response.ok || !body || typeof body !== 'object' || !('raceId' in body)) {
				const game = response.status === 409 ? openGameOf(body) : null;
				const message = raceFailureMessage(response.status, body, 'prof');
				if (game) openGame = { game, message };
				else toaster.error(message);
				return;
			}
			if ('existing' in body && body.existing === true) {
				toaster.info('Cette classe a déjà une course en cours : la voici.');
			}
			open = false;
			await goto(`/dashboard/teacher/grand-prix/${String(body.raceId)}`);
		} finally {
			submitting = false;
		}
	}
</script>

<Dialog.Root bind:open>
	<Dialog.Content class="max-h-[90vh] max-w-2xl overflow-y-auto">
		<Dialog.Header>
			<Dialog.Title>Grand Prix de Phynances</Dialog.Title>
			<Dialog.Description>
				{#if source}
					{sourceLabel} : mêmes questions pour tous, dans le même ordre. Chaque bonne réponse fait avancer
					un cheval ; la course se projette au tableau.
				{/if}
			</Dialog.Description>
		</Dialog.Header>

		<div class="space-y-5 py-2">
			<p class="text-sm text-muted-foreground">
				Les cartes de cours de la série sont retirées : elles ne se corrigent pas. Une mauvaise
				réponse fait trébucher le cavalier quelques secondes.
			</p>

			<div class="space-y-2">
				<Label for="grand-prix-classe">Classe</Label>
				{#if classes.length === 0}
					<p class="text-sm text-muted-foreground">
						Aucune classe : créez-en une pour lancer une course.
					</p>
				{:else}
					<MySelect
						type="single"
						id="grand-prix-classe"
						bind:value={classId}
						onValueChange={() => (openGame = null)}
						items={classItems}
						placeholder="Choisir une classe"
						triggerAriaLabel="Classe qui court"
					/>
				{/if}
			</div>

			<fieldset class="space-y-2">
				<legend class="text-sm font-medium">Course</legend>
				<div class="flex flex-wrap gap-2">
					{#each FORMATS as f (f.value)}
						<Button
							type="button"
							variant={format === f.value ? 'default' : 'outline'}
							aria-pressed={format === f.value}
							onclick={() => (format = f.value)}
						>
							{f.label}
						</Button>
					{/each}
				</div>
				{#if format === 'solo'}
					<p class="text-sm text-muted-foreground">
						Chacun son cheval : le premier à sa ligne gagne. {MAX_SOLO_RIDERS} cavaliers au plus.
					</p>
				{/if}
			</fieldset>

			{#if tooManyForSolo && selectedClass}
				<div
					role="alert"
					class="space-y-2 rounded-md border border-amber-300 bg-amber-50 p-3 text-sm text-amber-900 dark:border-amber-700 dark:bg-amber-950 dark:text-amber-100"
				>
					<p>
						{selectedClass.name} compte {selectedClass.studentCount} élèves : seuls les {MAX_SOLO_RIDERS}
						premiers à taper le code courront.
					</p>
					<Button type="button" size="sm" variant="outline" onclick={() => (format = 'teams')}>
						Faire courir toute la classe par écuries
					</Button>
				</div>
			{/if}

			{#if format === 'teams'}
				<fieldset class="space-y-2">
					<legend class="text-sm font-medium">Nombre d'écuries</legend>
					<div class="flex flex-wrap gap-2">
						{#each TEAM_COUNTS as n (n)}
							<Button
								type="button"
								class="min-w-11"
								variant={teamCount === n ? 'default' : 'outline'}
								aria-pressed={teamCount === n}
								onclick={() => (teamCount = n)}
							>
								{n}
							</Button>
						{/each}
					</div>
					{#if perTeam !== null}
						<p class="text-sm text-muted-foreground">
							Environ {perTeam} cavalier{perTeam > 1 ? 's' : ''} par écurie, répartis à leur arrivée.
						</p>
					{/if}
					<ul class="flex flex-wrap gap-2" aria-label="Écuries">
						{#each TEAMS.slice(0, teamCount) as team, i (team.letter)}
							<li
								class="inline-flex items-center gap-1.5 rounded-full bg-muted py-1 pr-2.5 pl-1 text-sm font-medium"
							>
								<SilkBadge index={i} class="size-5" />
								{team.letter} · {team.name}
							</li>
						{/each}
					</ul>
				</fieldset>
			{/if}

			<fieldset class="space-y-2">
				<legend class="text-sm font-medium">Longueur de la piste</legend>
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
					{#if format === 'teams'}
						{strides} bonnes réponses par cavalier en moyenne pour franchir la ligne : une petite écurie
						n'est pas désavantagée.
					{:else}
						{strides} bonnes réponses pour franchir la ligne.
					{/if}
				</p>
			</fieldset>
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
				{format === 'teams' ? 'Ouvrir les écuries' : 'Ouvrir la piste'}
			</Button>
		</Dialog.Footer>
	</Dialog.Content>
</Dialog.Root>
