/**
 * Carte « Prochains cours » de l'élève et du parent (S3, S8, D7)
 */
import { describe, expect, it } from 'vitest';
import { render } from 'vitest-browser-svelte';
import LessonAgendaCard from '../LessonAgendaCard.svelte';
import type { AgendaLesson, LessonAgenda } from '#lib/utils/lesson-agenda.ts';

const lesson = (date: string, extra: Partial<AgendaLesson> = {}): AgendaLesson => ({
	date,
	start: '17:20',
	end: '18:20',
	status: 'planned',
	moved: false,
	...extra
});

const agenda = (extra: Partial<LessonAgenda> = {}): LessonAgenda => ({
	time_zone: 'Europe/Paris',
	lessons: [lesson('2099-01-14')],
	holidays: [],
	...extra
});

describe('LessonAgendaCard', () => {
	it('heure de chez eux d’abord, puis celle de Paris', async () => {
		const screen = await render(LessonAgendaCard, { agenda: agenda({ time_zone: 'Asia/Qatar' }) });
		await expect
			.element(screen.getByRole('listitem'))
			.toHaveTextContent('Mercredi 14 janvier, 19h20 - 20h20 (17h20 à Paris)');
		await expect.element(screen.getByText('Heure locale : Doha (Qatar)')).toBeVisible();
	});

	it('annulé et déplacé sont dits en toutes lettres', async () => {
		const screen = await render(LessonAgendaCard, {
			agenda: agenda({
				lessons: [
					lesson('2099-01-14', { status: 'cancelled', moved: true }),
					lesson('2099-01-21', { moved: true })
				]
			})
		});
		const items = screen.getByRole('listitem');
		await expect.element(items.nth(0)).toHaveTextContent('Annulé');
		await expect.element(items.nth(0)).not.toHaveTextContent('Déplacé');
		await expect.element(items.nth(1)).toHaveTextContent('Déplacé');
	});

	it('longue liste : raccourcie, puis entière', async () => {
		const lessons = Array.from({ length: 9 }, (_, i) => lesson(`2099-02-0${i + 1}`));
		const screen = await render(LessonAgendaCard, { agenda: agenda({ lessons }) });
		await expect.element(screen.getByRole('listitem').nth(0)).toBeVisible();
		expect(screen.getByRole('listitem').elements()).toHaveLength(5);
		await screen.getByRole('button', { name: 'Tout voir' }).click();
		await expect.element(screen.getByRole('listitem').nth(8)).toBeVisible();
	});

	it('aucun cours, ou lecture en échec : le dit', async () => {
		const empty = await render(LessonAgendaCard, { agenda: agenda({ lessons: [] }) });
		await expect.element(empty.getByText('Aucun cours prévu.')).toBeVisible();
		await empty.unmount();
		const failed = await render(LessonAgendaCard, { agenda: null });
		await expect.element(failed.getByText(/n’ont pas pu être lus/)).toBeVisible();
	});
});
