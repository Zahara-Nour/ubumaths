<!--
	Teacher Classes Page
	====================

	Main page for managing teacher's classes and their schedules.
	Displays all classes in tabbed interface with statistics and weekly schedule grids.

	FEATURES:
	- Tabbed navigation (one tab per class)
	- Class information header (name, description, join code)
	- Stats card showing student count
	- Interactive weekly schedule grid (Sunday-Thursday, 7:00-18:00)
	- Modal for creating/editing/deleting schedule entries
	- Toast notifications for user feedback
	- Auto-refresh after CRUD operations

	NAVIGATION:
	- Accessible via sidebar "Classes" link
	- Or from Teacher Dashboard "Voir Mes Classes" button
	- Route: /dashboard/teacher/classes

	DATA FLOW:
	1. Server loads classes with student counts and schedules
	2. Page displays classes in tabs
	3. User clicks grid cell or "Edit Schedule" button
	4. Modal opens for create/edit
	5. Form submission sends data to server action
	6. Page refreshes to show updated data
	7. Toast notification confirms success/error

	SECURITY:
	- Only teachers can access this page
	- All CRUD operations require the teacher/admin role; RLS scopes the writes
	  (mono-teacher: classes have no per-teacher owner)
	- Server-side validation on all mutations
-->

<script lang="ts">
	import { studentFollowUpHref, studentJournalHref } from '#lib/navigation/return-links.ts';
	import { lore } from '#lib/config/lore.ts';
	import { welcomeEmailState } from '#lib/utils/welcome-email-state.ts';
	import { GOOGLE_CLASSROOM_ENABLED } from '#lib/config/google-classroom.ts';
	import type { PageData } from './$types';
	import type { Tables } from '#lib/types/database.ts';
	import { getOrderedSchoolDays } from '#lib/utils/week-config.ts';
	import type { ScheduleFormData } from '#lib/components/ScheduleEntryModal.svelte';

	type ClassSchedule = Tables<'class_schedules'>;
	import type { StudentWithEmailStatus } from './+page.server';
	import * as Tabs from '#lib/components/ui/tabs/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import UserAvatar from '#lib/components/UserAvatar.svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import ClassStatsCard from '#lib/components/ClassStatsCard.svelte';
	import ClassGroupsCard from '#lib/components/classes/ClassGroupsCard.svelte';
	import BusyCalendarsCard from '#lib/components/classes/BusyCalendarsCard.svelte';
	import CalendarLinkCard from '#lib/components/classes/CalendarLinkCard.svelte';
	import ClassHolidaysCard from '#lib/components/classes/ClassHolidaysCard.svelte';
	import ClassLessonsCard from '#lib/components/classes/ClassLessonsCard.svelte';
	import ClassScheduleGrid from '#lib/components/ClassScheduleGrid.svelte';
	import ScheduleEntryModal from '#lib/components/ScheduleEntryModal.svelte';
	import MySelect from '#lib/components/MySelect.svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import QrCodeButton from '#lib/components/qr/QrCodeButton.svelte';
	import ConfirmDialog from '#lib/components/ui/confirm-dialog/ConfirmDialog.svelte';
	import { classSignupPath } from '#lib/utils/class-signup-link.ts';
	import { initialClassTab } from '#lib/utils/initial-class-tab.ts';
	import { page } from '$app/state';
	import { enhance } from '#lib/utils/enhance.ts';
	import { submitAction, refreshPageData } from '#lib/utils/form-action.ts';
	import { teacherCache } from '#lib/stores/teacherDashboardCache.svelte.ts';
	import {
		Mail,
		CheckCircle2,
		ShieldCheck,
		BookOpen,
		Gauge,
		BookHeart,
		GraduationCap,
		Loader2,
		ScrollText,
		Copy,
		Link,
		RefreshCw
	} from '@lucide/svelte';

	// Copy a class join code to the clipboard (teacher shares it with students).
	async function copyJoinCode(code: string) {
		try {
			await navigator.clipboard.writeText(code);
			toaster.success('Code copié');
		} catch {
			toaster.error('Impossible de copier le code');
		}
	}

	// Lien d'inscription de la classe : le code est dedans, l'élève n'a rien à recopier.
	async function copySignupLink(code: string) {
		try {
			await navigator.clipboard.writeText(`${window.location.origin}${classSignupPath(code)}`);
			toaster.success('Lien d’inscription copié');
		} catch {
			toaster.error('Impossible de copier le lien');
		}
	}

	let { data }: { data: PageData } = $props();

	// « Nouveau code » (décision de David du 2026-12-08) : toujours après confirmation, car
	// les liens et QR codes déjà distribués ne marcheront plus.
	let classForNewCode = $state<{ id: string; name: string } | null>(null);
	let newCodeDialogOpen = $state(false);
	/** Lien d'agenda qui vient d'être créé, le même sur l'onglet de chaque classe. */
	let calendarAddress = $state('');

	function askNewJoinCode(classItem: { id: string; name: string }) {
		classForNewCode = { id: classItem.id, name: classItem.name };
		newCodeDialogOpen = true;
	}

	async function confirmNewJoinCode() {
		if (classForNewCode === null) return;
		const formData = new FormData();
		formData.append('classId', classForNewCode.id);
		const outcome = await submitAction('?/newJoinCode', formData);
		if (!outcome.ok) {
			toaster.error(outcome.message);
			return;
		}
		await refreshPageData();
		toaster.success('Nouveau code créé');
	}

	// ============================================================================
	// Cache Hydration
	// ============================================================================

	/**
	 * Hydrate cache with fresh data from server load function
	 * Populates Cache 3 (class info)
	 */
	$effect(() => {
		// Hydrate class info cache (Cache 3) for each class
		for (const classItem of data.classes) {
			const classInfo = {
				id: classItem.id,
				name: classItem.name,
				description: classItem.description,
				join_code: classItem.join_code,
				is_active: classItem.is_active,
				created_at: classItem.created_at,
				updated_at: classItem.updated_at,
				// ClassInfo requires google_classroom_course_id (nullable string)
				google_classroom_course_id:
					((classItem as unknown as Record<string, unknown>).google_classroom_course_id as
						string | null) ?? null,
				student_count: classItem.student_count,
				schedules: classItem.schedules as never
			};
			teacherCache.hydrateClassInfo(classItem.id, classInfo);
		}
	});

	// ============================================================================
	// Google Classroom Association State
	// ============================================================================

	// Track which classes are currently updating their course association
	let isUpdatingAssociation = $state<Record<string, boolean>>({});

	/**
	 * Get available courses for dropdown
	 * Excludes already associated courses (except current class's course)
	 */
	function getAvailableCourseItems(currentClassId: string) {
		const currentClass = data.classes.find((c) => c.id === currentClassId);
		const currentCourseId = currentClass?.google_classroom_course_id;

		return [
			{ value: '', label: 'Aucun cours associé' },
			...data.googleCourses
				.filter((course) => {
					// Include if not associated to any class, or if associated to current class
					const isAssociated = data.associatedCourseIds.includes(course.id);
					return !isAssociated || course.id === currentCourseId;
				})
				.map((course) => ({
					value: course.id,
					label: course.section ? `${course.name} - ${course.section}` : course.name
				}))
		];
	}

	/**
	 * Handle course association change
	 * Updates the class's google_classroom_course_id
	 */
	async function handleAssociateCourse(classId: string, courseId: string) {
		isUpdatingAssociation[classId] = true;

		const formData = new FormData();
		formData.append('classId', classId);
		formData.append('courseId', courseId);

		try {
			const outcome = await submitAction('?/associateCourse', formData);

			if (!outcome.ok) {
				toaster.error(outcome.message);
				return;
			}

			await refreshPageData();
			toaster.success(courseId ? 'Cours associé' : 'Association supprimée');
		} finally {
			isUpdatingAssociation[classId] = false;
		}
	}

	// ============================================================================
	// Modal State Management
	// ============================================================================

	// Controls whether the schedule entry modal is visible
	let modalOpen = $state(false);

	// Determines modal behavior: create (new entry), edit (modify), or view (read-only)
	let modalMode = $state<'create' | 'edit' | 'view'>('create');

	// Stores the schedule entry being edited (undefined for create mode)
	let selectedEntry = $state<ClassSchedule | undefined>(undefined);

	// Tracks which class the schedule entry belongs to
	let currentClassId = $state<string>('');

	// Heures et semaine de l'école DE LA CLASSE, pas de celle du prof.
	function timetableOf(classId: string) {
		return data.classes.find((c) => c.id === classId)?.timetable ?? null;
	}
	const currentTimetable = $derived(timetableOf(currentClassId));

	// Default values for new entries (set when user clicks a grid cell)
	let defaultDay = $state<number>(0); // jour de la semaine (0 = dimanche)
	// eslint-disable-next-line @typescript-eslint/no-unused-vars
	let defaultTime = $state<string | undefined>(undefined); // HH:MM:SS format - kept for future modal pre-fill

	// ============================================================================
	// Optimistic UI State
	// ============================================================================

	// Track optimistically added entries (before server confirms)
	// Key format: "classId-day-time"
	let optimisticEntries = $state<Record<string, ClassSchedule>>({});

	// Track pending requests to prevent double-clicks
	let pendingRequests = $state<Set<string>>(new Set());

	/**
	 * Generate unique key for optimistic entry tracking
	 */
	function getEntryKey(classId: string, day: number, time: string): string {
		return `${classId}-${day}-${time}`;
	}

	/**
	 * Get merged schedules (server data + optimistic entries)
	 * Used to display both confirmed and pending entries
	 */
	function getMergedSchedules(classId: string, serverSchedules: ClassSchedule[]): ClassSchedule[] {
		const optimisticList: ClassSchedule[] = Object.entries(optimisticEntries)
			.filter(([key]) => key.startsWith(classId))
			.map(([, entry]) => entry);

		return [...serverSchedules, ...optimisticList];
	}

	// ============================================================================
	// Event Handlers
	// ============================================================================

	/**
	 * Handle "Edit Schedule" button click
	 * Opens modal in create mode with default values (Sunday, 8:00)
	 */
	function handleEditSchedule(classId: string) {
		currentClassId = classId;
		modalMode = 'create';
		selectedEntry = undefined;
		// Premier jour de classe de l'école, pas dimanche : présélectionner un jour
		// hors semaine scolaire laisserait le sélecteur vide.
		defaultDay = getOrderedSchoolDays(timetableOf(classId)?.week_config)[0];
		defaultTime = undefined;
		modalOpen = true;
	}

	/**
	 * Handle schedule grid cell click
	 * - Empty cell: Automatically create "Maths" entry
	 * - Existing entry: Open modal to edit
	 *
	 * @param classId - ID of the class this entry belongs to
	 * @param day - Day of week (0-4)
	 * @param time - Time slot clicked (HH:MM:SS)
	 * @param entry - Existing schedule entry, or undefined for empty cell
	 */
	async function handleCellClick(
		classId: string,
		day: number,
		time: string,
		entry?: ClassSchedule
	) {
		currentClassId = classId;
		defaultDay = day;
		defaultTime = time;

		if (entry) {
			// Edit existing entry - open modal
			modalMode = 'edit';
			selectedEntry = entry;
			modalOpen = true;
		} else {
			// Empty cell - automatically create "Maths" entry
			await createMathsEntry(classId, day, time);
		}
	}

	/**
	 * Automatically create a "Maths" schedule entry with optimistic UI
	 * Called when user clicks an empty cell
	 */
	async function createMathsEntry(classId: string, day: number, time: string) {
		// Find the period that starts at this time
		const period = timetableOf(classId)?.periods?.find((p) => p.start_time === time);

		if (!period) {
			toaster.error('Période introuvable');
			return;
		}

		// Check if already pending (prevent double-click)
		const entryKey = getEntryKey(classId, day, time);
		if (pendingRequests.has(entryKey)) {
			return; // Request already in progress
		}

		// Add to pending requests
		pendingRequests.add(entryKey);

		// Create optimistic entry (shown immediately in UI)
		const optimisticEntry: ClassSchedule = {
			id: `temp-${entryKey}`, // Temporary ID
			class_id: classId,
			day_of_week: day,
			start_time: period.start_time,
			end_time: period.end_time,
			// SchoolPeriod uses `number` field (not `period_number`)
			period_number: period.number,
			subject: 'Maths',
			room: null,
			notes: null,
			created_at: new Date().toISOString(),
			updated_at: new Date().toISOString()
		};

		// Add to optimistic state (shows immediately)
		optimisticEntries[entryKey] = optimisticEntry;

		// Prepare form data
		const formData = new FormData();
		formData.append('class_id', classId);
		formData.append('day_of_week', day.toString());
		formData.append('period_number', period.number.toString());
		formData.append('start_time', period.start_time);
		formData.append('end_time', period.end_time);
		formData.append('subject', 'Maths');
		formData.append('room', '');
		formData.append('notes', '');

		const outcome = await submitAction('?/createScheduleEntry', formData);

		// L'entrée optimiste disparaît dans les deux cas : elle ne doit survivre ni
		// au refus (sinon la grille montre un créneau qui n'existe pas) ni au
		// succès (le rechargement rend la vraie ligne).
		delete optimisticEntries[entryKey];
		pendingRequests.delete(entryKey);

		if (!outcome.ok) {
			toaster.error(outcome.message);
			return;
		}

		// Small delay to show the transition smoothly
		setTimeout(async () => {
			await refreshPageData();
			toaster.success('Créneau "Maths" ajouté');
		}, 100);
	}

	/**
	 * Handle modal close
	 * Resets modal state and clears selected entry
	 */
	function handleModalClose() {
		modalOpen = false;
		selectedEntry = undefined;
	}

	// ============================================================================
	// Student List Helpers
	// ============================================================================

	/**
	 * Get display name for a student
	 */
	function getStudentDisplayName(student: StudentWithEmailStatus): string {
		if (student.firstname && student.lastname) {
			return `${student.firstname} ${student.lastname}`;
		}
		return student.firstname || student.email || lore.entities.student;
	}

	/**
	 * Format date for display
	 */
	function formatDate(dateString: string): string {
		return new Date(dateString).toLocaleDateString('fr-FR', {
			day: 'numeric',
			month: 'long',
			year: 'numeric'
		});
	}

	/**
	 * Handle form save (create or update)
	 * Submits schedule entry data to appropriate server action
	 *
	 * @param formData - Form data from modal (day, period, times, subject, room, notes)
	 *
	 * PROCESS:
	 * 1. Determine action endpoint (create or update)
	 * 2. Build FormData with all fields
	 * 3. Send POST request with SvelteKit action header
	 * 4. Refresh page data on success
	 * 5. Show success/error toast notification
	 */
	async function handleSave(formData: ScheduleFormData) {
		const action = modalMode === 'create' ? '?/createScheduleEntry' : '?/updateScheduleEntry';

		// Prepare form data for submission
		const data = new FormData();
		if (formData.id) {
			data.append('id', formData.id); // Required for update action
		}
		data.append('class_id', currentClassId);
		data.append('day_of_week', formData.day_of_week.toString());
		data.append('period_number', formData.period_number.toString());
		data.append('start_time', formData.start_time);
		data.append('end_time', formData.end_time);
		data.append('subject', formData.subject);
		data.append('room', formData.room);
		data.append('notes', formData.notes);

		const outcome = await submitAction(action, data);

		if (!outcome.ok) {
			// La modale reste ouverte : le créneau saisi n'est pas perdu.
			toaster.error(outcome.message);
			return;
		}

		// Refresh all page data to show new/updated entry
		await refreshPageData();
		toaster.success(
			modalMode === 'create' ? 'Créneau créé avec succès' : 'Créneau modifié avec succès'
		);
		modalOpen = false;
	}

	/**
	 * Handle delete button click
	 * Deletes the currently selected schedule entry with confirmation
	 *
	 * PROCESS:
	 * 1. Show browser confirmation dialog
	 * 2. If confirmed, send DELETE request to server
	 * 3. Refresh page data on success
	 * 4. Show success/error toast notification
	 */
	async function handleDelete() {
		if (!selectedEntry) return;

		// Confirm deletion with user
		if (!confirm('Êtes-vous sûr de vouloir supprimer ce créneau ?')) {
			return;
		}

		const formData = new FormData();
		formData.append('id', selectedEntry.id);

		const outcome = await submitAction('?/deleteScheduleEntry', formData);

		if (!outcome.ok) {
			toaster.error(outcome.message);
			return;
		}

		// Refresh all page data to remove deleted entry
		await refreshPageData();
		toaster.success('Créneau supprimé avec succès');
		modalOpen = false;
	}
