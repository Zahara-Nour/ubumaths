<!--
	Fiche d'exercices en consultation publique
	==========================================

	Ce que voit un élève ou une famille sans compte, en cliquant sur une fiche
	citée dans le cahier de texte. Rien d'autre : pas de navigation vers le reste
	de l'application, pas de connexion suggérée.

	La composition du PDF se fait DANS LE NAVIGATEUR (Typst.js) : la génération
	serveur n'existe pas (l'ancienne route `api/worksheets/[id]/pdf`, qui répondait 501, est retirée). Ça tombe bien —
	le lecteur n'a pas de compte, et rien n'a besoin d'être calculé pour lui.

	`variant="reader"` : voir et télécharger, rien d'autre. Ce n'est pas qu'une
	question d'encombrement — choisir le mode « correction » serait une fuite, et
	les onglets de source n'ont aucun sens pour une famille. La correction ne
	vient que pour un sujet d'évaluation passée (`correction_visible`, décidé en
	base, cahier de texte PR 5).
-->
<script lang="ts">
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import * as Card from '#lib/components/ui/card/index.ts';
	import PdfPreview from '#lib/components/worksheets/PdfPreview.svelte';
	import { optionalNotice } from '#lib/worksheets/worksheet-title.ts';
	import type { WorksheetWithRelations } from '#lib/types/worksheets.ts';
	import type { PageData } from './$types';

	let { data }: { data: PageData } = $props();

	// La fonction SQL renvoie déjà la forme attendue par le composant ; le cast
	// est la frontière entre du jsonb et le type de l'application.
	const worksheet = $derived(data.worksheet as unknown as WorksheetWithRelations);
	const optional = $derived(optionalNotice(worksheet.category, 'fr'));
</script>

<svelte:head>
	<title>{worksheet.title} — Fiche d'exercices</title>
	<meta name="robots" content="noindex, nofollow" />
</svelte:head>

<div class="mx-auto w-full max-w-4xl space-y-6 p-4">
	<header class="space-y-3">
		<BackLink href={`/cahier/${data.token}`} label="Retour au cahier de texte" class="mb-0" />
		<div>
			<h1 class="text-2xl font-bold">{worksheet.title}</h1>
			{#if optional}
				<p class="text-sm text-muted-foreground">{optional}</p>
			{/if}
			{#if worksheet.description}
				<p class="text-muted-foreground">{worksheet.description}</p>
			{/if}
		</div>
	</header>

	<Card.Root>
		<Card.Content class="p-4">
			<!-- Correction : sujet d'évaluation passée seulement, décidé en base -->
			<PdfPreview
				{worksheet}
				variant="reader"
				withCorrection={data.worksheet.correction_visible === true}
			/>
		</Card.Content>
	</Card.Root>

	<p class="pt-2 text-center text-xs text-muted-foreground">
		Lien de consultation. Il ne permet pas de rejoindre la classe ni de se connecter.
	</p>
</div>
