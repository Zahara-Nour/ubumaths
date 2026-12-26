/**
 * L'ordre des chapitres d'une classe (base locale requise)
 * ========================================================
 *
 * Chantier `ordre-chapitres` (docs/wip/ordre-chapitres-progress.md) :
 *
 * - un chapitre ajouté depuis un modèle se range EN DERNIER, comme un chapitre
 *   créé à la main (il arrivait au rang 0, ex aequo avec les autres, et chaque
 *   page les départageait à sa façon) ;
 * - l'action `reorder` de la page des chapitres enregistre l'ordre glissé par le
 *   professeur, sans jamais déplacer le chapitre d'une autre classe ;
 * - à rang égal, la liste du professeur départage par identifiant, comme le
 *   lien du cours (`get_class_course_by_share_token` : `display_order, id`).
 *
 * Tout passe par les droits RÉELS du professeur ; le service ne sert qu'au
 * décor et aux constats.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll, vi } from 'vitest';
import type { SupabaseClient, User } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { createAuthenticatedClient } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import { present } from '../helpers/present';
import { createChapter, getTeacherChapters } from '#lib/server/chapters.ts';
import { instantiateTemplate } from '#lib/server/chapter-templates.ts';
import { actions } from '../../src/routes/(protected)/dashboard/teacher/cours/[classId]/+page.server';

// Le client service des modules serveur lit process.env (qui peut viser la prod
// via .env) : on le branche explicitement sur la base LOCALE de test.
vi.mock('#lib/server/serviceRoleClient.ts', async () => {
	const helpers = await import('../helpers/database/trigger-test-helpers');
	return { createServiceRoleClient: helpers.createServiceRoleClient };
});

// Types
type ReorderEvent = Parameters<NonNullable<typeof actions.reorder>>[0];

// Variables
const service = createServiceRoleClient();

// Functions
async function insert<T extends keyof Database['public']['Tables']>(
	client: SupabaseClient<Database>,
	table: T,
	row: Database['public']['Tables'][T]['Insert']
): Promise<string> {
	const { data, error } = await client
		.from(table as never)
		.insert(row as never)
		.select('id')
		.single();
	if (error) throw new Error(`${String(table)}: ${error.message}`);
	return (data as { id: string }).id;
}

function buildLocals(client: SupabaseClient<Database>, userId: string): App.Locals {
	const user = { id: userId } as User;
	return {
		supabase: client as unknown as App.Locals['supabase'],
		safeGetSession: vi.fn().mockResolvedValue({ user }),
		user,
		profile: { id: userId, role: 'teacher' },
		requestId: crypto.randomUUID()
	} as unknown as App.Locals;
}

/** Les chapitres d'une classe, dans l'ordre enregistré (lu par le service). */
async function ordreEnBase(classId: string): Promise<{ id: string; display_order: number }[]> {
	const { data, error } = await service
		.from('class_chapters')
		.select('id, display_order')
		.eq('class_id', classId)
		.order('display_order')
		.order('id');
	expect(error).toBeNull();
	return data ?? [];
}