</script>

<svelte:head>
	<title>Mes {lore.entities.class}s - Chiphre</title>
</svelte:head>

<div class="space-y-6">
	<!-- Page Header -->
	<div class="flex flex-wrap items-start justify-between gap-4">
		<div>
			<h1 class="text-3xl font-bold text-foreground">Mes {lore.entities.class}s</h1>
			<p class="mt-2 text-muted-foreground">
				Gérez vos {lore.entities.class}s et leurs emplois du temps
			</p>
		</div>
		<Button variant="outline" href="/dashboard/teacher/consent">
			<ShieldCheck class="mr-2 h-4 w-4" />
			Consentements parentaux
		</Button>
	</div>

	<!-- Classes Tabs -->
	{#if data.classes && data.classes.length > 0}
		<Tabs.Root
			value={initialClassTab(
				data.classes.map((c) => c.id),
				page.url.searchParams.get('classe')
			)}
			class="space-y-6"
		>
			<!-- Tab List -->
			<Tabs.List class="flex h-auto w-full flex-wrap justify-start gap-1">
				{#each data.classes as classItem (classItem.id)}
					<Tabs.Trigger value={classItem.id} class="flex-shrink-0">
						{classItem.name}
					</Tabs.Trigger>
				{/each}
			</Tabs.List>

			<!-- Tab Content -->
			{#each data.classes as classItem (classItem.id)}
				<Tabs.Content value={classItem.id} class="space-y-6">
					<!-- Class Info Header -->
					<div class="rounded-lg border border-border bg-muted/30 p-4">
						<div class="flex items-start justify-between gap-4">
							<div>
								<h2 class="text-xl font-semibold text-foreground">{classItem.name}</h2>
								{#if classItem.description}
									<p class="mt-1 text-sm text-muted-foreground">{classItem.description}</p>
								{/if}
								{#if classItem.is_private_lessons}
									<!-- D8 : aucune inscription par code en cours particulier. -->
									<p class="mt-2 text-sm text-muted-foreground">
										Cours particuliers : l’inscription passe par l’invitation envoyée au parent.
									</p>
								{:else}
									<div class="mt-2 space-y-2">
										<div class="flex flex-wrap items-center gap-2">
											<span class="text-sm text-muted-foreground"
												>Code de {lore.entities.class} :</span
											>
											<span class="rounded bg-background px-2 py-0.5 font-mono font-semibold"
												>{classItem.join_code}</span
											>
											<Button
												variant="ghost"
												size="sm"
												onclick={() => copyJoinCode(classItem.join_code)}
											>
												<Copy class="mr-1 h-3.5 w-3.5" /> Copier
											</Button>
											<Button
												variant="ghost"
												size="sm"
												onclick={() => copySignupLink(classItem.join_code)}
											>
												<Link class="mr-1 h-3.5 w-3.5" /> Copier le lien
											</Button>
											<QrCodeButton
												url={classSignupPath(classItem.join_code)}
												label={`l’inscription en ${classItem.name}`}
											/>
											<Button variant="ghost" size="sm" onclick={() => askNewJoinCode(classItem)}>
												<RefreshCw class="mr-1 h-3.5 w-3.5" /> Nouveau code
											</Button>
										</div>

										<div class="flex flex-wrap items-center gap-2">
											<form
												method="POST"
												action="?/toggleRegistration"
												use:enhance={() => {
													const wasOpen = classItem.registration_open;
													return async ({ result, update }) => {
														await update();
														if (result.type === 'success') {
															toaster.success(
																wasOpen ? 'Inscriptions fermées' : 'Inscriptions ouvertes'
															);
														}
													};
												}}
											>
												<input type="hidden" name="classId" value={classItem.id} />
												<input
													type="hidden"
													name="open"
													value={classItem.registration_open ? 'false' : 'true'}
												/>
												<Button
													variant={classItem.registration_open ? 'default' : 'outline'}
													size="sm"
													type="submit"
												>
													{classItem.registration_open
														? 'Fermer les inscriptions'
														: 'Ouvrir les inscriptions'}
												</Button>
											</form>
											{#if classItem.registration_open}
												<span class="text-xs text-green-600">
													Inscription ouverte — tes {lore.entities.student}s peuvent créer leur
													compte avec ce code.
												</span>
											{:else}
												<span class="text-xs text-muted-foreground">Inscription fermée.</span>
											{/if}
										</div>
									</div>
								{/if}
							</div>
							<div class="flex flex-wrap gap-2">
								<Button
									variant="outline"
									href="/dashboard/teacher/cahier-texte?class={classItem.id}"
								>
									<BookOpen class="mr-2 h-4 w-4" />
									Cahier de texte
								</Button>
								<Button
									variant="outline"
									href="/dashboard/teacher/classes/{classItem.id}/analytics"
								>
									<Gauge class="mr-2 h-4 w-4" />
									Acquisition
								</Button>
								<Button variant="outline" href="/dashboard/teacher/classes/{classItem.id}/carnet">
									<BookHeart class="mr-2 h-4 w-4" />
									Carnet de liaison
								</Button>
							</div>
						</div>
					</div>

					{#if GOOGLE_CLASSROOM_ENABLED}
						<!-- Google Classroom Association -->
						<div class="rounded-lg border border-border bg-muted/30 p-4">
							<div class="flex items-center justify-between gap-4">
								<div class="flex-1 space-y-2">
									<Label class="flex items-center gap-2 text-base">
										<GraduationCap class="h-4 w-4" />
										Cours Google Classroom
									</Label>
									{#if data.googleCourses.length === 0}
										<p class="text-sm text-muted-foreground">
											Aucun cours Google Classroom synchronisé.
											<a
												href="/dashboard/teacher/settings/google"
												class="text-primary hover:underline"
											>
												Connecter votre compte Google
											</a>
										</p>
									{:else}
										<div class="flex items-center gap-2">
											<MySelect
												type="single"
												value={classItem.google_classroom_course_id || ''}
												items={getAvailableCourseItems(classItem.id)}
												onValueChange={(v) => handleAssociateCourse(classItem.id, v)}
												placeholder="Aucun cours associé"
												triggerClass="w-64"
											/>
											{#if isUpdatingAssociation[classItem.id]}
												<Loader2 class="h-4 w-4 animate-spin text-muted-foreground" />
											{/if}
										</div>
									{/if}
								</div>
							</div>
						</div>
					{/if}

					<!-- Stats Card -->
					<ClassStatsCard
						studentCount={classItem.student_count}
						onEditSchedule={classItem.is_private_lessons
							? undefined
							: () => handleEditSchedule(classItem.id)}
					/>

					{#if classItem.is_private_lessons}
						<!-- Cours particuliers : des cours datés, à heure libre -->
						<ClassLessonsCard
							classId={classItem.id}
							timeZone={classItem.time_zone}
							lessons={data.classLessonsMap ? (data.classLessonsMap[classItem.id] ?? []) : null}
							holidays={data.classHolidaysMap?.[classItem.id]?.holidays ?? []}
						/>
						<ClassHolidaysCard
							classId={classItem.id}
							settings={data.classHolidaysMap?.[classItem.id] ?? null}
						/>
						<CalendarLinkCard link={data.calendarLink} bind:address={calendarAddress} />
						<BusyCalendarsCard calendars={data.busyCalendars} />
					{:else}
						<!-- Schedule Grid -->
						<div>
							<h3 class="mb-4 text-lg font-semibold text-foreground">Emploi du Temps</h3>
							{#if !classItem.timetable?.periods?.length}
								<div
									class="mb-4 rounded-lg border border-yellow-200 bg-yellow-50 p-4 text-yellow-800"
								>
									<p class="text-sm">
										<strong>Attention :</strong> les heures de cours de cette école ne sont pas réglées.
										Contactez l'administrateur avant de créer des créneaux.
									</p>
								</div>
							{/if}
							<ClassScheduleGrid
								schedules={getMergedSchedules(classItem.id, classItem.schedules)}
								periods={classItem.timetable?.periods ?? []}
								weekConfig={classItem.timetable?.week_config}
								onCellClick={(day, time, entry) => handleCellClick(classItem.id, day, time, entry)}
							/>
						</div>
					{/if}

					<!-- Student List -->
					{@const students = data.classStudentsMap[classItem.id] || []}
					<Card.Root>
						<Card.Header>
							<Card.Title class="flex items-center gap-2">
								{lore.entities.student}s
								<Badge variant="secondary">{students.length}</Badge>
							</Card.Title>
							<Card.Description>
								Liste des {lore.entities.student}s de ce {lore.entities.class} avec leur statut d'email
								de bienvenue
							</Card.Description>
						</Card.Header>
						<Card.Content>
							{#if students.length === 0}
								<p class="py-4 text-center text-muted-foreground">
									Aucun {lore.entities.student} dans ce {lore.entities.class}
								</p>
							{:else}
								<div class="divide-y divide-border">
									{#each students as student (student.id)}
										{@const emailState = welcomeEmailState(student)}
										<div class="flex items-center justify-between py-3">
											<div class="flex items-center gap-3">
												<UserAvatar
													avatar_url={student.avatar_url}
													role="student"
													firstname={student.firstname}
													lastname={student.lastname}
													class="size-8"
												/>
												<div>
													<p class="font-medium text-foreground">
														<a
															class="underline-offset-4 hover:underline"
															href={studentFollowUpHref(student.id)}
															title="Voir le suivi du {lore.entities.student}"
														>
															{getStudentDisplayName(student)}
														</a>
													</p>
													{#if emailState.kind === 'parent-link'}
														<p class="text-sm text-muted-foreground">
															Identifiant : {emailState.loginId}
														</p>
													{:else if student.email}
														<p class="text-sm text-muted-foreground">{student.email}</p>
													{:else}
														<p class="text-sm text-muted-foreground italic">Pas d'email</p>
													{/if}
												</div>
											</div>
											<div class="flex items-center gap-2">
												<Button
													variant="ghost"
													size="sm"
													href={studentJournalHref(student.id)}
													title="Voir l'historique des récompenses"
												>
													<ScrollText class="h-4 w-4" />
												</Button>
												{#if emailState.kind === 'parent-link'}
													<Button
														variant="outline"
														size="sm"
														href="/dashboard/teacher/consent"
														title="Compte créé par le parent : le contact passe par lui"
													>
														<ShieldCheck class="mr-2 h-4 w-4" />
														Lien au parent
													</Button>
												{:else if emailState.kind === 'sent'}
													<Badge variant="outline" class="gap-1 text-green-600">
														<CheckCircle2 class="h-3 w-3" />
														Envoyé le {formatDate(emailState.sentAt)}
													</Badge>
												{:else if emailState.kind === 'send'}
													<Button
														variant="outline"
														size="sm"
														href="/dashboard/teacher/welcome-email?student_id={student.id}"
													>
														<Mail class="mr-2 h-4 w-4" />
														Envoyer email
													</Button>
												{:else}
													<Badge
														variant="secondary"
														title="Le {lore.entities
															.student} doit avoir une adresse email pour recevoir le message de bienvenue"
													>
														Email requis
													</Badge>
												{/if}
											</div>
										</div>
									{/each}
								</div>
							{/if}
						</Card.Content>
					</Card.Root>

					<!-- Groupes de la classe (ADR 0054) -->
					{#if data.classGroupsMap}
						<ClassGroupsCard
							classId={classItem.id}
							className={classItem.name}
							students={students.map((s) => ({ id: s.id, name: getStudentDisplayName(s) }))}
							groups={data.classGroupsMap[classItem.id] ?? []}
						/>
					{/if}
				</Tabs.Content>
			{/each}
		</Tabs.Root>
	{:else}
		<!-- Empty State -->
		<div class="rounded-lg border border-border bg-card p-12 text-center shadow-sm">
			<h3 class="mb-2 text-lg font-semibold text-foreground">Aucun {lore.entities.class}</h3>
			<p class="text-muted-foreground">
				Vous n'avez pas encore de classes. Contactez un administrateur pour créer une classe.
			</p>
		</div>
	{/if}

	<!-- Élèves non assignés (hors classe) — single-teacher Option B -->
	{#if data.unassignedStudents.length > 0}
		<Card.Root class="mt-6">
			<Card.Header>
				<Card.Title class="flex items-center gap-2">
					Non assignés
					<Badge variant="secondary">{data.unassignedStudents.length}</Badge>
				</Card.Title>
				<Card.Description>
					{lore.entities.student}s que vous suivez sans qu'ils soient inscrits dans une classe.
				</Card.Description>
			</Card.Header>
			<Card.Content>
				<div class="divide-y divide-border">
					{#each data.unassignedStudents as student (student.id)}
						<div class="flex items-center justify-between py-3">
							<div class="flex items-center gap-3">
								<UserAvatar
									avatar_url={student.avatar_url}
									role="student"
									firstname={student.firstname}
									lastname={student.lastname}
									class="size-8"
								/>
								<p class="font-medium text-foreground">
									<a
										class="underline-offset-4 hover:underline"
										href={studentFollowUpHref(student.id)}
										title="Voir le suivi du {lore.entities.student}"
									>
										{student.firstname}{student.lastname ? ` ${student.lastname}` : ''}
									</a>
								</p>
							</div>
							<Button
								variant="ghost"
								size="sm"
								href={studentJournalHref(student.id)}
								title="Voir la fiche du {lore.entities.student}"
							>
								<ScrollText class="h-4 w-4" />
							</Button>
						</div>
					{/each}
				</div>
			</Card.Content>
		</Card.Root>
	{/if}
</div>

<!-- Schedule Entry Modal -->
<ConfirmDialog
	bind:open={newCodeDialogOpen}
	title={`Créer un nouveau code pour ${classForNewCode?.name ?? ''} ?`}
	description="Les liens et QR codes déjà distribués ne marcheront plus. Les élèves déjà inscrits ne sont pas touchés."
	confirmLabel="Créer un nouveau code"
	variant="destructive"
	onConfirm={confirmNewJoinCode}
/>

<ScheduleEntryModal
	bind:open={modalOpen}
	mode={modalMode}
	entry={selectedEntry}
	{defaultDay}
	periods={currentTimetable?.periods ?? []}
	weekConfig={currentTimetable?.week_config}
	onClose={handleModalClose}
	onSave={handleSave}
	onDelete={modalMode === 'edit' ? handleDelete : undefined}
/>
