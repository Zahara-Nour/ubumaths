import { describe, expect, it } from 'vitest';
import {
	getPrivateLessonTransferDoneHtml,
	getPrivateLessonTransferDoneSubject,
	getPrivateLessonTransferDoneText
} from '../private-lesson-transfer';
import { getCarnetLink } from '../carnet';

const JETON = 'AbC-123_xyzAbC-123_xyzAbC-123_xyzAbC-123_x';
const CARNET = { token: JETON, expiresAt: new Date('2027-08-31T12:00:00Z') };

describe('courriel final du passage en cours particulier', () => {
	it('accord enregistré, même mot de passe, lien du carnet', () => {
		const data = { childFirstname: 'Jade', carnet: CARNET, loginId: 'jade042' };
		expect(getPrivateLessonTransferDoneSubject(data)).toBe(
			'Chiphre : Jade est en cours particulier'
		);
		for (const corps of [
			getPrivateLessonTransferDoneText(data),
			getPrivateLessonTransferDoneHtml(data)
		]) {
			expect(corps).toContain('votre accord est enregistré');
			expect(corps).toContain('son mot de passe');
			expect(corps).toContain('jade042');
			expect(corps).toContain(getCarnetLink(JETON));
		}
	});

	it('sans carnet : aucun lien de carnet ; prénom échappé en HTML', () => {
		const data = { childFirstname: '<b>Jade</b>', carnet: null, loginId: null };
		expect(getPrivateLessonTransferDoneText(data)).not.toContain('carnet');
		expect(getPrivateLessonTransferDoneText(data)).not.toContain('dentifiant');
		const html = getPrivateLessonTransferDoneHtml(data);
		expect(html).not.toContain('<b>Jade</b>');
		expect(html).toContain('&lt;b&gt;Jade');
	});
});
