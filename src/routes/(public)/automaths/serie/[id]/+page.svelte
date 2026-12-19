<script lang="ts">
	import BackLink from '#lib/components/navigation/BackLink.svelte';
</script>

<svelte:head>
	<title>Série sans question</title>
</svelte:head>

<main class="mx-auto max-w-xl px-4 py-8">
	<BackLink href="/automaths" label="Retour à Automaths" />
	<h1 class="mt-4 text-2xl font-semibold">Cette série n’a plus de questions</h1>
	<p class="mt-2 text-muted-foreground">
		Le professeur a retiré toutes ses questions : il n’y a rien à lancer pour l’instant.
	</p>
</main>
