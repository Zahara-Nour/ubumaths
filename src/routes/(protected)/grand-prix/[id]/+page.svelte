<!--
	Page du cavalier — Grand Prix de Phynances (élève)
	==================================================
	Ni piste ni rang (la course se suit au tableau, David 2026-12-10) : son écurie
	et son nom de course, la question, juste ou faux tout de suite ; une erreur
	fait trébucher le cavalier (bonne réponse montrée, compte à rebours) ; à la
	fin, son bilan, visible de lui seul. Réponses corrigées par le serveur.
	« Signaler cette question » (chantier grand-prix, PR B) : sous la question en
	cours, elle est signalée et sautée ; sous la correction d'un trébuchement,
	elle est signalée seulement. Le serveur compose le rapport.
-->
<script lang="ts">
	import { onMount, untrack } from 'svelte';
	import { Flag } from '@lucide/svelte';
	import { page } from '$app/state';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import QuestionCard from '#lib/components/questions/QuestionCard.svelte';
	import FlashCard from '#lib/components/questions/FlashCard.svelte';
	import Horse from '#lib/components/grand-prix/Horse.svelte';
	import SilkBadge from '#lib/components/grand-prix/SilkBadge.svelte';
	import '#lib/components/grand-prix/grand-prix.css';
	import {
		laneLetter,
		placeLabel,
		raceFailureMessage,
		refreshedRider
	} from '#lib/grand-prix/display.ts';
	import { openRaceChannel } from '#lib/grand-prix/race-channel.ts';
	import { STUMBLE_SECONDS, TEAMS } from '#lib/grand-prix/rules.ts';
	import { toDisplayInstance } from '#lib/questions/public-question.ts';
	import { MAX_ANSWER_LENGTH, MAX_ANSWER_PARTS } from '#lib/questions/submission.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import type { AnswerData } from '#lib/types/question-display.ts';
	import type {
		AnswerResult,
		FlagResult,
		MissedQuestion,
		RiderState
	} from '#lib/server/grand-prix/race.ts';
	import type { PageData } from './$types';

	// Constantes
	const QUIT_HREF = '/dashboard';
	const UNAVAILABLE = 'Le Grand Prix est indisponible, réessaie dans un instant.';
	/** Relecture de l'état pendant l'attente et la course : une annonce perdue se rattrape */
	const REFRESH_MS = 12_000;
	const FLAGGED = 'Question signalée, merci';

	let { data }: { data: PageData } = $props();

	// Variables
	let rider = $state<RiderState>(untrack(() => structuredClone(data.state)));
	let missed = $state<MissedQuestion | null>(null);
	/** Secondes avant de pouvoir repartir (trébuchement) */
	let stumbleLeft = $state(0);
	/** La dernière réponse était juste : « +1 foulée » sur la question suivante */
	let lastCorrect = $state(false);
	let sending = $state(false);
	let flagging = $state(false);
	/** La correction montrée a déjà été signalée : le bouton disparaît */
	let missedFlagged = $state(false);
	/** Rang dont le signalement a été refusé (déjà signalée à un tour précédent) : plus de bouton */
	let unflaggable = $state<number | null>(null);
	let abandoned = $state(false);
	/** Session perdue déjà signalée : un seul toast, pas un par relecture */
	let signedOutWarned = false;
	let stumbleTimer: ReturnType<typeof setInterval> | null = null;
	/** Change à chaque envoi refusé : la carte de question est remontée, de nouveau répondable */
	let attempt = $state(0);
	/** Annonce aux lecteurs d'écran (zone permanente) */
	let announcement = $state('');

	/** Couloir de l'élève, sans majuscule au premier mot : « écurie A · Sandomir », « couloir A » */
	const laneInSentence = $derived(
		rider.format === 'teams'
			? `écurie ${laneLetter(rider.teamIndex)} · ${TEAMS[rider.teamIndex]?.name ?? ''}`
			: `couloir ${laneLetter(rider.teamIndex)}`
	);
	const teamLabel = $derived(laneInSentence.charAt(0).toUpperCase() + laneInSentence.slice(1));
	const displayed = $derived(rider.question ? toDisplayInstance(rider.question) : null);
	const summary = $derived(rider.summary);

	// Functions
	function startStumble(until: string | null) {
		if (stumbleTimer) clearInterval(stumbleTimer);
		// Horloge de l'appareil ≠ horloge du serveur : jamais plus que la règle, au moins 1 s
		// (`until` absent = trébuchement qui vient d'arriver : la durée de la règle)
		const remaining = until ? Math.ceil((Date.parse(until) - Date.now()) / 1000) : STUMBLE_SECONDS;
		stumbleLeft = Math.max(1, Math.min(STUMBLE_SECONDS, remaining));
		stumbleTimer = setInterval(() => {
			stumbleLeft = Math.max(0, stumbleLeft - 1);
			if (stumbleLeft === 0 && stumbleTimer) {
				clearInterval(stumbleTimer);
				stumbleTimer = null;
			}
		}, 1000);
	}

	async function refresh() {
		const response = await fetch(`/api/grand-prix/${rider.raceId}/me`);
		if (response.status === 404) {
			abandoned = true;
			return;
		}
		if (response.status === 401) {
			// Session perdue : la relecture silencieuse laisserait l'écran figé sans rien dire
			if (!signedOutWarned) toaster.error(raceFailureMessage(401, null, 'eleve'));
			signedOutWarned = true;
			return;
		}
		if (!response.ok) return;
		// Réponse en retard : ne jamais reculer ; même question : l'objet affiché reste,
		// sinon la carte viderait la réponse en cours de saisie (B3)
		const next = refreshedRider(rider, (await response.json()) as RiderState);
		if (!next) return;
		if (next.question === rider.question) {
			// Champ par champ : réaffecter `rider` recalculerait `displayed` (objet neuf)
			const { question: _same, ...rest } = next;
			Object.assign(rider, rest);
		} else {
			rider = next;
		}
		if (next.status !== 'running') missed = null;
	}

	/** Mêmes bornes que les autres formes (`submission.ts`) : le serveur refuserait au-delà */
	function valuesOf(answer: AnswerData): string[] | undefined {
		if (answer.value === '') return undefined;
		const list = Array.isArray(answer.value) ? answer.value : [answer.value];
		return list.slice(0, MAX_ANSWER_PARTS).map((v) => String(v).slice(0, MAX_ANSWER_LENGTH));
	}

	function bodyField(body: unknown, key: string): string | null {
		if (!body || typeof body !== 'object' || !(key in body)) return null;
		const value: unknown = (body as Record<string, unknown>)[key];
		return typeof value === 'string' ? value : null;
	}

	async function submit(answer: AnswerData) {
		const question = rider.question;
		if (!question || sending) return;
		sending = true;
		try {
			const response = await fetch(`/api/grand-prix/${rider.raceId}/answer`, {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({ position: question.position, values: valuesOf(answer) })
			});
			const body: unknown = await response.json().catch(() => null);
			if (!response.ok) {
				// Course finie, pas la bonne question, trébuchement : l'état du serveur fait foi
				if (response.status !== 409)
					toaster.error(raceFailureMessage(response.status, body, 'eleve'));
				const stumbledUntil = bodyField(body, 'stumbledUntil');
				if (response.status === 409 && stumbledUntil) startStumble(stumbledUntil);
				attempt += 1;
				await refresh();
				return;
			}
			const result = body as AnswerResult;
			if (result.outcome === 'duplicate') {
				rider = result.state;
				return;
			}
			lastCorrect = result.isCorrect;
			announcement = result.isCorrect ? '+1 foulée' : 'Ton cheval a trébuché !';
			if (!result.isCorrect) {
				missed = result.missed;
				missedFlagged = false;
				startStumble(null);
			}
			if (result.finished) {
				// Le bilan est dans la réponse : pas de seconde requête
				missed = null;
				rider = { ...rider, status: 'finished', question: null, summary: result.summary };
				return;
			}
			rider = { ...rider, question: result.next, stumbledUntil: result.stumbledUntil };
		} catch {
			toaster.error(UNAVAILABLE);
			attempt += 1;
		} finally {
			sending = false;
		}
	}

	/**
	 * Signaler la question de rang `position` : la question en cours est sautée
	 * (ni juste ni fausse), une question passée est seulement signalée.
	 */
	async function flag(position: number) {
		if (flagging || sending) return;
		flagging = true;
		try {
			const response = await fetch(`/api/grand-prix/${rider.raceId}/flag`, {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({ position })
			});
			const body: unknown = await response.json().catch(() => null);
			if (!response.ok) {
				const stumbledUntil = bodyField(body, 'stumbledUntil');
				if (response.status === 409 && stumbledUntil) {
					startStumble(stumbledUntil);
				} else {
					// Dont « déjà signalée » : une question ne se saute qu'une fois par élève
					toaster.error(raceFailureMessage(response.status, body, 'eleve'));
					if (response.status === 409) unflaggable = position;
				}
				await refresh();
				return;
			}
			const result = body as FlagResult;
			toaster.success(FLAGGED);
			announcement = FLAGGED;
			if (result.skipped) {
				lastCorrect = false;
				// Question neuve : la carte est remontée (clé de rang)
				rider.question = result.next;
			} else if (position === rider.question?.position) {
				// Question déjà répondue ou sautée ailleurs (autre onglet) : l'état du serveur fait foi
				await refresh();
			} else {
				missedFlagged = true;
			}
		} catch {
			toaster.error(UNAVAILABLE);
		} finally {
			flagging = false;
		}
	}

	onMount(() => {
		// Page rechargée pendant un trébuchement : le compte à rebours reprend
		if (rider.stumbledUntil && Date.parse(rider.stumbledUntil) > Date.now()) {
			startStumble(rider.stumbledUntil);
		}
		let leave: (() => void) | null = null;
		let closed = false;
		openRaceChannel(page.data.supabase, data.userId, rider.raceId, {
			started: () => {
				refresh().catch(() => {});
			},
			finished: () => {
				refresh().catch(() => {});
			},
			abandoned: () => (abandoned = true)
		})
			.then((close) => {
				if (closed) close();
				else leave = close;
				return refresh();
			})
			.catch(() => toaster.error('Connexion à la course perdue : recharge la page.'));

		const onVisible = () => {
			if (document.visibilityState === 'visible') refresh().catch(() => {});
		};
		const onOnline = () => refresh().catch(() => {});
		document.addEventListener('visibilitychange', onVisible);
		window.addEventListener('online', onOnline);
		const poll = setInterval(() => {
			if (!abandoned && rider.status !== 'finished' && document.visibilityState === 'visible') {
				refresh().catch(() => {});
			}
		}, REFRESH_MS);
		return () => {
			closed = true;
			leave?.();
			if (stumbleTimer) clearInterval(stumbleTimer);
			clearInterval(poll);
			document.removeEventListener('visibilitychange', onVisible);
			window.removeEventListener('online', onOnline);
		};
	});
