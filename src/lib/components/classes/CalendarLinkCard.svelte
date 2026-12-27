<!--
  Carte « Calendrier d'Apple » d'une classe de cours particuliers
  ==============================================================

  Le lien d'abonnement du professeur, le même pour toutes ses classes : montré une seule fois, à
  sa création. Le remplacer coupe l'ancien.
-->
<script lang="ts">
	import * as Card from '#lib/components/ui/card/index.ts';
	import * as Dialog from '#lib/components/ui/dialog/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { refreshPageData, submitAction } from '#lib/utils/form-action.ts';

	// ==========================================================================
	// TYPES
	// ==========================================================================

	interface Props {
		/** `null` : pas encore de lien ; `undefined` : lecture en échec. */
		link: { created_at: string; last_read_at: string | null } | null | undefined;
		/** Adresse complète, partagée par les cartes de toutes les classes : jamais un lien remplacé. */
		address: string;
	}

	// ==========================================================================
	// CONSTANTS
	// ==========================================================================

	const DATE_TIME = new Intl.DateTimeFormat('fr-FR', {
		timeZone: 'Europe/Paris',
		day: 'numeric',
		month: 'long',
		hour: '2-digit',
		minute: '2-digit'
	});

	// ==========================================================================
	// VARIABLES
	// ==========================================================================

	let { link, address = $bindable() }: Props = $props();

	const uid = $props.id();

	let busy = $state(false);
	let confirmOpen = $state(false);

	// ==========================================================================
	// FUNCTIONS
	// ==========================================================================

	async function replaceLink() {
		if (busy) return;
		busy = true;
		try {
			const outcome = await submitAction<{ address?: string }>(
				'?/replaceCalendarLink',
				new FormData()
			);
			if (!outcome.ok) {
				toaster.error(outcome.message);
				return;
			}
			address = outcome.data?.address ?? '';
			confirmOpen = false;
			await refreshPageData();
		} finally {
			busy = false;
		}
	}

	async function copy() {
		try {
			await navigator.clipboard.writeText(address);
			toaster.success('Lien copié');
		} catch {
			toaster.error('Copie impossible : sélectionnez le lien et copiez-le.');
		}
	}
</script>

<Card.Root>
	<Card.Header>
		<div class="flex flex-wrap items-start justify-between gap-3">
			<div class="space-y-1.5">
				<Card.Title>Calendrier d’Apple</Card.Title>
				<Card.Description>
					Un lien privé pour voir tous vos cours particuliers dans votre agenda, avec le nom de la
					classe.
				</Card.Description>
			</div>
			{#if link !== undefined}
				<Button
					variant="outline"
					disabled={busy}
					onclick={() => (link ? (confirmOpen = true) : replaceLink())}
				>
					{link ? 'Remplacer le lien' : 'Créer le lien'}
				</Button>
			{/if}
		</div>
	</Card.Header>
	<Card.Content class="space-y-4">
		{#if link === undefined}
			<p class="text-sm text-destructive">
				Le lien n’a pas pu être lu. Rechargez la page pour réessayer.
			</p>
		{:else if link}
			<p class="text-sm text-muted-foreground">
				Lien créé le {DATE_TIME.format(new Date(link.created_at))}.
				{link.last_read_at
					? `Lu par un agenda le ${DATE_TIME.format(new Date(link.last_read_at))}.`
					: 'Aucun agenda ne l’a encore lu.'}
			</p>
		{/if}
		{#if address}
			<div class="space-y-2">
				<Label for="{uid}-address">Lien d’abonnement</Label>
				<div class="flex gap-2">
					<!-- `data-secret` : masqué sur l’image d’un signalement -->
					<Input id="{uid}-address" readonly data-secret value={address} />
					<Button onclick={copy}>Copier</Button>
				</div>
				<p class="text-sm text-muted-foreground">
					Copiez-le maintenant : il ne sera plus affiché. Quiconque l’a peut lire vos cours.
				</p>
				<p class="text-sm text-muted-foreground">
					Dans Calendrier, sur iPhone : Calendriers, puis Ajouter, puis Ajouter un calendrier avec
					abonnement. Sur Mac : Fichier, puis Nouvel abonnement à un calendrier ; choisissez
					l’emplacement iCloud pour le voir aussi sur l’iPhone, et l’actualisation la plus
					fréquente. Un cours modifié peut mettre un moment à changer dans l’agenda.
				</p>
			</div>
		{/if}
	</Card.Content>
</Card.Root>

<Dialog.Root bind:open={confirmOpen}>
	<Dialog.Content class="max-w-lg">
		<Dialog.Header>
			<Dialog.Title>Remplacer le lien ?</Dialog.Title>
			<Dialog.Description>
				L’ancien lien cessera de marcher. Dans Calendrier, supprimez l’ancien abonnement, puis
				ajoutez le nouveau : sinon les cours y seront en double.
			</Dialog.Description>
		</Dialog.Header>
		<Dialog.Footer>
			<Button variant="outline" onclick={() => (confirmOpen = false)}>Fermer</Button>
			<Button disabled={busy} onclick={replaceLink}>Remplacer</Button>
		</Dialog.Footer>
	</Dialog.Content>
</Dialog.Root>
