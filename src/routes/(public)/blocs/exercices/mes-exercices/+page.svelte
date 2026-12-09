<!--
  /blocs/exercices/mes-exercices — les exercices Blocs du prof (journal `blockly-playground`,
  PR 2c) : ouvrir, copier le lien, modifier, copier l'exercice, supprimer ; donner et résultats
  (PR 3b).
-->
<script lang="ts">
	import { invalidateAll } from '$app/navigation';
	import {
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

	async function copierLien(id: string): Promise<void> {
		try {
			await navigator.clipboard.writeText(`${window.location.origin}/blocs/exercices/${id}`);
			toaster.success('Lien copié');
		} catch {
			toaster.error('Impossible de copier le lien');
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

	{#if data.exercices.length === 0}
		<p class="rounded-lg border border-dashed border-border p-8 text-center text-muted-foreground">
			Tu n’as pas encore d’exercice Blocs.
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
						<Button
							variant="ghost"
							size="sm"
							href="/blocs/exercices/{exercice.id}/donner"
							aria-label={`Donner « ${exercice.title} » à une classe ou à un élève`}
							title="Donner"
						>
							<Send class="size-4" aria-hidden="true" />
						</Button>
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
