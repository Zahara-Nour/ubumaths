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

	Fiches citées (ADR 0053, « Fiche citée ») : leur lien mène à la distribution
	que retient la ligne ; une fiche pas encore ouverte reste du texte, avec
	« Pas encore ouverte par ton professeur ». Une ligne qui ne fait que citer
	des fiches n'a pas de case : elle est « faite » quand les fiches le sont.
	Sinon la case reste, avec l'avancement des fiches (« 4 / 7 exercices »).

	Exercices Blocs cités (mon-travail PR 4) : même règle. Le lien mène à
	l'exercice s'il est ouvert à l'élève (donné à sa classe ou à lui), sinon du
	texte et « Pas encore ouvert par ton professeur » ; « Réussi » (ou
	« 1 / 2 exercices Blocs réussis ») quand c'est le cas.

	Contrôles cités (mon-travail PR 6) : même règle. Le lien mène aux résultats ou à la
	passation s'il est donné à l'élève (à sa classe ou à lui), sinon du texte et « Pas encore
	donné par ton professeur » ; « Fait » (ou « 1 / 2 contrôles faits ») quand au moins une
	tentative est terminée.

	Exercices cités (mon-travail PR 8) : même règle. Le lien mène à l'exercice s'il est ouvert à
	l'élève, sinon du texte et « Pas encore ouvert par ton professeur » ; « Fait » (ou « 1 / 2
	exercices faits ») quand l'élève les a marqués « complétés ».

	Exercices Python cités (mon-travail PR 9) : même règle. Le lien mène à l'exercice s'il est
	ouvert à l'élève (public, ou donné à sa classe ou à lui), sinon du texte et « Pas encore ouvert
	par ton professeur » ; « Exercice Python réussi » (ou « 1 / 2 exercices Python réussis ») au
	premier essai juste.

	Séries citées (mon-travail PR 10) : le lien lance toujours la série ; « 2 / 5 modèles faits »
	(réussis au moins une fois depuis la séance ; pas « réussis » au sens de Mon cours), « Série faite » quand tous le sont. Série introuvable :
	« Série introuvable », et la ligne garde sa case.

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

	const cited = $derived(item.citedWorksheets);
	const blocks = $derived(item.citedBlocks);
	const controls = $derived(item.citedAssessments);
	const exercises = $derived(item.citedExercises);
	const exercisesLabel = $derived.by(() => {
		if (!exercises || exercises.done === 0) return null;
		if (exercises.done === exercises.total && exercises.total === 1) return 'Exercice fait';
		return `${exercises.done} / ${exercises.total} exercices faits`;
	});
	const controlsLabel = $derived.by(() => {
		if (!controls || controls.done === 0) return null;
		if (controls.done === controls.total && controls.total === 1) return 'Contrôle fait';
		return `${controls.done} / ${controls.total} contrôles faits`;
	});
	const python = $derived(item.citedPython);
	const pythonLabel = $derived.by(() => {
		if (!python || python.solved === 0) return null;
		if (python.solved === python.total && python.total === 1) return 'Exercice Python réussi';
		return `${python.solved} / ${python.total} exercices Python réussis`;
	});
	const constructions = $derived(item.citedConstructions);
	const series = $derived(item.citedSeries);
	const seriesLabel = $derived.by(() => {
		if (!series || series.missing || series.total === 0) return null;
		if (series.mastered === series.total) return 'Série faite';
		return `${series.mastered} / ${series.total} modèles faits`;
	});
	const automatic = $derived(Boolean(item.homeworkAutomatic));
	const blocksLabel = $derived.by(() => {
		if (!blocks || blocks.solved === 0) return null;
		if (blocks.solved === blocks.total && blocks.total === 1) return 'Réussi';
		return `${blocks.solved} / ${blocks.total} exercices Blocs réussis`;
	});
	const progressLabel = $derived(
		cited && cited.progress.total > 0
			? `${cited.progress.done} / ${cited.progress.total} exercice${cited.progress.total > 1 ? 's' : ''}`
			: null
	);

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
		<JournalContent
			content={item.content}
			links={{
				role: 'student',
				worksheetLinks: cited?.links,
				blocklyLinks: blocks?.links,
				assessmentLinks: controls?.links,
				exerciseLinks: exercises?.links,
				pythonLinks: python?.links,
				constructionLinks: constructions?.links
			}}
		/>
	</div>

	{#if cited?.notOpen}
		<p class="text-xs text-muted-foreground" data-testid="homework-not-open">
			Pas encore ouverte par ton professeur
		</p>
	{/if}
	{#if blocks?.notOpen}
		<p class="text-xs text-muted-foreground" data-testid="homework-blocks-not-open">
			Pas encore ouvert par ton professeur
		</p>
	{/if}

	{#if exercises?.notOpen}
		<p class="text-xs text-muted-foreground" data-testid="homework-exercises-not-open">
			Pas encore ouvert par ton professeur
		</p>
	{/if}

	{#if python?.notOpen}
		<p class="text-xs text-muted-foreground" data-testid="homework-python-not-open">
			Pas encore ouvert par ton professeur
		</p>
	{/if}

	{#if constructions?.notOpen}
		<p class="text-xs text-muted-foreground" data-testid="homework-construction-not-open">
			Pas encore disponible
		</p>
	{/if}

	{#if series?.missing}
		<p class="text-xs text-muted-foreground" data-testid="homework-series-missing">
			Série introuvable
		</p>
	{/if}

	{#if controls?.notGiven}
		<p class="text-xs text-muted-foreground" data-testid="homework-assessments-not-given">
			Pas encore donné par ton professeur
		</p>
	{/if}

	<div class="flex flex-wrap items-center justify-between gap-3">
		<p class="flex items-center gap-1 text-xs text-muted-foreground">
			<Clock class="h-3 w-3 flex-shrink-0" />
			<span>{dateLabel}</span>
		</p>
		<div class="flex items-center gap-3">
			{#if blocksLabel}
				<Badge variant="outline" data-testid="homework-blocks-solved">{blocksLabel}</Badge>
			{/if}
			{#if controlsLabel}
				<Badge variant="outline" data-testid="homework-assessments-done">{controlsLabel}</Badge>
			{/if}
			{#if exercisesLabel}
				<Badge variant="outline" data-testid="homework-exercises-done">{exercisesLabel}</Badge>
			{/if}
			{#if pythonLabel}
				<Badge variant="outline" data-testid="homework-python-solved">{pythonLabel}</Badge>
			{/if}
			{#if seriesLabel}
				<Badge variant="outline" data-testid="homework-series-progress">{seriesLabel}</Badge>
			{/if}
			{#if progressLabel}
				<span class="text-xs text-muted-foreground" data-testid="homework-progress">
					{progressLabel}
				</span>
			{/if}
			<!-- Ligne qui ne fait que citer : pas de case, « Fait il y a … » le dit -->
			{#if !automatic}
				<MyCheckbox bind:checked label="Fait" disabled={saving} onchange={saveDone} />
			{/if}
		</div>
	</div>
</Card.Root>
