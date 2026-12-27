<!--
	L'écran d'une fiche, chez l'élève et dans l'aperçu d'un modèle de chapitre.
	En aperçu (`previewBackHref` donné) : aucune requête d'écriture ni vers les API réservées à
	l'élève ; la maîtrise ne change qu'à l'écran, les signalements restent vides.
-->
<script lang="ts">
	import TemplatePreviewBanner from '#lib/components/cours/TemplatePreviewBanner.svelte';
	import { lore } from '#lib/config/lore.ts';
	import WorksheetHeader from './WorksheetHeader.svelte';
	import ExerciseListItem from './ExerciseListItem.svelte';
	import ExerciseModal from './ExerciseModal.svelte';
	import StudentReportsPanel from '#lib/components/worksheets/student/StudentReportsPanel.svelte';
	import * as Card from '#lib/components/ui/card/index.ts';
	import * as Tabs from '#lib/components/ui/tabs/index.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { FileText, AlertTriangle, Star, Archive } from '@lucide/svelte';
	import type { TextSize } from '#lib/typst/text-size.ts';
	import type { MasteryStatus, ExerciseMasteryListResponse } from '#lib/types/exercise-mastery.ts';
	import type {
		StudentErrorReportView,
		StudentExerciseView,
		StudentSectionView,
		StudentWorksheetView
	} from '#lib/types/worksheets.ts';
	import { groupExercisesForDisplay } from '#lib/worksheets/exercise-numbering.ts';
	import { page } from '$app/state';
	import {
		ANCHOR_HIGHLIGHT_MS,
		exerciseAnchorId,
		scrollToAnchoredExercise
	} from '#lib/worksheets/exercise-anchor.ts';
	import { provideContentLocale } from '#lib/components/markdown/content-locale.ts';
	import { isContentLocale } from '#lib/types/locale.ts';

	interface Props {
		data: { worksheet: StudentWorksheetView; textSize?: TextSize; easyReading?: boolean };
		/** Aperçu d'un modèle : où « Quitter » ramène. Absent : la page de l'élève */
		previewBackHref?: string;
	}

	let { data, previewBackHref }: Props = $props();

	let preview = $derived(previewBackHref !== undefined);

	// Derived values
	let worksheet = $derived(data.worksheet);
	let exercises = $derived<StudentExerciseView[]>(worksheet.exercises ?? []);
	let sections = $derived<StudentSectionView[]>(worksheet.sections ?? []);

	// Langue de la fiche pour tous les rendus markdown de la page (point décimal en
	// anglais) ; une valeur inattendue retombe sur le français.
	provideContentLocale(() => (isContentLocale(worksheet.language) ? worksheet.language : 'fr'));
	let exerciseCount = $derived(exercises.length);
	let assignmentId = $derived(worksheet.assignment_id);

	/**
	 * Consultation seule : la fiche vient d'une classe que l'élève a quittée. Le
	 * serveur refuse déjà ses écritures — on ne les lui propose pas, plutôt que
	 * de le laisser buter dessus.
	 */
	let readOnly = $derived(worksheet.read_only === true);

	// Groupement et numérotation : `#lib/worksheets/exercise-numbering.ts`, la même
	// règle que le générateur PDF. Elle était réécrite ici, et une troisième
	// copie avait déjà divergé — d'où le module partagé.
	// Fiche mélangée : l'ordre de la copie, servi par l'API, prime sur `position`
	// (le même que dans le PDF).
	let displayGroups = $derived(
		groupExercisesForDisplay(exercises, sections, {
			preserveExerciseOrder: worksheet.shuffled === true
		})
	);

	// Ordre visuel, utilisé pour la numérotation et la navigation dans la modale.
	let visualOrderExercises = $derived(
		displayGroups.flatMap((g) => g.exercises.map((e) => e.exercise))
	);

	// Arrivée par la notification d'un signalement (D6) : l'ancre
	// `#exercice-<id>` vise un exercice de fiche ; la page défile jusqu'à lui et
	// le met brièvement en évidence.
	let highlightedExerciseId = $state<string | null>(null);

	$effect(() => {
		const hash = page.url.hash;
		if (exercises.length === 0) return;
		const id = scrollToAnchoredExercise(hash);
		if (!id) return;
		highlightedExerciseId = id;
		const timer = setTimeout(() => {
			highlightedExerciseId = null;
		}, ANCHOR_HIGHLIGHT_MS);
		return () => clearTimeout(timer);
	});

	// Check if there are essential exercises (for legend display)
	let hasEssentialExercises = $derived(exercises.some((e: StudentExerciseView) => e.is_essential));

	// Modal state
	let modalOpen = $state(false);
	let currentExerciseIndex = $state(0);

	// Mastery tracking state
	let masteryMap = $state(new Map<string, MasteryStatus>());
	let savingMasteryForExercise = $state<string | null>(null);

	// Error reports state (array of reports per exercise)
	let reportsMap = $state(new Map<string, StudentErrorReportView[]>());

	// Current exercise mastery status for the modal
	let currentExercise = $derived(visualOrderExercises[currentExerciseIndex]);
	let currentExerciseMasteryStatus = $derived<MasteryStatus>(
		currentExercise ? (masteryMap.get(currentExercise.exercise_id) ?? 'not_worked') : 'not_worked'
	);
	let isSavingMastery = $derived(
		currentExercise ? savingMasteryForExercise === currentExercise.exercise_id : false
	);

	// Fetch mastery statuses and error reports on mount
	$effect(() => {
		// Aperçu : ces lectures sont réservées à l'élève
		if (preview) return;
		fetchMasteryStatuses();
		fetchErrorReports();
	});

	async function fetchMasteryStatuses() {
		try {
			const response = await fetch('/api/student/exercise-mastery');
			if (!response.ok) {
				console.error('Failed to fetch mastery statuses');
				return;
			}
			const data: ExerciseMasteryListResponse = await response.json();

			// Populate the mastery map
			const newMap = new Map<string, MasteryStatus>();
			for (const item of data.mastery) {
				newMap.set(item.exercise_id, item.status);
			}
			masteryMap = newMap;
		} catch (error) {
			console.error('Error fetching mastery statuses:', error);
		}
	}

	async function fetchErrorReports() {
		try {
			const response = await fetch(`/api/student/worksheets/${assignmentId}/reports`);
			if (!response.ok) {
				console.error('Failed to fetch error reports');
				return;
			}
			const data: { reports: StudentErrorReportView[] } = await response.json();

			// Group reports by worksheet_exercise_id
			const newMap = new Map<string, StudentErrorReportView[]>();
			for (const report of data.reports) {
				const existing = newMap.get(report.worksheet_exercise_id) ?? [];
				existing.push(report);
				newMap.set(report.worksheet_exercise_id, existing);
			}
			reportsMap = newMap;
		} catch (error) {
			console.error('Error fetching error reports:', error);
		}
	}

	async function updateMastery(exerciseId: string, status: MasteryStatus) {
		if (preview) {
			masteryMap = new Map(masteryMap).set(exerciseId, status);
			toaster.success('Statut mis à jour');
			return;
		}

		// Set loading state
		savingMasteryForExercise = exerciseId;

		// Optimistic update
		const previousStatus = masteryMap.get(exerciseId);
		masteryMap.set(exerciseId, status);
		// Force reactivity by reassigning
		masteryMap = new Map(masteryMap);

		try {
			const response = await fetch(`/api/student/exercise-mastery/${exerciseId}`, {
				method: 'PUT',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({ status })
			});

			if (!response.ok) {
				// Revert on failure
				if (previousStatus !== undefined) {
					masteryMap.set(exerciseId, previousStatus);
				} else {
					masteryMap.delete(exerciseId);
				}
				masteryMap = new Map(masteryMap);
				toaster.error('Erreur lors de la mise à jour du statut');
			} else {
				toaster.success('Statut mis à jour');
			}
		} catch (error) {
			// Revert on error
			if (previousStatus !== undefined) {
				masteryMap.set(exerciseId, previousStatus);
			} else {
				masteryMap.delete(exerciseId);
			}
			masteryMap = new Map(masteryMap);
			console.error('Error updating mastery status:', error);
			toaster.error('Erreur lors de la mise à jour du statut');
		} finally {
			savingMasteryForExercise = null;
		}
	}

	function handleMasteryChange(status: MasteryStatus) {
		const exercise = visualOrderExercises[currentExerciseIndex];
		if (exercise) {
			updateMastery(exercise.exercise_id, status);
		}
	}

	function openExercise(index: number) {
		currentExerciseIndex = index;
		modalOpen = true;
	}

	function handleNavigate(index: number) {
		currentExerciseIndex = index;
	}

	function handleOpenChange(open: boolean) {
		modalOpen = open;
	}

	function handleReportCreated(worksheetExerciseId: string, report: StudentErrorReportView) {
		// Add the new report to the array for this exercise
		const existing = reportsMap.get(worksheetExerciseId) ?? [];
		// Add at the beginning (most recent first)
		reportsMap.set(worksheetExerciseId, [report, ...existing]);
		// Force reactivity
		reportsMap = new Map(reportsMap);
	}
