<!--
@component
La foule des tribunes du Grand Prix, au tableau projeté (maquette B + C validée
le 2026-12-18) : une tribune par écurie, ou une foule mêlée en solo. Ce qui
réagit est décidé par `race-crowd.ts` ; ici, le dessin seulement. Décorative :
le commentaire dit déjà tout aux lecteurs d'écran. Les animations s'arrêtent si
l'appareil demande moins de mouvement.
-->
<script lang="ts">
	import { laneLetter, silkOf } from '#lib/grand-prix/display.ts';
	import { crowdNoise as noise, type CrowdScene, type Stand } from '#lib/grand-prix/race-crowd.ts';

	interface Props {
		scene: CrowdScene;
	}

	interface Fan {
		x: number;
		y: number;
		color: string;
		skin: string;
		/** Décalage propre au spectateur (ondulation, fête) */
		delay: string;
		/** Passage de la vague, de gauche à droite */
		wave: string;
		/** Solo : sautille-t-il à cette foulée ? */
		hops: boolean;
	}

	let { scene }: Props = $props();

	// Constantes
	/** Colonnes de spectateurs sur toute la largeur du stade */
	const STADIUM_COLUMNS = 30;
	const ROWS = 2;
	const FAN_W = 32;
	const ROW_H = 42;
	const VIEW_H = ROW_H * ROWS + 6;
	const SKINS = ['#f1c9a5', '#d9a37c', '#a86f4c', '#6e452c', '#f5d7bd'];
	/** Supporters en blanc, mêlés aux couleurs de l'écurie */
	const NEUTRAL = '#f3efe4';
	const LOUD = new Set(['hop', 'olaUp', 'stand', 'party']);
	const FLASHES = Array.from({ length: 14 }, (_, i) => ({
		x: `${(4 + noise(i + 600) * 92).toFixed(1)}%`,
		y: `${(30 + noise(i + 700) * 55).toFixed(0)}%`,
		delay: `${(noise(i + 800) * 1.3).toFixed(2)}s`
	}));

	const columns = $derived(Math.max(4, Math.round(STADIUM_COLUMNS / scene.stands.length)));

	// Functions
	function fansOf(stand: Stand, position: number): Fan[] {
		const fans: Fan[] = [];
		for (let row = 0; row < ROWS; row++) {
			for (let col = 0; col < columns; col++) {
				const i = position * 100 + row * 40 + col;
				const color =
					stand.teamIndex === null
						? silkOf(Math.floor(noise(i + 3) * 8)).color
						: noise(i + 55) < 0.8
							? silkOf(stand.teamIndex).color
							: NEUTRAL;
				fans.push({
					x: col * FAN_W + (row === 0 ? FAN_W / 2 : 0),
					y: row * ROW_H,
					color,
					skin: SKINS[Math.floor(noise(i + 99) * SKINS.length)],
					delay: `${(noise(i + 7) * 0.6).toFixed(2)}s`,
					wave: `${((position * columns + col) * 0.045 + row * 0.03).toFixed(3)}s`,
					hops: noise(i + stand.beat * 7) < 0.3
				});
			}
		}
		return fans;
	}

	function moodOf(stand: Stand, fan: Fan): string {
		// Solo : à une foulée, quelques spectateurs seulement
		if (stand.mood === 'hop' && stand.teamIndex === null) return fan.hops ? 'hop' : '';
		return stand.mood;
	}

	function bubbleLeft(teamIndex: number | null): string {
		const position = scene.stands.findIndex((s) => s.teamIndex === teamIndex);
		if (teamIndex === null || position < 0) return '50%';
		return `${((position + 0.5) / scene.stands.length) * 100}%`;
	}
</script>

