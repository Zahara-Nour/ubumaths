<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	import { refreshAll } from '$app/navigation';
	import { page } from '$app/state';
	import { browser } from '$app/env';
	import ExerciseForm from '#lib/components/exercises/ExerciseForm.svelte';
	import ExerciseVersionsBar from '#lib/components/exercises/ExerciseVersionsBar.svelte';
	import AddExerciseToJournalDialog from '#lib/components/journal/AddExerciseToJournalDialog.svelte';
	import MySelect from '#lib/components/MySelect.svelte';
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import * as Dialog from '#lib/components/ui/dialog/index.ts';
	import * as Tabs from '#lib/components/ui/tabs/index.ts';
	import { Separator } from '#lib/components/ui/separator/index.ts';
	import {
		Users,
		Braces,
		Copy,
		Check,
		FileText,
		Share2,
		Trash2,
		Link,
		Clock,
		Globe,
		Download,
		Loader2,
		ListTodo,
		ChevronRight,
		ChevronDown,
		FolderTree,
		Tags
	} from '@lucide/svelte';
	import { templatePreviewReturn } from '#lib/navigation/return-links.ts';
	import { formatGradeForDisplay } from '#lib/utils/grades.ts';
	import type { GradeCode } from '#lib/types/grades.ts';
	import { worksheetReturnHref } from '#lib/worksheets/exercise-edit-link.ts';
	import { generateExerciseTypst } from '#lib/exercises/typst/exercise-typst-generator.ts';
	import { getTypstService, PRIORITY } from '#lib/typst/service/index.ts';
	import {
		clearTrackedExternalImages,
		getTrackedExternalImages
	} from '#lib/ubumark/generators/typst-generator.ts';
	import { fetchExternalImages, urlToVirtualPath } from '#lib/typst/image-loader.ts';
	import CodeViewer from '#lib/components/CodeViewer.svelte';
	import QrCodeButton from '#lib/components/qr/QrCodeButton.svelte';
	import MarkdownRenderer from '#lib/components/markdown/MarkdownRenderer.svelte';
	import { goto } from '$app/navigation';
	import { resolve } from '$app/paths';
	import type { Database } from '#lib/types/database.ts';
	import type { PageData } from './$types';
	import { genericFunctionsConfig as toGenericFunctionsConfig } from '#lib/components/markdown/utils/math-utils.ts';
	import type { ExerciseShareToken } from '#lib/exercises/types.ts';
	import { getExerciseContentSafe } from '#lib/exercises/types.ts';
	import ProgrammePointLabel from '#lib/components/programme/ProgrammePointLabel.svelte';
	import ExerciseNotionsEditor from '#lib/components/exercises/ExerciseNotionsEditor.svelte';
	import { initialThemeSelection, themeRefsOf } from '#lib/exercises/themes.ts';
	import { untrack } from 'svelte';
	import ExerciseThemesEditor from '#lib/components/exercises/ExerciseThemesEditor.svelte';
	import { provideCapitalPairs } from '#lib/components/markdown/content-capital-pairs.ts';
	import { exerciseCapitalPairs } from '#lib/questions/capital-pairs.ts';

	type ExerciseInsert = Database['public']['Tables']['exercises']['Insert'];

	let { data }: { data: PageData } = $props();

	/**
	 * Get variation from URL, default to 'guided'.
	 * NOTE: We use `page.url` from $app/state (not a store) - it's an object with reactive properties.
	 * We read the URL once at initialization; using $derived here would cause a render loop
	 * when combined with the URL update in handleVariationChange.
	 */
	let initialVariation = page.url.searchParams.get('variation') || 'guided';

	/** Ouverte depuis une fiche (`?fiche=<uuid>`) : bouton « Retour à la fiche » */
	const worksheetReturn = $derived(worksheetReturnHref(page.url.searchParams));

	/** Ouverte depuis l'aperçu d'un modèle de chapitre : retour à l'aperçu */
	const previewReturn = $derived(templatePreviewReturn(page.url.searchParams));

	/**
	 * Update URL when variation changes (without triggering navigation)
	 * NOTE: We use history.replaceState instead of goto() to avoid triggering
	 * SvelteKit's reactive navigation, which would cause a render loop:
	 *   $effect fires → onvariationchange → goto → $page.url updates → re-render → $effect fires...
	 */
	function handleVariationChange(label: string) {
		if (!browser) return;
		const url = new URL(window.location.href);
		url.searchParams.set('variation', label);
		history.replaceState(history.state, '', url.toString());
	}

	let submitting = $state(false);
	let jsonDialogOpen = $state(false);
	let markdownDialogOpen = $state(false);
	let copied = $state(false);

	// Share dialog state
	let shareDialogOpen = $state(false);
	let shareTokens = $state<ExerciseShareToken[]>([]);
	let loadingTokens = $state(false);
	let creatingToken = $state(false);
	let selectedExpiration = $state<string>('none');
	let copiedTokenId = $state<string | null>(null);
	let revokingTokenId = $state<string | null>(null);
	let copiedPublicLink = $state(false);

	// PDF download state
	let isPdfLoading = $state(false);
	let showPdfDialog = $state(false);

	// --- Points de programme (tagging) ---------------------------------------
	// svelte-ignore state_referenced_locally
	const initialTaggedIds = data.taggedPointIds;
	const initialTags: Record<string, boolean> = {};
	for (const pid of initialTaggedIds) initialTags[pid] = true;
	let taggedSet = $state<Record<string, boolean>>(initialTags);
	// Clé « niveau:nœud » : une même branche peut s'afficher sous deux niveaux de l'exercice.
	let openTagBranches = $state<Record<string, boolean>>({});
	let openTagNotions = $state<Record<string, boolean>>({});

	function isTagged(pointId: string): boolean {
		return taggedSet[pointId] === true;
	}

	async function tagApi(url: string, method: string, body?: unknown): Promise<boolean> {
		try {
			const res = await fetch(url, {
				method,
				headers: body ? { 'Content-Type': 'application/json' } : undefined,
				body: body ? JSON.stringify(body) : undefined
			});
			// Retirer un tag qui ne l'est déjà plus (autre onglet) : l'état voulu est atteint.
			if (method === 'DELETE' && res.status === 404) return true;
			if (!res.ok) {
				const j = await res.json().catch(() => ({}));
				toaster.error(j?.error ?? 'Une erreur est survenue');
				return false;
			}
			return true;
		} catch {
			toaster.error('Erreur réseau');
			return false;
		}
	}

	async function toggleTag(pointId: string) {
		const exId = data.exercise.id;
		if (isTagged(pointId)) {
			const next = { ...taggedSet };
			delete next[pointId];
			taggedSet = next;
			const ok = await tagApi(
				`/api/teacher/curriculum/exercise-tags?exercise_id=${exId}&point_id=${pointId}`,
				'DELETE'
			);
			if (!ok) taggedSet = { ...taggedSet, [pointId]: true };
			// Les points font le niveau calculé (ADR 0058) : relu après chaque changement
			else await refreshAll();
		} else {
			taggedSet = { ...taggedSet, [pointId]: true };
			const ok = await tagApi('/api/teacher/curriculum/exercise-tags', 'POST', {
				exercise_id: exId,
				point_id: pointId
			});
			if (!ok) {
				const next = { ...taggedSet };
				delete next[pointId];
				taggedSet = next;
			} else await refreshAll();
		}
	}

	// Expiration options for token creation
	const expirationOptions = [
		{ value: 'none', label: 'Sans expiration' },
		{ value: '7', label: '7 jours' },
		{ value: '30', label: '30 jours' },
		{ value: '90', label: '90 jours' }
	];

	// Format JSON for display
	let formattedJson = $derived(JSON.stringify(data.exercise, null, 2));

	// Get content from variations (single source of truth).
	// data.exercise has Json columns (variables, variations) from Supabase; cast through unknown.
	let exerciseContent = $derived(
		getExerciseContentSafe(data.exercise as unknown as import('#lib/exercises/types.ts').Exercise)
	);

	// Fonctions déclarées par l'exercice : même config que la fiche élève et le PDF
	let genericFunctionsConfig = $derived(toGenericFunctionsConfig(data.exercise.generic_functions));
	// Thèmes cochés, même pas encore enregistrés : l'aperçu de l'éditeur les suit. Repart des
	// thèmes enregistrés (à défaut proposés) quand `ExerciseThemesEditor` est recréé.
	const themesKey = $derived(JSON.stringify([[...data.themeIds].sort(), data.themeProposals]));
	let tickedThemeIds = $derived.by(() => {
		void themesKey;
		return untrack(() => initialThemeSelection(data.themeIds, data.themeProposals).selected);
	});
	const tickedThemes = $derived(themeRefsOf(tickedThemeIds, data.themes, data.themeGroups));
	// Sens de `AB` (longueur ou produit) : les thèmes de l'exercice décident (Q-J)
	provideCapitalPairs(() => exerciseCapitalPairs(tickedThemes));

	/**
	 * Copy JSON to clipboard
	 */
	async function copyJson() {
		try {
			await navigator.clipboard.writeText(formattedJson);
			copied = true;
			setTimeout(() => (copied = false), 2000);
		} catch {
			toaster.error('Erreur lors de la copie');
		}
	}

	/**
	 * Update exercise
	 */
	async function handleUpdate(updatedData: Partial<ExerciseInsert>) {
		submitting = true;

		try {
			const response = await fetch(`/api/exercises/${data.exercise.id}`, {
				method: 'PUT',
				headers: {
					'Content-Type': 'application/json'
				},
				// La version affichée est modifiée sur place (ADR 0044), pas forcément la plus récente
				body: JSON.stringify({ ...updatedData, version_id: data.editedVersionId })
			});

			if (!response.ok) {
				const errorData = await response.json();
				throw new Error(errorData.message || 'Erreur lors de la mise à jour');
			}

			toaster.success(`${lore.learning.exercise} mise à jour avec succès`);
			await refreshAll();
		} catch (error) {
			console.error('Error updating exercise:', error);
			toaster.error(
				error instanceof Error
					? error.message
					: `Erreur lors de la mise à jour de la ${lore.learning.exercise}`
			);
		} finally {
			submitting = false;
		}
	}

	/**
	 * Load share tokens when dialog opens
	 */
	async function loadShareTokens() {
		loadingTokens = true;
		try {
			const response = await fetch(`/api/exercises/${data.exercise.id}/share`);
			if (!response.ok) {
				throw new Error('Erreur lors du chargement des liens de partage');
			}
			const result = await response.json();
			shareTokens = result.tokens;
		} catch (error) {
			console.error('Error loading share tokens:', error);
			toaster.error('Erreur lors du chargement des liens de partage');
		} finally {
			loadingTokens = false;
		}
	}

	/**
	 * Create a new share token
	 */
	async function createShareToken() {
		creatingToken = true;
		try {
			const body: { expires_in_days?: number } = {};
			if (selectedExpiration !== 'none') {
				body.expires_in_days = parseInt(selectedExpiration, 10);
			}

			const response = await fetch(`/api/exercises/${data.exercise.id}/share`, {
				method: 'POST',
				headers: {
					'Content-Type': 'application/json'
				},
				body: JSON.stringify(body)
			});

			if (!response.ok) {
				const errorData = await response.json();
				throw new Error(errorData.message || 'Erreur lors de la création du lien');
			}

			toaster.success('Lien de partage créé avec succès');
			await loadShareTokens();
		} catch (error) {
			console.error('Error creating share token:', error);
			toaster.error(
				error instanceof Error ? error.message : 'Erreur lors de la création du lien de partage'
			);
		} finally {
			creatingToken = false;
		}
	}

	/**
	 * Revoke a share token
	 */
	async function revokeShareToken(tokenId: string) {
		revokingTokenId = tokenId;
		try {
			const response = await fetch(`/api/exercises/${data.exercise.id}/share/${tokenId}`, {
				method: 'DELETE'
			});

			if (!response.ok) {
				const errorData = await response.json();
				throw new Error(errorData.message || 'Erreur lors de la révocation');
			}

			toaster.success('Lien de partage révoqué');
			await loadShareTokens();
		} catch (error) {
			console.error('Error revoking share token:', error);
			toaster.error(
				error instanceof Error ? error.message : 'Erreur lors de la révocation du lien'
			);
		} finally {
			revokingTokenId = null;
		}
	}

	/**
	 * Build public URL (no token needed for public exercises)
	 */
	function buildPublicUrl(): string {
		const origin = browser ? window.location.origin : '';
		const slug = data.exercise.slug || data.exercise.id;
		return `${origin}/exercice/${slug}`;
	}

	/**
	 * Build share URL for a token
	 */
	function buildShareUrl(token: ExerciseShareToken): string {
		return `${buildPublicUrl()}?token=${token.token}`;
	}

	/**
	 * Copy public URL to clipboard (for public exercises)
	 */
	async function copyPublicUrl() {
		try {
			await navigator.clipboard.writeText(buildPublicUrl());
			copiedPublicLink = true;
			setTimeout(() => (copiedPublicLink = false), 2000);
			toaster.success('Lien copie dans le presse-papiers');
		} catch {
			toaster.error('Erreur lors de la copie du lien');
		}
	}

	/**
	 * Copy share URL to clipboard
	 */
	async function copyShareUrl(token: ExerciseShareToken) {
		try {
			await navigator.clipboard.writeText(buildShareUrl(token));
			copiedTokenId = token.id;
			setTimeout(() => (copiedTokenId = null), 2000);
			toaster.success('Lien copié dans le presse-papiers');
		} catch {
			toaster.error('Erreur lors de la copie du lien');
		}
	}

	/**
	 * Format date for display
	 */
	function formatDate(dateString: string): string {
		return new Date(dateString).toLocaleDateString('fr-FR', {
			day: '2-digit',
			month: '2-digit',
			year: 'numeric'
		});
	}

	/**
	 * Check if token is expired
	 */
	function isTokenExpired(token: ExerciseShareToken): boolean {
		if (!token.expires_at) return false;
		return new Date(token.expires_at) < new Date();
	}

	/**
	 * Handle share dialog open
	 */
	function handleShareDialogOpen(open: boolean) {
		shareDialogOpen = open;
		if (open) {
			loadShareTokens();
		}
	}

	/**
	 * Get variation index from label
	 */
	function getVariationIndex(label: string): number {
		// data.exercise.variations is Json from Supabase; cast to array for iteration
		const variations = data.exercise.variations as unknown as Array<{ label?: string }> | null;
		if (!variations || variations.length === 0) return 0;
		const index = variations.findIndex((v) => v.label === label);
		return index >= 0 ? index : 0;
	}

	/**
	 * Download exercise as PDF
	 */
	async function downloadPdf(includeSolution: boolean) {
		showPdfDialog = false;
		isPdfLoading = true;

		try {
			// Use current variation from URL or default to 'guided'
			const variationIndex = getVariationIndex(initialVariation);
			// Use a random seed for this PDF generation
			const seed = Math.floor(Math.random() * 1000000);

			// Clear tracked images before generation
			clearTrackedExternalImages();

			// Generate Typst content (this will track external image URLs)
			const typstResult = await generateExerciseTypst({
				exercise: data.exercise as unknown as import('#lib/exercises/types.ts').Exercise,
				variationIndex,
				seed,
				includeSolution,
				includeMetadata: true
			});

			if (!typstResult.success || !typstResult.typstContent) {
				toaster.error(typstResult.error || 'Erreur lors de la génération du PDF');
				return;
			}

			// Get external images that need to be fetched
			const externalImageUrls = getTrackedExternalImages();

			// Initialize TypstService
			const service = getTypstService();
			await service.initialize();

			// Fetch and map external images if any
			if (externalImageUrls.length > 0) {
				console.log('[PDF] Fetching external images:', externalImageUrls.length);
				const imageData = await fetchExternalImages(externalImageUrls);

				// Map images to virtual file system
				for (const [url, data] of imageData) {
					const virtualPath = urlToVirtualPath(url);
					service.mapShadow(virtualPath, data);
				}
				console.log('[PDF] Mapped', imageData.size, 'images to virtual file system');
			}

			// Compile to PDF
			const compileResult = await service.compileWithPriority(
				typstResult.typstContent,
				{ format: 'pdf' },
				PRIORITY.URGENT
			);

			// Clean up virtual file system after compilation
			service.resetShadow();

			if (!compileResult.success || !compileResult.data) {
				toaster.error(compileResult.error || 'Erreur lors de la compilation PDF');
				return;
			}

			// Download the PDF
			const pdfData = compileResult.data as Uint8Array;
			const blob = new Blob([new Uint8Array(pdfData)], { type: 'application/pdf' });
			const url = URL.createObjectURL(blob);
			const a = document.createElement('a');
			a.href = url;
			a.download = `${data.exercise.slug || data.exercise.id}.pdf`;
			document.body.appendChild(a);
			a.click();
			document.body.removeChild(a);
			URL.revokeObjectURL(url);

			toaster.success('PDF téléchargé !');
		} catch (error) {
			console.error('[PDF] Error during PDF generation:', error);
			toaster.error('Erreur lors de la génération du PDF');
		} finally {
			isPdfLoading = false;
		}
	}

	/**
	 * Un `#hashtag` dans un énoncé désigne la même étiquette que les tags de
	 * l'exercice : depuis la phase 3 il n'existe plus qu'un catalogue. Le clic
	 * ouvre donc la recherche filtrée sur ce tag, au lieu de ne rien faire comme
	 * c'était le cas depuis l'origine.
	 */
	function searchByHashtag(tag: string) {
		goto(`${resolve('/(protected)/dashboard/teacher/recherche')}?tags=${encodeURIComponent(tag)}`);
	}
