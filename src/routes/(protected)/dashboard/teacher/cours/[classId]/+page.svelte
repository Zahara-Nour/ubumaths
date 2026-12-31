<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	/**
	 * Teacher Class Chapters Page
	 * ============================
	 *
	 * Manage chapters for a specific class:
	 * - Create new chapters
	 * - Create from template
	 * - Edit/delete existing chapters
	 * - Reorder chapters via drag and drop (appui long au doigt)
	 * - Toggle visibility
	 */

	import { deserialize } from '$app/forms';

	import { enhance } from '#lib/utils/enhance.ts';
	import { dndzone, TRIGGERS, type DndEvent } from 'svelte-dnd-action';
	import { flip } from 'svelte/animate';
	import { invalidateAll, refreshAll } from '$app/navigation';
	import { navigating, page } from '$app/state';
	import { Button } from '#lib/components/ui/button/index.ts';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import * as Card from '#lib/components/ui/card/index.ts';
	import * as Dialog from '#lib/components/ui/dialog/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import { Textarea } from '#lib/components/ui/textarea/index.ts';
	import MySelect from '#lib/components/MySelect.svelte';
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { ClassNotesCard, CourseShareLinkCard } from '#lib/components/cours/teacher/index.ts';
	import { CHAPTER_ICONS } from '#lib/types/chapters.ts';
	import {
		Plus,
		Eye,
		EyeOff,
		Trash2,
		Pencil,
		GripVertical,
		FolderOpen,
		Book,
		FileText,
		ClipboardList,
		Dumbbell,
		FileStack,
		Layers,
		Puzzle,
		Copy
	} from '@lucide/svelte';
	import type { PageData, ActionData } from './$types';
	import type { TemplateSummary } from '#lib/types/chapter-templates.ts';
	import {
		ALL_GRADES,
		defaultTemplateGrade,
		filterTemplatesByGrade,
		templateGradeItems,
		templateSelectItems
	} from '#lib/utils/template-select-items.ts';
	import { formatGradeShort } from '#lib/utils/grades.ts';

	interface Props {
		data: PageData;
		form: ActionData;
	}

	type ChapterItem = PageData['chapters'][number];

	/** Durée de l'animation des cartes qui se décalent pendant le glisser. */
	const FLIP_MS = 200;
	/**
	 * Appui long avant de saisir une carte au doigt : sans lui, faire défiler la
	 * liste sur iPhone attrapait le chapitre sous le doigt.
	 */
	const TOUCH_DELAY_MS = 300;

	let { data, form }: Props = $props();

	/**
	 * La liste affichée : celle du serveur, réécrite pendant le glisser, puis
	 * remplacée à chaque nouveau chargement (`$derived` réassignable).
	 */
	let chaptersLocal = $derived<ChapterItem[]>(data.chapters);
	/** L'ordre d'avant le glisser, rétabli si l'enregistrement échoue. */
	let orderBeforeDrag: ChapterItem[] | null = null;
	let isReordering = $state(false);

	// Dialog states
	let showCreateDialog = $state(false);
	let showTemplateDialog = $state(false);
	let showEditDialog = $state(false);
	let showDeleteDialog = $state(false);
	let selectedChapter = $state<(typeof data.chapters)[0] | null>(null);

	// Form states
	let createTitle = $state('');
	let createDescription = $state('');
	let createIcon = $state('');
	let createIsVisible = $state(false);

	// Template form states
	/** Niveau des modèles proposés : celui de la classe, que le prof peut changer. */
	let defaultGrade = $derived(defaultTemplateGrade(data.templates, data.classData.grade));
	// En deux temps : un rechargement des données qui laisse `defaultGrade` égal
	// ne défait pas le choix du prof.
	let templateGrade = $derived<string>(defaultGrade);
	let selectedTemplateId = $state('');
	let templateTitle = $state('');
	let templateIsVisible = $state(false);

	// Derived template data
	let visibleTemplates = $derived(filterTemplatesByGrade(data.templates, templateGrade));
	/** Cherché dans la liste affichée : jamais un modèle choisi puis sorti de la liste. */
	let selectedTemplate = $derived(
		visibleTemplates.find((t: TemplateSummary) => t.id === selectedTemplateId)
	);

	let editTitle = $state('');
	let editDescription = $state('');
	let editIcon = $state('');
	let editIsVisible = $state(false);

	/** URL complète du lien du cours (ADR 0025), celle qu'on colle dans un carnet ou un mail. */
	let courseShareUrl = $derived(
		data.courseShareToken ? `${page.url.origin}/cours/${data.courseShareToken.token}` : null
	);

	// Loading state
	let isSubmitting = $state(false);
	let isNavigating = $derived(!!navigating.to);

	// Color options for MySelect
	// Icon options for MySelect
	let iconItems = $derived([
		{ value: '', label: 'Aucune icône' },
		...CHAPTER_ICONS.map((i) => ({ value: i, label: i }))
	]);

	// Template items for MySelect
	let gradeItems = $derived(templateGradeItems(data.templates));
	let templateItems = $derived(templateSelectItems(visibleTemplates, templateGrade === ALL_GRADES));

	// Handle form results
	$effect(() => {
		if (form?.success) {
			if (form.action === 'create') {
				toaster.success('Chapitre créé avec succès');
				showCreateDialog = false;
				resetCreateForm();
			} else if (form.action === 'update') {
				toaster.success('Chapitre mis à jour');
				showEditDialog = false;
			} else if (form.action === 'delete') {
				toaster.success('Chapitre supprimé');
				showDeleteDialog = false;
				selectedChapter = null;
			} else if (form.action === 'toggleVisibility') {
				toaster.success('Visibilité mise à jour');
			} else if (form.action === 'shareCourseLink') {
				toaster.success('Lien du cours prêt');
			} else if (form.action === 'linkNotesFolder') {
				toaster.success('Dossier associé');
			} else if (form.action === 'unlinkNotesFolder') {
				toaster.success('Dossier dissocié');
			} else if (form.action === 'setNoteHidden') {
				toaster.success('Note mise à jour');
			} else if (form.action === 'revokeCourseLink') {
				toaster.success('Lien du cours révoqué');
			} else if (form.action === 'instantiateFromTemplate') {
				toaster.success('Chapitre créé depuis le modèle');
				showTemplateDialog = false;
				resetTemplateForm();
			}
			refreshAll();
		} else if (form?.error) {
			toaster.error(form.error);
		}
		isSubmitting = false;
	});

	// Reset create form
	function resetCreateForm() {
		createTitle = '';
		createDescription = '';
		createIcon = '';
		createIsVisible = false;
	}

	// Reset template form
	function resetTemplateForm() {
		selectedTemplateId = '';
		templateTitle = '';
		templateIsVisible = false;
	}

	// Open edit dialog with chapter data
	function openEditDialog(chapter: (typeof data.chapters)[0]) {
		selectedChapter = chapter;
		editTitle = chapter.title;
		editDescription = chapter.description || '';
		editIcon = chapter.icon || '';
		editIsVisible = chapter.isVisible;
		showEditDialog = true;
	}

	// ===== Glisser-déposer des chapitres =====

	function chaptersConsider(event: CustomEvent<DndEvent<ChapterItem>>) {
		if (event.detail.info.trigger === TRIGGERS.DRAG_STARTED) {
			orderBeforeDrag = chaptersLocal;
		}
		chaptersLocal = event.detail.items;
	}

	async function chaptersFinalize(event: CustomEvent<DndEvent<ChapterItem>>) {
		const before = orderBeforeDrag ?? chaptersLocal;
		orderBeforeDrag = null;
		chaptersLocal = event.detail.items;

		const ids = chaptersLocal.map((c) => c.id);
		if (ids.join() === before.map((c) => c.id).join()) return;

		isReordering = true;
		const error = await saveOrder(ids);
		isReordering = false;

		if (error) {
			chaptersLocal = before;
			toaster.error(error);
		}
		// Relire la base dans les deux cas : un échec au milieu a pu laisser un
		// ordre à moitié écrit, et un autre onglet a pu changer la liste.
		await invalidateAll();
	}

	/** Enregistre l'ordre ; rend le message d'erreur à afficher, ou `null`. */
	async function saveOrder(ids: string[]): Promise<string | null> {
		const body = new FormData();
		body.set('order', JSON.stringify(ids));
		try {
			const response = await fetch('?/reorder', {
				method: 'POST',
				body,
				headers: { 'x-sveltekit-action': 'true' }
			});
			const result = deserialize(await response.text());
			if (result.type === 'success') return null;
			if (result.type === 'failure' && typeof result.data?.error === 'string') {
				return result.data.error;
			}
		} catch {
			// Réseau coupé : même message que le refus inattendu ci-dessous.
		}
		return 'Impossible d’enregistrer l’ordre des chapitres';
	}

	// Open delete dialog
	function openDeleteDialog(chapter: (typeof data.chapters)[0]) {
		selectedChapter = chapter;
		showDeleteDialog = true;
	}
