<script lang="ts">
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import { CircleCheck, LifeBuoy, CircleDashed, Users } from '@lucide/svelte';
	import * as Card from '#lib/components/ui/card/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import MySelect from '#lib/components/MySelect.svelte';
	import { page } from '$app/state';
	import type { PageData } from './$types';

	let { data }: { data: PageData } = $props();

	let onlyStruggling = $state(false);

	// Distribution différenciée par groupes (ADR 0054, Q5) : filtre par groupe. `all` : tous les
	// élèves ; `rest` : ceux sans groupe ; sinon l'identifiant du groupe.
	const REST_LABEL = 'Reste de la classe';
	let groupFilter = $state('all');
	let hasGroups = $derived(data.groups.length > 0);
	let groupNameOf = $derived(new Map(data.groups.map((g) => [g.id, g.name])));
	let groupFilterItems = $derived([
		{ value: 'all', label: 'Tous les élèves' },
		{ value: 'rest', label: REST_LABEL },
		...data.groups.map((g) => ({ value: g.id, label: g.name }))
	]);

	let rows = $derived(
		data.students
			.filter((s) => !onlyStruggling || s.needsReview > 0)
			.filter(
				(s) =>
					groupFilter === 'all' ||
					(groupFilter === 'rest' ? s.groupId === null : s.groupId === groupFilter)
			)
	);

	function relativeDate(iso: string | null): string {
		if (!iso) return '—';
		const days = Math.floor((Date.now() - Date.parse(iso)) / 86_400_000);
		if (days <= 0) return "aujourd'hui";
		if (days === 1) return 'hier';
		if (days < 30) return `il y a ${days} j`;
		return new Date(iso).toLocaleDateString('fr-FR');
	}

	/** Part des exercices de SA fiche positionnés, en pourcentage. */
	function progressPct(untouched: number, exerciseCount: number): number {
		if (exerciseCount === 0) return 0;
		return Math.round(((exerciseCount - untouched) / exerciseCount) * 100);
	}
</script>

<svelte:head><title>Avancement — {data.worksheetTitle} | Chiphre</title></svelte:head>

