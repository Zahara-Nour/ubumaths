<!--
	Widget E — Top points du programme à remédier dans la classe.

	Liste triée % {À remédier + À renforcer} desc.
	Fenêtre du point au clic : élèves concernés, erreurs de la classe (PointDetailsModal).
-->
<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	import { Users } from '@lucide/svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import InlineMarkdown from '#lib/components/markdown/InlineMarkdown.svelte';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { Skeleton } from '#lib/components/ui/skeleton/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import { Progress } from '#lib/components/ui/progress/index.ts';
	import PointDetailsModal from './PointDetailsModal.svelte';
	import { projectionName, sortByProjection, type ProjectionNumbers } from './projection-names.ts';

	interface StudentRef {
		student_id: string;
		display_name: string;
		badge: string;
	}
	interface TopRow {
		point_id: string;
		point_name: string;
		notion_name: string | null;
		students_concerned: StudentRef[];
		remediate_pct: number;
	}

	interface Props {
		classId: string;
		/** Mode projection : la fenêtre « Voir » ne nomme personne (V298) */
		anonymized?: boolean;
		projectionNumbers?: ProjectionNumbers;
		refreshNonce?: number;
	}

	let { classId, anonymized = false, projectionNumbers, refreshNonce = 0 }: Props = $props();

	let rows = $state<TopRow[]>([]);
	let loading = $state(false);
	let error = $state<string | null>(null);

	let modalOpen = $state(false);
	let modalTitle = $state('');
	let modalPointId = $state('');
	let modalRow = $state<TopRow | null>(null);
	// Dérivée de la ligne ouverte : basculer la projection renomme aussi la fenêtre
	const modalStudents = $derived(
		(anonymized
			? sortByProjection(modalRow?.students_concerned ?? [], (s) => s.student_id, projectionNumbers)
			: (modalRow?.students_concerned ?? [])
		).map((s, idx) => ({
			student_id: s.student_id,
			display_name: anonymized
				? projectionName(projectionNumbers, s.student_id, idx)
				: s.display_name,
			caption: badgeLabel(s.badge)
		}))
	);

	async function load() {
		loading = true;
		error = null;
		try {
			const res = await fetch(
				`/api/teacher/classes/${classId}/analytics/knowledge-top-remediate?topN=10`
			);
			if (!res.ok) {
				const body = await res.json().catch(() => ({}));
				error = body.error ?? `Erreur ${res.status}`;
				return;
			}
			const data = (await res.json()) as { rows: TopRow[] };
			rows = data.rows;
		} catch (e) {
			error = e instanceof Error ? e.message : 'Erreur réseau';
		} finally {
			loading = false;
		}
	}

	$effect(() => {
		void classId;
		void refreshNonce;
		void load();
	});

	function openModal(row: TopRow) {
		modalTitle = row.point_name;
		modalPointId = row.point_id;
		modalRow = row;
		modalOpen = true;
	}

	function badgeLabel(badge: string): string {
		return (
			{
				a_remedier: '🆘 À remédier',
				a_renforcer: '🔁 À renforcer',
				en_apprentissage: '⏳ En apprentissage',
				acquise_en_memoire: '✅ Acquise',
				non_commencee: '◯ Non commencée'
			}[badge] ?? badge
		);
	}
</script>

<Card.Root>
	<Card.Header>
		<Card.Title>Top points à remédier</Card.Title>
		<Card.Description
			>Points du programme où le pourcentage de {lore.entities.student}s en difficulté est le plus
			élevé.</Card.Description
		>
	</Card.Header>

	<Card.Content>
		{#if loading}
			<div class="space-y-2">
				<Skeleton class="h-12 w-full" />
				<Skeleton class="h-12 w-full" />
				<Skeleton class="h-12 w-full" />
			</div>
		{:else if error}
			<p class="text-sm text-destructive">⚠ {error}</p>
		{:else if rows.length === 0}
			<p class="py-8 text-center text-sm text-muted-foreground">
				Bravo, votre {lore.entities.class} ne présente aucun point à remédier 🎉
			</p>
		{:else}
			<ul class="space-y-3">
				{#each rows as row (row.point_id)}
					<li class="rounded-md border border-border p-3">
						<div class="flex items-center justify-between gap-2">
							<div class="min-w-0 flex-1">
								<div class="flex items-center gap-2">
									<span class="truncate font-medium"
										><InlineMarkdown content={row.point_name} /></span
									>
									{#if row.notion_name}
										<Badge variant="outline" class="text-xs">{row.notion_name}</Badge>
									{/if}
								</div>
								<Progress value={row.remediate_pct} class="mt-2 h-2" />
								<p class="mt-1 text-xs text-muted-foreground">
									{row.remediate_pct}% des {lore.entities.student}s concernés ({row
										.students_concerned.length}
									{lore.entities.student}{row.students_concerned.length > 1 ? 's' : ''})
								</p>
							</div>
							<Button variant="outline" size="sm" onclick={() => openModal(row)}>
								<Users class="mr-1 h-4 w-4" />
								Voir
							</Button>
						</div>
					</li>
				{/each}
			</ul>
		{/if}
	</Card.Content>
</Card.Root>

{#key `${classId}:${modalPointId}`}
	<PointDetailsModal
		bind:open={modalOpen}
		{classId}
		pointId={modalPointId}
		title={modalTitle}
		students={modalStudents}
		{anonymized}
	/>
{/key}
