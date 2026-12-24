<!--
	ExerciseSelector Component
	==========================

	A dialog-based component for selecting exercises to add to worksheets.
	Features search, filters, pagination, and exercise preview.

	Features:
	- Search exercises by title, source or statement (debounced)
	- Same filters as the teacher's library (ExerciseFiltersPanel, ADR 0058),
	  kept in the address of the worksheet page
	- Display results in a list with compact preview
	- Select multiple exercises
	- Full exercise preview in modal
	- Returns selected exercises to parent

	Usage:
	```svelte
	<script lang="ts">
	  import ExerciseSelector from '#lib/components/worksheets/ExerciseSelector.svelte';

	  let selectedIds = $state<string[]>([]);

	  function handleSelect(exercises: Exercise[]) {
	    // Handle selected exercises
	  }
	</script>

	<ExerciseSelector
	  onSelect={handleSelect}
	  selectedIds={selectedIds}
	  filterOptions={data.filterOptions}
	  limit={10}
	/>
	```
-->
<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	import { replaceState } from '$app/navigation';
	import { page as currentPage } from '$app/state';
	import { SvelteMap } from 'svelte/reactivity';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import * as Dialog from '#lib/components/ui/dialog/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import ExerciseFiltersPanel from '#lib/components/exercises/ExerciseFiltersPanel.svelte';
	import { Separator } from '#lib/components/ui/separator/index.ts';
	import { Checkbox } from '#lib/components/ui/checkbox/index.ts';
	import {
		Search,
		Filter,
		Plus,
		Eye,
		Loader2,
		FileText,
		ChevronLeft,
		ChevronRight,
		X
	} from '@lucide/svelte';
	import { formatGradeShort } from '#lib/utils/grades.ts';
	import { displayedGrades } from '#lib/exercises/level.ts';
	import { isParameterized } from '#lib/exercises/generator/instance-generator.ts';
	import type { Exercise } from '#lib/exercises/types.ts';
	import { getExerciseContentSafe, exerciseCategoryLabel } from '#lib/exercises/types.ts';
	import {
		EMPTY_EXERCISE_FILTERS,
		hasActiveExerciseFilters,
		parseExerciseFilters,
		withKnownClass,
		writeExerciseFilters,
		type ExerciseFilterOptions,
		type ExerciseFilterState
	} from '#lib/exercises/filters.ts';
	import ExercisePreview from './ExercisePreview.svelte';

	// Types
	interface ExerciseListItem extends Exercise {
		is_public?: boolean;
	}

	interface PaginationInfo {
		page: number;
		limit: number;
		total: number;
		totalPages: number;
	}

	// Props
	interface Props {
		onSelect: (exercises: Exercise[]) => void;
		/** Listes du panneau de filtres (`loadExerciseFilterOptions`) */
		filterOptions: ExerciseFilterOptions;
		selectedIds?: string[];
		limit?: number;
		open?: boolean;
	}

	let {
		onSelect,
		filterOptions,
		selectedIds = [],
		limit,
		open = $bindable(false)
	}: Props = $props();

	// State
	let exercises = $state<ExerciseListItem[]>([]);
	let pagination = $state<PaginationInfo>({ page: 1, limit: 20, total: 0, totalPages: 0 });
	let isLoading = $state(false);
	let loadError = $state<string | null>(null);

	// Filtres (ADR 0058 point 9) : lus de l'adresse à l'ouverture, réécrits dans l'adresse.
	let filters = $state<ExerciseFilterState>(structuredClone(EMPTY_EXERCISE_FILTERS));
	/** Filtres de la liste affichée (pas ceux en cours de saisie) */
	let appliedFilters = $state<ExerciseFilterState>(structuredClone(EMPTY_EXERCISE_FILTERS));
	let showFilters = $state(false);

	// Selection state - using SvelteMap for reactivity
	let selectedExercises = new SvelteMap<string, Exercise>();

	// Preview state
	let previewExercise = $state<Exercise | null>(null);
	let showPreview = $state(false);

	// Debounce timer
	let searchTimer: ReturnType<typeof setTimeout>;

	/** Numéro de la dernière recherche lancée : une réponse en retard est ignorée. */
	let lastRequest = 0;

	// Derived values
	let selectionCount = $derived(selectedExercises.size);
	let canSelectMore = $derived(limit === undefined || selectionCount < limit);
	let hasActiveFilters = $derived(hasActiveExerciseFilters(appliedFilters));

	/**
	 * Filtres de l'adresse de la fiche. L'adresse réelle, pas `page.url` : `replaceState`
	 * ne met pas `page.url` à jour. Tags et « non rangées » n'ont pas de champ ici :
	 * ignorés, sinon ils restreindraient la liste sans se voir.
	 */
	function filtersFromAddress(): ExerciseFilterState {
		const parsed = parseExerciseFilters(new URL(window.location.href).searchParams);
		return withKnownClass({ ...parsed, tags: [], unranked: false }, filterOptions.classes);
	}

	/** Écrit les filtres dans l'adresse ; ses autres paramètres (`version`…) restent. */
	function saveFiltersInAddress(): void {
		const url = new URL(window.location.href);
		writeExerciseFilters(url.searchParams, filters);
		if (url.href === window.location.href) return;
		replaceState(url, currentPage.state).catch((err: unknown) => {
			console.error('Filtres non gardés dans l’adresse :', err);
		});
	}

	/**
	 * Fetch exercises from API
	 */
	async function fetchExercises(
		page = 1,
		requested: ExerciseFilterState = $state.snapshot(filters)
	): Promise<void> {
		const request = ++lastRequest;
		isLoading = true;
		loadError = null;

		try {
			const params = new URLSearchParams();
			params.set('page', page.toString());
			params.set('limit', '20');

			writeExerciseFilters(params, requested);

			const response = await fetch(`/api/exercises?${params.toString()}`);
			if (!response.ok) {
				throw new Error('Impossible de charger les exercices');
			}

			const data = await response.json();
			if (request !== lastRequest) return;
			exercises = data.exercises;
			pagination = data.pagination;
			appliedFilters = requested;
		} catch (err) {
			if (request !== lastRequest) return;
			console.error('Error fetching exercises:', err);
			loadError = `Impossible de charger les ${lore.learning.exercise}s`;
		} finally {
			if (request === lastRequest) isLoading = false;
		}
	}

	/** Garde les filtres dans l'adresse et relance la recherche */
	function search(): void {
		clearTimeout(searchTimer);
		saveFiltersInAddress();
		fetchExercises(1);
	}

	/**
	 * Handle search input with debounce
	 */
	function handleSearchInput(value: string): void {
		filters.search = value;
		clearTimeout(searchTimer);
		searchTimer = setTimeout(search, 400);
	}

	/** Bouton du panneau : le panneau se replie pour montrer la liste */
	function applyFilters(): void {
		showFilters = false;
		search();
	}

	/**
	 * Clear all filters
	 */
	function clearFilters(): void {
		filters = structuredClone(EMPTY_EXERCISE_FILTERS);
		search();
	}

	/**
	 * Toggle exercise selection
	 * SvelteMap is automatically reactive, no need for self-assignment
	 */
	function toggleExercise(exercise: Exercise): void {
		if (selectedExercises.has(exercise.id)) {
			selectedExercises.delete(exercise.id);
		} else if (canSelectMore) {
			selectedExercises.set(exercise.id, exercise);
		}
	}

	/**
	 * Check if exercise is selected
	 */
	function isSelected(exerciseId: string): boolean {
		return selectedExercises.has(exerciseId) || selectedIds.includes(exerciseId);
	}

	/**
	 * Check if exercise is already in worksheet
	 */
	function isAlreadyAdded(exerciseId: string): boolean {
		return selectedIds.includes(exerciseId);
	}

	/**
	 * Open exercise preview
	 */
	function openPreview(exercise: Exercise): void {
		previewExercise = exercise;
		showPreview = true;
	}

	/**
	 * Close preview
	 */
	function closePreview(): void {
		showPreview = false;
		previewExercise = null;
	}

	/**
	 * Confirm selection and call onSelect callback
	 */
	function confirmSelection(): void {
		const selected = Array.from(selectedExercises.values());
		onSelect(selected);
		// Clear selection after confirming
		selectedExercises.clear();
		clearTimeout(searchTimer);
		open = false;
	}

	/**
	 * Cancel and close dialog
	 */
	function cancelSelection(): void {
		selectedExercises.clear();
		clearTimeout(searchTimer);
		open = false;
	}

	/**
	 * Handle dialog open state change
	 */
	function handleOpenChange(isOpen: boolean): void {
		if (isOpen) {
			// Reset state when opening
			selectedExercises.clear();
			showFilters = false;
			filters = filtersFromAddress();
			fetchExercises(1);
		} else {
			// Recherche tapée juste avant de fermer : ni requête ni adresse après coup
			clearTimeout(searchTimer);
		}
		open = isOpen;
	}

	/**
	 * Navigate to page
	 */
	function goToPage(page: number): void {
		if (page >= 1 && page <= pagination.totalPages) {
			// Les filtres de la liste affichée, pas ceux en cours de saisie dans le panneau
			fetchExercises(page, $state.snapshot(appliedFilters));
		}
	}

	/**
	 * Get category label from category value
	 */
	function getCategoryLabel(category: string): string {
		return exerciseCategoryLabel(category);
	}

	// Cleanup on unmount
	$effect(() => {
		return () => {
			clearTimeout(searchTimer);
		};
	});