describe('ordre des chapitres d’une classe', () => {
	let prof: SupabaseClient<Database>;
	let profId: string;
	let classeA: string;
	let classeB: string;
	let modele: string;
	let chapManuel: string;
	let chapModele1: string;
	let chapModele2: string;
	let chapAutreClasse: string;

	/** Appelle l'action `reorder` comme le ferait la page (formulaire, champ `order`). */
	async function reorder(classId: string, order: unknown) {
		const body = new FormData();
		body.set('order', typeof order === 'string' ? order : JSON.stringify(order));
		const event = {
			request: new Request('http://localhost/', { method: 'POST', body }),
			locals: buildLocals(prof, profId),
			params: { classId }
		} as unknown as ReorderEvent;
		return present(actions.reorder)(event);
	}

	beforeAll(async () => {
		await cleanupAllTestData();

		const p = await TestData.profile().withRole('teacher').create();
		profId = p.id;
		prof = await createAuthenticatedClient(p.email);

		const ecole = await insert(service, 'schools', {
			name: 'Lycée ordre ZZ',
			city: 'Testville',
			country: 'France'
		});
		const annee = await insert(service, 'school_years', {
			school_id: ecole,
			name: 'Année ordre ZZ',
			start_date: new Date(Date.now() - 30 * 86_400_000).toISOString().slice(0, 10),
			end_date: new Date(Date.now() + 300 * 86_400_000).toISOString().slice(0, 10),
			is_active: true
		});
		const classe = (nom: string, code: string) =>
			insert(service, 'classes', {
				name: nom,
				school_id: ecole,
				school_year_id: annee,
				join_code: code,
				is_active: true
			});
		classeA = await classe('1SPE ordre A ZZ', 'ZZORA1');
		classeB = await classe('1SPE ordre B ZZ', 'ZZORB1');

		modele = await insert(prof, 'chapter_templates', {
			created_by: profId,
			title: 'Suites ZZ',
			status: 'published'
		});

		chapAutreClasse = await insert(service, 'class_chapters', {
			class_id: classeB,
			title: 'Chapitre de B ZZ',
			display_order: 7
		});
	});

	afterAll(async () => {
		await cleanupAllTestData();
	});

	it('un chapitre ajouté depuis un modèle se range après les autres', async () => {
		const manuel = await createChapter(
			{ classId: classeA, title: 'Second degré ZZ', isVisible: true },
			prof
		);
		expect(manuel.error).toBeNull();
		chapManuel = present(manuel.data).id;

		const m1 = await instantiateTemplate(
			{ templateId: modele, classId: classeA, isVisible: true },
			profId,
			prof
		);
		expect(m1.error).toBeNull();
		chapModele1 = present(m1.data).chapterId;

		const m2 = await instantiateTemplate(
			{ templateId: modele, classId: classeA, title: 'Suites bis ZZ', isVisible: true },
			profId,
			prof
		);
		expect(m2.error).toBeNull();
		chapModele2 = present(m2.data).chapterId;

		expect(await ordreEnBase(classeA)).toEqual([
			{ id: chapManuel, display_order: 0 },
			{ id: chapModele1, display_order: 1 },
			{ id: chapModele2, display_order: 2 }
		]);
	});

	it('l’action reorder enregistre l’ordre glissé', async () => {
		const result = await reorder(classeA, [chapModele2, chapManuel, chapModele1]);
		expect(result).toEqual({ success: true, action: 'reorder' });

		expect(await ordreEnBase(classeA)).toEqual([
			{ id: chapModele2, display_order: 0 },
			{ id: chapManuel, display_order: 1 },
			{ id: chapModele1, display_order: 2 }
		]);
	});

	it('refuse un chapitre d’une autre classe, sans le déplacer', async () => {
		const result = await reorder(classeA, [chapAutreClasse, chapManuel, chapModele1, chapModele2]);
		expect(result).toMatchObject({ status: 409 });

		expect(await ordreEnBase(classeB)).toEqual([{ id: chapAutreClasse, display_order: 7 }]);
		// Rien n'a bougé dans A non plus : le refus précède toute écriture.
		expect((await ordreEnBase(classeA)).map((c) => c.id)).toEqual([
			chapModele2,
			chapManuel,
			chapModele1
		]);
	});

	it('refuse une liste incomplète (onglet périmé), sans rien écrire', async () => {
		const result = await reorder(classeA, [chapModele1, chapManuel]);
		expect(result).toMatchObject({ status: 409 });
		expect((await ordreEnBase(classeA)).map((c) => c.id)).toEqual([
			chapModele2,
			chapManuel,
			chapModele1
		]);
	});

	it('refuse un élève', async () => {
		const e = await TestData.profile().withRole('student').create();
		const eleve = await createAuthenticatedClient(e.email);
		const body = new FormData();
		body.set('order', JSON.stringify([chapManuel, chapModele1, chapModele2]));
		const user = { id: e.id } as User;
		const event = {
			request: new Request('http://localhost/', { method: 'POST', body }),
			locals: {
				supabase: eleve as unknown as App.Locals['supabase'],
				safeGetSession: vi.fn().mockResolvedValue({ user }),
				user,
				profile: { id: e.id, role: 'student' },
				requestId: crypto.randomUUID()
			} as unknown as App.Locals,
			params: { classId: classeA }
		} as unknown as ReorderEvent;

		await expect(present(actions.reorder)(event)).rejects.toMatchObject({ status: 403 });
		expect((await ordreEnBase(classeA)).map((c) => c.id)).toEqual([
			chapModele2,
			chapManuel,
			chapModele1
		]);
	});

	it('refuse un ordre illisible ou en double', async () => {
		expect(await reorder(classeA, 'pas du json')).toMatchObject({ status: 400 });
		expect(await reorder(classeA, [chapManuel, chapManuel])).toMatchObject({ status: 400 });
		expect(await reorder(classeA, [])).toMatchObject({ status: 400 });
	});

	it('à rang égal, la liste du professeur départage par identifiant', async () => {
		const x = await insert(service, 'class_chapters', {
			class_id: classeB,
			title: 'Ex aequo 1 ZZ',
			display_order: 7
		});
		const y = await insert(service, 'class_chapters', {
			class_id: classeB,
			title: 'Ex aequo 2 ZZ',
			display_order: 7
		});

		const { data, error } = await getTeacherChapters(profId, prof, classeB);
		expect(error).toBeNull();
		expect(data.map((c) => c.id)).toEqual([chapAutreClasse, x, y].sort());
	});
});
