<script lang="ts">
	/**
	 * Notions d'un exercice (écart D41)
	 * =================================
	 *
	 * Le prof range son exercice sur une ou plusieurs notions de l'arbre, dont
	 * une principale (la première ajoutée, puis celle qu'il choisit). Chaque geste
	 * est enregistré aussitôt par `/api/exercises/[id]/notions`, puis la page est
	 * relue : les points du programme cochables suivent les notions. Sans notion,
	 * l'exercice reste hors programme.
	 */
	import { Star, X } from '@lucide/svelte';
	import { refreshAll } from '$app/navigation';
	import { Button } from '#lib/components/ui/button/index.ts';
	import ClassificationNodePicker from '#lib/components/questions/ClassificationNodePicker.svelte';
	import type { TreeNode } from '#lib/questions/classification-tree.ts';
	import type { ExerciseNotionView } from '#lib/types/exercise-notion-view.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { lore } from '#lib/config/lore.ts';

	// ============================================================================
	// Props
	// ============================================================================

	interface Props {
		exerciseId: string;
		/** Nœuds non archivés de l'arbre */
		nodes: TreeNode[];
		/** Notions de l'exercice, la principale d'abord */
		notions: ExerciseNotionView[];
	}

	let { exerciseId, nodes, notions }: Props = $props();

	// ============================================================================
	// État
	// ============================================================================

	/** La notion choisie, à ajouter */
	let picked = $state<string | null>(null);
	let busy = $state(false);

	const canAdd = $derived(picked !== null && !notions.some((n) => n.node_id === picked));

	// ============================================================================
	// Fonctions
	// ============================================================================

	/** Message `{ error }` d'une réponse d'erreur de l'API, s'il y en a un. */
	function errorOf(body: unknown): string | null {
		if (typeof body !== 'object' || body === null || !('error' in body)) return null;
		return typeof body.error === 'string' ? body.error : null;
	}

	async function send(method: 'POST' | 'PATCH' | 'DELETE', nodeId: string): Promise<boolean> {
		const base = `/api/exercises/${exerciseId}/notions`;
		const url = method === 'DELETE' ? `${base}?node_id=${nodeId}` : base;
		busy = true;
		try {
			const res = await fetch(url, {
				method,
				headers: method === 'DELETE' ? undefined : { 'Content-Type': 'application/json' },
				body: method === 'DELETE' ? undefined : JSON.stringify({ node_id: nodeId })
			});
			if (!res.ok) {
				const body: unknown = await res.json().catch(() => null);
				toaster.error(errorOf(body) ?? 'Le rangement n’a pas pu être enregistré');
				return false;
			}
			await refreshAll();
			return true;
		} catch {
			toaster.error('Erreur réseau');
			return false;
		} finally {
			busy = false;
		}
	}

	async function add() {
		if (!picked || !canAdd) return;
		if (await send('POST', picked)) picked = null;
	}
</script>

<div class="space-y-3">
	{#if notions.length > 0}
		<ul class="flex flex-wrap gap-1.5">
			{#each notions as notion (notion.node_id)}
				<li
					class="flex items-center gap-1 rounded-full border py-0.5 pr-1 pl-2.5 text-sm {notion.is_primary
						? 'border-primary/50 bg-primary/10'
						: 'bg-muted/40'}"
				>
					{#if notion.is_primary}
						<Star class="h-3.5 w-3.5 fill-current text-primary" aria-hidden="true" />
						<span class="sr-only">Notion principale :</span>
					{/if}
					<span>{notion.label}</span>
					{#if !notion.is_primary}
						<button
							type="button"
							class="rounded-full p-0.5 text-muted-foreground hover:bg-muted hover:text-foreground"
							aria-label="Rendre principale : {notion.label}"
							title="Rendre principale"
							onclick={() => send('PATCH', notion.node_id)}
							disabled={busy}
						>
							<Star class="h-3.5 w-3.5" />
						</button>
					{/if}
					<button
						type="button"
						class="rounded-full p-0.5 text-muted-foreground hover:bg-muted hover:text-foreground"
						aria-label="Retirer {notion.label}"
						title="Retirer"
						onclick={() => send('DELETE', notion.node_id)}
						disabled={busy}
					>
						<X class="h-3.5 w-3.5" />
					</button>
				</li>
			{/each}
		</ul>
	{:else}
		<p class="text-sm text-muted-foreground">
			Aucune notion : cette {lore.learning.exercise} est hors programme.
		</p>
	{/if}

	<ClassificationNodePicker {nodes} bind:value={picked} disabled={busy} />
	<Button type="button" size="sm" variant="outline" onclick={add} disabled={busy || !canAdd}>
		Ajouter la notion
	</Button>
</div>
