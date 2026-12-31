/** Envoi vers Classroom : la classe du cours particulier en cours est choisie d'office (M85). */
import { afterEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import ExportToClassroomDialog from '../ExportToClassroomDialog.svelte';

const slot = (day: number) => ({
	id: `s${day}`,
	day_of_week: day,
	start_time: '00:00:00',
	end_time: '23:59:00',
	period_number: null,
	subject: null,
	room: null
});
const classe = (id: string, name: string, schedules: ReturnType<typeof slot>[]) => ({
	id,
	name,
	join_code: id.toUpperCase(),
	google_classroom_course_id: `g-${id}`,
	schedules
});
/** La classe du lycée a cours toute la journée, chaque jour. */
const LYCEE = classe('lycee', '2DE 3', [0, 1, 2, 3, 4, 5, 6].map(slot));
const PARTICULIER = classe('particulier', 'Cours 4e', []);

function serve(lesson: unknown) {
	vi.stubGlobal(
		'fetch',
		vi.fn(async (url: string) =>
			Response.json(
				url === '/api/teacher/current-lesson' ? { lesson } : { classes: [LYCEE, PARTICULIER] }
			)
		)
	);
}

afterEach(() => vi.unstubAllGlobals());

describe('ExportToClassroomDialog', () => {
	it('choisit la classe du cours particulier avant celle de l’emploi du temps', async () => {
		serve({ class_id: 'particulier', start_time: '00:00:00', end_time: '23:59:00' });
		await render(ExportToClassroomDialog, { open: true });

		await expect.element(page.getByRole('dialog')).toHaveTextContent('Cours 4e');
		await expect.element(page.getByRole('dialog')).toHaveTextContent('Auto');
	});

	it('sans cours particulier, garde l’emploi du temps', async () => {
		serve(null);
		await render(ExportToClassroomDialog, { open: true });

		await expect.element(page.getByRole('dialog')).toHaveTextContent('2DE 3');
	});
});
