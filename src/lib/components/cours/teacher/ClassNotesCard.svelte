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
	import { enhance } from '#lib/utils/enhance.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import * as Dialog from '#lib/components/ui/dialog/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import ClassNotesList from '../ClassNotesList.svelte';
	import ClassNotesFolderPicker from './ClassNotesFolderPicker.svelte';
	import type { ClassNotesResult, TeacherClassNote } from '#lib/types/class-notes.ts';
	import { Eye, EyeOff, NotebookPen } from '@lucide/svelte';

	interface Props {
		classId: string;
		studentCount: number;
		/** Dossier associé, `null` s'il n'y en a pas. */
		folderName: string | null;
		notes: Promise<ClassNotesResult<TeacherClassNote>> | null;
	}

	let { classId, studentCount, folderName, notes }: Props = $props();

	let showUnlink = $state(false);

	/**
	 * Dernier résultat reçu : il reste affiché pendant la relecture qui suit chaque
	 * action de la page, au lieu d'un « Chargement… » qui ferait sauter la liste.
	 */
	let shown = $state<ClassNotesResult<TeacherClassNote> | null>(null);

	$effect(() => {
		if (!notes) {
			shown = null;
			return;
		}
		let current = true;
		notes
			.catch((): ClassNotesResult<TeacherClassNote> => ({ status: 'unavailable' }))
			.then((result) => {
				if (current) shown = result;
			});
		return () => {
			current = false;
		};
	});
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

<!-- Cible du bouton « Notes de cours » de la page « Mes cours » ; marge = barre et bandeau fixes. -->
<Card.Root id="notes-de-cours" class="mb-6 scroll-mt-40">
	<Card.Content class="space-y-3 p-4">
		<div class="flex items-center gap-2 text-sm font-medium">
			<NotebookPen class="h-4 w-4" />
			Notes de cours
		</div>

		{#if folderName !== null && notes}
			<p class="text-sm text-muted-foreground">
				Dossier Google Drive « {folderName} ». Les élèves de cette classe voient ses PDF dès leur arrivée.
			</p>
			{#if shown === null}
				<p class="text-sm text-muted-foreground" role="status">Chargement des notes…</p>
			{:else if shown.status === 'ok'}
				<ClassNotesList notes={shown.notes} {classId} actions={hideAction} />
			{:else}
				<p class="text-sm text-muted-foreground">
					Notes indisponibles pour l’instant : Google ne répond pas, ou le dossier n’est plus
					partagé.
				</p>
			{/if}
			<Button size="sm" variant="ghost" onclick={() => (showUnlink = true)}>
				Dissocier le dossier
			</Button>
		{:else}
			<ClassNotesFolderPicker {classId} {studentCount} />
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
