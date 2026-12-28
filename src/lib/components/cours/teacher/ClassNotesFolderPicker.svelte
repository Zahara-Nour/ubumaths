<!--
	ClassNotesFolderPicker
	======================

	Choisir le dossier Google Drive d'une classe : liste des dossiers partagés, aperçu
	du contenu, puis association. Composant à part de `ClassNotesCard` : son état
	disparaît avec lui dès qu'un dossier est associé, jamais de choix périmé.

	@module components/cours/teacher/ClassNotesFolderPicker
-->
<script lang="ts">
	import { z } from 'zod';
	import { enhance } from '#lib/utils/enhance.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import MySelect from '#lib/components/MySelect.svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { Check, Copy, RefreshCw } from '@lucide/svelte';
	import ClassNotesList from '../ClassNotesList.svelte';

	interface Props {
		classId: string;
		/** Élèves actifs de la classe : annoncé avant d'associer, pour repérer une erreur de classe. */
		studentCount: number;
	}

	let { classId, studentCount }: Props = $props();

	let copied = $state(false);
	let audience = $derived(
		studentCount === 0
			? 'Aucun élève dans cette classe pour l’instant. Ses futurs élèves verront :'
			: studentCount === 1
				? '1 élève verra ces notes :'
				: `${studentCount} élèves verront ces notes :`
	);

	async function copyRobotEmail(email: string) {
		try {
			await navigator.clipboard.writeText(email);
			copied = true;
			setTimeout(() => (copied = false), 2000);
		} catch {
			toaster.error('Impossible de copier l’adresse');
		}
	}

	const foldersSchema = z.object({
		robotEmail: z.string().nullable(),
		folders: z.array(z.object({ id: z.string(), name: z.string() }))
	});
	const previewSchema = z.object({
		notes: z.array(
			z.object({
				id: z.string(),
				title: z.string(),
				modifiedAt: z.string(),
				section: z.string()
			})
		)
	});

	let choices = $state<z.infer<typeof foldersSchema> | null>(null);
	let folderId = $state('');
	let preview = $state<z.infer<typeof previewSchema>['notes'] | null>(null);
	let loading = $state(false);
	let failed = $state(false);
	let folderItems = $derived(
		(choices?.folders ?? []).map((folder) => ({ value: folder.id, label: folder.name }))
	);

	async function read<T>(schema: z.ZodType<T>, query = ''): Promise<T | null> {
		loading = true;
		failed = false;
		try {
			const response = await fetch(`/api/teacher/class-notes/folders${query}`);
			if (!response.ok) throw new Error(String(response.status));
			return schema.parse(await response.json());
		} catch {
			failed = true;
			return null;
		} finally {
			loading = false;
		}
	}

	// Numéro de la dernière demande de liste ; « Annuler » le change aussi.
	let listRequest = 0;

	async function openChoice() {
		folderId = '';
		preview = null;
		const request = ++listRequest;
		const list = await read(foldersSchema);
		// Échec : garder la liste et les étapes déjà affichées. Annulé entre-temps : ne rien rouvrir.
		if (list && request === listRequest) choices = list;
	}

	async function choose(id: string) {
		folderId = id;
		preview = null;
		const content = await read(previewSchema, `?folderId=${encodeURIComponent(id)}`);
		// Une réponse lente ne doit pas montrer le contenu d'un AUTRE dossier.
		if (folderId === id) preview = content?.notes ?? null;
	}

	function cancel() {
		listRequest++;
		choices = null;
		folderId = '';
		preview = null;
	}
</script>

{#if choices === null}
	<p class="text-sm text-muted-foreground">
		Associez un dossier de votre Google Drive : ses PDF seront lisibles par les élèves de cette
		classe.
	</p>
	<Button size="sm" onclick={openChoice} disabled={loading}>Associer un dossier</Button>
{:else}
	{#if choices.folders.length === 0}
		<p class="text-sm text-muted-foreground">Aucun dossier disponible.</p>
	{:else}
		<MySelect
			items={folderItems}
			value={folderId}
			placeholder="Choisir un dossier"
			onValueChange={choose}
		/>
	{/if}
	{#if !preview}
		<div class="space-y-2 rounded-md bg-muted/50 p-3 text-sm">
			<p class="font-medium">Le dossier n’est pas dans la liste ?</p>
			<ol class="list-decimal space-y-1 pl-5">
				<li>Dans Google Drive : clic droit sur le dossier de l’élève, puis « Partager ».</li>
				<li>
					Ajoutez cette adresse en « Lecteur » :
					{#if choices.robotEmail}
						{@const email = choices.robotEmail}
						<code class="break-all">{email}</code>
						<Button size="sm" variant="outline" onclick={() => copyRobotEmail(email)}>
							{#if copied}
								<Check class="mr-1 h-4 w-4" />Copiée
							{:else}
								<Copy class="mr-1 h-4 w-4" />Copier l’adresse
							{/if}
						</Button>
					{/if}
				</li>
				<li>
					Attendez deux ou trois minutes, puis
					<Button size="sm" variant="outline" onclick={openChoice} disabled={loading}>
						<RefreshCw class="mr-1 h-4 w-4" />Actualiser la liste
					</Button>
				</li>
			</ol>
		</div>
	{/if}
	{#if preview}
		<div class="rounded-md border p-3">
			<p class="mb-2 text-sm font-medium">{audience}</p>
			<div class="max-h-80 overflow-y-auto">
				<ClassNotesList notes={preview} {classId} openable={false} />
			</div>
		</div>
	{/if}
	<div class="flex flex-wrap gap-2">
		{#if preview}
			<form method="POST" action="?/linkNotesFolder" use:enhance>
				<input type="hidden" name="folderId" value={folderId} />
				<Button type="submit" size="sm">Associer ce dossier</Button>
			</form>
		{/if}
		<Button size="sm" variant="ghost" onclick={cancel}>Annuler</Button>
	</div>
{/if}
{#if loading}
	<p class="text-sm text-muted-foreground" role="status">Lecture de Google Drive…</p>
{:else if failed}
	<p class="text-sm text-destructive" role="alert">
		Google Drive ne répond pas pour l’instant. Réessayez dans un instant.
	</p>
{/if}
