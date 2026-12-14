<!--
@component
Une doc rendue : titre, date de revérification (ou « générée »), code décrit (replié), sommaire (replié), texte.
Doc avec une section « En clair » (chantier doc-en-clair) : elle seule est affichée ; le reste, code
décrit et sommaire compris, est replié sous « Détails techniques », ouvert par une adresse `#ancre`
qui y mène. Le HTML vient de `parseMarkdown` (docs du dépôt, admin seulement).
-->
<script lang="ts">
	import { page } from '$app/state';
	import type { ParsedDocument } from '#lib/server/markdown-parser.ts';

	// Constantes

	const DATE_FORMAT = new Intl.DateTimeFormat('fr-FR', {
		day: 'numeric',
		month: 'long',
		year: 'numeric',
		timeZone: 'UTC'
	});

	// Variables

	let {
		doc,
		verifiedOn = null,
		generated = false
	}: { doc: ParsedDocument; verifiedOn?: string | null; generated?: boolean } = $props();

	let technicalDetails: HTMLDetailsElement | undefined = $state();

	const couvre = $derived(doc.frontmatter.couvre);
	const verifiedLabel = $derived(formatDate(verifiedOn));

	// Une adresse `#ancre` qui vise la partie technique, repliée : l'ouvrir et y aller
	$effect(() => {
		const hash = page.url.hash;
		void doc; // une autre doc, même ancre : relire aussi
		openTechnicalDetailsFor(hash);
	});

	// Functions

	/** `2026-12-08` → « 8 décembre 2026 » ; une date illisible n'est pas affichée. */
	function formatDate(date: string | null): string | null {
		const parts = date?.match(/^(\d{4})-(\d{2})-(\d{2})$/);
		if (!parts) return null;
		const parsed = new Date(Date.UTC(+parts[1], +parts[2] - 1, +parts[3]));
		// `2026-13-45` déborde sur un autre mois : illisible
		if (parsed.getUTCMonth() !== +parts[2] - 1 || parsed.getUTCDate() !== +parts[3]) return null;
		return DATE_FORMAT.format(parsed);
	}

	/** Ouvre « Détails techniques » si `hash` vise un titre qui s'y trouve, et y fait défiler. */
	function openTechnicalDetailsFor(hash: string): void {
		if (!technicalDetails || technicalDetails.open || hash.length < 2) return;
		let id: string;
		try {
			id = decodeURIComponent(hash.slice(1));
		} catch {
			// `#100%` : ancre mal formée, rien à ouvrir
			return;
		}
		const target = document.getElementById(id);
		if (!target || !technicalDetails.contains(target)) return;
		technicalDetails.open = true;
		target.scrollIntoView();
	}
</script>

<svelte:window onhashchange={() => openTechnicalDetailsFor(window.location.hash)} />

<h1 class="text-3xl font-bold">{doc.title}</h1>

{#if generated}
	<p class="mt-2 text-sm text-muted-foreground">Générée depuis les migrations</p>
{:else if verifiedLabel}
	<p class="mt-2 text-sm text-muted-foreground">Revérifiée contre le code le {verifiedLabel}</p>
{/if}

{#snippet technical()}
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
{/snippet}

{#if doc.enClair !== null}
	<article class="doc-prose prose mt-6 max-w-none prose-slate dark:prose-invert">
		<!-- eslint-disable-next-line svelte/no-at-html-tags -- docs du dépôt, rendues par marked côté serveur -->
		{@html doc.enClair}
	</article>

	<details bind:this={technicalDetails} class="mt-10 rounded-md border p-4">
		<summary class="cursor-pointer font-semibold">Détails techniques</summary>
		{@render technical()}
	</details>
{:else}
	{@render technical()}
{/if}
