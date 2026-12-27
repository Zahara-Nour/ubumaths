<!--
	L'écran d'un exercice hors fiche, chez l'élève et dans l'aperçu d'un modèle de chapitre.
	En aperçu (`preview`) : aucune requête d'écriture, « complété » ne change qu'à l'écran.
-->
<script lang="ts">
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import { lore } from '#lib/config/lore.ts';
	import { onMount } from 'svelte';
	import TemplatePreviewBanner from '#lib/components/cours/TemplatePreviewBanner.svelte';
	import ConsentButton from '#lib/components/ConsentButton.svelte';
	import * as Card from '#lib/components/ui/card/index.ts';
	import GreatClassicBadge from '#lib/components/exercises/GreatClassicBadge.svelte';
	import ExerciseDisplay from '#lib/components/exercises/ExerciseDisplay.svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { formatUserError, logNonCriticalError } from '#lib/utils/errors.ts';
	import { formatDeadlineFull, getDeadlineStatus } from '#lib/utils/dates.ts';
	import { formatGradeShort } from '#lib/utils/grades.ts';
	import { isGreatClassic } from '#lib/exercises/great-classic.ts';
	import { displayedGrades } from '#lib/exercises/level.ts';
	import { exerciseCategoryLabel } from '#lib/exercises/types.ts';
	import type { Exercise } from '#lib/exercises/types.ts';

	interface Props {
		data: {
			exercise: Exercise;
			assignment: {
				id: string;
				notes: string | null;
				optional_deadline: string | null;
				assigned_at: string;
			} | null;
			completion: { completed_at: string | null } | null;
			classIds: string[];
			userId: string;
		};
		backHref: string;
		preview?: boolean;
	}

	let { data, backHref, preview = false }: Props = $props();
	// svelte-ignore state_referenced_locally
	const initialData = data;

	// Libellés lisibles (V291) : jamais le code brut (`1_SPE`, `tache_complexe`)
	const categoryLabel = $derived(
		data.exercise.category ? exerciseCategoryLabel(data.exercise.category) : 'Non catégorisé'
	);
	// Niveau calculé et « possible aussi en… » (ADR 0058)
	const gradeLabels = $derived(
		displayedGrades(data.exercise.level).map(formatGradeShort).join(', ')
	);

	// « Grand classique » a sa mention : le tag ne se répète pas dessous
	const greatClassic = $derived(isGreatClassic(data.exercise.tags));
	const otherTags = $derived((data.exercise.tags ?? []).filter((tag) => !isGreatClassic([tag])));

	// State
	let showSolution = $state(false);
	let isCompleted = $state(!!initialData.completion?.completed_at);
	let loading = $state(false);

	// Track view on mount
	onMount(async () => {
		if (preview) return;
		try {
			await fetch(`/api/exercises/${data.exercise.id}/view`, {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({
					assignment_id: data.assignment?.id
				})
			});
		} catch (err) {
			// Silent fail - view tracking is not critical
			logNonCriticalError('Exercise view tracking', err);
		}
	});

	// Toggle completion
	async function toggleCompletion() {
		if (preview) {
			// Aperçu : l'état change à l'écran, rien ne part
			isCompleted = !isCompleted;
			toaster.success(
				isCompleted ? `${lore.learning.exercise} complétée ! 🎉` : 'Marqué comme non complété'
			);
			return;
		}

		loading = true;

		try {
			if (isCompleted) {
				// Mark as incomplete
				const response = await fetch(`/api/exercises/${data.exercise.id}/complete`, {
					method: 'DELETE'
				});

				if (!response.ok) {
					const result = await response.json();
					throw new Error(result.error || 'Échec de mise à jour');
				}

				isCompleted = false;
				toaster.success('Marqué comme non complété');
			} else {
				// Mark as complete
				const response = await fetch(`/api/exercises/${data.exercise.id}/complete`, {
					method: 'POST'
				});

				if (!response.ok) {
					const result = await response.json();
					throw new Error(result.error || 'Échec de mise à jour');
				}

				isCompleted = true;
				toaster.success(`${lore.learning.exercise} complétée ! 🎉`);
			}
		} catch (err) {
			toaster.error(formatUserError(err));
		} finally {
			loading = false;
		}
	}
