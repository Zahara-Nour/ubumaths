<!--
@component
Tableau de fin de bataille. Victoire : le Czar vaincu, temps et coups portés.
Défaite : jamais un écran d'échec, ce qui manquait (« Il ne restait que 14 PV
sur 130 ! ») ; le Czar lève son sablier vide (ADR 0056, point 5). Puis le retour
sur les questions difficiles, ou une nouvelle bataille.
-->
<script lang="ts">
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
	}

	let {
		result,
		hp,
		maxHp,
		elapsedSeconds,
		fighterCount,
		newBattleHref,
		onHardest,
		onAllQuestions
	}: Props = $props();

	const victory = $derived(result === 'victory');
</script>

<div
	class="grid h-full items-center gap-[3%] overflow-y-auto p-[4%] md:grid-cols-[minmax(0,1fr)_minmax(0,1.1fr)] {victory
		? 'cz-snowfield bg-[radial-gradient(circle_at_30%_40%,#ffffff,#d8edf6_70%)]'
		: 'bg-[linear-gradient(#4b6b80,#9fb9c8)] text-white'}"
>
	<div class="flex h-48 min-h-0 items-end justify-center md:h-full">
		<CzarFigure mood={victory ? 'beaten' : 'proud'} />
	</div>
	<div class="space-y-3">
		<h2 class="cz-display text-[clamp(30px,5vw,64px)]">
			{victory ? 'Victoire !' : 'Le sablier est vide'}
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
			<Button size="lg" class="cz-button-red" onclick={onHardest}>
				Revenir sur les questions difficiles
			</Button>
			<Button size="lg" class="bg-white text-slate-900 hover:bg-white/90" onclick={onAllQuestions}>
				Toutes les questions
			</Button>
			<Button size="lg" class="bg-white text-slate-900 hover:bg-white/90" href={newBattleHref}>
				Nouvelle bataille
			</Button>
		</div>
	</div>
</div>
