<!--
	StudentProgressTable Component
	==============================

	Le tableau du prof : une ligne par élève, une colonne par objectif PUBLIÉ. Un
	objectif préparé ou masqué, que l'élève ne voit pas, n'est ni montré ni compté.

	- Objectif qui a des modèles « me tester » publiés : état CALCULÉ (gris pas
	  commencé, orange commencé, vert tous réussis) avec « 2/4 », mêmes couleurs
	  que `ChapterCheckTable` ;
	- objectif sans modèle : la case que l'élève coche lui-même.

	@module components/cours/teacher/StudentProgressTable
-->
<script lang="ts">
	import type {
		ChapterChecklistItem,
		ObjectiveMastery,
		SeriesMastery
	} from '#lib/types/chapters.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import * as Table from '#lib/components/ui/table/index.ts';
	import { Progress } from '#lib/components/ui/progress/index.ts';
	import { cn } from '#lib/utils.ts';
	import { Check, X, Users } from '@lucide/svelte';

	// Props
	interface Student {
		id: string;
		name: string;
	}

	// Progress data structure from getStudentChecklistProgress
	interface StudentProgress {
		studentId: string;
		items: (ChapterChecklistItem & { isCompleted: boolean; completedAt: string | null })[];
	}

	interface Props {
		students: Student[];
		/** Tous les objectifs du chapitre ; seuls les publiés sont montrés et comptés. */
		checklistItems: ChapterChecklistItem[];
		progress: StudentProgress[];
		/** État calculé des objectifs qui ont des modèles « me tester ». */
		mastery: ObjectiveMastery;
	}

	type MasteryStatus = 'not-started' | 'started' | 'mastered';

	// Constantes
	/** Texte lisible (4,5:1), comme `ChapterCheckTable`. */
	const CELL_BY_STATUS: Record<MasteryStatus, string> = {
		'not-started': 'bg-muted/60 text-muted-foreground',
		started: 'bg-warning/25 text-amber-800 dark:text-amber-200',
		mastered: 'bg-success/30 text-green-800 dark:text-green-200'
	};
	const STATUS_LABELS: Record<MasteryStatus, string> = {
		'not-started': 'pas commencé',
		started: 'commencé',
		mastered: 'réussi'
	};

	let { students, checklistItems, progress, mastery }: Props = $props();

	/** Objectifs publiés, dans l'ordre d'affichage. */
	const publishedItems = $derived(
		checklistItems
			.filter((item) => !item.hidden && item.publishedAt !== null)
			.sort((a, b) => a.displayOrder - b.displayOrder)
	);

	const computedIds = $derived(new Set(mastery.computedIds));
	const hasComputedItem = $derived(publishedItems.some((item) => computedIds.has(item.id)));

	/** Cases cochées par les élèves, « élève-objectif ». */
	const checkedKeys = $derived(
		new Set(
			progress.flatMap((p) =>
				p.items.filter((item) => item.isCompleted).map((item) => `${p.studentId}-${item.id}`)
			)
		)
	);

	/** Réponses illisibles : aucun pourcentage qui compterait un objectif calculé. */
	const overallCompletion = $derived(
		percent(students.flatMap((s) => publishedItems.map((i) => isAcquired(s.id, i.id))))
	);

	// Functions
	function masteryOf(studentId: string, itemId: string): SeriesMastery | null {
		return mastery.byStudent[studentId]?.[itemId] ?? null;
	}

	/** Objectif acquis : tous ses modèles réussis, ou coché s'il n'en a pas ; `null` = illisible. */
	function isAcquired(studentId: string, itemId: string): boolean | null {
		if (!computedIds.has(itemId)) return checkedKeys.has(`${studentId}-${itemId}`);
		const m = masteryOf(studentId, itemId);
		return m && m.mastered === m.total;
	}

	function percent(acquired: (boolean | null)[]): number | null {
		if (acquired.length === 0) return 0;
		if (acquired.includes(null)) return null;
		return Math.round((acquired.filter(Boolean).length / acquired.length) * 100);
	}

	function getStudentCompletionPercent(studentId: string): number | null {
		return percent(publishedItems.map((item) => isAcquired(studentId, item.id)));
	}

	function getItemCompletionPercent(itemId: string): number | null {
		return percent(students.map((student) => isAcquired(student.id, itemId)));
	}

	function statusOf(m: SeriesMastery): MasteryStatus {
		if (m.mastered === m.total) return 'mastered';
		return m.started ? 'started' : 'not-started';
	}

	function percentLabel(value: number | null): string {
		return value === null ? '–' : `${value}%`;
	}

	// Sort students by name
	const sortedStudents = $derived([...students].sort((a, b) => a.name.localeCompare(b.name, 'fr')));

	// Color for percentage
	function getPercentColor(percent: number | null): string {
		if (percent === null) return 'text-muted-foreground';
		if (percent >= 80) return 'text-green-600 dark:text-green-400';
		if (percent >= 50) return 'text-orange-600 dark:text-orange-400';
		return 'text-red-600 dark:text-red-400';
	}
</script>

