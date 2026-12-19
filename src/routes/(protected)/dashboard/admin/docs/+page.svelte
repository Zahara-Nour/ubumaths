<script lang="ts">
	import DocArticle from './DocArticle.svelte';

	// Constantes

	const DOCS_BASE_URL = '/dashboard/admin/docs';

	// Variables

	let { data } = $props();

	const shown = $derived(data.kind === 'recherche' ? data.search.results.length : 0);
	const total = $derived(data.kind === 'recherche' ? data.search.total : 0);
</script>

<svelte:head>
	<title>Documentation - Admin | Chiphre</title>
</svelte:head>

{#if data.kind === 'recherche'}
	<h1 class="text-3xl font-bold">Recherche</h1>
	<div class="mt-3 flex flex-wrap items-center gap-x-3 gap-y-1 text-sm text-muted-foreground">
		<p>
			« <strong class="text-foreground">{data.searchQuery}</strong> » :
			{#if total === 0}
				aucune doc ne contient ce texte.
			{:else}
				{total} doc{total > 1 ? 's' : ''}{#if shown < total}, les {shown} premières{/if}.
			{/if}
		</p>
		<a href={DOCS_BASE_URL} class="text-primary hover:underline">Effacer</a>
	</div>

	<ol class="mt-6 space-y-4">
		{#each data.search.results as result (result.key)}
			<li>
				<a
					href="{DOCS_BASE_URL}/{result.key.replace(/\.md$/, '')}"
					class="font-medium text-primary hover:underline"
				>
					{result.title}
				</a>
				<p class="text-xs break-all text-muted-foreground">{result.key}</p>
				{#if result.excerpt}
					<p class="mt-1 text-sm text-muted-foreground">
						{result.excerpt.before}<mark class="rounded-sm bg-primary/15 px-0.5 text-foreground"
							>{result.excerpt.match}</mark
						>{result.excerpt.after}
					</p>
					{#if result.hits > 1}
						<p class="text-xs text-muted-foreground">{result.hits} passages</p>
					{/if}
				{/if}
			</li>
		{/each}
	</ol>
{:else}
	<DocArticle doc={data.doc} />
{/if}
