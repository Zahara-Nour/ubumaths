<!--
	JournalContent — rendu d'un contenu du cahier de texte
	======================================================

	Contenu de séance ou de travail à faire, lu par un élève (page élève) ou par
	le lien public `/cahier/[token]`.

	Le cahier est écrit en ubumark (chantier cahier-ubumark) : rendu par
	`MarkdownRenderer`, jamais par `{@html}` — une balise tapée reste du texte.
	Vidéos de notre stockage seulement (`projectMediaOnly`) : les autres, YouTube
	compris, deviennent des liens (lecteurs anonymes du lien public).

	Plus de lecture HTML : les lignes écrites avant le chantier ont été
	converties le 2026-11-08 ; une balise est du texte.
-->
<script lang="ts">
	import MarkdownRenderer from '#lib/components/markdown/MarkdownRenderer.svelte';
	import type { InternalLinkReader } from '#lib/components/markdown/internal-link-context.ts';

	interface Props {
		/** Contenu tel qu'en base, en ubumark. */
		content: string | null | undefined;
		/** Qui lit : détermine où mènent les références. */
		links: InternalLinkReader;
		/**
		 * Encadrés d'activité `> [!cours]`… : vrai pour le texte de la séance,
		 * faux pour un travail à faire (décision de David du 2026-12-08).
		 */
		activityCallouts?: boolean;
	}

	// Encadrés d'activité (`> [!cours]`…) : texte de la séance seulement.
	// Pastilles de points : séance et travaux à faire (elles ne rendent rien ;
	// le serveur les retire déjà de ce qu'il envoie à l'élève et au lien public).
	const LESSON_PARSE_OPTIONS = { activityCallouts: true, curriculumPoints: true };
	const OTHER_PARSE_OPTIONS = { activityCallouts: false, curriculumPoints: true };

	let { content, links, activityCallouts = false }: Props = $props();
</script>

{#if content?.trim()}
	<MarkdownRenderer
		{content}
		internalLinks={links}
		projectMediaOnly
		parseOptions={activityCallouts ? LESSON_PARSE_OPTIONS : OTHER_PARSE_OPTIONS}
	/>
{/if}
