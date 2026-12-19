<!--
	WorksheetAssignmentForm Component
	===================================

	Form for creating and editing worksheet assignments.
	Une distribution vise UNE classe ou des élèves choisis, jamais les deux (ADR 0054).

	Features:
	- Deux modes : « Ouvrir à une classe » (rien dans « Mon travail », ADR 0053) /
	  « Donner à des élèves choisis » (ouvre et met dans « Mon travail »)
	- Création : plusieurs classes cochées = une distribution par classe ; modification : une classe
	- Une classe : « Différencier par groupes » (ADR 0054, points 6 à 8), groupes recopiés de la
	  classe puis ajustés pour cette distribution ; aucun groupe par défaut
	- Individual student selection with MultiClassStudentSelector
	- Create and Edit modes
	- Availability dates configuration
	- Online consultation mode toggle

	Note: Correction settings (mode, publication date, per-exercise visibility)
	are managed separately via CorrectionManager after assignment creation.

	Props:
	- worksheetId: string
	- worksheetTitle: string
	- classes: Array of class objects
	- assignment?: existing assignment for edit mode
	- versions: versions de la fiche (ADR 0050) ; menu à partir de deux versions prêtes
	- tracks: déclinaisons de la fiche (ADR 0050, Q31) ; menu dès une déclinaison nommée
	- otherAssignments: les autres affectations de la fiche (avertissement Q33)
	- onSuccess?: callback after success
	- onCancel?: callback for cancel
