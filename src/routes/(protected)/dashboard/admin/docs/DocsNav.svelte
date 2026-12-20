<!--
@component
Navigation de la page Documentation : champ de recherche (titre, chemin et texte des docs) et
rubriques repliables (celles de l'accueil, `rubrique:` des docs). Affichée à gauche sur grand
écran, dans le panneau « Sommaire » au téléphone. Seule la rubrique de la doc ouverte est dépliée.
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

	/** La rubrique de la doc ouverte (dépliée d'arrivée). */
	const currentCategory = $derived(
		categories.find((category) => category.docs.some((doc) => doc.key === currentPath))?.slug ??
			null
	);

	// Functions

	function isOpen(slug: string): boolean {
		return toggled.get(slug) ?? slug === currentCategory;
	}

	function toggleCategory(slug: string) {
		toggled.set(slug, !isOpen(slug));
	}

	function handleSearch(event: SubmitEvent) {
		event.preventDefault();
		const query = searchQuery.trim();
		onnavigate?.();
		goto(query ? `${DOCS_BASE_URL}?q=${encodeURIComponent(query)}` : DOCS_BASE_URL);
	}

	function docUrl(key: string): string {
		return `${DOCS_BASE_URL}/${key.replace(/\.md$/, '')}`;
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
		<a
			href={DOCS_BASE_URL}
			onclick={() => onnavigate?.()}
			class="block rounded-md p-2 text-sm font-medium hover:bg-accent"
			>Accueil de la documentation</a
		>
		{#each categories as category (category.slug)}
			<div>
				<button
					type="button"
					onclick={() => toggleCategory(category.slug)}
					aria-expanded={isOpen(category.slug)}
					class="flex w-full items-center justify-between rounded-md p-2 text-left hover:bg-accent"
				>
					<span class="flex items-center gap-2">
						<span>{category.icon}</span>
						<span class="font-medium">{category.name}</span>
					</span>
					<span class="text-sm text-muted-foreground">
						{isOpen(category.slug) ? '▼' : '▶'}
					</span>
				</button>

				{#if isOpen(category.slug)}
					<div class="mt-1 ml-4 space-y-0.5">
						{#each category.docs as doc (doc.key)}
							{@const isCurrent = currentPath === doc.key}
							<a
								href={docUrl(doc.key)}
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