<Card.Root>
	<Card.Header>
		<div class="flex items-center justify-between">
			<div class="flex items-center gap-2">
				<Users class="h-5 w-5 text-primary" />
				<Card.Title>Progression des élèves</Card.Title>
			</div>
			<div class="flex items-center gap-4 text-sm">
				<span class="text-muted-foreground">
					{students.length} élève{students.length > 1 ? 's' : ''}
				</span>
				{#if publishedItems.length > 0}
					<span class={cn('font-medium', getPercentColor(overallCompletion))}>
						{percentLabel(overallCompletion)} global
					</span>
				{/if}
			</div>
		</div>
	</Card.Header>

	<Card.Content>
		{#if students.length === 0}
			<p class="py-6 text-center text-sm text-muted-foreground">Aucun élève dans cette classe.</p>
		{:else if publishedItems.length === 0}
			<p class="py-6 text-center text-sm text-muted-foreground">
				Aucun objectif publié dans ce chapitre.
			</p>
		{:else}
			{#if mastery.unavailable}
				<p class="mb-2 text-sm text-muted-foreground">Progression indisponible</p>
			{/if}
			<div class="overflow-x-auto">
				<Table.Root>
					<Table.Header>
						<Table.Row>
							<Table.Head class="sticky left-0 z-10 min-w-[150px] bg-card">Élève</Table.Head>
							{#each publishedItems as item (item.id)}
								<Table.Head class="min-w-[80px] text-center">
									<div class="flex flex-col items-center gap-1">
										<span class="line-clamp-2 text-xs" title={item.content}>
											{item.content.length > 20
												? item.content.substring(0, 20) + '...'
												: item.content}
										</span>
										<span class={cn('text-xs', getPercentColor(getItemCompletionPercent(item.id)))}>
											{percentLabel(getItemCompletionPercent(item.id))}
										</span>
									</div>
								</Table.Head>
							{/each}
							<Table.Head class="sticky right-0 z-10 min-w-[100px] bg-card text-center">
								Total
							</Table.Head>
						</Table.Row>
					</Table.Header>

					<Table.Body>
						{#each sortedStudents as student (student.id)}
							{@const completionPercent = getStudentCompletionPercent(student.id)}
							<Table.Row>
								<Table.Cell class="sticky left-0 z-10 bg-card font-medium">
									{student.name}
								</Table.Cell>

								{#each publishedItems as item (item.id)}
									<Table.Cell class="text-center">
										{#if computedIds.has(item.id)}
											{@const m = masteryOf(student.id, item.id)}
											{#if m}
												{@const status = statusOf(m)}
												<span
													class={[
														'inline-block min-w-10 rounded px-1 py-0.5 text-xs whitespace-nowrap tabular-nums',
														CELL_BY_STATUS[status]
													]}
													data-mastery={status}
													title="{student.name} · {item.content} : {STATUS_LABELS[status]}"
												>
													{m.mastered}/{m.total}
													<span class="sr-only">modèles réussis, {STATUS_LABELS[status]}</span>
												</span>
											{:else}
												<span class="text-muted-foreground" aria-hidden="true">–</span>
												<span class="sr-only">Progression indisponible</span>
											{/if}
										{:else if isAcquired(student.id, item.id)}
											<div class="flex justify-center">
												<div class="rounded-full bg-green-100 p-1 dark:bg-green-900/30">
													<Check class="h-4 w-4 text-green-600 dark:text-green-400" />
												</div>
											</div>
										{:else}
											<div class="flex justify-center">
												<div class="rounded-full bg-muted p-1">
													<X class="h-4 w-4 text-muted-foreground/50" />
												</div>
											</div>
										{/if}
									</Table.Cell>
								{/each}

								<Table.Cell class="sticky right-0 z-10 bg-card">
									<div class="flex flex-col items-center gap-1">
										<span class={cn('font-bold', getPercentColor(completionPercent))}>
											{percentLabel(completionPercent)}
										</span>
										{#if completionPercent !== null}
											<Progress value={completionPercent} max={100} class="h-1.5 w-16" />
										{/if}
									</div>
								</Table.Cell>
							</Table.Row>
						{/each}
					</Table.Body>
				</Table.Root>
			</div>

			<!-- Legend -->
			<div
				class="mt-4 flex flex-wrap items-center justify-center gap-6 border-t pt-4 text-sm text-muted-foreground"
			>
				{#if hasComputedItem}
					<div class="flex items-center gap-2">
						<span class={['rounded px-1 py-0.5 text-xs tabular-nums', CELL_BY_STATUS.started]}>
							2/4
						</span>
						<span>Questions réussies</span>
					</div>
				{/if}
				<div class="flex items-center gap-2">
					<div class="rounded-full bg-green-100 p-1 dark:bg-green-900/30">
						<Check class="h-3 w-3 text-green-600 dark:text-green-400" />
					</div>
					<span>Coché par l’élève</span>
				</div>
				<div class="flex items-center gap-2">
					<div class="rounded-full bg-muted p-1">
						<X class="h-3 w-3 text-muted-foreground/50" />
					</div>
					<span>Non coché</span>
				</div>
			</div>
		{/if}
	</Card.Content>
</Card.Root>
