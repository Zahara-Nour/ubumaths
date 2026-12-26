<script lang="ts">
	import { onMount } from 'svelte';
	import type { Component } from 'svelte';
	import type { PageData } from './$types';
	import SeoHead from '#lib/seo/SeoHead.svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import AddConstructionToJournalDialog from '#lib/components/journal/AddConstructionToJournalDialog.svelte';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { goto } from '$app/navigation';
	import { Edit, Trash2, Globe, Lock, Calendar } from '@lucide/svelte';

	let { data }: { data: PageData } = $props();

	// Lazy load DSL player (uses $state, can't SSR)
	let DslPlayer = $state<Component<{
		script: string;
		showGrid?: boolean;
		showControls?: boolean;
	}> | null>(null);

	onMount(async () => {
		if (data.construction.dsl_script) {
			const mod = await import('#lib/constructions-v2/components/ConstructionPlayer.svelte');
			DslPlayer = mod.default;
		}
	});

	async function handleDelete() {
		if (
			!confirm(
				`Êtes-vous sûr de vouloir supprimer la construction "${data.construction.title}" ?\n\nCette action est irréversible.`
			)
		) {
			return;
		}

		try {
			const response = await fetch(`/api/constructions/${data.construction.id}`, {
				method: 'DELETE'
			});

			if (response.ok) {
				toaster.success('Construction supprimée');
				goto('/constructions');
			} else {
				const result = await response.json();
				toaster.error(result.message || 'Erreur lors de la suppression');
			}
		} catch (err: unknown) {
			console.error('Delete error:', err);
			toaster.error('Erreur de connexion');
		}
	}

	// `created_at` est nullable en base : tiret plutôt qu'une « Invalid Date ».
	function formatDate(dateStr: string | null): string {
		if (!dateStr) return '—';
		return new Date(dateStr).toLocaleDateString('fr-FR', {
			day: 'numeric',
			month: 'long',
			year: 'numeric'
		});
	}
</script>

<SeoHead
	title="{data.construction.title} : construction géométrique animée | Chiphre"
	description={data.construction.description ||
		`${data.construction.title} : construction géométrique jouée pas à pas, avec les instruments.`}
	noindex={!data.construction.is_public}
/>

<div class="container mx-auto max-w-6xl p-4 sm:p-6">
	<div class="mb-6 flex flex-col gap-4 sm:flex-row sm:items-start sm:justify-between">
		<div class="flex flex-col gap-4">
			<BackLink href="/constructions" label="Retour aux constructions" class="mb-0 self-start" />

			<div>
				<h1 class="text-2xl font-bold sm:text-3xl">{data.construction.title}</h1>
				<div class="mt-2 flex flex-wrap items-center gap-3 text-sm text-muted-foreground">
					<div class="flex items-center gap-1">
						<Calendar class="h-4 w-4" />
						<span>{formatDate(data.construction.created_at)}</span>
					</div>
					{#if data.canAuthor}
						{#if data.construction.is_public}
							<Badge variant="secondary" class="gap-1">
								<Globe class="h-3 w-3" />
								Publiée
							</Badge>
						{:else}
							<Badge variant="outline" class="gap-1">
								<Lock class="h-3 w-3" />
								Brouillon
							</Badge>
						{/if}
					{/if}
				</div>
			</div>
		</div>

		{#if data.canAuthor}
			<div class="flex flex-wrap gap-2 sm:shrink-0">
				<AddConstructionToJournalDialog constructionId={data.construction.id} />
				<Button variant="outline" href="/constructions/{data.construction.id}/edit">
					<Edit class="mr-2 h-4 w-4" />
					Modifier
				</Button>
				<Button variant="destructive" onclick={handleDelete}>
					<Trash2 class="mr-2 h-4 w-4" />
					Supprimer
				</Button>
			</div>
		{/if}
	</div>

	{#if data.construction.description}
		<Card.Root class="mb-6">
			<Card.Content class="py-4">
				<p class="text-muted-foreground">{data.construction.description}</p>
			</Card.Content>
		</Card.Root>
	{/if}

	<div class="flex justify-center">
		<!-- Pleine largeur bornée (toile 800 px + marges), jamais `w-fit` : la carte
		     suivrait la toile, et le lecteur, qui mesure sa largeur disponible, ne
		     regrandirait plus après une rotation de l'iPhone. -->
		<Card.Root class="w-full max-w-[850px] overflow-hidden">
			<Card.Content class="p-4 sm:p-6">
				{#if data.construction.dsl_script}
					{#if DslPlayer}
						<!-- Ni grille ni axes, sauf `@repere` dans le script -->
						<DslPlayer script={data.construction.dsl_script} showGrid={false} showControls={true} />
					{:else}
						<div class="flex h-[400px] w-[600px] max-w-full items-center justify-center">
							<p class="text-muted-foreground">Chargement du player...</p>
						</div>
					{/if}
				{:else}
					<div
						class="flex h-[400px] w-[600px] max-w-full items-center justify-center rounded-md border"
					>
						<p class="text-muted-foreground">
							Cette construction utilise l'ancien format JSON, qui n'est plus pris en charge.
						</p>
					</div>
				{/if}
			</Card.Content>
		</Card.Root>
	</div>

	{#if data.construction.dsl_script}
		<details class="mx-auto mt-6 max-w-3xl rounded-md border">
			<summary class="cursor-pointer px-4 py-2 text-sm font-medium">Voir le script</summary>
			<pre class="overflow-x-auto border-t px-4 py-3 text-sm"><code
					>{data.construction.dsl_script}</code
				></pre>
		</details>
	{/if}
</div>
