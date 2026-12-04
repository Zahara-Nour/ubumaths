<!--
	WorksheetTracksCard
	===================

	Les déclinaisons d'une fiche (ADR 0050, Q24), sous la barre des versions : un bouton « Ajouter
	une déclinaison » tant qu'il n'y en a pas, puis une carte « Déclinaisons » : la Principale, les
	déclinaisons nommées (renommer, supprimer) et les affectations qui les désignent.

	Une déclinaison appartient à la fiche (B7) : elle s'ajoute, se renomme et se supprime à tout
	moment, fiche publiée comprise ; la base refuse de supprimer une déclinaison désignée par une
	affectation (le refus les nomme) ou seule à contenir un exercice. Après chaque geste, refus
	compris, la page se recharge (`onchanged`).
-->
<script lang="ts">
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import ConfirmDialog from '#lib/components/ui/confirm-dialog/ConfirmDialog.svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import {
		hasNamedTracks,
		trackDisplayName,
		type WorksheetTrackSummary,
		type WorksheetTracksView
	} from '#lib/worksheets/worksheet-tracks.ts';
	import { Check, Pencil, Plus, Split, Trash2, X } from '@lucide/svelte';

	// Types
	interface Props {
		worksheetId: string;
		view: WorksheetTracksView;
		/** Fiche archivée : les déclinaisons se lisent, ne se changent pas */
		disabled?: boolean;
		onchanged?: () => void | Promise<void>;
	}

	// Constantes
	const NAME_MAX = 60;

	// Props
	let { worksheetId, view, disabled = false, onchanged }: Props = $props();

	// Variables
	let adding = $state(false);
	let newName = $state('');
	let renamingId = $state<string | null>(null);
	let renameValue = $state('');
	let saving = $state(false);
	let pendingDelete = $state<WorksheetTrackSummary | null>(null);
	let confirmOpen = $state(false);

	let named = $derived(hasNamedTracks(view));

	// Functions
	async function send(url: string, method: string, body?: unknown): Promise<boolean> {
		saving = true;
		try {
			const response = await fetch(url, {
				method,
				headers: body ? { 'Content-Type': 'application/json' } : undefined,
				body: body ? JSON.stringify(body) : undefined
			});
			if (!response.ok) {
				const payload = await response.json().catch(() => ({}));
				throw new Error(payload.message || 'Action impossible');
			}
			return true;
		} catch (err) {
			toaster.error(err instanceof Error ? err.message : 'Action impossible');
			return false;
		} finally {
			await onchanged?.();
			saving = false;
		}
	}

	async function add() {
		const name = newName.trim();
		if (!name) return;
		if (await send(`/api/worksheets/${worksheetId}/tracks`, 'POST', { name })) {
			toaster.success(`Déclinaison « ${name} » ajoutée : elle contient tous les exercices`);
			newName = '';
			adding = false;
		}
	}

	function startRename(track: WorksheetTrackSummary) {
		renamingId = track.id;
		renameValue = track.name ?? '';
	}

	async function rename() {
		const id = renamingId;
		const name = renameValue.trim();
		if (!id || !name) return;
		if (await send(`/api/worksheets/${worksheetId}/tracks/${id}`, 'PATCH', { name })) {
			renamingId = null;
		}
	}

	function askDelete(track: WorksheetTrackSummary) {
		pendingDelete = track;
		confirmOpen = true;
	}

	async function confirmDelete() {
		const track = pendingDelete;
		pendingDelete = null;
		confirmOpen = false;
		if (!track) return;
		if (await send(`/api/worksheets/${worksheetId}/tracks/${track.id}`, 'DELETE')) {
			toaster.success(`Déclinaison « ${trackDisplayName(track)} » supprimée`);
		}
	}

	function onKeydown(event: KeyboardEvent, submit: () => void, cancel: () => void) {
		if (event.key === 'Enter') {
			event.preventDefault();
			submit();
		}
		if (event.key === 'Escape') cancel();
	}
