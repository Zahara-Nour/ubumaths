import { describe, expect, it } from 'vitest';
import { CRON_JOB_TRIGGER_PATHS, cronJobLabel } from '../cron-jobs';

// V329 : la page admin des tâches planifiées nomme chaque tâche en français
describe('cronJobLabel', () => {
	it('donne un libellé français à une tâche connue', () => {
		expect(cronJobLabel('cleanup_all')).toBe('Nettoyage général');
		expect(cronJobLabel('weekly_rewards')).toBe('Récompenses de la semaine');
	});

	it('nomme toutes les tâches connues, sans tiret bas', () => {
		for (const name of Object.keys(CRON_JOB_TRIGGER_PATHS)) {
			expect(cronJobLabel(name)).not.toContain('_');
		}
	});

	it('montre le nom technique tel quel pour une tâche inconnue', () => {
		expect(cronJobLabel('nouvelle_tache')).toBe('nouvelle_tache');
	});
});
