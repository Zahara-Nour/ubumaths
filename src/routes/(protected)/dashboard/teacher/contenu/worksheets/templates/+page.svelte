<script lang="ts">
	import { WORKSHEET_TYPE_LABELS } from '#lib/utils/worksheet-type-labels.ts';
	import { lore } from '#lib/config/lore.ts';
	import { enhance } from '#lib/utils/enhance.ts';
	import { goto, refreshAll } from '$app/navigation';
	import { page } from '$app/state';
	import { Button } from '#lib/components/ui/button/index.ts';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import * as Table from '#lib/components/ui/table/index.ts';
	import * as Dialog from '#lib/components/ui/dialog/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { Plus, Copy, Trash2, Eye, FileText, Sparkles, Loader2 } from '@lucide/svelte';
	import type { PageData, ActionData } from './$types';
	import type { DefaultTemplate } from '#lib/typst/templates/index.ts';
	import type { WorksheetType } from '#lib/types/worksheets.ts';

	let { data, form }: { data: PageData; form: ActionData } = $props();
	// svelte-ignore state_referenced_locally
	const initialData = data;

	// Filter state
	let searchQuery = $state(initialData.filters.search || '');

	// Dialog state
	let showDefaultsDialog = $state(false);
	let selectedDefault = $state<DefaultTemplate | null>(null);

	// Loading states
	let deletingId = $state<string | null>(null);
	let duplicatingId = $state<string | null>(null);
	let creatingFromDefault = $state<string | null>(null);

	/**
	 * Apply filters to URL
	 */
	function applyFilters() {
		// eslint-disable-next-line svelte/prefer-svelte-reactivity -- used only for URL building, not state
		const params = new URLSearchParams();
		if (searchQuery) params.set('search', searchQuery);
		params.set('page', '1');
		goto(`?${params.toString()}`, { reset: false });
	}

	/**
	 * Clear all filters
	 */
	function clearFilters() {
		searchQuery = '';
		goto('/dashboard/teacher/contenu/worksheets/templates', { reset: false });
	}

	/**
	 * Go to page
	 */
	function goToPage(pageNum: number) {
		// eslint-disable-next-line svelte/prefer-svelte-reactivity -- used only for URL building, not state
		const params = new URLSearchParams(page.url.search);
		params.set('page', String(pageNum));
		goto(`?${params.toString()}`);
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

	/**
	 * Check if template is owned by current user
	 */
	function isOwnTemplate(createdBy: string | null): boolean {
		return createdBy === data.userId;
	}

	// Show toast on form result
	$effect(() => {
		if (form?.success) {
			toaster.success(form.message || 'Opération réussie');
		} else if (form?.message) {
			toaster.error(form.message);
		}
	});
</script>

<svelte:head>
	<title>Templates - Chiphre</title>
</svelte:head>

<div class="container mx-auto space-y-6 py-6">
	<!-- Header -->
	<div>
		<BackLink href="/dashboard/teacher/contenu/worksheets" label="Retour aux fiches" />
		<div class="flex items-center gap-4">
			<div class="flex-1">
				<h1 class="text-3xl font-bold">Templates de mise en page</h1>
				<p class="text-muted-foreground">
					Gérez vos templates Typst pour personnaliser la mise en page de vos feuilles
				</p>
			</div>
			<div class="flex gap-2">
				<Button variant="outline" onclick={() => (showDefaultsDialog = true)}>
					<Sparkles class="mr-2 h-4 w-4" />
					Templates par défaut
				</Button>
				<Button href="/dashboard/teacher/contenu/worksheets/templates/new">
					<Plus class="mr-2 h-4 w-4" />
					Nouveau template
				</Button>
			</div>
		</div>
	</div>

	<!-- Filters -->
	<Card.Root>
		<Card.Header>
			<Card.Title class="text-base">Filtres</Card.Title>
		</Card.Header>
		<Card.Content>
			<form
				onsubmit={(e) => {
					e.preventDefault();
					applyFilters();
				}}
				class="flex flex-wrap items-end gap-4"
			>
				<!-- Search -->
				<div class="min-w-[200px] flex-1 space-y-2">
					<Label for="search">Recherche</Label>
					<Input
						id="search"
						type="text"
						placeholder="Nom ou description..."
						bind:value={searchQuery}
					/>
				</div>

				<!-- Actions -->
				<div class="flex gap-2">
					<Button type="submit">{lore.actions.filter}</Button>
					<Button type="button" variant="outline" onclick={clearFilters}>Effacer</Button>
				</div>
			</form>
		</Card.Content>
	</Card.Root>

	<!-- Results count -->
	<div class="text-sm text-muted-foreground">
		{data.pagination.total} template{data.pagination.total > 1 ? 's' : ''} trouvé{data.pagination
			.total > 1
			? 's'
			: ''}
	</div>

	<!-- Templates table -->
	<Card.Root>
		<Card.Content class="p-0">
			<Table.Root>
				<Table.Header>
					<Table.Row>
						<Table.Head>Nom</Table.Head>
						<Table.Head>Description</Table.Head>
						<Table.Head>Créé le</Table.Head>
						<Table.Head class="w-16"></Table.Head>
					</Table.Row>
				</Table.Header>
				<Table.Body>
					{#if data.templates.length === 0}
						<Table.Row>
							<Table.Cell colspan={4} class="py-8 text-center text-muted-foreground">
								Aucun template trouvé. Créez votre premier template ou utilisez un template par
								défaut !
							</Table.Cell>
						</Table.Row>
					{:else}
						{#each data.templates as template (template.id)}
							<Table.Row>
								<Table.Cell class="font-medium">
									<a
										href="/dashboard/teacher/contenu/worksheets/templates/{template.id}"
										class="hover:underline"
									>
										{template.name}
									</a>
								</Table.Cell>
								<Table.Cell class="max-w-[300px] truncate text-sm text-muted-foreground">
									{template.description || '-'}
								</Table.Cell>
								<Table.Cell class="text-sm text-muted-foreground">
									{formatDate(template.created_at)}
								</Table.Cell>
								<Table.Cell>
									<div class="flex items-center gap-1">
										<Button
											variant="ghost"
											size="icon"
											class="h-8 w-8"
											href="/dashboard/teacher/contenu/worksheets/templates/{template.id}"
											title="Voir / Modifier"
										>
											<Eye class="h-4 w-4" />
										</Button>
										<form
											method="POST"
											action="?/duplicate"
											use:enhance={() => {
												duplicatingId = template.id;
												return async ({ result, update }) => {
													await update({ navigate: false });
													if (result.type === 'success') {
														toaster.success('Modèle dupliqué');
														await refreshAll();
													}
													duplicatingId = null;
												};
											}}
										>
											<input type="hidden" name="template_id" value={template.id} />
											<Button
												type="submit"
												variant="ghost"
												size="icon"
												class="h-8 w-8"
												disabled={duplicatingId === template.id}
												title="Dupliquer"
											>
												<Copy class="h-4 w-4" />
											</Button>
										</form>
										{#if isOwnTemplate(template.created_by)}
											<form
												method="POST"
												action="?/delete"
												use:enhance={() => {
													deletingId = template.id;
													return async ({ result, update }) => {
														await update({ navigate: false });
														if (result.type === 'success') {
															toaster.success('Modèle supprimé');
															await refreshAll();
														}
														deletingId = null;
													};
												}}
											>
												<input type="hidden" name="template_id" value={template.id} />
												<Button
													type="submit"
													variant="ghost"
													size="icon"
													class="h-8 w-8 text-destructive hover:text-destructive"
													disabled={deletingId === template.id}
													title="Supprimer"
												>
													{#if deletingId === template.id}
														<Loader2 class="h-4 w-4 animate-spin" />
													{:else}
														<Trash2 class="h-4 w-4" />
													{/if}
												</Button>
											</form>
										{/if}
									</div>
								</Table.Cell>
							</Table.Row>
						{/each}
					{/if}
				</Table.Body>
			</Table.Root>
		</Card.Content>
	</Card.Root>

	<!-- Pagination -->
	{#if data.pagination.totalPages > 1}
		<div class="flex items-center justify-center gap-2">
			<Button
				variant="outline"
				disabled={data.pagination.page === 1}
				onclick={() => goToPage(data.pagination.page - 1)}
			>
				Précédent
			</Button>
			<span class="text-sm text-muted-foreground">
				Page {data.pagination.page} sur {data.pagination.totalPages}
			</span>
			<Button
				variant="outline"
				disabled={data.pagination.page === data.pagination.totalPages}
				onclick={() => goToPage(data.pagination.page + 1)}
			>
				Suivant
			</Button>
		</div>
	{/if}
</div>

<!-- Default templates dialog -->
<Dialog.Root bind:open={showDefaultsDialog}>
	<Dialog.Content class="max-h-[90vh] overflow-hidden sm:max-w-3xl">
		<Dialog.Header>
			<Dialog.Title>Templates par défaut</Dialog.Title>
			<Dialog.Description>
				Sélectionnez un template par défaut pour créer votre propre version personnalisable
			</Dialog.Description>
		</Dialog.Header>

		<div class="grid max-h-[60vh] gap-4 overflow-y-auto py-4 sm:grid-cols-2">
			{#each data.defaultTemplates as template (template.id)}
				<Card.Root
					class="cursor-pointer transition-colors hover:bg-muted/50 {selectedDefault?.id ===
					template.id
						? 'ring-2 ring-primary'
						: ''}"
					onclick={() => (selectedDefault = template)}
				>
					<Card.Header class="pb-2">
						<div class="flex flex-wrap items-center justify-between gap-2">
							<Card.Title class="text-base">{template.name}</Card.Title>
							<Badge variant="outline"
								>{WORKSHEET_TYPE_LABELS[template.type as WorksheetType] ?? template.type}</Badge
							>
						</div>
					</Card.Header>
					<Card.Content>
						<p class="text-sm text-muted-foreground">{template.description}</p>
						<div class="mt-2 flex items-center gap-2 text-xs text-muted-foreground">
							<FileText class="h-3 w-3" />
							{template.placeholders?.length ?? 0} placeholders
						</div>
					</Card.Content>
				</Card.Root>
			{/each}
		</div>

		<Dialog.Footer>
			<Button variant="outline" onclick={() => (showDefaultsDialog = false)}
				>{lore.actions.cancel}</Button
			>
			{#if selectedDefault}
				<form
					method="POST"
					action="?/createFromDefault"
					use:enhance={() => {
						creatingFromDefault = selectedDefault?.id ?? null;
						showDefaultsDialog = false;
						return async ({ result, update }) => {
							if (result.type === 'redirect') {
								await update({ navigate: false });
							} else if (result.type === 'failure') {
								toaster.error('Erreur lors de la création');
							}
							creatingFromDefault = null;
						};
					}}
				>
					<input type="hidden" name="template_id" value={selectedDefault.id} />
					<Button type="submit" disabled={creatingFromDefault !== null}>
						{creatingFromDefault ? 'Création...' : `Utiliser "${selectedDefault.name}"`}
					</Button>
				</form>
			{/if}
		</Dialog.Footer>
	</Dialog.Content>
</Dialog.Root>
