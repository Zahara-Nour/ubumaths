<script lang="ts">
	import { goto } from '$app/navigation';
	import * as Card from '#lib/components/ui/card/index.ts';
	import * as Dialog from '#lib/components/ui/dialog/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import MySelect from '#lib/components/MySelect.svelte';
	import {
		Copy,
		FileEdit,
		Lock,
		Play,
		Plus,
		Search,
		Send,
		Share2,
		ShoppingCart,
		Trash2
	} from '@lucide/svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { submitAction, refreshPageData } from '#lib/utils/form-action.ts';
	import GiveSeriesDialog from '#lib/components/series/GiveSeriesDialog.svelte';
	import SeriesLinkShare from '#lib/components/series/SeriesLinkShare.svelte';
	import TestModeDialog from '#lib/components/test/TestModeDialog.svelte';
	import GrandPrixLaunchDialog from '#lib/components/grand-prix/GrandPrixLaunchDialog.svelte';
	import CzarLaunchDialog from '#lib/components/czar/CzarLaunchDialog.svelte';
	import { countSeriesQuestions } from '#lib/types/evaluation.ts';
	import type { SeriesWithUsage } from '#lib/types/evaluation.ts';
	import type { TestMode } from '#lib/types/test.ts';
	import { buildSeriesLink } from '#lib/validation/series.ts';
	import { FROM_PARAM, FROM_SERIES } from '#lib/navigation/return-links.ts';
	import {
		ALL_GRADES,
		SERIES_FILTER_PARAM,
		filterSeries,
		gradeShortLabel,
		seriesGradeOptions
	} from '#lib/series/series-filters.ts';
	import type { PageData } from './$types';

	let { data }: { data: PageData } = $props();

	let pendingId = $state<string | null>(null);
	/** Filtres : recherche dans le titre, niveau */
	let query = $state('');
	let grade = $state(ALL_GRADES);
	/** Série dont la fenêtre « Lancer » (choix de la forme) est ouverte */
	let launchTarget = $state<SeriesWithUsage | null>(null);
	let launchOpen = $state(false);
	/** Fenêtre du Grand Prix (prof seulement : course en classe, ADR 0051) */
	let grandPrixOpen = $state(false);
	/** Fenêtre de la bataille contre le Czar (prof seulement, ADR 0056) */
	let czarOpen = $state(false);
	/** Série dont la fenêtre « Partager » (lien, QR code) est ouverte */
	let shareTarget = $state<SeriesWithUsage | null>(null);
	let shareOpen = $state(false);
	/** Série dont la fenêtre « Donner » (élèves choisis) est ouverte */
	let giveTarget = $state<SeriesWithUsage | null>(null);
	let giveOpen = $state(false);

	let gradeOptions = $derived(seriesGradeOptions(data.series));
	let visibleSeries = $derived(filterSeries(data.series, { query, grade }));

	function handleEdit(series: SeriesWithUsage) {
		if (series.locked) return;
		goto(`/dashboard/teacher/series/${series.id}/edit`).then(() => {});
	}

	function handleCreateEvaluation(series: SeriesWithUsage) {
		goto(`/dashboard/teacher/assessments/new?series=${series.id}`).then(() => {});
	}

	function handleOpenLaunch(series: SeriesWithUsage) {
		launchTarget = series;
		launchOpen = true;
	}

	/** Forme choisie : la série se lance, son retour ramène à « Mes séries » */
	function handleLaunch(mode: TestMode, timeLimit?: number) {
		const series = launchTarget;
		if (!series) return;
		launchOpen = false;
		const link = buildSeriesLink('', series.items, { mode, timeLimit });
		goto(`${link}&${FROM_PARAM}=${FROM_SERIES}`).then(() => {});
	}

	function handleGrandPrix() {
		launchOpen = false;
		grandPrixOpen = true;
	}

	function handleCzar() {
		launchOpen = false;
		czarOpen = true;
	}

	function handleOpenShare(series: SeriesWithUsage) {
		shareTarget = series;
		shareOpen = true;
	}

	function handleOpenGive(series: SeriesWithUsage) {
		giveTarget = series;
		giveOpen = true;
	}

	function handleClearFilters() {
		query = '';
		grade = ALL_GRADES;
	}

	async function runAction(action: 'duplicate' | 'delete', series: SeriesWithUsage) {
		const formData = new FormData();
		formData.set('id', series.id);
		pendingId = series.id;
		try {
			const outcome = await submitAction(`?/${action}`, formData);
			if (!outcome.ok) {
				toaster.error(outcome.message);
				return;
			}
			toaster.success(action === 'duplicate' ? 'Série dupliquée' : 'Série supprimée');
			await refreshPageData();
		} finally {
			pendingId = null;
		}
	}

	function handleDuplicate(series: SeriesWithUsage) {
		runAction('duplicate', series).then(() => {});
	}

	function handleDelete(series: SeriesWithUsage) {
		if (!confirm(`Supprimer la série « ${series.title} » ?`)) return;
		runAction('delete', series).then(() => {});
	}
