/**
 * « Répondre » ne s'écrit jamais à soi-même (écart V133).
 *
 * Avant : depuis un fil, la réponse partait à l'auteur du premier message, et
 * depuis un message ouvert à son expéditeur, même quand c'était soi : l'élève
 * qui avait ouvert le fil s'écrivait à lui-même et l'envoi était refusé.
 */
import { describe, it, expect } from 'vitest';
import { lore } from '#lib/config/lore.ts';
import {
	MESSAGE_SUBJECT_MAX,
	messageRoleLabel,
	replyRecipientId,
	replySubject
} from './message-reply.ts';

const ELEVE = 'eleve';
const PROF = 'prof';
const AUTRE = 'autre-eleve';

describe('replyRecipientId', () => {
	it('message reçu : la réponse part à son expéditeur', () => {
		expect(replyRecipientId([{ sender_id: PROF, recipients: [{ id: ELEVE }] }], ELEVE)).toBe(PROF);
	});

	it('fil ouvert par l’élève, le prof a répondu : l’élève répond au prof, pas à lui-même', () => {
		const fil = [
			{ sender_id: ELEVE, recipients: [{ id: PROF }] },
			{ sender_id: PROF, recipients: [{ id: ELEVE }] }
		];
		expect(replyRecipientId(fil, ELEVE)).toBe(PROF);
		expect(replyRecipientId(fil, PROF)).toBe(ELEVE);
	});

	it('fil dont le dernier message est de moi : au dernier qui m’a écrit', () => {
		const fil = [
			{ sender_id: ELEVE, recipients: [{ id: PROF }] },
			{ sender_id: PROF, recipients: [{ id: ELEVE }] },
			{ sender_id: ELEVE, recipients: [{ id: PROF }] }
		];
		expect(replyRecipientId(fil, ELEVE)).toBe(PROF);
	});

	it('mon message resté sans réponse : à son unique destinataire', () => {
		expect(replyRecipientId([{ sender_id: ELEVE, recipients: [{ id: PROF }] }], ELEVE)).toBe(PROF);
	});

	it('mon message à plusieurs élèves, sans réponse : personne', () => {
		const message = { sender_id: PROF, recipients: [{ id: ELEVE }, { id: AUTRE }] };
		expect(replyRecipientId([message], PROF)).toBeNull();
	});

	it('mon message sans destinataire connu, ou fil vide : personne', () => {
		expect(replyRecipientId([{ sender_id: ELEVE, recipients: null }], ELEVE)).toBeNull();
		expect(replyRecipientId([{ sender_id: ELEVE }], ELEVE)).toBeNull();
		expect(replyRecipientId([], ELEVE)).toBeNull();
	});
});

describe('replyRecipientId — seulement vers un compte à qui l’on peut écrire (écart V135)', () => {
	const ADMIN = 'admin';

	it('élève, message reçu de l’admin : pas de « Répondre »', () => {
		const message = { sender_id: ADMIN, sender_role: 'admin', recipients: [{ id: ELEVE }] };
		expect(replyRecipientId([message], ELEVE, 'student')).toBeNull();
	});

	it('élève, message reçu du prof : « Répondre » au prof', () => {
		const message = { sender_id: PROF, sender_role: 'teacher', recipients: [{ id: ELEVE }] };
		expect(replyRecipientId([message], ELEVE, 'student')).toBe(PROF);
	});

	it('prof, message reçu de l’admin : pas de « Répondre »', () => {
		const message = { sender_id: ADMIN, sender_role: 'admin', recipients: [{ id: PROF }] };
		expect(replyRecipientId([message], PROF, 'teacher')).toBeNull();
	});

	it('admin : répond à tout le monde', () => {
		const message = { sender_id: PROF, sender_role: 'teacher', recipients: [{ id: ADMIN }] };
		expect(replyRecipientId([message], ADMIN, 'admin')).toBe(PROF);
	});

	it('mon message sans réponse : le rôle de son destinataire décide', () => {
		const message = { sender_id: ELEVE, recipients: [{ id: ADMIN, role: 'admin' }] };
		expect(replyRecipientId([message], ELEVE, 'student')).toBeNull();
	});

	it('rôle inconnu : la page propose, le serveur décide', () => {
		expect(replyRecipientId([{ sender_id: PROF }], ELEVE, 'student')).toBe(PROF);
		expect(replyRecipientId([{ sender_id: ADMIN, sender_role: 'admin' }], ELEVE)).toBe(ADMIN);
	});
});

describe('messageRoleLabel', () => {
	it('le rôle dans les mots du Royaume, jamais le nom technique', () => {
		expect(messageRoleLabel('teacher')).toBe(lore.entities.teacher);
		expect(messageRoleLabel('student')).toBe(lore.entities.student);
		expect(messageRoleLabel('admin')).toBe('Administrateur');
		expect(messageRoleLabel(null)).toBe('');
		expect(messageRoleLabel('inconnu')).toBe('');
	});
});

/**
 * Sujet de la réponse (écart L130) : « Re: » devant un sujet de 197 caractères
 * ou plus dépassait les 200 permis, et l'envoi était refusé.
 */
describe('replySubject', () => {
	it('ajoute « Re: » à un sujet court', () => {
		expect(replySubject('Devoir de lundi')).toBe('Re: Devoir de lundi');
	});

	it('ne double pas « Re: »', () => {
		expect(replySubject('Re: Devoir de lundi')).toBe('Re: Devoir de lundi');
	});

	it('un sujet de 196 caractères tient tel quel', () => {
		const sujet = 'a'.repeat(196);
		expect(replySubject(sujet)).toBe(`Re: ${sujet}`);
		expect(replySubject(sujet)).toHaveLength(MESSAGE_SUBJECT_MAX);
	});

	it('un sujet de 197 caractères ou plus est coupé pour tenir en 200', () => {
		for (const longueur of [197, 200]) {
			const reponse = replySubject('a'.repeat(longueur));
			expect(reponse).toHaveLength(MESSAGE_SUBJECT_MAX);
			expect(reponse.startsWith('Re: aaa')).toBe(true);
			expect(reponse.endsWith('…')).toBe(true);
		}
	});

	it('ne coupe pas un emoji en deux', () => {
		const reponse = replySubject('a'.repeat(194) + '😀😀😀');
		expect(reponse.length).toBeLessThanOrEqual(MESSAGE_SUBJECT_MAX);
		expect(reponse).not.toMatch(/[\uD800-\uDBFF](?![\uDC00-\uDFFF])/);
	});
});
