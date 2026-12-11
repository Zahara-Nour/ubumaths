<script lang="ts">
	import DocArticle from './DocArticle.svelte';

	let { data } = $props();

	const resultCount = $derived(data.categories.reduce((n, c) => n + c.docs.length, 0));
</script>

<svelte:head>
	<title>Documentation - Admin | Chiphre</title>
</svelte:head>

{#if data.searchQuery}
	<div class="mb-6 flex flex-wrap items-center gap-3 rounded-md border p-3 text-sm">
		<p class="text-muted-foreground">
			Recherche : <strong>{data.searchQuery}</strong>
			{#if resultCount === 0}
				— aucune doc dont le titre ou le chemin contient ce texte.
			{:else}
				— {resultCount} doc{resultCount > 1 ? 's' : ''} dans la navigation.
			{/if}
		</p>
		<a href="/dashboard/admin/docs" class="text-primary hover:underline">Effacer</a>
	</div>
{/if}

<DocArticle doc={data.doc} />