</script>

<svelte:head>
	<title>Modifier {data.exercise.title || `la ${lore.learning.exercise}`} - Chiphre</title>
</svelte:head>

<div class="container mx-auto py-6">
	{#if previewReturn}
		<BackLink href={previewReturn.href} label={previewReturn.label} />
	{:else}
		<BackLink
			href={worksheetReturn ?? '/dashboard/teacher/contenu/exercices'}
			label={worksheetReturn ? 'Retour à la fiche' : `Retour aux ${lore.learning.exercise}s`}
		/>
	{/if}
	<div class="mb-6 flex items-start justify-between">
		<div class="flex items-center gap-3">
			<div>
				<div class="flex items-center gap-2">
					<h1 class="text-3xl font-bold">Modifier la {lore.learning.exercise}</h1>
					{#if data.exercise.is_public}
						<Badge variant="success" class="flex items-center gap-1">
							<Globe class="h-3 w-3" />
							Public
						</Badge>
					{/if}
				</div>
				<p class="text-muted-foreground">
					{data.exercise.title || '(Sans titre)'}
				</p>
			</div>
			<!-- Debug JSON Button -->
			<Button
				variant="ghost"
				size="icon"
				onclick={() => (jsonDialogOpen = true)}
				title="Voir le JSON"
				class="text-muted-foreground hover:text-foreground"
			>
				<Braces class="h-5 w-5" />
			</Button>
			<!-- Debug Markdown Button -->
			<Button
				variant="ghost"
				size="icon"
				onclick={() => (markdownDialogOpen = true)}
				title="Voir le Markdown"
				class="text-muted-foreground hover:text-foreground"
			>
				<FileText class="h-5 w-5" />
			</Button>
			<!-- PDF Download Button -->
			<Button
				variant="ghost"
				size="icon"
				onclick={() => (showPdfDialog = true)}
				title="Télécharger en PDF"
				disabled={isPdfLoading}
				class="text-muted-foreground hover:text-foreground"
			>
				{#if isPdfLoading}
					<Loader2 class="h-5 w-5 animate-spin" />
				{:else}
					<Download class="h-5 w-5" />
				{/if}
			</Button>
		</div>

		<!-- Actions section -->
		<div class="flex items-center gap-3">
			<!-- Share Button -->
			<Button variant="outline" onclick={() => handleShareDialogOpen(true)}>
				<Share2 class="mr-2 h-4 w-4" />
				Partager
			</Button>

			<!-- Toute la classe : par le cahier de texte (ADR 0053 ; mon-travail PR 8) -->
			<AddExerciseToJournalDialog exerciseId={data.exercise.id} />

			<!-- Élèves choisis : « Donner » -->
			{#if data.assignmentCount > 0}
				<Card.Root class="w-64">
					<Card.Content class="p-4">
						<div class="flex items-center justify-between">
							<div class="flex items-center gap-2">
								<Users class="h-5 w-5 text-muted-foreground" />
								<div>
									<div class="text-sm font-medium">Donné à des élèves</div>
									<div class="text-xs text-muted-foreground">
										{data.assignmentCount} active{data.assignmentCount > 1 ? 's' : ''}
									</div>
								</div>
							</div>
							<Button
								size="sm"
								variant="outline"
								href="/dashboard/teacher/contenu/exercices/{data.exercise.id}/assign"
							>
								Gérer
							</Button>
						</div>
					</Card.Content>
				</Card.Root>
			{:else}
				<Button
					variant="outline"
					href="/dashboard/teacher/contenu/exercices/{data.exercise.id}/assign"
				>
					<Users class="mr-2 h-4 w-4" />
					Donner à des élèves
				</Button>
			{/if}
		</div>
	</div>

	<ExerciseVersionsBar
		exerciseId={data.exercise.id}
		versions={data.versions}
		editedVersionId={data.editedVersionId}
	/>

	<!-- Une autre version = un autre contenu : le formulaire repart de zéro -->
	{#key data.editedVersionId}
		<ExerciseForm
			exercise={data.exercise as unknown as import('#lib/exercises/types.ts').Exercise}
			onsubmit={handleUpdate}
			{submitting}
			supabase={data.supabase}
			userId={data.user?.id}
			{initialVariation}
			onvariationchange={handleVariationChange}
			examPapers={data.examPapers}
			sourceTypes={data.sourceTypes}
			notions={data.notions}
			themes={tickedThemes}
			offProgrammeNote={data.offProgrammeNote}
		/>
	{/key}

	<!-- Notions (rangement dans l'arbre, D41) : elles disent quels points se cochent plus bas -->
	<Card.Root class="mt-6">
		<Card.Header>
			<Card.Title class="flex items-center gap-2">
				<FolderTree class="h-5 w-5 text-primary" />
				Notions
			</Card.Title>
			<Card.Description>
				Range cette {lore.learning.exercise} sur ses notions : leurs points du programme deviennent cochables
				ci-dessous.
			</Card.Description>
		</Card.Header>
		<Card.Content>
			<ExerciseNotionsEditor
				exerciseId={data.exercise.id}
				nodes={data.nodes}
				notions={data.notions}
			/>
		</Card.Content>
	</Card.Root>

	<!-- Thèmes (ADR 0058) : de quoi parle l'exercice ; ses notions en proposent -->
	<Card.Root class="mt-6">
		<Card.Header>
			<Card.Title class="flex items-center gap-2">
				<Tags class="h-5 w-5 text-primary" />
				Thèmes
			</Card.Title>
			<Card.Description>
				De quoi parle cette {lore.learning.exercise}, comme le dirait un prof qui la feuillette.
				Coche un thème quand une partie ou plusieurs questions en relèvent, jamais pour un outil
				utilisé une fois.
			</Card.Description>
		</Card.Header>
		<Card.Content>
			{#key themesKey}
				<ExerciseThemesEditor
					exerciseId={data.exercise.id}
					groups={data.themeGroups}
					themes={data.themes}
					savedIds={data.themeIds}
					proposals={data.themeProposals}
					onselectionchange={(ids) => (tickedThemeIds = ids)}
				/>
			{/key}
		</Card.Content>
	</Card.Root>

	<!-- Points de programme (tagging → couverture auto dans le cahier de texte) -->
	<Card.Root class="mt-6">
		<Card.Header>
			<Card.Title class="flex items-center gap-2">
				<ListTodo class="h-5 w-5 text-primary" />
				Points de programme
			</Card.Title>
			<Card.Description>
				Tague les points du programme couverts par cette {lore.learning.exercise}. Quand elle est
				référencée dans une entrée de cahier de texte, ces points sont cochés automatiquement.
			</Card.Description>
		</Card.Header>
		<Card.Content class="space-y-4">
			{#if data.exercise.off_programme}
				<p class="text-sm text-muted-foreground">
					Cette {lore.learning.exercise} est hors programme : elle ne porte aucun point du programme.
				</p>
			{:else if data.exerciseUnranked}
				<p class="text-sm text-muted-foreground">
					Cette {lore.learning.exercise} n’est rangée dans aucune notion : ajoute une notion ci-dessus
					pour cocher ses points du programme.
				</p>
			{:else if data.curriculumByGrade.length === 0}
				<p class="text-sm text-muted-foreground">
					Aucun point du programme sur les notions où elle est rangée.
				</p>
			{/if}
			{#each data.exercise.off_programme ? [] : data.curriculumByGrade as { grade, tree } (grade)}
				{#if data.curriculumByGrade.length > 1}
					<p class="text-sm font-semibold text-muted-foreground">
						{formatGradeForDisplay(grade as GradeCode)}
					</p>
				{/if}
				<div class="space-y-1">
					{#each tree as branch (branch.id)}
						{@const branchKey = `${grade}:${branch.id}`}
						<div class="rounded-md border">
							<button
								class="flex w-full items-center gap-2 p-2 text-left text-sm font-medium"
								onclick={() => (openTagBranches[branchKey] = !openTagBranches[branchKey])}
							>
								{#if openTagBranches[branchKey]}
									<ChevronDown class="h-4 w-4 shrink-0 text-muted-foreground" />
								{:else}
									<ChevronRight class="h-4 w-4 shrink-0 text-muted-foreground" />
								{/if}
								{branch.name}
							</button>
							{#if openTagBranches[branchKey]}
								<div class="space-y-1 border-t p-2 pl-4">
									{#each branch.notions as notion (notion.id)}
										{@const notionKey = `${grade}:${notion.id}`}
										<div>
											<button
												class="flex w-full items-center gap-2 py-1 text-left text-sm"
												onclick={() => (openTagNotions[notionKey] = !openTagNotions[notionKey])}
											>
												{#if openTagNotions[notionKey]}
													<ChevronDown class="h-4 w-4 shrink-0 text-muted-foreground" />
												{:else}
													<ChevronRight class="h-4 w-4 shrink-0 text-muted-foreground" />
												{/if}
												<span class="font-medium">{notion.name}</span>
											</button>
											{#if openTagNotions[notionKey]}
												<div class="space-y-1 py-1 pl-6">
													{#each notion.points as point (point.id)}
														<MyCheckbox
															checked={isTagged(point.id)}
															onchange={() => toggleTag(point.id)}
														>
															<ProgrammePointLabel {point} />
														</MyCheckbox>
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
			{/each}
		</Card.Content>
	</Card.Root>
</div>

<!-- JSON Debug Dialog -->
<Dialog.Root bind:open={jsonDialogOpen}>
	<Dialog.Content class="max-h-[85vh] max-w-5xl">
		<Dialog.Header>
			<Dialog.Title class="flex items-center gap-2">
				<Braces class="h-5 w-5" />
				JSON de la {lore.learning.exercise}
			</Dialog.Title>
			<Dialog.Description class="flex items-center justify-between">
				<span>Données brutes importées de la base de données</span>
				<Button variant="outline" size="sm" onclick={copyJson}>
					{#if copied}
						<Check class="mr-1 h-4 w-4 text-green-500" />
						Copié
					{:else}
						<Copy class="mr-1 h-4 w-4" />
						Copier
					{/if}
				</Button>
			</Dialog.Description>
		</Dialog.Header>

		<CodeViewer
			value={formattedJson}
			language="json"
			height="60vh"
			label="JSON de la {lore.learning.exercise}"
		/>
	</Dialog.Content>
</Dialog.Root>

<!-- Markdown Debug Dialog -->
<Dialog.Root bind:open={markdownDialogOpen}>
	<Dialog.Content class="max-h-[90vh] w-[95vw] max-w-[1600px] sm:max-w-[1600px]">
		<Dialog.Header>
			<Dialog.Title class="flex items-center gap-2">
				<FileText class="h-5 w-5" />
				Markdown de la {lore.learning.exercise}
			</Dialog.Title>
			<Dialog.Description>
				Visualisation du markdown brut et rendu de l'énoncé et de la solution
			</Dialog.Description>
		</Dialog.Header>

		<Tabs.Root value="statement" class="w-full">
			<Tabs.List class="grid w-full grid-cols-2">
				<Tabs.Trigger value="statement">Énoncé</Tabs.Trigger>
				<Tabs.Trigger value="solution">Solution</Tabs.Trigger>
			</Tabs.List>

			<Tabs.Content value="statement" class="mt-4">
				<div class="grid grid-cols-2 gap-4">
					<!-- Raw Markdown -->
					<div class="flex flex-col">
						<h3 class="mb-2 text-sm font-medium text-muted-foreground">Source Markdown</h3>
						<div class="h-[50vh] overflow-hidden rounded-lg border">
							<CodeViewer
								value={exerciseContent.statement_md || '(Aucun énoncé)'}
								height="100%"
								label="Énoncé markdown"
								lineWrap
							/>
						</div>
					</div>
					<!-- Rendered -->
					<div class="flex flex-col">
						<h3 class="mb-2 text-sm font-medium text-muted-foreground">Rendu</h3>
						<div class="h-[50vh] overflow-auto rounded-lg border bg-background p-4">
							{#if exerciseContent.statement_md}
								<MarkdownRenderer
									content={exerciseContent.statement_md}
									genericFunctions={genericFunctionsConfig}
									onHashtagClick={searchByHashtag}
									showAuthoringErrors
								/>
							{:else}
								<p class="text-muted-foreground">(Aucun énoncé)</p>
							{/if}
						</div>
					</div>
				</div>
			</Tabs.Content>

			<Tabs.Content value="solution" class="mt-4">
				<div class="grid grid-cols-2 gap-4">
					<!-- Raw Markdown -->
					<div class="flex flex-col">
						<h3 class="mb-2 text-sm font-medium text-muted-foreground">Source Markdown</h3>
						<div class="h-[50vh] overflow-hidden rounded-lg border">
							<CodeViewer
								value={exerciseContent.solution_md || '(Aucune solution)'}
								height="100%"
								label="Solution markdown"
								lineWrap
							/>
						</div>
					</div>
					<!-- Rendered -->
					<div class="flex flex-col">
						<h3 class="mb-2 text-sm font-medium text-muted-foreground">Rendu</h3>
						<div class="h-[50vh] overflow-auto rounded-lg border bg-background p-4">
							{#if exerciseContent.solution_md}
								<MarkdownRenderer
									content={exerciseContent.solution_md}
									genericFunctions={genericFunctionsConfig}
									onHashtagClick={searchByHashtag}
									showAuthoringErrors
								/>
							{:else}
								<p class="text-muted-foreground">(Aucune solution)</p>
							{/if}
						</div>
					</div>
				</div>
			</Tabs.Content>
		</Tabs.Root>
	</Dialog.Content>
</Dialog.Root>

<!-- Share Dialog -->
<Dialog.Root open={shareDialogOpen} onOpenChange={handleShareDialogOpen}>
	<Dialog.Content class="max-h-[85vh] w-full max-w-md overflow-hidden sm:max-w-lg">
		<Dialog.Header>
			<Dialog.Title class="flex items-center gap-2">
				<Share2 class="h-5 w-5" />
				Partager la {lore.learning.exercise}
			</Dialog.Title>
			<Dialog.Description>
				{#if data.exercise.is_public}
					Cette {lore.learning.exercise} est publique. Copiez simplement le lien pour le partager.
				{:else}
					Créez des liens de partage pour donner accès à cette {lore.learning.exercise} sans authentification.
				{/if}
			</Dialog.Description>
		</Dialog.Header>

		{#if data.exercise.is_public}
			<!-- Public exercise: direct link copy -->
			<div class="mt-4 space-y-3">
				<div class="flex items-center gap-2">
					<Globe class="h-4 w-4 text-green-600" />
					<span class="text-sm font-medium text-green-600">{lore.learning.exercise} publique</span>
				</div>
				<div class="space-y-2">
					<div class="overflow-hidden rounded-lg border bg-muted/50 p-3">
						<code class="block truncate text-sm">{buildPublicUrl()}</code>
					</div>
					<div class="flex gap-2">
						<Button variant="outline" size="sm" class="flex-1" onclick={copyPublicUrl}>
							{#if copiedPublicLink}
								<Check class="mr-1 h-4 w-4 text-green-500" />
								Copié
							{:else}
								<Copy class="mr-1 h-4 w-4" />
								Copier le lien
							{/if}
						</Button>
						<QrCodeButton url={buildPublicUrl()} label={data.exercise.title ?? 'l’exercice'} />
					</div>
				</div>
				<p class="text-xs text-muted-foreground">
					Pas besoin de créer un token. Vous pouvez aussi créer des liens avec expiration ci-dessous
					si nécessaire.
				</p>
			</div>
			<Separator class="my-4" />
		{/if}

		<!-- Create token section -->
		<div class="space-y-4">
			<div>
				<label for="expiration-select" class="mb-2 block text-sm font-medium"> Expiration </label>
				<MySelect
					id="expiration-select"
					type="single"
					bind:value={selectedExpiration}
					items={expirationOptions}
					triggerClass="w-full h-9 rounded-md border border-input bg-background px-3 text-sm inline-flex items-center justify-between"
				/>
			</div>
			<Button class="w-full" onclick={createShareToken} disabled={creatingToken}>
				{#if creatingToken}
					<Clock class="mr-2 h-4 w-4 animate-spin" />
					Création...
				{:else}
					<Link class="mr-2 h-4 w-4" />
					Créer un lien
				{/if}
			</Button>
		</div>

		<!-- Existing tokens section -->
		{#if loadingTokens}
			<div class="mt-6 flex items-center justify-center py-8">
				<Clock class="h-5 w-5 animate-spin text-muted-foreground" />
				<span class="ml-2 text-sm text-muted-foreground">Chargement...</span>
			</div>
		{:else if shareTokens.length > 0}
			<Separator class="my-6" />
			<div class="space-y-3">
				<h3 class="text-sm font-medium">Liens existants</h3>
				<div class="space-y-2">
					{#each shareTokens as token (token.id)}
						{@const expired = isTokenExpired(token)}
						{@const inactive = !token.is_active}
						<div
							class="flex items-center justify-between rounded-lg border p-3 {expired || inactive
								? 'opacity-60'
								: ''}"
						>
							<div class="min-w-0 flex-1 space-y-1">
								<div class="flex items-center gap-2">
									<code class="rounded bg-muted px-2 py-0.5 font-mono text-xs">
										{token.token.substring(0, 8)}...
									</code>
									{#if expired}
										<Badge variant="destructive">Expiré</Badge>
									{:else if inactive}
										<Badge variant="secondary">Révoqué</Badge>
									{:else}
										<Badge variant="success">Actif</Badge>
									{/if}
								</div>
								<div class="flex items-center gap-3 text-xs text-muted-foreground">
									<span>Créé le {formatDate(token.created_at)}</span>
									{#if token.expires_at}
										<span>Expire le {formatDate(token.expires_at)}</span>
									{/if}
									<span>{token.access_count} accès</span>
								</div>
							</div>
							<div class="flex items-center gap-1">
								<Button
									variant="ghost"
									size="icon"
									onclick={() => copyShareUrl(token)}
									disabled={expired || inactive}
									title="Copier le lien"
								>
									{#if copiedTokenId === token.id}
										<Check class="h-4 w-4 text-green-500" />
									{:else}
										<Copy class="h-4 w-4" />
									{/if}
								</Button>
								<QrCodeButton
									url={expired || inactive ? null : buildShareUrl(token)}
									label={data.exercise.title ?? 'l’exercice'}
									unavailableReason={expired ? 'lien expiré' : 'lien révoqué'}
									containsToken
									variant="icon"
								/>
								<Button
									variant="ghost"
									size="icon"
									onclick={() => revokeShareToken(token.id)}
									disabled={revokingTokenId === token.id || inactive}
									title="Révoquer le lien"
									class="text-destructive hover:text-destructive"
								>
									{#if revokingTokenId === token.id}
										<Clock class="h-4 w-4 animate-spin" />
									{:else}
										<Trash2 class="h-4 w-4" />
									{/if}
								</Button>
							</div>
						</div>
					{/each}
				</div>
			</div>
		{:else}
			<div class="mt-6 py-8 text-center text-sm text-muted-foreground">
				Aucun lien de partage créé pour cette {lore.learning.exercise}.
			</div>
		{/if}
	</Dialog.Content>
</Dialog.Root>

<!-- PDF Download Dialog -->
<Dialog.Root bind:open={showPdfDialog}>
	<Dialog.Content class="sm:max-w-md">
		<Dialog.Header>
			<Dialog.Title>Télécharger en PDF</Dialog.Title>
			<Dialog.Description>Voulez-vous inclure la correction dans le PDF ?</Dialog.Description>
		</Dialog.Header>
		<Dialog.Footer class="flex-col gap-2 sm:flex-row">
			<Button variant="outline" onclick={() => downloadPdf(false)} class="w-full sm:w-auto">
				Sans correction
			</Button>
			<Button onclick={() => downloadPdf(true)} class="w-full sm:w-auto">Avec correction</Button>
		</Dialog.Footer>
	</Dialog.Content>
</Dialog.Root>
