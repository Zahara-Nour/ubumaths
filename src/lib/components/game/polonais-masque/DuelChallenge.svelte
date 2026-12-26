<!--
@component
Cache-cache : « Défier un camarade » (lot 3c, docs/archive/wip/qui-est-ce-progress.md).
Un élève d'une école crée l'invitation (ou retrouve la sienne) avec le pack choisi au-dessus
(« Choisis tes cartes », lot 4c) et part sur la page du duel.
Sans consentement parental, le bouton est grisé avec le message (D24). Un visiteur est invité
à se connecter ; un prof, un admin ou un élève sans école ne voient rien.
-->
<script lang="ts">
	import { goto } from '$app/navigation';
	import { Button } from '#lib/components/ui/button/index.ts';
	import {
		DEFAULT_PACK,
		isDuelPackId,
		type DuelPackId
	} from '#lib/games/polonais-masque/pack-id.ts';
	import { PACKS } from '#lib/games/polonais-masque/packs.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { duelPath, GAME_PATH } from '#lib/games/polonais-masque/paths.ts';

	interface Props {
		/** null : visiteur sans compte */
		player: { role: string; hasSchool: boolean; canPlay: boolean } | null;
		/** Le pack choisi dans « Choisis tes cartes » (D29), s'il se joue en duel */
		pack?: DuelPackId;
		/** Navigation (injectée par les tests) */
		navigate?: (href: string) => unknown;
	}

	let { player, pack = DEFAULT_PACK, navigate = goto }: Props = $props();

	const CONSENT = 'Consentement parental requis pour jouer aux jeux. Voir avec l’enseignant.';
	const UNAVAILABLE = 'Le serveur ne répond pas. Réessaie dans un instant.';
	const LOGIN = `/auth/login?redirectTo=${encodeURIComponent(GAME_PATH)}`;

	let sending = $state(false);

	async function challenge() {
		if (sending || !player?.canPlay) return;
		sending = true;
		try {
			const response = await fetch('/api/games/polonais-masque/duel', {
				method: 'POST',
				headers: { 'content-type': 'application/json' },
				body: JSON.stringify({ pack })
			});
			const body = (await response.json().catch(() => ({}))) as {
				duelId?: unknown;
				existing?: unknown;
				pack?: unknown;
				error?: unknown;
			};
			if (response.ok && typeof body.duelId === 'string') {
				// Une invitation à la fois (D13) : celle retrouvée garde son pack, on le dit
				if (body.existing === true && isDuelPackId(body.pack) && body.pack !== pack) {
					toaster.info(`Tu as déjà un défi ouvert, avec ${PACKS[body.pack].title.toLowerCase()}.`);
				}
				await navigate(duelPath(body.duelId));
				return;
			}
			toaster.error(typeof body.error === 'string' ? body.error : UNAVAILABLE);
		} catch {
			toaster.error(UNAVAILABLE);
		} finally {
			sending = false;
		}
	}
</script>

{#if player === null}
	<p class="text-sm">
		<a class="inline-block py-2 text-primary underline-offset-4 hover:underline" href={LOGIN}
			>Connecte-toi pour défier un camarade</a
		>
	</p>
{:else if player.role === 'student' && player.hasSchool}
	<div class="space-y-1">
		<!-- D24 : grisé mais atteignable, pour que la raison soit lue -->
		<Button
			variant="outline"
			onclick={challenge}
			disabled={sending}
			aria-disabled={!player.canPlay}
			aria-describedby={player.canPlay ? undefined : 'defi-consentement'}>Défier un camarade</Button
		>
		{#if !player.canPlay}
			<p id="defi-consentement" class="text-sm text-muted-foreground">{CONSENT}</p>
		{/if}
	</div>
{/if}
