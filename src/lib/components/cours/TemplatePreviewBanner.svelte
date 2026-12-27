<!--
	Bandeau des pages d'aperçu d'un modèle de chapitre : le professeur ne doit pas croire qu'il
	est sur la page d'une classe, ni que ce qu'il coche est enregistré.
-->
<script lang="ts">
	import { Eye } from '@lucide/svelte';
</script>

<div
	class="mb-6 flex items-start gap-2 rounded-lg border border-dashed bg-muted/40 px-3 py-2 text-sm text-muted-foreground"
	role="note"
>
	<Eye class="mt-0.5 h-4 w-4 shrink-0" aria-hidden="true" />
	<p>Aperçu : ce que verra un élève d'une classe liée à ce modèle. Rien n'est enregistré.</p>
</div>
