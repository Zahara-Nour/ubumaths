<!--
	/automaths — travail libre
	==========================
	Chantier `travail-libre`, PR 2 (décisions de David du 2026-11-30) : l'élève
	choisit une branche sur la roue de son niveau, une notion dans le nuage,
	puis lance dix questions tirées au hasard dans les modèles publiés.

	- Élève : son niveau (`profiles.grade`) ; sans niveau, il le choisit.
	- Visiteur : choisit son niveau une fois (gardé dans le navigateur).
	- Prof : la même page, et un lien vers le catalogue.
	- Années d'avant : lien discret sous la roue.
	- « Vu en classe » (PR 3) : pour l'élève dont le cahier de texte a des
	  notions cochées, branches et bulles vues vives (pastille, bordure orange),
	  les autres pâles mais touchables ; rien sans notion vue.
-->
<script lang="ts">
	import { onMount } from 'svelte';
	import { page } from '$app/state';
	import { goto } from '$app/navigation';
	import SeoHead from '#lib/seo/SeoHead.svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { ChevronLeft } from '@lucide/svelte';
	import BranchWheel from '#lib/components/free-practice/BranchWheel.svelte';
	import NotionCloud from '#lib/components/free-practice/NotionCloud.svelte';
	import LaunchSheet from '#lib/components/free-practice/LaunchSheet.svelte';
	import GradePicker from '#lib/components/free-practice/GradePicker.svelte';
	import { questionTemplatesCache } from '#lib/stores/questionTemplates.svelte.ts';
	import {
		drawFreePracticeItems,
		freePracticeHref,
		practiceBranches,
		previousGrades,
		type FreePracticeMode
	} from '#lib/questions/free-practice.ts';
	import { notionTemplateCount } from '#lib/questions/catalogue.ts';
	import type { QuestionTemplate } from '#lib/questions/types.ts';
	import { seenLabel, seenNotionDays } from '#lib/questions/seen-in-class.ts';
	import { GRADE_CODES, GRADES, isGradeCode, type GradeCode } from '#lib/types/grades.ts';

	// Niveau choisi par le visiteur (ou l'élève sans niveau), gardé dans le navigateur
	const STORED_GRADE_KEY = 'chiphre_travail_libre_niveau';
	// Une teinte par branche, dans l'ordre de l'arbre (couleurs nommées, claires et sombres)
	const BRANCH_COLORS = [
		'var(--color-fig-bleu)',
		'var(--color-fig-vert)',
		'var(--color-fig-violet)',
		'var(--color-fig-rose)',
		'var(--color-fig-cyan)',
		'var(--color-fig-jaune)',
		'var(--color-fig-marron)',
		'var(--color-fig-rouge)',
		'var(--color-fig-gris)'
	];

	let { data } = $props();

	let profile = $derived(page.data.profile ?? null);
	let isTeacher = $derived(profile?.role === 'teacher' || profile?.role === 'admin');
	let profileGrade = $derived<GradeCode | null>(isGradeCode(profile?.grade) ? profile.grade : null);

	// Lu au montage (le serveur ne voit pas le navigateur)
	let storedGrade = $state<GradeCode | null>(null);
	// Année d'avant regardée par l'élève, le temps de la visite
	let earlierGrade = $state<GradeCode | null>(null);
	let pickingGrade = $state(false);
	let showEarlierGrades = $state(false);

	let ownGrade = $derived(profileGrade ?? storedGrade);
	let grade = $derived(earlierGrade ?? ownGrade);

	// Niveaux dont la roue a au moins une branche (même rangement que la roue : un
	// modèle sur un nœud absent de l'arbre lu n'y compte pas)
	let availableGrades = $derived(
		GRADE_CODES.filter(
			(g) =>
				practiceBranches(questionTemplatesCache.templates, questionTemplatesCache.nodes, g).length >
				0
		)
	);

	let branches = $derived(
		grade
			? practiceBranches(questionTemplatesCache.templates, questionTemplatesCache.nodes, grade)
			: []
	);
	// « Vu en classe » : jours depuis la dernière séance, par notion
	let seenDays = $derived(
		seenNotionDays(
			data.seenInClass,
			questionTemplatesCache.nodes,
			new Date().toISOString().slice(0, 10)
		)
	);
	let showSeen = $derived(branches.some((b) => b.notions.some((n) => seenDays.has(n.id))));

	let wheelBranches = $derived(
		branches.map((b, i) => ({
			id: b.id,
			name: b.name,
			color: BRANCH_COLORS[i % BRANCH_COLORS.length],
			notionCount: b.notions.length,
			seen: b.notions.some((n) => seenDays.has(n.id))
		}))
	);

	// Branche ouverte (nuage) et notion ouverte (feuille) : remises à zéro au changement de niveau
	let openBranchId = $derived.by<string | null>(() => {
		void grade;
		return null;
	});
	let openBranchIndex = $derived(branches.findIndex((b) => b.id === openBranchId));
	let openBranch = $derived(openBranchIndex >= 0 ? branches[openBranchIndex] : null);
	let openNotionId = $state<string | null>(null);
	let openNotion = $derived(openBranch?.notions.find((n) => n.id === openNotionId) ?? null);
	let openNotionSeenNote = $derived.by(() => {
		if (!showSeen || !openNotion) return null;
		const days = seenDays.get(openNotion.id);
		return days === undefined ? 'pas encore vu en classe' : seenLabel(days).toLowerCase();
	});
	let sheetOpen = $state(false);

	let earlierGrades = $derived(
		ownGrade ? previousGrades(ownGrade).filter((g) => availableGrades.includes(g)) : []
	);
	// Élève dont la classe n'a encore aucune question : il choisit une autre année
	let ownGradeEmpty = $derived(profileGrade !== null && !availableGrades.includes(profileGrade));
	// Choix du niveau ouvert par « changer » alors qu'un niveau s'affiche : on peut annuler
	let canCancelPick = $derived(pickingGrade && !!grade && branches.length > 0);
	// Un seul tirage, même après un double clic
	let launching = $state(false);
	let mustPickGrade = $derived(
		questionTemplatesCache.isLoaded && (pickingGrade || !grade || branches.length === 0)
	);

	function handleGradeSelect(chosen: GradeCode) {
		pickingGrade = false;
		earlierGrade = null;
		if (profileGrade) {
			// Élève qui a un niveau : il regarde une autre année, sans changer la sienne
			earlierGrade = chosen === profileGrade ? null : chosen;
			return;
		}
		storedGrade = chosen;
		try {
			localStorage.setItem(STORED_GRADE_KEY, chosen);
		} catch {
			// Stockage indisponible (navigation privée) : le choix vaut pour la visite
		}
	}

	function handleEarlierGrade(chosen: GradeCode | null) {
		earlierGrade = chosen;
		showEarlierGrades = false;
	}

	function handleNotionSelect(notionId: string) {
		openNotionId = notionId;
		sheetOpen = true;
	}

	function handleLaunch(templates: QuestionTemplate[], mode: FreePracticeMode) {
		if (launching) return;
		launching = true;
		const items = drawFreePracticeItems(templates, Math.random);
		goto(freePracticeHref(items, mode)).then(() => {});
	}

	function handleRetry() {
		void questionTemplatesCache.fetchTemplates(true);
	}

	onMount(() => {
		try {
			const stored = localStorage.getItem(STORED_GRADE_KEY);
			if (isGradeCode(stored)) storedGrade = stored;
		} catch {
			// Stockage indisponible : le niveau se choisit à chaque visite
		}
		void questionTemplatesCache.fetchTemplates();
	});