</script>

<svelte:head>
	<title>Cours - {data.classData.name} | Chiphre</title>
</svelte:head>

<main class="container mx-auto max-w-5xl px-4 py-6">
	<BackLink href="/dashboard/teacher/cours" label="Retour aux cours" />

	<!-- Header : boutons sous le nom de la classe sur téléphone, à droite sinon -->
	<div class="mb-8 flex flex-col gap-4 sm:flex-row sm:items-start sm:justify-between">
		<div class="flex items-center gap-3">
			<div class="flex h-12 w-12 shrink-0 items-center justify-center rounded-xl bg-primary/10">
				<Book class="h-6 w-6 text-primary" />
			</div>
			<div>
				<h1 class="text-2xl font-bold tracking-tight">{data.classData.name}</h1>
				<p class="text-muted-foreground">
					{data.chapters.length} chapitre{data.chapters.length !== 1 ? 's' : ''}
				</p>
			</div>
		</div>
		<div class="flex flex-wrap gap-2">
			{#if data.templates.length > 0}
				<Button variant="outline" onclick={() => (showTemplateDialog = true)}>
					<Copy class="mr-2 h-4 w-4" />
					Depuis un modèle
				</Button>
			{/if}
			<Button onclick={() => (showCreateDialog = true)}>
				<Plus class="mr-2 h-4 w-4" />
				Nouveau chapitre
			</Button>
		</div>
	</div>

	<!-- Lien du cours : les élèves sans compte n'ont pas d'autre accès (ADR 0025) -->
	<CourseShareLinkCard
		shareUrl={courseShareUrl}
		expiresAt={data.courseShareToken?.expires_at ?? null}
		accessCount={data.courseShareToken?.access_count ?? 0}
	/>

	{#key data.classData.id}
		<ClassNotesCard
			classId={data.classData.id}
			studentCount={data.students.length}
			folderName={data.noteFolderName}
			notes={data.classNotes}
		/>
	{/key}

	<!-- Loading state -->
	{#if isNavigating}
		<div class="flex items-center justify-center py-12">
			<div class="text-center">
				<div
					class="mb-4 h-12 w-12 animate-spin rounded-full border-4 border-primary border-t-transparent"
				></div>
				<p class="text-muted-foreground">Chargement...</p>
			</div>
		</div>
	{:else if data.chapters.length === 0}
		<!-- Empty state -->
		<Card.Root class="border-dashed">
			<Card.Content class="py-16 text-center">
				<FolderOpen class="mx-auto mb-4 h-16 w-16 text-muted-foreground/40" />
				<h2 class="text-xl font-semibold">Aucun chapitre</h2>
				<p class="mt-2 text-muted-foreground">
					Créez votre premier chapitre pour commencer à organiser le contenu de votre cours.
				</p>
				<Button onclick={() => (showCreateDialog = true)} class="mt-4">
					<Plus class="mr-2 h-4 w-4" />
					Créer un chapitre
				</Button>
			</Card.Content>
		</Card.Root>
	{:else}
		<!-- Chapters list -->
		<div
			class="space-y-4"
			aria-label="Chapitres, à réordonner par glisser-déposer"
			use:dndzone={{
				items: chaptersLocal,
				type: 'class-chapter',
				flipDurationMs: FLIP_MS,
				dragDisabled: isReordering,
				delayTouchStart: TOUCH_DELAY_MS,
				dropTargetStyle: { outline: '2px dashed var(--color-ring)', outlineOffset: '4px' }
			}}
			onconsider={chaptersConsider}
			onfinalize={chaptersFinalize}
		>
			{#each chaptersLocal as chapter, index (chapter.id)}
				<div animate:flip={{ duration: FLIP_MS }}>
					<Card.Root class="group relative transition-shadow hover:shadow-md">
						<Card.Content class="flex flex-wrap items-center gap-4 p-4 sm:flex-nowrap">
							<!-- Poignée : toute la carte se glisse, elle le signale -->
							<div class="cursor-grab text-muted-foreground" title="Glisser pour réordonner">
								<GripVertical class="h-5 w-5" />
							</div>

							<!-- Order number -->
							<div
								class="flex h-8 w-8 shrink-0 items-center justify-center rounded-full bg-muted text-sm font-medium"
							>
								{index + 1}
							</div>

							<!-- Chapter info -->
							<div class="min-w-0 flex-1">
								<div class="flex flex-wrap items-center gap-2">
									<h3 class="min-w-0 font-medium break-words">{chapter.title}</h3>
									{#if !chapter.isVisible}
										<Badge variant="secondary" class="flex items-center gap-1">
											<EyeOff class="h-3 w-3" />
											Invisible des élèves
										</Badge>
									{/if}
								</div>
								{#if chapter.description}
									<p class="mt-1 truncate text-sm text-muted-foreground">
										{chapter.description}
									</p>
								{/if}
								<div class="mt-2 flex gap-4 text-xs text-muted-foreground">
									<span>{chapter.documentCount} doc{chapter.documentCount !== 1 ? 's' : ''}</span>
									<span
										>{chapter.checklistItemCount} objectif{chapter.checklistItemCount !== 1
											? 's'
											: ''}</span
									>
									<span
										>{chapter.exerciseCount}
										{lore.learning.exercise}{chapter.exerciseCount !== 1 ? 's' : ''}</span
									>
								</div>
							</div>

							<!-- Actions : sous le titre sur téléphone ; au survol à la souris, toujours visibles au doigt -->
							<div
								class="flex w-full shrink-0 items-center justify-end gap-2 transition-opacity sm:w-auto pointer-fine:opacity-0 pointer-fine:group-hover:opacity-100"
							>
								<!-- Toggle visibility -->
								<form method="POST" action="?/toggleVisibility" use:enhance>
									<input type="hidden" name="chapterId" value={chapter.id} />
									<input type="hidden" name="isVisible" value={!chapter.isVisible} />
									<Button
										type="submit"
										variant="ghost"
										size="icon-sm"
										title={chapter.isVisible
											? 'Rendre invisible des élèves'
											: 'Rendre visible des élèves'}
										aria-label={chapter.isVisible
											? `Rendre ${chapter.title} invisible des élèves`
											: `Rendre ${chapter.title} visible des élèves`}
									>
										{#if chapter.isVisible}
											<Eye class="h-4 w-4" />
										{:else}
											<EyeOff class="h-4 w-4" />
										{/if}
									</Button>
								</form>

								<!-- Edit -->
								<Button
									variant="ghost"
									size="icon-sm"
									onclick={() => openEditDialog(chapter)}
									title="Modifier"
								>
									<Pencil class="h-4 w-4" />
								</Button>

								<!-- Delete -->
								<Button
									variant="ghost"
									size="icon-sm"
									onclick={() => openDeleteDialog(chapter)}
									title="Supprimer"
									class="text-destructive hover:text-destructive"
								>
									<Trash2 class="h-4 w-4" />
								</Button>

								<!-- Open detail -->
								<Button
									href="/dashboard/teacher/cours/{data.classData.id}/{chapter.id}"
									variant="outline"
									size="sm"
								>
									Gérer le contenu
								</Button>
							</div>
						</Card.Content>
					</Card.Root>
				</div>
			{/each}
		</div>
	{/if}
</main>

<!-- Create Chapter Dialog -->
<Dialog.Root bind:open={showCreateDialog}>
	<Dialog.Content class="max-w-md">
		<Dialog.Header>
			<Dialog.Title>Nouveau chapitre</Dialog.Title>
			<Dialog.Description>
				Créez un nouveau chapitre pour organiser le contenu de votre cours.
			</Dialog.Description>
		</Dialog.Header>

		<form
			method="POST"
			action="?/create"
			use:enhance={() => {
				isSubmitting = true;
				return async ({ update }) => {
					await update();
				};
			}}
			class="space-y-4"
		>
			<div class="space-y-2">
				<Label for="create-title">Titre *</Label>
				<Input
					id="create-title"
					name="title"
					bind:value={createTitle}
					placeholder="Ex: Chapitre 1 - Les fractions"
					required
				/>
			</div>

			<div class="space-y-2">
				<Label for="create-description">Description</Label>
				<Textarea
					id="create-description"
					name="description"
					bind:value={createDescription}
					placeholder="Description du chapitre (optionnel)"
					rows={3}
				/>
			</div>

			<div class="space-y-2">
				<Label>Icône</Label>
				<MySelect type="single" bind:value={createIcon} items={iconItems} />
				<input type="hidden" name="icon" value={createIcon} />
			</div>

			<div class="flex items-center gap-2">
				<MyCheckbox bind:checked={createIsVisible} label="Visible par les élèves" />
				<input type="hidden" name="isVisible" value={createIsVisible} />
			</div>

			<Dialog.Footer>
				<Button type="button" variant="outline" onclick={() => (showCreateDialog = false)}>
					Annuler
				</Button>
				<Button type="submit" disabled={isSubmitting || !createTitle.trim()}>
					{isSubmitting ? 'Création…' : 'Créer'}
				</Button>
			</Dialog.Footer>
		</form>
	</Dialog.Content>
</Dialog.Root>

<!-- Edit Chapter Dialog -->
<Dialog.Root bind:open={showEditDialog}>
	<Dialog.Content class="max-w-md">
		<Dialog.Header>
			<Dialog.Title>Modifier le chapitre</Dialog.Title>
		</Dialog.Header>

		{#if selectedChapter}
			<form
				method="POST"
				action="?/update"
				use:enhance={() => {
					isSubmitting = true;
					return async ({ update }) => {
						await update();
					};
				}}
				class="space-y-4"
			>
				<input type="hidden" name="chapterId" value={selectedChapter.id} />

				<div class="space-y-2">
					<Label for="edit-title">Titre *</Label>
					<Input id="edit-title" name="title" bind:value={editTitle} required />
				</div>

				<div class="space-y-2">
					<Label for="edit-description">Description</Label>
					<Textarea
						id="edit-description"
						name="description"
						bind:value={editDescription}
						rows={3}
					/>
				</div>

				<div class="space-y-2">
					<Label>Icône</Label>
					<MySelect type="single" bind:value={editIcon} items={iconItems} />
					<input type="hidden" name="icon" value={editIcon} />
				</div>

				<div class="flex items-center gap-2">
					<MyCheckbox bind:checked={editIsVisible} label="Visible par les élèves" />
					<input type="hidden" name="isVisible" value={editIsVisible} />
				</div>

				<Dialog.Footer>
					<Button type="button" variant="outline" onclick={() => (showEditDialog = false)}>
						Annuler
					</Button>
					<Button type="submit" disabled={isSubmitting || !editTitle.trim()}>
						{isSubmitting ? 'Enregistrement...' : 'Enregistrer'}
					</Button>
				</Dialog.Footer>
			</form>
		{/if}
	</Dialog.Content>
</Dialog.Root>

<!-- Delete Confirmation Dialog -->
<Dialog.Root bind:open={showDeleteDialog}>
	<Dialog.Content class="max-w-md">
		<Dialog.Header>
			<Dialog.Title>Supprimer le chapitre</Dialog.Title>
			<Dialog.Description>
				Êtes-vous sûr de vouloir supprimer le chapitre "{selectedChapter?.title}" ? Cette action est
				irréversible. Les documents seront conservés dans les fichiers orphelins.
			</Dialog.Description>
		</Dialog.Header>

		{#if selectedChapter}
			<form
				method="POST"
				action="?/delete"
				use:enhance={() => {
					isSubmitting = true;
					return async ({ update }) => {
						await update();
					};
				}}
			>
				<input type="hidden" name="chapterId" value={selectedChapter.id} />

				<Dialog.Footer>
					<Button type="button" variant="outline" onclick={() => (showDeleteDialog = false)}>
						Annuler
					</Button>
					<Button type="submit" variant="destructive" disabled={isSubmitting}>
						{isSubmitting ? 'Suppression...' : 'Supprimer'}
					</Button>
				</Dialog.Footer>
			</form>
		{/if}
	</Dialog.Content>
</Dialog.Root>

<!-- Create from Template Dialog -->
<Dialog.Root bind:open={showTemplateDialog}>
	<Dialog.Content class="max-w-xl">
		<Dialog.Header>
			<Dialog.Title class="flex items-center gap-2">
				<Copy class="h-5 w-5 text-primary" />
				Créer depuis un modèle
			</Dialog.Title>
			<Dialog.Description>
				Sélectionnez un modèle : le chapitre créé lui sera lié, et suivra ses corrections. Son
				contenu y arrive préparé — rien n’est publié aux élèves.
			</Dialog.Description>
		</Dialog.Header>

		<form
			method="POST"
			action="?/instantiateFromTemplate"
			use:enhance={() => {
				isSubmitting = true;
				return async ({ update }) => {
					await update();
				};
			}}
			class="space-y-4"
		>
			<!-- Niveau : sans lui, la liste mélangeait les chapitres de toutes les années -->
			<div class="space-y-2">
				<Label for="template-grade">Niveau</Label>
				<MySelect
					id="template-grade"
					type="single"
					bind:value={templateGrade}
					items={gradeItems}
					onValueChange={() => (selectedTemplateId = '')}
					triggerAriaLabel="Niveau : {gradeItems.find((i) => i.value === templateGrade)?.label}"
				/>
			</div>

			<!-- Template selection -->
			<div class="space-y-2">
				<Label for="template-select">Modèle *</Label>
				<MySelect
					id="template-select"
					type="single"
					bind:value={selectedTemplateId}
					items={templateItems}
					placeholder="Sélectionnez un modèle"
					triggerClass="select-trigger min-h-9 w-full rounded-md border border-input bg-background px-3 py-1.5 text-left text-sm inline-flex items-center justify-between"
					triggerAriaLabel="Modèle : {selectedTemplate?.title ?? 'aucune sélection'}"
				/>
				<input type="hidden" name="templateId" value={selectedTemplate?.id ?? ''} />
			</div>

			<!-- Template preview -->
			{#if selectedTemplate}
				<Card.Root>
					<Card.Header class="pb-3">
						<Card.Title class="text-base">{selectedTemplate.title}</Card.Title>
						{#if selectedTemplate.description}
							<Card.Description class="text-sm">{selectedTemplate.description}</Card.Description>
						{/if}
					</Card.Header>
					<Card.Content>
						<div class="grid grid-cols-2 gap-3 text-sm">
							<div class="flex items-center gap-2">
								<FileText class="h-4 w-4 text-muted-foreground" />
								<span
									>{selectedTemplate.documentCount} document{selectedTemplate.documentCount > 1
										? 's'
										: ''}</span
								>
							</div>
							<div class="flex items-center gap-2">
								<ClipboardList class="h-4 w-4 text-muted-foreground" />
								<span
									>{selectedTemplate.checklistItemCount} objectif{selectedTemplate.checklistItemCount >
									1
										? 's'
										: ''}</span
								>
							</div>
							<div class="flex items-center gap-2">
								<Dumbbell class="h-4 w-4 text-muted-foreground" />
								<span
									>{selectedTemplate.exerciseCount}
									{lore.learning.exercise}{selectedTemplate.exerciseCount > 1 ? 's' : ''}</span
								>
							</div>
							<div class="flex items-center gap-2">
								<FileStack class="h-4 w-4 text-muted-foreground" />
								<span
									>{selectedTemplate.worksheetCount} fiche{selectedTemplate.worksheetCount > 1
										? 's'
										: ''}</span
								>
							</div>
							<div class="flex items-center gap-2">
								<Layers class="h-4 w-4 text-muted-foreground" />
								<span
									>{selectedTemplate.seriesCount} série{selectedTemplate.seriesCount > 1
										? 's'
										: ''}</span
								>
							</div>
							{#if selectedTemplate.blocklyCount > 0}
								<div class="flex items-center gap-2">
									<Puzzle class="h-4 w-4 text-muted-foreground" />
									<span
										>{selectedTemplate.blocklyCount} exercice{selectedTemplate.blocklyCount > 1
											? 's'
											: ''} Blocs</span
									>
								</div>
							{/if}
						</div>

						{#if selectedTemplate.grades.length > 0}
							<div class="mt-3 flex flex-wrap gap-1">
								{#each selectedTemplate.grades as grade (grade)}
									<Badge variant="secondary" class="text-xs">{formatGradeShort(grade)}</Badge>
								{/each}
							</div>
						{/if}
					</Card.Content>
				</Card.Root>
			{/if}

			<!-- Title override -->
			<div class="space-y-2">
				<Label for="template-title">Titre du chapitre (optionnel)</Label>
				<Input
					id="template-title"
					name="title"
					bind:value={templateTitle}
					placeholder={selectedTemplate?.title || 'Utiliser le titre du modèle'}
				/>
				<p class="text-xs text-muted-foreground">Laissez vide pour reprendre le titre du modèle.</p>
			</div>

			<!-- Visibility -->
			<div class="flex items-center gap-2">
				<MyCheckbox bind:checked={templateIsVisible} label="Visible par les élèves" />
				<input type="hidden" name="isVisible" value={templateIsVisible} />
			</div>

			<Dialog.Footer>
				<Button type="button" variant="outline" onclick={() => (showTemplateDialog = false)}>
					Annuler
				</Button>
				<Button type="submit" disabled={isSubmitting || !selectedTemplate}>
					<Copy class="mr-2 h-4 w-4" />
					{isSubmitting ? 'Création…' : 'Créer le chapitre'}
				</Button>
			</Dialog.Footer>
		</form>
	</Dialog.Content>
</Dialog.Root>