</script>

{#snippet addForm()}
	{#if adding}
		<div class="flex flex-wrap items-center gap-2">
			<Input
				class="h-8 w-56"
				placeholder="Autonomes, Soutien…"
				maxlength={NAME_MAX}
				bind:value={newName}
				aria-label="Nom de la déclinaison"
				onkeydown={(e) => onKeydown(e, add, () => (adding = false))}
			/>
			<Button size="sm" disabled={saving || !newName.trim()} onclick={add}>Ajouter</Button>
			<Button size="sm" variant="ghost" onclick={() => (adding = false)}>Annuler</Button>
		</div>
	{:else}
		<Button variant="outline" size="sm" {disabled} onclick={() => (adding = true)}>
			<Plus class="mr-1 h-4 w-4" />
			Ajouter une déclinaison
		</Button>
	{/if}
{/snippet}

{#if !named}
	{@render addForm()}
{:else}
	<Card.Root>
		<Card.Header class="pb-2">
			<Card.Title class="flex items-center gap-2 text-base">
				<Split class="h-4 w-4" />
				Déclinaisons
			</Card.Title>
			<Card.Description>
				Une déclinaison contient tous les exercices, sauf ceux réservés à d’autres. Son nom n’est
				jamais montré aux élèves.
			</Card.Description>
		</Card.Header>
		<Card.Content class="space-y-2">
			<ul class="space-y-1">
				{#each view.tracks as track (track.id)}
					<li class="flex flex-wrap items-center gap-2 rounded-md border p-2">
						{#if renamingId === track.id}
							<Input
								class="h-8 w-56"
								maxlength={NAME_MAX}
								bind:value={renameValue}
								aria-label="Nouveau nom de la déclinaison"
								onkeydown={(e) => onKeydown(e, rename, () => (renamingId = null))}
							/>
							<Button
								variant="ghost"
								size="icon"
								class="h-7 w-7"
								disabled={saving || !renameValue.trim()}
								onclick={rename}
								aria-label="Enregistrer le nom"
							>
								<Check class="h-4 w-4" />
							</Button>
							<Button
								variant="ghost"
								size="icon"
								class="h-7 w-7"
								onclick={() => (renamingId = null)}
								aria-label="Annuler"
							>
								<X class="h-4 w-4" />
							</Button>
						{:else}
							<span class="font-medium">{trackDisplayName(track)}</span>
						{/if}
						<span class="flex-1 text-xs text-muted-foreground">
							{track.assignments.length > 0
								? `Distribuée à : ${track.assignments.join(' ; ')}`
								: 'Pas encore distribuée'}
						</span>
						{#if !track.is_main && !disabled && renamingId !== track.id}
							<Button
								variant="ghost"
								size="icon"
								class="h-7 w-7"
								onclick={() => startRename(track)}
								aria-label="Renommer « {trackDisplayName(track)} »"
								title="Renommer"
							>
								<Pencil class="h-3.5 w-3.5" />
							</Button>
							<Button
								variant="ghost"
								size="icon"
								class="h-7 w-7 text-destructive"
								disabled={saving}
								onclick={() => askDelete(track)}
								aria-label="Supprimer « {trackDisplayName(track)} »"
								title="Supprimer"
							>
								<Trash2 class="h-3.5 w-3.5" />
							</Button>
						{/if}
					</li>
				{/each}
			</ul>
			{#if !disabled}
				{@render addForm()}
			{/if}
		</Card.Content>
	</Card.Root>
{/if}

<ConfirmDialog
	bind:open={confirmOpen}
	title="Supprimer la déclinaison « {pendingDelete ? trackDisplayName(pendingDelete) : ''} » ?"
	description="Les exercices qui lui étaient réservés en sortent ; un exercice qui n’est que dans elle empêche la suppression."
	confirmLabel="Supprimer"
	variant="destructive"
	onConfirm={confirmDelete}
	onCancel={() => (pendingDelete = null)}
/>
