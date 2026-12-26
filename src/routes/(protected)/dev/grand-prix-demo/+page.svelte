<!--
	Démonstration du Grand Prix de Phynances, sans élèves (/dev/grand-prix-demo)
	============================================================================
	Le vrai tableau (mêmes composants, même mise en scène : race-board-show.svelte.ts,
	même réglage « Son »), piloté par des élèves imaginaires : ils rejoignent un par
	un, puis répondent chacun à son rythme ; une erreur ralentit seulement leur
	cheval, comme au vrai tableau. Rien en base, aucun compte d'élève, aucune
	question. Pour essayer l'ambiance sur le vrai projecteur. Phase 0 validée par
	David le 2026-12-19 (docs/wip/grand-prix-demo-progress.md) ; simulateur : demo.ts.
-->
<script lang="ts">
	import { onMount } from 'svelte';
	import { Volume2, VolumeX } from '@lucide/svelte';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import RaceLobby from '#lib/components/grand-prix/RaceLobby.svelte';
	import RaceTrack from '#lib/components/grand-prix/RaceTrack.svelte';
	import RacePodium from '#lib/components/grand-prix/RacePodium.svelte';
	import '#lib/components/grand-prix/grand-prix.css';
	import { leaderOf, withStrides } from '#lib/grand-prix/display.ts';
	import { RaceBoardShow } from '#lib/grand-prix/race-board-show.svelte.ts';
	import {
		finishLineOf,
		MAX_SOLO_RIDERS,
		MAX_TEAMS,
		MIN_RIDERS,
		MIN_TEAMS,
		STRIDES_BY_LENGTH,
		type RaceFormat,
		type RaceLength,
		type RaceStanding,
		type RaceStatus
	} from '#lib/grand-prix/rules.ts';
	import {
		normalizeRaceDemoSettings,
		planRaceDemoJoins,
		planRaceDemoStrides,
		RACE_DEMO_DEFAULTS,
		RACE_DEMO_MAX_RIDERS,
		RACE_DEMO_SECONDS,
		raceDemoLaneCount,
		stridesDue,
		type RaceDemoJoin,
		type RaceDemoOutcome,
		type RaceDemoSettings,
		type RaceDemoStride
	} from '#lib/grand-prix/demo.ts';
	import { createRandomSource } from '#lib/utils/random.ts';

	// Constantes
	/** Pas de l'horloge de la démonstration */
	const STEP_MS = 100;
	/** « Accélérer » : le temps de la course passe 4 fois plus vite */
	const FAST = 4;
	/** Pas le plus long : onglet masqué ou machine en veille, la course reprend où elle était */
	const MAX_STEP_MS = 500;
	const JOIN_CODE = 'DEMO'; // jamais un vrai code : « O » n'est pas dans l'alphabet des codes
	const FORMATS: Array<{ value: RaceFormat; label: string }> = [
		{ value: 'teams', label: 'Par écuries' },
		{ value: 'solo', label: 'Individuelle' }
	];
	const TEAM_COUNTS = Array.from({ length: MAX_TEAMS - MIN_TEAMS + 1 }, (_, i) => MIN_TEAMS + i);
	const LENGTHS: Array<{ value: RaceLength; label: string }> = [
		{ value: 'short', label: 'Courte' },
		{ value: 'normal', label: 'Normale' },
		{ value: 'long', label: 'Longue' }
	];
	const OUTCOMES: Array<{ value: RaceDemoOutcome; label: string }> = [
		{ value: 'random', label: 'Au hasard' },
		{ value: 'close', label: 'Arrivée serrée' },
		{ value: 'rout', label: 'Une écurie écrase la course' }
	];
	const show = new RaceBoardShow();

	// Variables
	let settings = $state<RaceDemoSettings>({ ...RACE_DEMO_DEFAULTS });
	let status = $state<RaceStatus>('lobby');
	let riders = $state<Array<{ teamIndex: number; raceName: string }>>([]);
	let teams = $state<RaceStanding[]>([]);
	let winnerTeam = $state<number | null>(null);
	let joining = $state(false);
	/** Temps de la course (accéléré), en ms depuis « Donner le départ » */
	let elapsedMs = $state(0);
	let speed = $state(1);
	let boardElement = $state<HTMLElement>();
	/** Arrivées prévues (ms depuis l'ouverture de la salle d'attente) */
	let joinPlan: RaceDemoJoin[] = [];
	let joinElapsedMs = 0;
	/** Foulées prévues (ms de course) */
	let stridePlan: RaceDemoStride[] = [];

	const course = $derived({ format: settings.format, riders });
	const laneCount = $derived(raceDemoLaneCount(settings));
	const chrono = $derived.by(() => {
		const seconds = Math.floor(elapsedMs / 1000);
		return `${Math.floor(seconds / 60)}:${String(seconds % 60).padStart(2, '0')}`;
	});
	const plannedLabel = $derived.by(() => {
		const perRider = STRIDES_BY_LENGTH[settings.format][settings.length];
		const seconds = RACE_DEMO_SECONDS[settings.length];
		const duration = `${Math.floor(seconds / 60)} min${seconds % 60 ? ` ${seconds % 60}` : ''}`;
		return settings.format === 'teams'
			? `Ligne d'une écurie : ${perRider} bonnes réponses par cavalier · arrivée en ${duration}`
			: `Ligne : ${perRider} bonnes réponses · arrivée en ${duration}`;
	});

	// Functions
	/** Salle d'attente vide, prête pour de nouveaux élèves imaginaires */
	function resetLobby() {
		show.reset();
		status = 'lobby';
		riders = [];
		teams = [];
		winnerTeam = null;
		joining = false;
		joinPlan = [];
		stridePlan = [];
		elapsedMs = 0;
		speed = 1;
	}

	function changeSettings(patch: Partial<RaceDemoSettings>) {
		settings = normalizeRaceDemoSettings({ ...settings, ...patch });
		resetLobby();
	}

	/** Les élèves imaginaires rejoignent un par un (le clic rend aussi le son) */
	function openLobby() {
		show.unlock();
		resetLobby();
		joinPlan = planRaceDemoJoins(settings, createRandomSource());
		joinElapsedMs = 0;
		joining = true;
	}

	function launch() {
		if (status !== 'lobby' || riders.length < MIN_RIDERS) return;
		show.unlock();
		joining = false;
		const perRider = STRIDES_BY_LENGTH[settings.format][settings.length];
		const counts = new Map<number, number>();
		for (const r of riders) counts.set(r.teamIndex, (counts.get(r.teamIndex) ?? 0) + 1);
		// Écuries vides retirées au départ, lignes figées (comme la vraie course)
		teams = [...counts]
			.map(([teamIndex, count]) => ({
				teamIndex,
				strides: 0,
				finishLine: finishLineOf(settings.format, perRider, count)
			}))
			.sort((a, b) => a.teamIndex - b.teamIndex);
		stridePlan = planRaceDemoStrides(settings, counts, createRandomSource()).strides;
		elapsedMs = 0;
		status = 'running';
		show.start(
			settings.format,
			teams.map((t) => t.teamIndex),
			() => status === 'running'
		);
	}

	function strideOnce(teamIndex: number) {
		const team = teams.find((t) => t.teamIndex === teamIndex);
		if (status !== 'running' || !team) return;
		teams = withStrides(teams, teamIndex, team.strides + 1);
		show.stride(course, teams, teamIndex);
		if (team.finishLine !== null && team.strides + 1 >= team.finishLine) finish(teamIndex);
	}

	function finish(winner: number | null) {
		if (status !== 'running') return;
		winnerTeam = winner;
		status = 'finished';
		speed = 1;
		show.finish(course, winner, 'running');
	}

	/** « Arrêter la course » : sans confirmation ; le cheval en tête gagne, comme en vrai */
	function stop() {
		finish(leaderOf(teams));
	}

	function step(realMs: number) {
		if (status === 'lobby' && joining) {
			const from = joinElapsedMs;
			joinElapsedMs += realMs;
			for (const join of joinPlan) {
				if (join.atMs > from && join.atMs <= joinElapsedMs) {
					riders = [...riders, { teamIndex: join.teamIndex, raceName: join.raceName }];
					show.joined();
				}
			}
			if (riders.length >= joinPlan.length) joining = false;
			return;
		}
		if (status !== 'running') return;
		const from = elapsedMs;
		elapsedMs += realMs * speed;
		for (const stride of stridesDue(stridePlan, from, elapsedMs)) {
			if (status !== 'running') break;
			strideOnce(stride.teamIndex);
		}
	}

	function toggleFullscreen() {
		if (document.fullscreenElement) {
			document.exitFullscreen().catch(() => {});
		} else {
			boardElement?.requestFullscreen?.().catch(() => {});
		}
	}

	function onRidersInput(event: Event) {
		const input = event.currentTarget as HTMLInputElement;
		changeSettings({ riders: Number(input.value) });
		// Valeur ramenée dans ses bornes (80 → 35, 12 → 8 en individuelle) : le champ la montre
		input.value = String(settings.riders);
	}

	function chooseFormat(format: RaceFormat) {
		// Individuelle : 8 couloirs pleins par défaut
		changeSettings({ format, riders: format === 'solo' ? MAX_SOLO_RIDERS : settings.riders });
	}

	// Fond de foule : seulement pendant la course
	$effect(() => {
		show.setCrowdNoise(status === 'running');
	});

	onMount(() => {
		show.mount(window);
		let last = performance.now();
		const clock = setInterval(() => {
			const current = performance.now();
			step(Math.min(current - last, MAX_STEP_MS));
			last = current;
		}, STEP_MS);
		return () => {
			clearInterval(clock);
			show.unmount();
		};
	});