</script>

<svelte:head>
	<title>Grand Prix — Chiphre</title>
</svelte:head>

<div class="mx-auto max-w-xl space-y-3 p-3">
	<div class="sr-only" aria-live="polite">{announcement}</div>
	<BackLink href={QUIT_HREF} label="Quitter la course" kind="quit" />

	<header class="gp-scene flex items-center gap-3 rounded-xl px-4 py-3">
		<SilkBadge index={rider.teamIndex} class="size-9" />
		<div class="leading-tight">
			<div class="gp-display text-lg">{rider.raceName}</div>
			<div class="text-sm opacity-80">{teamLabel}</div>
		</div>
	</header>

	{#if abandoned}
		<section class="space-y-4 rounded-xl border p-6 text-center">
			<div class="gp-display text-2xl">Course annulée par ton prof</div>
			<Button href={QUIT_HREF}>Retour au tableau de bord</Button>
		</section>
	{:else if rider.status === 'lobby'}
		<section class="space-y-3 rounded-xl border p-6 text-center">
			<div class="mx-auto w-48"><Horse index={rider.teamIndex} /></div>
			<p class="text-muted-foreground">Ton nom de course</p>
			<h1 class="gp-display text-3xl">{rider.raceName}</h1>
			<p>
				{#if rider.format === 'teams'}
					Tu cours pour l'<b>{laneInSentence}</b>. Chaque bonne réponse la fait avancer d'une
					foulée.
				{:else}
					Ton cheval court dans le <b>{laneInSentence}</b>. Chaque bonne réponse le fait avancer
					d'une foulée.
				{/if}
			</p>
			<p class="font-bold" aria-live="polite">Attends le départ…</p>
		</section>
	{:else if rider.status === 'finished' && summary}
		<section class="space-y-4 rounded-xl border p-6 text-center">
			<div class="mx-auto w-44"><Horse index={rider.teamIndex} /></div>
			<p class="text-muted-foreground">
				{rider.format === 'teams' ? 'Ton écurie finit' : 'Tu finis'}
			</p>
			<div class="gp-display text-6xl">{placeLabel(summary.place)}</div>
			<dl class="grid grid-cols-2 gap-3">
				<div class="rounded-lg border p-3">
					<dt class="text-sm text-muted-foreground">foulées apportées</dt>
					<dd class="text-2xl font-black">{summary.correctCount}</dd>
				</div>
				<div class="rounded-lg border p-3">
					<dt class="text-sm text-muted-foreground">bonnes réponses</dt>
					<dd class="text-2xl font-black">
						{summary.correctCount}/{summary.correctCount + summary.wrongCount}
					</dd>
				</div>
			</dl>
			<div class="text-sm text-muted-foreground">Ce bilan n'est visible que sur ton appareil.</div>
		</section>
	{:else if missed}
		<section class="space-y-3 rounded-xl border-2 border-red-300 p-4 text-center">
			<div class="mx-auto w-36"><Horse index={rider.teamIndex} gait="trip" /></div>
			<h2 class="text-xl font-black text-red-700 dark:text-red-400">Ton cheval a trébuché !</h2>
			<FlashCard
				instance={missed.instance}
				reportSource={{ kind: 'grand-prix', id: rider.raceId, position: missed.position }}
				ownAnswer={{ values: missed.answer?.values, detail: missed.detail }}
				interactive={false}
				flippable={false}
				startFlipped
				size="sm"
			/>
			{#if !missedFlagged}
				<Button
					variant="ghost"
					size="sm"
					class="text-muted-foreground"
					disabled={flagging}
					onclick={() => missed && flag(missed.position)}
				>
					<Flag class="size-4" aria-hidden="true" />
					Signaler cette question
				</Button>
			{/if}
			{#if stumbleLeft > 0}
				<div
					class="gp-display text-5xl text-red-700 dark:text-red-400"
					role="timer"
					aria-label="{stumbleLeft} secondes"
				>
					{stumbleLeft}
				</div>
			{:else}
				<Button size="lg" class="w-full" onclick={() => (missed = null)}>Repartir</Button>
			{/if}
		</section>
	{:else if rider.status === 'running' && stumbleLeft > 0}
		<!-- Page rechargée ou envoi refusé pendant un trébuchement : on attend que le cheval se relève -->
		<section class="space-y-3 rounded-xl border-2 border-red-300 p-6 text-center">
			<div class="mx-auto w-36"><Horse index={rider.teamIndex} gait="trip" /></div>
			<div class="text-xl font-black text-red-700 dark:text-red-400">Ton cheval se relève…</div>
			<div class="gp-display text-5xl" role="timer" aria-label="{stumbleLeft} secondes">
				{stumbleLeft}
			</div>
		</section>
	{:else if rider.status === 'running' && displayed && rider.question}
		<section class="space-y-2">
			<div class="text-center text-sm text-muted-foreground">
				Suis ton cheval {laneLetter(rider.teamIndex)} au tableau
			</div>
			{#key `${rider.question.position}-${attempt}`}
				<div class="relative">
					{#if lastCorrect}
						<span class="gp-stride" aria-hidden="true">+1 foulée</span>
					{/if}
					<QuestionCard
						instance={displayed}
						reportSource={{
							kind: 'grand-prix',
							id: rider.raceId,
							position: rider.question.position
						}}
						interactive
						collectOnly
						centerBlanks
						onAnswerSubmit={submit}
					/>
				</div>
			{/key}
			{#if rider.question.position !== unflaggable}
				<div class="text-center">
					<Button
						variant="ghost"
						size="sm"
						class="text-muted-foreground"
						disabled={flagging || sending}
						onclick={() => rider.question && flag(rider.question.position)}
					>
						<Flag class="size-4" aria-hidden="true" />
						Signaler cette question
					</Button>
				</div>
			{/if}
		</section>
	{:else}
		<p class="text-center text-muted-foreground" aria-busy="true">Chargement de la course…</p>
	{/if}
</div>

<style>
	.gp-stride {
		position: absolute;
		top: 30%;
		left: 50%;
		z-index: 10;
		transform: translateX(-50%);
		border-radius: 999px;
		background: #1e9e57;
		padding: 0.375rem 0.875rem;
		font-weight: 900;
		color: #fff;
		white-space: nowrap;
		pointer-events: none;
		animation: gp-up 1s ease-out forwards;
	}
	@keyframes gp-up {
		to {
			transform: translate(-50%, -50px);
			opacity: 0;
		}
	}
	@media (prefers-reduced-motion: reduce) {
		.gp-stride {
			animation: none;
			opacity: 0;
		}
	}
</style>
