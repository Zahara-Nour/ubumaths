<!--
	Widget A — Grille élève × point du programme (points neufs, dans l'ordre de l'arbre).

	Affiche un badge FSRS par cellule (🆘 / 🔁 / ⏳ / ✅ / ◯).
	Toggles : "Trier par % acquise desc", "Tout le niveau".
	Mode projection (anonymisation) reçu via prop pour cohérence page.
-->
<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	import { projectionName, sortByProjection, type ProjectionNumbers } from './projection-names.ts';
	import { ArrowUpDown } from '@lucide/svelte';
	import { BADGE_LEGEND_ORDER, badgeMeta } from './curriculum-point-badge-meta';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Skeleton } from '#lib/components/ui/skeleton/index.ts';
	import InlineMarkdown from '#lib/components/markdown/InlineMarkdown.svelte';
	import { toPlainText } from '#lib/seo/site.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import * as Card from '#lib/components/ui/card/index.ts';
	import { studentFollowUpHref } from '#lib/navigation/return-links.ts';
	import type { CurriculumPointBadge } from '#lib/server/srs/curriculum-point-badge.ts';

	interface ClassStudent {
		id: string;
		display_name: string;
	}
	interface ClassCurriculumPoint {
		id: string;
		name: string;
		notion_name: string | null;
	}
	interface GridData {
		students: ClassStudent[];
		points: ClassCurriculumPoint[];
		cells: Record<string, CurriculumPointBadge>;
		columnStats: Record<string, { acquise_pct: number; remediate_pct: number }>;
	}

	interface Props {
		classId: string;
		anonymized?: boolean;
		/** Numéros du mode projection, communs à la page (V298) */
		projectionNumbers?: ProjectionNumbers;
		refreshNonce?: number;
	}

	let { classId, anonymized = false, projectionNumbers, refreshNonce = 0 }: Props = $props();

	let data = $state<GridData | null>(null);
	// En projection, lignes rangées par numéro : l'ordre alphabétique trahirait qui est qui
	const rows = $derived(
		anonymized
			? sortByProjection(data?.students ?? [], (s) => s.id, projectionNumbers)
			: (data?.students ?? [])
	);
	let loading = $state(false);
	let error = $state<string | null>(null);
	let sortByAcquired = $state(false);
	let includeAllCycle = $state(false);

	async function load() {
		loading = true;
		error = null;
		try {
			const url = `/api/teacher/classes/${classId}/analytics/knowledge-grid?includeAllCycle=${includeAllCycle}`;
			const res = await fetch(url);
			if (!res.ok) {
				const body = await res.json().catch(() => ({}));
				error = body.error ?? `Erreur ${res.status}`;
				return;
			}
			data = (await res.json()) as GridData;
		} catch (e) {
			error = e instanceof Error ? e.message : 'Erreur réseau';
		} finally {
			loading = false;
		}
	}

	$effect(() => {
		// Dependencies tracked: classId, includeAllCycle, refreshNonce.
		void classId;
		void includeAllCycle;
		void refreshNonce;
		void load();
	});

	const orderedPoints = $derived.by(() => {
		if (!data) return [];
		if (!sortByAcquired) return data.points;
		const stats = data.columnStats;
		return [...data.points].sort(
			(a, b) => (stats[b.id]?.acquise_pct ?? 0) - (stats[a.id]?.acquise_pct ?? 0)
		);
	});

	function displayName(s: ClassStudent, idx: number): string {
		return anonymized ? projectionName(projectionNumbers, s.id, idx) : s.display_name;
	}
</script>

