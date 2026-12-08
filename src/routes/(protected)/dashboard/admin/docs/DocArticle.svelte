<!--
@component
Une doc rendue : titre, code décrit (replié), sommaire (replié), texte. Le HTML vient
de `parseMarkdown` (docs du dépôt, admin seulement).
-->
<script lang="ts">
	import type { ParsedDocument } from '#lib/server/markdown-parser.ts';

	let { doc }: { doc: ParsedDocument } = $props();

	const couvre = $derived(doc.frontmatter.couvre);
</script>

<h1 class="text-3xl font-bold">{doc.title}</h1>

{#if couvre.length > 0}
	<details class="mt-3 text-sm text-muted-foreground">
		<summary class="cursor-pointer">
			Code décrit ({couvre.length} chemin{couvre.length > 1 ? 's' : ''})
		</summary>
		<ul class="mt-2 ml-4 list-disc space-y-0.5">
			{#each couvre as path (path)}
				<li><code class="text-xs break-all">{path}</code></li>
			{/each}
		</ul>
	</details>
{/if}

{#if doc.toc.length > 0}
	<details class="mt-3 rounded-md border p-3 text-sm">
		<summary class="cursor-pointer font-medium">Sur cette page</summary>
		<ul class="mt-2 space-y-1">
			{#each doc.toc as item (item.id)}
				<li style="margin-left: {(item.level - 2) * 0.75}rem">
					<a href="#{item.id}" class="text-muted-foreground hover:text-foreground">{item.text}</a>
				</li>
			{/each}
		</ul>
	</details>
{/if}

<article class="doc-prose prose mt-6 max-w-none prose-slate dark:prose-invert">
	<!-- eslint-disable-next-line svelte/no-at-html-tags -- docs du dépôt, rendues par marked côté serveur -->
	{@html doc.html}
</article>
