<!--
@component
Arrivée du Grand Prix au tableau : photo-finish (premier et second), puis podium.
Le vainqueur est en tête ; les autres places suivent la part de piste parcourue.
La démonstration (`/dev/grand-prix-demo`) remplace les boutons par les siens (`actions`).
-->
<script lang="ts">
	import type { Snippet } from 'svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import {
		finalOrder,
		gapText,
		photoFinishGap,
		type PhotoFinishGap,
		laneLetter,
		laneName,
		placeLabel
	} from '#lib/grand-prix/display.ts';
	import type { RaceFormat, RaceStanding } from '#lib/grand-prix/rules.ts';
	import Horse from './Horse.svelte';

	interface Props {
		format: RaceFormat;
		teams: readonly RaceStanding[];
		riders: ReadonlyArray<{ teamIndex: number; raceName: string }>;
		winnerTeam: number | null;
		onHardest: () => void;
		onAllQuestions: () => void;
		newRaceHref: string;
		/** Boutons du bas à la place des questions et de la nouvelle course */
		actions?: Snippet;
	}

	let {
		format,
		teams,
		riders,
		winnerTeam,
		onHardest,
		onAllQuestions,
		newRaceHref,
		actions
	}: Props = $props();

	/**
	 * Photo-finish (V336, David, 2026-12-19) : les deux chevaux l'un au-dessus de l'autre,
	 * tournés vers la ligne d'arrivée verticale ; le gagnant a le nez sur la ligne, le
	 * second recule selon l'écart. Retrait en part de la largeur de la photo.
	 */
	const SECOND_BEHIND: Record<PhotoFinishGap, string> = {
		neck: '6%',
		length: '18%',
		lengths: '34%'
	};
	/** Ligne d'arrivée, depuis le bord droit de la photo */
	const FINISH_FROM_RIGHT = '12%';

	let showPhoto = $state(true);

	const order = $derived(finalOrder(teams, winnerTeam));
	const nameOf = (index: number) => laneName(format, index, riders);
	const title = $derived.by(() => {
		if (winnerTeam === null) return 'Course arrêtée : aucun cheval n’a avancé.';
		return format === 'teams'
			? `L’écurie de ${nameOf(winnerTeam)} remporte le Grand Prix !`
			: `${nameOf(winnerTeam)} remporte le Grand Prix !`;
	});
	// Marches : 2e, 1er, 3e
	const steps = $derived(
		[order[1], order[0], order[2]].flatMap((s, i) =>
			s ? [{ standing: s, place: [2, 1, 3][i] }] : []
		)
	);
	const STEP_HEIGHT: Record<number, string> = {
		1: 'clamp(56px,10vw,120px)',
		2: 'clamp(40px,7vw,84px)',
		3: 'clamp(28px,5vw,60px)'
	};
	const STEP_COLOR: Record<number, string> = { 1: '#f6b81c', 2: '#d9dee3', 3: '#d79a63' };
</script>

{#if showPhoto && winnerTeam !== null && order.length > 1}
	<div class="grid h-full place-items-center bg-black/60 p-4">
		<div
			class="w-[min(90%,560px)] rounded-lg bg-[#f3ead7] p-5 text-center text-[#2a2116] shadow-2xl sepia-[.35]"
		>
			<h2 class="gp-display text-2xl">Photo-finish</h2>
			<div
				class="relative my-3 flex flex-col overflow-hidden rounded bg-[#e3d6bb]"
				data-testid="photo-finish"
			>
				{#each order.slice(0, 2) as s, i (s.teamIndex)}
					{@const behind = i === 0 ? '0%' : SECOND_BEHIND[photoFinishGap(format, order[0], s)]}
					<div class="relative h-32 border-b border-[#2a2116]/20 last:border-b-0">
						<div
							class="absolute bottom-1 w-[26%]"
							style:right="calc({FINISH_FROM_RIGHT} + {behind})"
							data-photo-place={i + 1}
						>
							<Horse index={s.teamIndex} gait="idle" />
						</div>
					</div>
				{/each}
				<div
					class="pointer-events-none absolute inset-y-0 w-1 bg-[repeating-linear-gradient(#2a2116_0_6px,#f3ead7_6px_12px)]"
					style:right={FINISH_FROM_RIGHT}
					aria-hidden="true"
				></div>
			</div>
			<p class="font-extrabold">
				{nameOf(order[0].teamIndex)} devance {nameOf(order[1].teamIndex)}
				{gapText(format, order[0], order[1])}.
			</p>
			<Button class="gp-button-gold mt-4" onclick={() => (showPhoto = false)}>
				Voir le podium
			</Button>
		</div>
	</div>
{:else}
	<div class="flex h-full flex-col gap-4 p-6">
		<h2 class="gp-display text-center text-[clamp(22px,3.4vw,40px)]">{title}</h2>
		<ol class="grid min-h-0 flex-1 list-none grid-cols-3 items-end gap-[3%] p-0">
			{#each steps as { standing, place } (standing.teamIndex)}
				<li class="flex flex-col items-center text-center">
					<div class="w-full max-w-[150px]"><Horse index={standing.teamIndex} gait="idle" /></div>
					<b class="text-[clamp(13px,1.6vw,19px)]">
						{laneLetter(standing.teamIndex)} · {nameOf(standing.teamIndex)}
					</b>
					<small class="opacity-80"
						>{standing.strides} foulée{standing.strides > 1 ? 's' : ''}</small
					>
					<div
						class="gp-display grid w-full place-items-center rounded-t-lg text-[clamp(24px,4vw,52px)] text-[#2b1d00]"
						style="height: {STEP_HEIGHT[place]}; background: {STEP_COLOR[place]}"
						aria-label="{placeLabel(place)} place"
					>
						{place}
					</div>
				</li>
			{/each}
		</ol>
		{#if order.length > 3}
			<ol class="flex list-none flex-wrap justify-center gap-x-4 gap-y-1 p-0 opacity-90" start="4">
				{#each order.slice(3) as s, i (s.teamIndex)}
					<li>{placeLabel(i + 4)} : {laneLetter(s.teamIndex)} · {nameOf(s.teamIndex)}</li>
				{/each}
			</ol>
		{/if}
		<div class="flex flex-wrap justify-center gap-3">
			{#if actions}
				{@render actions()}
			{:else}
				<Button class="gp-button-gold" onclick={onHardest}
					>Revenir sur les questions difficiles</Button
				>
				<Button variant="secondary" onclick={onAllQuestions}
					>Voir les questions et corrections</Button
				>
				<Button variant="outline" href={newRaceHref}>Nouvelle course</Button>
			{/if}
		</div>
	</div>
{/if}
