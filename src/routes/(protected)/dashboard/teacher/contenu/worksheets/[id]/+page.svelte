<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	import { refreshAll } from '$app/navigation';
	import { Button } from '#lib/components/ui/button/index.ts';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import { page } from '$app/state';
	import { templatePreviewReturn } from '#lib/navigation/return-links.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import * as Tabs from '#lib/components/ui/tabs/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import ExerciseSelector from '#lib/components/worksheets/ExerciseSelector.svelte';
	import ExerciseList from '#lib/components/worksheets/ExerciseList.svelte';
	import ExerciseConfigModal from '#lib/components/worksheets/ExerciseConfigModal.svelte';
	import PdfPreview from '#lib/components/worksheets/PdfPreview.svelte';
	import CorrectionManager from '#lib/components/worksheets/CorrectionManager.svelte';
	import WorksheetAssignmentForm from '#lib/components/worksheets/WorksheetAssignmentForm.svelte';
	import AddWorksheetToJournalDialog from '#lib/components/journal/AddWorksheetToJournalDialog.svelte';
	import MetadataCards from '#lib/components/worksheets/MetadataCards.svelte';
	import ErrorReportsPanel from '#lib/components/worksheets/teacher/ErrorReportsPanel.svelte';
	import {
		ArrowLeft,
		Send,
		Archive,
		RotateCcw,
		FileText,
		Loader2,
		FileDown,
		Users,
		Plus,
		FilePenLine,
		Pencil,
		UserPlus,
		AlertCircle,
		Gauge,
		Printer,
		Eye
	} from '@lucide/svelte';
	import type { PageData } from './$types';
	import type {
		WorksheetWithRelations,
		WorksheetSectionRow,
		WorksheetExerciseWithExercise,
		WorksheetAssignmentWithRelations
	} from '#lib/types/worksheets.ts';
	import {
		WORKSHEET_TYPE_ICONS,
		WORKSHEET_TYPE_LABELS,
		WORKSHEET_STATUS_VARIANTS,
		WORKSHEET_STATUS_LABELS,
		ASSIGNMENT_STATUS_LABELS
	} from '#lib/utils/worksheet-constants.ts';
	import type { Exercise } from '#lib/exercises/types.ts';
	import { worksheetLocale } from '#lib/types/worksheets.ts';
	import { worksheetHeader } from '#lib/worksheets/worksheet-header.ts';
	import { assignmentCopiesHref } from '#lib/navigation/return-links.ts';
	import { fetchBatchStudents } from '#lib/worksheets/batch-students.ts';
	import type { CopyRecipient } from '#lib/worksheets/student-copies.ts';
	import UntranslatedExercisesNotice from '#lib/components/worksheets/UntranslatedExercisesNotice.svelte';
	import OffProgrammeNotice from '#lib/components/worksheets/OffProgrammeNotice.svelte';
	import WorksheetCitationsNotice from '#lib/components/worksheets/WorksheetCitationsNotice.svelte';
	import WorksheetVersionsBar from '#lib/components/worksheets/WorksheetVersionsBar.svelte';
	import WorksheetTracksCard from '#lib/components/worksheets/WorksheetTracksCard.svelte';
	import MySelect from '#lib/components/MySelect.svelte';
	import {
		hasNamedTracks,
		linesOfTrack,
		sectionsOfTrack,
		trackDisplayName
	} from '#lib/worksheets/worksheet-tracks.ts';
	import { worksheetApiUrl } from '#lib/worksheets/worksheet-version-url.ts';
	import ConfirmDialog from '#lib/components/ui/confirm-dialog/ConfirmDialog.svelte';
	import {
		assignmentVersionBadge,
		switchVersionMessage
	} from '#lib/worksheets/assignment-version.ts';
	import { assignmentBadgeLabel, assignmentTrackName } from '#lib/worksheets/assignment-track.ts';

	let { data }: { data: PageData } = $props();

	/** Ouverte depuis l'aperçu d'un modèle de chapitre : retour à l'aperçu */
	const previewReturn = $derived(templatePreviewReturn(page.url.searchParams));

	// Loading states
	let publishing = $state(false);
	let unpublishing = $state(false);
	let archiving = $state(false);
	let unarchiving = $state(false);
	let addingExercises = $state(false);

	// Exercise selector state
	let exerciseSelectorOpen = $state(false);

	// Exercise config modal state
	let configModalOpen = $state(false);
	let selectedExercise = $state<WorksheetExerciseWithExercise | null>(null);

	// Extended assignment type with multi-class support
	type AssignmentWithExtras = WorksheetAssignmentWithRelations & {
		correctionStatus?: unknown;
	};

	// Assignment state
	let assignments = $state<AssignmentWithExtras[]>([]);
	// « Passer à la vN » (ADR 0050, A7) : l'affectation et la version visée, en attente de confirmation
	let versionSwitch = $state<{
		assignmentId: string;
		versionId: string;
		number: number;
		students: number | null;
	} | null>(null);
	let versionSwitchOpen = $state(false);
	let assignmentsLoading = $state(false);
	let showAssignmentForm = $state(false);
	let editingAssignment = $state<AssignmentWithExtras | null>(null);
	let selectedAssignment = $state<AssignmentWithExtras | null>(null);
	let classes = $state<{ id: string; name: string }[]>([]);
	// Les élèves de l'onglet « Lot » de l'aperçu PDF : ceux des affectations de la fiche
	let batchStudents = $state<CopyRecipient[]>([]);
	let batchStudentsSeq = 0;

	// Type-safe worksheet access with local state for updates.
	// Snapshot intentional: $effect below resets it on data changes.
	// svelte-ignore state_referenced_locally
	let worksheetData = $state(data.worksheet as WorksheetWithRelations);

	// Pending changes for metadata editing (single source of truth for edits)
	let pendingChanges = $state<Partial<WorksheetWithRelations>>({});

	// Update local state when data changes (e.g., after refreshAll)
	$effect(() => {
		worksheetData = data.worksheet as WorksheetWithRelations;
		pendingChanges = {}; // Reset pending changes when server data changes
	});

	// Effective worksheet = server data + pending changes (for display)
	let effectiveWorksheet = $derived.by(() => {
		const merged = { ...worksheetData, ...pendingChanges };
		// Deep merge config if both exist
		if (pendingChanges.config && worksheetData.config) {
			merged.config = { ...worksheetData.config, ...pendingChanges.config };
		}
		return merged as WorksheetWithRelations;
	});

	// Check if there are pending changes
	let hasPendingChanges = $derived(Object.keys(pendingChanges).length > 0);

	// Derived values
	let worksheet = $derived(worksheetData);
	let isDraft = $derived(worksheet.status === 'draft');
	// Le contenu de la version affichée (sections, exercices) se modifie dans un brouillon, ou
	// quand la version est en préparation, même fiche publiée (ADR 0050, Q1)
	let contentEditable = $derived(isDraft || worksheet.edited_version?.status === 'preparing');

	// Déclinaisons (ADR 0050, 2b-2) : le PDF se fait par déclinaison (B6), la Principale d'abord
	let namedTracks = $derived(hasNamedTracks(data.tracks));
	let pdfTrackChoice = $state<string | null>(null);
	let pdfTrackId = $derived(
		data.tracks?.tracks.some((track) => track.id === pdfTrackChoice)
			? pdfTrackChoice
			: (data.tracks?.tracks.find((track) => track.is_main)?.id ?? null)
	);
	let pdfWorksheet = $derived.by(() => {
		if (!namedTracks || !data.tracks || !pdfTrackId) return worksheet;
		const labels = data.tracks.labels[pdfTrackId] ?? {};
		const lines = worksheet.exercises ?? [];
		return {
			...worksheet,
			// Mélangée : sans numéro posé, la copie se numérote en continu (Q18)
			exercises: linesOfTrack(lines, labels, worksheet.config?.shuffle_exercises === true),
			sections: sectionsOfTrack(worksheet.sections ?? [], lines, labels)
		};
	});
	// Réponses sur le sujet (ADR 0030) : le réglage des cadres s'affiche sous chaque exercice
	let answersOnSheet = $derived(worksheetHeader(worksheet.type, worksheet.config).answersOnSheet);

	// Get IDs of already added exercises
	let existingExerciseIds = $derived(worksheet.exercises?.map((e) => e.exercise_id) ?? []);

	/**
	 * Handle status change (publish/unpublish/archive/unarchive)
	 */
	type StatusAction = 'publish' | 'unpublish' | 'archive' | 'unarchive';

	async function handleStatusChange(action: StatusAction) {
		const actionConfig: Record<
			StatusAction,
			{
				status: 'published' | 'archived' | 'draft';
				setLoading: () => void;
				resetLoading: () => void;
				success: string;
				error: string;
			}
		> = {
			publish: {
				status: 'published',
				setLoading: () => (publishing = true),
				resetLoading: () => (publishing = false),
				success: 'Feuille publiee',
				error: 'Erreur lors de la publication'
			},
			unpublish: {
				status: 'draft',
				setLoading: () => (unpublishing = true),
				resetLoading: () => (unpublishing = false),
				success: 'Feuille depubliee',
				error: 'Erreur lors de la depublication'
			},
			archive: {
				status: 'archived',
				setLoading: () => (archiving = true),
				resetLoading: () => (archiving = false),
				success: 'Feuille archivee',
				error: "Erreur lors de l'archivage"
			},
			unarchive: {
				status: 'draft',
				setLoading: () => (unarchiving = true),
				resetLoading: () => (unarchiving = false),
				success: 'Feuille restauree en brouillon',
				error: 'Erreur lors de la restauration'
			}
		};

		const config = actionConfig[action];
		config.setLoading();

		try {
			const response = await fetch(`/api/worksheets/${worksheet.id}`, {
				method: 'PUT',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({ status: config.status })
			});

			if (!response.ok) {
				const error = await response.json().catch(() => ({ message: 'Erreur inconnue' }));
				throw new Error(error.message || config.error);
			}

			toaster.success(config.success);
			await refreshAll();
		} catch (error) {
			console.error('Status change error:', error);
			toaster.error(error instanceof Error ? error.message : config.error);
		} finally {
			config.resetLoading();
		}
	}

	/**
	 * Handle adding selected exercises to worksheet
	 */
	async function handleAddExercises(exercises: Exercise[]): Promise<void> {
		if (exercises.length === 0) return;

		addingExercises = true;

		try {
			// Get current max position
			const currentMaxPosition = worksheet.exercises?.length ?? 0;

			// Add exercises sequentially to maintain order
			let addedCount = 0;
			for (let i = 0; i < exercises.length; i++) {
				const exercise = exercises[i];
				const response = await fetch(
					worksheetApiUrl(`/api/worksheets/${worksheet.id}/exercises`, data.editedVersionId),
					{
						method: 'POST',
						headers: { 'Content-Type': 'application/json' },
						body: JSON.stringify({
							exercise_id: exercise.id,
							position: currentMaxPosition + i + 1
						})
					}
				);

				if (response.ok) {
					addedCount++;
				} else {
					const errorData = await response.json().catch(() => ({}));
					console.error(`Failed to add exercise ${exercise.id}:`, errorData);
				}
			}

			if (addedCount > 0) {
				toaster.success(`${addedCount} ${lore.learning.exercise}(s) ajoutée(s)`);
				// Refresh the page data to show new exercises
				await refreshAll();
			}

			if (addedCount < exercises.length) {
				toaster.warning(`${exercises.length - addedCount} exercice(s) n'ont pas pu etre ajoutes`);
			}
		} catch (err) {
			console.error('Error adding exercises:', err);
			toaster.error(`Erreur lors de l'ajout des ${lore.learning.exercise}s`);
		} finally {
			addingExercises = false;
			exerciseSelectorOpen = false;
		}
	}

	/**
	 * Handle sections change from ExerciseList
	 */
	function handleSectionsChange(newSections: WorksheetSectionRow[]) {
		worksheetData = {
			...worksheetData,
			sections: newSections
		};
	}

	/**
	 * Handle exercises change from ExerciseList
	 */
	function handleExercisesChange(newExercises: WorksheetExerciseWithExercise[]) {
		worksheetData = {
			...worksheetData,
			exercises: newExercises
		};
	}

	/**
	 * Handle edit exercise click - open config modal
	 */
	function handleEditExercise(exercise: WorksheetExerciseWithExercise) {
		selectedExercise = exercise;
		configModalOpen = true;
	}

	/**
	 * Handle exercise config save
	 */
	function handleExerciseSave(updatedExercise: WorksheetExerciseWithExercise) {
		const newExercises = (worksheet.exercises ?? []).map((e) =>
			e.id === updatedExercise.id ? updatedExercise : e
		);
		handleExercisesChange(newExercises);
	}

	/**
	 * Load assignments for the worksheet
	 */
	async function loadAssignments(): Promise<boolean> {
		assignmentsLoading = true;
		try {
			const response = await fetch(`/api/worksheets/${worksheet.id}/assignments`);
			const data = await response.json();
			if (response.ok) {
				assignments = data.assignments || [];
				// L'affectation ouverte suit : son état de correction vient d'être relu (L241)
				if (selectedAssignment) {
					const openId = selectedAssignment.id;
					selectedAssignment = assignments.find((a) => a.id === openId) ?? null;
				}
				return true;
			}
		} catch (err) {
			console.error('Error loading assignments:', err);
		} finally {
			assignmentsLoading = false;
		}
		return false;
	}

	/**
	 * Les élèves du lot de PDF : ceux de toutes les affectations de la fiche
	 * (classes visées et élèves visés nommément), relus à chaque ouverture de
	 * l'onglet PDF
	 */
	async function loadBatchStudents() {
		// Deux ouvertures rapprochées de l'onglet : seule la dernière lecture compte
		const seq = ++batchStudentsSeq;
		const assignmentsRead = await loadAssignments();
		const result = await fetchBatchStudents(
			fetch,
			assignments.map((assignment) => assignment.id)
		);
		if (seq !== batchStudentsSeq) return;
		batchStudents = result.students;
		// Affectations illisibles : sans ce message, le lot dirait « aucun élève » à tort
		if (!assignmentsRead) {
			toaster.error('Élèves du lot : les affectations de la fiche n’ont pas pu être lues');
		} else if (result.failedAssignments > 0) {
			toaster.error('Élèves du lot incomplets : une affectation n’a pas pu être lue');
		}
	}

	/**
	 * Load user's classes
	 */
	async function loadClasses() {
		try {
			const response = await fetch('/api/teacher/classes');
			const data = await response.json();
			if (response.ok) {
				classes = data.classes || [];
			}
		} catch (err) {
			console.error('Error loading classes:', err);
		}
	}

	/** Élèves qui ont l'affectation, d'après l'état de la correction ; `null` : inconnu */
	function assignmentStudentCount(assignment: AssignmentWithExtras): number | null {
		const status = assignment.correctionStatus as { totalStudents?: number } | null | undefined;
		return typeof status?.totalStudents === 'number' ? status.totalStudents : null;
	}

	function askVersionSwitch(
		assignment: AssignmentWithExtras,
		newer: { id: string; number: number },
		event: MouseEvent
	): void {
		event.stopPropagation();
		versionSwitch = {
			assignmentId: assignment.id,
			versionId: newer.id,
			number: newer.number,
			students: assignmentStudentCount(assignment)
		};
		versionSwitchOpen = true;
	}

	/** Passe l'affectation à la version choisie ; les réglages de correction suivent (Q14) */
	async function confirmVersionSwitch(): Promise<void> {
		if (!versionSwitch) return;
		const { assignmentId, versionId, number } = versionSwitch;
		const response = await fetch(`/api/worksheets/assignments/${assignmentId}`, {
			method: 'PATCH',
			headers: { 'Content-Type': 'application/json' },
			body: JSON.stringify({ worksheet_version_id: versionId })
		});
		if (!response.ok) {
			const body = await response.json().catch(() => ({ message: '' }));
			toaster.error(body.message || 'Impossible de changer la version');
			return;
		}
		toaster.success(`Affectation passée à la v${number}`);
		versionSwitch = null;
		// La liste et le nombre d'affectations de chaque version (menu de l'éditeur)
		await Promise.all([loadAssignments(), refreshAll()]);
	}

	/**
	 * Handle assignment form success (create or edit)
	 */
	async function handleAssignmentFormSuccess(): Promise<void> {
		showAssignmentForm = false;
		editingAssignment = null;
		// La liste, et les affectations de chaque version (bandeau de l'éditeur, ADR 0050)
		await Promise.all([loadAssignments(), refreshAll()]);
	}

	/**
	 * Handle edit assignment click
	 */
	function handleEditAssignment(assignment: AssignmentWithExtras, event: MouseEvent): void {
		event.stopPropagation();
		editingAssignment = assignment;
		showAssignmentForm = true;
	}

	/**
	 * Handle assignment update (refresh)
	 */
	async function handleAssignmentUpdate() {
		await loadAssignments();
	}

	/**
	 * Handle field change from MetadataCards (updates pending changes)
	 */
	function handleFieldChange(field: string, value: unknown) {
		pendingChanges = { ...pendingChanges, [field]: value };
	}

	/**
	 * Handle saving all pending changes to the server
	 */
	async function handleSaveChanges(): Promise<void> {
		if (!hasPendingChanges) return;

		// Les notions partent en identifiants, dans l'ordre (ADR 0041) ; le serveur
		// relit leurs noms et compose le titre
		const { classifications, ...fields } = pendingChanges;
		const body = classifications
			? { ...fields, notions: classifications.map((n) => n.node_id) }
			: fields;
		// Le total fixé à la main va sur la version affichée (ADR 0050, Q6)
		const response = await fetch(
			worksheetApiUrl(`/api/worksheets/${worksheet.id}`, data.editedVersionId),
			{
				method: 'PUT',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify(body)
			}
		);

		if (!response.ok) {
			const errorData = await response.json().catch(() => ({ message: 'Erreur serveur' }));
			throw new Error(errorData.message || 'Erreur lors de la sauvegarde');
		}

		// Update local worksheet data with the response
		const { worksheet: updatedWorksheet } = await response.json();
		worksheetData = { ...worksheetData, ...updatedWorksheet };
		const styleChanged = 'style_id' in pendingChanges;

		// Clear pending changes after successful save
		pendingChanges = {};

		// Nouveau style : la fiche d'un style du prof se relit pour le PDF
		if (styleChanged) await refreshAll();

		toaster.success('Modifications enregistrees');
	}

	/**
	 * Cancel all pending changes
	 */
	function handleCancelChanges() {
		pendingChanges = {};
	}
