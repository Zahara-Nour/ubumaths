<!--
	Page de l'élève — Bataille contre le Czar
	=========================================
	Ni barre de vie ni rang (la bataille se suit au tableau, ADR 0056, point 8) :
	la question, « Juste, −1 PV au Czar ! » ; une erreur montre la correction et
	fait attendre 3 s, sans rien rendre au Czar ; à la fin, l'issue de la classe et
	son bilan (coups, erreurs), visible de lui seul. Réponses corrigées par le
	serveur. « Signaler cette question » comme au Grand Prix : sous la question en
	cours, elle est signalée et sautée ; sous une correction, signalée seulement.
	Phase 0 de la PR 4 validée par David le 2026-12-13.
-->
<script lang="ts">
	import { onMount, untrack } from 'svelte';
	import { Flag } from '@lucide/svelte';
	import { page } from '$app/state';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import QuestionCard from '#lib/components/questions/QuestionCard.svelte';
	import FlashCard from '#lib/components/questions/FlashCard.svelte';
	import CzarShield from '#lib/components/czar/CzarShield.svelte';
	import CzarFigure from '#lib/components/czar/CzarFigure.svelte';
	import '#lib/components/czar/czar.css';
	import { czarFailureMessage } from '#lib/czar/display.ts';
	import { refreshedRider } from '#lib/grand-prix/display.ts';
	import { openCzarChannel } from '#lib/czar/czar-channel.ts';
	import { CZAR_GRACE_SECONDS, CZAR_WAIT_SECONDS } from '#lib/czar/rules.ts';
	import { toDisplayInstance } from '#lib/questions/public-question.ts';
	import { MAX_ANSWER_LENGTH, MAX_ANSWER_PARTS } from '#lib/questions/submission.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import type { AnswerData } from '#lib/types/question-display.ts';
	import type {
		AnswerBattleResult,
		FighterState,
		FlagBattleResult,
		MissedBattleQuestion
	} from '#lib/server/czar/battle.ts';
	import type { PageData } from './$types';

	// Constantes
	const QUIT_HREF = '/dashboard';
	const UNAVAILABLE = czarFailureMessage(0, null, 'eleve');
	/** Relecture de l'état pendant l'attente et la bataille : une annonce perdue se rattrape */
	const REFRESH_MS = 12_000;
	const FLAGGED = 'Question signalée, merci';
	const HIT = 'Juste, −1 PV au Czar !';

	let { data }: { data: PageData } = $props();

	// Variables
	let fighter = $state<FighterState>(untrack(() => structuredClone(data.state)));
	let missed = $state<MissedBattleQuestion | null>(null);
	/** Secondes avant de pouvoir répondre de nouveau (après une erreur) */
	let waitLeft = $state(0);
	/** La dernière réponse était juste : « −1 PV » sur la question suivante */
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
	let waitTimer: ReturnType<typeof setInterval> | null = null;
	/** Fin du sablier déjà relue (toutes les 3 s au plus) */
	let lastEndRefresh = 0;
	/** Change à chaque envoi refusé : la carte de question est remontée, de nouveau répondable */
	let attempt = $state(0);
	/** Annonce aux lecteurs d'écran (zone permanente) */
	let announcement = $state('');
	/** Réponses envoyées : rend chaque annonce différente de la précédente */
	let answered = 0;

	const displayed = $derived(fighter.question ? toDisplayInstance(fighter.question) : null);
	const summary = $derived(fighter.summary);

	// Functions
	function startWait(until: string | null) {
		if (waitTimer) clearInterval(waitTimer);
		// Horloge de l'appareil ≠ horloge du serveur : jamais plus que la règle, au moins 1 s
		const remaining = until
			? Math.ceil((Date.parse(until) - Date.now()) / 1000)
			: CZAR_WAIT_SECONDS;
		waitLeft = Math.max(1, Math.min(CZAR_WAIT_SECONDS, remaining));
		waitTimer = setInterval(() => {
			waitLeft = Math.max(0, waitLeft - 1);
			if (waitLeft === 0 && waitTimer) {
				clearInterval(waitTimer);
				waitTimer = null;
			}
		}, 1000);
	}

	async function refresh() {
		const response = await fetch(`/api/czar/${fighter.battleId}/me`);
		if (response.status === 404) {
			abandoned = true;
			return;
		}
		if (response.status === 401) {
			// Session perdue : la relecture silencieuse laisserait l'écran figé sans rien dire
			if (!signedOutWarned) toaster.error(czarFailureMessage(401, null, 'eleve'));
			signedOutWarned = true;
			return;
		}
		if (!response.ok) return;
		// Réponse en retard : ne jamais reculer ; même question : l'objet affiché reste,
		// sinon la carte viderait la réponse en cours de saisie (B3 du Grand Prix)
		const next = refreshedRider(fighter, (await response.json()) as FighterState);
		if (!next) return;
		if (next.question === fighter.question) {
			// Champ par champ : réaffecter `fighter` recalculerait `displayed` (objet neuf)
			const { question: _same, ...rest } = next;
			Object.assign(fighter, rest);
		} else {
			fighter = next;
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
		const question = fighter.question;
		if (!question || sending) return;
		sending = true;
		try {
			const response = await fetch(`/api/czar/${fighter.battleId}/answer`, {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({ position: question.position, values: valuesOf(answer) })
			});
			const body: unknown = await response.json().catch(() => null);
			if (!response.ok) {
				// Bataille finie, pas la bonne question, attente : l'état du serveur fait foi
				if (response.status !== 409)
					toaster.error(czarFailureMessage(response.status, body, 'eleve'));
				const waitingUntil = bodyField(body, 'waitingUntil');
				if (response.status === 409 && waitingUntil) startWait(waitingUntil);
				attempt += 1;
				await refresh();
				return;
			}
			const result = body as AnswerBattleResult;
			if (result.outcome === 'duplicate') {
				fighter = result.state;
				lastCorrect = false;
				// Réponse déjà comptée fausse : l'attente continue
				if (result.state.waitingUntil && Date.parse(result.state.waitingUntil) > Date.now()) {
					startWait(result.state.waitingUntil);
				}
				return;
			}
			lastCorrect = result.isCorrect;
			// Compteur : deux bonnes réponses de suite sont relues par le lecteur d'écran
			answered += 1;
			announcement = `${result.isCorrect ? HIT : 'Pas tout à fait… Le Czar n’a rien regagné.'} (${answered})`;
			if (!result.isCorrect) {
				missed = result.missed;
				missedFlagged = false;
				startWait(null);
			}
			if (result.finished) {
				// Le bilan est dans la réponse : pas de seconde requête
				missed = null;
				fighter = { ...fighter, status: 'finished', question: null, summary: result.summary };
				return;
			}
			fighter = { ...fighter, question: result.next, waitingUntil: result.waitingUntil };
		} catch {
			toaster.error(UNAVAILABLE);
			attempt += 1;
		} finally {
			sending = false;
		}
	}

	/**
	 * Signaler la question de rang `position` : la question en cours est sautée
	 * (ni coup ni erreur), une question passée est seulement signalée.
	 */
	async function flag(position: number) {
		if (flagging || sending) return;
		flagging = true;
		try {
			const response = await fetch(`/api/czar/${fighter.battleId}/flag`, {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({ position })
			});
			const body: unknown = await response.json().catch(() => null);
			if (!response.ok) {
				const waitingUntil = bodyField(body, 'waitingUntil');
				if (response.status === 409 && waitingUntil) {
					startWait(waitingUntil);
				} else {
					// Dont « déjà signalée » : une question ne se saute qu'une fois par élève
					toaster.error(czarFailureMessage(response.status, body, 'eleve'));
					if (response.status === 409) {
						unflaggable = position;
						// Sous la correction : le bouton disparaît aussi
						if (position === missed?.position) missedFlagged = true;
					}
				}
				await refresh();
				return;
			}
			const result = body as FlagBattleResult;
			toaster.success(FLAGGED);
			announcement = FLAGGED;
			if (result.skipped) {
				lastCorrect = false;
				// Question neuve : la carte est remontée (clé de rang)
				fighter.question = result.next;
			} else if (position === fighter.question?.position) {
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
		// Page rechargée pendant une attente : le compte à rebours reprend
		if (fighter.waitingUntil && Date.parse(fighter.waitingUntil) > Date.now()) {
			startWait(fighter.waitingUntil);
		}
		let leave: (() => void) | null = null;
		let closed = false;
		openCzarChannel(page.data.supabase, data.userId, fighter.battleId, {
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
			.catch(() => toaster.error('Connexion à la bataille perdue : recharge la page.'));

		const onVisible = () => {
			if (document.visibilityState === 'visible') refresh().catch(() => {});
		};
		const onOnline = () => refresh().catch(() => {});
		document.addEventListener('visibilitychange', onVisible);
		window.addEventListener('online', onOnline);
		const poll = setInterval(() => {
			if (!abandoned && fighter.status !== 'finished' && document.visibilityState === 'visible') {
				refresh().catch(() => {});
			}
		}, REFRESH_MS);
		// Sablier vide : l'annonce de fin n'arrive que si quelqu'un relit (+ 2 s de tolérance)
		const clock = setInterval(() => {
			const now = Date.now();
			if (
				fighter.status === 'running' &&
				fighter.endsAt &&
				now > Date.parse(fighter.endsAt) + CZAR_GRACE_SECONDS * 1000 &&
				now - lastEndRefresh > 3000
			) {
				lastEndRefresh = now;
				refresh().catch(() => {});
			}
		}, 1000);
		return () => {
			closed = true;
			leave?.();
			if (waitTimer) clearInterval(waitTimer);
			clearInterval(poll);
			clearInterval(clock);
			document.removeEventListener('visibilitychange', onVisible);
			window.removeEventListener('online', onOnline);
		};
	});
</script>

<svelte:head>
	<title>Bataille contre le Czar — Chiphre</title>
</svelte:head>

<div class="mx-auto max-w-xl space-y-3 p-3">
	<div class="sr-only" aria-live="polite">{announcement}</div>
	<BackLink href={QUIT_HREF} label="Quitter la bataille" kind="quit" />

	<header class="cz-scene flex items-center gap-3 rounded-xl px-4 py-3">
		<CzarShield class="cz-ice w-8 shrink-0" />
		<div class="leading-tight">
			<div class="cz-display text-lg">Bataille contre le Czar</div>
			<div class="text-sm opacity-80">{fighter.title} · toute la classe ensemble</div>
		</div>
	</header>

	{#if abandoned}
		<section class="space-y-4 rounded-xl border p-6 text-center">
			<div class="cz-display text-2xl">Bataille annulée par ton prof</div>
			<Button href={QUIT_HREF}>Retour au tableau de bord</Button>
		</section>
	{:else if fighter.status === 'lobby'}
		<section class="space-y-3 rounded-xl border p-6 text-center">
			<div class="cz-ice mx-auto w-28"><CzarShield class="w-full" /></div>
			<h1 class="cz-display text-3xl">Tu es dans la bataille !</h1>
			<p>
				Toute la classe affronte le Czar Alexis ensemble. Chaque bonne réponse lui retire un point
				de vie.
			</p>
			<p class="font-bold" aria-live="polite">Attends le signal de ton prof…</p>
		</section>
	{:else if fighter.status === 'finished' && summary}
		<section class="space-y-4 rounded-xl border p-6 text-center">
			<div class="flex h-40 justify-center">
				<CzarFigure mood={summary.result === 'victory' ? 'beaten' : 'proud'} />
			</div>
			<h1 class="cz-display text-3xl">
				{summary.result === 'victory' ? 'Victoire de la classe !' : 'Le Czar a tenu bon'}
			</h1>
			<p class="text-muted-foreground">
				{summary.result === 'victory'
					? 'Le Czar Alexis est vaincu.'
					: 'Il lui restait quelques points de vie. Ta classe reviendra !'}
			</p>
			<div class="cz-display cz-red text-6xl">{summary.hitCount}</div>
			<p class="-mt-2 font-black">
				coup{summary.hitCount > 1 ? 's' : ''} porté{summary.hitCount > 1 ? 's' : ''} par toi
			</p>
			<dl class="grid grid-cols-2 gap-3">
				<div class="rounded-lg border p-3">
					<dt class="text-sm text-muted-foreground">bonnes réponses</dt>
					<dd class="text-2xl font-black">{summary.hitCount}</dd>
				</div>
				<div class="rounded-lg border p-3">
					<dt class="text-sm text-muted-foreground">erreurs</dt>
					<dd class="text-2xl font-black">{summary.wrongCount}</dd>
				</div>
			</dl>
			<div class="text-sm text-muted-foreground">Ce bilan n'est visible que sur ton appareil.</div>
		</section>
	{:else if missed}
		<section class="space-y-3 rounded-xl border-2 border-red-300 p-4 text-center">
			<h2 class="text-xl font-black text-red-700 dark:text-red-400">Pas tout à fait…</h2>
			<FlashCard
				instance={missed.instance}
				reportSource={{ kind: 'czar', id: fighter.battleId, position: missed.position }}
				ownAnswer={{ values: missed.answer?.values, detail: missed.detail }}
				interactive={false}
				flippable={false}
				startFlipped
				size="sm"
			/>
			<p class="text-sm text-muted-foreground">Le Czar n'a rien regagné.</p>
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
			{#if waitLeft > 0}
				<div
					class="cz-display text-5xl text-muted-foreground"
					role="timer"
					aria-label="{waitLeft} secondes"
				>
					{waitLeft}
				</div>
			{:else}
				<Button size="lg" class="w-full" onclick={() => (missed = null)}>Reprendre</Button>
			{/if}
		</section>
	{:else if fighter.status === 'running' && waitLeft > 0}
		<!-- Page rechargée ou envoi refusé pendant une attente -->
		<section class="space-y-3 rounded-xl border-2 border-red-300 p-6 text-center">
			<div class="text-xl font-black">Reprends ton souffle…</div>
			<div class="cz-display text-5xl" role="timer" aria-label="{waitLeft} secondes">
				{waitLeft}
			</div>
		</section>
	{:else if fighter.status === 'running' && displayed && fighter.question}
		<section class="space-y-2">
			<div class="text-center text-sm text-muted-foreground">Suis la bataille au tableau</div>
			{#key `${fighter.question.position}-${attempt}`}
				<div class="relative">
					{#if lastCorrect}
						<span class="cz-hit" aria-hidden="true">{HIT}</span>
					{/if}
					<QuestionCard
						instance={displayed}
						reportSource={{
							kind: 'czar',
							id: fighter.battleId,
							position: fighter.question.position
						}}
						interactive
						collectOnly
						centerBlanks
						onAnswerSubmit={submit}
					/>
				</div>
			{/key}
			{#if fighter.question.position !== unflaggable}
				<div class="text-center">
					<Button
						variant="ghost"
						size="sm"
						class="text-muted-foreground"
						disabled={flagging || sending}
						onclick={() => fighter.question && flag(fighter.question.position)}
					>
						<Flag class="size-4" aria-hidden="true" />
						Signaler cette question
					</Button>
				</div>
			{/if}
		</section>
	{:else}
		<p class="text-center text-muted-foreground" aria-busy="true">Chargement de la bataille…</p>
	{/if}
</div>

<style>
	.cz-hit {
		position: absolute;
		top: 30%;
		left: 50%;
		z-index: 10;
		transform: translateX(-50%);
		border-radius: 999px;
		background: #e0442b;
		padding: 0.375rem 0.875rem;
		font-weight: 900;
		color: #fff;
		white-space: nowrap;
		pointer-events: none;
		animation: cz-up 1.1s ease-out forwards;
	}
	@keyframes cz-up {
		to {
			transform: translate(-50%, -50px);
			opacity: 0;
		}
	}
	@media (prefers-reduced-motion: reduce) {
		.cz-hit {
			animation: none;
			opacity: 0;
		}
	}
</style>
