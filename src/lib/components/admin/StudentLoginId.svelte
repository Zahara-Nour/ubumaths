<!--
	« Créer un identifiant », sur la fiche (chantier `identifiant-cours-particulier`)
	================================================================================

	Pour un élève déjà en cours particulier qui se connecte encore par sa seule adresse. Ensuite il
	utilise au choix son adresse ou l'identifiant ; le parent et lui sont prévenus.
-->
<script lang="ts">
	import { z } from 'zod';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { Loader2 } from '@lucide/svelte';

	let { studentId, oncreated }: { studentId: string; oncreated: (loginId: string) => void } =
		$props();

	// Constantes

	const FAILED = 'L’identifiant n’a pas pu être créé.';
	const answerSchema = z.object({
		loginId: z.string(),
		/** null : rien à envoyer (aucun parent connu, ou aucune adresse d'élève). */
		parentInformed: z.boolean().nullable(),
		studentInformed: z.boolean().nullable()
	});

	// Variables

	let isBusy = $state(false);

	// Functions

	async function create() {
		if (isBusy) return;
		isBusy = true;
		try {
			const response = await fetch(`/api/admin/users/${studentId}/login-id`, { method: 'POST' });
			const body: unknown = await response.json().catch(() => null);
			if (!response.ok) {
				const message = z.object({ message: z.string() }).safeParse(body);
				toaster.error(message.success ? message.data.message : FAILED);
				return;
			}
			const answer = answerSchema.parse(body);
			toaster.success(`Identifiant créé : ${answer.loginId}`);
			const missed = [
				...(answer.parentInformed === false ? ['le parent'] : []),
				...(answer.studentInformed === false ? ['l’élève'] : [])
			];
			if (missed.length > 0) {
				toaster.error(`Le courriel n’est pas parti : prévenir ${missed.join(' et ')}.`);
			}
			oncreated(answer.loginId);
		} catch {
			toaster.error(FAILED);
		} finally {
			isBusy = false;
		}
	}
</script>

<div class="space-y-2">
	<p class="text-sm font-medium text-muted-foreground">Identifiant</p>
	<p class="text-sm text-muted-foreground">
		Pas encore d’identifiant : l’élève se connecte avec son adresse. Avec un identifiant, il aura le
		choix ; le parent et lui le recevront par courriel.
	</p>
	<Button variant="outline" size="sm" onclick={create} disabled={isBusy}>
		{#if isBusy}
			<Loader2 class="mr-2 h-4 w-4 animate-spin" aria-hidden="true" />
		{/if}
		Créer un identifiant
	</Button>
</div>
