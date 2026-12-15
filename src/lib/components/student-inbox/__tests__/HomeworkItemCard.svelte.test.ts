/**
 * HomeworkItemCard — carte d'un travail du cahier dans « Mon travail »
 * ====================================================================
 *
 * Comportements validés (docs/wip/mon-travail-progress.md § 5, PR 1) :
 * 2. texte de la ligne, classe, « Cahier de texte », case « Fait » ;
 * 3. cocher enregistre puis relit la liste ;
 * 14. échec → « La coche n'a pas été enregistrée », la case revient.
 */

import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import type { WorkItem } from '#lib/types/student-inbox.ts';

// =============================================================================
// MOCKS
// =============================================================================

const mocks = vi.hoisted(() => ({
	invalidateAll: vi.fn(async () => {}),
	toastError: vi.fn()
}));

vi.mock('$app/navigation', () => ({ invalidateAll: mocks.invalidateAll }));
vi.mock('#lib/stores/toaster.svelte.ts', () => ({
	toaster: { error: mocks.toastError, success: vi.fn() }
}));

import HomeworkItemCard from '../HomeworkItemCard.svelte';

// =============================================================================
// FIXTURES
// =============================================================================

function makeItem(overrides: Partial<WorkItem> = {}): WorkItem {
	return {
		source: 'homework',
		itemId: 'da41e400-0000-4000-8000-00000000f001',
		assignmentId: 'da41e400-0000-4000-8000-00000000f001',
		title: 'Exercices 12 à 15',
		content: 'Exercices 12 à 15 page 42',
		classId: 'class-a',
		className: '3e A',
		via: 'class',
		dueAt: '2026-12-14T23:59:59.999Z',
		status: 'todo',
		viewed: false,
		doneAt: null,
		href: '',
		assignedAt: '2026-12-09T00:00:00.000Z',
		...overrides
	};
}

beforeEach(() => {
	mocks.invalidateAll.mockClear();
	mocks.toastError.mockClear();
});

afterEach(() => {
	vi.unstubAllGlobals();
});

// =============================================================================
// TESTS
// =============================================================================

describe('HomeworkItemCard', () => {
	it('montre le texte, la classe, l’origine et une case « Fait » non cochée', async () => {
		await render(HomeworkItemCard, { props: { item: makeItem() } });

		await expect.element(page.getByText('Exercices 12 à 15 page 42')).toBeVisible();
		await expect.element(page.getByText('3e A')).toBeVisible();
		await expect.element(page.getByText('Cahier de texte')).toBeVisible();
		await expect.element(page.getByRole('checkbox', { name: 'Fait' })).not.toBeChecked();
		await expect.element(page.getByText(/À rendre pour le lundi 14 décembre/)).toBeVisible();
	});

	it('une ligne sans échéance le dit', async () => {
		await render(HomeworkItemCard, { props: { item: makeItem({ dueAt: null }) } });

		await expect.element(page.getByText('Sans échéance')).toBeVisible();
	});

	it('cocher enregistre la coche puis relit la liste', async () => {
		const fetchMock = vi.fn(async () => new Response(JSON.stringify({ done: true })));
		vi.stubGlobal('fetch', fetchMock);
		await render(HomeworkItemCard, { props: { item: makeItem() } });

		await page.getByRole('checkbox', { name: 'Fait' }).click();

		await vi.waitFor(() => expect(mocks.invalidateAll).toHaveBeenCalledTimes(1));
		expect(fetchMock).toHaveBeenCalledWith(
			'/api/student/journal-homework/done',
			expect.objectContaining({
				method: 'POST',
				body: JSON.stringify({ homeworkId: makeItem().itemId, done: true })
			})
		);
		expect(mocks.toastError).not.toHaveBeenCalled();
	});

	it('échec : message, et la case revient à son état', async () => {
		vi.stubGlobal(
			'fetch',
			vi.fn(async () => new Response('refus', { status: 500 }))
		);
		await render(HomeworkItemCard, { props: { item: makeItem() } });

		const caseFait = page.getByRole('checkbox', { name: 'Fait' });
		await caseFait.click();

		await vi.waitFor(() =>
			expect(mocks.toastError).toHaveBeenCalledWith('La coche n’a pas été enregistrée')
		);
		await expect.element(caseFait).not.toBeChecked();
		expect(mocks.invalidateAll).not.toHaveBeenCalled();
	});

	it('réseau coupé : même message, case décochée rendue cochée', async () => {
		vi.stubGlobal(
			'fetch',
			vi.fn(async () => {
				throw new TypeError('Failed to fetch');
			})
		);
		await render(HomeworkItemCard, {
			props: { item: makeItem({ status: 'done', doneAt: new Date().toISOString() }) }
		});

		const caseFait = page.getByRole('checkbox', { name: 'Fait' });
		await expect.element(caseFait).toBeChecked();
		await caseFait.click();

		await vi.waitFor(() => expect(mocks.toastError).toHaveBeenCalledTimes(1));
		await expect.element(caseFait).toBeChecked();
	});
});

