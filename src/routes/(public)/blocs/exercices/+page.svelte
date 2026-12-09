<!--
  /blocs/exercices — exercices Blocs publics (journal `blockly-playground`, PR 2c).
-->
<script lang="ts">
	import { Plus, BookOpen } from '@lucide/svelte';
	import SeoHead from '#lib/seo/SeoHead.svelte';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { LIBELLES_NIVEAUX, NIVEAUX_EXERCICE } from '#lib/shared/blockly/exercices/formulaire.ts';

	let { data } = $props();

	const filtres = [
		{ href: '/blocs/exercices', libelle: 'Tous', niveau: null },
		...NIVEAUX_EXERCICE.map((niveau) => ({
			href: `/blocs/exercices?niveau=${niveau}`,
			libelle: LIBELLES_NIVEAUX[niveau],
			niveau
		}))
	];
</script>

<SeoHead
	title="Exercices Blocs : programmer avec des blocs, vérifié tout de suite | Chiphre"
	description="Des exercices de programmation avec des blocs : écris le programme qui répond à la consigne, puis clique sur « Vérifier » pour savoir s’il est juste."
/>

<div class="mx-auto flex w-full max-w-3xl flex-col gap-6 px-4 py-6">
	<div class="flex flex-col gap-2">
		<h1 class="text-2xl font-bold">Exercices Blocs</h1>
		<p class="text-muted-foreground">
			Écris avec des blocs le programme que demande la consigne, puis clique sur « Vérifier » :
			Chiphre l’essaie sur plusieurs cas et te dit lesquels sont réussis. Pour programmer librement
			:
			<a href="/blocs" class="font-medium text-primary underline">Blocs</a>.
		</p>
	</div>

	{#if data.prof}
		<div class="flex flex-wrap gap-2">
			<Button href="/blocs/exercices/nouveau">
				<Plus class="size-4" aria-hidden="true" /> Nouvel exercice
			</Button>
			<Button variant="outline" href="/blocs/exercices/mes-exercices">
				<BookOpen class="size-4" aria-hidden="true" /> Mes exercices
			</Button>
		</div>
	{/if}

	<nav aria-label="Niveau" class="flex flex-wrap gap-2">
		{#each filtres as filtre (filtre.href)}
			<a
				href={filtre.href}
				aria-current={data.niveau === filtre.niveau ? 'page' : undefined}
				class="rounded-full border border-border px-3 py-1 text-sm {data.niveau === filtre.niveau
					? 'bg-primary text-primary-foreground'
					: 'hover:bg-muted'}"
			>
				{filtre.libelle}
			</a>
		{/each}
	</nav>

	{#if data.exercices.length === 0}
		<p class="rounded-lg border border-dashed border-border p-8 text-center text-muted-foreground">
			Aucun exercice public pour l’instant.
		</p>
	{:else}
		<ul class="flex flex-col gap-2">
			{#each data.exercices as exercice (exercice.id)}
				<li>
					<a
						href="/blocs/exercices/{exercice.id}"
						class="flex flex-wrap items-center justify-between gap-2 rounded-md border border-border bg-card p-3 hover:bg-muted"
					>
						<span class="font-medium">{exercice.title}</span>
						<Badge variant="outline">{LIBELLES_NIVEAUX[exercice.level]}</Badge>
					</a>
				</li>
			{/each}
		</ul>
		{#if data.total > data.exercices.length}
			<p class="text-sm text-muted-foreground">
				{data.exercices.length} exercices montrés sur {data.total}.
			</p>
		{/if}
	{/if}
</div>
