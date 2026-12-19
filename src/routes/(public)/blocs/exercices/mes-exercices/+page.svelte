<!--
  /blocs/exercices/mes-exercices — les exercices Blocs du prof (journal `blockly-playground`,
  PR 2c) : ouvrir, copier le lien, modifier, copier l'exercice, supprimer ; donner et résultats
  (PR 3b). Onglets « En cours » / « Archivés », archiver et désarchiver (journal `blockly-suites`
  § 2, Q6 A) : l'archivé sort de la liste et ne se donne plus, rien n'est effacé.
-->
<script lang="ts">
	import { invalidateAll } from '$app/navigation';
	import {
		Archive,
		ArchiveRestore,
		ChartColumn,
		Copy,
		CopyPlus,
		ExternalLink,
		Pencil,
		Plus,
		Send,
		Trash2
	} from '@lucide/svelte';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { ConfirmDialog } from '#lib/components/ui/confirm-dialog/index.ts';
	import { LIBELLES_NIVEAUX } from '#lib/shared/blockly/exercices/formulaire.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';

	let { data } = $props();

	/** Exercice dont la suppression attend la confirmation. */
	let aSupprimer = $state<{ id: string; title: string } | null>(null);
	let suppression = $state(false);
	/** Exercice dont l'archivage (ou le désarchivage) est en cours. */
	let archivage = $state<string | null>(null);

	const ONGLETS = [
		{ href: '/blocs/exercices/mes-exercices', label: 'En cours', archives: false },
		{ href: '/blocs/exercices/mes-exercices?onglet=archives', label: 'Archivés', archives: true }
	];

	async function copierLien(id: string): Promise<void> {
		try {
			await navigator.clipboard.writeText(`${window.location.origin}/blocs/exercices/${id}`);
			toaster.success('Lien copié');
		} catch {
			toaster.error('Impossible de copier le lien');
		}
	}

	async function archiver(id: string, archive: boolean): Promise<void> {
		if (archivage) return;
		archivage = id;
		try {
			const reponse = await fetch(`/api/blockly-exercises/${id}`, {
				method: 'PATCH',
				headers: { 'content-type': 'application/json' },
				body: JSON.stringify({ archive })
			});
			if (!reponse.ok) throw new Error(`(${reponse.status})`);
			toaster.success(archive ? 'Exercice archivé' : 'Exercice remis dans « En cours »');
			await invalidateAll();
		} catch (e) {
			toaster.error(
				`${archive ? 'Archivage' : 'Désarchivage'} impossible ${e instanceof Error ? e.message : ''}`.trim()
			);
		} finally {
			archivage = null;
		}
	}

	async function supprimer(): Promise<void> {
		if (!aSupprimer || suppression) return;
		suppression = true;
		try {
			const reponse = await fetch(`/api/blockly-exercises/${aSupprimer.id}`, { method: 'DELETE' });
			if (!reponse.ok) {
				// Exercice donné ou qui a des essais (409) : l'API dit quoi faire
				const lu: unknown = await reponse.json().catch(() => null);
				const message =
					typeof lu === 'object' && lu !== null && 'message' in lu && typeof lu.message === 'string'
						? lu.message
						: `Suppression impossible (${reponse.status})`;
				aSupprimer = null;
				throw new Error(message);
			}
			toaster.success('Exercice supprimé');
			aSupprimer = null;
			await invalidateAll();
		} catch (e) {
			toaster.error(e instanceof Error ? e.message : 'Suppression impossible');
		} finally {
			suppression = false;
		}
	}
</script>

<svelte:head>
	<title>Mes exercices Blocs – Chiphre</title>
</svelte:head>

