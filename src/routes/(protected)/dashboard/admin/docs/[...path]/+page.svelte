<script lang="ts">
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import DocArticle from '../DocArticle.svelte';

	// Constantes

	const DOCS_BASE_URL = '/dashboard/admin/docs';

	// Variables

	let { data } = $props();

	/** Docs d'un dossier sans README, d'après la navigation (titres déjà lus). */
	const folderDocs = $derived(
		data.kind === 'dossier'
			? data.categories
					.flatMap((category) => category.docs)
					.filter((doc) => doc.key.startsWith(`${data.dir}/`))
					.map((doc) => ({ ...doc, full: doc.key }))
					.sort((a, b) => (a.full < b.full ? -1 : 1))
			: []
	);
	const pageTitle = $derived(data.kind === 'doc' ? data.doc.title : data.dir);
</script>

<svelte:head>
	<title>{pageTitle} - Documentation | Chiphre</title>
</svelte:head>

<BackLink href={DOCS_BASE_URL} label="Retour à la documentation" class="mb-4" />

{#if data.kind === 'doc'}
	<DocArticle doc={data.doc} verifiedOn={data.verifiedOn} generated={data.generated} />
{:else}
	<h1 class="text-3xl font-bold">{data.dir}/</h1>
	<ul class="mt-6 space-y-1">
		{#each folderDocs as doc (doc.full)}
			<li>
				<a
					href="{DOCS_BASE_URL}/{doc.full.replace(/\.md$/, '')}"
					class="text-primary hover:underline"
				>
					{doc.title}
				</a>
				<span class="ml-2 text-xs text-muted-foreground">{doc.full.slice(data.dir.length + 1)}</span
				>
			</li>
		{/each}
	</ul>
{/if}