</script>

<svelte:head>
	<title>{worksheet.title} | Chiphre</title>
</svelte:head>

<div class="container mx-auto max-w-4xl px-4 py-8">
	<!-- Breadcrumb -->

	<!-- Header -->
	{#if preview}
		<TemplatePreviewBanner />
	{/if}
	<WorksheetHeader
		{worksheet}
		textSize={data.textSize}
		easyReading={data.easyReading}
		{previewBackHref}
	/>

	{#if readOnly}
		<!-- Le dire franchement : sans ce bandeau, l'élève constaterait
		     l'absence des boutons sans comprendre pourquoi. -->
		<div
			class="mt-4 flex items-start gap-3 rounded-lg border border-border bg-muted/50 p-4 text-sm"
		>
			<Archive class="mt-0.5 h-4 w-4 shrink-0 text-muted-foreground" />
			<p class="text-muted-foreground">
				<span class="font-medium text-foreground">Consultation seule.</span>
				Cette fiche vient d'une classe que tu as quittée : tu peux la relire, mais tu ne peux plus y répondre
				ni signaler une erreur.
			</p>
		</div>
	{/if}

	<!-- Content Tabs -->
	<section class="mt-8">
		<Tabs.Root value="exercises" class="space-y-6">
			<Tabs.List>
				<Tabs.Trigger value="exercises" class="gap-2">
					<FileText class="h-4 w-4" />
					{lore.learning.exercise}s ({exerciseCount})
				</Tabs.Trigger>
				{#if !readOnly}
					<Tabs.Trigger value="reports" class="gap-2">
						<AlertTriangle class="h-4 w-4" />
						Signalements
					</Tabs.Trigger>
				{/if}
			</Tabs.List>

			<!-- Exercises Tab -->
			<Tabs.Content value="exercises" class="space-y-6">
				<!-- Legend for essential exercises -->
				{#if hasEssentialExercises}
					<div class="flex items-center gap-2 text-sm text-muted-foreground">
						<Star class="h-4 w-4 fill-amber-500 text-amber-500" />
						<span>= {lore.learning.exercise}s indispensables</span>
					</div>
				{/if}

				{#if exercises.length === 0}
					<!-- Empty State -->
					<Card.Root class="border-dashed">
						<Card.Content class="flex min-h-48 items-center justify-center p-6">
							<p class="text-center text-muted-foreground">
								Aucune {lore.learning.exercise} disponible pour cette fiche.
							</p>
						</Card.Content>
					</Card.Root>
				{:else}
					<!-- Exercise List grouped by sections -->
					{#each displayGroups as group (group.section?.id ?? 'unsectioned')}
						{@const section = group.section}

						{#if group.exercises.length > 0}
							<div class="space-y-3">
								{#if section}
									<!-- Section Header -->
									<div class="mb-4 border-l-4 border-primary pl-4">
										<h3 class="text-lg font-semibold">{section.title}</h3>
										{#if section.instructions}
											<p class="mt-1 text-sm text-muted-foreground">{section.instructions}</p>
										{/if}
									</div>
								{:else if sections.length > 0}
									<!-- Unsectioned exercises header (only if there are sections) -->
									<div class="mb-4 border-l-4 border-muted pl-4">
										<h3 class="text-lg font-semibold text-muted-foreground">
											Autres {lore.learning.exercise}s
										</h3>
									</div>
								{/if}

								<!-- `number` vient du module de numérotation : plus de recherche
								     d'indice à chaque rendu, et surtout plus de règle recopiée. -->
								{#each group.exercises as { exercise, number, label } (exercise.id)}
									{@const highlighted = highlightedExerciseId === exercise.id}
									<!-- Ancre d'un exercice de fiche : cible des notifications de signalement -->
									<div
										id={exerciseAnchorId(exercise.id)}
										data-highlighted={highlighted}
										class="scroll-mt-24 rounded-lg transition-shadow duration-500 {highlighted
											? 'ring-2 ring-amber-400 ring-offset-2'
											: ''}"
									>
										<ExerciseListItem
											{exercise}
											index={label}
											masteryStatus={masteryMap.get(exercise.exercise_id) ?? 'not_worked'}
											onclick={() => openExercise(number - 1)}
										/>
									</div>
								{/each}
							</div>
						{/if}
					{/each}
				{/if}
			</Tabs.Content>

			<!-- Reports Tab -->
			{#if !readOnly}
				<Tabs.Content value="reports">
					<StudentReportsPanel {assignmentId} {preview} />
				</Tabs.Content>
			{/if}
		</Tabs.Root>
	</section>
</div>

<!-- Exercise Modal -->
<ExerciseModal
	exercises={visualOrderExercises}
	currentIndex={currentExerciseIndex}
	open={modalOpen}
	masteryStatus={currentExerciseMasteryStatus}
	{isSavingMastery}
	{assignmentId}
	{reportsMap}
	{readOnly}
	{preview}
	onOpenChange={handleOpenChange}
	onNavigate={handleNavigate}
	onMasteryChange={handleMasteryChange}
	onReportCreated={handleReportCreated}
/>
