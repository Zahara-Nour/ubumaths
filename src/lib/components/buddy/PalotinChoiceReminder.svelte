<!--
	PalotinChoiceReminder
	=====================
	Bandeau du tableau de bord de l'élève : son Palotin a été tiré au hasard à la création du
	compte ; il l'invite à choisir le sien (quiz actuel) ou à garder celui-ci (×, retenu en
	base, ne revient plus). Chantier `palotin-par-defaut`, décisions de David du 2026-12-08.
-->

<script lang="ts">
	import { PALOTIN_INFO } from '#lib/config/buddy-quiz.ts';
	import { studentCache } from '#lib/stores/studentDashboardCache.svelte.ts';
	import BuddyAvatar from './BuddyAvatar.svelte';
	import PalotinQuiz from './PalotinQuiz.svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { X } from '@lucide/svelte';

	const DISMISS_URL = '/api/student/buddy/choice-reminder';

	let quizOpen = $state(false);
	/** Fermé sur cet écran, sans attendre la réponse du serveur */
	let dismissedHere = $state(false);

	const buddy = $derived(studentCache.getBuddySync());
	const visible = $derived(
		!!buddy &&
			buddy.chosen_at === null &&
			buddy.choice_reminder_dismissed_at === null &&
			!dismissedHere
	);

	function dismiss() {
		dismissedHere = true;
		// Une fermeture perdue (réseau) ramène le bandeau à la prochaine visite : sans gravité
		fetch(DISMISS_URL, { method: 'POST' }).catch(() => {});
	}
</script>

{#if visible && buddy}
	<div class="flex items-center gap-3 rounded-xl border bg-card p-3 shadow-sm">
		<BuddyAvatar palotin={buddy.palotin_type} expression="happy" size="sm" />
		<p class="flex-1 text-sm">
			Ton Palotin, c'est <strong>{PALOTIN_INFO[buddy.palotin_type].name}</strong>. Choisis celui qui
			te ressemble !
		</p>
		<Button size="sm" onclick={() => (quizOpen = true)}>Choisir</Button>
		<Button size="icon" variant="ghost" aria-label="Fermer le rappel" onclick={dismiss}>
			<X class="h-4 w-4" />
		</Button>
	</div>
{/if}

{#if quizOpen}
	<PalotinQuiz onComplete={() => (quizOpen = false)} onCancel={() => (quizOpen = false)} />
{/if}
