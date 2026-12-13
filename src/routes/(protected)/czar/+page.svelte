<!--
	Rejoindre la bataille contre le Czar (élève) : le code affiché au tableau, ou
	le QR code qui ouvre cette page code rempli (`?code=K7RX`). Adresse courte
	annoncée au tableau : chiph.re/czar (ADR 0056). Page parente : le tableau de
	bord (Q1 de la PR 4 : rien sur la page « Jeux »).
-->
<script lang="ts">
	import { goto } from '$app/navigation';
	import { page } from '$app/state';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import CzarShield from '#lib/components/czar/CzarShield.svelte';
	import '#lib/components/czar/czar.css';
	import { czarFailureMessage } from '#lib/czar/display.ts';
	import { JOIN_CODE_LENGTH } from '#lib/czar/rules.ts';

	// Variables
	let code = $state((page.url.searchParams.get('code') ?? '').toUpperCase().slice(0, 12));
	let submitting = $state(false);
	let failure = $state<string | null>(null);

	const isTeacher = $derived(page.data.profile?.role !== 'student');

	// Functions
	async function join(event: SubmitEvent) {
		event.preventDefault();
		if (submitting) return;
		submitting = true;
		failure = null;
		try {
			const response = await fetch('/api/czar/join', {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({ code })
			});
			const body: unknown = await response.json().catch(() => null);
			if (!response.ok || !body || typeof body !== 'object' || !('battleId' in body)) {
				failure =
					response.status === 404
						? 'Code inconnu : vérifie le code affiché au tableau.'
						: czarFailureMessage(response.status, body, 'eleve');
				return;
			}
			await goto(`/czar/${String(body.battleId)}`);
		} catch {
			failure = czarFailureMessage(0, null, 'eleve');
		} finally {
			submitting = false;
		}
	}
</script>

<svelte:head>
	<title>Rejoindre la bataille — Chiphre</title>
</svelte:head>

<div class="mx-auto max-w-md space-y-4 p-4">
	<BackLink href="/dashboard" label="Retour au tableau de bord" />
	<div class="cz-scene space-y-5 rounded-2xl p-6 text-center">
		<div class="mx-auto w-24 text-[var(--cz-ice)]"><CzarShield class="w-full" /></div>
		<h1 class="cz-display text-3xl">Rejoindre la bataille</h1>
		{#if isTeacher}
			<p>
				La bataille se joue depuis un compte élève : ton tableau est sur la page de la bataille.
			</p>
		{:else}
			<form class="space-y-4 text-left" onsubmit={join}>
				<div class="space-y-2">
					<Label for="czar-code" class="text-white">Code donné par ton prof</Label>
					<Input
						id="czar-code"
						bind:value={code}
						maxlength={12}
						autocomplete="off"
						autocapitalize="characters"
						spellcheck={false}
						class="h-14 bg-white text-center text-3xl font-black tracking-[0.3em] text-slate-900 uppercase"
					/>
				</div>
				{#if failure}
					<p role="alert" class="rounded-md bg-white/90 p-2 text-sm font-semibold text-red-700">
						{failure}
					</p>
				{/if}
				<Button
					type="submit"
					size="lg"
					class="cz-button-red w-full"
					disabled={submitting || code.replace(/\s+/g, '').length !== JOIN_CODE_LENGTH}
				>
					Rejoindre
				</Button>
			</form>
			<div class="text-sm opacity-80">
				Toute la classe affronte le Czar ensemble. Ton prénom n'apparaît jamais au tableau.
			</div>
		{/if}
	</div>
</div>
