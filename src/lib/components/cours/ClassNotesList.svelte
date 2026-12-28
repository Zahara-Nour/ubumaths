<!--
	ClassNotesList
	==============

	Les notes de cours d'une classe (PDF du Drive du professeur), rangées par
	sous-dossier, la plus récente en haut. Élève et professeur ; `actions` ajoute
	les gestes du professeur au bout de chaque ligne.

	@module components/cours/ClassNotesList
-->
<script lang="ts" generics="T extends ClassNote">
	import type { Snippet } from 'svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import type { ClassNote } from '#lib/types/class-notes.ts';
	import { groupClassNotes } from '#lib/utils/class-notes.ts';
	import { Download, FileText } from '@lucide/svelte';

	interface Props {
		notes: T[];
		classId: string;
		/** `false` avant l'association du dossier : les notes ne s'ouvrent pas encore. */
		openable?: boolean;
		actions?: Snippet<[T]>;
	}

	let { notes, classId, openable = true, actions }: Props = $props();

	let sections = $derived(groupClassNotes(notes));

	const formatDate = (iso: string) =>
		new Date(iso).toLocaleDateString('fr-FR', {
			day: 'numeric',
			month: 'short',
			year: 'numeric',
			timeZone: 'Europe/Paris'
		});
</script>

{#if notes.length === 0}
	<p class="text-sm text-muted-foreground">Pas encore de notes</p>
{:else}
	<div class="space-y-4">
		{#each sections as section (section.title)}
			<div>
				{#if section.title}
					<h4 class="mb-1 text-sm font-medium text-muted-foreground">{section.title}</h4>
				{/if}
				<ul class="divide-y">
					{#each section.notes as note (note.id)}
						{@const href = `/api/class-notes/${classId}/${note.id}`}
						<li class="flex flex-wrap items-center justify-end gap-x-2 py-1">
							{#if openable}
								<a
									{href}
									target="_blank"
									rel="noopener"
									class="flex min-h-11 min-w-40 flex-1 items-center gap-3 rounded-md hover:underline"
								>
									<FileText class="h-5 w-5 shrink-0 text-red-500" />
									<span class="min-w-0 flex-1 break-words">{note.title}</span>
								</a>
							{:else}
								<span class="flex min-h-11 min-w-40 flex-1 items-center gap-3">
									<FileText class="h-5 w-5 shrink-0 text-red-500" />
									<span class="min-w-0 flex-1 break-words">{note.title}</span>
								</span>
							{/if}
							<time datetime={note.modifiedAt} class="shrink-0 text-xs text-muted-foreground">
								{formatDate(note.modifiedAt)}
							</time>
							{#if openable}
								<Button
									variant="ghost"
									size="icon"
									href={`${href}?download`}
									data-sveltekit-reload
									aria-label={`Télécharger ${note.title}`}
								>
									<Download class="h-4 w-4" />
								</Button>
							{/if}
							{@render actions?.(note)}
						</li>
					{/each}
				</ul>
			</div>
		{/each}
	</div>
{/if}
