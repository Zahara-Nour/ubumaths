<!--
	Teacher Templates Gallery
	=========================

	Lists all templates accessible to the teacher.
	Provides filtering by grade, search, and navigation to create/view templates.
-->

<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	import type { PageData } from './$types';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import {
		Card,
		CardContent,
		CardDescription,
		CardHeader,
		CardTitle
	} from '#lib/components/ui/card/index.ts';
	import {
		Plus,
		Search,
		FileText,
		CheckSquare,
		BookOpen,
		ClipboardList,
		Layers,
		Puzzle
	} from '@lucide/svelte';
	import { formatGradeShort } from '#lib/utils/grades.ts';
	import { goto } from '$app/navigation';
	import GradeBadgeSelector from '#lib/components/GradeBadgeSelector.svelte';
	import type { GradeCode } from '#lib/types/grades.ts';

	let { data }: { data: PageData } = $props();

	// Les filtres partent de l'adresse, et la suivent (lien direct, retour du navigateur).
	let searchQuery = $derived(data.filters.search);
	let selectedGrades = $derived<GradeCode[]>(data.filters.grades);

	/**
	 * Le filtre suit le référentiel commun.
	 *
	 * Les sept valeurs maison qu'il portait ne s'accordaient pas avec ce que
	 * la base contient : filtrer sur « 1 » ou « T » ne pouvait rien trouver, et
	 * les filières comme le primaire restaient hors de portée.
	 */
	function handleGradesChange(grades: GradeCode[]) {
		selectedGrades = grades;
		applyFilters();
	}

	function applyFilters() {
		const params = new URLSearchParams();
		if (searchQuery) params.set('search', searchQuery);
		if (selectedGrades.length > 0) params.set('grades', selectedGrades.join(','));
		goto(`/dashboard/teacher/contenu/templates?${params.toString()}`);
	}

	function getStatusBadgeColor(status: string) {
		switch (status) {
			case 'draft':
				return 'bg-gray-500';
			case 'published':
				return 'bg-green-500';
			case 'archived':
				return 'bg-amber-500';
			default:
				return 'bg-gray-500';
		}
	}

	function getStatusLabel(status: string) {
		switch (status) {
			case 'draft':
				return 'Brouillon';
			case 'published':
				return 'Publié';
			case 'archived':
				return 'Archivé';
			default:
				return status;
		}
	}
</script>