-->
<script lang="ts">
	import { onMount } from 'svelte';
	import { lore } from '#lib/config/lore.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import { Textarea } from '#lib/components/ui/textarea/index.ts';
	import * as Alert from '#lib/components/ui/alert/index.ts';
	import MySelect from '#lib/components/MySelect.svelte';
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import MultiClassStudentSelector from '#lib/components/worksheets/MultiClassStudentSelector.svelte';
	import AssignmentGroupsEditor from '#lib/components/worksheets/AssignmentGroupsEditor.svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { Loader2, Users, Calendar, Monitor, Info } from '@lucide/svelte';
	import type {
		WorksheetAssignmentInsert,
		WorksheetAssignmentWithRelations
	} from '#lib/types/worksheets.ts';
	import { GUIDANCE_LEVEL_ITEMS, readGuidanceLevel } from '#lib/worksheets/worksheet-copy.ts';
	import ConfirmDialog from '#lib/components/ui/confirm-dialog/ConfirmDialog.svelte';
	import {
		assignableVersionItems,
		latestReadyVersionId,
		switchVersionMessage,
		type AssignableVersion
	} from '#lib/worksheets/assignment-version.ts';
	import {
		alreadyServedMessage,
		alreadyServedStudents,
		assignableTrackItems,
		switchAssignmentTitle,
		type AssignmentTrack,
		type ClassStudent,
		type ServingAssignment
	} from '#lib/worksheets/assignment-track.ts';
	import {
		draftsFromPayload,
		groupDraftsError,
		groupsChanged,
		groupsPayload,
		type GroupDraft,
		type GroupPayload
	} from '#lib/worksheets/assignment-groups-draft.ts';

	// ============================================================================
	// TYPES
	// ============================================================================

	interface ClassOption {
		id: string;
		name: string;
	}

	/** Ce que vise une distribution (ADR 0054) */
	type Target = 'class' | 'students';

	// ============================================================================
	// PROPS
	// ============================================================================

	interface Props {
		worksheetId: string;
		worksheetTitle: string;
		classes: ClassOption[];
		assignment?: WorksheetAssignmentWithRelations;
		/** Versions de la fiche (ADR 0050) */
		versions?: AssignableVersion[];
		/** Déclinaisons de la fiche (ADR 0050, point 11) ; vide : pas de menu */
		tracks?: AssignmentTrack[];
		/** Les autres affectations de la fiche : un élève nommé que sa classe sert déjà (Q33) */
		otherAssignments?: ServingAssignment[];
		/** Élèves qui ont l'affectation (confirmation d'un changement de version) */
		studentCount?: number | null;
		onSuccess?: () => void;
		onCancel?: () => void;
	}

	let {
		worksheetId,
		worksheetTitle,
		classes,
		assignment,
		versions = [],
		tracks = [],
		otherAssignments = [],
		studentCount = null,
		onSuccess,
		onCancel
	}: Props = $props();

	// ============================================================================
	// DERIVED: Check if edit mode
	// ============================================================================

	let isEditMode = $derived(!!assignment);

	// ============================================================================
	// FORM STATE - Initialize from assignment if editing
	// ============================================================================

	// Snapshot of the initial assignment prop for $state initializers below.
	// svelte-ignore state_referenced_locally
	const initialAssignment = assignment;

	let title = $state<string>(initialAssignment?.title || '');
	let instructions = $state<string>(initialAssignment?.instructions || '');
	let individualized = $state<boolean>(initialAssignment?.individualized ?? true);

	// Niveau de guidage des versions distribuées (ADR 0023) : guidé par défaut
	let guidanceLevel = $state<string>(readGuidanceLevel(initialAssignment?.guidance_level));

	// Multi-class selection - extract class IDs from assignment
	// `classes` vient de la jonction et porte TOUTES les classes visées. Le repli
	// sur `class_id` n'en rendait qu'une : rouvrir une affectation multi-classes
	// puis enregistrer aurait effacé les autres.
	let selectedClassIds = $state<string[]>(initialAssignment?.classes?.map((c) => c.id) ?? []);
	// Modification : une classe au plus, choisie dans un menu simple
	let editClassId = $state<string>(initialAssignment?.classes?.[0]?.id ?? '');

	// Ce que vise la distribution (ADR 0054) : une classe, ou des élèves choisis
	let target = $state<Target>(
		initialAssignment &&
			(initialAssignment.classes ?? []).length === 0 &&
			(initialAssignment.assigned_students ?? []).length > 0
			? 'students'
			: 'class'
	);

	// Individual student selection - extract student IDs from assignment
	let selectedStudentIds = $state<string[]>(
		initialAssignment?.assigned_students?.map((s) => s.id) || []
	);

	// Les classes visées, selon le mode (création : plusieurs ; modification : une)
	let targetClassIds = $derived(
		target !== 'class' ? [] : isEditMode ? (editClassId ? [editClassId] : []) : selectedClassIds
	);
	let targetStudentIds = $derived(target === 'students' ? selectedStudentIds : []);

	// Availability dates
	let availableFrom = $state<string>(
		initialAssignment?.available_from
			? new Date(initialAssignment.available_from).toISOString().slice(0, 16)
			: new Date().toISOString().slice(0, 16)
	);
	let closesAt = $state<string>(
		initialAssignment?.closes_at
			? new Date(initialAssignment.closes_at).toISOString().slice(0, 16)
			: ''
	);

	// Online consultation mode (allows students to view the worksheet online)
	let showCorrections = $state<boolean>(initialAssignment?.show_corrections ?? false);

	// Version de la fiche (ADR 0050, Q13) : celle de l'affectation, sinon la dernière prête
	// svelte-ignore state_referenced_locally
	const initialVersionId =
		initialAssignment?.worksheet_version_id ?? latestReadyVersionId(versions);
	let versionId = $state<string>(initialVersionId ?? '');
	let confirmVersionOpen = $state(false);

	// Déclinaison (ADR 0050, Q31) : celle de l'affectation, sinon la principale
	// svelte-ignore state_referenced_locally
	const initialTrackId =
		initialAssignment?.worksheet_track_id ?? tracks.find((track) => track.is_main)?.id ?? '';
	let trackId = $state<string>(initialTrackId);

	// Élèves des classes déjà servies par une autre affectation de la fiche (Q33), lus à la demande
	let classStudents = $state<Record<string, ClassStudent[]>>({});
	// eslint-disable-next-line svelte/prefer-svelte-reactivity -- mémoire des lectures lancées, rien ne s'affiche d'après elle (réactive, elle relancerait l'effet)
	const requestedClassIds = new Set<string>();

	// Groupes de la distribution (ADR 0054) : aucun par défaut ; en modification, ceux enregistrés
	let groups = $state<GroupDraft[]>([]);
	let initialGroups = $state<GroupPayload[]>([]);
	let groupsLoaded = $state(!initialAssignment);
	let groupsLoadFailed = $state(false);
	let confirmGroupsOpen = $state(false);
	let confirmGroupsMessage = $state('');

	// Loading state
	let isSubmitting = $state(false);

	// ============================================================================
	// DERIVED VALUES
	// ============================================================================

	// Class options for multi-select
	let classItems = $derived(
		classes.map((c) => ({
			value: c.id,
			label: c.name
		}))
	);

	// Menu de version : à partir de deux versions prêtes (A8)
	let versionItems = $derived(assignableVersionItems(versions));
	let versionChanged = $derived(isEditMode && versionId !== '' && versionId !== initialVersionId);

	// Menu de déclinaison : dès une déclinaison nommée (Q31)
	let trackItems = $derived(assignableTrackItems(tracks));
	let trackChanged = $derived(isEditMode && trackId !== '' && trackId !== initialTrackId);

	// Avertissement d'un élève nommé que sa classe sert déjà (Q33) : rien n'est refusé
	let servingClassIds = $derived([
		...new Set(
			otherAssignments
				.filter((a) => a.status === 'active')
				.flatMap((a) => (a.classes ?? []).map((c) => c.id))
		)
	]);
	let alreadyServedWarning = $derived(
		alreadyServedMessage(alreadyServedStudents(targetStudentIds, otherAssignments, classStudents))
	);

	// Groupes : une seule classe visée (ADR 0054, points 5 et 9)
	let groupClassId = $derived(targetClassIds.length === 1 ? targetClassIds[0] : null);
	let activeGroups = $derived(groupClassId ? groups : []);
	let groupsError = $derived(groupDraftsError(activeGroups));
	// Le réglage du reste de la classe : celui que prend un groupe recopié ou ajouté
	let restSetting = $derived({
		worksheet_track_id: trackId || (tracks.find((track) => track.is_main)?.id ?? ''),
		guidance_level: readGuidanceLevel(guidanceLevel)
	});

	// Validation : une classe au moins, ou un élève au moins, selon le mode ; des groupes valides
	let isValid = $derived(
		(targetClassIds.length > 0 || targetStudentIds.length > 0) && !groupsError
	);

	// ============================================================================
	// HANDLERS
	// ============================================================================

	// Lit les élèves des classes déjà servies dès qu'un élève est nommé (Q33)
	$effect(() => {
		if (targetStudentIds.length === 0) return;
		for (const classId of servingClassIds) {
			if (requestedClassIds.has(classId)) continue;
			requestedClassIds.add(classId);
			void loadClassStudents(classId);
		}
	});

	// Modification : les groupes enregistrés de la distribution, lus une fois
	onMount(() => {
		if (initialAssignment) void loadAssignmentGroups(initialAssignment.id);
	});

	async function loadAssignmentGroups(assignmentId: string): Promise<void> {
		groupsLoadFailed = false;
		try {
			const response = await fetch(`/api/worksheets/assignments/${assignmentId}/groups`);
			const body = (await response.json().catch(() => ({}))) as {
				groups?: GroupPayload[];
				message?: string;
			};
			if (!response.ok) throw new Error(body.message ?? 'Groupes illisibles');
			initialGroups = body.groups ?? [];
			groups = draftsFromPayload(initialGroups);
			groupsLoaded = true;
		} catch (err) {
			// Sans les groupes, l'éditeur reste caché : le reste s'enregistre sans y toucher
			// (les groupes ne s'écrivent que s'ils ont changé)
			groupsLoadFailed = true;
			console.error('Groupes de la distribution illisibles :', err);
			toaster.error('Impossible de lire les groupes de cette distribution');
		}
	}

	/** Une autre classe : les groupes recopiés de l'ancienne n'ont plus de sens */
	function changeEditClass(classId: string): void {
		if (classId !== editClassId) groups = [];
		editClassId = classId;
	}

	/** Création : une autre classe (ou plusieurs) vide les groupes recopiés */
	function changeSelectedClasses(classIds: string[]): void {
		const before = selectedClassIds.length === 1 ? selectedClassIds[0] : null;
		const after = classIds.length === 1 ? classIds[0] : null;
		if (before !== after) groups = [];
		selectedClassIds = classIds;
	}

	async function loadClassStudents(classId: string): Promise<void> {
		try {
			const response = await fetch(`/api/classes/${classId}/students`);
			if (!response.ok) {
				// Relue au prochain élève nommé
				requestedClassIds.delete(classId);
				return;
			}
			const body = (await response.json()) as { students?: ClassStudent[] };
			classStudents = { ...classStudents, [classId]: body.students ?? [] };
		} catch (err) {
			// Sans la liste, l'avertissement se tait (il ne refuse rien) ; relue au prochain élève nommé
			requestedClassIds.delete(classId);
			console.error('Élèves de la classe illisibles :', err);
		}
	}

	/** Un changement de version ou de déclinaison se confirme, une seule fois (A7, D2, Q31) */
	function handleSubmitClick(): void {
		if (versionChanged || trackChanged) {
			confirmVersionOpen = true;
			return;
		}
		void handleSubmit();
	}

	/**
	 * Enregistre. Modification : les groupes sont VÉRIFIÉS d'abord, avant toute écriture (des élèves
	 * qui ont commencé changent de fiche, Q4) ; une confirmation demandée ouvre la fenêtre et rien
	 * n'est écrit. Puis le reste du formulaire, puis les groupes s'ils ont changé.
	 */
	async function handleSubmit(groupsConfirmed = false): Promise<void> {
		if (!isValid || isSubmitting) return;

		isSubmitting = true;

		try {
			if (isEditMode && assignment) {
				const groupsDirty = groupsLoaded && groupsChanged(initialGroups, activeGroups);
				if (groupsDirty && !groupsConfirmed && !(await checkGroups(assignment.id))) return;
				await updateAssignment();
				if (groupsDirty) await putGroups(assignment.id, { confirm: true });
				toaster.success('Assignation mise a jour');
			} else {
				const count = await createAssignment();
				toaster.success(createdMessage(count));
			}
			onSuccess?.();
		} catch (err) {
			console.error('Error saving assignment:', err);
			toaster.error(err instanceof Error ? err.message : "Erreur lors de l'enregistrement");
		} finally {
			isSubmitting = false;
		}
	}

	/** Envoie les groupes ; rend la réponse (409 compris) */
	async function putGroups(
		assignmentId: string,
		options: { confirm: boolean; dryRun?: boolean }
	): Promise<{ status: number; message?: string; startedCount?: number }> {
		const response = await fetch(`/api/worksheets/assignments/${assignmentId}/groups`, {
			method: 'PUT',
			headers: { 'Content-Type': 'application/json' },
			body: JSON.stringify({
				groups: groupsPayload(activeGroups),
				confirm: options.confirm,
				dry_run: options.dryRun ?? false,
				// La déclinaison du reste de la classe après cet enregistrement
				...(restSetting.worksheet_track_id ? { rest_track_id: restSetting.worksheet_track_id } : {})
			})
		});
		const data = (await response.json().catch(() => ({}))) as {
			message?: string;
			startedCount?: number;
		};
		if (!response.ok && response.status !== 409) {
			throw new Error(data.message || "Erreur lors de l'enregistrement des groupes");
		}
		return { status: response.status, ...data };
	}

	/** Vérifie les groupes sans rien écrire ; `false` : confirmation demandée, la fenêtre s'ouvre */
	async function checkGroups(assignmentId: string): Promise<boolean> {
		const check = await putGroups(assignmentId, { confirm: false, dryRun: true });
		if (check.status === 409 && typeof check.startedCount === 'number') {
			confirmGroupsMessage = check.message ?? '';
			confirmGroupsOpen = true;
			return false;
		}
		return true;
	}

	/** « Distribution créée », ou « 3 distributions créées (4eA, 4eB, 4eC) » */
	function createdMessage(count: number): string {
		if (count <= 1) return 'Distribution créée';
		const names = targetClassIds
			.map((id) => classes.find((c) => c.id === id)?.name)
			.filter((name): name is string => !!name);
		return `${count} distributions créées (${names.join(', ')})`;
	}

	/** Crée la ou les distributions ; rend leur nombre (une par classe cochée) */
	async function createAssignment(): Promise<number> {
		const assignmentData: WorksheetAssignmentInsert = {
			worksheet_id: worksheetId,
			class_ids: targetClassIds,
			student_ids: targetStudentIds,
			title: title || null,
			instructions: instructions || null,
			individualized,
			guidance_level: readGuidanceLevel(guidanceLevel),
			available_from: availableFrom ? new Date(availableFrom).toISOString() : undefined,
			closes_at: closesAt ? new Date(closesAt).toISOString() : null,
			// Default to manual mode - corrections are configured after creation
			correction_release_mode: 'manual',
			correction_release_at: null,
			show_corrections: showCorrections,
			status: 'active',
			created_by: '', // Will be set by the API
			// Sans menu, le serveur prend la dernière version prête
			...(versionItems.length > 0 && versionId ? { worksheet_version_id: versionId } : {}),
			// Sans menu, le serveur prend la principale
			...(trackItems.length > 0 && trackId ? { worksheet_track_id: trackId } : {}),
			// Groupes : une seule classe (ADR 0054)
			...(activeGroups.length > 0 ? { groups: groupsPayload(activeGroups) } : {})
		};

		const response = await fetch(`/api/worksheets/${worksheetId}/assignments`, {
			method: 'POST',
			headers: { 'Content-Type': 'application/json' },
			body: JSON.stringify(assignmentData)
		});

		const data = await response.json();

		if (!response.ok) {
			throw new Error(data.message || "Erreur lors de la creation de l'assignation");
		}
		return Array.isArray(data.assignments) ? data.assignments.length : 1;
	}

	async function updateAssignment(): Promise<void> {
		if (!assignment) return;

		// Note: correction_release_mode and correction_release_at are managed
		// via CorrectionManager, not this form
		// Les deux listes, toujours : passer d'un mode à l'autre retire l'ancienne cible
		const updateData = {
			class_ids: targetClassIds,
			student_ids: targetStudentIds,
			title: title || null,
			instructions: instructions || null,
			guidance_level: readGuidanceLevel(guidanceLevel),
			available_from: availableFrom ? new Date(availableFrom).toISOString() : undefined,
			closes_at: closesAt ? new Date(closesAt).toISOString() : null,
			show_corrections: showCorrections,
			...(versionChanged ? { worksheet_version_id: versionId } : {}),
			...(trackChanged ? { worksheet_track_id: trackId } : {})
		};

		const response = await fetch(`/api/worksheets/assignments/${assignment.id}`, {
			method: 'PATCH',
			headers: { 'Content-Type': 'application/json' },
			body: JSON.stringify(updateData)
		});

		const data = await response.json();

		if (!response.ok) {
			throw new Error(data.message || "Erreur lors de la mise a jour de l'assignation");
		}
	}
