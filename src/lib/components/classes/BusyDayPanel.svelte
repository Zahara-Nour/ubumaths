<!--
  « Ce jour-là », dans la fenêtre d'ajout ou de déplacement d'un cours
  ===================================================================

  Les autres cours du professeur et les heures prises dans son agenda. Une heure déjà prise
  avertit, sans jamais bloquer ; un agenda illisible se dit, la journée n'est alors pas dite libre.
-->
<script lang="ts">
	import { formatLessonDay, lessonEndTime, parisNow } from '#lib/utils/class-lessons.ts';
	import { busyDayLines, type BusyDay } from '#lib/utils/busy-day.ts';
	import { formatTimeDisplay } from '#lib/utils/schedule.ts';

	// ==========================================================================
	// TYPES
	// ==========================================================================

	interface Props {
		/** `AAAA-MM-JJ`, vide tant qu'aucun jour n'est choisi. */
		date: string;
		startTime: string;
		minutes: number;
		/** Le cours qu'on déplace : il ne se gêne pas lui-même. */
		ignoredLessonId?: string | null;
		/** Plusieurs cours d'un coup : seul le premier jour est regardé, on le dit. */
		firstOnly?: boolean;
	}

	// ==========================================================================
	// VARIABLES
	// ==========================================================================

	let { date, startTime, minutes, ignoredLessonId = null, firstOnly = false }: Props = $props();

	const planned = $derived.by(() => {
		const end = startTime ? lessonEndTime(startTime, minutes) : null;
		return end ? { start: startTime, end } : null;
	});

	// Une année tapée au clavier passe par « 0002 » : rien à lire avant aujourd'hui
	const day = $derived(date && date >= parisNow().date ? readDay(date) : null);

	// ==========================================================================
	// FUNCTIONS
	// ==========================================================================

	/** `null` : illisible. */
	async function readDay(wanted: string): Promise<BusyDay | null> {
		try {
			const response = await fetch(`/api/teacher/busy-day?date=${wanted}`);
			const isJson = response.headers.get('content-type')?.includes('application/json');
			return response.ok && isJson ? ((await response.json()) as BusyDay) : null;
		} catch {
			return null;
		}
	}
</script>

<!-- Toujours dans la page : une zone `aria-live` créée avec son texte n'est pas annoncée -->
<div aria-live="polite">
	{#if day}
		<div class="space-y-1 rounded-md border border-border p-3 text-sm">
			<p class="font-medium text-foreground first-letter:uppercase">{formatLessonDay(date)}</p>
			{#await day}
				<p class="text-muted-foreground">Lecture de votre agenda…</p>
			{:then read}
				{#if read === null}
					<p class="text-destructive">
						Agenda indisponible : vérifiez vous-même que l’heure est libre.
					</p>
				{:else}
					{@const lines = busyDayLines(read, planned, ignoredLessonId)}
					{#if lines.length > 0}
						<ul>
							{#each lines as line, index (index)}
								<li class={line.clash ? 'font-medium text-destructive' : 'text-muted-foreground'}>
									{formatTimeDisplay(line.start)} - {formatTimeDisplay(line.end)} : {line.label}
								</li>
							{/each}
						</ul>
					{:else if read.unavailable.length === 0}
						<p class="text-muted-foreground">Aucune heure prise.</p>
					{/if}
					{#if read.allDay > 0}
						<p class="text-muted-foreground">
							{read.allDay > 1
								? `${read.allDay} rendez-vous durent toute la journée.`
								: 'Un rendez-vous dure toute la journée.'}
						</p>
					{/if}
					{#each read.unavailable as name, index (index)}
						<p class="text-destructive">Agenda indisponible : {name}.</p>
					{/each}
					{#if lines.some((line) => line.clash)}
						<p class="font-medium text-destructive">Cette heure est déjà prise.</p>
					{/if}
				{/if}
			{/await}
			{#if firstOnly}
				<p class="text-muted-foreground">Les semaines suivantes ne sont pas vérifiées.</p>
			{/if}
		</div>
	{/if}
</div>
