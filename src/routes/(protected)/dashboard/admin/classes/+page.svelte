<script lang="ts">
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import { lore } from '#lib/config/lore.ts';
	import type { PageData } from './$types';
	import { enhance } from '#lib/utils/enhance.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Textarea } from '#lib/components/ui/textarea/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { Copy, Check, Loader2, Pencil, PowerOff, Power } from '@lucide/svelte';
	import { Switch } from '#lib/components/ui/switch/index.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import ConfirmDialog from '#lib/components/ui/confirm-dialog/ConfirmDialog.svelte';
	import MySelect from '#lib/components/MySelect.svelte';
	import { GRADES, type GradeCode, GRADE_CODES } from '#lib/types/grades.ts';

	let { data }: { data: PageData } = $props();

	// State
	let selectedSchool = $state('');
	let showActiveOnly = $state(true);
	let showModal = $state(false);
	let editingClass = $state<(typeof data.classes)[number] | null>(null);
	let copiedCode = $state<string | null>(null);
	let autoGenerateCode = $state(true);
	let deactivatingClassId = $state<string | null>(null);
	let deactivateDialogOpen = $state(false);
	let classToDeactivate = $state<(typeof data.classes)[number] | null>(null);
	let activatingClassId = $state<string | null>(null);

	let formData = $state({
		name: '',
		description: '',
		school_id: '',
		grade: '',
		join_code: '',
		is_active: true
	});

	// Derived state - filter classes by selected school and active status
	let filteredClasses = $derived(
		data.classes
			.filter((c) => !selectedSchool || c.school_id === selectedSchool)
			.filter((c) => !showActiveOnly || c.is_active)
	);

	// Items for MySelect components
	let schoolFilterItems = $derived([
		{ value: '', label: 'Toutes les écoles' },
		...data.schools.map((s) => ({ value: s.id, label: s.name }))
	]);

	let schoolItems = $derived([
		{ value: '', label: 'Aucune école' },
		...data.schools.map((s) => ({ value: s.id, label: s.name }))
	]);

	// Grade items for the selector (static, never changes)
	const gradeItems = [
		{ value: '', label: 'Aucun niveau' },
		...GRADE_CODES.map((code) => ({
			value: code,
			label: GRADES[code].displayName
		}))
	];

	// Open create modal
	function openCreateModal() {
		editingClass = null;
		autoGenerateCode = true;
		formData = {
			name: '',
			description: '',
			school_id: selectedSchool || '',
			grade: '',
			join_code: '',
			is_active: true
		};
		showModal = true;
	}

	// Open edit modal
	function openEditModal(classItem: (typeof data.classes)[number]) {
		editingClass = classItem;
		autoGenerateCode = false;
		formData = {
			name: classItem.name,
			description: classItem.description || '',
			school_id: classItem.school_id || '',
			grade: classItem.grade || '',
			join_code: classItem.join_code,
			is_active: classItem.is_active
		};
		showModal = true;
	}

	// Close modal
	function closeModal() {
		showModal = false;
		editingClass = null;
		autoGenerateCode = true;
	}

	// Copy join code to clipboard
	async function copyJoinCode(code: string) {
		try {
			await navigator.clipboard.writeText(code);
			copiedCode = code;
			toaster.success('Code copié dans le presse-papier');
			setTimeout(() => {
				copiedCode = null;
			}, 2000);
		} catch (err) {
			console.error('Failed to copy:', err);
			toaster.error('Erreur lors de la copie du code');
		}
	}

	// Toggle auto-generate code
	function toggleAutoGenerate() {
		autoGenerateCode = !autoGenerateCode;
		if (autoGenerateCode) {
			formData.join_code = '';
		}
	}

	// Open deactivate confirmation dialog
	function openDeactivateDialog(classItem: (typeof data.classes)[number]) {
		classToDeactivate = classItem;
		deactivateDialogOpen = true;
	}

	// Handle deactivate confirmation - submit the hidden form
	function handleDeactivateConfirm() {
		if (!classToDeactivate) return;
		const form = document.getElementById(
			`deactivate-form-${classToDeactivate.id}`
		) as HTMLFormElement;
		if (form) {
			form.requestSubmit();
		}
		deactivateDialogOpen = false;
	}
</script>

