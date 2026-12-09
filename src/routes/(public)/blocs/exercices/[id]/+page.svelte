<!--
  /blocs/exercices/[id] — un exercice Blocs, côté élève (journal `blockly-playground`, PR 2c) :
  « Lancer » dans le navigateur, « Vérifier » sur le serveur (la solution et les cas cachés n'en
  sortent pas). Rien n'est enregistré : le programme en cours reste dans le navigateur, par
  exercice.
-->
<script lang="ts">
	import { Pencil } from '@lucide/svelte';
	import SeoHead from '#lib/seo/SeoHead.svelte';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import ExerciceBlocsEleve from '#lib/components/blockly/ExerciceBlocsEleve.svelte';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { LIBELLES_NIVEAUX } from '#lib/shared/blockly/exercices/formulaire.ts';
	import type { VerdictExercice } from '#lib/shared/blockly/exercices/verification.ts';

	let { data } = $props();

	const exercice = $derived(data.exercice);

	function estObjet(valeur: unknown): valeur is Record<string, unknown> {
		return typeof valeur === 'object' && valeur !== null;
	}

	/** Forme du verdict, vérifiée avant l'affichage (réponse d'une autre version du serveur). */
	function estVerdict(valeur: unknown): valeur is VerdictExercice {
		if (!estObjet(valeur) || typeof valeur.reussi !== 'boolean') return false;
		if (valeur.etape === 'programme' || valeur.etape === 'figes') {
			return typeof valeur.message === 'string';
		}
		if (valeur.etape === 'exigences') {
			return Array.isArray(valeur.messages) && valeur.messages.every((m) => typeof m === 'string');
		}
		return valeur.etape === 'cas' && Array.isArray(valeur.cas) && valeur.cas.every(estObjet);
	}

	async function verifier(programme: Record<string, unknown>): Promise<VerdictExercice> {
		const reponse = await fetch(`/api/blockly-exercises/${exercice.id}/verifier`, {
			method: 'POST',
			headers: { 'Content-Type': 'application/json' },
			body: JSON.stringify({ programme })
		});
		if (reponse.status === 429) {
			throw new Error(
				'Beaucoup de vérifications d’un coup : attends une minute avant de réessayer.'
			);
		}
		if (reponse.status === 413) throw new Error('Ton programme est trop gros pour être vérifié.');
		const lu: unknown = await reponse.json().catch(() => null);
		if (!reponse.ok || !estObjet(lu) || !estVerdict(lu.verdict)) {
			throw new Error('La vérification n’a pas pu se faire. Réessaie dans un moment.');
		}
		return lu.verdict;
	}
</script>

<SeoHead
	title={`${exercice.title} : exercice Blocs | Chiphre`}
	description="Exercice de programmation avec des blocs, vérifié tout de suite."
/>

<div class="mx-auto flex w-full max-w-7xl flex-col gap-4 px-4 py-6">
	<div class="flex flex-col gap-2">
		<BackLink href="/blocs/exercices" label="Retour aux exercices Blocs" />
		<div class="flex flex-wrap items-center gap-2">
			<h1 class="text-2xl font-bold">{exercice.title}</h1>
			<Badge variant="outline">{LIBELLES_NIVEAUX[exercice.level]}</Badge>
			{#if !exercice.is_public}
				<Badge variant="secondary">Privé</Badge>
			{/if}
			{#if data.auteur}
				<Button variant="outline" size="sm" href="/blocs/exercices/{exercice.id}/modifier">
					<Pencil class="size-4" aria-hidden="true" /> Modifier
				</Button>
			{/if}
		</div>
	</div>

	<!-- Exercice modifié par le prof : nouvelle clé, l'élève repart du nouveau départ -->
	{#key `${exercice.id}:${exercice.updated_at}`}
		<ExerciceBlocsEleve
			consigne={exercice.instructions}
			configuration={exercice.configuration}
			depart={exercice.starter}
			cleSauvegarde={`chiphre:blocs:exercice:${exercice.id}:${exercice.updated_at}`}
			{verifier}
		/>
	{/key}
</div>