<div class="mx-auto flex w-full max-w-3xl flex-col gap-4 px-4 py-6">
	<div class="flex flex-col gap-2">
		<BackLink href="/blocs/exercices" label="Retour aux exercices Blocs" />
		<div class="flex flex-wrap items-center justify-between gap-2">
			<h1 class="text-2xl font-bold">Mes exercices Blocs</h1>
			<Button href="/blocs/exercices/nouveau">
				<Plus class="size-4" aria-hidden="true" /> Nouvel exercice
			</Button>
		</div>
	</div>

	<nav aria-label="Mes exercices" class="flex gap-1 border-b border-border">
		{#each ONGLETS as onglet (onglet.href)}
			<a
				href={onglet.href}
				aria-current={onglet.archives === data.archives ? 'page' : undefined}
				class="-mb-px border-b-2 px-3 py-2 text-sm font-medium {onglet.archives === data.archives
					? 'border-primary text-foreground'
					: 'border-transparent text-muted-foreground hover:text-foreground'}"
			>
				{onglet.label}
			</a>
		{/each}
	</nav>

	{#if data.exercices.length === 0}
		<p class="rounded-lg border border-dashed border-border p-8 text-center text-muted-foreground">
			{data.archives ? 'Aucun exercice archivé.' : 'Tu n’as pas encore d’exercice Blocs.'}
		</p>
	{:else}
		<ul class="flex flex-col gap-2">
			{#each data.exercices as exercice (exercice.id)}
				<li
					class="flex flex-wrap items-center justify-between gap-2 rounded-md border border-border bg-card p-3"
				>
					<div class="flex min-w-0 flex-wrap items-center gap-2">
						<a href="/blocs/exercices/{exercice.id}" class="font-medium hover:underline">
							{exercice.title}
						</a>
						<Badge variant="outline">{LIBELLES_NIVEAUX[exercice.level]}</Badge>
						{#if !exercice.is_public}
							<Badge variant="secondary">Privé</Badge>
						{/if}
					</div>
					<div class="flex shrink-0 items-center gap-1">
						<Button
							variant="ghost"
							size="sm"
							href="/blocs/exercices/{exercice.id}"
							aria-label={`Ouvrir « ${exercice.title} »`}
							title="Ouvrir"
						>
							<ExternalLink class="size-4" aria-hidden="true" />
						</Button>
						{#if !data.archives}
							<Button
								variant="ghost"
								size="sm"
								href="/blocs/exercices/{exercice.id}/donner"
								aria-label={`Donner « ${exercice.title} » à une classe ou à un élève`}
								title="Donner"
							>
								<Send class="size-4" aria-hidden="true" />
							</Button>
						{/if}
						<Button
							variant="ghost"
							size="sm"
							href="/blocs/exercices/{exercice.id}/resultats"
							aria-label={`Résultats de « ${exercice.title} »`}
							title="Résultats"
						>
							<ChartColumn class="size-4" aria-hidden="true" />
						</Button>
						<Button
							variant="ghost"
							size="sm"
							onclick={() => copierLien(exercice.id)}
							aria-label={`Copier le lien de « ${exercice.title} »`}
							title="Copier le lien"
						>
							<Copy class="size-4" aria-hidden="true" />
						</Button>
						<Button
							variant="ghost"
							size="sm"
							href="/blocs/exercices/{exercice.id}/modifier"
							aria-label={`Modifier « ${exercice.title} »`}
							title="Modifier"
						>
							<Pencil class="size-4" aria-hidden="true" />
						</Button>
						<Button
							variant="ghost"
							size="sm"
							href="/blocs/exercices/nouveau?copie={exercice.id}"
							aria-label={`Copier l’exercice « ${exercice.title} »`}
							title="Faire une copie"
						>
							<CopyPlus class="size-4" aria-hidden="true" />
						</Button>
						<Button
							variant="ghost"
							size="sm"
							disabled={archivage !== null}
							onclick={() => archiver(exercice.id, !data.archives)}
							aria-label={data.archives
								? `Désarchiver « ${exercice.title} »`
								: `Archiver « ${exercice.title} »`}
							title={data.archives ? 'Désarchiver' : 'Archiver'}
						>
							{#if data.archives}
								<ArchiveRestore class="size-4" aria-hidden="true" />
							{:else}
								<Archive class="size-4" aria-hidden="true" />
							{/if}
						</Button>
						<Button
							variant="ghost"
							size="sm"
							class="text-destructive"
							onclick={() => (aSupprimer = { id: exercice.id, title: exercice.title })}
							aria-label={`Supprimer « ${exercice.title} »`}
							title="Supprimer"
						>
							<Trash2 class="size-4" aria-hidden="true" />
						</Button>
					</div>
				</li>
			{/each}
		</ul>
		{#if data.total > data.exercices.length}
			<p class="text-sm text-muted-foreground">
				{data.exercices.length} exercices montrés sur {data.total} (les plus récemment modifiés).
			</p>
		{/if}
	{/if}
</div>

{#if aSupprimer}
	<ConfirmDialog
		open={aSupprimer !== null}
		title="Supprimer cet exercice ?"
		description={`« ${aSupprimer.title} » sera supprimé, avec sa solution. Le lien partagé ne mènera plus nulle part.`}
		confirmLabel="Supprimer"
		cancelLabel="Annuler"
		variant="destructive"
		onConfirm={supprimer}
		onCancel={() => (aSupprimer = null)}
	/>
{/if}
