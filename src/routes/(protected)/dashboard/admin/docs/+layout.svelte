<script lang="ts">
	import 'highlight.js/styles/github-dark.css';
	import type { Snippet } from 'svelte';
	import { SvelteMap } from 'svelte/reactivity';
	import { goto } from '$app/navigation';
	import { page } from '$app/state';
	import { lore } from '#lib/config/lore.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import type { LayoutData } from './$types';

	// Constantes

	const DOCS_BASE_URL = '/dashboard/admin/docs';
	/** Rubriques ouvertes d'arrivée : les deux de travail. */
	const OPEN_BY_DEFAULT = ['systeme', 'pratiques'];

	// Variables

	let { data, children }: { data: LayoutData; children: Snippet } = $props();

	// svelte-ignore state_referenced_locally
	let searchQuery = $state(data.searchQuery ?? '');
	/** Rubriques ouvertes ou fermées à la main ; les autres suivent `isOpenByDefault`. */
	const toggled = new SvelteMap<string, boolean>();

	const currentPath = $derived(
		typeof page.data.currentPath === 'string' ? page.data.currentPath : null
	);
	const currentCategory = $derived(currentPath?.split('/')[0] ?? null);

	// Functions

	function isOpenByDefault(categoryPath: string): boolean {
		// Une recherche ouvre toutes les rubriques qui ont un résultat
		if (data.searchQuery) return true;
		return OPEN_BY_DEFAULT.includes(categoryPath) || categoryPath === currentCategory;
	}

	function isOpen(categoryPath: string): boolean {
		return toggled.get(categoryPath) ?? isOpenByDefault(categoryPath);
	}

	function toggleCategory(categoryPath: string) {
		toggled.set(categoryPath, !isOpen(categoryPath));
	}

	function handleSearch() {
		const query = searchQuery.trim();
		goto(query ? `${DOCS_BASE_URL}?q=${encodeURIComponent(query)}` : DOCS_BASE_URL);
	}

	function docUrl(categoryPath: string, docPath: string): string {
		return `${DOCS_BASE_URL}/${categoryPath}/${docPath.replace(/\.md$/, '')}`;
	}
</script>

<div class="container mx-auto p-6">
	<div class="grid grid-cols-1 gap-6 lg:grid-cols-[18rem_minmax(0,1fr)]">
		<aside>
			<div class="space-y-4 lg:sticky lg:top-6 lg:max-h-[calc(100vh-3rem)] lg:overflow-y-auto">
				<div class="flex gap-2">
					<Input
						type="search"
						placeholder="Titre ou chemin…"
						maxlength={100}
						bind:value={searchQuery}
						onkeydown={(e) => e.key === 'Enter' && handleSearch()}
						class="flex-1"
					/>
					<Button onclick={handleSearch}>{lore.actions.search}</Button>
				</div>

				<nav class="space-y-1" aria-label="Docs">
					{#each data.categories as category (category.path)}
						<div>
							<button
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
		</aside>

		<main class="min-w-0">
			<div class="rounded-lg border bg-card p-6 md:p-8">
				{@render children()}
			</div>
		</main>
	</div>
</div>

<style>
	/* Texte des docs : classe `doc-prose` posée par les pages */
	:global(.doc-prose) {
		--tw-prose-body: var(--color-foreground);
		--tw-prose-headings: var(--color-foreground);
		--tw-prose-links: var(--color-primary);
		--tw-prose-bold: var(--color-foreground);
		--tw-prose-code: var(--color-foreground);
		--tw-prose-th-borders: var(--color-border);
		--tw-prose-td-borders: var(--color-border);
	}

	/* Le style `prose` entoure le code d'accents graves et les citations de guillemets */
	:global(.doc-prose code::before),
	:global(.doc-prose code::after),
	:global(.doc-prose blockquote p::before),
	:global(.doc-prose blockquote p::after) {
		content: none;
	}

	:global(.doc-prose :not(pre) > code) {
		background-color: var(--color-muted);
		padding: 0.1rem 0.3rem;
		border-radius: 0.25rem;
		font-size: 0.875em;
		font-weight: 500;
	}

	:global(.doc-prose pre) {
		padding: 0;
		border: 1px solid var(--color-border);
		border-radius: 0.5rem;
		overflow-x: auto;
	}

	:global(.doc-prose pre code.hljs) {
		display: block;
		padding: 1rem;
	}

	:global(.doc-prose a) {
		color: var(--color-primary);
		text-decoration: none;
		overflow-wrap: anywhere;
	}

	:global(.doc-prose a:hover) {
		text-decoration: underline;
	}

	:global(.doc-prose table) {
		display: block;
		overflow-x: auto;
		border-collapse: collapse;
		margin: 1rem 0;
	}

	:global(.doc-prose th),
	:global(.doc-prose td) {
		border: 1px solid var(--color-border);
		padding: 0.5rem;
		text-align: left;
	}

	:global(.doc-prose th) {
		background-color: var(--color-muted);
		font-weight: 600;
	}

	:global(.doc-prose blockquote) {
		border-left: 4px solid var(--color-primary);
		padding-left: 1rem;
		font-style: normal;
		color: var(--color-muted-foreground);
	}
</style>