describe('HomeworkItemCard — fiche citée (ADR 0053, PR 2)', () => {
	const FICHE = '11111111-1111-4111-8111-111111111111';
	const cite = `[[worksheet:${FICHE}|Dérivées 2]]`;

	it('ligne qui ne fait que citer : pas de case, lien vers la distribution retenue (points 3, 4)', async () => {
		await render(HomeworkItemCard, {
			props: {
				item: makeItem({
					content: cite,
					homeworkAutomatic: true,
					citedWorksheets: {
						automatic: true,
						links: { [FICHE]: '/dashboard/student/worksheets/wa-1' },
						notOpen: false,
						progress: { done: 1, total: 2 }
					}
				})
			}
		});

		await expect.element(page.getByRole('checkbox', { name: 'Fait' })).not.toBeInTheDocument();
		await expect
			.element(page.getByRole('link', { name: /Dérivées 2/ }))
			.toHaveAttribute('href', '/dashboard/student/worksheets/wa-1');
		await expect.element(page.getByText('1 / 2 exercices')).toBeVisible();
	});

	it('ligne mixte : la case reste, avec l’avancement (point 5)', async () => {
		await render(HomeworkItemCard, {
			props: {
				item: makeItem({
					content: `Finir ${cite}`,
					homeworkAutomatic: false,
					citedWorksheets: {
						automatic: false,
						links: { [FICHE]: '/dashboard/student/worksheets/wa-1' },
						notOpen: false,
						progress: { done: 4, total: 7 }
					}
				})
			}
		});

		await expect.element(page.getByRole('checkbox', { name: 'Fait' })).toBeVisible();
		await expect.element(page.getByText('4 / 7 exercices')).toBeVisible();
	});

	it('fiche pas encore ouverte : sans lien, « Pas encore ouverte par ton professeur » (point 10)', async () => {
		await render(HomeworkItemCard, {
			props: {
				item: makeItem({
					content: cite,
					homeworkAutomatic: true,
					citedWorksheets: {
						automatic: true,
						links: { [FICHE]: null },
						notOpen: true,
						progress: { done: 0, total: 0 }
					}
				})
			}
		});

		await expect.element(page.getByText('Pas encore ouverte par ton professeur')).toBeVisible();
		await expect.element(page.getByText('Dérivées 2')).toBeVisible();
		await expect.element(page.getByRole('link', { name: /Dérivées 2/ })).not.toBeInTheDocument();
	});
});

