<!--
	ChecklistSection
	================

	Les objectifs du chapitre, vus par l'élève (chantier `objectifs-chapitre`).

	- Objectif qui a des modèles « me tester » publiés : un état CALCULÉ (gris pas
	  commencé, orange commencé avec « 2 / 4 », vert tous réussis), sans case ;
	- objectif sans modèle : sa case, « à cocher toi-même » ;
	- « M'entraîner » et « Me tester » sous l'énoncé, quand il y a de quoi ;
	- réponses illisibles : « Progression indisponible », les boutons restent ;
	- objectifs groupés : titres repliables avec leur compte, seul le premier
	  groupe inachevé ouvert à l'arrivée. Sans groupe, une liste simple.

	Les objectifs arrivent dans l'ordre du professeur (plan du chapitre).

	@module components/cours/ChecklistSection
-->
<script lang="ts">
	import type { ChapterChecklistItem, ObjectiveStudy, SeriesMastery } from '#lib/types/chapters.ts';
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import * as Card from '#lib/components/ui/card/index.ts';
	import * as Collapsible from '#lib/components/ui/collapsible/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Progress } from '#lib/components/ui/progress/index.ts';
	import { cn } from '#lib/utils.ts';
	import {
		groupObjectives,
		objectiveAcquired,
		objectivesProgress
	} from '#lib/utils/objective-progress.ts';
	import {
		CheckCircle2,
		ChevronDown,
		Circle,
		CircleDashed,
		CircleQuestionMark,
		Target
	} from '@lucide/svelte';
	import { enhance } from '#lib/utils/enhance.ts';

	// Types
	type Objective = Pick<ChapterChecklistItem, 'id' | 'content' | 'description'> & {
		groupName?: string | null;
		isCompleted: boolean;
		/** Boutons et état ; absent = l'objectif se coche. */
		study?: ObjectiveStudy;
	};

	type MasteryStatus = 'not-started' | 'started' | 'mastered';

	interface Props {
		items: Objective[];
		/**
		 * Aperçu d'un modèle : cocher ne passe par aucun formulaire, la page garde l'état
		 * à l'écran. Absent : la coche s'enregistre (action `toggleChecklist`).
		 */
		onToggle?: (itemId: string, completed: boolean) => void;
	}

	// Constantes
	const ROW_BY_STATUS: Record<MasteryStatus, string> = {
		'not-started': 'bg-muted/50',
		started: 'bg-warning/10',
		mastered: 'bg-success/10'
	};
	/** Texte lisible (4,5:1), comme `ChapterCheckBlock`. */
	const TEXT_BY_STATUS: Record<MasteryStatus, string> = {
		'not-started': 'text-muted-foreground',
		started: 'text-amber-700 dark:text-amber-300',
		mastered: 'text-green-700 dark:text-green-300'
	};
	const STATUS_LABELS: Record<MasteryStatus, string> = {
		'not-started': 'pas commencé',
		started: 'commencé',
		mastered: 'réussi'
	};

	// Variables
	let { items, onToggle }: Props = $props();

	/** Coches pas encore confirmées par le serveur */
	let optimisticUpdates = $state<Record<string, boolean>>({});

	const shownItems = $derived(
		items.map((item) => ({ ...item, isCompleted: optimisticUpdates[item.id] ?? item.isCompleted }))
	);
	const groups = $derived(groupObjectives(shownItems));
	const progress = $derived(objectivesProgress(shownItems));

	/**
	 * Groupes ouverts : décidé à l'arrivée, puis seulement par l'élève (un groupe
	 * achevé en cochant ne se referme pas sous son doigt).
	 */
	let openGroups = $state<Record<string, boolean>>(initialOpenGroups());

	// Functions
	function initialOpenGroups(): Record<string, boolean> {
		const first = groupObjectives(items).find(
			(group) => group.name !== null && group.items.some((item) => !objectiveAcquired(item))
		);
		return first?.name ? { [first.name]: true } : {};
	}

	function statusOf(m: SeriesMastery): MasteryStatus {
		if (m.mastered === m.total) return 'mastered';
		return m.started ? 'started' : 'not-started';
	}

	/** « 4 / 4 », `null` si un état du groupe est illisible. */
	function groupCount(objectives: Objective[]): string | null {
		const counted = objectivesProgress(objectives);
		return counted && `${counted.done} / ${counted.total}`;
	}
</script>

