<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';

	// Constantes

	const DOCS_BASE_URL = '/dashboard/admin/docs';

	// Variables

	let { data } = $props();

	const shown = $derived(data.kind === 'recherche' ? data.search.results.length : 0);
	const total = $derived(data.kind === 'recherche' ? data.search.total : 0);

	// Functions

	function docUrl(key: string): string {
		return `${DOCS_BASE_URL}/${key.replace(/\.md$/, '')}`;
	}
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
				<a href={docUrl(result.key)} class="font-medium text-primary hover:underline">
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
	<h1 class="text-3xl font-bold">Documentation</h1>

	<!-- Formulaire GET (marche sans JavaScript) ; grand écran : celui du menu suffit -->
	<form class="mt-4 flex gap-2 lg:hidden" role="search" method="get" action={DOCS_BASE_URL}>
		<Input
			type="search"
			name="q"
			placeholder="Chercher dans les docs…"
			aria-label="Chercher dans les docs"
			maxlength={100}
			class="flex-1"
		/>
		<Button type="submit">{lore.actions.search}</Button>
	</form>

	<div class="mt-4 flex flex-wrap gap-x-6 gap-y-2 text-sm">
		<a href="{DOCS_BASE_URL}/a-reverifier" class="text-primary hover:underline">
			À revérifier{#if data.toReverify !== null}&nbsp;({data.toReverify}){/if}
		</a>
		<a href="{DOCS_BASE_URL}/ameliorations" class="text-primary hover:underline">
			Ce qu’on pourrait améliorer
		</a>
	</div>

	{#each data.categories as category (category.slug)}
		<section class="mt-8" aria-labelledby="rubrique-{category.slug}">
			<h2 id="rubrique-{category.slug}" class="text-xl font-semibold">
				<span aria-hidden="true">{category.icon}</span>
				{category.name}
				{#if category.hint}
					<span class="text-sm font-normal text-muted-foreground">({category.hint})</span>
				{/if}
			</h2>
			<ul class="mt-3 space-y-3">
				{#each category.docs as doc (doc.key)}
					<li>
						<a href={docUrl(doc.key)} class="font-medium text-primary hover:underline">
							{doc.title}
						</a>
						{#if doc.summary}
							<p class="text-sm text-muted-foreground">{doc.summary}</p>
						{/if}
					</li>
				{/each}
			</ul>
		</section>
	{/each}

	<p class="mt-10 border-t pt-4 text-sm text-muted-foreground">
		<a href="{DOCS_BASE_URL}/README" class="text-primary hover:underline">Carte pour Claude</a> : la carte
		de la doc écrite pour les sessions de Claude (en-têtes, quelle doc couvre quel code).
	</p>
{/if}
