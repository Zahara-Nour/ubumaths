<!--
@component
Navigation de la page Documentation : champ de recherche (titre, chemin et texte des docs) et
rubriques repliables. Affichée à gauche sur grand écran, dans le panneau « Sommaire » au téléphone.
-->
<script lang="ts">
	import { SvelteMap } from 'svelte/reactivity';
	import { goto } from '$app/navigation';
	import { lore } from '#lib/config/lore.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import type { DocCategory } from '#lib/server/docs-scanner.ts';

	// Constantes

	const DOCS_BASE_URL = '/dashboard/admin/docs';
	/** Rubriques ouvertes d'arrivée : les deux de travail. */
	const OPEN_BY_DEFAULT = ['systeme', 'pratiques'];

	// Variables

	let {
		categories,
		currentPath,
		initialQuery,
		onnavigate
	}: {
		categories: DocCategory[];
		currentPath: string | null;
		initialQuery: string;
		/** Appelé avant d'aller ailleurs (le panneau du téléphone se ferme d'abord). */
		onnavigate?: () => void;
	} = $props();

	// svelte-ignore state_referenced_locally
	let searchQuery = $state(initialQuery);
	/** Rubriques ouvertes ou fermées à la main ; les autres suivent `isOpenByDefault`. */
	const toggled = new SvelteMap<string, boolean>();

	const currentCategory = $derived(currentPath?.split('/')[0] ?? null);

	// Functions

	function isOpen(categoryPath: string): boolean {
		return (
			toggled.get(categoryPath) ??
			(OPEN_BY_DEFAULT.includes(categoryPath) || categoryPath === currentCategory)
		);
	}

	function toggleCategory(categoryPath: string) {
		toggled.set(categoryPath, !isOpen(categoryPath));
	}

	function handleSearch(event: SubmitEvent) {
		event.preventDefault();
		const query = searchQuery.trim();
		onnavigate?.();
		goto(query ? `${DOCS_BASE_URL}?q=${encodeURIComponent(query)}` : DOCS_BASE_URL);
	}

	function docUrl(categoryPath: string, docPath: string): string {
		return `${DOCS_BASE_URL}/${categoryPath}/${docPath.replace(/\.md$/, '')}`;
	}
</script>

<div class="space-y-4">
	<form class="flex gap-2" role="search" onsubmit={handleSearch}>
		<Input
			type="search"
			placeholder="Chercher dans les docs…"
			aria-label="Chercher dans les docs"
			maxlength={100}
			bind:value={searchQuery}
			class="flex-1"
		/>
		<Button type="submit">{lore.actions.search}</Button>
	</form>

	<nav class="space-y-1" aria-label="Docs">
		{#each categories as category (category.path)}
			<div>
				<button
					type="button"
					onclick={() => toggleCategory(category.path)}
					aria-expanded={isOpen(category.path)}
					class="flex w-full items-center justify-between rounded-md p-2 text-left hover:bg-accent"
				>
					<span class="flex items-center gap-2">
						<span>{category.icon}</span>
						<span class="font-medium">{category.name}</span>
					</span>
					<span class="text-sm text-muted-foreground">
						{isOpen(category.path) ? '▼' : '▶'}
					</span>
				</button>

				{#if isOpen(category.path)}
					<div class="mt-1 ml-4 space-y-0.5">
						{#each category.docs as doc (doc.path)}
							{@const depth = (doc.path.match(/\//g) ?? []).length}
							{@const isCurrent = currentPath === `${category.path}/${doc.path}`}
							<a
								href={docUrl(category.path, doc.path)}
								style="padding-left: {depth * 0.75 + 0.5}rem"
								aria-current={isCurrent ? 'page' : undefined}
								onclick={() => onnavigate?.()}
								class="block rounded-md px-2 py-1.5 text-sm transition-colors hover:bg-accent {isCurrent
									? 'bg-accent font-medium text-foreground'
									: 'text-muted-foreground hover:text-foreground'}"
							>
								{doc.title}
							</a>
						{/each}
					</div>
				{/if}
			</div>
		{/each}
	</nav>
</div>
