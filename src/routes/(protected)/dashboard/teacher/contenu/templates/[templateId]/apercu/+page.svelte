<!--
	Aperçu d'un modèle de chapitre — « Voir comme un élève »
	========================================================

	Ce que verrait un élève d'une classe liée à ce modèle. Le plan arrive DÉJÀ
	rangé et filtré par `buildTemplatePreview` : ne rien filtrer ici. Les
	composants sont ceux de la page de chapitre de l'élève (lignes, carte de
	fiche, objectifs et leur avancement, séries) ; pas de révision, son paquet
	n'existe que pour le chapitre d'une classe.

	Cocher un objectif ne vaut que pour l'écran : rien n'est enregistré.
-->
<script lang="ts">
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import * as Card from '#lib/components/ui/card/index.ts';
	import {
		ChapterCheckBlock,
		ChapterProgressIndicator,
		ChapterSeriesCard,
		ChecklistSection
	} from '#lib/components/cours/index.ts';
	import TemplatePreviewBanner from '#lib/components/cours/TemplatePreviewBanner.svelte';
	import WorksheetCard from '#lib/components/student/worksheets/WorksheetCard.svelte';
	import ResourceRow from '#lib/components/cours/ResourceRow.svelte';
	import { documentKind, groupPlanItems } from '#lib/components/cours/plan-groups.ts';
	import { getChapterColorClasses, type ChapterProgress } from '#lib/types/chapters.ts';
	import { objectivesProgress } from '#lib/utils/objective-progress.ts';
	import { SvelteSet } from 'svelte/reactivity';
	import type { PageData } from './$types';

	// Types
	type PlanItem = PageData['preview']['plan'][number]['items'][number];

	let { data }: { data: PageData } = $props();

	const colorClasses = $derived(getChapterColorClasses(data.template.color));
	const modeleHref = $derived(`/dashboard/teacher/contenu/templates/${data.template.id}`);

	/** Documents et exercices en lignes, comme chez l'élève. */
	function isRow(item: PlanItem): boolean {
		return item.kind === 'document' || item.kind === 'exercise' || item.kind === 'blockly';
	}

	/** Objectifs cochés à l'écran seulement : rien ne part. */
	const checked = new SvelteSet<string>();

	function toggleObjective(itemId: string, completed: boolean) {
		if (completed) checked.add(itemId);
		else checked.delete(itemId);
	}

	function withChecks(items: Extract<PlanItem, { kind: 'checklist' }>['items']) {
		return items.map((item) => ({ ...item, isCompleted: checked.has(item.id) }));
	}

	/** L'avancement du chapitre, calculé comme celui de l'élève ; `null` = illisible. */
	const progress = $derived.by((): ChapterProgress | null => {
		const counted = objectivesProgress(
			data.preview.plan.flatMap((section) =>
				section.items.flatMap((item) => (item.kind === 'checklist' ? withChecks(item.items) : []))
			)
		);
		return (
			counted && {
				chapterId: data.template.id,
				studentId: '',
				totalChecklistItems: counted.total,
				completedChecklistItems: counted.done,
				checklistProgress: counted.percent,
				lastActivityAt: null
			}
		);
	});

	/** « Une partie du chapitre (fiches, séries) n'a pas pu être chargée. » */
	const manquant = $derived(data.preview.unavailable.join(', '));
</script>

<svelte:head>
	<title>Aperçu : {data.template.title} | Chiphre</title>
</svelte:head>

<main class="container mx-auto max-w-4xl px-4 py-6">
	<BackLink href={modeleHref} label="Retour au modèle" />

	<TemplatePreviewBanner />

	<div class="mb-8 space-y-4 border-b-2 border-foreground pb-4">
		<!-- Même bandeau de chapitre que chez l'élève, avancement compris. -->
		<div class="flex flex-col gap-4 sm:flex-row sm:items-start sm:justify-between">
			<div class="min-w-0 flex-1 space-y-1.5">
				<p class="text-xs font-semibold tracking-wider uppercase {colorClasses.text}">Chapitre</p>
				<h1 class="text-2xl! leading-tight! text-balance">{data.template.title}</h1>
				{#if data.template.description}
					<p class="text-muted-foreground">{data.template.description}</p>
				{/if}
			</div>
			{#if progress}
				<ChapterProgressIndicator {progress} />
			{/if}
		</div>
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
									{:else if item.kind === 'blockly'}
										<ResourceRow title={item.title} kind="blocks" href={item.href} />
									{/if}
								{/each}
							</ul>
						{:else if group.item.kind === 'worksheet'}
							<WorksheetCard worksheet={group.item.worksheet} href={group.item.href} />
						{:else if group.item.kind === 'checklist'}
							<ChecklistSection items={withChecks(group.item.items)} onToggle={toggleObjective} />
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
