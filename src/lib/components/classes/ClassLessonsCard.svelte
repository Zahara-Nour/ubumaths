<!--
  Carte « Prochains cours » d'une classe de cours particuliers
  ============================================================

  Remplace la grille d'emploi du temps : chaque cours a sa date et ses heures (heure de Paris).
  Le professeur ajoute un cours une seule fois ou chaque semaine, en déplace ou en annule un
  seul, ou celui-ci et les suivants. Un cours annulé reste dans la liste (l'élève doit le voir)
  jusqu'à ce qu'il soit rétabli ou effacé. Un cours hebdomadaire qui tombe pendant les vacances de
  la classe y figure barré, « Vacances » : le professeur peut maintenir toute la série.
-->
<script lang="ts">
	import BusyDayPanel from './BusyDayPanel.svelte';
	import * as Card from '#lib/components/ui/card/index.ts';
	import * as Dialog from '#lib/components/ui/dialog/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import MySelect from '#lib/components/MySelect.svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { submitAction, refreshPageData } from '#lib/utils/form-action.ts';
	import {
		DEFAULT_LESSON_MINUTES,
		formatLessonDay,
		formatLessonTimes,
		LESSON_DURATIONS,
		lessonMinutes,
		parisNow,
		type ClassLesson
	} from '#lib/utils/class-lessons.ts';
	import { isHolidayDate, type ClassHoliday } from '#lib/utils/class-holidays.ts';
	import { LESSON_TIME_ZONES, PARIS, timeZoneLabel } from '#lib/utils/lesson-agenda.ts';
	import { formatTimeDisplay } from '#lib/utils/schedule.ts';
	import { CalendarPlus } from '@lucide/svelte';

	// ==========================================================================
	// TYPES
	// ==========================================================================

	interface Props {
		classId: string;
		/** Fuseau de l'élève (nom IANA). */
		timeZone: string;
		/** `null` : lecture en échec. */
		lessons: ClassLesson[] | null;
		/** Vacances en cours ou à venir de la classe. */
		holidays?: ClassHoliday[];
	}

	type Mode = 'add' | 'move' | 'cancel';

	// ==========================================================================
	// CONSTANTS
	// ==========================================================================

	const SHORT_LIST = 8;

	const REPEAT_ITEMS = [
		{ value: 'once', label: 'Une seule fois' },
		{ value: 'weekly', label: 'Chaque semaine' }
	];

	const SCOPE_ITEMS = [
		{ value: 'one', label: 'Ce cours seulement' },
		{ value: 'following', label: 'Celui-ci et les suivants' }
	];

	// ==========================================================================
	// VARIABLES
	// ==========================================================================

	let { classId, timeZone, lessons, holidays = [] }: Props = $props();

	const uid = $props.id();

	let open = $state(false);
	let mode = $state<Mode>('add');
	let target = $state<ClassLesson | null>(null);
	let busy = $state(false);
	let showAll = $state(false);
	/** Choix affiché ; revient au réglage enregistré si le serveur refuse. */
	let zone = $derived(timeZone);

	let date = $state('');
	let startTime = $state('');
	let minutes = $state(String(DEFAULT_LESSON_MINUTES));
	let repeat = $state('once');
	let until = $state('');
	let duringHolidays = $state(false);
	let scope = $state('one');

	const today = $derived(open ? parisNow().date : '');
	const visible = $derived(showAll ? (lessons ?? []) : (lessons ?? []).slice(0, SHORT_LIST));

	/** Durées proposées, plus celle du cours ouvert si elle n'en est pas. */
	const durationItems = $derived(
		[...new Set([...LESSON_DURATIONS, Number(minutes)])]
			.sort((a, b) => a - b)
			.map((value) => ({ value: String(value), label: durationLabel(value) }))
	);

	const title = $derived(
		mode === 'add' ? 'Ajouter un cours' : mode === 'move' ? 'Déplacer le cours' : 'Annuler le cours'
	);

	const submitLabel = $derived(
		mode === 'add' ? 'Ajouter' : mode === 'move' ? 'Déplacer' : 'Annuler le cours'
	);

	// ==========================================================================
	// FUNCTIONS
	// ==========================================================================

	function durationLabel(value: number): string {
		if (value < 60) return `${value} min`;
		const rest = value % 60;
		return `${Math.floor(value / 60)} h${rest ? ` ${String(rest).padStart(2, '0')}` : ''}`;
	}

	function capitalize(text: string): string {
		return text.charAt(0).toUpperCase() + text.slice(1);
	}

	function openAdd() {
		mode = 'add';
		target = null;
		date = '';
		startTime = '';
		minutes = String(DEFAULT_LESSON_MINUTES);
		repeat = 'once';
		until = '';
		duringHolidays = false;
		open = true;
	}

	function openFor(next: 'move' | 'cancel', lesson: ClassLesson) {
		mode = next;
		target = lesson;
		date = lesson.lesson_date;
		startTime = lesson.start_time.slice(0, 5);
		minutes = String(lessonMinutes(lesson));
		scope = 'one';
		open = true;
	}

	/** Poste une action ; `null` : refusée, le message est déjà affiché. */
	async function run(
		action: string,
		fields: Record<string, string>
	): Promise<{ count: number; skipped: number } | null> {
		const body = new FormData();
		for (const [key, value] of Object.entries(fields)) body.append(key, value);
		busy = true;
		try {
			const outcome = await submitAction<{ count?: number; skipped?: number }>(action, body);
			if (!outcome.ok) {
				toaster.error(outcome.message);
				return null;
			}
			await refreshPageData();
			return { count: outcome.data?.count ?? 0, skipped: outcome.data?.skipped ?? 0 };
		} finally {
			busy = false;
		}
	}

	async function submit(event: SubmitEvent) {
		event.preventDefault();
		if (busy) return;
		const following = scope === 'following';
		let done: Awaited<ReturnType<typeof run>>;
		let message: (n: number, skipped: number) => string;

		if (mode === 'add') {
			const weekly = repeat === 'weekly';
			done = await run('?/addLessons', {
				classId,
				date,
				startTime,
				minutes,
				weekly: String(weekly),
				until: weekly ? until : '',
				duringHolidays: String(weekly && duringHolidays)
			});
			message = (n, skipped) =>
				(n > 1 ? `${n} cours ajoutés` : 'Cours ajouté') +
				(skipped > 0 ? `, dont ${skipped} pendant les vacances (sans cours)` : '');
		} else if (target && mode === 'move') {
			done = await run('?/moveLesson', {
				lessonId: target.id,
				date,
				startTime,
				minutes,
				following: String(following)
			});
			message = (n) => (n > 1 ? `${n} cours déplacés` : 'Cours déplacé');
		} else if (target) {
			done = await run('?/cancelLesson', {
				lessonId: target.id,
				following: String(following)
			});
			message = (n) => (following ? `${n} cours retirés` : 'Cours annulé');
		} else return;

		if (done === null) return;
		open = false;
		toaster.success(message(done.count, done.skipped));
	}

	async function settle(action: '?/restoreLesson' | '?/deleteLesson', lesson: ClassLesson) {
		if (busy) return;
		const done = await run(action, { lessonId: lesson.id });
		if (done !== null) {
			const stillSkipped =
				lesson.series_id &&
				!lesson.original_date &&
				!lesson.during_holidays &&
				isHolidayDate(lesson.lesson_date, holidays);
			toaster.success(
				action === '?/deleteLesson'
					? 'Cours effacé'
					: stillSkipped
						? 'Cours rétabli, mais il saute : ce sont les vacances'
						: 'Cours rétabli'
			);
		}
	}

	async function saveZone(next: string) {
		if (busy || next === timeZone) return;
		if ((await run('?/setTimeZone', { classId, timeZone: next })) === null) zone = timeZone;
		else toaster.success('Fuseau enregistré');
	}

	/** Maintient, ou non, toute la série pendant les vacances. */
	async function keepSeries(seriesId: string | null, keep: boolean) {
		if (busy || !seriesId) return;
		if ((await run('?/keepSeries', { seriesId, keep: String(keep) })) !== null) {
			toaster.success(
				keep
					? 'Ces cours ont lieu aussi pendant les vacances'
					: 'Ces cours n’ont pas lieu pendant les vacances'
			);
		}
	}
</script>

<Card.Root>
	<Card.Header>
		<div class="flex flex-wrap items-start justify-between gap-3">
			<div class="space-y-1.5">
				<Card.Title>Prochains cours</Card.Title>
				<Card.Description>
					À l’heure de Paris.
					{#if timeZone !== PARIS}
						L’élève et le parent lisent aussi leur heure locale : {timeZoneLabel(timeZone)}.
					{/if}
				</Card.Description>
			</div>
			<Button onclick={openAdd} disabled={lessons === null}>
				<CalendarPlus class="mr-2 h-4 w-4" />
				Ajouter un cours
			</Button>
		</div>
	</Card.Header>
	<Card.Content>
		{#if lessons === null}
			<p class="text-sm text-destructive">
				Les cours n’ont pas pu être lus. Rechargez la page pour réessayer.
			</p>
		{:else if lessons.length === 0}
			<p class="py-4 text-center text-muted-foreground">Aucun cours prévu.</p>
		{:else}
			<ul class="divide-y divide-border">
				{#each visible as lesson (lesson.id)}
					{@const cancelled = lesson.status === 'cancelled'}
					{@const skipped = lesson.status === 'skipped'}
					<li class="flex flex-wrap items-center justify-between gap-2 py-3">
						<div class="min-w-0">
							<p class="font-medium text-foreground">
								<span class={cancelled || skipped ? 'text-muted-foreground line-through' : ''}>
									{capitalize(formatLessonDay(lesson.lesson_date))}, {formatLessonTimes(lesson)}
								</span>
								{#if cancelled}
									<Badge variant="destructive" class="ml-1">Annulé</Badge>
								{:else if skipped}
									<Badge variant="secondary" class="ml-1">Vacances</Badge>
								{:else if lesson.original_date}
									<Badge variant="secondary" class="ml-1">Déplacé</Badge>
								{/if}
							</p>
							{#if lesson.original_date && lesson.original_start_time}
								<p class="text-sm text-muted-foreground">
									Prévu d’abord {formatLessonDay(lesson.original_date)} à {formatTimeDisplay(
										lesson.original_start_time
									)}
								</p>
							{:else if lesson.series_id}
								<p class="text-sm text-muted-foreground">
									Chaque semaine{lesson.during_holidays ? ', vacances comprises' : ''}
								</p>
							{/if}
						</div>
						<div class="flex flex-wrap gap-1">
							{#if cancelled}
								<Button
									size="sm"
									variant="outline"
									disabled={busy}
									onclick={() => settle('?/restoreLesson', lesson)}>Rétablir</Button
								>
								<Button
									size="sm"
									variant="ghost"
									disabled={busy}
									onclick={() => settle('?/deleteLesson', lesson)}>Effacer</Button
								>
							{:else}
								{#if skipped}
									<Button
										size="sm"
										variant="outline"
										disabled={busy}
										onclick={() => keepSeries(lesson.series_id, true)}>Maintenir la série</Button
									>
								{:else if lesson.during_holidays && !lesson.original_date && isHolidayDate(lesson.lesson_date, holidays)}
									<Button
										size="sm"
										variant="ghost"
										disabled={busy}
										onclick={() => keepSeries(lesson.series_id, false)}>Sauter les vacances</Button
									>
								{/if}
								<Button
									size="sm"
									variant="outline"
									disabled={busy}
									onclick={() => openFor('move', lesson)}>Déplacer</Button
								>
								<!-- Déjà sans cours : l'annuler le montrerait « annulé » à l'élève -->
								{#if !skipped}
									<Button
										size="sm"
										variant="ghost"
										disabled={busy}
										onclick={() => openFor('cancel', lesson)}>Annuler</Button
									>
								{/if}
							{/if}
						</div>
					</li>
				{/each}
			</ul>
			{#if lessons.length > SHORT_LIST}
				<Button variant="ghost" size="sm" class="mt-2" onclick={() => (showAll = !showAll)}>
					{showAll ? 'Montrer moins' : `Voir les ${lessons.length} cours`}
				</Button>
			{/if}
		{/if}
		<div class="mt-4 space-y-2 border-t border-border pt-4 sm:max-w-xs">
			<Label>Fuseau de l’élève</Label>
			<MySelect
				type="single"
				bind:value={zone}
				items={LESSON_TIME_ZONES}
				disabled={busy}
				onValueChange={saveZone}
				triggerAriaLabel={`Fuseau de l’élève : ${timeZoneLabel(zone)}`}
				class="w-full"
			/>
		</div>
	</Card.Content>
</Card.Root>

<Dialog.Root bind:open>
	<Dialog.Content class="max-w-lg">
		<Dialog.Header>
			<Dialog.Title>{title}</Dialog.Title>
			<Dialog.Description>
				{#if target}
					{capitalize(formatLessonDay(target.lesson_date))}, {formatLessonTimes(target)}
				{:else}
					Tous les jours sont possibles, à l’heure que vous voulez (heure de Paris).
				{/if}
			</Dialog.Description>
		</Dialog.Header>

		<form class="space-y-4" onsubmit={submit}>
			{#if mode !== 'cancel'}
				<div class="grid gap-4 sm:grid-cols-3">
					<div class="space-y-2">
						<Label for="{uid}-date">Jour</Label>
						<Input id="{uid}-date" type="date" min={today} required bind:value={date} />
					</div>
					<div class="space-y-2">
						<Label for="{uid}-time">Début</Label>
						<Input id="{uid}-time" type="time" required bind:value={startTime} />
					</div>
					<div class="space-y-2">
						<Label>Durée</Label>
						<MySelect
							type="single"
							bind:value={minutes}
							items={durationItems}
							triggerAriaLabel="Durée"
							class="w-full"
						/>
					</div>
				</div>
				{#if open}
					<BusyDayPanel
						{date}
						{startTime}
						minutes={Number(minutes)}
						ignoredLessonId={target?.id ?? null}
						firstOnly={mode === 'add' ? repeat === 'weekly' : scope === 'following'}
					/>
				{/if}
			{/if}

			{#if mode === 'add'}
				<div class="grid gap-4 sm:grid-cols-2">
					<div class="space-y-2">
						<Label>Répétition</Label>
						<MySelect
							type="single"
							bind:value={repeat}
							items={REPEAT_ITEMS}
							triggerAriaLabel="Répétition"
							class="w-full"
						/>
					</div>
					{#if repeat === 'weekly'}
						<div class="space-y-2">
							<Label for="{uid}-until">Jusqu’au (facultatif)</Label>
							<Input id="{uid}-until" type="date" min={date || today} bind:value={until} />
							<p class="text-xs text-muted-foreground">
								Sans date : jusqu’à la fin de l’année scolaire.
							</p>
						</div>
					{/if}
				</div>
				{#if repeat === 'weekly'}
					<MyCheckbox bind:checked={duringHolidays} label="Cours aussi pendant les vacances" />
				{/if}
			{:else if target?.series_id}
				<div class="space-y-2">
					<Label>Quels cours ?</Label>
					<MySelect
						type="single"
						bind:value={scope}
						items={SCOPE_ITEMS}
						triggerAriaLabel="Quels cours"
						class="w-full"
					/>
					{#if scope === 'following'}
						<p class="text-xs text-muted-foreground">
							{mode === 'move'
								? 'Les cours déjà déplacés ou annulés un par un ne bougent pas.'
								: 'Ces cours disparaissent de la liste.'}
						</p>
					{/if}
				</div>
			{/if}

			<Dialog.Footer>
				<Button variant="outline" onclick={() => (open = false)}>Fermer</Button>
				<Button
					type="submit"
					variant={mode === 'cancel' ? 'destructive' : 'default'}
					disabled={busy}>{submitLabel}</Button
				>
			</Dialog.Footer>
		</form>
	</Dialog.Content>
</Dialog.Root>