</script>

<svelte:head>
	<title>{worksheet.title || 'Feuille'} - Chiphre</title>
</svelte:head>

<div class="container mx-auto max-w-5xl py-6">
	<!-- Header -->
	<BackLink
		href={previewReturn?.href ?? '/dashboard/teacher/contenu/worksheets'}
		label={previewReturn?.label ?? 'Retour aux fiches'}
	/>
	<div class="mb-6 flex items-start justify-between">
		<div class="flex items-start gap-4">
			<div>
				<div class="flex items-center gap-3">
					<h1 class="text-3xl font-bold">{worksheet.title || '(Sans titre)'}</h1>
					<Badge variant={WORKSHEET_STATUS_VARIANTS[worksheet.status]}>
						{WORKSHEET_STATUS_LABELS[worksheet.status]}
					</Badge>
				</div>
				{#if worksheet.type}
					{@const TypeIcon = WORKSHEET_TYPE_ICONS[worksheet.type]}
					<p class="mt-1 text-muted-foreground">
						<span class="inline-flex items-center gap-1">
							<TypeIcon class="h-4 w-4" />
							{WORKSHEET_TYPE_LABELS[worksheet.type]}
						</span>
					</p>
				{/if}
			</div>
		</div>

		<!-- Actions -->
		<div class="flex items-center gap-1">
			<!-- Travail à faire de la classe (ADR 0053, Q5) ; pas un sujet d'évaluation -->
			{#if worksheet.status === 'published' && worksheet.type !== 'assessment' && worksheet.type !== 'exam'}
				<AddWorksheetToJournalDialog worksheetId={worksheet.id} />
			{/if}
			{#if worksheet.status === 'draft'}
				<Button
					variant="default"
					size="icon"
					disabled={publishing}
					onclick={() => handleStatusChange('publish')}
					title="Publier"
				>
					{#if publishing}
						<Loader2 class="h-4 w-4 animate-spin" />
					{:else}
						<Send class="h-4 w-4" />
					{/if}
				</Button>
			{/if}
			{#if worksheet.status === 'published'}
				<Button
					variant="outline"
					size="icon"
					disabled={unpublishing}
					onclick={() => handleStatusChange('unpublish')}
					title="Repasser en brouillon"
				>
					{#if unpublishing}
						<Loader2 class="h-4 w-4 animate-spin" />
					{:else}
						<FilePenLine class="h-4 w-4" />
					{/if}
				</Button>
			{/if}
			{#if worksheet.status !== 'archived'}
				<Button
					variant="outline"
					size="icon"
					disabled={archiving}
					onclick={() => handleStatusChange('archive')}
					title="Archiver"
				>
					{#if archiving}
						<Loader2 class="h-4 w-4 animate-spin" />
					{:else}
						<Archive class="h-4 w-4" />
					{/if}
				</Button>
			{/if}
			{#if worksheet.status === 'archived'}
				<Button
					variant="outline"
					size="icon"
					disabled={unarchiving}
					onclick={() => handleStatusChange('unarchive')}
					title="Restaurer"
				>
					{#if unarchiving}
						<Loader2 class="h-4 w-4 animate-spin" />
					{:else}
						<RotateCcw class="h-4 w-4" />
					{/if}
				</Button>
			{/if}
		</div>
	</div>

	<!-- Versions de la fiche (ADR 0050) -->
	<WorksheetVersionsBar
		worksheetId={worksheet.id}
		worksheetStatus={worksheet.status}
		versions={data.worksheetVersions}
		editedVersionId={data.editedVersionId}
	/>

	<!-- Déclinaisons de la fiche (ADR 0050, Q24) -->
	{#if data.tracks}
		<WorksheetTracksCard
			worksheetId={worksheet.id}
			view={data.tracks}
			disabled={worksheet.status === 'archived'}
			onchanged={refreshAll}
		/>
	{/if}

	<!-- Content -->
	<div class="space-y-6">
		<!-- Metadata with inline editing -->
		<MetadataCards
			worksheet={effectiveWorksheet}
			styles={data.styles}
			nodes={data.nodes}
			{hasPendingChanges}
			onFieldChange={isDraft ? handleFieldChange : undefined}
			onSave={isDraft ? handleSaveChanges : undefined}
			onCancel={isDraft ? handleCancelChanges : undefined}
		/>

		<!-- Main content tabs -->
		<Tabs.Root
			value="exercises"
			class="mt-6"
			onValueChange={(value) => {
				if (value === 'assignments') {
					loadAssignments();
					loadClasses();
				}
				if (value === 'pdf') {
					loadBatchStudents();
				}
			}}
		>
			<Tabs.List class="grid w-full grid-cols-4">
				<Tabs.Trigger value="exercises">
					<FileText class="mr-2 h-4 w-4" />
					{lore.learning.exercise}s
				</Tabs.Trigger>
				<Tabs.Trigger value="assignments" disabled={worksheet.status === 'draft'}>
					<Users class="mr-2 h-4 w-4" />
					Assignations
				</Tabs.Trigger>
				<Tabs.Trigger value="reports" disabled={worksheet.status === 'draft'}>
					<AlertCircle class="mr-2 h-4 w-4" />
					Signalements
				</Tabs.Trigger>
				<Tabs.Trigger value="pdf">
					<FileDown class="mr-2 h-4 w-4" />
					PDF
				</Tabs.Trigger>
			</Tabs.List>

			<!-- Exercises Tab -->
			<Tabs.Content value="exercises" class="space-y-6">
				<div class="space-y-4">
					<UntranslatedExercisesNotice
						exercises={worksheet.exercises ?? []}
						config={worksheet.config}
						class="mb-4"
					/>

					<OffProgrammeNotice
						exercises={worksheet.exercises ?? []}
						type={worksheet.type}
						class="mb-4"
					/>

					<WorksheetCitationsNotice report={data.citations} class="mb-4" />

					<ExerciseList
						worksheetId={worksheet.id}
						worksheetVersionId={data.editedVersionId}
						exercises={worksheet.exercises ?? []}
						sections={worksheet.sections ?? []}
						readonly={!contentEditable}
						onExercisesChange={handleExercisesChange}
						onSectionsChange={handleSectionsChange}
						onEditExercise={handleEditExercise}
						{answersOnSheet}
						answerFrameMode={worksheet.config.answer_frames ?? 'question'}
						language={worksheetLocale(worksheet.config)}
						versionChoices={data.versionChoices}
						versionsLocked={worksheet.status === 'archived'}
						onVersionChange={refreshAll}
						tracks={data.tracks}
						onTracksChange={refreshAll}
					>
						{#snippet actions()}
							{#if contentEditable}
								{#if addingExercises}
									<Button variant="outline" disabled>
										<Loader2 class="mr-2 h-4 w-4 animate-spin" />
										Ajout en cours...
									</Button>
								{:else}
									<ExerciseSelector
										bind:open={exerciseSelectorOpen}
										onSelect={handleAddExercises}
										selectedIds={existingExerciseIds}
										filterOptions={data.filterOptions}
									/>
								{/if}
							{/if}
						{/snippet}
					</ExerciseList>
				</div>
			</Tabs.Content>

			<!-- Assignments Tab -->
			<Tabs.Content value="assignments" class="space-y-6">
				{#if worksheet.status === 'draft'}
					<Card.Root>
						<Card.Content class="py-8 text-center">
							<p class="text-muted-foreground">
								Publiez la feuille pour pouvoir creer des assignations.
							</p>
						</Card.Content>
					</Card.Root>
				{:else if showAssignmentForm}
					<WorksheetAssignmentForm
						worksheetId={worksheet.id}
						worksheetTitle={worksheet.title}
						{classes}
						assignment={editingAssignment ?? undefined}
						versions={data.worksheetVersions}
						tracks={data.tracks?.tracks ?? []}
						otherAssignments={assignments.filter((a) => a.id !== editingAssignment?.id)}
						studentCount={editingAssignment ? assignmentStudentCount(editingAssignment) : null}
						onSuccess={handleAssignmentFormSuccess}
						onCancel={() => {
							showAssignmentForm = false;
							editingAssignment = null;
						}}
					/>
				{:else if selectedAssignment}
					<!-- Correction Manager for selected assignment -->
					{@const selectedClasses = selectedAssignment.classes || []}
					{@const selectedStudents = selectedAssignment.assigned_students || []}
					<div class="space-y-4">
						<div class="flex items-center justify-between">
							<div class="space-y-1">
								<h3 class="text-lg font-medium">
									{selectedAssignment.title || worksheet.title}
								</h3>
								<div class="flex flex-wrap items-center gap-2 text-sm text-muted-foreground">
									<Users class="h-4 w-4" />
									{#if selectedClasses.length === 0}
										<span>Aucun {lore.entities.class}</span>
									{:else if selectedClasses.length === 1}
										<span>{selectedClasses[0].name}</span>
									{:else}
										{#each selectedClasses as cls (cls.id)}
											<Badge variant="outline" class="text-xs">{cls.name}</Badge>
										{/each}
									{/if}
									{#if selectedStudents.length > 0}
										<span class="text-muted-foreground">
											+ {selectedStudents.length} eleve(s) individuel(s)
										</span>
									{/if}
								</div>
							</div>
							<div class="flex gap-2">
								<Button
									variant="outline"
									size="sm"
									href="/dashboard/teacher/contenu/worksheets/{worksheet.id}/assignments/{selectedAssignment.id}/preview"
								>
									<Eye class="mr-2 h-4 w-4" />
									Previsualiser
								</Button>
								<Button
									variant="outline"
									size="sm"
									href={assignmentCopiesHref(worksheet.id, selectedAssignment.id)}
								>
									<Printer class="mr-2 h-4 w-4" />
									Imprimer une copie par élève
								</Button>
								<Button
									variant="outline"
									size="sm"
									onclick={(e) => {
										if (selectedAssignment) {
											handleEditAssignment(selectedAssignment, e);
										}
									}}
								>
									<Pencil class="mr-2 h-4 w-4" />
									Modifier
								</Button>
								<Button variant="outline" onclick={() => (selectedAssignment = null)}>
									<ArrowLeft class="mr-2 h-4 w-4" />
									Retour
								</Button>
							</div>
						</div>
						<CorrectionManager
							assignment={selectedAssignment}
							correctionStatus={selectedAssignment.correctionStatus as {
								mode: 'manual' | 'immediate' | 'scheduled' | 'after_due';
								isReleased: boolean;
								releaseAt: string | null;
								studentsWithAccess: number;
								totalStudents: number;
							} | null}
							worksheetId={worksheet.id}
							classes={selectedClasses}
							students={selectedStudents}
							onUpdate={handleAssignmentUpdate}
						/>
					</div>
				{:else}
					<!-- Assignments List -->
					<div class="space-y-4">
						<div class="flex justify-end">
							<Button onclick={() => (showAssignmentForm = true)}>
								<Plus class="mr-2 h-4 w-4" />
								Nouvelle assignation
							</Button>
						</div>

						{#if assignmentsLoading}
							<Card.Root>
								<Card.Content class="py-8 text-center">
									<Loader2 class="mx-auto h-6 w-6 animate-spin" />
									<p class="mt-2 text-sm text-muted-foreground">Chargement des assignations...</p>
								</Card.Content>
							</Card.Root>
						{:else if assignments.length === 0}
							<Card.Root>
								<Card.Content class="py-8 text-center">
									<Users class="mx-auto mb-4 h-12 w-12 text-muted-foreground/50" />
									<p class="text-muted-foreground">Aucune assignation pour cette feuille.</p>
									<p class="mt-1 text-sm text-muted-foreground">
										Cliquez sur "Nouvelle assignation" pour distribuer cette feuille a une classe.
									</p>
								</Card.Content>
							</Card.Root>
						{:else}
							<div class="grid gap-4">
								{#each assignments as assignment (assignment.id)}
									{@const assignmentClasses = assignment.classes || []}
									{@const assignedStudents = assignment.assigned_students || []}
									{@const versionBadge = assignmentVersionBadge(
										data.worksheetVersions,
										assignment.worksheet_version_id
									)}
									<!-- « v2 · Soutien » ; rien de plus pour la Principale (ADR 0050, Q32) -->
									{@const badgeLabel = assignmentBadgeLabel(
										versionBadge?.number ?? null,
										assignmentTrackName(data.tracks?.tracks ?? [], assignment.worksheet_track_id)
									)}
									<Card.Root
										class="cursor-pointer transition-colors hover:bg-muted/50"
										onclick={() => (selectedAssignment = assignment)}
									>
										<Card.Content class="p-4">
											<div class="flex items-start justify-between gap-4">
												<div class="min-w-0 flex-1 space-y-2">
													<div class="flex items-center gap-2">
														<h4 class="truncate font-medium">
															{assignment.title || worksheet.title}
														</h4>
														<Badge
															variant={assignment.status === 'active' ? 'default' : 'secondary'}
														>
															{ASSIGNMENT_STATUS_LABELS[assignment.status] || assignment.status}
														</Badge>
														{#if badgeLabel}
															<Badge variant="outline">{badgeLabel}</Badge>
														{/if}
													</div>

													<!-- Version plus récente prête (ADR 0050, A7) -->
													{#if versionBadge?.newer}
														{@const newer = versionBadge.newer}
														<div class="flex flex-wrap items-center gap-2">
															<span class="text-sm text-muted-foreground">
																Une version plus récente existe (v{newer.number})
															</span>
															<Button
																variant="outline"
																size="sm"
																onclick={(e) => askVersionSwitch(assignment, newer, e)}
															>
																Passer à la v{newer.number}
															</Button>
														</div>
													{/if}

													<!-- Classes list -->
													<div class="flex flex-wrap items-center gap-1.5">
														<Users class="h-4 w-4 text-muted-foreground" />
														{#if assignmentClasses.length === 0}
															<span class="text-sm text-muted-foreground"
																>Aucun {lore.entities.class}</span
															>
														{:else if assignmentClasses.length === 1}
															<span class="text-sm text-muted-foreground">
																{assignmentClasses[0].name}
															</span>
														{:else}
															{#each assignmentClasses as cls (cls.id)}
																<Badge variant="outline" class="text-xs">
																	{cls.name}
																</Badge>
															{/each}
														{/if}
													</div>

													<!-- Individual students count -->
													{#if assignedStudents.length > 0}
														<div class="flex items-center gap-1.5">
															<UserPlus class="h-4 w-4 text-muted-foreground" />
															<span class="text-sm text-muted-foreground">
																{assignedStudents.length} eleve(s) individuel(s)
															</span>
														</div>
													{/if}

													{#if assignment.closes_at}
														<p class="text-xs text-muted-foreground">
															Visible jusqu'au: {new Date(assignment.closes_at).toLocaleDateString(
																'fr-FR'
															)}
														</p>
													{/if}
												</div>

												<!-- Right side: correction mode and action buttons -->
												<div class="flex flex-col items-end gap-2">
													<div class="text-right text-sm text-muted-foreground">
														<p class="text-xs">Mode correction:</p>
														<Badge variant="outline">
															{assignment.correction_release_mode === 'manual'
																? 'Manuel'
																: assignment.correction_release_mode === 'immediate'
																	? 'Immediat'
																	: assignment.correction_release_mode === 'scheduled'
																		? 'Programme'
																		: 'Apres date limite'}
														</Badge>
													</div>
													<div class="flex gap-1">
														<Button
															variant="ghost"
															size="sm"
															href="/dashboard/teacher/contenu/worksheets/{worksheet.id}/assignments/{assignment.id}/preview"
															onclick={(e) => e.stopPropagation()}
															title="Previsualiser comme eleve"
														>
															<Eye class="h-4 w-4" />
															<span class="sr-only">Previsualiser</span>
														</Button>
														<Button
															variant="ghost"
															size="sm"
															href="/dashboard/teacher/contenu/worksheets/{worksheet.id}/assignments/{assignment.id}/progress"
															onclick={(e) => e.stopPropagation()}
															title="Voir l'avancement des élèves"
														>
															<Gauge class="h-4 w-4" />
														</Button>
														<Button
															variant="ghost"
															size="sm"
															href={assignmentCopiesHref(worksheet.id, assignment.id)}
															onclick={(e) => e.stopPropagation()}
															title="Imprimer une copie par élève"
														>
															<Printer class="h-4 w-4" />
															<span class="sr-only">Imprimer une copie par élève</span>
														</Button>
														<Button
															variant="ghost"
															size="sm"
															href="/dashboard/teacher/contenu/worksheets/{worksheet.id}/assignments/{assignment.id}/reports"
															onclick={(e) => e.stopPropagation()}
															title="Voir les signalements"
														>
															<AlertCircle class="h-4 w-4" />
														</Button>
														<Button
															variant="ghost"
															size="sm"
															onclick={(e) => handleEditAssignment(assignment, e)}
															title="Modifier l'assignation"
														>
															<Pencil class="h-4 w-4" />
														</Button>
													</div>
												</div>
											</div>
										</Card.Content>
									</Card.Root>
								{/each}
							</div>
						{/if}
					</div>
				{/if}
			</Tabs.Content>

			<!-- Reports Tab - Worksheet-wide aggregated view -->
			<Tabs.Content value="reports" class="space-y-6">
				{#if worksheet.status === 'draft'}
					<Card.Root>
						<Card.Content class="py-8 text-center">
							<p class="text-muted-foreground">
								Publiez la feuille pour pouvoir consulter les signalements.
							</p>
						</Card.Content>
					</Card.Root>
				{:else}
					<!-- Show all reports across all assignments with assignment filter -->
					<ErrorReportsPanel worksheetId={worksheet.id} />
				{/if}
			</Tabs.Content>

			<!-- PDF Tab -->
			<Tabs.Content value="pdf" class="space-y-6">
				<!-- L'avertissement des exercices non traduits est dans l'aperçu : il suit la langue d'impression -->
				{#if namedTracks && data.tracks}
					<div class="flex flex-wrap items-center gap-2">
						<span class="text-sm font-medium">Déclinaison à imprimer</span>
						<MySelect
							value={pdfTrackId ?? undefined}
							items={data.tracks.tracks.map((track) => ({
								value: track.id,
								label: trackDisplayName(track)
							}))}
							onValueChange={(value: string) => (pdfTrackChoice = value)}
							triggerAriaLabel="Déclinaison à imprimer"
						/>
					</div>
				{/if}
				<PdfPreview worksheet={pdfWorksheet} students={batchStudents} />
			</Tabs.Content>
		</Tabs.Root>
	</div>
</div>

<!-- Confirmation du changement de version d'une affectation (ADR 0050, A7, D2) -->
<ConfirmDialog
	bind:open={versionSwitchOpen}
	title={versionSwitch ? `Passer à la v${versionSwitch.number} ?` : 'Changer de version ?'}
	description={switchVersionMessage(versionSwitch?.students ?? null)}
	confirmLabel={versionSwitch ? `Passer à la v${versionSwitch.number}` : 'Confirmer'}
	variant="default"
	onConfirm={() => void confirmVersionSwitch()}
	onCancel={() => (versionSwitch = null)}
/>

<!-- Exercise configuration modal -->
<ExerciseConfigModal
	bind:open={configModalOpen}
	exercise={selectedExercise}
	worksheetId={worksheet.id}
	worksheetVersionId={data.editedVersionId}
	sections={worksheet.sections ?? []}
	language={worksheetLocale(worksheet.config)}
	onSave={handleExerciseSave}
/>
