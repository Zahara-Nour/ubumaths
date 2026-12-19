<!--
	Rejoindre un Grand Prix (élève) : le code affiché au tableau, ou le QR code
	qui ouvre cette page code rempli (`?code=K7RX`). Adresse courte annoncée au
	tableau : chiph.re/grand-prix (phase 0 de la PR 3, 2026-12-10).
	Deux pages parentes : le tableau de bord (par défaut) et les jeux (`?depuis=jeux`).
-->
<script lang="ts">
	import { goto } from '$app/navigation';
	import { page } from '$app/state';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import Horse from '#lib/components/grand-prix/Horse.svelte';
	import '#lib/components/grand-prix/grand-prix.css';
	import { raceFailureMessage } from '#lib/grand-prix/display.ts';
	import { JOIN_CODE_LENGTH } from '#lib/grand-prix/rules.ts';

	// Variables
	let code = $state((page.url.searchParams.get('code') ?? '').toUpperCase().slice(0, 12));
	let submitting = $state(false);
	let failure = $state<string | null>(null);

	const isTeacher = $derived(page.data.profile?.role !== 'student');
	const fromGames = $derived(page.url.searchParams.get('depuis') === 'jeux');

	// Functions
	async function join(event: SubmitEvent) {
		event.preventDefault();
		if (submitting) return;
		submitting = true;
		failure = null;
		try {
			const response = await fetch('/api/grand-prix/join', {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({ code })
			});
			const body: unknown = await response.json().catch(() => null);
			if (!response.ok || !body || typeof body !== 'object' || !('raceId' in body)) {
				failure =
					response.status === 404
						? 'Code inconnu : vérifie le code affiché au tableau.'
						: raceFailureMessage(response.status, body, 'eleve');
				return;
			}
			await goto(`/grand-prix/${String(body.raceId)}`);
		} finally {
			submitting = false;
		}
	}
</script>

<svelte:head>
	<title>Rejoindre le Grand Prix — Chiphre</title>
</svelte:head>

<div class="mx-auto max-w-md space-y-4 p-4">
	{#if fromGames}
		<BackLink href="/games" label="Retour aux jeux" />
	{:else}
		<BackLink href="/dashboard" label="Retour au tableau de bord" />
	{/if}
	<div class="gp-scene space-y-5 rounded-2xl p-6 text-center">
		<div class="mx-auto w-44"><Horse index={1} /></div>
		<h1 class="gp-display text-3xl">Rejoindre la course</h1>
		{#if isTeacher}
			<p>
				Le Grand Prix se court depuis un compte élève : ton tableau est sur la page de la course.
			</p>
		{:else}
			<form class="space-y-4 text-left" onsubmit={join}>
				<div class="space-y-2">
					<Label for="grand-prix-code" class="text-white">Code affiché au tableau</Label>
					<Input
						id="grand-prix-code"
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
					class="gp-button-gold w-full"
					disabled={submitting || code.replace(/\s+/g, '').length !== JOIN_CODE_LENGTH}
				>
					Monter en selle
				</Button>
			</form>
			<div class="text-sm opacity-80">
				Tu reçois un nom de course au hasard : ton prénom n'apparaît jamais au tableau.
			</div>
		{/if}
	</div>
</div>