describe('HomeworkItemCard — exercice Blocs cité (mon-travail PR 4)', () => {
	const EXO = '22222222-2222-4222-8222-222222222222';
	const cite = `[[blockly_exercise:${EXO}|Table de 7]]`;

	it('ligne qui ne fait que citer, exercice réussi : pas de case, lien, « Réussi »', async () => {
		await render(HomeworkItemCard, {
			props: {
				item: makeItem({
					content: cite,
					homeworkAutomatic: true,
					citedBlocks: {
						automatic: true,
						links: { [EXO]: `/blocs/exercices/${EXO}` },
						notOpen: false,
						solved: 1,
						total: 1
					}
				})
			}
		});

		await expect.element(page.getByRole('checkbox', { name: 'Fait' })).not.toBeInTheDocument();
		await expect
			.element(page.getByRole('link', { name: /Table de 7/ }))
			.toHaveAttribute('href', `/blocs/exercices/${EXO}`);
		await expect.element(page.getByText('Réussi')).toBeVisible();
	});

	it('exercice pas encore ouvert : sans lien, « Pas encore ouvert par ton professeur »', async () => {
		await render(HomeworkItemCard, {
			props: {
				item: makeItem({
					content: cite,
					homeworkAutomatic: true,
					citedBlocks: {
						automatic: true,
						links: { [EXO]: null },
						notOpen: true,
						solved: 0,
						total: 1
					}
				})
			}
		});

		await expect.element(page.getByText('Pas encore ouvert par ton professeur')).toBeVisible();
		await expect.element(page.getByText('Table de 7')).toBeVisible();
		await expect.element(page.getByRole('link', { name: /Table de 7/ })).not.toBeInTheDocument();
		await expect.element(page.getByText('Réussi')).not.toBeInTheDocument();
	});
});

describe('HomeworkItemCard — contrôle cité (mon-travail PR 6)', () => {
	const CONTROLE = '33333333-3333-4333-8333-333333333333';
	const cite = `[[assessment:${CONTROLE}|Contrôle de décembre]]`;

	it('contrôle donné et fait : pas de case, lien vers le contrôle, « Contrôle fait »', async () => {
		await render(HomeworkItemCard, {
			props: {
				item: makeItem({
					content: cite,
					homeworkAutomatic: true,
					citedAssessments: {
						automatic: true,
						links: { [CONTROLE]: '/dashboard/student/assessments/ea-1/results' },
						notGiven: false,
						done: 1,
						total: 1
					}
				})
			}
		});

		await expect.element(page.getByRole('checkbox', { name: 'Fait' })).not.toBeInTheDocument();
		await expect
			.element(page.getByRole('link', { name: /Contrôle de décembre/ }))
			.toHaveAttribute('href', '/dashboard/student/assessments/ea-1/results');
		await expect.element(page.getByText('Contrôle fait')).toBeVisible();
	});

	it('contrôle pas encore donné : sans lien, « Pas encore donné par ton professeur »', async () => {
		await render(HomeworkItemCard, {
			props: {
				item: makeItem({
					content: cite,
					homeworkAutomatic: true,
					citedAssessments: {
						automatic: true,
						links: { [CONTROLE]: null },
						notGiven: true,
						done: 0,
						total: 1
					}
				})
			}
		});

		await expect.element(page.getByText('Pas encore donné par ton professeur')).toBeVisible();
		await expect.element(page.getByText('Contrôle de décembre')).toBeVisible();
		await expect
			.element(page.getByRole('link', { name: /Contrôle de décembre/ }))
			.not.toBeInTheDocument();
		await expect.element(page.getByText('Contrôle fait')).not.toBeInTheDocument();
	});

	it('ligne mixte : la case reste, l’avancement « 1 / 2 contrôles faits » est montré', async () => {
		await render(HomeworkItemCard, {
			props: {
				item: makeItem({
					content: `Réviser avant ${cite}`,
					homeworkAutomatic: false,
					citedAssessments: {
						automatic: false,
						links: { [CONTROLE]: '/automaths/test?assignment=ea-1' },
						notGiven: false,
						done: 1,
						total: 2
					}
				})
			}
		});

		await expect.element(page.getByRole('checkbox', { name: 'Fait' })).toBeVisible();
		await expect.element(page.getByText('1 / 2 contrôles faits')).toBeVisible();
	});
});

