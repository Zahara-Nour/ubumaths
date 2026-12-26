<!--
	Sujet d'évaluation passée, lu par un élève avec compte
	======================================================

	Énoncé et correction, sans bouton (décision de David, 2026-12-08) : la page
	n'existe que pour un sujet dont l'évaluation est passée.
-->
<script lang="ts">
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import * as Card from '#lib/components/ui/card/index.ts';
	import PdfPreview from '#lib/components/worksheets/PdfPreview.svelte';
	import type { WorksheetWithRelations } from '#lib/types/worksheets.ts';
	import type { PageData } from './$types';

	let { data }: { data: PageData } = $props();

	// La fonction SQL renvoie déjà la forme attendue par le composant ; le cast
	// est la frontière entre du jsonb et le type de l'application.
	const worksheet = $derived(data.worksheet as unknown as WorksheetWithRelations);
</script>

<svelte:head>
	<title>{worksheet.title} — Sujet et correction</title>
</svelte:head>

<div class="mx-auto w-full max-w-4xl space-y-6 p-4">
	<header class="space-y-3">
		<BackLink
			href="/dashboard/student/cahier-texte"
			label="Retour au cahier de texte"
			class="mb-0"
		/>
		<div>
			<h1 class="text-2xl font-bold">{worksheet.title}</h1>
			{#if worksheet.description}
				<p class="text-muted-foreground">{worksheet.description}</p>
			{/if}
		</div>
	</header>

	<Card.Root>
		<Card.Content class="p-4">
			<PdfPreview {worksheet} variant="reader" withCorrection />
		</Card.Content>
	</Card.Root>
</div>