<Card.Root>
	<Card.Header>
		<div class="flex flex-wrap items-center justify-between gap-2">
			<div>
				<Card.Title>Grille points × {lore.entities.student}s</Card.Title>
				<Card.Description
					>Où en est chaque {lore.entities.student} sur chaque point, d’après ses révisions.</Card.Description
				>
				<ul
					class="mt-2 flex flex-wrap gap-x-4 gap-y-1 text-xs text-muted-foreground"
					aria-label="Légende"
				>
					{#each BADGE_LEGEND_ORDER as badge (badge)}
						{@const meta = badgeMeta(badge)}
						{@const Icon = meta.icon}
						<li class="flex items-center gap-1">
							<Icon class="h-3.5 w-3.5 {meta.color}" aria-hidden="true" />
							{meta.label}
						</li>
					{/each}
				</ul>
			</div>
			<div class="flex flex-wrap items-center gap-3">
				<MyCheckbox bind:checked={includeAllCycle} label="Tout le niveau" />
				<Button
					variant="ghost"
					size="sm"
					onclick={() => (sortByAcquired = !sortByAcquired)}
					aria-pressed={sortByAcquired}
				>
					<ArrowUpDown class="mr-2 h-4 w-4" />
					{sortByAcquired ? 'Tri : % acquise' : 'Tri : ordre du programme'}
				</Button>
			</div>
		</div>
	</Card.Header>

	<Card.Content>
		{#if loading}
			<div class="space-y-2">
				<Skeleton class="h-8 w-full" />
				<Skeleton class="h-8 w-full" />
				<Skeleton class="h-8 w-full" />
			</div>
		{:else if error}
			<p class="text-sm text-destructive">⚠ {error}</p>
		{:else if !data || data.students.length === 0}
			<p class="py-8 text-center text-sm text-muted-foreground">
				Aucun {lore.entities.student} dans ce {lore.entities.class}.
			</p>
		{:else if orderedPoints.length === 0}
			<p class="py-8 text-center text-sm text-muted-foreground">
				Aucun point du programme travaillé pour le moment.
			</p>
		{:else}
			<div class="overflow-x-auto">
				<table
					class="w-full border-collapse text-sm"
					aria-label="Grille points × {lore.entities.student}s"
				>
					<thead>
						<tr class="border-b border-border">
							<th class="sticky left-0 z-10 bg-background px-2 py-2 text-left font-medium">
								{lore.entities.student}
							</th>
							{#each orderedPoints as point (point.id)}
								<th
									class="min-w-[3rem] px-1 py-2 text-center align-bottom text-xs font-normal"
									title={toPlainText(point.name)}
								>
									<div class="flex flex-col items-center gap-0.5">
										<span class="line-clamp-2 max-w-[5rem]"
											><InlineMarkdown content={point.name} /></span
										>
										{#if point.notion_name}
											<Badge variant="outline" class="text-[0.6rem]">{point.notion_name}</Badge>
										{/if}
									</div>
								</th>
							{/each}
						</tr>
					</thead>
					<tbody>
						{#each rows as student, idx (student.id)}
							<tr class="border-b border-border/50">
								<td
									class="sticky left-0 z-10 max-w-[10rem] truncate bg-background px-2 py-2 font-medium"
								>
									<!-- Pas de lien en projection : le suivi afficherait le vrai nom (R2) -->
									{#if anonymized}
										{displayName(student, idx)}
									{:else}
										<a
											class="underline-offset-4 hover:underline"
											href={studentFollowUpHref(student.id, classId)}>{displayName(student, idx)}</a
										>
									{/if}
								</td>
								{#each orderedPoints as point (point.id)}
									{@const badge = data.cells[`${student.id}:${point.id}`] ?? 'non_commencee'}
									{@const meta = badgeMeta(badge)}
									<td
										class="px-1 py-2 text-center {meta.color}"
										title={`${displayName(student, idx)} — ${toPlainText(point.name)} : ${meta.label}`}
									>
										<meta.icon class="mx-auto h-4 w-4" aria-label={meta.label} />
									</td>
								{/each}
							</tr>
						{/each}
					</tbody>
					<tfoot>
						<tr class="border-t-2 border-border bg-muted/30 text-xs">
							<td class="sticky left-0 z-10 bg-muted/30 px-2 py-2 font-medium">
								% acquise / % à remédier
							</td>
							{#each orderedPoints as point (point.id)}
								{@const stats = data.columnStats[point.id] ?? { acquise_pct: 0, remediate_pct: 0 }}
								<td class="px-1 py-2 text-center">
									<span class="text-emerald-600 dark:text-emerald-400">{stats.acquise_pct}%</span>
									<span class="text-muted-foreground"> / </span>
									<span class="text-red-600 dark:text-red-400">{stats.remediate_pct}%</span>
								</td>
							{/each}
						</tr>
					</tfoot>
				</table>
			</div>
		{/if}
	</Card.Content>
</Card.Root>
