/**
 * Notification d'un contrôle donné (écart L265)
 * =============================================
 *
 * Le destinataire d'une notification lit toute sa ligne, `target_user_ids`
 * compris : des élèves choisis reçoivent donc UNE notification chacun, sinon
 * chacun saurait qui d'autre a le contrôle. Une classe entière en reçoit une seule.
 */
import { beforeEach, describe, expect, it, vi } from 'vitest';

const { create } = vi.hoisted(() => ({ create: vi.fn() }));
vi.mock('../notifications', () => ({ createSystemNotification: create }));

import { notifyNewAssessment } from '../auto-notifications';

const NOTICE = {
	assessmentId: '550e8400-e29b-41d4-a716-446655440020',
	assessmentTitle: 'Dérivées <1>',
	teacherName: 'Prof Test'
};
const CLASS_ID = '550e8400-e29b-41d4-a716-446655440021';

beforeEach(() => {
	create.mockReset().mockResolvedValue({ success: true });
});

describe('contrôle donné à des élèves choisis', () => {
	it('une notification par élève, qui ne nomme que lui', async () => {
		await notifyNewAssessment({ ...NOTICE, studentIds: ['lea', 'zoe'] });
		expect(create.mock.calls.map(([n]) => n.target_user_ids)).toEqual([['lea'], ['zoe']]);
		for (const [notification] of create.mock.calls) {
			expect(notification).toMatchObject({
				target_type: 'users',
				system_event_type: 'assessment_assigned',
				action_url: '/dashboard/student/assessments'
			});
			expect(notification.target_class_ids).toBeUndefined();
			expect(notification.message).toContain('Dérivées &lt;1&gt;');
		}
	});

	it('plus d’élèves qu’un envoi groupé : chacun prévenu une fois', async () => {
		const studentIds = Array.from({ length: 45 }, (_, i) => `eleve-${i}`);
		await notifyNewAssessment({ ...NOTICE, studentIds });
		expect(create.mock.calls.flatMap(([n]) => n.target_user_ids)).toEqual(studentIds);
		expect(create).toHaveBeenCalledTimes(45);
	});
});

describe('contrôle donné à une classe', () => {
	it('une seule notification, pour la classe, sans nommer d’élève', async () => {
		await notifyNewAssessment({ ...NOTICE, classIds: [CLASS_ID] });
		expect(create).toHaveBeenCalledTimes(1);
		expect(create.mock.calls[0][0]).toMatchObject({
			target_type: 'classes',
			target_class_ids: [CLASS_ID]
		});
		expect(create.mock.calls[0][0].target_user_ids).toBeUndefined();
	});

	it('une panne de notification ne remonte pas', async () => {
		vi.spyOn(console, 'error').mockImplementation(() => {});
		create.mockRejectedValue(new Error('panne'));
		await expect(notifyNewAssessment({ ...NOTICE, classIds: [CLASS_ID] })).resolves.toBeUndefined();
	});
});
