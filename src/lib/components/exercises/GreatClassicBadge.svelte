<!--
	GreatClassicBadge
	=================
	Mention « Grand classique » montrée à l'élève sur un exercice qui porte ce tag
	(`isGreatClassic`). Rien à voir avec le format « Classique ».
-->

<script lang="ts">
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { Landmark } from '@lucide/svelte';
</script>

<Badge variant="secondary" class="font-normal"><Landmark />Grand classique</Badge>