<div class="gp-crowd relative h-full w-full" aria-hidden="true" data-crowd={scene.layout}>
	<div class="flex h-full items-end gap-[0.6%] px-[0.6%]">
		{#each scene.stands as stand, position (stand.teamIndex ?? 'all')}
			<div class="relative h-full min-w-0 flex-1">
				{#if stand.teamIndex !== null}
					{#key stand.beat}
						<span
							class="gp-flag absolute top-[12%] left-[3%] z-10 flex h-[30%] items-start"
							class:gp-flag-loud={LOUD.has(stand.mood)}
						>
							<span class="h-full w-[3px] bg-[#5b4a2c]"></span>
							<span
								class="gp-pennant grid h-[70%] place-items-center px-[0.6em] pr-[0.9em] text-[clamp(10px,1.3vw,16px)] font-black text-white"
								style:background={silkOf(stand.teamIndex).color}
							>
								{laneLetter(stand.teamIndex)}
							</span>
						</span>
					{/key}
				{/if}
				{#key stand.beat}
					<svg
						viewBox="0 -6 {columns * FAN_W + FAN_W / 2} {VIEW_H + 6}"
						preserveAspectRatio="xMidYMax meet"
						class="absolute inset-0 h-full w-full overflow-visible"
					>
						{#each Array.from({ length: ROWS }, (_, r) => r) as row (row)}
							<rect
								x="0"
								y={row * ROW_H + ROW_H}
								width={columns * FAN_W + FAN_W / 2}
								height="5"
								fill="#b9a983"
							/>
						{/each}
						{#each fansOf(stand, position) as fan, i (i)}
							<g transform="translate({fan.x} {fan.y})">
								<g class="gp-fan {moodOf(stand, fan)}" style:--d={fan.delay} style:--w={fan.wave}>
									<rect
										class="gp-arm gp-arm-l"
										x="2"
										y="-4"
										width="5"
										height="20"
										rx="2.5"
										fill={fan.color}
									/>
									<rect
										class="gp-arm gp-arm-r"
										x="23"
										y="-4"
										width="5"
										height="20"
										rx="2.5"
										fill={fan.color}
									/>
									<path d="M3 46V28a12 12 0 0 1 24 0v18z" fill={fan.color} />
									<circle cx="15" cy="9" r="7" fill={fan.skin} />
								</g>
							</g>
						{/each}
					</svg>
				{/key}
			</div>
		{/each}
	</div>

	{#if scene.flashes}
		{#each FLASHES as flash, i (i)}
			<span
				class="gp-flash absolute size-[10px] rounded-full bg-white"
				style:left={flash.x}
				style:top={flash.y}
				style:animation-delay={flash.delay}
			></span>
		{/each}
	{/if}

	{#if scene.bubble}
		{#key scene.bubble.beat}
			<span
				class="gp-bubble absolute top-[6%] z-20 rounded-2xl bg-white px-3 py-1 text-[clamp(12px,1.6vw,20px)] font-black whitespace-nowrap text-[#0d3a2b] shadow-[0_2px_0_#0d3a2b33]"
				style:left={bubbleLeft(scene.bubble.teamIndex)}
			>
				{scene.bubble.text}
			</span>
		{/key}
	{/if}
</div>

<style>
	.gp-crowd {
		background: linear-gradient(#efe6d2, #e2d5b8);
	}
	.gp-pennant {
		clip-path: polygon(0 0, 100% 0, 82% 50%, 100% 100%, 0 100%);
	}
	.gp-flag {
		transform-origin: 0 100%;
		filter: drop-shadow(0 0 1px #fff) drop-shadow(0 0 1px #fff) drop-shadow(0 1px 1px #0006);
	}
	.gp-flag-loud {
		animation: gp-flag 0.5s ease-in-out 4;
	}
	.gp-fan,
	.gp-arm {
		transform-box: fill-box;
		transform-origin: 50% 100%;
	}
	.gp-arm {
		opacity: 0;
	}
	.gp-arm-l {
		rotate: -18deg;
	}
	.gp-arm-r {
		rotate: 18deg;
	}
	.calm {
		animation: gp-sway 3.2s ease-in-out infinite;
		animation-delay: var(--d);
	}
	/* Chaque réaction finie, la foule se remet à onduler */
	.lean {
		animation:
			gp-lean 1s ease-out both,
			gp-sway 3.2s ease-in-out infinite;
		animation-delay: calc(var(--d) * 0.15), calc(var(--d) * 0.15 + 1s);
	}
	.hop {
		animation:
			gp-hop 0.45s ease-out both,
			gp-sway 3.2s ease-in-out infinite;
		animation-delay: calc(var(--d) * 0.3), calc(var(--d) * 0.3 + 0.45s);
	}
	.ola {
		animation:
			gp-ola 1s ease-in-out both,
			gp-sway 3.2s ease-in-out infinite;
		animation-delay: var(--w), calc(var(--w) + 1s);
	}
	.ola .gp-arm {
		animation: gp-arms 1s ease-in-out both;
		animation-delay: var(--w);
	}
	.olaUp {
		animation:
			gp-ola 1s ease-in-out both,
			gp-jump 0.9s ease-out 2 both,
			gp-sway 3.2s ease-in-out infinite;
		animation-delay: var(--w), calc(var(--w) + 1s), calc(var(--w) + 2.8s);
	}
	.olaUp .gp-arm {
		animation: gp-arms-up 0.3s ease-out both;
		animation-delay: var(--w);
	}
	.olaLoop {
		animation: gp-ola 1.8s ease-in-out infinite;
		animation-delay: var(--w);
	}
	.olaLoop .gp-arm {
		animation: gp-arms 1.8s ease-in-out infinite;
		animation-delay: var(--w);
	}
	.stand {
		translate: 0 -7px;
	}
	.stand .gp-arm,
	.party .gp-arm {
		opacity: 1;
		animation: gp-wave 0.5s ease-in-out infinite;
		animation-delay: var(--d);
	}
	.party {
		animation: gp-jump 0.7s ease-in-out infinite;
		animation-delay: var(--d);
	}
	.clap {
		animation:
			gp-hop 0.35s ease-in-out 3 both,
			gp-sway 3.2s ease-in-out infinite;
		animation-delay: calc(var(--d) * 0.2), calc(var(--d) * 0.2 + 1.05s);
	}
	/* Applaudir : bras courts, devant la poitrine */
	.clap .gp-arm {
		opacity: 1;
		scale: 1 0.55;
		translate: 0 7px;
	}
	.gp-flash {
		opacity: 0;
		animation: gp-flash 1.3s steps(1) infinite;
	}
	.gp-bubble {
		translate: -50% 0;
		animation: gp-bubble 3.2s ease-out both;
	}
	@keyframes gp-sway {
		0%,
		100% {
			transform: translateX(0);
		}
		50% {
			transform: translateX(1.5px);
		}
	}
	@keyframes gp-lean {
		30% {
			transform: translateY(3px) scaleY(0.92);
		}
		70% {
			transform: translateY(-9px);
		}
	}
	@keyframes gp-hop {
		40% {
			transform: translateY(-7px);
		}
	}
	@keyframes gp-jump {
		30% {
			transform: translateY(-13px);
		}
		60% {
			transform: translateY(0);
		}
		80% {
			transform: translateY(-5px);
		}
	}
	@keyframes gp-ola {
		35% {
			transform: translateY(-15px);
		}
	}
	@keyframes gp-arms {
		0%,
		100% {
			opacity: 0;
		}
		20%,
		50% {
			opacity: 1;
		}
	}
	@keyframes gp-arms-up {
		from {
			opacity: 0;
		}
		to {
			opacity: 1;
		}
	}
	@keyframes gp-wave {
		0%,
		100% {
			transform: rotate(-22deg);
		}
		50% {
			transform: rotate(22deg);
		}
	}
	@keyframes gp-flag {
		0%,
		100% {
			transform: rotate(-8deg);
		}
		50% {
			transform: rotate(8deg);
		}
	}
	@keyframes gp-flash {
		0% {
			opacity: 1;
			box-shadow: 0 0 14px 6px #fff;
		}
		12% {
			opacity: 0;
			box-shadow: none;
		}
	}
	@keyframes gp-bubble {
		from {
			opacity: 0;
			scale: 0.3;
		}
		10%,
		80% {
			opacity: 1;
			scale: 1;
		}
		to {
			opacity: 0;
			scale: 1;
		}
	}
	@media (prefers-reduced-motion: reduce) {
		.gp-fan,
		.gp-arm,
		.gp-flag,
		.gp-flash {
			animation: none;
		}
		.gp-bubble {
			animation: none;
			opacity: 1;
		}
	}
</style>
