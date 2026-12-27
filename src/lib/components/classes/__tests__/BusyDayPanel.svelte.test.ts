/** « Ce jour-là » : cours et heures prises, dans la fenêtre d'ajout d'un cours (S6). */
import { afterEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import BusyDayPanel from '../BusyDayPanel.svelte';
import type { BusyDay } from '#lib/utils/busy-day.ts';

const DAY: BusyDay = {
	lessons: [{ id: 'l1', class_name: 'Jade 4e', start: '17:20', end: '18:20' }],
	busy: [{ start: '14:00', end: '15:30' }],
	allDay: 0,
	unavailable: []
};

function answer(day: Partial<BusyDay>, status = 200) {
	return vi
		.spyOn(window, 'fetch')
		.mockImplementation(async () => Response.json({ ...DAY, ...day }, { status }));
}

const props = { date: '2099-01-14', startTime: '10:00', minutes: 60 };

afterEach(() => {
	vi.restoreAllMocks();
});

describe('BusyDayPanel', () => {
	it('montre la journée dans l’ordre, sans avertir si l’heure est libre', async () => {
		answer({});
		const screen = await render(BusyDayPanel, props);
		const items = screen.getByRole('listitem');
		await expect.element(items.nth(0)).toHaveTextContent('14h00 - 15h30 : Occupé');
		await expect.element(items.nth(1)).toHaveTextContent('17h20 - 18h20 : Cours Jade 4e');
		await expect.element(screen.getByText('Cette heure est déjà prise.')).not.toBeInTheDocument();
	});

	it('avertit d’un chevauchement, pas du cours qu’on déplace ni d’une heure qui touche', async () => {
		answer({});
		const screen = await render(BusyDayPanel, { ...props, startTime: '17:00' });
		await expect.element(screen.getByText('Cette heure est déjà prise.')).toBeVisible();
		await screen.rerender({ ...props, startTime: '17:00', ignoredLessonId: 'l1' });
		await expect.element(screen.getByText('Cette heure est déjà prise.')).not.toBeInTheDocument();
		await screen.rerender({ ...props, startTime: '13:00', ignoredLessonId: null });
		await expect.element(screen.getByText('Cette heure est déjà prise.')).not.toBeInTheDocument();
	});

	it('agenda illisible : le dit, sans jamais dire la journée libre', async () => {
		answer({ lessons: [], busy: [], unavailable: ['Perso'] });
		const screen = await render(BusyDayPanel, props);
		await expect.element(screen.getByText('Agenda indisponible : Perso.')).toBeVisible();
		await expect.element(screen.getByText('Aucune heure prise.')).not.toBeInTheDocument();
	});

	it('serveur en panne : le dit', async () => {
		answer({}, 500);
		const screen = await render(BusyDayPanel, props);
		await expect.element(screen.getByText(/^Agenda indisponible/)).toBeVisible();
	});

	it('journée libre, avec un rendez-vous d’une journée entière signalé à part', async () => {
		answer({ lessons: [], busy: [], allDay: 1 });
		const screen = await render(BusyDayPanel, props);
		await expect.element(screen.getByText('Aucune heure prise.')).toBeVisible();
		await expect.element(screen.getByText('Un rendez-vous dure toute la journée.')).toBeVisible();
	});

	it('plusieurs cours d’un coup : dit que seul le premier jour est vérifié', async () => {
		answer({});
		const screen = await render(BusyDayPanel, { ...props, firstOnly: true });
		await expect
			.element(screen.getByText('Les semaines suivantes ne sont pas vérifiées.'))
			.toBeVisible();
	});

	it('aucun jour choisi, ou une année à moitié tapée : ne demande rien', async () => {
		const spy = answer({});
		await render(BusyDayPanel, { ...props, date: '' });
		await render(BusyDayPanel, { ...props, date: '0002-01-14' });
		expect(spy).not.toHaveBeenCalled();
	});
});
