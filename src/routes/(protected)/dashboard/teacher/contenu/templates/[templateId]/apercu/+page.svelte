<!--
	Aperçu d'un modèle de chapitre — « Voir comme un élève »
	========================================================

	Ce que verrait un élève d'une classe liée à ce modèle, en lecture seule.
	Le plan arrive DÉJÀ rangé et filtré par `buildTemplatePreview` : ne rien
	filtrer ici. Mêmes composants que le lien de consultation (`ResourceRow`,
	`ChapterSeriesCard`, `ChapterCheckBlock`) ; pas de cases d'objectifs, pas de
	révision.

	Une série se lance comme chez l'élève ; exercice et fiche ouvrent la page que le
	professeur a déjà. Toutes reviennent ici (`?depuis=apercu-modele`).
-->
<script lang="ts">
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import * as Card from '#lib/components/ui/card/index.ts';
	import { ChapterCheckBlock, ChapterSeriesCard } from '#lib/components/cours/index.ts';
	import ResourceRow from '#lib/components/cours/ResourceRow.svelte';
	import { documentKind, groupPlanItems } from '#lib/components/cours/plan-groups.ts';
	import { getChapterColorClasses } from '#lib/types/chapters.ts';
	import { Eye, Target } from '@lucide/svelte';
	import type { PageData } from './$types';

	// Types
	type PlanItem = PageData['preview']['plan'][number]['items'][number];

	let { data }: { data: PageData } = $props();

	const colorClasses = $derived(getChapterColorClasses(data.template.color));
	const modeleHref = $derived(`/dashboard/teacher/contenu/templates/${data.template.id}`);

	/** Documents, exercices et fiches en lignes ; objectifs et séries restent des blocs. */
	function isRow(item: PlanItem): boolean {
		return (
			item.kind === 'document' ||
			item.kind === 'exercise' ||
			item.kind === 'worksheet' ||
			item.kind === 'blockly'
		);
	}

	/** « Une partie du chapitre (fiches, séries) n'a pas pu être chargée. » */
	const manquant = $derived(data.preview.unavailable.join(', '));
</script>

<svelte:head>
	<title>Aperçu : {data.template.title} | Chiphre</title>
</svelte:head>

<main class="container mx-auto max-w-4xl px-4 py-6">
	<BackLink href={modeleHref} label="Retour au modèle" />

	<!-- Le professeur ne doit pas croire que cette page est celle d'une classe. -->
	<div
		class="mb-6 flex items-start gap-2 rounded-lg border border-dashed bg-muted/40 px-3 py-2 text-sm text-muted-foreground"
		role="note"
	>
		<Eye class="mt-0.5 h-4 w-4 shrink-0" aria-hidden="true" />
		<p>Aperçu : ce que verra un élève d'une classe liée à ce modèle. Rien n'est enregistré.</p>
	</div>

	<div class="mb-8 space-y-1.5 border-b-2 border-foreground pb-4">
		<p class="text-xs font-semibold tracking-wider uppercase {colorClasses.text}">Chapitre</p>
		<h1 class="text-2xl! leading-tight! text-balance">{data.template.title}</h1>
		{#if data.template.description}
			<p class="text-muted-foreground">{data.template.description}</p>
		{/if}
	</div>

	{#if data.preview.unavailable.length > 0}
		<!-- Une panne de lecture ne se lit pas « modèle vide » (même message que chez l'élève). -->
		<Card.Root class="mb-6 border-dashed">
			<Card.Content class="py-4 text-center text-sm text-muted-foreground">
				Une partie du chapitre n'a pas pu être chargée ({manquant}). Réessaie dans un instant.
			</Card.Content>
		</Card.Root>
	{/if}

	{#if data.preview.empty}
		<Card.Root>
			<Card.Content class="py-12 text-center text-muted-foreground">
				Ce modèle est encore vide.
			</Card.Content>
		</Card.Root>
	{:else}
		<div class="flex flex-col gap-6">
			{#each data.preview.plan as section (section.id)}
				<section class="flex flex-col gap-2">
					{#if section.title}
						<h2
							class="[font-family:inherit] text-xs! leading-normal! font-semibold tracking-wider text-muted-foreground uppercase"
						>
							{section.title}
						</h2>
					{/if}

					{#each groupPlanItems(section.items, isRow) as group, groupIndex (`${section.id}-${groupIndex}`)}
						{#if group.kind === 'rows'}
							<ul class="divide-y overflow-hidden rounded-xl border bg-card">
								{#each group.items as item, itemIndex (`${section.id}-${groupIndex}-${itemIndex}`)}
									{#if item.kind === 'document'}
										<ResourceRow
											title={item.document.title}
											description={item.document.description}
											kind={documentKind(item.document.sourceType, item.document.mimeType)}
											href={item.document.view}
											newTab
											downloadHref={item.document.download}
										/>
									{:else if item.kind === 'exercise'}
										<ResourceRow title={item.title} kind="exercise" href={item.href} />
									{:else if item.kind === 'worksheet'}
										<ResourceRow title={item.title} kind="worksheet" href={item.href} />
									{:else if item.kind === 'blockly'}
										<ResourceRow title={item.title} kind="blocks" href={item.href} />
									{/if}
								{/each}
							</ul>
						{:else if group.item.kind === 'checklist'}
							<!-- Texte seul : aucune progression à cocher dans un aperçu. -->
							<Card.Root>
								<Card.Content class="space-y-2 p-4">
									<div class="flex items-center gap-2 text-sm font-medium">
										<Target class="h-4 w-4" aria-hidden="true" />
										Objectifs
									</div>
									<ul class="list-disc space-y-1 pl-6 text-sm">
										{#each group.item.items as objectif (objectif.id)}
											<li>
												{objectif.content}
												{#if objectif.description}
													<span class="block text-muted-foreground">{objectif.description}</span>
												{/if}
											</li>
										{/each}
									</ul>
								</Card.Content>
							</Card.Root>
						{:else if group.item.kind === 'series'}
							<ChapterSeriesCard series={group.item.series} />
						{/if}
					{/each}
				</section>
			{/each}
			{#if data.preview.checkBlock.length > 0}
				<ChapterCheckBlock parts={data.preview.checkBlock} mastery={data.preview.checkMastery} />
			{/if}
		</div>
	{/if}
</main>
