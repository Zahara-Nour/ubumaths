<!--
@component
Tableau du Grand Prix, avant le départ : code, QR code et adresse pour rejoindre,
cavaliers arrivés par écurie (noms de course, jamais un prénom), départ.
-->
<script lang="ts">
	import { Button } from '#lib/components/ui/button/index.ts';
	import { canonicalUrl } from '#lib/seo/site.ts';
	import { encodeQr, qrSvg } from '#lib/qr/qr-code.ts';
	import { laneLetter, laneName } from '#lib/grand-prix/display.ts';
	import { MIN_RIDERS, type RaceFormat } from '#lib/grand-prix/rules.ts';
	import SilkBadge from './SilkBadge.svelte';

	interface Props {
		format: RaceFormat;
		joinCode: string;
		laneCount: number;
		riders: ReadonlyArray<{ teamIndex: number; raceName: string }>;
		starting: boolean;
		onStart: () => void;
	}

	let { format, joinCode, laneCount, riders, starting, onStart }: Props = $props();

	const joinUrl = $derived(canonicalUrl(`/grand-prix?code=${joinCode}`));
	const address = $derived(canonicalUrl('/grand-prix').replace(/^https?:\/\//, ''));
	// QR fabriqué ici, à partir de notre propre adresse : rien de l'utilisateur
	const qr = $derived.by(() => {
		const matrix = encodeQr(joinUrl);
		return matrix ? qrSvg(matrix, 'QR code pour rejoindre la course') : null;
	});
	const lanes = $derived(Array.from({ length: laneCount }, (_, i) => i));
</script>

<div class="grid h-full gap-6 p-6 md:grid-cols-[minmax(0,0.8fr)_minmax(0,1.6fr)]">
	<div class="flex flex-col items-start gap-3">
		<div class="text-lg font-bold">
			Rejoins la course sur <span class="gp-gold">{address}</span>
		</div>
		<div
			class="gp-display gp-gold text-6xl tracking-widest lg:text-8xl"
			role="img"
			aria-label="Code {joinCode.split('').join(' ')}"
		>
			{joinCode}
		</div>
		{#if qr}
			<div class="w-40 rounded-lg bg-white p-2 lg:w-52 [&_svg]:h-auto [&_svg]:w-full">
				<!-- eslint-disable-next-line svelte/no-at-html-tags -- SVG fabriqué par qr-code.ts -->
				{@html qr}
			</div>
		{/if}
		<div class="text-sm opacity-80">
			Ton prénom n'apparaît jamais au tableau : chacun reçoit un nom de course.
		</div>
	</div>

	<div class="flex min-h-0 flex-col gap-4">
		{#if format === 'teams'}
			<ul
				class="grid min-h-0 flex-1 list-none content-start gap-3 p-0 sm:grid-cols-2 xl:grid-cols-3"
			>
				{#each lanes as lane (lane)}
					<li class="rounded-lg bg-white/10 p-3">
						<h3 class="mb-2 flex items-center gap-2 font-sans">
							<SilkBadge index={lane} />
							<span class="text-base leading-tight font-bold">
								{laneLetter(lane)} · {laneName(format, lane, riders)}
							</span>
						</h3>
						<ul class="list-none space-y-1 p-0">
							{#each riders.filter((r) => r.teamIndex === lane) as rider (rider.raceName)}
								<li class="gp-pop truncate rounded bg-white/10 px-2 py-0.5">
									<span class="text-sm">{rider.raceName}</span>
								</li>
							{/each}
						</ul>
					</li>
				{/each}
			</ul>
		{:else}
			<ul class="grid list-none content-start gap-2 p-0 sm:grid-cols-2">
				{#each riders as rider (rider.raceName)}
					<li class="gp-pop flex items-center gap-2 rounded-lg bg-white/10 px-3 py-2 font-bold">
						<SilkBadge index={rider.teamIndex} />
						{laneLetter(rider.teamIndex)} · {rider.raceName}
					</li>
				{/each}
			</ul>
		{/if}

		<div class="mt-auto flex flex-wrap items-center gap-4">
			<div class="text-xl font-black" aria-live="polite">
				{riders.length} cavalier{riders.length > 1 ? 's' : ''} en selle
			</div>
			<Button
				size="lg"
				class="gp-button-gold"
				disabled={riders.length < MIN_RIDERS || starting}
				onclick={onStart}
			>
				Donner le départ
			</Button>
			{#if riders.length < MIN_RIDERS}
				<div class="text-sm opacity-80">Il faut au moins {MIN_RIDERS} cavaliers.</div>
			{/if}
		</div>
	</div>
</div>
