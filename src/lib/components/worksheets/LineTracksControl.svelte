<!--
	LineTracksControl
	=================

	La pastille d'un exercice dans la liste de la fiche (ADR 0050, Q25) : « Toutes », ou « Réservé
	à : Autonomes ». Rendue seulement quand la fiche a une déclinaison nommée (la page n'en fournit
	pas sinon). Un clic ouvre une case par déclinaison, Principale comprise : les cases cochées sont
	les déclinaisons qui contiennent l'exercice.

	Enregistré à la fermeture du menu, si les cases ont changé. Un refus (aucune case, « + » en tête,
	version distribuée) est dit, et la page se recharge (`onchanged`) : l'état affiché est celui de
	la base. Lecture seule (`disabled`) : la pastille, sans menu.
-->
<script lang="ts">
	import * as Popover from '#lib/components/ui/popover/index.ts';
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { worksheetApiUrl } from '#lib/worksheets/worksheet-version-url.ts';
	import {
		lineTrackBadge,
		lineTrackIds,
		trackDisplayName,
		type WorksheetTracksView
	} from '#lib/worksheets/worksheet-tracks.ts';

	// Types
	interface Props {
		worksheetId: string;
		/** La version de la fiche visée par les écritures (ADR 0050) ; absente : la dernière */
		worksheetVersionId?: string | null;
		lineId: string;
		view: WorksheetTracksView;
		/** Contenu figé (version distribuée) : la pastille se lit, ne se change pas */
		disabled?: boolean;
		onchanged?: () => void | Promise<void>;
	}

	// Props
	let {
		worksheetId,
		worksheetVersionId = null,
		lineId,
		view,
		disabled = false,
		onchanged
	}: Props = $props();

	// Variables
	let open = $state(false);
	let saving = $state(false);
	/** Les cases cochées pendant que le menu est ouvert */
	let checked = $state<string[]>([]);

	let badge = $derived(lineTrackBadge(view, lineId));
	let reserved = $derived(badge !== 'Toutes');

	// Functions
	function sameTracks(a: readonly string[], b: readonly string[]): boolean {
		return a.length === b.length && a.every((id) => b.includes(id));
	}

	function toggle(trackId: string, value: boolean) {
		checked = value ? [...checked, trackId] : checked.filter((id) => id !== trackId);
	}

	// Enregistré à la fermeture du menu. Si la ligne disparaît menu ouvert (une autre pastille
	// recharge la page), les cases changées sont perdues : cas rare, la pastille montre l'état réel.
	function handleOpenChange(value: boolean) {
		if (value) {
			checked = lineTrackIds(view, lineId);
			return;
		}
		if (!sameTracks(checked, lineTrackIds(view, lineId))) void save([...checked]);
	}

	async function save(trackIds: string[]) {
		saving = true;
		try {
			const response = await fetch(
				worksheetApiUrl(
					`/api/worksheets/${worksheetId}/exercises/${lineId}/tracks`,
					worksheetVersionId
				),
				{
					method: 'PUT',
					headers: { 'Content-Type': 'application/json' },
					body: JSON.stringify({ track_ids: trackIds })
				}
			);
			if (!response.ok) {
				const body = await response.json().catch(() => ({}));
				throw new Error(body.message || 'Impossible de changer les déclinaisons');
			}
		} catch (err) {
			toaster.error(err instanceof Error ? err.message : 'Impossible de changer les déclinaisons');
		} finally {
			await onchanged?.();
			saving = false;
		}
	}
</script>

{#if disabled}
	<span
		class="inline-flex items-center rounded-full border px-2 py-0.5 text-xs {reserved
			? 'border-primary/40 text-primary'
			: 'text-muted-foreground'}"
	>
		{badge}
	</span>
{:else}
	<Popover.Root bind:open onOpenChange={handleOpenChange}>
		<Popover.Trigger>
			{#snippet child({ props })}
				<button
					{...props}
					type="button"
					disabled={saving}
					class="inline-flex items-center rounded-full border px-2 py-0.5 text-xs hover:bg-muted disabled:opacity-50 {reserved
						? 'border-primary/40 text-primary'
						: 'text-muted-foreground'}"
					title="Déclinaisons qui contiennent cet exercice"
				>
					{badge}
				</button>
			{/snippet}
		</Popover.Trigger>
		<Popover.Content class="w-64 space-y-2">
			<p class="text-sm font-medium">Dans les déclinaisons</p>
			{#each view.tracks as track (track.id)}
				<MyCheckbox
					checked={checked.includes(track.id)}
					label={trackDisplayName(track)}
					onchange={(value) => toggle(track.id, value)}
				/>
			{/each}
			{#if checked.length === 0}
				<p class="text-xs text-destructive">
					Cochez au moins une déclinaison, ou retirez l’exercice de la fiche.
				</p>
			{/if}
		</Popover.Content>
	</Popover.Root>
{/if}
