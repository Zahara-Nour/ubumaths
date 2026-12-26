<script lang="ts">
	import BackLink from '#lib/components/navigation/BackLink.svelte';

	// Constantes

	const DOCS_BASE_URL = '/dashboard/admin/docs';

	const DATE_FORMAT = new Intl.DateTimeFormat('fr-FR', {
		day: 'numeric',
		month: 'long',
		year: 'numeric',
		timeZone: 'UTC'
	});

	// Variables

	let { data } = $props();

	// Functions

	function formatDate(date: string): string {
		return DATE_FORMAT.format(new Date(`${date}T00:00:00Z`));
	}
</script>

<svelte:head>
	<title>À revérifier - Documentation | Chiphre</title>
</svelte:head>

<BackLink href={DOCS_BASE_URL} label="Retour à la documentation" class="mb-4" />

<h1 class="text-3xl font-bold">À revérifier</h1>

{#if data.reverify === null}
	<p class="mt-4 text-muted-foreground">
		Liste indisponible : elle se calcule sur l’historique du code, absent ici. Sur le Mac :
		<code>pnpm docs:a-reverifier</code>.
	</p>
{:else}
	<p class="mt-2 text-sm text-muted-foreground">
		Les docs dont le code a changé depuis leur dernière revérification, la plus touchée d’abord.
		{#if data.reverify.source === 'version'}
			Liste de la mise en prod du {formatDate(data.reverify.calculeLe)}.
		{:else}
			Calculée le {formatDate(data.reverify.calculeLe)}.
		{/if}
	</p>

	{#if data.reverify.docs.length === 0}
		<p class="mt-6">Toutes les docs sont à jour de leur code.</p>
	{:else}
		<ol class="mt-6 space-y-3">
			{#each data.reverify.docs as doc (doc.key)}
				<li>
					<a
						href="{DOCS_BASE_URL}/{doc.key.replace(/\.md$/, '')}"
						class="font-medium text-primary hover:underline">{doc.title}</a
					>
					<p class="text-sm text-muted-foreground">
						Revérifiée le {formatDate(doc.verifie)} ; depuis, {doc.count}
						{doc.count > 1 ? 'fichiers de son code ont changé' : 'fichier de son code a changé'}.
					</p>
				</li>
			{/each}
		</ol>
	{/if}
{/if}
