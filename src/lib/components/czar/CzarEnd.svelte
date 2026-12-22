<!--
@component
Tableau de fin de bataille. Victoire : le Czar vaincu, temps et coups portés.
Défaite : jamais un écran d'échec, ce qui manquait (« Il ne restait que 14 PV
sur 130 ! ») ; le Czar lève son sablier vide (ADR 0056, point 5). Puis le retour
sur les questions difficiles, ou une nouvelle bataille. Victoire : le Czar
bascule et tombe, des flocons dorés tombent (rien si moins d'animations demandées).
La démonstration (`/dev/czar-demo`) remplace les boutons par les siens (`actions`).
-->
<script lang="ts">
	import type { Snippet } from 'svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { clockLabel, CZAR_LINES, hpFraction } from '#lib/czar/display.ts';
	import type { CzarResult } from '#lib/czar/rules.ts';
	import CzarFigure from './CzarFigure.svelte';

	interface Props {
		result: CzarResult;
		hp: number;
		maxHp: number;
		/** Durée de la bataille, en secondes (victoire) */
		elapsedSeconds: number | null;
		fighterCount: number;
		newBattleHref: string;
		onHardest: () => void;
		onAllQuestions: () => void;
		/** Boutons à la place du retour sur les questions (démonstration, sans questions) */
		actions?: Snippet;
	}

	let {
		result,
		hp,
		maxHp,
		elapsedSeconds,
		fighterCount,
		newBattleHref,
		onHardest,
		onAllQuestions,
		actions
	}: Props = $props();

	const victory = $derived(result === 'victory');
	/** Flocons dorés de la victoire : position, retard et durée de chute, fixés au rendu */
	const FLAKES = Array.from({ length: 28 }, (_, i) => ({
		id: i,
		left: (i * 37) % 100,
		delay: (i * 0.23) % 3,
		duration: 3.5 + ((i * 7) % 5) * 0.5,
		size: 6 + ((i * 5) % 4) * 3
	}));
</script>

{#if victory}
	<div class="pointer-events-none absolute inset-0 z-[5] overflow-hidden" aria-hidden="true">
		{#each FLAKES as flake (flake.id)}
			<span
				class="cz-gold-flake"
				style:left="{flake.left}%"
				style:width="{flake.size}px"
				style:height="{flake.size}px"
				style:animation-delay="{flake.delay}s"
				style:animation-duration="{flake.duration}s"
			></span>
		{/each}
	</div>
{/if}
<div
	class="grid h-full items-center gap-[3%] overflow-y-auto p-[4%] md:grid-cols-[minmax(0,1fr)_minmax(0,1.1fr)] {victory
		? 'cz-snowfield bg-[radial-gradient(circle_at_30%_40%,#ffffff,#d8edf6_70%)]'
		: 'bg-[linear-gradient(#4b6b80,#9fb9c8)] text-white'}"
>
	<div class="flex h-48 min-h-0 items-end justify-center md:h-full">
		<!-- Proportions du dessin écrites ici : sans elles, Safari donne une largeur nulle à ce
		     cadre et le Czar déborde sur les boutons (écart E120) -->
		<div class="aspect-[210/310] h-full" class:cz-fall={victory}>
			<CzarFigure mood={victory ? 'beaten' : 'proud'} />
		</div>
	</div>
	<div class="space-y-3">
		<h2 class="cz-display text-[clamp(30px,5vw,64px)]">
			{victory ? 'Victoire !' : 'Le Czar a tenu bon'}
		</h2>
		<p class="text-[clamp(14px,1.8vw,24px)] font-extrabold">
			{#if victory}
				Le Czar est vaincu{elapsedSeconds !== null ? ` en ${clockLabel(elapsedSeconds)}` : ''} ·
				{maxHp} coups portés par {fighterCount} Galopin{fighterCount > 1 ? 's' : ''}
			{:else}
				Il ne restait que {hp} PV sur {maxHp} !
			{/if}
		</p>
		{#if !victory}
			<div class="cz-bar h-6 max-w-[420px]">
				<i style:width="{100 * hpFraction(hp, maxHp)}%"></i>
			</div>
		{/if}
		<blockquote class="text-[clamp(13px,1.5vw,20px)] italic opacity-85">
			« {victory ? CZAR_LINES.victory : CZAR_LINES.defeat} »
		</blockquote>
		<div class="flex flex-wrap gap-2 pt-2">
			{#if actions}
				{@render actions()}
			{:else}
				<Button size="lg" class="cz-button-red" onclick={onHardest}>
					Revenir sur les questions difficiles
				</Button>
				<Button
					size="lg"
					class="bg-white text-slate-900 hover:bg-white/90"
					onclick={onAllQuestions}
				>
					Toutes les questions
				</Button>
				<Button size="lg" class="bg-white text-slate-900 hover:bg-white/90" href={newBattleHref}>
					Nouvelle bataille
				</Button>
			{/if}
		</div>
	</div>
</div>

<style>
	/* Le Czar bascule et tombe (même moment que le fracas) */
	.cz-fall {
		transform-origin: 50% 100%;
		animation: cz-fall 1.1s cubic-bezier(0.5, 0, 0.75, 0) both;
	}
	@keyframes cz-fall {
		from {
			transform: rotate(0);
		}
		70% {
			transform: rotate(-14deg) translateY(2%);
		}
		85% {
			transform: rotate(-11deg) translateY(1%);
		}
		to {
			transform: rotate(-12deg) translateY(2%);
		}
	}
	.cz-gold-flake {
		position: absolute;
		top: -5%;
		border-radius: 50%;
		background: radial-gradient(circle at 35% 35%, #fff6c8, #e9b43a 60%, #b8860b);
		box-shadow: 0 0 6px #f5d37a;
		animation-name: cz-gold-fall;
		animation-timing-function: linear;
		/* Deux chutes, puis le projecteur se repose */
		animation-iteration-count: 2;
		animation-fill-mode: forwards;
	}
	@keyframes cz-gold-fall {
		from {
			transform: translate(0, 0) rotate(0);
		}
		50% {
			transform: translate(18px, 55vh) rotate(180deg);
		}
		to {
			transform: translate(-6px, 110vh) rotate(360deg);
		}
	}
	@media (prefers-reduced-motion: reduce) {
		.cz-fall {
			animation: none;
		}
		.cz-gold-flake {
			display: none;
		}
	}
</style>