</script>

<SeoHead
	title="Automaths : s’entraîner en maths, dix questions par thème | Chiphre"
	description="Choisis ton niveau et un thème du programme de maths : dix questions tirées au hasard, en saisie, en flash-cards ou en contrôle blanc. Sans compte."
/>

<div class="container mx-auto max-w-3xl px-4 pt-8 pb-16">
	<div class="mb-6 flex flex-wrap items-start justify-between gap-3">
		<div class="space-y-1">
			<h1 class="text-3xl font-bold tracking-tight">Automaths</h1>
			<p class="text-muted-foreground">Choisis un thème : dix questions pour t'entraîner.</p>
		</div>
		<div class="flex flex-wrap items-center gap-2">
			{#if grade && !mustPickGrade && !profileGrade}
				<Button
					variant="outline"
					size="sm"
					class="rounded-full"
					onclick={() => (pickingGrade = true)}
				>
					{GRADES[grade].displayName} · changer
				</Button>
			{/if}
			{#if isTeacher}
				<Button variant="outline" size="sm" href="/automaths/catalogue"
					>Catalogue des questions</Button
				>
			{/if}
		</div>
	</div>

	{#if !questionTemplatesCache.isLoaded && questionTemplatesCache.error}
		<div class="rounded-lg border border-dashed p-12 text-center" role="alert">
			<h2 class="text-xl font-semibold text-muted-foreground">
				Impossible de charger les questions
			</h2>
			<p class="mt-2 text-sm text-muted-foreground">Vérifie ta connexion, puis réessaie.</p>
			<Button class="mt-4" onclick={handleRetry} disabled={questionTemplatesCache.isLoading}>
				Réessayer
			</Button>
		</div>
	{:else if !questionTemplatesCache.isLoaded}
		<p class="text-center text-muted-foreground">Chargement des questions…</p>
	{:else if mustPickGrade}
		<section aria-labelledby="choix-niveau" class="space-y-4">
			<h2 id="choix-niveau" class="text-xl font-semibold">
				{#if ownGradeEmpty && !earlierGrade}
					Pas encore de questions pour ta classe : choisis une autre année.
				{:else if isTeacher}
					Quel niveau veux-tu voir ?
				{:else}
					Tu es en quelle classe ?
				{/if}
			</h2>
			<GradePicker available={availableGrades} current={grade} onselect={handleGradeSelect} />
			{#if canCancelPick}
				<Button variant="ghost" onclick={() => (pickingGrade = false)}>Annuler</Button>
			{/if}
		</section>
	{:else if grade && openBranch}
		<section aria-labelledby="titre-branche">
			<div class="mb-2 flex items-center gap-2">
				<Button variant="ghost" size="sm" class="-ml-2" onclick={() => (openBranchId = null)}>
					<ChevronLeft class="h-4 w-4" aria-hidden="true" />
					Branches
				</Button>
			</div>
			<h2 id="titre-branche" class="text-center text-2xl font-semibold">{openBranch.name}</h2>
			<p class="mb-2 text-center text-sm text-muted-foreground">Touche une notion</p>
			<NotionCloud
				notions={openBranch.notions.map((n) => ({
					id: n.id,
					name: n.name,
					templateCount: notionTemplateCount(n),
					seenDays: seenDays.get(n.id) ?? null
				}))}
				color={BRANCH_COLORS[openBranchIndex % BRANCH_COLORS.length]}
				{showSeen}
				onselect={handleNotionSelect}
			/>
			{@render seenLegend()}
		</section>
	{:else if grade}
		<section aria-label="Branches du programme de {GRADES[grade].displayName}">
			<p class="mb-2 text-center text-sm text-muted-foreground">Touche une branche</p>
			<BranchWheel
				branches={wheelBranches}
				gradeLabel={GRADES[grade].shortName}
				{showSeen}
				onselect={(id) => (openBranchId = id)}
			/>
			{@render seenLegend()}

			<div class="mt-6 text-center text-sm">
				{#if earlierGrade && ownGrade}
					<button
						type="button"
						class="text-muted-foreground underline underline-offset-4 hover:text-foreground"
						onclick={() => handleEarlierGrade(null)}
					>
						Revenir à mon année ({GRADES[ownGrade].displayName})
					</button>
				{:else if earlierGrades.length > 0}
					{#if showEarlierGrades}
						<div
							class="flex flex-wrap justify-center gap-2"
							role="group"
							aria-label="Années d'avant"
						>
							{#each earlierGrades as g (g)}
								<Button
									variant="outline"
									size="sm"
									class="rounded-full"
									onclick={() => handleEarlierGrade(g)}>{GRADES[g].displayName}</Button
								>
							{/each}
						</div>
					{:else}
						<button
							type="button"
							class="text-muted-foreground underline underline-offset-4 hover:text-foreground"
							onclick={() => (showEarlierGrades = true)}
						>
							Revoir les années d'avant
						</button>
					{/if}
				{/if}
			</div>
		</section>
	{/if}
</div>

<LaunchSheet
	bind:open={sheetOpen}
	notion={openNotion}
	branchName={openBranch?.name ?? ''}
	seenNote={openNotionSeenNote}
	onlaunch={handleLaunch}
/>

{#snippet seenLegend()}
	{#if showSeen}
		<div class="mt-2 flex justify-center gap-4 text-sm text-muted-foreground">
			<span class="flex items-center gap-1.5">
				<span
					class="inline-block h-2.5 w-2.5 rounded-full"
					style:background="var(--color-fig-orange)"
					aria-hidden="true"
				></span>
				Vu en classe
			</span>
			<span class="flex items-center gap-1.5">
				<span
					class="inline-block h-2.5 w-2.5 rounded-full opacity-40"
					style:background="var(--color-muted-foreground)"
					aria-hidden="true"
				></span>
				Pas encore vu
			</span>
		</div>
	{/if}
{/snippet}
