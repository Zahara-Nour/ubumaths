<script lang="ts">
	/**
	 * Filtre « Notion » de la banque d'exercices (ADR 0058 point 9)
	 * =============================================================
	 *
	 * Un champ de recherche par mot propose les nœuds de l'arbre avec leur chemin ;
	 * l'arbre se parcourt aussi en cascade. Chaque nœud choisi inclut sa descendance ;
	 * plusieurs nœuds = ET (la recherche se fait en base).
	 */
	import { X } from '@lucide/svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import ClassificationNodePicker from '#lib/components/questions/ClassificationNodePicker.svelte';
	import { indexNodes, nodePathLabel, type TreeNode } from '#lib/questions/classification-tree.ts';
	import { searchNodes } from '#lib/exercises/filters.ts';

	// ============================================================================
	// Props
	// ============================================================================

	interface Props {
		/** Nœuds non archivés de l'arbre */
		nodes: TreeNode[];
		/** Nœuds choisis */
		value?: string[];
		id?: string;
	}

	let { nodes, value = $bindable([]), id = 'node-filter' }: Props = $props();

	// ============================================================================
	// État
	// ============================================================================

	let query = $state('');
	let browsing = $state(false);
	/** Nœud choisi dans la cascade, à ajouter */
	let picked = $state<string | null>(null);

	const nodesById = $derived(indexNodes(nodes));
	const suggestions = $derived(
		searchNodes(nodes, query).filter((suggestion) => !value.includes(suggestion.id))
	);

	// ============================================================================
	// Fonctions
	// ============================================================================

	function add(nodeId: string) {
		if (!value.includes(nodeId)) value = [...value, nodeId];
		query = '';
	}

	function remove(nodeId: string) {
		value = value.filter((idInList) => idInList !== nodeId);
	}

	function addPicked() {
		if (picked) add(picked);
		picked = null;
	}
</script>

<div class="space-y-2">
	{#if value.length > 0}
		<ul class="flex flex-wrap gap-2" aria-label="Notions choisies">
			{#each value as nodeId (nodeId)}
				<li class="flex items-center gap-1 rounded-md border px-2 py-1 text-sm">
					<span>{nodePathLabel(nodeId, nodesById) ?? 'Notion inconnue'}</span>
					<button
						type="button"
						class="text-muted-foreground hover:text-foreground"
						aria-label="Retirer {nodePathLabel(nodeId, nodesById) ?? 'cette notion'}"
						onclick={() => remove(nodeId)}
					>
						<X class="h-3 w-3" />
					</button>
				</li>
			{/each}
		</ul>
	{/if}

	<Input
		{id}
		type="search"
		placeholder="Chercher une notion…"
		autocomplete="off"
		bind:value={query}
		onkeydown={(event) => {
			// Entrée ajoute la première proposition au lieu d'envoyer le formulaire
			if (event.key === 'Enter' && suggestions.length > 0) {
				event.preventDefault();
				add(suggestions[0].id);
			}
		}}
	/>

	{#if query.trim() !== ''}
		{#if suggestions.length > 0}
			<ul class="max-h-60 overflow-y-auto rounded-md border" aria-label="Notions proposées">
				{#each suggestions as suggestion (suggestion.id)}
					<li>
						<button
							type="button"
							class="w-full px-3 py-1.5 text-left text-sm hover:bg-muted"
							onclick={() => add(suggestion.id)}
						>
							{suggestion.path}
						</button>
					</li>
				{/each}
			</ul>
		{:else}
			<p class="text-sm text-muted-foreground">Aucune notion ne contient ces mots.</p>
		{/if}
	{/if}

	<button
		type="button"
		class="text-sm text-muted-foreground underline-offset-2 hover:underline"
		aria-expanded={browsing}
		onclick={() => (browsing = !browsing)}
	>
		{browsing ? 'Fermer l’arbre' : 'Parcourir l’arbre'}
	</button>

	{#if browsing}
		<div class="flex flex-wrap items-end gap-2">
			<ClassificationNodePicker {nodes} bind:value={picked} />
			<Button type="button" variant="outline" disabled={picked === null} onclick={addPicked}>
				Ajouter
			</Button>
		</div>
	{/if}
</div>
