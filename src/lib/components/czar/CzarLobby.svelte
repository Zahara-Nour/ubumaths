<!--
@component
Tableau de la bataille, avant le départ : adresse, code et QR code pour
rejoindre, un bouclier par élève inscrit (jamais un nom : Q1 de la PR 3), PV
que le Czar aura, départ. Un inscrit suffit (règle du serveur).
-->
<script lang="ts">
	import { Button } from '#lib/components/ui/button/index.ts';
	import { canonicalUrl } from '#lib/seo/site.ts';
	import { encodeQr, qrSvg } from '#lib/qr/qr-code.ts';
	import { fightersLabel, plannedHp } from '#lib/czar/display.ts';
	import CzarShield from './CzarShield.svelte';

	interface Props {
		joinCode: string;
		fighterCount: number;
		hitsPerStudent: number;
		starting: boolean;
		onStart: () => void;
	}

	let { joinCode, fighterCount, hitsPerStudent, starting, onStart }: Props = $props();

	const joinUrl = $derived(canonicalUrl(`/czar?code=${joinCode}`));
	const address = $derived(canonicalUrl('/czar').replace(/^https?:\/\//, ''));
	// QR fabriqué ici, à partir de notre propre adresse : rien de l'utilisateur
	const qr = $derived.by(() => {
		const matrix = encodeQr(joinUrl);
		return matrix ? qrSvg(matrix, 'QR code pour rejoindre la bataille') : null;
	});
	const shields = $derived(Array.from({ length: fighterCount }, (_, i) => i));
</script>

<div class="grid h-full gap-6 overflow-y-auto p-6 md:grid-cols-[minmax(0,0.85fr)_minmax(0,1.5fr)]">
	<div class="flex flex-col items-start gap-3">
		<div class="text-lg font-bold">
			Rejoins la bataille sur <span class="text-[var(--cz-gold)]">{address}</span>
		</div>
		<div
			class="cz-display text-6xl tracking-widest lg:text-8xl"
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
			Toute la classe affronte le Czar ensemble. Aucun prénom n'apparaît au tableau.
		</div>
	</div>

	<div class="flex min-h-0 flex-col gap-4">
		<ul
			class="grid min-h-0 flex-1 list-none content-start gap-2 p-0"
			style="grid-template-columns: repeat(auto-fill, minmax(2.5rem, 1fr))"
			aria-hidden="true"
		>
			{#each shields as i (i)}
				<li class="cz-pop text-[var(--cz-ice)]"><CzarShield class="w-full" /></li>
			{/each}
		</ul>

		<div class="mt-auto flex flex-wrap items-center gap-x-5 gap-y-3">
			<div aria-live="polite">
				<div class="text-xl font-black">{fightersLabel(fighterCount)}</div>
				<div class="text-sm opacity-80">
					Le Czar aura {plannedHp(fighterCount, hitsPerStudent)} PV ({fighterCount} × {hitsPerStudent})
				</div>
			</div>
			<Button
				size="lg"
				class="cz-button-red ml-auto"
				disabled={fighterCount < 1 || starting}
				onclick={onStart}
			>
				Lancer la bataille
			</Button>
		</div>
	</div>
</div>