describe('HomeworkItemCard — exercices cités (mon-travail PR 8)', () => {
	const EXERCICE = 'abcdef12-3456-4789-8abc-def012345678';
	const cite = `[[exercise:${EXERCICE}|Fractions 2]]`;

	it('exercice ouvert et complété : lien vers l’exercice, « Exercice fait », pas de case', async () => {
		await render(HomeworkItemCard, {
			props: {
				item: makeItem({
					content: cite,
					homeworkAutomatic: true,
					citedExercises: {
						automatic: true,
						links: { [EXERCICE]: `/dashboard/student/exercises/${EXERCICE}` },
						notOpen: false,
						done: 1,
						total: 1
					}
				})
			}
		});

		await expect.element(page.getByRole('checkbox', { name: 'Fait' })).not.toBeInTheDocument();
		await expect
			.element(page.getByRole('link', { name: /Fractions 2/ }))
			.toHaveAttribute('href', `/dashboard/student/exercises/${EXERCICE}`);
		await expect.element(page.getByText('Exercice fait')).toBeVisible();
	});

	it('exercice pas encore ouvert : sans lien, « Pas encore ouvert par ton professeur »', async () => {
		await render(HomeworkItemCard, {
			props: {
				item: makeItem({
					content: cite,
					homeworkAutomatic: true,
					citedExercises: {
						automatic: true,
						links: { [EXERCICE]: null },
						notOpen: true,
						done: 0,
						total: 1
					}
				})
			}
		});

		await expect.element(page.getByText('Pas encore ouvert par ton professeur')).toBeVisible();
		await expect.element(page.getByText('Fractions 2')).toBeVisible();
		await expect.element(page.getByRole('link', { name: /Fractions 2/ })).not.toBeInTheDocument();
		await expect.element(page.getByText('Exercice fait')).not.toBeInTheDocument();
	});

	it('ligne mixte : la case reste, « 1 / 2 exercices faits » est montré', async () => {
		await render(HomeworkItemCard, {
			props: {
				item: makeItem({
					content: `${cite} et [[exercise:bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb|Fractions 3]] questions 1 et 2`,
					homeworkAutomatic: false,
					citedExercises: {
						automatic: false,
						links: {
							[EXERCICE]: `/dashboard/student/exercises/${EXERCICE}`,
							'bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb': null
						},
						notOpen: true,
						done: 1,
						total: 2
					}
				})
			}
		});

		await expect.element(page.getByRole('checkbox', { name: 'Fait' })).toBeVisible();
		await expect.element(page.getByText('1 / 2 exercices faits')).toBeVisible();
	});
});

describe('HomeworkItemCard — exercices Python cités (mon-travail PR 9)', () => {
	const PYTHON = 'abcdef12-3456-4789-8abc-def0123456ff';
	const cite = `[[python_exercise:${PYTHON}|Somme des carrés]]`;

	it('exercice public réussi : lien vers l’exercice, « Exercice Python réussi », pas de case', async () => {
		await render(HomeworkItemCard, {
			props: {
				item: makeItem({
					content: cite,
					homeworkAutomatic: true,
					citedPython: {
						automatic: true,
						links: { [PYTHON]: `/python-exercises/${PYTHON}` },
						notOpen: false,
						solved: 1,
						total: 1
					}
				})
			}
		});

		await expect.element(page.getByRole('checkbox', { name: 'Fait' })).not.toBeInTheDocument();
		await expect
			.element(page.getByRole('link', { name: /Somme des carrés/ }))
			.toHaveAttribute('href', `/python-exercises/${PYTHON}`);
		await expect.element(page.getByText('Exercice Python réussi')).toBeVisible();
	});

	it('exercice privé pas donné (Q40) : sans lien, « Pas encore ouvert par ton professeur »', async () => {
		await render(HomeworkItemCard, {
			props: {
				item: makeItem({
					content: cite,
					homeworkAutomatic: true,
					citedPython: {
						automatic: true,
						links: { [PYTHON]: null },
						notOpen: true,
						solved: 0,
						total: 1
					}
				})
			}
		});

		await expect.element(page.getByText('Pas encore ouvert par ton professeur')).toBeVisible();
		await expect.element(page.getByText('Somme des carrés')).toBeVisible();
		await expect
			.element(page.getByRole('link', { name: /Somme des carrés/ }))
			.not.toBeInTheDocument();
	});

	it('ligne mixte : la case reste, « 1 / 2 exercices Python réussis » est montré', async () => {
		await render(HomeworkItemCard, {
			props: {
				item: makeItem({
					content: `${cite} et [[python_exercise:bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb|Tri]] à finir`,
					homeworkAutomatic: false,
					citedPython: {
						automatic: false,
						links: {
							[PYTHON]: `/python-exercises/${PYTHON}`,
							'bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb': `/python-exercises/bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb`
						},
						notOpen: false,
						solved: 1,
						total: 2
					}
				})
			}
		});

		await expect.element(page.getByRole('checkbox', { name: 'Fait' })).toBeVisible();
		await expect.element(page.getByText('1 / 2 exercices Python réussis')).toBeVisible();
	});
});

