<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	import { goto } from '$app/navigation';
	import NotebookView from '#lib/components/notebook/NotebookView.svelte';
	import ShareNotebookDialog from '#lib/components/notebook/ShareNotebookDialog.svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import { Alert } from '#lib/components/ui/alert/index.ts';
	import { Share2, BarChart3, Eye, Pencil, Info } from '@lucide/svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';

	type CopyState = 'none' | 'pending' | 'limit' | 'failed';

	let { data } = $props();

	let shareDialogOpen = $state(false);
	let previewMode = $state(false);

	// V265 : élève sans copie d'un carnet assigné non verrouillé. La copie est
	// demandée par POST (jamais par le `load`, qui tourne aussi au survol).
	let copyState = $state<CopyState>('none');
	// Dès le rendu serveur : pas de carnet du prof affiché (ni Python lancé)
	// avant la réponse du POST.
	let copyPending = $derived(
		data.needsStudentCopy && (copyState === 'none' || copyState === 'pending')
	);

	function isCopyResult(value: unknown): value is { kind: 'copy'; id: string } | { kind: 'limit' } {
		if (typeof value !== 'object' || value === null) return false;
		const kind = (value as { kind?: unknown }).kind;
		if (kind === 'limit') return true;
		return kind === 'copy' && typeof (value as { id?: unknown }).id === 'string';
	}

	async function openStudentCopy(originId: string): Promise<void> {
		copyState = 'pending';
		try {
			const res = await fetch(`/api/python-notebooks/${originId}/student-copy`, { method: 'POST' });
			const body: unknown = await res.json().catch(() => null);
			// L'élève a pu changer de carnet pendant la requête.
			if (data.notebook.id !== originId) return;
			if (!res.ok || !isCopyResult(body)) {
				copyState = 'failed';
				toaster.error('Impossible d’ouvrir ta copie de ce carnet');
				return;
			}
			if (body.kind === 'limit') {
				copyState = 'limit';
				return;
			}
			await goto(`/python-notebook/${body.id}`, { replaceState: true });
		} catch {
			if (data.notebook.id !== originId) return;
			copyState = 'failed';
			toaster.error('Impossible d’ouvrir ta copie de ce carnet');
		}
	}

	// Effet de bord voulu : la requête part à l'arrivée sur un carnet qui
	// demande une copie (SvelteKit réutilise la page d'un carnet à l'autre).
	$effect(() => {
		if (data.needsStudentCopy) void openStudentCopy(data.notebook.id);
		else copyState = 'none';
	});

	let isOwnerTeacher = $derived(data.isOwner && data.userRole === 'teacher');

	function handleShare() {
		shareDialogOpen = true;
	}

	function handleResults() {
		goto(`/python-notebook/${data.notebook.id}/results`);
	}

	function togglePreviewMode() {
		previewMode = !previewMode;
	}
</script>

<div class="container mx-auto max-w-7xl px-4 py-4">
	<!-- Header -->
	<div class="mb-4 flex items-center justify-between">
		<div>
			<BackLink href="/python-notebook" label="Retour aux notebooks" />
			<div>
				<h1 class="text-2xl font-bold">{data.notebook.title}</h1>
				{#if data.notebook.description}
					<p class="mt-1 text-sm text-muted-foreground">{data.notebook.description}</p>
				{/if}
				{#if data.isStudentCopy}
					<p class="mt-1 text-sm text-muted-foreground">
						Ta copie de ce carnet : tes changements sont enregistrés pour toi, tes vérifications
						sont transmises à ton {lore.entities.teacher}.
					</p>
				{/if}
			</div>
		</div>
		{#if isOwnerTeacher}
			<div class="flex items-center gap-2">
				<Button
					variant={previewMode ? 'default' : 'outline'}
					onclick={togglePreviewMode}
					title={previewMode
						? `Quitter la vue ${lore.entities.student} et revenir à l'édition`
						: `Voir et tester le notebook tel qu'un ${lore.entities.student} le verra (sans enregistrer les vérifications)`}
				>
					{#if previewMode}
						<Pencil class="mr-2 h-4 w-4" />
						Retour édition
					{:else}
						<Eye class="mr-2 h-4 w-4" />
						Vue {lore.entities.student}
					{/if}
				</Button>
				<Button variant="outline" onclick={handleResults}>
					<BarChart3 class="mr-2 h-4 w-4" />
					Résultats
				</Button>
				<Button variant="outline" onclick={handleShare}>
					<Share2 class="mr-2 h-4 w-4" />
					Partager
				</Button>
			</div>
		{/if}
	</div>

	{#if copyState === 'limit'}
		<Alert class="mb-4 border-primary/50 bg-primary/10">
			<Info class="size-4 text-primary" />
			<div class="ml-2">
				<p class="text-sm font-medium text-foreground">Tu as déjà 50 carnets</p>
				<p class="text-xs text-muted-foreground">
					Supprimes-en un pour pouvoir travailler dans ce carnet. En attendant, il s’affiche en
					lecture seule.
				</p>
			</div>
		</Alert>
	{/if}

	{#if copyPending}
		<p class="py-8 text-center text-sm text-muted-foreground">Ouverture de ta copie…</p>
	{:else}
		<!-- Notebook — `{#key}`: SvelteKit reuses this page between two notebooks;
		     one NotebookView (one store, one execution lock) per notebook. -->
		{#key data.notebook.id}
			<NotebookView
				notebookId={data.notebook.id}
				isReadonly={data.readonly}
				isTeacher={isOwnerTeacher}
				{previewMode}
				foreignStudentNotebook={data.foreignStudentNotebook}
				checkpointNotebookId={data.checkpointNotebookId}
			/>
		{/key}
	{/if}
</div>

<!-- Share Dialog -->
{#if data.isOwner && data.userRole === 'teacher'}
	<ShareNotebookDialog
		bind:open={shareDialogOpen}
		notebookId={data.notebook.id}
		notebookTitle={data.notebook.title}
	/>
{/if}
