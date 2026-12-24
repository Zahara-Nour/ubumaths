/**
 * POST /api/questions/generate/[id] — aperçu d'un modèle
 * ========================================================
 *
 * La page d'aperçu admin (`/dashboard/admin/questions/[id]/preview`) passe par
 * cette route. Deux défauts la rendaient inutilisable :
 * - la garde n'acceptait que le rôle `teacher` : un vrai compte admin recevait 403 ;
 * - la conversion de la ligne oubliait `shared` : un modèle dont les variables
 *   sont déclarées dans le tronc commun (297 des 642 modèles en base) ne
 *   générait plus.
 *
 * La ligne ci-dessous a la forme réelle d'un modèle importé (question
 * TinyMath #139, « Trouver le double ») : ses variables vivent dans `shared`.
 */
import { describe, it, expect, vi } from 'vitest';

const { failure } = vi.hoisted(() => ({ failure: { error: undefined as unknown } }));

// Vrai générateur ; seule sa dernière étape peut tomber en panne à la demande (L254)
vi.mock('#lib/questions/generator/correction-generator.ts', async (importOriginal) => {
	const original =
		await importOriginal<typeof import('#lib/questions/generator/correction-generator.ts')>();
	return {
		...original,
		generateCorrection: (...args: Parameters<typeof original.generateCorrection>) => {
			if (failure.error !== undefined) throw failure.error;
			return original.generateCorrection(...args);
		}
	};
});

import { POST } from '../+server';

const USER_ID = '11111111-1111-4111-8111-111111111111';
const TEMPLATE_ID = '22222222-2222-4222-8222-222222222222';

const TEMPLATE_ROW = {
	id: TEMPLATE_ID,
	title: 'Trouver le double',
	description: null,
	level: 4,
	status: 'draft',
	grades: ['CE1'],
	delay: 15,
	type: 'fill_in_blanks',
	precision: null,
	shared: { variables: [{ name: 'a', expression: '1..9|11..15|25|30|40|50|100' }] },
	variations: [
		{
			statement: 'Quel est le double de ${{a}}$ ?\n\nLe double de ${{a}}$ est $?$.',
			blanks: [{ expectedAnswer: '{{eval:2*a}}' }]
		}
	],
	options: null,
	default_display_options: null,
	test_specs: null,
	exercise_instruction: null,
	created_at: null,
	updated_at: null,
	created_by: null
};

function fakeLocals(role: string) {
	return {
		safeGetSession: async () => ({ user: { id: USER_ID } }),
		supabase: {
			from(table: string) {
				const data = table === 'profiles' ? { id: USER_ID, role } : TEMPLATE_ROW;
				return {
					select: () => ({ eq: () => ({ single: async () => ({ data, error: null }) }) })
				};
			}
		}
	};
}

async function generate(role: string) {
	const request = new Request(`http://localhost/api/questions/generate/${TEMPLATE_ID}`, {
		method: 'POST',
		headers: { 'Content-Type': 'application/json' },
		body: JSON.stringify({ seed: 42 })
	});
	return POST({ request, params: { id: TEMPLATE_ID }, locals: fakeLocals(role) } as never);
}

describe('POST /api/questions/generate/[id]', () => {
	it("génère pour un compte admin (la page d'aperçu est une page admin)", async () => {
		const response = await generate('admin');
		expect(response.status).toBe(200);
	});

	it('génère pour un compte professeur', async () => {
		const response = await generate('teacher');
		expect(response.status).toBe(200);
	});

	it('refuse un élève', async () => {
		await expect(generate('student')).rejects.toMatchObject({ status: 403 });
	});

	it('résout les variables déclarées dans `shared`', async () => {
		const response = await generate('teacher');
		const body = await response.json();

		expect(body.success).toBe(true);
		const variableA = body.instance.resolvedVariables.find((v: { name: string }) => v.name === 'a');
		const a = Number(variableA.value);
		expect([1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 25, 30, 40, 50, 100]).toContain(a);
		expect(body.instance.blanks[0].expectedAnswer).toBe(String(2 * a));
	});

	// Écart L211 : la route rendait 200 et le message brut de l'exception
	it("rend 500 sans le message de l'exception quand une panne imprévue survient", async () => {
		const locals = fakeLocals('teacher');
		const from = locals.supabase.from;
		locals.supabase.from = (table: string) => {
			if (table === 'question_templates') throw new Error('relation "secrete" does not exist');
			return from(table);
		};
		const request = new Request(`http://localhost/api/questions/generate/${TEMPLATE_ID}`, {
			method: 'POST'
		});
		const response = await POST({ request, params: { id: TEMPLATE_ID }, locals } as never);

		expect(response.status).toBe(500);
		expect(await response.json()).toEqual({ success: false, errors: ['Internal server error'] });
	});

	describe('lecture du modèle en échec (écart L253)', () => {
		function postWithReadError(readError: { code: string; message: string }) {
			const locals = fakeLocals('admin');
			const from = locals.supabase.from;
			locals.supabase.from = ((table: string) =>
				table === 'question_templates'
					? {
							select: () => ({
								eq: () => ({ single: async () => ({ data: null, error: readError }) })
							})
						}
					: from(table)) as typeof from;
			const request = new Request(`http://localhost/api/questions/generate/${TEMPLATE_ID}`, {
				method: 'POST'
			});
			return POST({ request, params: { id: TEMPLATE_ID }, locals } as never);
		}

		it('modèle absent (PGRST116) : 404', async () => {
			await expect(
				postWithReadError({ code: 'PGRST116', message: 'no rows' })
			).rejects.toMatchObject({ status: 404 });
		});

		it('panne de la base : 500 sans le détail, et le détail au journal', async () => {
			const consoleError = vi.spyOn(console, 'error').mockImplementation(() => {});
			try {
				const response = await postWithReadError({ code: '57014', message: 'délai dépassé' });

				expect(response.status).toBe(500);
				expect(await response.json()).toEqual({
					success: false,
					errors: ['Internal server error']
				});
				expect(JSON.stringify(consoleError.mock.calls)).toContain('57014');
			} finally {
				consoleError.mockRestore();
			}
		});
	});

	describe('génération en échec (écart L254)', () => {
		it("bug du générateur : 500 sans le message de l'exception", async () => {
			const consoleError = vi.spyOn(console, 'error').mockImplementation(() => {});
			failure.error = new TypeError('detail interne');
			try {
				const response = await generate('teacher');

				expect(response.status).toBe(500);
				expect(JSON.stringify(await response.json())).not.toContain('detail interne');
			} finally {
				failure.error = undefined;
				consoleError.mockRestore();
			}
		});

		it("erreur du modèle : 400 avec la raison, pour l'auteur", async () => {
			failure.error = new Error('Case 1 : règle ensemble, borne manquante');
			try {
				const response = await generate('teacher');

				expect(response.status).toBe(400);
				expect((await response.json()).errors).toEqual([
					'Case 1 : règle ensemble, borne manquante'
				]);
			} finally {
				failure.error = undefined;
			}
		});
	});
});