</script>

<svelte:head>
	<title>Mes séries | Chiphre</title>
</svelte:head>

<div class="container mx-auto max-w-7xl px-4 py-8">
	<div class="mb-8 flex flex-wrap items-center justify-between gap-4">
		<div>
			<h1 class="text-3xl font-bold tracking-tight">Mes séries</h1>
			<p class="mt-2 text-muted-foreground">
				Une série compose les questions ; un contrôle la donne à des élèves, sous une forme.
			</p>
		</div>
		<Button href="/automaths/catalogue">
			<ShoppingCart class="mr-2 h-4 w-4" />
			Composer une série
		</Button>
	</div>

	{#if data.series.length === 0}
		<Card.Root class="border-dashed">
			<Card.Content class="py-12 text-center text-muted-foreground">
				<p>Aucune série pour l'instant.</p>
				<p class="mt-2 text-sm">
					Compose ta série dans Automaths, puis « Enregistrer comme série ».
				</p>
			</Card.Content>
		</Card.Root>
	{:else}
		<div class="mb-6 flex flex-wrap items-center gap-3">
			<div class="relative min-w-56 flex-1 sm:max-w-sm">
				<Search
					class="pointer-events-none absolute top-1/2 left-3 h-4 w-4 -translate-y-1/2 text-muted-foreground"
				/>
				<Input
					type="search"
					bind:value={query}
					placeholder="Rechercher une série"
					aria-label="Rechercher une série"
					class="pl-9"
				/>
			</div>
			<div class="w-48">
				<MySelect type="single" bind:value={grade} items={gradeOptions} placeholder="Niveau" />
			</div>
		</div>

		{#if visibleSeries.length === 0}
			<div class="py-12 text-center text-muted-foreground">
				<p>Aucune série ne correspond.</p>
				<Button variant="outline" size="sm" class="mt-4" onclick={handleClearFilters}>
					Effacer les filtres
				</Button>
			</div>
		{:else}
			<div class="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
				{#each visibleSeries as series (series.id)}
					{@const questions = countSeriesQuestions(series.items)}
					<Card.Root data-testid="series-card" class="flex flex-col">
						<Card.Header>
							<div class="mb-2 flex items-start justify-between gap-2">
								<div class="flex flex-wrap items-center gap-2">
									<Badge variant="outline">{gradeShortLabel(series.grade)}</Badge>
									{#if series.locked}
										<Badge
											class="bg-amber-100 text-amber-800 dark:bg-amber-900 dark:text-amber-200"
										>
											<Lock class="mr-1 h-3 w-3" />
											verrouillée
										</Badge>
									{/if}
								</div>
								<div class="-mt-1 -mr-2 flex shrink-0 items-center">
									<Button
										size="icon-sm"
										variant="ghost"
										disabled={series.locked}
										aria-label="Modifier"
										title={series.locked
											? 'Série verrouillée : duplique-la pour la modifier'
											: 'Modifier'}
										onclick={() => handleEdit(series)}
									>
										<FileEdit class="h-4 w-4" />
									</Button>
									<Button
										size="icon-sm"
										variant="ghost"
										disabled={pendingId === series.id}
										aria-label="Dupliquer"
										title="Dupliquer"
										onclick={() => handleDuplicate(series)}
									>
										<Copy class="h-4 w-4" />
									</Button>
									<Button
										size="icon-sm"
										variant="ghost"
										disabled={pendingId === series.id}
										aria-label="Supprimer"
										title="Supprimer"
										onclick={() => handleDelete(series)}
									>
										<Trash2 class="h-4 w-4" />
									</Button>
									<Button
										size="icon-sm"
										variant="ghost"
										aria-label="Partager"
										title="Partager : lien et QR code"
										onclick={() => handleOpenShare(series)}
									>
										<Share2 class="h-4 w-4" />
									</Button>
								</div>
							</div>
							<Card.Title class="text-xl">{series.title}</Card.Title>
							{#if series.description}
								<Card.Description class="mt-2">{series.description}</Card.Description>
							{/if}
						</Card.Header>
						<Card.Content class="flex-1 space-y-1 text-sm text-muted-foreground">
							<p>
								{series.items.length} modèle{series.items.length > 1 ? 's' : ''} ·
								{questions} question{questions > 1 ? 's' : ''}
								{#if series.evaluations_count > 0}
									·
									<a
										href="/dashboard/teacher/assessments?{SERIES_FILTER_PARAM}={series.id}"
										class="underline underline-offset-2 hover:text-foreground"
										>{series.evaluations_count} contrôle{series.evaluations_count > 1 ? 's' : ''}</a
									>
								{/if}
							</p>
							{#if series.locked}
								<p class="text-xs">
									Un élève a commencé un contrôle qui l'utilise : duplique-la pour la modifier.
								</p>
							{/if}
						</Card.Content>
						<Card.Footer class="flex flex-wrap gap-2">
							<Button class="flex-1" size="sm" onclick={() => handleOpenLaunch(series)}>
								<Play class="mr-1 h-4 w-4" />
								Lancer
							</Button>
							{#if data.grandPrixClasses}
								<!-- Le prof seul donne du travail ; l'admin voit la page sans ce bouton -->
								<Button
									class="flex-1"
									size="sm"
									variant="outline"
									onclick={() => handleOpenGive(series)}
								>
									<Send class="mr-1 h-4 w-4" />
									Donner
								</Button>
							{/if}
							<Button
								class="flex-1"
								size="sm"
								variant="outline"
								onclick={() => handleCreateEvaluation(series)}
							>
								<Plus class="mr-1 h-4 w-4" />
								Créer un contrôle
							</Button>
						</Card.Footer>
					</Card.Root>
				{/each}
			</div>
		{/if}
	{/if}
</div>

<TestModeDialog
	bind:open={launchOpen}
	onSelect={handleLaunch}
	onGrandPrix={data.grandPrixClasses ? handleGrandPrix : undefined}
	onCzar={data.grandPrixClasses ? handleCzar : undefined}
/>

{#if data.grandPrixClasses}
	<GrandPrixLaunchDialog
		bind:open={grandPrixOpen}
		source={launchTarget
			? { kind: 'series', id: launchTarget.id, title: launchTarget.title }
			: null}
		classes={data.grandPrixClasses}
	/>
	<CzarLaunchDialog
		bind:open={czarOpen}
		source={launchTarget
			? { kind: 'series', id: launchTarget.id, title: launchTarget.title }
			: null}
		classes={data.grandPrixClasses}
	/>
{/if}

<GiveSeriesDialog bind:open={giveOpen} series={giveTarget} />

<!-- Lien de la série, avec ou sans forme, et son QR code (Q44, Q46) -->
<Dialog.Root bind:open={shareOpen}>
	<Dialog.Content class="max-w-lg">
		<Dialog.Header>
			<Dialog.Title>Partager « {shareTarget?.title ?? ''} »</Dialog.Title>
			<Dialog.Description>
				Sans forme, le lien met la série dans « Ma série » de celui qui l'ouvre ; avec une forme, il
				la lance directement.
			</Dialog.Description>
		</Dialog.Header>
		{#if shareTarget}
			{#key shareTarget.id}
				<SeriesLinkShare items={shareTarget.items} canMakeQr />
			{/key}
		{/if}
	</Dialog.Content>
</Dialog.Root>
