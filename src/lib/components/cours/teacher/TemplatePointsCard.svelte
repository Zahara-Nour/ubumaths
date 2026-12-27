<!--
	Points du programme d'un modèle de chapitre (ADR 0055)
	======================================================

	La carte montre les points que le chapitre traite, et eux seuls, dans l'ordre
	du programme (branche > notion > point). « Modifier les points » ouvre tout le
	programme des niveaux du modèle, à cocher. Un point déjà relié à un autre de ses modèles le
	dit (« aussi dans… ») sans l'interdire. Balisage seulement : rien n'est coché
	dans le suivi du programme des classes.
-->

<script lang="ts">
	import {
		Card,
		CardContent,
		CardDescription,
		CardHeader,
		CardTitle
	} from '#lib/components/ui/card/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import ProgrammePointLabel from '#lib/components/programme/ProgrammePointLabel.svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { formatGradeShort } from '#lib/utils/grades.ts';
	import type { GradeCode } from '#lib/types/grades.ts';
	import {
		filterTreePoints,
		type ProgrammeBranch,
		type ProgrammeNotion
	} from '#lib/utils/programme-tree.ts';
	import { ChevronDown, ChevronRight } from '@lucide/svelte';

	// Types
	interface ProgrammeGrade {
		grade: string;
		tree: ProgrammeBranch[];
	}

	let {
		templateId,
		linkedPointIds,
		grades,
		otherTemplatesByPoint
	}: {
		templateId: string;
		linkedPointIds: string[];
		grades: ProgrammeGrade[];
		otherTemplatesByPoint: Record<string, string[]>;
	} = $props();

	// Variables
	/** Points reliés, mis à jour aussitôt le clic (puis rétabli si l'API refuse). */
	// Instantané voulu : l'état local suit les clics, pas la prop.
	// svelte-ignore state_referenced_locally
	const initialLinked = linkedPointIds;
	let linked = $state<Record<string, boolean>>(
		Object.fromEntries(initialLinked.map((id) => [id, true]))
	);
	/** Points dont la requête est en cours. */
	let pending = $state<Record<string, boolean>>({});
	let openBranches = $state<Record<string, boolean>>({});
	let openNotions = $state<Record<string, boolean>>({});

	/** Vrai : tout le programme, à cocher. Faux : les seuls points reliés. */
	let editing = $state(false);

	const linkedCount = $derived(Object.values(linked).filter(Boolean).length);
	/** Le programme réduit aux points reliés ; un niveau sans point relié disparaît. */
	const linkedGrades = $derived(
		grades
			.map(({ grade, tree }) => ({
				grade,
				tree: filterTreePoints(tree, (point) => linked[point.id] === true)
			}))
			.filter(({ tree }) => tree.length > 0)
	);
	const shownGrades = $derived(editing ? grades : linkedGrades);

	// Functions
	function countLinked(notions: ProgrammeNotion[]): { linked: number; total: number } {
		let total = 0;
		let count = 0;
		for (const notion of notions) {
			for (const point of notion.points) {
				total += 1;
				if (linked[point.id]) count += 1;
			}
		}
		return { linked: count, total };
	}

	async function callApi(method: 'POST' | 'DELETE', pointId: string): Promise<boolean> {
		const base = `/api/teacher/chapter-templates/${templateId}/points`;
		try {
			const res =
				method === 'POST'
					? await fetch(base, {
							method,
							headers: { 'Content-Type': 'application/json' },
							body: JSON.stringify({ point_id: pointId })
						})
					: await fetch(`${base}?point_id=${pointId}`, { method });
			if (!res.ok) {
				const body = await res.json().catch(() => ({}));
				toaster.error(body?.error ?? body?.message ?? 'Une erreur est survenue');
				return false;
			}
			return true;
		} catch {
			toaster.error('Erreur réseau');
			return false;
		}
	}

	async function toggle(pointId: string) {
		// Un second clic pendant la requête l'écraserait au retour d'un échec.
		if (pending[pointId]) return;
		pending = { ...pending, [pointId]: true };
		const wasLinked = linked[pointId] === true;
		linked = { ...linked, [pointId]: !wasLinked };
		const ok = await callApi(wasLinked ? 'DELETE' : 'POST', pointId);
		if (!ok) linked = { ...linked, [pointId]: wasLinked };
		pending = { ...pending, [pointId]: false };
	}
</script>

