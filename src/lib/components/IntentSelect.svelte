<!--
	Menu « Intention » de l'éditeur de modèle (ADR 0057)
	====================================================

	Ce que le modèle fait vérifier : Application (aucune intention), Cours,
	Méthode, Démonstration, Algorithme. Une carte de cours a toujours une
	intention de cours : le menu se réduit à Cours et Méthode, Cours par défaut.
-->
<script lang="ts">
	import MySelect from '#lib/components/MySelect.svelte';
	import { Label } from '#lib/components/ui/label/index.ts';
	import {
		APPLICATION_LABEL,
		COURSE_INTENTS,
		TEMPLATE_INTENTS,
		TEMPLATE_INTENT_LABELS,
		intentLabel,
		isTemplateIntent,
		type TemplateIntent
	} from '#lib/questions/template-intent.ts';

	interface Props {
		/** Intention saisie, `null` pour une application */
		intent: TemplateIntent | null;
		/** Modèle de type carte de cours : Cours ou Méthode seulement */
		isCourseCard: boolean;
	}

	// Valeur du menu pour « Application » (aucune intention)
	const APPLICATION_VALUE = 'application';
	// Aide affichée sous le menu, selon le choix
	const HELP: Record<TemplateIntent | typeof APPLICATION_VALUE, string> = {
		application: 'Applique directement une propriété, une technique (automatisme).',
		course: 'Vérifie une connaissance ou la compréhension : définition, propriété.',
		method: 'Choisir la démarche sans faire le calcul.',
		proof: 'Une démonstration du programme.',
		algorithm: 'Lire, compléter ou écrire un algorithme (Python, Blockly).'
	};

	let { intent = $bindable(null), isCourseCard }: Props = $props();

	// Carte de cours : une intention hors cours s'affiche « Cours », sans toucher à la valeur saisie
	let displayed = $derived<TemplateIntent | null>(
		isCourseCard && !(intent && COURSE_INTENTS.includes(intent)) ? 'course' : intent
	);
	let items = $derived(
		isCourseCard
			? COURSE_INTENTS.map((i) => ({ value: i, label: TEMPLATE_INTENT_LABELS[i] }))
			: [
					{ value: APPLICATION_VALUE, label: APPLICATION_LABEL },
					...TEMPLATE_INTENTS.map((i) => ({ value: i, label: TEMPLATE_INTENT_LABELS[i] }))
				]
	);

	function handleChange(value: string) {
		intent = isTemplateIntent(value) ? value : null;
	}
</script>

<div class="space-y-2">
	<Label for="template-intent">Intention</Label>
	<MySelect
		id="template-intent"
		{items}
		value={displayed ?? APPLICATION_VALUE}
		onValueChange={handleChange}
		triggerAriaLabel={`Intention : ${intentLabel(displayed)}`}
		fitContent
	/>
	<p class="text-xs text-muted-foreground">{HELP[displayed ?? APPLICATION_VALUE]}</p>
</div>
