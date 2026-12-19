<!--
	Démonstration de la Bataille contre le Czar, sans élèves (/dev/czar-demo)
	=========================================================================
	Le vrai tableau (mêmes composants, mêmes sons, même réglage « Son »), piloté
	par des élèves imaginaires : ils rejoignent un par un, puis frappent chacun à
	son rythme, avec des pauses. Rien en base, aucun compte d'élève, aucune
	question. Pour essayer l'ambiance sur le vrai projecteur. Phase 0 validée par
	David le 2026-12-19 (docs/archive/czar-demo-progress.md) ; simulateur : demo.ts.
-->
<script lang="ts">
	import { onMount } from 'svelte';
	import { Volume2, VolumeX } from '@lucide/svelte';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import CzarLobby from '#lib/components/czar/CzarLobby.svelte';
	import CzarBattlefield from '#lib/components/czar/CzarBattlefield.svelte';
	import CzarEnd from '#lib/components/czar/CzarEnd.svelte';
	import '#lib/components/czar/czar.css';
	import { CZAR_LINES, lineAfterHit, type Boom } from '#lib/czar/display.ts';
	import { ambienceOf, COUNTDOWN_STEP_MS } from '#lib/czar/czar-sounds.ts';
	import { createCzarBoardSound } from '#lib/czar/czar-board-sound.ts';
	import {
		HITS_BY_LENGTH,
		type CzarLength,
		type CzarResult,
		type CzarStatus
	} from '#lib/czar/rules.ts';
	import {
		CZAR_DEMO_DEFAULTS,
		CZAR_DEMO_MAX_FIGHTERS,
		CZAR_DEMO_MIN_FIGHTERS,
		CZAR_DEMO_MINUTES,
		demoMaxHp,
		hitsDue,
		normalizeDemoSettings,
		planDemoHits,
		planDemoJoins,
		type CzarDemoOutcome,
		type CzarDemoSettings
	} from '#lib/czar/demo.ts';
	import { createRandomSource } from '#lib/utils/random.ts';

	// Constantes
	const COUNTDOWN = ['3', '2', '1', 'En garde !'];
	const BOOM_MS = 900;
	const MAX_BOOMS = 12;
	/** Pas de l'horloge de la démonstration */
	const STEP_MS = 100;
	/** « Accélérer » : le temps de la bataille passe 4 fois plus vite */
	const FAST = 4;
	/** Pas le plus long : onglet masqué ou machine en veille, la bataille reprend où elle était */
	const MAX_STEP_MS = 500;
	const JOIN_CODE = 'DEMO'; // jamais un vrai code : « O » n'est pas dans l'alphabet des codes
	const LENGTHS: Array<{ value: CzarLength; label: string }> = [
		{ value: 'short', label: 'Courte' },
		{ value: 'normal', label: 'Normale' },
		{ value: 'long', label: 'Longue' }
	];
	const OUTCOMES: Array<{ value: CzarDemoOutcome; label: string }> = [
		{ value: 'victory', label: 'Victoire' },
		{ value: 'defeat', label: 'Sablier vide' }
	];
	const sound = createCzarBoardSound();

	// Variables
	let settings = $state<CzarDemoSettings>({ ...CZAR_DEMO_DEFAULTS });
	let status = $state<CzarStatus>('lobby');
	let fighterCount = $state(0);
	let joining = $state(false);
	let maxHp = $state(0);
	let hp = $state(0);
	let result = $state<CzarResult | null>(null);
	/** Temps de la bataille (accéléré), en ms depuis « Lancer la bataille » */
	let elapsedMs = $state(0);
	let speed = $state(1);
	let countdown = $state<string | null>(null);
	let line = $state<string>(CZAR_LINES.lobby);
	let shake = $state(0);
	let booms = $state<Boom[]>([]);
	let soundEnabled = $state(true);
	let boardElement = $state<HTMLElement>();
	let boomId = 0;
	/** Arrivées prévues (ms depuis l'ouverture de la salle d'attente) */
	let joinPlan: number[] = [];
	let joinElapsedMs = 0;
	/** Coups prévus (ms de bataille) */
	let hitPlan: number[] = [];
	/** Minuteurs d'animation, annulés au démontage et à « Rejouer » */
	const timers = new Set<ReturnType<typeof setTimeout>>();

	const durationSeconds = $derived(settings.minutes * 60);
	const left = $derived(Math.max(0, durationSeconds - elapsedMs / 1000));
	const plannedLabel = $derived(
		`${settings.fighters} élèves × ${HITS_BY_LENGTH[settings.length]} = ${demoMaxHp(settings.fighters, settings.length)} PV si tous rejoignent`
	);
	const ambience = $derived(ambienceOf(status, hp, maxHp, countdown));

	// Functions
	function later(action: () => void, ms: number) {
		const timer = setTimeout(() => {
			timers.delete(timer);
			action();
		}, ms);
		timers.add(timer);
	}

	function clearTimers() {
		for (const timer of timers) clearTimeout(timer);
		timers.clear();
	}

	/** Salle d'attente vide, prête pour de nouveaux élèves imaginaires */
	function resetLobby() {
		clearTimers();
		sound.reset();
		status = 'lobby';
		fighterCount = 0;
		joining = false;
		joinPlan = [];
		hitPlan = [];
		maxHp = 0;
		hp = 0;
		result = null;
		elapsedMs = 0;
		speed = 1;
		countdown = null;
		booms = [];
		line = CZAR_LINES.lobby;
	}

	function changeSettings(patch: Partial<CzarDemoSettings>) {
		settings = normalizeDemoSettings({ ...settings, ...patch });
		resetLobby();
	}

	/** Les élèves imaginaires rejoignent un par un (le clic rend aussi le son) */
	function openLobby() {
		sound.unlock();
		resetLobby();
		joinPlan = planDemoJoins(settings.fighters, createRandomSource());
		joinElapsedMs = 0;
		joining = true;
	}

	function launch() {
		if (status !== 'lobby' || fighterCount < 1) return;
		sound.unlock();
		joining = false;
		maxHp = demoMaxHp(fighterCount, settings.length);
		hp = maxHp;
		hitPlan = planDemoHits(settings, fighterCount, createRandomSource());
		elapsedMs = 0;
		status = 'running';
		line = CZAR_LINES.start;
		countdown = COUNTDOWN[0];
		COUNTDOWN.forEach((step, i) =>
			later(() => {
				if (status === 'running') countdown = step;
			}, i * COUNTDOWN_STEP_MS)
		);
		later(() => (countdown = null), COUNTDOWN.length * COUNTDOWN_STEP_MS);
		sound.start();
	}

	function hitOnce() {
		if (status !== 'running' || hp <= 0) return;
		const before = hp;
		hp -= 1;
		const said = lineAfterHit(before, hp, maxHp, Math.random());
		if (said) line = said;
		shake += 1;
		const boom: Boom = {
			id: ++boomId,
			x: 40 + Math.random() * 20,
			y: 28 + Math.random() * 42,
			star: Math.random() < 0.5
		};
		booms = [...booms, boom].slice(-MAX_BOOMS);
		sound.hit(boom.star, before, hp, maxHp);
		later(() => (booms = booms.filter((b) => b.id !== boom.id)), BOOM_MS);
		if (hp === 0) finish('victory');
	}

	function finish(outcome: CzarResult) {
		if (status !== 'running') return;
		status = 'finished';
		result = outcome;
		countdown = null;
		booms = [];
		speed = 1;
		sound.finish(outcome);
	}

	/** « Arrêter la bataille » : comme un sablier vide */
	function stop() {
		finish(hp <= 0 ? 'victory' : 'defeat');
	}

	function step(realMs: number) {
		if (status === 'lobby' && joining) {
			const from = joinElapsedMs;
			joinElapsedMs += realMs;
			const arrived = hitsDue(joinPlan, from, joinElapsedMs);
			if (arrived > 0) {
				fighterCount += arrived;
				sound.joined();
			}
			if (fighterCount >= joinPlan.length) joining = false;
			return;
		}
		if (status !== 'running') return;
		const from = elapsedMs;
		elapsedMs += realMs * speed;
		const due = hitsDue(hitPlan, from, elapsedMs);
		for (let i = 0; i < due && status === 'running'; i++) hitOnce();
		if (status !== 'running') return;
		const remaining = durationSeconds - elapsedMs / 1000;
		if (countdown === null) sound.clock(remaining);
		if (remaining <= 0) finish('defeat');
	}

	function toggleSound() {
		soundEnabled = sound.toggle();
	}

	function toggleFullscreen() {
		if (document.fullscreenElement) {
			document.exitFullscreen().catch(() => {});
		} else {
			boardElement?.requestFullscreen?.().catch(() => {});
		}
	}

	function onFightersInput(event: Event) {
		const input = event.currentTarget as HTMLInputElement;
		changeSettings({ fighters: Number(input.value) });
		// Valeur ramenée dans ses bornes (80 → 35) : le champ la montre
		input.value = String(settings.fighters);
	}

	$effect(() => {
		sound.setAmbience(ambience);
	});

	onMount(() => {
		soundEnabled = sound.mount(window);
		let last = performance.now();
		const clock = setInterval(() => {
			const current = performance.now();
			step(Math.min(current - last, MAX_STEP_MS));
			last = current;
		}, STEP_MS);
		return () => {
			clearInterval(clock);
			clearTimers();
			sound.unmount();
		};
	});
