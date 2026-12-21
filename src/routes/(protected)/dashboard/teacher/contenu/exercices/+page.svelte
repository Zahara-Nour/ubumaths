<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	import { SvelteSet } from 'svelte/reactivity';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import * as Table from '#lib/components/ui/table/index.ts';
	import * as Tooltip from '#lib/components/ui/tooltip/index.ts';
	import * as Dialog from '#lib/components/ui/dialog/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { submitAction } from '#lib/utils/form-action.ts';
	import ExportDialog from '#lib/components/exercises/ExportDialog.svelte';
	import ImportDialog from '#lib/components/exercises/ImportDialog.svelte';
	import ExerciseDisplay from '#lib/components/exercises/ExerciseDisplay.svelte';
	import ConfirmDialog from '#lib/components/ui/confirm-dialog/ConfirmDialog.svelte';
	import GradeBadgeSelector from '#lib/components/GradeBadgeSelector.svelte';
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import { Send, Pencil, Trash2, Loader2, ArrowUp, ArrowDown, Eye, Globe } from '@lucide/svelte';
	import type { Exercise, ExerciseCategory } from '#lib/exercises/types.ts';
	import {
		EXERCISE_CATEGORIES,
		exerciseCategoryLabel,
		exerciseFormatLabel
	} from '#lib/exercises/types.ts';
	import type { PageData } from './$types';
	import type { GradeCode } from '#lib/types/grades.ts';
	import { formatGradeShort, getMinGradeOrder } from '#lib/utils/grades.ts';

	let { data }: { data: PageData } = $props();

	// Snapshot of the initial data prop for $state initializers below.
	// svelte-ignore state_referenced_locally
	const initialData = data;

	// Sort type including client-side grades sorting
	type SortByField = 'title' | 'updated_at' | 'grades';

	// Local state for exercises (allows fetch-based updates).
	// The server returns a reshaped object where tags are lifted to top-level string[];
	// cast to Exercise[] so property accesses are typed correctly.
	// `ranked` : rangée sur au moins une notion (D41).
	let exercises = $state<(Exercise & { ranked?: boolean })[]>(
		initialData.exercises as unknown as (Exercise & { ranked?: boolean })[]
	);
	let pagination = $state(initialData.pagination);
	let sortBy = $state<SortByField>((initialData.sortBy as SortByField) || 'updated_at');
	let sortOrder = $state<'asc' | 'desc'>(initialData.sortOrder || 'desc');
	let isLoading = $state(false);

	// Filter state
	let searchQuery = $state(initialData.filters.search);
	let selectedCategory = $state<ExerciseCategory | ''>(
		(initialData.filters.category as ExerciseCategory) || ''
	);
	let selectedGradeLevels = $state<GradeCode[]>((initialData.filters.grades || []) as GradeCode[]);
	let unrankedOnly = $state(initialData.filters.unranked);

	// Delete confirmation
	let deletingId = $state<string | null>(null);
	let deleteDialogOpen = $state(false);
	let exerciseToDelete = $state<{ id: string; title: string } | null>(null);
	/** Fiches qui perdront l'exercice, nommées dans la confirmation (L198) */
	let deleteWarning = $state('');

	// Export/Import state
	let selectedExercises = new SvelteSet<string>();
	let exportDialogOpen = $state(false);
	let importDialogOpen = $state(false);

	// Preview state
	let previewDialogOpen = $state(false);
	let previewExercise = $state<Exercise | null>(null);

	/**
	 * Toggle exercise selection
	 */
	function toggleExercise(id: string) {
		if (selectedExercises.has(id)) {
			selectedExercises.delete(id);
		} else {
			selectedExercises.add(id);
		}
	}

	/**
	 * Select all exercises
	 */
	function selectAll() {
		selectedExercises.clear();
		exercises.forEach((ex) => selectedExercises.add(ex.id));
	}

	/**
	 * Clear selection
	 */
	function clearSelection() {
		selectedExercises.clear();
	}

	/**
	 * Open delete confirmation dialog
	 */
	async function openDeleteDialog(exercise: { id: string; title: string }) {
		// L198 : la confirmation nomme les fiches qui perdront l'exercice
		deletingId = exercise.id;
		const formData = new FormData();
		formData.append('exercise_id', exercise.id);
		const outcome = await submitAction<{ warning: string }>('?/deletePreview', formData);
		deletingId = null;
		if (!outcome.ok) {
			toaster.error(outcome.message);
			return;
		}
		deleteWarning = outcome.data?.warning ?? '';
		exerciseToDelete = exercise;
		deleteDialogOpen = true;
	}

	/**
	 * Open preview dialog
	 */
	function openPreview(exercise: (typeof exercises)[number]) {
		previewExercise = exercise as unknown as Exercise;
		previewDialogOpen = true;
	}

	/**
	 * Handle delete confirmation
	 */
	async function handleDelete() {
		if (!exerciseToDelete) return;

		deletingId = exerciseToDelete.id;
		deleteDialogOpen = false;

		const formData = new FormData();
		formData.append('exercise_id', exerciseToDelete.id);

		const outcome = await submitAction('?/delete', formData);

		if (outcome.ok) {
			toaster.success(`${lore.learning.exercise} supprimée`);
			// Refresh exercises list via fetch
			await fetchExercises(pagination.page);
		} else {
			toaster.error(outcome.message);
		}

		deletingId = null;
		exerciseToDelete = null;
	}

	/**
	 * Toggle all selection
	 */
	function toggleSelectAll() {
		if (selectedExercises.size === exercises.length) {
			clearSelection();
		} else {
			selectAll();
		}
	}

	/**
	 * Build URL params from current filter/sort state
	 */
	function buildParams(page = 1): URLSearchParams {
		const params = new URLSearchParams();

		if (searchQuery) params.set('search', searchQuery);
		if (selectedCategory) params.set('category', selectedCategory);
		if (selectedGradeLevels.length > 0) params.set('grades', selectedGradeLevels.join(','));
		if (unrankedOnly) params.set('non_rangees', '1');
		// grades sorting is client-side only, don't send to API
		if (sortBy !== 'updated_at' && sortBy !== 'grades') params.set('sortBy', sortBy);
		if (sortBy === 'grades') params.set('sortBy', 'grades'); // For URL persistence
		if (sortOrder !== 'desc') params.set('order', sortOrder);
		if (page > 1) params.set('page', String(page));

		return params;
	}

	/**
	 * Update browser URL without navigation
	 */
	function updateUrl(params: URLSearchParams) {
		const url = params.toString()
			? `${window.location.pathname}?${params.toString()}`
			: window.location.pathname;
		history.replaceState({}, '', url);
	}

	/**
	 * Sort exercises by grades (client-side)
	 */
	function sortByGradeLevels(exerciseList: typeof exercises): typeof exercises {
		return [...exerciseList].sort((a, b) => {
			const orderA = getMinGradeOrder(a.grades as GradeCode[] | null);
			const orderB = getMinGradeOrder(b.grades as GradeCode[] | null);
			return sortOrder === 'asc' ? orderA - orderB : orderB - orderA;
		});
	}

	/**
	 * Fetch exercises via API
	 */
	async function fetchExercises(page = 1) {
		isLoading = true;

		const params = buildParams(page);
		// Don't send grades sort to API
		if (sortBy === 'grades') {
			params.delete('sortBy');
		}
		updateUrl(buildParams(page)); // URL keeps sortBy for persistence

		try {
			const response = await fetch(`/api/teacher/exercises?${params.toString()}`);
			if (!response.ok) throw new Error('Impossible de charger les exercices');

			const result = await response.json();
			// Apply client-side sorting for grades
			if (sortBy === 'grades') {
				exercises = sortByGradeLevels(result.exercises);
			} else {
				exercises = result.exercises;
			}
			pagination = result.pagination;
		} catch (err) {
			console.error('Error fetching exercises:', err);
			toaster.error(`Erreur lors du chargement des ${lore.learning.exercise}s`);
		} finally {
			isLoading = false;
		}
	}

	/**
	 * Apply filters (fetch-based)
	 */
	function applyFilters() {
		fetchExercises(1);
	}

	/**
	 * Clear all filters
	 */
	function clearFilters() {
		searchQuery = '';
		selectedCategory = '';
		selectedGradeLevels = [];
		unrankedOnly = false;
		fetchExercises(1);
	}

	/**
	 * Toggle sort on a column
	 */
	function toggleSort(column: SortByField) {
		if (sortBy === column) {
			// Same column: toggle order
			sortOrder = sortOrder === 'asc' ? 'desc' : 'asc';
		} else {
			// Different column: switch to it with asc order for grades, desc for others
			sortBy = column;
			sortOrder = column === 'grades' ? 'asc' : 'desc';
		}
		fetchExercises(1);
	}

	/**
	 * Get category label from category value
	 */
	function getCategoryLabel(category: string): string {
		return exerciseCategoryLabel(category);
	}

	/**
	 * Format date
	 */
	function formatDate(dateString: string): string {
		const date = new Date(dateString);
		return date.toLocaleDateString('fr-FR', {
			day: 'numeric',
			month: 'short',
			year: 'numeric'
		});
	}
