<!--
	`/nouvelle-calculatrice` (adresse provisoire, voir `+page.server.ts`) : la calculatrice publique, pour les devoirs à la maison
	(décision 5 du chantier calculatrice). Masquée en production (Q2) : le
	serveur rend 404 hors développement (`+page.server.ts`).
-->
<script lang="ts">
	import Calculator from '#lib/components/calculator/Calculator.svelte';
</script>

<svelte:head>
	<title>Calculatrice — Chiphre</title>
	<meta name="robots" content="noindex" />
</svelte:head>

<div class="flex h-[calc(100dvh-5rem)] min-h-[28rem] flex-col px-4 py-3">
	<h1 class="sr-only">Calculatrice</h1>
	<Calculator />
</div>
