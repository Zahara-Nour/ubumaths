<!--
	ClassNotesCard
	==============

	« Notes de cours » d'une classe, côté professeur : associer un dossier Google
	Drive après en avoir vu le contenu, masquer une note, dissocier.

	Vise les actions `linkNotesFolder`, `unlinkNotesFolder` et `setNoteHidden` de la
	page Cours d'une classe : le composant ne vit que là.

	@module components/cours/teacher/ClassNotesCard
-->
<script lang="ts">
	import { z } from 'zod';
	import { enhance } from '#lib/utils/enhance.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import * as Dialog from '#lib/components/ui/dialog/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import MySelect from '#lib/components/MySelect.svelte';
	import ClassNotesList from '../ClassNotesList.svelte';
	import type { ClassNotesResult, TeacherClassNote } from '#lib/types/class-notes.ts';
	import { Eye, EyeOff, NotebookPen } from '@lucide/svelte';

	interface Props {
		classId: string;
		/** Dossier associé, `null` s'il n'y en a pas. */
		folderName: string | null;
		notes: Promise<ClassNotesResult<TeacherClassNote>> | null;
	}

	let { classId, folderName, notes }: Props = $props();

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
	let showUnlink = $state(false);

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

	async function openChoice() {
		folderId = '';
		preview = null;
		choices = await read(foldersSchema);
	}

	async function choose(id: string) {
		folderId = id;
		preview = null;
		const content = await read(previewSchema, `?folderId=${encodeURIComponent(id)}`);
		// Une réponse lente ne doit pas montrer le contenu d'un AUTRE dossier.
		if (folderId === id) preview = content?.notes ?? null;
	}

	function cancel() {
		choices = null;
		folderId = '';
		preview = null;
	}
</script>

{#snippet hideAction(note: TeacherClassNote)}
	{#if note.hidden}<Badge variant="secondary">Masquée</Badge>{/if}
	<form method="POST" action="?/setNoteHidden" use:enhance>
		<input type="hidden" name="fileId" value={note.id} />
		<input type="hidden" name="hidden" value={!note.hidden} />
		<Button
			type="submit"
			variant="ghost"
			size="sm"
			aria-label={`${note.hidden ? 'Réafficher' : 'Masquer'} ${note.title}`}
		>
			{#if note.hidden}
				<Eye class="mr-1 h-4 w-4" />Réafficher
			{:else}
				<EyeOff class="mr-1 h-4 w-4" />Masquer
			{/if}
		</Button>
	</form>
{/snippet}

<Card.Root class="mb-6">
	<Card.Content class="space-y-3 p-4">
		<div class="flex items-center gap-2 text-sm font-medium">
			<NotebookPen class="h-4 w-4" />
			Notes de cours
		</div>

		{#if folderName !== null && notes}
			<p class="text-sm text-muted-foreground">
				Dossier Google Drive « {folderName} ». Les élèves de cette classe voient ses PDF dès leur arrivée.
			</p>
			{#await notes}
				<p class="text-sm text-muted-foreground" role="status">Chargement des notes…</p>
			{:then result}
				{#if result.status === 'ok'}
					<ClassNotesList notes={result.notes} {classId} actions={hideAction} />
				{:else}
					<p class="text-sm text-muted-foreground">
						Notes indisponibles pour l’instant : Google ne répond pas, ou le dossier n’est plus
						partagé.
					</p>
				{/if}
			{:catch}
				<p class="text-sm text-muted-foreground">Notes indisponibles pour l’instant.</p>
			{/await}
			<Button size="sm" variant="ghost" onclick={() => (showUnlink = true)}>
				Dissocier le dossier
			</Button>
		{:else}
			{#if choices === null}
				<p class="text-sm text-muted-foreground">
					Associez un dossier de votre Google Drive : ses PDF seront lisibles par les élèves de
					cette classe.
				</p>
				<Button size="sm" onclick={openChoice} disabled={loading}>Associer un dossier</Button>
			{:else}
				{#if choices.folders.length === 0}
					<p class="text-sm text-muted-foreground">
						Aucun dossier disponible. Dans Google Drive, partagez le dossier en « Lecteur » avec
						{#if choices.robotEmail}<code class="break-all">{choices.robotEmail}</code>{/if}.
					</p>
				{:else}
					<MySelect
						items={folderItems}
						value={folderId}
						placeholder="Choisir un dossier"
						onValueChange={choose}
					/>
				{/if}
				{#if preview}
					<div class="rounded-md border p-3">
						<p class="mb-2 text-sm font-medium">Les élèves de cette classe verront :</p>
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
		{/if}
	</Card.Content>
</Card.Root>

<Dialog.Root bind:open={showUnlink}>
	<Dialog.Content>
		<Dialog.Header>
			<Dialog.Title>Dissocier le dossier ?</Dialog.Title>
			<Dialog.Description>
				Les élèves ne verront plus ces notes. Elles restent dans votre Google Drive. Si vous
				associez de nouveau ce dossier, les notes masquées redeviendront visibles.
			</Dialog.Description>
		</Dialog.Header>
		<Dialog.Footer>
			<Button variant="outline" onclick={() => (showUnlink = false)}>Annuler</Button>
			<form method="POST" action="?/unlinkNotesFolder" use:enhance>
				<Button type="submit" variant="destructive" onclick={() => (showUnlink = false)}>
					Dissocier
				</Button>
			</form>
		</Dialog.Footer>
	</Dialog.Content>
</Dialog.Root>
