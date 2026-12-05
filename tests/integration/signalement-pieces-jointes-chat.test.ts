/**
 * Signalement d'un message du chat : pièces jointes lues par le modérateur (écart L143)
 * ====================================================================================
 *
 * Le bucket `chat-attachments` est privé et sa policy réserve la signature aux
 * participants de la conversation : le modérateur n'en est pas. Le serveur
 * (`src/lib/server/moderation-attachments.ts`, après la garde du rôle prof/admin)
 * lit les lignes et signe avec le client service.
 *
 * Décision de David (2026-12-05, accès (a)) : le modérateur ouvre les pièces jointes
 * du MESSAGE SIGNALÉ seulement :
 *   1. message signalé : la pièce jointe est listée et s'ouvre (contenu rendu) ;
 *   2. message de contexte (même conversation, non signalé) : ni listé, ni ouvert ;
 *   3. pièce jointe d'un autre message demandée sous l'adresse du message signalé :
 *      refusée ;
 *   4. chemin rangé sous une autre conversation, ou qui sort du dossier : refusé.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { TestData } from '../helpers/database/test-data-factory';
import {
	CHAT_ATTACHMENT_BUCKET,
	getReportedAttachmentDownloadUrl,
	listReportedMessageAttachments
} from '#lib/server/moderation-attachments.ts';

// ============================================================================
// CONSTANTES
// ============================================================================

const CONTENU = 'zz-contenu-de-la-piece-jointe';

const service = createServiceRoleClient();

// ============================================================================
// HELPERS
// ============================================================================

async function conversation(): Promise<string> {
	const { data, error } = await service
		.from('conversations')
		.insert({ is_group: false })
		.select('id')
		.single();
	if (error || !data) throw new Error(`conversation impossible : ${error?.message}`);
	return data.id;
}

async function envoyer(conversationId: string, senderId: string, text: string): Promise<string> {
	const { data, error } = await service
		.from('messages')
		.insert({
			conversation_id: conversationId,
			sender_id: senderId,
			content: { type: 'doc', content: [{ type: 'paragraph', content: [{ type: 'text', text }] }] }
		})
		.select('id')
		.single();
	if (error || !data) throw new Error(`message impossible : ${error?.message}`);
	return data.id;
}

/** Dépose un fichier et enregistre sa ligne ; rend l'identifiant de la pièce jointe. */
async function joindre(
	messageId: string,
	uploadedBy: string,
	chemin: string,
	deposer = true
): Promise<string> {
	if (deposer) {
		const envoi = await service.storage
			.from(CHAT_ATTACHMENT_BUCKET)
			.upload(chemin, new Blob([CONTENU], { type: 'text/plain' }), { upsert: true });
		if (envoi.error) throw new Error(`dépôt impossible : ${envoi.error.message}`);
	}
	const { data, error } = await service
		.from('message_attachments')
		.insert({
			message_id: messageId,
			file_name: 'zz-photo.png',
			file_type: 'image/png',
			file_size: CONTENU.length,
			storage_path: chemin,
			public_url: `https://exemple.invalid/${chemin}`,
			uploaded_by: uploadedBy
		})
		.select('id')
		.single();
	if (error || !data) throw new Error(`pièce jointe impossible : ${error?.message}`);
	return data.id;
}

// ============================================================================
// TESTS
// ============================================================================

describe('signalement : pièces jointes du message du chat signalé (L143)', () => {
	const chemins: string[] = [];
	const conversations: string[] = [];
	let signale: string;
	let contexte: string;
	let pieceSignalee: string;
	let pieceContexte: string;
	let pieceAilleurs: string;
	let pieceEvadee: string;

	beforeAll(async () => {
		await cleanupAllTestData();
		await service.storage.createBucket(CHAT_ATTACHMENT_BUCKET, { public: false }).catch(() => {});
		const prof = await TestData.profile().withRole('teacher').create();
		const eleve = await TestData.profile().withRole('student').create();

		const conv = await conversation();
		const autreConv = await conversation();
		conversations.push(conv, autreConv);

		contexte = await envoyer(conv, prof.id, 'zz-contexte');
		signale = await envoyer(conv, prof.id, 'zz-signale');

		const dossier = (c: string) => `${c}/${crypto.randomUUID()}`;
		const cheminSignale = `${dossier(conv)}/1764930000000_zz-photo.png`;
		const cheminContexte = `${dossier(conv)}/1764930000001_zz-avant.png`;
		const cheminAilleurs = `${dossier(autreConv)}/1764930000002_zz-ailleurs.png`;
		chemins.push(cheminSignale, cheminContexte, cheminAilleurs);

		pieceSignalee = await joindre(signale, prof.id, cheminSignale);
		pieceContexte = await joindre(contexte, prof.id, cheminContexte);
		// Ligne du message signalé qui pointe vers un fichier d'une autre conversation.
		pieceAilleurs = await joindre(signale, prof.id, cheminAilleurs);
		// Ligne qui sort du dossier de la conversation.
		pieceEvadee = await joindre(signale, prof.id, `${conv}/../${autreConv}/x.png`, false);

		const { error } = await service
			.from('message_reports')
			.insert({ message_id: signale, reported_by: eleve.id, reason: 'inappropriate' });
		if (error) throw new Error(`signalement impossible : ${error.message}`);
	});

	afterAll(async () => {
		await service.storage.from(CHAT_ATTACHMENT_BUCKET).remove(chemins);
		await service.from('message_reports').delete().eq('message_id', signale);
		await service.from('messages').delete().in('conversation_id', conversations);
		await service.from('conversations').delete().in('id', conversations);
		await cleanupAllTestData();
	});

	it('message signalé : la pièce jointe est listée et s’ouvre', async () => {
		const liste = await listReportedMessageAttachments(service, signale);
		expect(liste.map((p) => p.id)).toContain(pieceSignalee);
		expect(liste.find((p) => p.id === pieceSignalee)).toEqual({
			id: pieceSignalee,
			file_name: 'zz-photo.png',
			file_type: 'image/png',
			file_size: CONTENU.length
		});

		const url = await getReportedAttachmentDownloadUrl(service, signale, pieceSignalee);
		expect(url).not.toBeNull();
		const reponse = await fetch(url!);
		expect(reponse.status).toBe(200);
		expect(await reponse.text()).toBe(CONTENU);
	});

	it('message de contexte non signalé : ni listé, ni ouvert', async () => {
		expect(await listReportedMessageAttachments(service, contexte)).toEqual([]);
		expect(await getReportedAttachmentDownloadUrl(service, contexte, pieceContexte)).toBeNull();
	});

	it('pièce jointe du contexte demandée sous l’adresse du message signalé : refusée', async () => {
		expect(await getReportedAttachmentDownloadUrl(service, signale, pieceContexte)).toBeNull();
	});

	it('chemin sous une autre conversation, ou qui sort du dossier : refusé', async () => {
		expect(await getReportedAttachmentDownloadUrl(service, signale, pieceAilleurs)).toBeNull();
		expect(await getReportedAttachmentDownloadUrl(service, signale, pieceEvadee)).toBeNull();
	});
});
