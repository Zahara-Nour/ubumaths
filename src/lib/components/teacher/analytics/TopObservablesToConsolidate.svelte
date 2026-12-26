<!--
	Widget G — Top observables famille B où le % minus est le plus élevé.
-->
<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	import { Users } from '@lucide/svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { Skeleton } from '#lib/components/ui/skeleton/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import { Progress } from '#lib/components/ui/progress/index.ts';
	import AnalyticsModal from './AnalyticsModal.svelte';
	import { projectionName, sortByProjection, type ProjectionNumbers } from './projection-names.ts';

	interface StudentRef {
		student_id: string;
		display_name: string;
		last_attempt_at: string | null;
	}
	interface TopRow {
		observable_id: string;
		observable_code: string | null;
		observable_name: string;
		subdimension_letter: string | null;
		subdimension_name: string | null;
		competence_code: string | null;
		students_concerned: StudentRef[];
		students_total: number;
		minus_pct: number;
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
			caption: s.last_attempt_at ? new Date(s.last_attempt_at).toLocaleDateString('fr-FR') : '—'
		}))
	);

	async function load() {
		loading = true;
		error = null;
		try {
			const res = await fetch(
				`/api/teacher/classes/${classId}/analytics/competence-top-consolidate?topN=10`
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
		modalTitle = row.observable_name;
		modalRow = row;
		modalOpen = true;
	}
</script>

<Card.Root>
	<Card.Header>
		<Card.Title>Top observables à consolider</Card.Title>
		<Card.Description
			>Observables des compétences avec le plus haut % en difficulté.</Card.Description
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
				Bravo, tous les observables observés sont validés 🎉
			</p>
		{:else}
			<ul class="space-y-3">
				{#each rows as row (row.observable_id)}
					<li class="rounded-md border border-border p-3">
						<div class="flex items-center justify-between gap-2">
							<div class="min-w-0 flex-1">
								<div class="flex items-center gap-2">
									<span class="truncate font-medium">{row.observable_name}</span>
									{#if row.observable_code}
										<Badge variant="outline" class="text-xs">{row.observable_code}</Badge>
									{/if}
									{#if row.competence_code}
										<Badge variant="secondary" class="text-xs">{row.competence_code}</Badge>
									{/if}
								</div>
								<Progress value={row.minus_pct} class="mt-2 h-2" />
								<p class="mt-1 text-xs text-muted-foreground">
									{row.minus_pct} % des {lore.entities.student}s observés en difficulté ({row
										.students_concerned.length} sur {row.students_total})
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

<AnalyticsModal
	bind:open={modalOpen}
	title={modalTitle}
	description="{lore.entities.student}s observés en difficulté sur cet observable."
	students={modalStudents}
/>