{#snippet buttons(study: ObjectiveStudy)}
	{#if study.practiceHref || study.testHref}
		<div class="mt-2 flex flex-wrap gap-2">
			{#if study.practiceHref}
				<Button href={study.practiceHref} size="sm" variant="outline">M'entraîner</Button>
			{/if}
			{#if study.testHref}
				<Button href={study.testHref} size="sm">Me tester</Button>
			{/if}
		</div>
	{/if}
{/snippet}

{#snippet checkbox(item: Objective)}
	{#if onToggle}
		<MyCheckbox
			checked={item.isCompleted}
			onCheckedChange={() => onToggle(item.id, !item.isCompleted)}
			class="mt-0.5"
		/>
	{:else}
		<form
			method="POST"
			action="?/toggleChecklist"
			use:enhance={() => {
				optimisticUpdates[item.id] = !item.isCompleted;
				return async ({ update }) => {
					await update();
					delete optimisticUpdates[item.id];
				};
			}}
		>
			<input type="hidden" name="checklistItemId" value={item.id} />
			<input type="hidden" name="isCompleted" value={!item.isCompleted} />
			<MyCheckbox
				checked={item.isCompleted}
				onCheckedChange={() => {
					const form = document
						.querySelector(`form[action="?/toggleChecklist"] input[value="${item.id}"]`)
						?.closest('form');
					form?.requestSubmit();
				}}
				class="mt-0.5"
			/>
		</form>
	{/if}
{/snippet}

{#snippet objective(item: Objective)}
	{@const mastery = item.study?.mastery ?? null}
	{@const status = mastery && mastery !== 'unavailable' ? statusOf(mastery) : null}
	{@const checked = mastery === null && item.isCompleted}
	<li
		class={cn(
			'flex items-start gap-3 rounded-lg p-3 transition-colors',
			status ? ROW_BY_STATUS[status] : checked ? 'bg-success/10' : 'bg-muted/50'
		)}
		data-mastery={status ?? undefined}
	>
		{#if mastery === null}
			{@render checkbox(item)}
		{:else}
			<span
				class={cn('mt-0.5 shrink-0', status ? TEXT_BY_STATUS[status] : 'text-muted-foreground')}
				aria-hidden="true"
			>
				{#if status === 'mastered'}
					<CheckCircle2 class="h-5 w-5" />
				{:else if status === 'started'}
					<CircleDashed class="h-5 w-5" />
				{:else if status === 'not-started'}
					<Circle class="h-5 w-5" />
				{:else}
					<CircleQuestionMark class="h-5 w-5" />
				{/if}
			</span>
		{/if}

		<div class="min-w-0 flex-1">
			<p class={cn('text-sm font-medium', checked && 'text-muted-foreground line-through')}>
				{item.content}
			</p>
			{#if item.description}
				<p class={cn('mt-1 text-xs text-muted-foreground', checked && 'line-through')}>
					{item.description}
				</p>
			{/if}
			{#if mastery === null}
				<p class="mt-1 text-xs text-muted-foreground italic">à cocher toi-même</p>
			{:else if mastery === 'unavailable'}
				<p class="mt-1 text-xs text-muted-foreground italic">état indisponible</p>
			{/if}
			{#if item.study}
				{@render buttons(item.study)}
			{/if}
		</div>

		{#if mastery && mastery !== 'unavailable' && status}
			<span class={cn('shrink-0 text-xs whitespace-nowrap tabular-nums', TEXT_BY_STATUS[status])}>
				{#if status !== 'not-started'}
					{mastery.mastered} / {mastery.total}
				{/if}
				<span class="sr-only">{STATUS_LABELS[status]}</span>
			</span>
		{/if}
	</li>
{/snippet}

{#snippet list(objectives: Objective[])}
	<ul class="space-y-3">
		{#each objectives as item (item.id)}
			{@render objective(item)}
		{/each}
	</ul>
{/snippet}

<Card.Root>
	<Card.Header>
		<div class="flex items-center justify-between gap-2">
			<div class="flex items-center gap-2">
				<Target class="h-5 w-5 text-primary" aria-hidden="true" />
				<Card.Title>Objectifs du chapitre</Card.Title>
			</div>
			{#if progress}
				<span class="text-sm text-muted-foreground">
					{progress.done}/{progress.total} atteint{progress.done > 1 ? 's' : ''}
				</span>
			{/if}
		</div>

		{#if progress}
			<div class="mt-4 space-y-2">
				<div class="flex items-center justify-between text-sm">
					<span class="text-muted-foreground">Progression</span>
					<span
						class={cn(
							'font-medium',
							progress.percent >= 80
								? 'text-green-600 dark:text-green-400'
								: progress.percent >= 50
									? 'text-orange-600 dark:text-orange-400'
									: 'text-muted-foreground'
						)}
					>
						{progress.percent}%
					</span>
				</div>
				<Progress value={progress.percent} max={100} class="h-2" />
			</div>
		{:else}
			<p class="text-sm text-muted-foreground">Progression indisponible</p>
		{/if}
	</Card.Header>

	<Card.Content class="space-y-3 pt-0">
		{#if items.length === 0}
			<p class="py-4 text-center text-sm text-muted-foreground">
				Aucun objectif défini pour ce chapitre.
			</p>
		{/if}
		{#each groups as group (group.name)}
			{#if group.name === null}
				{@render list(group.items)}
			{:else}
				{@const name = group.name}
				{@const count = groupCount(group.items)}
				<Collapsible.Root
					bind:open={() => openGroups[name] ?? false, (open) => (openGroups[name] = open)}
				>
					<Collapsible.Trigger
						class="flex w-full items-center gap-2 rounded-lg px-1 py-2 text-left text-sm font-semibold hover:bg-muted/50"
					>
						<ChevronDown
							class={cn('h-4 w-4 shrink-0 transition-transform', !openGroups[name] && '-rotate-90')}
							aria-hidden="true"
						/>
						<span class="min-w-0 flex-1">{name}</span>
						{#if count}
							<span class="font-normal whitespace-nowrap text-muted-foreground tabular-nums">
								{count}
							</span>
						{/if}
					</Collapsible.Trigger>
					<Collapsible.Content class="pt-1">
						{@render list(group.items)}
					</Collapsible.Content>
				</Collapsible.Root>
			{/if}
		{/each}
	</Card.Content>

	{#if progress && progress.total > 0 && progress.done === progress.total}
		<Card.Footer class="rounded-b-xl bg-green-50 dark:bg-green-900/20">
			<div class="flex items-center gap-2 text-green-700 dark:text-green-300">
				<CheckCircle2 class="h-5 w-5" aria-hidden="true" />
				<span class="font-medium">Tous les objectifs sont atteints !</span>
			</div>
		</Card.Footer>
	{/if}
</Card.Root>