</script>

<div class="space-y-6">
	<Card.Root>
		<Card.Header>
			<Card.Title class="flex items-center gap-2">
				<Users class="h-5 w-5" />
				{isEditMode ? "Modifier l'assignation" : 'Distribuer la fiche'}
			</Card.Title>
			<Card.Description>
				{isEditMode
					? `Modifier l'assignation de "${worksheetTitle}"`
					: `Assigner "${worksheetTitle}" a un ${lore.entities.class} ou a des eleves choisis`}
			</Card.Description>
		</Card.Header>
		<Card.Content class="space-y-6">
			<!-- Ce que vise la distribution (ADR 0054) -->
			<div class="space-y-2">
				<Label>Distribuer</Label>
				<div class="flex flex-wrap gap-2" role="group" aria-label="Distribuer">
					<Button
						type="button"
						variant={target === 'class' ? 'default' : 'outline'}
						size="sm"
						aria-pressed={target === 'class'}
						onclick={() => (target = 'class')}
						disabled={isSubmitting}
					>
						Ouvrir à un {lore.entities.class}
					</Button>
					<Button
						type="button"
						variant={target === 'students' ? 'default' : 'outline'}
						size="sm"
						aria-pressed={target === 'students'}
						onclick={() => (target = 'students')}
						disabled={isSubmitting}
					>
						Donner à des élèves choisis
					</Button>
				</div>
				<!-- Ouvrir ≠ mettre dans « Mon travail » (ADR 0053) -->
				<p class="text-xs text-muted-foreground">
					{target === 'class'
						? 'La fiche s’ouvre aux élèves sans arriver dans « Mon travail ». Pour en faire un travail à faire, utilisez « Ajouter au cahier de texte ».'
						: 'La fiche s’ouvre à ces élèves et arrive dans leur « Mon travail ».'}
				</p>
			</div>

			{#if target === 'class'}
				<div class="space-y-2">
					<Label>{isEditMode ? lore.entities.class : `${lore.entities.class}s`} *</Label>
					{#if classes.length === 0}
						<p class="text-sm text-muted-foreground">
							Aucun {lore.entities.class} disponible. Creez d'abord un {lore.entities.class}.
						</p>
					{:else if isEditMode}
						<MySelect
							type="single"
							value={editClassId}
							onValueChange={changeEditClass}
							items={classItems}
							placeholder="Choisissez un {lore.entities.class}"
							triggerAriaLabel={lore.entities.class}
						/>
					{:else}
						<MySelect
							type="multiple"
							value={selectedClassIds}
							onValueChange={changeSelectedClasses}
							items={classItems}
							placeholder="Selectionnez un ou plusieurs {lore.entities.class}s"
						/>
						<p class="text-xs text-muted-foreground">
							{selectedClassIds.length > 1
								? `Une distribution par ${lore.entities.class} : ${selectedClassIds.length} distributions, mêmes réglages au départ, modifiables ensuite une à une.`
								: `${selectedClassIds.length} ${lore.entities.class} sélectionné`}
						</p>
					{/if}
				</div>
			{:else}
				<div class="space-y-2">
					<MultiClassStudentSelector
						classIds={classes.map((c) => c.id)}
						bind:selectedStudentIds
						allTeacherClasses={classes}
						disabled={isSubmitting}
						openClasses={false}
						label="Élèves choisis *"
					/>
				</div>
			{/if}

			<!-- Élève nommé que sa classe sert déjà (Q33) -->
			{#if alreadyServedWarning}
				<Alert.Root>
					<Info class="h-4 w-4" />
					<Alert.Description>{alreadyServedWarning}</Alert.Description>
				</Alert.Root>
			{/if}

			<!-- Validation message -->
			{#if !isValid}
				<p class="text-sm text-destructive">
					{target === 'class'
						? `Selectionnez au moins un ${lore.entities.class}.`
						: 'Selectionnez au moins un eleve.'}
				</p>
			{/if}

			<!-- Version de la fiche (ADR 0050, Q13) -->
			{#if versionItems.length > 0}
				<div class="space-y-2">
					<Label>Version de la fiche</Label>
					<MySelect
						type="single"
						bind:value={versionId}
						items={versionItems}
						triggerAriaLabel="Version de la fiche"
					/>
					<p class="text-xs text-muted-foreground">Seules les versions prêtes se distribuent.</p>
				</div>
			{/if}

			<!-- Déclinaison de la fiche (ADR 0050, Q31) -->
			{#if trackItems.length > 0}
				<div class="space-y-2">
					<Label>Déclinaison</Label>
					<MySelect
						type="single"
						bind:value={trackId}
						items={trackItems}
						triggerAriaLabel="Déclinaison"
					/>
					<p class="text-xs text-muted-foreground">
						Les élèves ne voient jamais le nom de la déclinaison.
					</p>
				</div>
			{/if}

			<!-- Niveau de guidage (ADR 0023) -->
			<div class="space-y-2">
				<Label>Niveau de guidage</Label>
				<MySelect
					type="single"
					bind:value={guidanceLevel}
					items={GUIDANCE_LEVEL_ITEMS}
					triggerAriaLabel="Niveau de guidage"
				/>
				<p class="text-xs text-muted-foreground">
					{groupClassId
						? 'Réglage du reste de la classe si vous différenciez par groupes.'
						: 'Le titre de l’affectation est visible par ses élèves.'}
				</p>
			</div>

			<!-- Groupes (ADR 0054) : une seule classe -->
			{#if groupClassId && groupsLoaded}
				<AssignmentGroupsEditor
					classId={groupClassId}
					{tracks}
					rest={restSetting}
					bind:groups
					disabled={isSubmitting}
				/>
				{#if groupsError}
					<p class="text-sm text-destructive">{groupsError}</p>
				{/if}
			{:else if groupClassId && groupsLoadFailed && assignment}
				<p class="text-sm text-destructive">
					Groupes de cette distribution illisibles : le reste s’enregistre sans les changer.
					<Button
						type="button"
						variant="link"
						size="sm"
						onclick={() => assignment && void loadAssignmentGroups(assignment.id)}
					>
						Réessayer
					</Button>
				</p>
			{:else if target === 'class' && targetClassIds.length > 1}
				<p class="text-xs text-muted-foreground">
					Pour différencier par groupes, ouvrez ensuite la distribution d’une classe.
				</p>
			{/if}

			<!-- Optional title override -->
			<div class="space-y-2">
				<Label for="title">Titre personnalise (optionnel)</Label>
				<Input
					id="title"
					bind:value={title}
					placeholder="Laissez vide pour utiliser le titre original"
				/>
			</div>

			<!-- Instructions -->
			<div class="space-y-2">
				<Label for="instructions">Instructions supplementaires</Label>
				<Textarea
					id="instructions"
					bind:value={instructions}
					placeholder="Instructions speciales pour les eleves..."
					rows={3}
				/>
			</div>

			<!-- Individualization (only for create mode) -->
			{#if !isEditMode}
				<div class="flex items-start space-x-3">
					<MyCheckbox id="individualized" bind:checked={individualized} />
					<div class="space-y-1">
						<Label for="individualized" class="cursor-pointer font-normal">
							{lore.learning.exercise}s individualises
						</Label>
						<p class="text-xs text-muted-foreground">
							Chaque eleve recevra une version personnalisee avec des valeurs differentes
						</p>
					</div>
				</div>
			{/if}
		</Card.Content>
	</Card.Root>

	<Card.Root>
		<Card.Header>
			<Card.Title class="flex items-center gap-2">
				<Calendar class="h-5 w-5" />
				Disponibilite
			</Card.Title>
		</Card.Header>
		<Card.Content class="space-y-4">
			<div class="grid gap-4 md:grid-cols-2">
				<!-- Available from -->
				<div class="space-y-2">
					<Label for="available-from">Disponible a partir de</Label>
					<Input id="available-from" type="datetime-local" bind:value={availableFrom} />
				</div>

				<!-- Closes at -->
				<div class="space-y-2">
					<Label for="closes-at">Visible jusqu'au (optionnel)</Label>
					<Input id="closes-at" type="datetime-local" bind:value={closesAt} />
					<p class="text-xs text-muted-foreground">Laissez vide pour une visibilite indefinie</p>
				</div>
			</div>
		</Card.Content>
	</Card.Root>

	<Card.Root>
		<Card.Header>
			<Card.Title class="flex items-center gap-2">
				<Monitor class="h-5 w-5" />
				Consultation en ligne
			</Card.Title>
			<Card.Description>
				Permettre aux eleves de faire la feuille sur leur tableau de bord
			</Card.Description>
		</Card.Header>
		<Card.Content class="space-y-4">
			<div class="flex items-start space-x-3">
				<MyCheckbox id="show-corrections" bind:checked={showCorrections} />
				<div class="space-y-1">
					<Label for="show-corrections" class="cursor-pointer font-normal">
						Activer la consultation en ligne
					</Label>
					<p class="text-xs text-muted-foreground">
						Les eleves pourront faire les {lore.learning.exercise}s directement depuis leur tableau
						de bord.
					</p>
				</div>
			</div>
		</Card.Content>
	</Card.Root>

	<!-- Info about corrections -->
	<Alert.Root>
		<Info class="h-4 w-4" />
		<Alert.Title>Gestion des corrections</Alert.Title>
		<Alert.Description>
			{#if isEditMode}
				Les corrections se gerent depuis la vue de l'assignation (cliquez sur la carte de
				l'assignation).
			{:else}
				Apres creation, vous pourrez configurer quand et comment les corrections sont publiees.
			{/if}
		</Alert.Description>
	</Alert.Root>

	<!-- Form actions -->
	<div class="flex justify-end gap-4">
		{#if onCancel}
			<Button variant="outline" onclick={onCancel} disabled={isSubmitting}
				>{lore.actions.cancel}</Button
			>
		{/if}
		<Button onclick={handleSubmitClick} disabled={!isValid || isSubmitting}>
			{#if isSubmitting}
				<Loader2 class="mr-2 h-4 w-4 animate-spin" />
				{isEditMode ? 'Mise a jour...' : 'Creation...'}
			{:else}
				{isEditMode ? "Mettre a jour l'assignation" : "Creer l'assignation"}
			{/if}
		</Button>
	</div>
</div>

<ConfirmDialog
	bind:open={confirmGroupsOpen}
	title="Changer les groupes ?"
	description={confirmGroupsMessage}
	confirmLabel="Changer les groupes"
	variant="default"
	onConfirm={() => void handleSubmit(true)}
/>

<ConfirmDialog
	bind:open={confirmVersionOpen}
	title={switchAssignmentTitle(versionChanged, trackChanged)}
	description={switchVersionMessage(studentCount)}
	confirmLabel={versionChanged ? 'Changer de version' : 'Changer de déclinaison'}
	variant="default"
	onConfirm={() => void handleSubmit()}
/>