<div class="space-y-6">
	<!-- Header -->
	<div class="flex items-center justify-between">
		<div>
			<h1 class="text-3xl font-bold text-foreground">Gestion des {lore.entities.class}s</h1>
			<p class="mt-2 text-muted-foreground">Gérer les {lore.entities.class}s du système</p>
		</div>
		<Button onclick={openCreateModal}>+ Ajouter une {lore.entities.class}</Button>
	</div>

	<!-- Filters -->
	<div class="rounded-lg border border-border bg-card p-4 shadow">
		<div class="flex flex-wrap items-end gap-6">
			<!-- School Filter -->
			<div>
				<span class="mb-2 block text-sm font-medium text-foreground">Filtrer par école</span>
				<MySelect
					type="single"
					bind:value={selectedSchool}
					items={schoolFilterItems}
					placeholder="Toutes les écoles"
					triggerClass="h-9 w-64 rounded-md border border-input bg-background px-3 text-sm inline-flex items-center justify-between"
				/>
			</div>

			<!-- Active Only Toggle -->
			<div class="flex items-center gap-2">
				<Switch bind:checked={showActiveOnly} id="active-filter" />
				<label for="active-filter" class="cursor-pointer text-sm font-medium text-foreground">
					{lore.entities.class}s actifs uniquement
				</label>
			</div>
		</div>
	</div>

	<!-- Classes Table -->
	<div class="overflow-hidden rounded-lg border border-border bg-card shadow">
		<div class="overflow-x-auto">
			<table class="w-full">
				<thead class="border-b border-border bg-muted">
					<tr>
						<th
							class="px-6 py-3 text-left text-xs font-medium tracking-wider text-muted-foreground uppercase"
						>
							Nom de la {lore.entities.class}
						</th>
						<th
							class="px-6 py-3 text-left text-xs font-medium tracking-wider text-muted-foreground uppercase"
						>
							Niveau
						</th>
						<th
							class="px-6 py-3 text-left text-xs font-medium tracking-wider text-muted-foreground uppercase"
						>
							Code d'Accès
						</th>
						<th
							class="px-6 py-3 text-left text-xs font-medium tracking-wider text-muted-foreground uppercase"
						>
							Étudiants
						</th>
						<th
							class="px-6 py-3 text-left text-xs font-medium tracking-wider text-muted-foreground uppercase"
						>
							Statut
						</th>
						<th
							class="px-6 py-3 text-right text-xs font-medium tracking-wider text-muted-foreground uppercase"
						>
							Actions
						</th>
					</tr>
				</thead>
				<tbody class="divide-y divide-border">
					{#each filteredClasses as classItem (classItem.id)}
						<tr class="transition-colors hover:bg-muted/50">
							<td class="px-6 py-4">
								<div class="text-sm font-medium text-foreground">{classItem.name}</div>
								{#if classItem.description}
									<div class="mt-1 text-xs text-muted-foreground">{classItem.description}</div>
								{/if}
							</td>
							<td class="px-6 py-4 whitespace-nowrap">
								<div class="text-sm text-muted-foreground">
									{#if classItem.grade}
										{GRADES[classItem.grade as GradeCode]?.displayName ?? classItem.grade}
									{:else}
										—
									{/if}
								</div>
							</td>
							<td class="px-6 py-4 whitespace-nowrap">
								{#if classItem.school?.is_private_lessons}
									<!-- D8 : aucune inscription par code en cours particulier. -->
									<span class="text-sm text-muted-foreground">Sur invitation</span>
								{:else}
									<div class="flex items-center gap-2">
										<code
											class="rounded border border-border bg-muted px-2 py-1 font-mono text-sm text-foreground"
										>
											{classItem.join_code}
										</code>
										<button
											type="button"
											onclick={() => copyJoinCode(classItem.join_code)}
											class="text-muted-foreground transition-colors hover:text-foreground"
											title="Copier le code"
										>
											{#if copiedCode === classItem.join_code}
												<Check class="h-4 w-4 text-success" />
											{:else}
												<Copy class="h-4 w-4" />
											{/if}
										</button>
									</div>
								{/if}
							</td>
							<td class="px-6 py-4 whitespace-nowrap">
								<div class="text-sm text-muted-foreground">{classItem.student_count}</div>
							</td>
							<td class="px-6 py-4 whitespace-nowrap">
								{#if classItem.is_active}
									<Badge class="bg-success/10 text-success">Active</Badge>
								{:else}
									<Badge class="bg-destructive/10 text-destructive">Inactive</Badge>
								{/if}
							</td>
							<td class="space-x-1 px-6 py-4 text-right text-sm font-medium whitespace-nowrap">
								<Button
									variant="ghost"
									size="icon"
									onclick={() => openEditModal(classItem)}
									title="Modifier"
								>
									<Pencil class="h-4 w-4" />
								</Button>
								{#if classItem.is_active}
									<!-- Hidden form for deactivation -->
									<form
										id={`deactivate-form-${classItem.id}`}
										method="POST"
										action="?/deactivate"
										use:enhance={() => {
											deactivatingClassId = classItem.id;
											return async ({ result, update }) => {
												await update();
												deactivatingClassId = null;
												classToDeactivate = null;
												if (result.type === 'success') {
													toaster.success(`${lore.entities.class} désactivé avec succès`);
												} else if (result.type === 'failure') {
													const message =
														(result.data as unknown as { message?: string })?.message ||
														'Erreur lors de la désactivation';
													toaster.error(message);
												}
											};
										}}
										class="hidden"
									>
										<input type="hidden" name="id" value={classItem.id} />
									</form>
									<Button
										variant="ghost"
										size="icon"
										class="text-destructive hover:text-destructive"
										disabled={deactivatingClassId === classItem.id}
										onclick={() => openDeactivateDialog(classItem)}
										title="Désactiver"
									>
										{#if deactivatingClassId === classItem.id}
											<Loader2 class="h-4 w-4 animate-spin" />
										{:else}
											<PowerOff class="h-4 w-4" />
										{/if}
									</Button>
								{:else}
									<!-- Form for activation -->
									<form
										method="POST"
										action="?/activate"
										use:enhance={() => {
											activatingClassId = classItem.id;
											return async ({ result, update }) => {
												await update();
												activatingClassId = null;
												if (result.type === 'success') {
													toaster.success(`${lore.entities.class} activé avec succès`);
												} else if (result.type === 'failure') {
													const message =
														(result.data as unknown as { message?: string })?.message ||
														"Erreur lors de l'activation";
													toaster.error(message);
												}
											};
										}}
										class="inline"
									>
										<input type="hidden" name="id" value={classItem.id} />
										<Button
											type="submit"
											variant="ghost"
											size="icon"
											class="text-success hover:text-success"
											disabled={activatingClassId === classItem.id}
											title="Activer"
										>
											{#if activatingClassId === classItem.id}
												<Loader2 class="h-4 w-4 animate-spin" />
											{:else}
												<Power class="h-4 w-4" />
											{/if}
										</Button>
									</form>
								{/if}
							</td>
						</tr>
					{:else}
						<tr>
							<td colspan="7" class="px-6 py-8 text-center text-muted-foreground">
								{#if selectedSchool}
									Aucun {lore.entities.class} trouvé pour cette école. Cliquez sur "Ajouter une {lore
										.entities.class}" pour en créer une.
								{:else}
									Aucun {lore.entities.class} trouvé. Cliquez sur "Ajouter une {lore.entities
										.class}" pour en créer une.
								{/if}
							</td>
						</tr>
					{/each}
				</tbody>
			</table>
		</div>
	</div>
</div>

<!-- Modal -->
{#if showModal}
	<div
		class="fixed inset-0 z-[100] overflow-y-auto"
		aria-labelledby="modal-title"
		role="dialog"
		aria-modal="true"
	>
		<div class="flex min-h-screen items-center justify-center px-4 pt-4 pb-20 sm:p-0">
			<!-- Background overlay -->
			<div
				class="bg-opacity-50 fixed inset-0 bg-black transition-opacity"
				aria-hidden="true"
				onclick={closeModal}
			></div>

			<!-- Modal panel -->
			<div
				class="relative inline-block transform overflow-visible rounded-lg border border-border bg-card text-left align-middle shadow-xl transition-all sm:my-8 sm:w-full sm:max-w-2xl"
			>
				<!-- Modal Header -->
				<div class="border-b border-border bg-card px-6 pt-6 pb-4">
					<h3 class="text-lg font-medium text-foreground" id="modal-title">
						{editingClass
							? `Modifier la ${lore.entities.class}`
							: `Ajouter une ${lore.entities.class}`}
					</h3>
				</div>

				<!-- Form -->
				<form
					method="POST"
					action="?/{editingClass ? 'update' : 'create'}"
					use:enhance={() => {
						return async ({ result, update }) => {
							await update();
							if (result.type === 'success') {
								const wasEditing = !!editingClass;
								closeModal();
								if (wasEditing) {
									toaster.success(`${lore.entities.class} mis à jour avec succès`);
								} else {
									toaster.success(`${lore.entities.class} créé avec succès`);
									const warning = (result.data as { warning?: string } | undefined)?.warning;
									if (warning) toaster.warning(warning);
								}
							} else if (result.type === 'failure') {
								const message =
									(result.data as unknown as { message?: string })?.message ||
									'Une erreur est survenue';
								toaster.error(message);
							}
						};
					}}
				>
					{#if editingClass}
						<input type="hidden" name="id" value={editingClass.id} />
					{/if}

					<div class="bg-card px-6 py-4">
						<div class="space-y-4">
							<!-- Class Name -->
							<div>
								<label for="name" class="mb-1 block text-sm font-medium text-foreground">
									Nom de la {lore.entities.class} *
								</label>
								<Input
									type="text"
									name="name"
									id="name"
									required
									bind:value={formData.name}
									placeholder="Ex: Mathématiques 6ème A"
								/>
							</div>

							<!-- Description -->
							<div>
								<label for="description" class="mb-1 block text-sm font-medium text-foreground">
									Description
								</label>
								<Textarea
									name="description"
									id="description"
									rows={2}
									bind:value={formData.description}
									placeholder="Description du {lore.entities.class} (optionnel)"
								/>
							</div>

							<!-- School -->
							<div>
								<span class="mb-1 block text-sm font-medium text-foreground">École</span>
								<input type="hidden" name="school_id" value={formData.school_id} />
								<MySelect
									type="single"
									bind:value={formData.school_id}
									items={schoolItems}
									placeholder="Aucune école"
									triggerClass="h-9 w-full rounded-md border border-input bg-background px-3 text-sm inline-flex items-center justify-between"
								/>
							</div>

							<!-- Grade -->
							<div>
								<span class="mb-1 block text-sm font-medium text-foreground">Niveau</span>
								<input type="hidden" name="grade" value={formData.grade} />
								<MySelect
									type="single"
									bind:value={formData.grade}
									items={gradeItems}
									placeholder="Aucun niveau"
									triggerClass="h-9 w-full rounded-md border border-input bg-background px-3 text-sm inline-flex items-center justify-between"
								/>
							</div>

							{#if editingClass?.school?.is_private_lessons}
								<!-- D8 : aucune inscription par code en cours particulier ; le code ne change pas. -->
								<input type="hidden" name="join_code" value={formData.join_code} />
							{:else}
								<!-- Join Code -->
								<div>
									<div class="mb-1 flex items-center justify-between">
										<label for="join_code" class="block text-sm font-medium text-foreground">
											Code d'Accès
										</label>
										{#if !editingClass}
											<button
												type="button"
												onclick={toggleAutoGenerate}
												class="text-xs text-primary hover:underline"
											>
												{autoGenerateCode ? 'Personnaliser le code' : 'Générer automatiquement'}
											</button>
										{/if}
									</div>

									{#if autoGenerateCode && !editingClass}
										<div
											class="rounded border border-border bg-muted px-3 py-2 text-sm text-muted-foreground"
										>
											Le code sera généré automatiquement
										</div>
									{:else}
										<input
											type="text"
											name="join_code"
											id="join_code"
											bind:value={formData.join_code}
											placeholder="Ex : 1SPE-A26"
											maxlength="10"
											class="w-full rounded-lg border border-border bg-background px-3 py-2 font-mono text-foreground focus:ring-2 focus:ring-ring focus:outline-none"
											required={!autoGenerateCode}
										/>
										<p class="mt-1 text-xs text-muted-foreground">
											Le code doit être unique, de 8 à 10 caractères (un code plus ancien et plus
											court reste valable tant qu'il ne change pas)
										</p>
									{/if}
								</div>
							{/if}

							<!-- Active Status (only for editing) -->
							{#if editingClass}
								<MyCheckbox
									name="is_active"
									value="true"
									bind:checked={formData.is_active}
									label="Le {lore.entities.class} est actif"
								/>
							{/if}
						</div>
					</div>

					<div class="flex justify-end gap-2 bg-muted px-6 py-3">
						<Button type="button" variant="outline" onclick={closeModal}
							>{lore.actions.cancel}</Button
						>
						<Button type="submit">
							{editingClass ? 'Mettre à jour' : 'Créer'}
						</Button>
					</div>
				</form>
			</div>
		</div>
	</div>
{/if}

<!-- Deactivate Confirmation Dialog -->
<ConfirmDialog
	bind:open={deactivateDialogOpen}
	title="Désactiver ce {lore.entities.class} ?"
	description={`Vous allez désactiver le ${lore.entities.class} "${classToDeactivate?.name || ''}". Les étudiants ne pourront plus y accéder.`}
	confirmLabel="Désactiver"
	variant="destructive"
	onConfirm={handleDeactivateConfirm}
/>