</script>

<Dialog.Root {open} onOpenChange={handleOpenChange}>
	<Dialog.Trigger>
		{#snippet child({ props })}
			<Button {...props} variant="outline" class="gap-2">
				<Plus class="h-4 w-4" />
				Ajouter des {lore.learning.exercise}s
			</Button>
		{/snippet}
	</Dialog.Trigger>

	<Dialog.Content class="flex max-h-[90vh] flex-col sm:max-w-4xl">
		<Dialog.Header>
			<Dialog.Title>Sélectionner des {lore.learning.exercise}s</Dialog.Title>
			<Dialog.Description>
				{#if limit}
					{selectionCount} / {limit} {lore.learning.exercise}(s) sélectionnée(s)
				{:else if selectionCount > 0}
					{selectionCount} {lore.learning.exercise}(s) sélectionnée(s)
				{:else}
					Recherchez et sélectionnez les {lore.learning.exercise}s à ajouter
				{/if}
			</Dialog.Description>
		</Dialog.Header>

		<!-- Une seule zone défile : filtres dépliés et liste (marge : contour du champ non rogné) -->
		<div class="-m-1 flex min-h-0 flex-1 flex-col gap-4 overflow-y-auto p-1">
			<!-- Search and filters -->
			<div class="space-y-3">
				<div class="flex gap-2">
					<!-- Search input -->
					<div class="relative flex-1">
						<Search
							class="absolute top-1/2 left-3 h-4 w-4 -translate-y-1/2 text-muted-foreground"
						/>
						<Input
							type="search"
							aria-label="Rechercher une {lore.learning.exercise}"
							placeholder="Titre, source ou énoncé…"
							value={filters.search}
							oninput={(e) => handleSearchInput(e.currentTarget.value)}
							class="pl-10"
						/>
					</div>

					<!-- Filter toggle -->
					<Button
						variant="outline"
						size="icon"
						onclick={() => (showFilters = !showFilters)}
						class="relative"
						aria-label={showFilters ? 'Masquer les filtres' : 'Afficher les filtres'}
						aria-expanded={showFilters}
					>
						<Filter class="h-4 w-4" />
						{#if hasActiveFilters}
							<span class="absolute -top-1 -right-1 h-2 w-2 rounded-full bg-primary"></span>
						{/if}
					</Button>
				</div>

				<!-- Expandable filters -->
				{#if showFilters}
					<Card.Root>
						<Card.Content class="pt-4">
							<ExerciseFiltersPanel
								bind:value={filters}
								options={filterOptions}
								onapply={applyFilters}
								onclear={clearFilters}
								showSearch={false}
								idPrefix="selector-filters"
							/>
						</Card.Content>
					</Card.Root>
				{/if}
			</div>

			<Separator />

			<!-- Exercise list -->
			<div class="min-h-[300px]">
				{#if isLoading}
					<div class="flex items-center justify-center py-12">
						<Loader2 class="h-8 w-8 animate-spin text-muted-foreground" />
					</div>
				{:else if loadError}
					<div class="py-8 text-center">
						<p class="text-destructive">{loadError}</p>
						<Button variant="outline" size="sm" onclick={search} class="mt-4">Réessayer</Button>
					</div>
				{:else if exercises.length === 0}
					<div class="py-12 text-center text-muted-foreground">
						<FileText class="mx-auto h-12 w-12 opacity-50" />
						{#if hasActiveFilters || appliedFilters.search.trim()}
							<p class="mt-2">Aucune {lore.learning.exercise} ne correspond à ces filtres.</p>
							<Button variant="outline" size="sm" class="mt-3" onclick={clearFilters}>
								Retirer les filtres
							</Button>
						{:else}
							<p class="mt-2">Aucune {lore.learning.exercise} trouvée</p>
						{/if}
					</div>
				{:else}
					<div class="space-y-2">
						{#each exercises as exercise (exercise.id)}
							{@const alreadyAdded = isAlreadyAdded(exercise.id)}
							{@const selected = isSelected(exercise.id)}
							{@const disabled = alreadyAdded || (!selected && !canSelectMore)}
							{@const content = getExerciseContentSafe(exercise)}
							{@const shownGrades = displayedGrades(exercise.level)}

							<div
								class="flex items-start gap-3 rounded-lg border p-3 transition-colors hover:bg-muted/50 {selected &&
								!alreadyAdded
									? 'border-primary bg-primary/5'
									: ''} {alreadyAdded ? 'opacity-60' : ''}"
							>
								<!-- Checkbox -->
								<div class="pt-1">
									<Checkbox
										checked={selected}
										onCheckedChange={() => toggleExercise(exercise)}
										{disabled}
										aria-label="Sélectionner {exercise.title || lore.learning.exercise}"
									/>
								</div>

								<!-- Content -->
								<div class="min-w-0 flex-1">
									<div class="flex items-start justify-between gap-2">
										<div class="min-w-0 flex-1">
											<h4 class="truncate font-medium text-foreground">
												{exercise.title || '(Sans titre)'}
											</h4>
											<p class="mt-1 line-clamp-2 text-sm text-muted-foreground">
												{content.statement_md.slice(0, 150)}{content.statement_md.length > 150
													? '...'
													: ''}
											</p>
										</div>

										<!-- Preview button -->
										<Button
											variant="ghost"
											size="icon"
											class="h-8 w-8 shrink-0"
											onclick={() => openPreview(exercise)}
											aria-label="Aperçu de la {lore.learning.exercise}"
										>
											<Eye class="h-4 w-4" />
										</Button>
									</div>

									<!-- Metadata -->
									<div class="mt-2 flex flex-wrap items-center gap-2">
										<Badge variant="secondary">
											{getCategoryLabel(exercise.category)}
										</Badge>

										{#if isParameterized(exercise)}
											<Badge variant="outline">Paramétrable</Badge>
										{/if}

										{#if shownGrades.length > 0}
											{#each shownGrades.slice(0, 2) as grade (grade)}
												<Badge variant="outline" class="text-xs">
													{formatGradeShort(grade)}
												</Badge>
											{/each}
											{#if shownGrades.length > 2}
												<span class="text-xs text-muted-foreground">
													+{shownGrades.length - 2}
												</span>
											{/if}
										{/if}

										{#if alreadyAdded}
											<Badge variant="secondary">Déjà ajoutée</Badge>
										{/if}
									</div>
								</div>
							</div>
						{/each}
					</div>
				{/if}
			</div>

			<!-- Pagination -->
			{#if pagination.totalPages > 1}
				<div class="flex items-center justify-between border-t pt-4">
					<p class="text-sm text-muted-foreground">
						Page {pagination.page} sur {pagination.totalPages} ({pagination.total}
						{lore.learning.exercise}s)
					</p>
					<div class="flex gap-2">
						<Button
							variant="outline"
							size="icon"
							disabled={pagination.page <= 1}
							onclick={() => goToPage(pagination.page - 1)}
							aria-label="Page précédente"
						>
							<ChevronLeft class="h-4 w-4" />
						</Button>
						<Button
							variant="outline"
							size="icon"
							disabled={pagination.page >= pagination.totalPages}
							onclick={() => goToPage(pagination.page + 1)}
							aria-label="Page suivante"
						>
							<ChevronRight class="h-4 w-4" />
						</Button>
					</div>
				</div>
			{/if}
		</div>

		<Dialog.Footer class="gap-2 sm:gap-0">
			<Button variant="outline" onclick={cancelSelection}>{lore.actions.cancel}</Button>
			<Button onclick={confirmSelection} disabled={selectionCount === 0}>
				Ajouter {selectionCount}
				{lore.learning.exercise}(s)
			</Button>
		</Dialog.Footer>
	</Dialog.Content>
</Dialog.Root>

<!-- Exercise Preview Dialog -->
<Dialog.Root bind:open={showPreview}>
	<Dialog.Content class="max-h-[90vh] max-w-3xl overflow-hidden">
		<Dialog.Header>
			<div class="flex items-center justify-between">
				<Dialog.Title>Aperçu de la {lore.learning.exercise}</Dialog.Title>
				<Button variant="ghost" size="icon" onclick={closePreview} class="h-8 w-8">
					<X class="h-4 w-4" />
				</Button>
			</div>
		</Dialog.Header>

		<div class="max-h-[70vh] overflow-y-auto">
			{#if previewExercise}
				<ExercisePreview exercise={previewExercise} />
			{/if}
		</div>

		<Dialog.Footer>
			{#if previewExercise && !isAlreadyAdded(previewExercise.id)}
				{@const selected = isSelected(previewExercise.id)}
				<Button
					variant={selected ? 'secondary' : 'default'}
					onclick={() => {
						if (previewExercise) toggleExercise(previewExercise);
					}}
					disabled={!selected && !canSelectMore}
				>
					{selected ? 'Retirer de la sélection' : 'Ajouter à la sélection'}
				</Button>
			{/if}
			<Button variant="outline" onclick={closePreview}>Fermer</Button>
		</Dialog.Footer>
	</Dialog.Content>
</Dialog.Root>
