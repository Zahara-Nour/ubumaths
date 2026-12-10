<!--
	HomeworkItemCard
	================
	Carte « Mon travail » d'un travail à faire du cahier de texte (ADR 0053,
	mon-travail PR 1).

	Montre le texte de la ligne (formules comprises, pastilles et sujets cachés
	déjà retirés par le serveur), la classe, « Cahier de texte » comme origine,
	l'échéance, et une case « Fait ».

	La carte n'est PAS un lien : elle porte une case à cocher, et une case dans
	un lien serait du HTML invalide. Le texte peut contenir ses propres liens
	(fiches citées).

	Coche : la case change tout de suite ; le serveur enregistre ; en cas
	d'échec, message « La coche n'a pas été enregistrée » et retour à l'état
	précédent. En cas de succès, la page se recharge pour ranger la carte
	(« Fait cette semaine » ou sa place d'avant).
-->

<script lang="ts">
	import { invalidateAll } from '$app/navigation';
	import * as Card from '#lib/components/ui/card/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import JournalContent from '#lib/components/journal/JournalContent.svelte';
	import { BookOpenCheck, Clock, GraduationCap } from '@lucide/svelte';
	import { format, formatDistanceToNow } from 'date-fns';
	import { fr } from 'date-fns/locale';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import type { WorkItem } from '#lib/types/student-inbox.ts';

	interface Props {
		item: WorkItem;
	}

	let { item }: Props = $props();

	const SAVE_ERROR = 'La coche n’a pas été enregistrée';

	// État affiché de la case : suit le serveur, sauf pendant un enregistrement.
	// svelte-ignore state_referenced_locally
	let checked = $state(item.status === 'done');
	let saving = $state(false);

	/**
	 * Ligne d'échéance. `dueAt` vaut la fin du jour d'échéance (UTC) : on en lit
	 * la date seule, sans heure, pour ne pas la décaler d'un fuseau.
	 */
	const dateLabel = $derived.by(() => {
		if (item.status === 'done' && item.doneAt) {
			return `Fait ${formatDistanceToNow(new Date(item.doneAt), { locale: fr, addSuffix: true })}`;
		}
		if (!item.dueAt) return 'Sans échéance';
		const day = new Date(`${item.dueAt.slice(0, 10)}T12:00:00`);
		return `À rendre pour le ${format(day, 'EEEE d MMMM', { locale: fr })}`;
	});

	async function saveDone(next: boolean) {
		const previous = !next;
		saving = true;
		let saved = false;
		try {
			const response = await fetch('/api/student/journal-homework/done', {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({ homeworkId: item.itemId, done: next })
			});
			saved = response.ok;
		} catch {
			saved = false;
		} finally {
			saving = false;
		}

		if (!saved) {
			checked = previous;
			toaster.error(SAVE_ERROR);
			return;
		}
		// Coche enregistrée : la liste est relue pour ranger la carte.
		await invalidateAll();
	}
</script>

<Card.Root class="flex flex-col gap-3 p-4" data-testid="homework-item-card">
	<div class="flex flex-wrap items-center gap-2">
		<Badge variant="secondary">
			<BookOpenCheck class="mr-1 h-3 w-3" />
			Cahier de texte
		</Badge>
		{#if item.className}
			<span class="flex items-center gap-1 text-xs text-muted-foreground">
				<GraduationCap class="h-3 w-3 flex-shrink-0" />
				<span class="truncate">{item.className}</span>
			</span>
		{/if}
	</div>

	<div class="min-w-0 text-sm" class:text-muted-foreground={item.status === 'done'}>
		<JournalContent content={item.content} links={{ role: 'student' }} />
	</div>

	<div class="flex flex-wrap items-center justify-between gap-3">
		<p class="flex items-center gap-1 text-xs text-muted-foreground">
			<Clock class="h-3 w-3 flex-shrink-0" />
			<span>{dateLabel}</span>
		</p>
		<MyCheckbox bind:checked label="Fait" disabled={saving} onchange={saveDone} />
	</div>
</Card.Root>