</script>

<svelte:head>
	<title>Banque de {lore.learning.exercise}s - Chiphre</title>
</svelte:head>

<div class="container mx-auto space-y-6 py-6">
	<!-- Header -->
	<div class="flex items-center justify-between">
		<div>
			<h1 class="text-3xl font-bold">Banque de {lore.learning.exercise}s</h1>
			<p class="text-muted-foreground">
				Gérez vos {lore.learning.exercise}s de mathématiques avec support LaTeX
			</p>
		</div>
		<div class="flex gap-2">
			<Button variant="outline" onclick={() => (importDialogOpen = true)}>Importer</Button>
			<Button href="/dashboard/teacher/contenu/exercices/new"
				>Nouvelle {lore.learning.exercise}</Button
			>
		</div>
	</div>

	<!-- Filters -->
	<Card.Root>
		<Card.Header>
			<Card.Title>Filtres</Card.Title>
		</Card.Header>
		<Card.Content>
			<form
				onsubmit={(e) => {
					e.preventDefault();
					applyFilters();
				}}
				class="grid gap-4 md:grid-cols-4"
			>
				<!-- Search -->
				<div class="space-y-2">
					<Label for="search">Recherche</Label>
					<Input
						id="search"
						type="text"
						placeholder="Titre ou source..."
						bind:value={searchQuery}
					/>
				</div>

				<!-- Category -->
				<div class="space-y-2">
					<Label for="category">Catégorie</Label>
					<select
						id="category"
						bind:value={selectedCategory}
						class="flex h-10 w-full rounded-md border border-input bg-background px-3 py-2 text-sm ring-offset-background file:border-0 file:bg-transparent file:text-sm file:font-medium placeholder:text-muted-foreground focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 focus-visible:outline-none disabled:cursor-not-allowed disabled:opacity-50"
					>
						<option value="">Toutes</option>
						{#each EXERCISE_CATEGORIES as cat (cat.value)}
							<option value={cat.value}>{cat.label}</option>
						{/each}
					</select>
				</div>

				<!-- Grade Level -->
				<div class="space-y-2">
					<Label>Niveau</Label>
					<GradeBadgeSelector bind:value={selectedGradeLevels} placeholder="Tous niveaux" />
				</div>

				<!-- Non rangées (D41) -->
				<div class="flex items-end pb-2 md:col-span-4">
					<MyCheckbox
						bind:checked={unrankedOnly}
						label="Seulement les {lore.learning.exercise}s rangées sur aucune notion"
					/>
				</div>

				<!-- Actions -->
				<div class="flex items-end gap-2">
					<Button type="submit" class="flex-1">{lore.actions.filter}</Button>
					<Button type="button" variant="outline" onclick={clearFilters}>Effacer</Button>
				</div>
			</form>
		</Card.Content>
	</Card.Root>

	<!-- Results count & Actions -->
	<div class="flex items-center justify-between">
		<div class="text-sm text-muted-foreground">
			{#if isLoading}
				Chargement...
			{:else}
				{pagination.total}
				{lore.learning.exercise}{pagination.total > 1 ? 's' : ''} trouvée{pagination.total > 1
					? 's'
					: ''}
			{/if}
		</div>
		{#if selectedExercises.size > 0}
			<div class="flex items-center gap-2">
				<span class="text-sm text-muted-foreground">
					{selectedExercises.size} sélectionné{selectedExercises.size > 1 ? 's' : ''}
				</span>
				<Button variant="outline" size="sm" onclick={() => (exportDialogOpen = true)}>
					Exporter
				</Button>
				<Button variant="ghost" size="sm" onclick={clearSelection}>Désélectionner</Button>
			</div>
		{/if}
	</div>

	<!-- Exercises table -->
	<Card.Root>
		<Card.Content class="p-0">
			<Table.Root>
				<Table.Header>
					<Table.Row>
						<Table.Head class="w-12">
							<input
								type="checkbox"
								checked={selectedExercises.size === exercises.length && exercises.length > 0}
								onchange={toggleSelectAll}
								class="h-4 w-4 cursor-pointer"
							/>
						</Table.Head>
						<Table.Head>
							<button
								onclick={() => toggleSort('title')}
								class="flex items-center gap-1 hover:text-foreground"
							>
								Titre
								{#if sortBy === 'title'}
									{#if sortOrder === 'desc'}
										<ArrowDown class="h-4 w-4" />
									{:else}
										<ArrowUp class="h-4 w-4" />
									{/if}
								{/if}
							</button>
						</Table.Head>
						<Table.Head>Catégorie</Table.Head>
						<Table.Head>
							<button
								onclick={() => toggleSort('grades')}
								class="flex items-center gap-1 hover:text-foreground"
							>
								Niveau
								{#if sortBy === 'grades'}
									{#if sortOrder === 'desc'}
										<ArrowDown class="h-4 w-4" />
									{:else}
										<ArrowUp class="h-4 w-4" />
									{/if}
								{/if}
							</button>
						</Table.Head>
						<Table.Head>Tags</Table.Head>
						<Table.Head>
							<button
								onclick={() => toggleSort('updated_at')}
								class="flex items-center gap-1 hover:text-foreground"
							>
								Modifié le
								{#if sortBy === 'updated_at'}
									{#if sortOrder === 'desc'}
										<ArrowDown class="h-4 w-4" />
									{:else}
										<ArrowUp class="h-4 w-4" />
									{/if}
								{/if}
							</button>
						</Table.Head>
						<!-- Colonne collée à droite : visible même quand le tableau défile (V292) -->
						<Table.Head class="sticky right-0 bg-card text-right">Actions</Table.Head>
					</Table.Row>
				</Table.Header>
				<Table.Body>
					{#if exercises.length === 0}
						<Table.Row>
							<Table.Cell colspan={7} class="py-8 text-center text-muted-foreground">
								Aucune {lore.learning.exercise} trouvée. Créez votre première {lore.learning
									.exercise} !
							</Table.Cell>
						</Table.Row>
					{:else}
						{#each exercises as exercise (exercise.id)}
							<Table.Row>
								<Table.Cell>
									<input
										type="checkbox"
										checked={selectedExercises.has(exercise.id)}
										onchange={() => toggleExercise(exercise.id)}
										class="h-4 w-4 cursor-pointer"
									/>
								</Table.Cell>
								<Table.Cell class="font-medium">
									<div class="flex items-center gap-2">
										{exercise.title || '(Sans titre)'}
										{#if exercise.ranked === false}
											<Badge variant="outline" class="text-xs font-normal text-muted-foreground">
												Non rangée
											</Badge>
										{/if}
										{#if exercise.is_public}
											<Tooltip.Provider>
												<Tooltip.Root>
													<Tooltip.Trigger>
														<Globe class="h-4 w-4 text-green-600" />
													</Tooltip.Trigger>
													<Tooltip.Content>
														<p>{lore.learning.exercise} publique</p>
													</Tooltip.Content>
												</Tooltip.Root>
											</Tooltip.Provider>
										{/if}
									</div>
								</Table.Cell>
								<Table.Cell>
									<div class="flex flex-wrap gap-1">
										<Badge variant="secondary">
											{getCategoryLabel(exercise.category)}
										</Badge>
										{#if exercise.format && exercise.format !== 'classic'}
											<Badge variant="outline">{exerciseFormatLabel(exercise.format)}</Badge>
										{/if}
									</div>
								</Table.Cell>
								<Table.Cell>
									<div class="flex flex-wrap gap-1">
										{#if exercise.grades && exercise.grades.length > 0}
											{#each exercise.grades.slice(0, 3) as grade (grade)}
												<Badge variant="secondary" class="text-xs"
													>{formatGradeShort(grade as GradeCode)}</Badge
												>
											{/each}
											{#if exercise.grades.length > 3}
												<Badge variant="secondary" class="text-xs">
													+{exercise.grades.length - 3}
												</Badge>
											{/if}
										{:else}
											<span class="text-sm text-muted-foreground">-</span>
										{/if}
									</div>
								</Table.Cell>
								<Table.Cell>
									<div class="flex flex-wrap gap-1">
										{#if exercise.tags && exercise.tags.length > 0}
											{#each exercise.tags.slice(0, 3) as tag (tag)}
												<Badge variant="outline" class="text-xs">{tag}</Badge>
											{/each}
											{#if exercise.tags.length > 3}
												<Badge variant="outline" class="text-xs">
													+{exercise.tags.length - 3}
												</Badge>
											{/if}
										{:else}
											<span class="text-sm text-muted-foreground">-</span>
										{/if}
									</div>
								</Table.Cell>
								<Table.Cell class="text-sm text-muted-foreground">
									{formatDate(exercise.updated_at)}
								</Table.Cell>
								<Table.Cell class="sticky right-0 bg-card text-right">
									<Tooltip.Provider>
										<div class="flex justify-end gap-1">
											<Tooltip.Root>
												<Tooltip.Trigger>
													{#snippet child({ props })}
														<Button
															{...props}
															size="icon"
															variant="ghost"
															onclick={(event: MouseEvent) => {
																if (typeof props.onclick === 'function') props.onclick(event);
																openPreview(exercise);
															}}
															class="h-8 w-8"
														>
															<Eye class="h-4 w-4" />
															<span class="sr-only">Prévisualiser</span>
														</Button>
													{/snippet}
												</Tooltip.Trigger>
												<Tooltip.Content>
													<p>Prévisualiser</p>
												</Tooltip.Content>
											</Tooltip.Root>
											<Tooltip.Root>
												<Tooltip.Trigger>
													{#snippet child({ props })}
														<Button
															{...props}
															size="icon"
															variant="ghost"
															href="/dashboard/teacher/contenu/exercices/{exercise.id}/assign"
															class="h-8 w-8"
														>
															<Send class="h-4 w-4" />
															<span class="sr-only">Assigner</span>
														</Button>
													{/snippet}
												</Tooltip.Trigger>
												<Tooltip.Content>
													<p>Assigner</p>
												</Tooltip.Content>
											</Tooltip.Root>
											<Tooltip.Root>
												<Tooltip.Trigger>
													{#snippet child({ props })}
														<Button
															{...props}
															size="icon"
															variant="ghost"
															href="/dashboard/teacher/contenu/exercices/{exercise.id}"
															class="h-8 w-8"
														>
															<Pencil class="h-4 w-4" />
															<span class="sr-only">Modifier</span>
														</Button>
													{/snippet}
												</Tooltip.Trigger>
												<Tooltip.Content>
													<p>Modifier</p>
												</Tooltip.Content>
											</Tooltip.Root>
											<Tooltip.Root>
												<Tooltip.Trigger>
													{#snippet child({ props })}
														<Button
															{...props}
															size="icon"
															variant="ghost"
															onclick={(event: MouseEvent) => {
																if (typeof props.onclick === 'function') props.onclick(event);
																openDeleteDialog({
																	id: exercise.id,
																	title: exercise.title || '(Sans titre)'
																});
															}}
															disabled={deletingId === exercise.id}
															class="h-8 w-8 text-destructive hover:bg-destructive/10 hover:text-destructive"
														>
															{#if deletingId === exercise.id}
																<Loader2 class="h-4 w-4 animate-spin" />
															{:else}
																<Trash2 class="h-4 w-4" />
															{/if}
															<span class="sr-only">{lore.actions.delete}</span>
														</Button>
													{/snippet}
												</Tooltip.Trigger>
												<Tooltip.Content>
													<p>{lore.actions.delete}</p>
												</Tooltip.Content>
											</Tooltip.Root>
										</div>
									</Tooltip.Provider>
								</Table.Cell>
							</Table.Row>
						{/each}
					{/if}
				</Table.Body>
			</Table.Root>
		</Card.Content>
	</Card.Root>

	<!-- Pagination -->
	{#if pagination.totalPages > 1}
		<div class="flex items-center justify-center gap-2">
			<Button
				variant="outline"
				disabled={pagination.page === 1 || isLoading}
				onclick={() => fetchExercises(pagination.page - 1)}
			>
				Précédent
			</Button>
			<span class="text-sm text-muted-foreground">
				Page {pagination.page} sur {pagination.totalPages}
			</span>
			<Button
				variant="outline"
				disabled={pagination.page === pagination.totalPages || isLoading}
				onclick={() => fetchExercises(pagination.page + 1)}
			>
				Suivant
			</Button>
		</div>
	{/if}
</div>

<!-- Export/Import Dialogs -->
<ExportDialog exerciseIds={Array.from(selectedExercises)} bind:open={exportDialogOpen} />
<ImportDialog bind:open={importDialogOpen} onSuccess={() => clearSelection()} />

<!-- Delete Confirmation Dialog -->
<ConfirmDialog
	bind:open={deleteDialogOpen}
	title="Supprimer cette {lore.learning.exercise} ?"
	description={`Vous allez supprimer la ${lore.learning.exercise} "${exerciseToDelete?.title || ''}". ${deleteWarning ? `${deleteWarning} ` : ''}Cette action est irréversible.`}
	confirmLabel={lore.actions.delete}
	variant="destructive"
	onConfirm={handleDelete}
/>

<!-- Preview Dialog -->
<Dialog.Root bind:open={previewDialogOpen}>
	<Dialog.Content class="max-h-[90vh] max-w-3xl overflow-y-auto">
		<Dialog.Header>
			<Dialog.Title>{previewExercise?.title || 'Prévisualisation'}</Dialog.Title>
			<Dialog.Description>Prévisualisation de la {lore.learning.exercise}</Dialog.Description>
		</Dialog.Header>
		<div class="py-4">
			{#if previewExercise}
				<ExerciseDisplay exercise={previewExercise} mode="template" />
			{/if}
		</div>
		<Dialog.Footer>
			<Button variant="outline" onclick={() => (previewDialogOpen = false)}>Fermer</Button>
		</Dialog.Footer>
	</Dialog.Content>
</Dialog.Root>
