/**
 * Écart L143 — le signalement montre les pièces jointes du message signalé
 * =========================================================================
 *
 * Le destinataire d'un message du chat voyait ses pièces jointes (nom, taille, ouverture
 * au clic) ; la fenêtre du signalement ne les montrait pas : le prof jugeait le texte
 * sans l'image ou le fichier joints.
 *
 * Décision de David (2026-12-05, accès (a)) : le modérateur ouvre les pièces jointes du
 * MESSAGE SIGNALÉ seulement, jamais celles des messages de contexte. L'ouverture passe
 * par le serveur (`/api/moderation/messages/[id]/attachments/[attachmentId]`), qui
 * vérifie le rôle et le signalement avant de signer.
 *
 * Chemin réel : `ReviewReportDialog` ouvert, réseau simulé (lecture du contexte).
 */
import { afterEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import ReviewReportDialog, { type ReportData } from '../ReviewReportDialog.svelte';

// ============================================================================
// CONSTANTES
// ============================================================================

const CONTEXTE = '/context';

// ============================================================================
// FUNCTIONS
// ============================================================================

function signalement(): ReportData {
	return {
		report_id: crypto.randomUUID(),
		message_id: crypto.randomUUID(),
		message_content: null,
		message_plain_text: 'zz-signale',
		message_created_at: '2026-12-05T10:00:00.000Z',
		sender_id: crypto.randomUUID(),
		sender_firstname: 'Auteur',
		sender_lastname: 'Fictif',
		conversation_name: 'zz-groupe',
		reported_by: crypto.randomUUID(),
		reporter_firstname: 'Lecteur',
		reporter_lastname: 'Fictif',
		reason: 'inappropriate',
		details: null,
		status: 'pending',
		created_at: '2026-12-05T10:05:00.000Z'
	};
}

function message(id: string, texte: string, signale: boolean): Record<string, unknown> {
	return {
		id,
		conversation_id: crypto.randomUUID(),
		sender_id: crypto.randomUUID(),
		sender_firstname: 'Auteur',
		sender_lastname: 'Fictif',
		sender_avatar_url: null,
		content: null,
		plain_text: texte,
		created_at: signale ? '2026-12-05T10:00:00.000Z' : '2026-12-05T09:59:00.000Z',
		is_reported_message: signale
	};
}

/** Réseau simulé : la lecture du contexte rend `corps`. */
function reseau(corps: Record<string, unknown>): void {
	vi.stubGlobal(
		'fetch',
		vi.fn(async (adresse: RequestInfo | URL) =>
			String(adresse).includes(CONTEXTE)
				? Response.json(corps)
				: new Response('inattendu', { status: 500 })
		)
	);
}

async function zoneDuMessage(report: ReportData): Promise<HTMLElement> {
	await render(ReviewReportDialog, { props: { open: true, report } });
	await expect.poll(() => document.querySelector('[role="dialog"] .max-h-64')).not.toBeNull();
	const zone = document.querySelector<HTMLElement>('[role="dialog"] .max-h-64');
	if (!zone) throw new Error('zone du message absente');
	await expect.poll(() => zone.textContent).not.toContain('Chargement du contexte');
	return zone;
}

afterEach(() => {
	vi.unstubAllGlobals();
	document.body.innerHTML = '';
});

// ============================================================================
// TESTS
// ============================================================================

describe('signalement : pièces jointes du message signalé (écart L143)', () => {
	it('chaque pièce jointe du message signalé s’ouvre par le serveur, sous ce message seulement', async () => {
		const report = signalement();
		const pieceId = crypto.randomUUID();
		reseau({
			messages: [
				message(crypto.randomUUID(), 'zz-avant', false),
				message(report.message_id, 'zz-signale', true)
			],
			reported_attachments: [
				{ id: pieceId, file_name: 'zz-photo.png', file_type: 'image/png', file_size: 20480 }
			]
		});
		const zone = await zoneDuMessage(report);

		await expect.poll(() => zone.querySelectorAll('a').length).toBe(1);
		const lien = zone.querySelector('a')!;
		expect(lien.getAttribute('href')).toBe(
			`/api/moderation/messages/${report.message_id}/attachments/${pieceId}`
		);
		expect(lien.getAttribute('rel')).toContain('noreferrer');
		expect(lien.textContent).toContain('zz-photo.png');
		expect(lien.textContent).toContain('20 Ko');

		// Rangée sous le message signalé, pas sous le message de contexte.
		const blocs = [...zone.querySelectorAll<HTMLElement>('.space-y-2 > div')];
		const avant = blocs.find((b) => b.textContent?.includes('zz-avant'));
		const signale = blocs.find((b) => b.textContent?.includes('zz-signale'));
		expect(avant?.querySelector('a')).toBeNull();
		expect(signale?.querySelector('a')).not.toBeNull();
	});

	it('contexte vide : les pièces jointes restent sous le message signalé', async () => {
		const report = signalement();
		reseau({
			messages: [],
			reported_attachments: [
				{
					id: crypto.randomUUID(),
					file_name: 'zz-scan.pdf',
					file_type: 'application/pdf',
					file_size: 1024
				}
			]
		});
		const zone = await zoneDuMessage(report);
		await expect.poll(() => zone.textContent).toContain('zz-scan.pdf');
	});

	it('sans pièce jointe : aucun lien', async () => {
		const report = signalement();
		reseau({
			messages: [message(report.message_id, 'zz-signale', true)],
			reported_attachments: []
		});
		const zone = await zoneDuMessage(report);
		await expect.poll(() => zone.textContent).toContain('zz-signale');
		expect(zone.querySelector('a')).toBeNull();
	});
});
