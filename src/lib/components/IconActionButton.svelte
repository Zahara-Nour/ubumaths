<!--
	IconActionButton — un bouton d'action en icône seule, son nom et sa
	description en infobulle (barre d'actions de « Ma série », 2026-12-09).

	- Le nom est l'`aria-label` du bouton ; la description, lue aussi par les
	  lecteurs d'écran (`aria-describedby`), complète l'infobulle.
	- Indisponible : le bouton reste focalisable (`aria-disabled`, pas
	  `disabled`) et l'infobulle dit pourquoi. L'infobulle s'accroche à une
	  enveloppe : un bouton indisponible ne reçoit plus le survol.
	- Porte son propre `Tooltip.Provider` (E66 : la page n'a pas à en fournir un).
-->
<script lang="ts">
	import type { LucideIcon } from '@lucide/svelte';
	import { Button, type ButtonVariant } from '#lib/components/ui/button/index.ts';
	import * as Tooltip from '#lib/components/ui/tooltip/index.ts';

	interface Props {
		/** Nom du bouton : `aria-label` et titre de l'infobulle */
		label: string;
		/** Ce que fait le bouton, sous le nom dans l'infobulle */
		description?: string;
		icon: LucideIcon;
		onclick: () => void;
		variant?: ButtonVariant;
		/** Pourquoi le bouton est indisponible ; `null` quand il l'est */
		disabledReason?: string | null;
	}

	let {
		label,
		description,
		icon: Icon,
		onclick,
		variant = 'ghost',
		disabledReason = null
	}: Props = $props();

	const uid = $props.id();
	const descriptionId = `${uid}-description`;

	let disabled = $derived(disabledReason !== null);
	let detail = $derived(disabledReason ?? description);

	function handleClick() {
		if (disabled) return;
		onclick();
	}
</script>

<Tooltip.Provider delayDuration={200}>
	<Tooltip.Root>
		<Tooltip.Trigger>
			{#snippet child({ props })}
				<span {...props as Record<string, unknown>} class="inline-flex">
					<Button
						size="icon"
						{variant}
						aria-label={label}
						aria-describedby={detail ? descriptionId : undefined}
						aria-disabled={disabled ? 'true' : undefined}
						onclick={handleClick}
					>
						<Icon class="size-5" aria-hidden="true" />
					</Button>
				</span>
			{/snippet}
		</Tooltip.Trigger>
		<Tooltip.Content side="bottom" sideOffset={6}>
			<p class="font-semibold">{label}</p>
			{#if detail}
				<p class="opacity-80">{detail}</p>
			{/if}
		</Tooltip.Content>
	</Tooltip.Root>
</Tooltip.Provider>
{#if detail}
	<span id={descriptionId} class="sr-only">{detail}</span>
{/if}