<div class="space-y-6">
	<!-- Header -->
	<div class="flex items-center justify-between">
		<div>
			<h1 class="text-3xl font-bold tracking-tight">Templates de Chapitres</h1>
			<p class="mt-1 text-muted-foreground">
				Créez et gérez des templates réutilisables pour vos cours
			</p>
		</div>
		<Button href="/dashboard/teacher/contenu/templates/new">
			<Plus class="mr-2 h-4 w-4" />
			Nouveau Template
		</Button>
	</div>

	<!-- Filters -->
	<Card>
		<CardHeader>
			<CardTitle>Filtres</CardTitle>
		</CardHeader>
		<CardContent class="space-y-4">
			<!-- Search -->
			<div class="flex gap-2">
				<div class="relative flex-1">
					<Search class="absolute top-1/2 left-3 h-4 w-4 -translate-y-1/2 text-muted-foreground" />
					<Input
						type="text"
						placeholder="Rechercher par titre..."
						bind:value={searchQuery}
						maxlength={100}
						onkeydown={(e) => {
							if (e.key === 'Enter') applyFilters();
						}}
						class="pl-9"
					/>
				</div>
				<Button onclick={applyFilters}>{lore.actions.search}</Button>
			</div>

			<!-- Grade filters -->
			<div>
				<p class="mb-2 text-sm font-medium">Niveaux :</p>
				<GradeBadgeSelector
					value={selectedGrades}
					onchange={handleGradesChange}
					placeholder="Filtrer par niveau"
				/>
			</div>
		</CardContent>
	</Card>

	<!-- Templates Grid -->
	{#if data.templates.length === 0}
		<Card>
			<CardContent class="py-12 text-center">
				<p class="text-muted-foreground">
					Aucun template trouvé. Créez votre premier template pour commencer.
				</p>
			</CardContent>
		</Card>
	{:else}
		<div class="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
			{#each data.templates as template (template.id)}
				<Card
					class="cursor-pointer transition-all hover:border-primary hover:shadow-lg"
					onclick={() => goto(`/dashboard/teacher/contenu/templates/${template.id}`)}
				>
					<CardHeader>
						<div class="flex items-start justify-between gap-2">
							<div class="min-w-0 flex-1">
								<CardTitle class="leading-snug break-words">{template.title}</CardTitle>
								{#if template.description}
									<CardDescription class="mt-2 line-clamp-2">
										{template.description}
									</CardDescription>
								{/if}
							</div>
							<Badge class={getStatusBadgeColor(template.status)}>
								{getStatusLabel(template.status)}
							</Badge>
						</div>
					</CardHeader>
					<CardContent>
						<!-- Grades -->
						{#if template.grades.length > 0}
							<div class="mb-3 flex flex-wrap gap-1">
								{#each template.grades as grade (grade)}
									<Badge variant="outline" class="text-xs">
										{formatGradeShort(grade)}
									</Badge>
								{/each}
							</div>
						{/if}

						<!-- Content counts -->
						<div class="grid grid-cols-2 gap-2 text-sm text-muted-foreground">
							<div class="flex items-center gap-1">
								<FileText class="h-4 w-4" />
								<span>{template.documentCount} docs</span>
							</div>
							<div class="flex items-center gap-1">
								<CheckSquare class="h-4 w-4" />
								<span>{template.checklistItemCount} objectifs</span>
							</div>
							<div class="flex items-center gap-1">
								<BookOpen class="h-4 w-4" />
								<span>{template.exerciseCount} {lore.learning.exercise.toLowerCase()}s</span>
							</div>
							<div class="flex items-center gap-1">
								<ClipboardList class="h-4 w-4" />
								<span>{template.worksheetCount} fiches</span>
							</div>
							<div class="flex items-center gap-1">
								<Layers class="h-4 w-4" />
								<span>{template.seriesCount} séries</span>
							</div>
							{#if template.blocklyCount > 0}
								<div class="flex items-center gap-1">
									<Puzzle class="h-4 w-4" />
									<span>{template.blocklyCount} Blocs</span>
								</div>
							{/if}
						</div>

						<!-- Meta info -->
						<div class="mt-4 border-t pt-4 text-xs text-muted-foreground">
							<span>{template.instantiationCount} utilisations</span>
							{#if template.creatorName}
								<p class="mt-1">Par {template.creatorName}</p>
							{/if}
						</div>
					</CardContent>
				</Card>
			{/each}
		</div>

		<!-- Pagination -->
		{#if data.total > data.limit}
			<div class="flex items-center justify-center gap-2">
				<Button
					variant="outline"
					disabled={data.page <= 1}
					onclick={() => {
						const params = new URLSearchParams(window.location.search);
						params.set('page', String(data.page - 1));
						goto(`/dashboard/teacher/contenu/templates?${params.toString()}`);
					}}
				>
					Précédent
				</Button>
				<span class="text-sm text-muted-foreground">
					Page {data.page} sur {Math.ceil(data.total / data.limit)}
				</span>
				<Button
					variant="outline"
					disabled={data.page >= Math.ceil(data.total / data.limit)}
					onclick={() => {
						const params = new URLSearchParams(window.location.search);
						params.set('page', String(data.page + 1));
						goto(`/dashboard/teacher/contenu/templates?${params.toString()}`);
					}}
				>
					Suivant
				</Button>
			</div>
		{/if}
	{/if}
</div>
