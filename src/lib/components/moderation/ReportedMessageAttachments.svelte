<!--
	ReportedMessageAttachments
	==========================

	Pièces jointes du message du chat signalé, montrées au modérateur comme le
	destinataire les voyait : nom et taille, ouverture au clic (écart L143). Le lien
	passe par le serveur, qui vérifie le rôle et le signalement avant de signer
	(bucket privé). Message signalé seulement, jamais les messages de contexte
	(décision de David du 2026-12-05).

	Props :
		- messageId : identifiant du message signalé
		- attachments : pièces jointes rendues par l'API de contexte
-->
<script lang="ts">
	import { Download } from '@lucide/svelte';

	interface Attachment {
		id: string;
		file_name: string;
		file_size: number;
	}

	interface Props {
		messageId: string;
		attachments: Attachment[];
	}

	let { messageId, attachments }: Props = $props();
</script>

{#if attachments.length > 0}
	<ul class="mt-2 space-y-1" aria-label="Pièces jointes du message signalé">
		{#each attachments as attachment (attachment.id)}
			<li>
				<a
					href="/api/moderation/messages/{messageId}/attachments/{attachment.id}"
					target="_blank"
					rel="noopener noreferrer"
					class="flex w-full items-center gap-2 rounded border border-border bg-background/50 p-2 text-sm hover:bg-background"
				>
					<Download class="h-4 w-4 shrink-0" aria-hidden="true" />
					<span class="truncate">{attachment.file_name}</span>
					<span class="text-xs text-muted-foreground">
						({Math.round(attachment.file_size / 1024)} Ko)
					</span>
				</a>
			</li>
		{/each}
	</ul>
{/if}
