<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	import { goto } from '$app/navigation';
	import { page } from '$app/state';
	import { Button } from '#lib/components/ui/button/index.ts';
	import * as Tabs from '#lib/components/ui/tabs/index.ts';
	import { Plus } from '@lucide/svelte';
	import EvaluationCard from '#lib/components/assessments/EvaluationCard.svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { refreshPageData, submitAction } from '#lib/utils/form-action.ts';
	import { SERIES_FILTER_PARAM, evaluationsOfSeries } from '#lib/series/series-filters.ts';
	import type { PageData } from './$types';

	let { data }: { data: PageData } = $props();

	// Les contrôles d'une série (`?serie=<id>`, depuis « Mes séries »), ou tous
	let filtered = $derived(
		evaluationsOfSeries(data.evaluations, page.url.searchParams.get(SERIES_FILTER_PARAM))
	);

	// Évaluations par statut
	let drafts = $derived(filtered.evaluations.filter((a) => a.status === 'draft'));
	let published = $derived(filtered.evaluations.filter((a) => a.status === 'published'));
	let archived = $derived(filtered.evaluations.filter((a) => a.status === 'archived'));

	/**
	 * Onglet ouvert : « Publiées », sauf pour les contrôles d'une série qui n'en
	 * a aucun de publié (le lien « N contrôles » les compte tous) : le premier
	 * onglet qui en montre.
	 */
	function initialTab(): string {
		if (!filtered.series || published.length > 0) return 'published';
		return drafts.length > 0 ? 'drafts' : 'archived';
	}

	let tab = $state(initialTab());

	// Une évaluation se crée depuis une série (page « Séries »)
	function handleCreateNew() {
		goto('/dashboard/teacher/series').then(() => {});
	}

	/** Publier, archiver ou désarchiver (D22), puis relire la liste */
	async function changeStatus(
		action: 'publish' | 'archive' | 'unarchive',
		evaluationId: string,
		successMessage: string
	) {
		const formData = new FormData();
		formData.set('id', evaluationId);
		const outcome = await submitAction(`?/${action}`, formData);
		if (!outcome.ok) {
			toaster.error(outcome.message);
			return;
		}
		toaster.success(successMessage);
		await refreshPageData();
	}

	function handleEdit(evaluationId: string) {
		goto(`/dashboard/teacher/assessments/${evaluationId}/edit`).then(() => {});
	}

	function handleAssign(evaluationId: string) {
		goto(`/dashboard/teacher/assessments/${evaluationId}/assign`).then(() => {});
	}

	function handleViewResults(evaluationId: string) {
		goto(`/dashboard/teacher/assessments/${evaluationId}/results`).then(() => {});
	}
</script>

<svelte:head>
	<title>Mes contrôles | Chiphre</title>
</svelte:head>

<div class="container mx-auto max-w-7xl px-4 py-8">
	<!-- Header -->
	<div class="mb-8 flex items-center justify-between">
		<div>
			<h1 class="text-3xl font-bold tracking-tight">Mes contrôles</h1>
			<p class="mt-2 text-muted-foreground">
				Créez et gérez vos contrôles pour vos {lore.entities.class}s
			</p>
		</div>
		<Button onclick={handleCreateNew}>
			<Plus class="mr-2 h-4 w-4" />
			Nouveau contrôle (depuis une série)
		</Button>
	</div>

	{#if filtered.series}
		<div
			class="mb-6 flex flex-wrap items-center justify-between gap-2 rounded-lg border bg-muted/50 px-4 py-3 text-sm"
		>
			<p>Contrôles de la série « {filtered.series.title} »</p>
			<a href="/dashboard/teacher/assessments" class="underline underline-offset-2">
				Voir tous les contrôles
			</a>
		</div>
	{/if}

	<!-- Tabs -->
	<Tabs.Root bind:value={tab} class="space-y-6">
		<Tabs.List class="grid w-full grid-cols-3">
			<Tabs.Trigger value="drafts">
				Brouillons
				{#if drafts.length > 0}
					<span class="ml-2 rounded-full bg-yellow-100 px-2 py-0.5 text-xs dark:bg-yellow-900">
						{drafts.length}
					</span>
				{/if}
			</Tabs.Trigger>
			<Tabs.Trigger value="published">
				Publiées
				{#if published.length > 0}
					<span class="ml-2 rounded-full bg-green-100 px-2 py-0.5 text-xs dark:bg-green-900">
						{published.length}
					</span>
				{/if}
			</Tabs.Trigger>
			<Tabs.Trigger value="archived">
				Archivées
				{#if archived.length > 0}
					<span class="ml-2 rounded-full bg-gray-100 px-2 py-0.5 text-xs dark:bg-gray-800">
						{archived.length}
					</span>
				{/if}
			</Tabs.Trigger>
		</Tabs.List>

		<!-- Drafts Tab -->
		<Tabs.Content value="drafts" class="space-y-4">
			{#if drafts.length === 0}
				<div class="py-12 text-center text-muted-foreground">
					<p>Aucun brouillon</p>
					<p class="mt-2 text-sm">Les contrôles non publiés apparaîtront ici</p>
				</div>
			{:else}
				<div class="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
					{#each drafts as evaluation (evaluation.id)}
						<EvaluationCard
							{evaluation}
							variant="teacher"
							onEdit={() => handleEdit(evaluation.id)}
							onPublish={() => changeStatus('publish', evaluation.id, 'Contrôle publié')}
						/>
					{/each}
				</div>
			{/if}
		</Tabs.Content>

		<!-- Published Tab -->
		<Tabs.Content value="published" class="space-y-4">
			{#if published.length === 0}
				<div class="py-12 text-center text-muted-foreground">
					<p>Aucun contrôle publié</p>
					<p class="mt-2 text-sm">Créez un contrôle pour commencer</p>
					<Button onclick={handleCreateNew} class="mt-4">
						<Plus class="mr-2 h-4 w-4" />
						Créer un contrôle
					</Button>
				</div>
			{:else}
				<div class="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
					{#each published as evaluation (evaluation.id)}
						<EvaluationCard
							{evaluation}
							variant="teacher"
							onAssign={() => handleAssign(evaluation.id)}
							onViewResults={() => handleViewResults(evaluation.id)}
							onArchive={() =>
								changeStatus(
									'archive',
									evaluation.id,
									'Contrôle archivé : les élèves gardent leur note'
								)}
						/>
					{/each}
				</div>
			{/if}
		</Tabs.Content>

		<!-- Archived Tab -->
		<Tabs.Content value="archived" class="space-y-4">
			{#if archived.length === 0}
				<div class="py-12 text-center text-muted-foreground">
					<p>Aucun contrôle archivé</p>
					<p class="mt-2 text-sm">
						Un contrôle archivé ne se compose plus ; les élèves gardent leur note
					</p>
				</div>
			{:else}
				<div class="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
					{#each archived as evaluation (evaluation.id)}
						<EvaluationCard
							{evaluation}
							variant="teacher"
							onViewResults={() => handleViewResults(evaluation.id)}
							onUnarchive={() => changeStatus('unarchive', evaluation.id, 'Contrôle désarchivé')}
						/>
					{/each}
				</div>
			{/if}
		</Tabs.Content>
	</Tabs.Root>
</div>