</script>

<svelte:head>
	<title>Démonstration du Grand Prix — Chiphre</title>
</svelte:head>

<div class="mx-auto max-w-[1400px] space-y-3 p-4">
	<BackLink href="/dev" label="Retour aux pages de dev" />
	<div class="flex flex-wrap items-center gap-2">
		<h1 class="mr-auto text-2xl font-bold">
			Démonstration du Grand Prix
			<span class="block text-base font-normal text-muted-foreground">
				Élèves imaginaires : rien en base, aucun compte d'élève, aucune question.
			</span>
		</h1>
		<Button
			variant="outline"
			aria-pressed={show.soundEnabled}
			title={show.soundEnabled ? 'Couper le son' : 'Activer le son'}
			onclick={() => show.toggleSound()}
		>
			{#if show.soundEnabled}
				<Volume2 class="size-4" aria-hidden="true" /> Son
			{:else}
				<VolumeX class="size-4" aria-hidden="true" /> Son coupé
			{/if}
		</Button>
		<Button variant="outline" onclick={toggleFullscreen}>Plein écran</Button>
		{#if status === 'running'}
			{#if show.countdown === null}
				<Button
					variant="outline"
					aria-pressed={speed === FAST}
					onclick={() => (speed = speed === FAST ? 1 : FAST)}
				>
					{speed === FAST ? 'Vitesse normale' : `Accélérer ×${FAST}`}
				</Button>
			{/if}
			<Button variant="outline" onclick={stop}>Arrêter la course</Button>
		{/if}
	</div>

	<fieldset
		class="flex flex-wrap items-end gap-x-6 gap-y-3 rounded-lg border p-3"
		disabled={status === 'running'}
	>
		<legend class="px-1 text-sm font-medium">Réglages</legend>
		<div class="space-y-1">
			<div class="text-sm font-medium">Format</div>
			<div class="flex gap-1">
				{#each FORMATS as f (f.value)}
					<Button
						type="button"
						size="sm"
						variant={settings.format === f.value ? 'default' : 'outline'}
						aria-pressed={settings.format === f.value}
						onclick={() => chooseFormat(f.value)}
					>
						{f.label}
					</Button>
				{/each}
			</div>
		</div>
		<div class="space-y-1">
			<Label for="grand-prix-demo-eleves">Élèves imaginaires</Label>
			<Input
				id="grand-prix-demo-eleves"
				type="number"
				class="w-24"
				min={MIN_RIDERS}
				max={settings.format === 'solo' ? MAX_SOLO_RIDERS : RACE_DEMO_MAX_RIDERS}
				value={settings.riders}
				onchange={onRidersInput}
			/>
		</div>
		{#if settings.format === 'teams'}
			<div class="space-y-1">
				<div class="text-sm font-medium">Écuries</div>
				<div class="flex gap-1">
					{#each TEAM_COUNTS as n (n)}
						<Button
							type="button"
							size="sm"
							variant={settings.teamCount === n ? 'default' : 'outline'}
							aria-pressed={settings.teamCount === n}
							onclick={() => changeSettings({ teamCount: n })}
						>
							{n}
						</Button>
					{/each}
				</div>
			</div>
		{/if}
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
			<div class="text-sm font-medium">Issue</div>
			<div class="flex flex-wrap gap-1">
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
				{riders.length > 0 ? 'Refaire entrer les élèves' : 'Faire entrer les élèves'}
			</Button>
		{/if}
	</fieldset>

	<section
		bind:this={boardElement}
		aria-label="Tableau de la course (démonstration)"
		class="gp-scene relative aspect-[16/10] w-full overflow-hidden rounded-xl [&:fullscreen]:aspect-auto [&:fullscreen]:rounded-none"
	>
		{#if status === 'lobby'}
			<RaceLobby
				format={settings.format}
				joinCode={JOIN_CODE}
				{laneCount}
				{riders}
				starting={false}
				onStart={launch}
			/>
		{:else if status === 'running' || show.celebrating}
			<RaceTrack
				format={settings.format}
				{teams}
				{riders}
				galloping={show.galloping}
				commentary={show.commentary}
				{chrono}
				countdown={show.countdown}
				crowd={show.crowd}
			/>
		{:else}
			<RacePodium
				format={settings.format}
				{teams}
				{riders}
				{winnerTeam}
				newRaceHref="/dev/grand-prix-demo"
				onHardest={() => {}}
				onAllQuestions={() => {}}
			>
				{#snippet actions()}
					<Button size="lg" class="gp-button-gold" onclick={openLobby}>Rejouer</Button>
				{/snippet}
			</RacePodium>
		{/if}
	</section>
</div>
