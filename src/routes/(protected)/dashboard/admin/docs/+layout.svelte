<script lang="ts">
	import 'highlight.js/styles/github-dark.css';
	import type { Snippet } from 'svelte';
	import { page } from '$app/state';
	import { Button } from '#lib/components/ui/button/index.ts';
	import * as Sheet from '#lib/components/ui/sheet/index.ts';
	import DocsNav from './DocsNav.svelte';
	import type { LayoutData } from './$types';

	// Variables

	let { data, children }: { data: LayoutData; children: Snippet } = $props();

	/** Panneau « Sommaire » du téléphone (Q4 du 2026-12-08 : le texte d'abord). */
	let navOpen = $state(false);

	const currentPath = $derived(
		typeof page.data.currentPath === 'string' ? page.data.currentPath : null
	);
	const searchQuery = $derived(page.url.searchParams.get('q') ?? '');
</script>

{#snippet docsNav(onnavigate?: () => void)}
	{#key searchQuery}
		<DocsNav categories={data.categories} {currentPath} initialQuery={searchQuery} {onnavigate} />
	{/key}
{/snippet}

<div class="container mx-auto p-4 md:p-6">
	<div class="grid grid-cols-1 gap-6 lg:grid-cols-[18rem_minmax(0,1fr)]">
		<aside class="hidden lg:block">
			<div class="lg:sticky lg:top-6 lg:max-h-[calc(100vh-3rem)] lg:overflow-y-auto">
				{@render docsNav()}
			</div>
		</aside>

		<main class="min-w-0">
			<!-- Téléphone et tablette : le texte d'abord, la navigation par-dessus à la demande -->
			<div class="sticky top-2 z-30 mb-3 lg:hidden">
				<Button
					variant="outline"
					size="sm"
					onclick={() => (navOpen = true)}
					class="bg-background shadow-sm"
					aria-haspopup="dialog"
				>
					☰ Sommaire
				</Button>
			</div>
			<div class="rounded-lg border bg-card p-4 md:p-8">
				{@render children()}
			</div>
		</main>
	</div>
</div>

<Sheet.Root bind:open={navOpen}>
	<Sheet.Content side="left" class="w-[85vw] max-w-sm overflow-y-auto">
		<Sheet.Header>
			<Sheet.Title>Sommaire</Sheet.Title>
		</Sheet.Header>
		<div class="px-4 pb-6">
			<!-- Fermé AVANT la navigation : sinon il rend, en se fermant, la position de défilement d'avant -->
			{@render docsNav(() => (navOpen = false))}
		</div>
	</Sheet.Content>
</Sheet.Root>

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

	/* Captures d'écran : entières, sans dépasser l'écran (format téléphone compris) */
	:global(.doc-prose img) {
		max-width: 100%;
		max-height: 36rem;
		width: auto;
		height: auto;
		border: 1px solid var(--color-border);
		border-radius: 0.5rem;
	}

	:global(.doc-prose blockquote) {
		border-left: 4px solid var(--color-primary);
		padding-left: 1rem;
		font-style: normal;
		color: var(--color-muted-foreground);
	}
</style>