{#snippet otherTemplates(pointId: string, className: string)}
	{@const others = otherTemplatesByPoint[pointId] ?? []}
	{#if others.length > 0}
		<p class="text-xs text-muted-foreground {className}">Aussi dans : {others.join(' · ')}</p>
	{/if}
{/snippet}

<Card>
	<CardHeader>
		<CardTitle>Points du programme</CardTitle>
		<CardDescription>
			Les points que ce chapitre traite, pour composer ses séries. Ils ne cochent rien dans le suivi
			du programme des classes.
			<span class="font-medium text-foreground">
				{linkedCount === 0
					? 'Aucun point relié.'
					: linkedCount === 1
						? '1 point relié.'
						: `${linkedCount} points reliés.`}
			</span>
		</CardDescription>
	</CardHeader>
	<CardContent class="space-y-4">
		{#if grades.length === 0}
			<p class="text-sm text-muted-foreground">Aucun point du programme pour ces niveaux.</p>
		{:else}
			<Button variant="outline" size="sm" onclick={() => (editing = !editing)}>
				{editing ? 'Terminer' : linkedCount === 0 ? 'Choisir les points' : 'Modifier les points'}
			</Button>
		{/if}
		{#each shownGrades as { grade, tree } (grade)}
			{#if grades.length > 1}
				<p class="text-sm font-semibold text-muted-foreground">
					{formatGradeShort(grade as GradeCode)}
				</p>
			{/if}
			{#if editing}
				<div class="space-y-1">
					{#each tree as branch (branch.id)}
						{@const branchKey = `${grade}:${branch.id}`}
						{@const branchCount = countLinked(branch.notions)}
						<div class="rounded-md border">
							<button
								type="button"
								class="flex w-full items-center gap-2 p-2 text-left text-sm font-medium"
								aria-expanded={openBranches[branchKey] === true}
								onclick={() => (openBranches[branchKey] = !openBranches[branchKey])}
							>
								{#if openBranches[branchKey]}
									<ChevronDown class="h-4 w-4 shrink-0 text-muted-foreground" />
								{:else}
									<ChevronRight class="h-4 w-4 shrink-0 text-muted-foreground" />
								{/if}
								<span class="flex-1">{branch.name}</span>
								<span class="text-xs font-normal text-muted-foreground">
									{branchCount.linked} / {branchCount.total}
								</span>
							</button>
							{#if openBranches[branchKey]}
								<div class="space-y-1 border-t p-2 pl-4">
									{#each branch.notions as notion (notion.id)}
										{@const notionKey = `${grade}:${notion.id}`}
										{@const notionCount = countLinked([notion])}
										<div>
											<button
												type="button"
												class="flex w-full items-center gap-2 py-1 text-left text-sm"
												aria-expanded={openNotions[notionKey] === true}
												onclick={() => (openNotions[notionKey] = !openNotions[notionKey])}
											>
												{#if openNotions[notionKey]}
													<ChevronDown class="h-4 w-4 shrink-0 text-muted-foreground" />
												{:else}
													<ChevronRight class="h-4 w-4 shrink-0 text-muted-foreground" />
												{/if}
												<span class="flex-1 font-medium">{notion.name}</span>
												<span class="text-xs text-muted-foreground">
													{notionCount.linked} / {notionCount.total}
												</span>
											</button>
											{#if openNotions[notionKey]}
												<div class="space-y-2 py-1 pl-6">
													{#each notion.points as point (point.id)}
														<div>
															<MyCheckbox
																checked={linked[point.id] === true}
																disabled={pending[point.id] === true}
																onchange={() => toggle(point.id)}
															>
																<span class="mr-1 text-xs text-muted-foreground">{point.code}</span>
																<ProgrammePointLabel {point} />
															</MyCheckbox>
															{@render otherTemplates(point.id, 'pl-6')}
														</div>
													{/each}
												</div>
											{/if}
										</div>
									{/each}
								</div>
							{/if}
						</div>
					{/each}
				</div>
			{:else}
				{#each tree as branch (branch.id)}
					<div class="space-y-2">
						<p class="text-sm font-medium">{branch.name}</p>
						{#each branch.notions as notion (notion.id)}
							{@const notionKey = `${grade}:${notion.id}`}
							<div>
								<button
									type="button"
									class="flex w-full items-center gap-2 py-1 text-left text-sm"
									aria-expanded={openNotions[notionKey] === true}
									onclick={() => (openNotions[notionKey] = !openNotions[notionKey])}
								>
									{#if openNotions[notionKey]}
										<ChevronDown class="h-4 w-4 shrink-0 text-muted-foreground" />
									{:else}
										<ChevronRight class="h-4 w-4 shrink-0 text-muted-foreground" />
									{/if}
									<span class="flex-1">{notion.name}</span>
									<span class="text-xs text-muted-foreground">
										{notion.points.length === 1 ? '1 point' : `${notion.points.length} points`}
									</span>
								</button>
								{#if openNotions[notionKey]}
									<ul class="space-y-1 py-1 pl-6">
										{#each notion.points as point (point.id)}
											<li class="text-sm">
												<span class="mr-1 text-xs text-muted-foreground">{point.code}</span>
												<ProgrammePointLabel {point} />
												{@render otherTemplates(point.id, '')}
											</li>
										{/each}
									</ul>
								{/if}
							</div>
						{/each}
					</div>
				{/each}
			{/if}
		{/each}
	</CardContent>
</Card>