</script>

<svelte:head>
	<title>Démonstration du Czar — Chiphre</title>
</svelte:head>

<div class="mx-auto max-w-[1400px] space-y-3 p-4">
	<BackLink href="/dev" label="Retour aux pages de dev" />
	<div class="flex flex-wrap items-center gap-2">
		<h1 class="mr-auto text-2xl font-bold">
			Démonstration du Czar
			<span class="block text-base font-normal text-muted-foreground">
				Élèves imaginaires : rien en base, aucun compte d'élève, aucune question.
			</span>
		</h1>
		<Button
			variant="outline"
			aria-pressed={soundEnabled}
			title={soundEnabled ? 'Couper le son' : 'Activer le son'}
			onclick={toggleSound}
		>
			{#if soundEnabled}
				<Volume2 class="size-4" aria-hidden="true" /> Son
			{:else}
				<VolumeX class="size-4" aria-hidden="true" /> Son coupé
			{/if}
		</Button>
		<Button variant="outline" onclick={toggleFullscreen}>Plein écran</Button>
		{#if status === 'running'}
			{#if countdown === null}
				<Button
					variant="outline"
					aria-pressed={speed === FAST}
					onclick={() => (speed = speed === FAST ? 1 : FAST)}
				>
					{speed === FAST ? 'Vitesse normale' : `Accélérer ×${FAST}`}
				</Button>
			{/if}
			<Button variant="outline" onclick={stop}>Arrêter la bataille</Button>
		{/if}
	</div>

	<fieldset
		class="flex flex-wrap items-end gap-x-6 gap-y-3 rounded-lg border p-3"
		disabled={status === 'running'}
	>
		<legend class="px-1 text-sm font-medium">Réglages</legend>
		<div class="space-y-1">
			<Label for="czar-demo-eleves">Élèves imaginaires</Label>
			<Input
				id="czar-demo-eleves"
				type="number"
				class="w-24"
				min={CZAR_DEMO_MIN_FIGHTERS}
				max={CZAR_DEMO_MAX_FIGHTERS}
				value={settings.fighters}
				onchange={onFightersInput}
			/>
		</div>
		<div class="space-y-1">
			<div class="text-sm font-medium">Longueur</div>
			<div class="flex gap-1">
				{#each LENGTHS as l (l.value)}
					<Button
						type="button"
						size="sm"
						variant={settings.length === l.value ? 'default' : 'outline'}
						aria-pressed={settings.length === l.value}
						onclick={() => changeSettings({ length: l.value })}
					>
						{l.label}
					</Button>
				{/each}
			</div>
		</div>
		<div class="space-y-1">
			<div class="text-sm font-medium">Sablier</div>
			<div class="flex gap-1">
				{#each CZAR_DEMO_MINUTES as m (m)}
					<Button
						type="button"
						size="sm"
						variant={settings.minutes === m ? 'default' : 'outline'}
						aria-pressed={settings.minutes === m}
						onclick={() => changeSettings({ minutes: m })}
					>
						{m} min
					</Button>
				{/each}
			</div>
		</div>
		<div class="space-y-1">
			<div class="text-sm font-medium">Issue</div>
			<div class="flex gap-1">
				{#each OUTCOMES as o (o.value)}
					<Button
						type="button"
						size="sm"
						variant={settings.outcome === o.value ? 'default' : 'outline'}
						aria-pressed={settings.outcome === o.value}
						onclick={() => changeSettings({ outcome: o.value })}
					>
						{o.label}
					</Button>
				{/each}
			</div>
		</div>
		<p class="text-sm text-muted-foreground">{plannedLabel}</p>
		{#if status === 'lobby'}
			<Button type="button" class="ml-auto" disabled={joining} onclick={openLobby}>
				{fighterCount > 0 ? 'Refaire entrer les élèves' : 'Faire entrer les élèves'}
			</Button>
		{/if}
	</fieldset>

	<section
		bind:this={boardElement}
		aria-label="Tableau de la bataille (démonstration)"
		class="cz-scene relative aspect-[16/10] w-full overflow-hidden rounded-xl [&:fullscreen]:aspect-auto [&:fullscreen]:rounded-none"
	>
		{#if status === 'lobby'}
			<CzarLobby
				joinCode={JOIN_CODE}
				{fighterCount}
				hitsPerStudent={HITS_BY_LENGTH[settings.length]}
				starting={false}
				onStart={launch}
			/>
		{:else if status === 'running'}
			<CzarBattlefield
				{hp}
				{maxHp}
				secondsLeft={left}
				{durationSeconds}
				{line}
				{countdown}
				{shake}
				{booms}
			/>
		{:else if result}
			<CzarEnd
				{result}
				{hp}
				{maxHp}
				elapsedSeconds={elapsedMs / 1000}
				{fighterCount}
				newBattleHref="/dev/czar-demo"
				onHardest={() => {}}
				onAllQuestions={() => {}}
			>
				{#snippet actions()}
					<Button size="lg" class="cz-button-red" onclick={openLobby}>Rejouer</Button>
				{/snippet}
			</CzarEnd>
		{/if}
	</section>
</div>
