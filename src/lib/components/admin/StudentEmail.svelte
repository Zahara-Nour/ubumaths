<!--
	Adresse personnelle d'un élève, sur sa fiche (chantier `parcours-inscription`, S4)
	==================================================================================

	Le prof l'ajoute ou la change ; un courriel de confirmation part à cette adresse. Avant le
	clic de l'élève, rien ne change. Compte à identifiant : elle s'ajoute à l'identifiant et peut
	être retirée. Compte à vraie adresse : elle remplacera celle du compte.
-->
<script lang="ts">
	import { onMount } from 'svelte';
	import { z } from 'zod';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { Loader2 } from '@lucide/svelte';

	let { studentId, hasLoginId }: { studentId: string; hasLoginId: boolean } = $props();

	const stateSchema = z.object({
		email: z.string().nullable(),
		pendingEmail: z.string().nullable(),
		pendingExpiresAt: z.string().nullable(),
		pendingSentAt: z.string().nullable(),
		pendingTaken: z.boolean(),
		pendingBlocked: z.boolean(),
		emailSent: z.boolean().optional()
	});
	type EmailState = z.infer<typeof stateSchema>;

	const FAILED = 'L’adresse n’a pas pu être enregistrée.';

	let current = $state<EmailState | null>(null);
	let loadFailed = $state(false);
	let isBusy = $state(false);
	let isEditing = $state(false);
	let draft = $state('');

	const isExpired = $derived(
		!!current?.pendingExpiresAt && new Date(current.pendingExpiresAt).getTime() < Date.now()
	);

	/** Rend le nouvel état, ou `null` après avoir dit l'échec. */
	async function call(
		method: 'GET' | 'POST' | 'DELETE',
		email?: string,
		query = ''
	): Promise<EmailState | null> {
		try {
			const response = await fetch(`/api/admin/users/${studentId}/email${query}`, {
				method,
				...(email === undefined
					? {}
					: { headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ email }) })
			});
			const body: unknown = await response.json().catch(() => null);
			if (!response.ok) {
				const message = z.object({ message: z.string() }).safeParse(body);
				if (method !== 'GET') toaster.error(message.success ? message.data.message : FAILED);
				return null;
			}
			return stateSchema.parse(body);
		} catch {
			if (method !== 'GET') toaster.error(FAILED);
			return null;
		}
	}

	async function load() {
		loadFailed = false;
		current = await call('GET');
		loadFailed = current === null;
	}

	async function send(email: string) {
		if (isBusy) return;
		isBusy = true;
		const next = await call('POST', email);
		isBusy = false;
		if (!next) return;
		current = next;
		isEditing = false;
		draft = '';
		if (next.emailSent) toaster.success('Courriel de confirmation envoyé');
		else toaster.error('Adresse enregistrée, mais le courriel n’est pas parti : le renvoyer.');
	}

	async function remove(pendingOnly: boolean) {
		if (isBusy) return;
		isBusy = true;
		const next = await call('DELETE', undefined, pendingOnly ? '?pending=1' : '');
		isBusy = false;
		if (!next) return;
		current = next;
		toaster.success(pendingOnly ? 'Demande annulée' : 'Adresse retirée');
	}

	function submit(event: SubmitEvent) {
		event.preventDefault();
		const email = draft.trim();
		if (email) void send(email);
	}

	onMount(load);
</script>

<div class="space-y-2">
	<Label for="student-email" class="text-sm font-medium text-muted-foreground">
		{hasLoginId ? 'Adresse de l’élève' : 'Changer l’adresse de l’élève'}
	</Label>

	{#if loadFailed}
		<p class="text-sm text-muted-foreground">
			Adresse illisible.
			<Button variant="link" size="sm" class="h-auto p-0" onclick={load}>Réessayer</Button>
		</p>
	{:else if !current}
		<Loader2 class="h-4 w-4 animate-spin text-muted-foreground" aria-label="Chargement" />
	{:else}
		{#if current.email}
			<div class="flex flex-wrap items-center gap-2">
				<p class="text-base break-all">{current.email}</p>
				<Button variant="ghost" size="sm" onclick={() => remove(false)} disabled={isBusy}
					>Retirer</Button
				>
			</div>
		{/if}

		{#if current.pendingEmail}
			{@const pendingEmail = current.pendingEmail}
			<div class="space-y-1">
				<p class="text-base break-all text-muted-foreground">{pendingEmail}</p>
				<p class="text-sm text-muted-foreground">
					{#if current.pendingTaken}
						Cette adresse sert déjà à un autre compte, ou à un parent de l’élève : elle ne peut pas
						être utilisée.
					{:else if current.pendingBlocked}
						5 identifiants faux : le lien ne marche plus. Vérifier l’adresse, puis renvoyer.
					{:else if !current.pendingSentAt}
						Le courriel de confirmation n’est pas parti.
					{:else if isExpired}
						Jamais confirmée : le lien a expiré.
					{:else}
						En attente du clic de l’élève. D’ici là, rien ne change.
					{/if}
				</p>
				<div class="flex flex-wrap gap-2">
					<Button variant="outline" size="sm" onclick={() => send(pendingEmail)} disabled={isBusy}>
						Renvoyer
					</Button>
					<Button variant="ghost" size="sm" onclick={() => remove(true)} disabled={isBusy}
						>Annuler</Button
					>
				</div>
			</div>
		{/if}

		{#if isEditing}
			<form class="space-y-2" onsubmit={submit}>
				<Input
					id="student-email"
					type="email"
					autocomplete="off"
					maxlength={254}
					required
					bind:value={draft}
				/>
				<p class="text-sm text-muted-foreground">
					Un courriel de confirmation part à cette adresse.
					{hasLoginId
						? 'Ensuite, l’élève se connecte avec elle ou avec son identifiant.'
						: 'Ensuite, elle remplace celle du compte.'}
				</p>
				<div class="flex gap-2">
					<Button type="submit" size="sm" disabled={isBusy}>
						{#if isBusy}
							<Loader2 class="mr-2 h-4 w-4 animate-spin" aria-hidden="true" />
						{/if}
						Envoyer
					</Button>
					<Button
						type="button"
						variant="outline"
						size="sm"
						onclick={() => (isEditing = false)}
						disabled={isBusy}
					>
						Fermer
					</Button>
				</div>
			</form>
		{:else}
			<Button variant="outline" size="sm" onclick={() => (isEditing = true)}>
				{current.email || current.pendingEmail || !hasLoginId ? 'Changer' : 'Ajouter une adresse'}
			</Button>
		{/if}
	{/if}
</div>