</script>

<svelte:head>
	<title>{data.exercise.title || lore.learning.exercise} | Chiphre</title>
</svelte:head>

<div class="container mx-auto max-w-4xl px-4 py-8">
	<!-- Header -->
	{#if preview}
		<TemplatePreviewBanner />
	{/if}
	<BackLink href={backHref} label="Quitter" kind="quit" />

	<!-- Assignment info -->
	{#if data.assignment}
		<Card.Root class="mb-6">
			<Card.Header>
				<Card.Title>Informations d'assignation</Card.Title>
			</Card.Header>
			<Card.Content>
				<div class="space-y-3">
					{#if data.assignment.notes}
						<div>
							<p class="text-sm font-medium">Note du {lore.entities.teacher} :</p>
							<p class="mt-1 text-sm text-muted-foreground italic">{data.assignment.notes}</p>
						</div>
					{/if}

					{#if data.assignment.optional_deadline}
						{@const status = getDeadlineStatus(data.assignment.optional_deadline)}
						<div>
							<p class="text-sm font-medium">Échéance :</p>
							<p
								class="mt-1 text-sm font-medium"
								class:text-red-600={status === 'passed'}
								class:dark:text-red-400={status === 'passed'}
								class:text-orange-600={status === 'soon'}
								class:dark:text-orange-400={status === 'soon'}
								class:text-muted-foreground={status === 'normal'}
							>
								{formatDeadlineFull(data.assignment.optional_deadline)}
								{#if status === 'passed'}
									(échue)
								{:else if status === 'soon'}
									(bientôt)
								{/if}
							</p>
						</div>
					{/if}

					<div class="flex items-center gap-2 text-sm text-muted-foreground">
						<span>Assigné le {formatDeadlineFull(data.assignment.assigned_at)}</span>
					</div>
				</div>
			</Card.Content>
		</Card.Root>
	{/if}

	<!-- Exercise Display -->
	<Card.Root>
		<Card.Header>
			<!-- Sur téléphone, le bouton passe sous le titre (V291) -->
			<div class="flex flex-col gap-4 sm:flex-row sm:items-start sm:justify-between">
				<div class="min-w-0 flex-1">
					<Card.Title class="text-2xl"
						><h1 class="text-2xl! leading-none!">
							{data.exercise.title || lore.learning.exercise}
						</h1></Card.Title
					>

					{#if greatClassic}
						<div class="mt-2"><GreatClassicBadge /></div>
					{/if}
					{#if otherTags.length > 0}
						<div class="mt-2 flex flex-wrap gap-1">
							{#each otherTags as tag, idx (idx)}
								<span class="rounded bg-secondary px-2 py-1 text-xs">{tag}</span>
							{/each}
						</div>
					{/if}

					<!-- Exercise metadata -->
					<div class="mt-3 flex flex-wrap gap-3 text-sm text-muted-foreground">
						<span>{categoryLabel}</span>

						{#if gradeLabels}
							<span>Niveaux : {gradeLabels}</span>
						{/if}
					</div>
				</div>

				<!-- Completion toggle (requires consent) -->
				<div class="flex shrink-0 gap-2">
					<ConsentButton
						variant={isCompleted ? 'default' : 'outline'}
						onclick={toggleCompletion}
						disabled={loading}
					>
						{loading ? '...' : isCompleted ? '✓ Complété' : 'Marquer comme complété'}
					</ConsentButton>
				</div>
			</div>
		</Card.Header>

		<Card.Content>
			<!-- Exercise content with instance generation -->
			<ExerciseDisplay
				exercise={data.exercise}
				mode="instance"
				userId={data.userId}
				groupId={data.classIds[0]}
				bind:showSolution
			/>
		</Card.Content>
	</Card.Root>
</div>
