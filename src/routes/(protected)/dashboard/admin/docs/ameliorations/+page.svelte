<script lang="ts">
	import BackLink from '#lib/components/navigation/BackLink.svelte';

	// Constantes

	const DOCS_BASE_URL = '/dashboard/admin/docs';

	// Variables

	let { data } = $props();

	const docCount = $derived(
		data.improvements.reduce((sum, category) => sum + category.docs.length, 0)
	);
</script>

<svelte:head>
	<title>Ce qu’on pourrait améliorer - Documentation | Chiphre</title>
</svelte:head>

<BackLink href={DOCS_BASE_URL} label="Retour à la documentation" class="mb-4" />

<h1 class="text-3xl font-bold">Ce qu’on pourrait améliorer</h1>
<p class="mt-2 text-sm text-muted-foreground">
	{#if docCount === 0}
		Aucune doc n’a de liste « Ce qu’on pourrait améliorer ».
	{:else}
		Les listes de {docCount} doc{docCount > 1 ? 's' : ''}, par rubrique.
	{/if}
</p>

{#each data.improvements as category (category.slug)}
	<section class="mt-8" aria-labelledby="ameliorations-{category.slug}">
		<h2 id="ameliorations-{category.slug}" class="text-xl font-semibold">
			<span aria-hidden="true">{category.icon}</span>
			{category.name}
		</h2>
		{#each category.docs as doc (doc.key)}
			<article class="mt-4">
				<h3 class="text-base font-semibold">
					<a
						href="{DOCS_BASE_URL}/{doc.key.replace(/\.md$/, '')}"
						class="text-primary hover:underline">{doc.title}</a
					>
				</h3>
				<div class="doc-prose prose prose-sm mt-1 max-w-none prose-slate dark:prose-invert">
					<!-- eslint-disable-next-line svelte/no-at-html-tags -- docs du dépôt, rendues par parseMarkdown, admin seulement -->
					{@html doc.html}
				</div>
			</article>
		{/each}
	</section>
{/each}