describe('HomeworkItemCard — séries citées (mon-travail PR 10)', () => {
	const SERIE = 'abcdef12-3456-4789-8abc-def0123456ee';
	const cite = `[[series:${SERIE}|Fractions]]`;

	it('série en cours : lien de lancement, « 2 / 5 modèles faits », pas de case', async () => {
		await render(HomeworkItemCard, {
			props: {
				item: makeItem({
					content: cite,
					homeworkAutomatic: true,
					citedSeries: { automatic: true, missing: false, mastered: 2, total: 5 }
				})
			}
		});

		await expect.element(page.getByRole('checkbox', { name: 'Fait' })).not.toBeInTheDocument();
		await expect
			.element(page.getByRole('link', { name: /Fractions/ }))
			.toHaveAttribute('href', `/automaths/serie/${SERIE}`);
		await expect.element(page.getByText('2 / 5 modèles faits')).toBeVisible();
	});

	it('tous les modèles réussis : « Série faite »', async () => {
		await render(HomeworkItemCard, {
			props: {
				item: makeItem({
					content: cite,
					homeworkAutomatic: true,
					citedSeries: { automatic: true, missing: false, mastered: 5, total: 5 }
				})
			}
		});

		await expect.element(page.getByText('Série faite')).toBeVisible();
	});

	it('série introuvable (point 6) : « Série introuvable » et la case pour s’en sortir', async () => {
		await render(HomeworkItemCard, {
			props: {
				item: makeItem({
					content: cite,
					homeworkAutomatic: false,
					citedSeries: { automatic: false, missing: true, mastered: 0, total: 0 }
				})
			}
		});

		await expect.element(page.getByText('Série introuvable')).toBeVisible();
		await expect.element(page.getByRole('checkbox', { name: 'Fait' })).toBeVisible();
		await expect.element(page.getByTestId('homework-series-progress')).not.toBeInTheDocument();
	});
});

describe('HomeworkItemCard — constructions citées (mon-travail PR 11)', () => {
	const CONSTRUCTION = 'abcdef12-3456-4789-8abc-def0123456cc';
	const cite = `[[construction:${CONSTRUCTION}|Médiatrice au compas]]`;

	it('construction publiée : lien vers la construction, la case reste', async () => {
		await render(HomeworkItemCard, {
			props: {
				item: makeItem({
					content: cite,
					citedConstructions: {
						links: { [CONSTRUCTION]: `/constructions/${CONSTRUCTION}` },
						notOpen: false
					}
				})
			}
		});

		await expect.element(page.getByRole('checkbox', { name: 'Fait' })).toBeVisible();
		await expect
			.element(page.getByRole('link', { name: /Médiatrice au compas/ }))
			.toHaveAttribute('href', `/constructions/${CONSTRUCTION}`);
		await expect
			.element(page.getByTestId('homework-construction-not-open'))
			.not.toBeInTheDocument();
	});

	it('brouillon : sans lien, « Pas encore disponible », la case reste', async () => {
		await render(HomeworkItemCard, {
			props: {
				item: makeItem({
					content: cite,
					citedConstructions: { links: { [CONSTRUCTION]: null }, notOpen: true }
				})
			}
		});

		await expect.element(page.getByTestId('homework-construction-not-open')).toBeVisible();
		await expect.element(page.getByText('Pas encore disponible')).toBeVisible();
		await expect.element(page.getByText('Médiatrice au compas')).toBeVisible();
		await expect
			.element(page.getByRole('link', { name: /Médiatrice au compas/ }))
			.not.toBeInTheDocument();
		await expect.element(page.getByRole('checkbox', { name: 'Fait' })).toBeVisible();
	});
});