<div class="container mx-auto max-w-4xl space-y-6 p-4">
	<div>
		<BackLink
			href={`/dashboard/teacher/contenu/worksheets/${page.params.id}`}
			label="Retour à la fiche"
		/>
		<h1 class="text-2xl font-bold tracking-tight">
			Avancement — {data.assignmentTitle ?? data.worksheetTitle}
		</h1>
		<p class="text-sm text-muted-foreground">
			{#if data.className}{data.className} ·{/if}
			{#if hasGroups}
				{data.groups.length + 1} fiches (reste de la classe et {data.groups.length}
				{data.groups.length > 1 ? 'groupes' : 'groupe'})
			{:else}
				{data.exerciseCount}
				{data.exerciseCount > 1 ? 'exercices' : 'exercice'}
			{/if}
		</p>
	</div>

	{#if data.students.length === 0}
		<div class="rounded-lg border border-dashed p-10 text-center text-muted-foreground">
			Aucun élève concerné par cette assignation.
		</div>
	{:else}
		<!-- L'auto-évaluation est déclarative : elle dit ce que l'élève pense avoir
			 acquis, pas ce qu'il a réussi. C'est un signal d'alerte, pas une note. -->
		<div class="grid grid-cols-2 gap-3 sm:grid-cols-4">
			<Card.Root>
				<Card.Content class="p-4">
					<div class="flex items-center gap-2 text-muted-foreground">
						<Users class="h-4 w-4" />
						<span class="text-xs">Élèves</span>
					</div>
					<div class="mt-1 text-2xl font-bold tabular-nums">{data.stats.total}</div>
				</Card.Content>
			</Card.Root>
			<Card.Root>
				<Card.Content class="p-4">
					<div class="flex items-center gap-2 text-muted-foreground">
						<CircleDashed class="h-4 w-4" />
						<span class="text-xs">Commencé</span>
					</div>
					<div class="mt-1 text-2xl font-bold tabular-nums">{data.stats.started}</div>
				</Card.Content>
			</Card.Root>
			<Card.Root>
				<Card.Content class="p-4">
					<div class="flex items-center gap-2 text-green-700 dark:text-green-400">
						<CircleCheck class="h-4 w-4" />
						<span class="text-xs">Terminé</span>
					</div>
					<div class="mt-1 text-2xl font-bold tabular-nums">{data.stats.completed}</div>
				</Card.Content>
			</Card.Root>
			<Card.Root>
				<Card.Content class="p-4">
					<div class="flex items-center gap-2 text-red-700 dark:text-red-400">
						<LifeBuoy class="h-4 w-4" />
						<span class="text-xs">À aider</span>
					</div>
					<div class="mt-1 text-2xl font-bold tabular-nums">{data.stats.struggling}</div>
				</Card.Content>
			</Card.Root>
		</div>

		<div class="flex flex-wrap items-center justify-between gap-3">
			<div class="flex flex-wrap items-center gap-3">
				<MyCheckbox bind:checked={onlyStruggling} label="Seulement ceux à aider" />
				{#if hasGroups}
					<MySelect
						type="single"
						bind:value={groupFilter}
						items={groupFilterItems}
						triggerAriaLabel="Groupe"
						fitContent
					/>
				{/if}
			</div>
			<span class="text-xs text-muted-foreground">
				Trié : ceux qui ont besoin d'attention d'abord
			</span>
		</div>

		<div class="overflow-x-auto rounded-lg border bg-card">
			<table class="w-full text-sm">
				<thead>
					<tr class="border-b bg-muted/40 text-left text-xs text-muted-foreground">
						<th class="px-4 py-2 font-medium">Élève</th>
						{#if hasGroups}
							<th class="px-4 py-2 font-medium">Groupe</th>
						{/if}
						<th class="px-4 py-2 font-medium">Avancement</th>
						<th class="px-4 py-2 text-right font-medium">Maîtrisé</th>
						<th class="px-4 py-2 text-right font-medium">À retravailler</th>
						<th class="px-4 py-2 text-right font-medium">Dernière activité</th>
					</tr>
				</thead>
				<tbody>
					{#each rows as row (row.studentId)}
						<tr class="border-b last:border-b-0">
							<td class="px-4 py-2 font-medium">
								{row.displayName}
								{#if row.masteryHidden}
									<span class="block text-xs font-normal text-muted-foreground">
										Hors classe : auto-évaluation non visible
									</span>
								{/if}
							</td>
							{#if hasGroups}
								<td class="px-4 py-2 text-xs text-muted-foreground">
									{row.groupId ? (groupNameOf.get(row.groupId) ?? '—') : REST_LABEL}
								</td>
							{/if}
							<td class="px-4 py-2">
								<div class="flex items-center gap-2">
									<div class="h-2 w-24 overflow-hidden rounded-full bg-muted">
										<div
											class="h-full rounded-full bg-primary"
											style="width: {progressPct(row.untouched, row.exerciseCount)}%"
										></div>
									</div>
									<span class="text-xs text-muted-foreground tabular-nums">
										{row.exerciseCount - row.untouched}/{row.exerciseCount}
									</span>
								</div>
							</td>
							<td class="px-4 py-2 text-right tabular-nums">{row.mastered}</td>
							<td class="px-4 py-2 text-right">
								{#if row.needsReview > 0}
									<Badge variant="destructive" class="tabular-nums">{row.needsReview}</Badge>
								{:else}
									<span class="text-muted-foreground">—</span>
								{/if}
							</td>
							<td class="px-4 py-2 text-right text-xs text-muted-foreground">
								{relativeDate(row.lastActivityAt)}
							</td>
						</tr>
					{/each}
				</tbody>
			</table>
		</div>

		<p class="text-xs text-muted-foreground">
			L'avancement vient de l'auto-évaluation que l'élève pose exercice par exercice dans sa vue
			fiche. C'est une déclaration, pas une correction : lis-la comme un signal d'alerte.
		</p>
	{/if}
</div>
