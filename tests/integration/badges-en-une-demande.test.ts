/**
 * Badges des points en UNE demande à la base (`my_point_badges`)
 * ==============================================================
 *
 * Chantier `badges-legers`, Q2 : la tuile « Ma progression », la Chatterie et la
 * Descente demandaient les badges en 10 à 30 paquets (tags, puis cartes, par lots
 * de 100). La fonction `my_point_badges` rend en un appel le badge de L'ÉLÈVE
 * CONNECTÉ pour une liste de points, avec ses propres droits (`security invoker`).
 *
 * Ce fichier prouve, avec de vrais comptes :
 *   - mêmes badges que la règle TypeScript (`templateToBadge` + `worstBadge`), cas
 *     par cas : `new`, `learning` / `relearning` / `review` dus ou non, point sans
 *     modèle, modèle sans carte, plusieurs modèles (le pire l'emporte), carte d'un
 *     autre élève, carte « custom » de même identifiant, modèle tagué sur deux
 *     points ;
 *   - `computePointBadges` rend la même chose, passée par la fonction ;
 *   - personne ne lit rien de plus : l'élève B, sur les points de A, ne voit que
 *     « non commencée » ; le prof de A, à qui la RLS ouvre les cartes de A, n'en
 *     tire rien ; un visiteur anonyme est refusé ; une liste de plus de 5 000
 *     points est refusée.
 *
 * DOIVENT échouer sans la migration 20261218162629.
 *
 * `pnpm db:start` puis `pnpm test:integration`.
 *
 * @vitest-environment node
 */

import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import { createFakeTemplate } from '../helpers/competence-referentiel.helpers';
import {
	computePointBadges,
	computeStudentPointBadges,
	templateToBadge,
	worstBadge,
	type CurriculumPointBadge
} from '#lib/server/srs/curriculum-point-badge.ts';

// ============================================================================
// TYPES
// ============================================================================

type Client = SupabaseClient<Database>;
type CardState = 'new' | 'learning' | 'review' | 'relearning';

interface CardSpec {
	state: CardState;
	/** Décalage de `next_review` par rapport à maintenant, en jours (négatif = due). */
	days: number;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const TAG = `itest-badges-une-${Date.now().toString(36)}`;
const DAY_MS = 86_400_000;

/**
 * Chaque point : les cartes de l'élève A sur ses modèles (un modèle par carte), et
 * le badge attendu. Les dates sont à au moins un jour de maintenant : la frontière
 * « due » exacte est prouvée par les tests de `templateToBadge`.
 */
const CASES: Record<string, { cards: CardSpec[]; expected: CurriculumPointBadge }> = {
	nouvelle_due: { cards: [{ state: 'new', days: -3 }], expected: 'en_apprentissage' },
	nouvelle_a_venir: { cards: [{ state: 'new', days: 3 }], expected: 'en_apprentissage' },
	learning_due: { cards: [{ state: 'learning', days: -1 }], expected: 'a_renforcer' },
	learning_a_venir: { cards: [{ state: 'learning', days: 1 }], expected: 'en_apprentissage' },
	relearning_due: { cards: [{ state: 'relearning', days: -1 }], expected: 'a_remedier' },
	relearning_a_venir: { cards: [{ state: 'relearning', days: 2 }], expected: 'en_apprentissage' },
	review_due: { cards: [{ state: 'review', days: -5 }], expected: 'a_renforcer' },
	review_a_venir: { cards: [{ state: 'review', days: 10 }], expected: 'acquise_en_memoire' },
	pire_l_emporte: {
		cards: [
			{ state: 'review', days: 10 },
			{ state: 'relearning', days: -1 },
			{ state: 'learning', days: -1 }
		],
		expected: 'a_remedier'
	},
	acquise_et_apprentissage: {
		cards: [
			{ state: 'review', days: 10 },
			{ state: 'learning', days: 2 }
		],
		expected: 'en_apprentissage'
	}
};

// ============================================================================
// VARIABLES
// ============================================================================

const service = createServiceRoleClient();

let eleveA: Client;
let eleveAId: string;
let eleveB: Client;
let eleveBId: string;
let prof: Client;

const pointIds: Record<string, string> = {};
const templateIds: string[] = [];
let nodeId: string;

// ============================================================================
// FONCTIONS
// ============================================================================

async function clientFor(email: string): Promise<Client> {
	const client = createClient<Database>(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

async function insertNode(kind: string, name: string, parentId: string | null): Promise<string> {
	const { data, error } = await service
		.from('classification_nodes')
		.insert({ kind, name: `${TAG} ${name}`, parent_id: parentId })
		.select('id')
		.single();
	if (error || !data) throw new Error(`décor : nœud ${name} : ${error?.message}`);
	return data.id;
}

async function insertPoint(label: string, grade = '2'): Promise<string> {
	const { data, error } = await service
		.from('curriculum_points')
		.insert({
			kind: 'savoir_faire',
			name: `${TAG} ${label}`,
			code: `${TAG}-${label}`,
			grade,
			node_id: nodeId
		})
		.select('id')
		.single();
	if (error || !data) throw new Error(`décor : point ${label} : ${error?.message}`);
	pointIds[label] = data.id;
	return data.id;
}

/** Un modèle rangé dans le nœud des points, tagué sur `pointId`. */
async function taggedTemplate(pointId: string): Promise<string> {
	const templateId = await createFakeTemplate(service, eleveAId);
	templateIds.push(templateId);
	const ranged = await service
		.from('question_templates')
		.update({ classification_node_id: nodeId })
		.eq('id', templateId)
		.select('id');
	if (ranged.error || ranged.data?.length !== 1) {
		throw new Error(`décor : rangement : ${ranged.error?.message}`);
	}
	const { error } = await service
		.from('question_template_points')
		.insert({ template_id: templateId, point_id: pointId });
	if (error) throw new Error(`décor : tag : ${error.message}`);
	return templateId;
}

/** Tague aussi `templateId` (déjà rangé dans le nœud) sur un second point. */
async function tagAlso(templateId: string, pointId: string): Promise<void> {
	const { error } = await service
		.from('question_template_points')
		.insert({ template_id: templateId, point_id: pointId });
	if (error) throw new Error(`décor : second tag : ${error.message}`);
}

async function insertCard(
	userId: string,
	templateId: string,
	card: CardSpec,
	type: 'template' | 'custom' = 'template'
): Promise<void> {
	const { error } = await service.from('srs_card_stats').insert({
		user_id: userId,
		card_reference_type: type,
		card_reference_id: templateId,
		state: card.state,
		next_review: new Date(Date.now() + card.days * DAY_MS).toISOString()
	});
	if (error) throw new Error(`décor : carte : ${error.message}`);
}

/** Badges rendus par la fonction en base, complétés « non commencée » comme le serveur. */
async function rpcBadges(client: Client, ids: string[]): Promise<Record<string, string>> {
	const { data, error } = await client.rpc('my_point_badges', { p_point_ids: ids });
	if (error) throw new Error(`my_point_badges : ${error.message}`);
	const out: Record<string, string> = {};
	for (const id of ids) out[id] = 'non_commencee';
	for (const row of data ?? []) out[row.point_id] = row.badge;
	return out;
}

/**
 * Le badge attendu selon la règle TypeScript, lu HORS RLS (client service) sur les
 * cartes de `userId` : ce que rendait l'ancien calcul pour cet élève.
 */
async function typescriptBadges(userId: string, ids: string[]): Promise<Record<string, string>> {
	const tags = await service
		.from('question_template_points')
		.select('point_id, template_id')
		.in('point_id', ids);
	if (tags.error) throw new Error(`relecture tags : ${tags.error.message}`);
	const cards = await service
		.from('srs_card_stats')
		.select('card_reference_id, state, next_review')
		.eq('user_id', userId)
		.eq('card_reference_type', 'template')
		.in('card_reference_id', templateIds);
	if (cards.error) throw new Error(`relecture cartes : ${cards.error.message}`);

	const now = Date.now();
	const out: Record<string, string> = {};
	for (const id of ids) {
		const badges = tags.data
			.filter((t) => t.point_id === id)
			.flatMap((t) => cards.data.filter((c) => c.card_reference_id === t.template_id))
			.map((c) => templateToBadge(c.state as CardState, c.next_review, now));
		out[id] = worstBadge(badges);
	}
	return out;
}

// ============================================================================
// SUITE
// ============================================================================

describe('my_point_badges : les badges en une demande, aux droits de l’élève', () => {
	beforeAll(async () => {
		await cleanupAllTestData();

		const profilA = await TestData.profile().withRole('student').create();
		const profilB = await TestData.profile().withRole('student').create();
		eleveAId = profilA.id;
		eleveBId = profilB.id;
		eleveA = await clientFor(profilA.email);
		eleveB = await clientFor(profilB.email);

		// Le prof de A : la RLS lui ouvre les cartes de A
		const profilProf = await TestData.profile().withRole('teacher').create();
		prof = await clientFor(profilProf.email);
		const cls = await TestData.class().create();
		const membre = await service
			.from('class_members')
			.insert({ class_id: cls.id, student_id: eleveAId, status: 'active' })
			.select('student_id');
		if (membre.error || membre.data?.length !== 1) {
			throw new Error(`décor : classe : ${membre.error?.message}`);
		}

		const branche = await insertNode('branch', 'branche', null);
		nodeId = await insertNode('notion', 'notion', branche);

		for (const [label, spec] of Object.entries(CASES)) {
			const pointId = await insertPoint(label);
			for (const card of spec.cards) {
				await insertCard(eleveAId, await taggedTemplate(pointId), card);
			}
		}

		// Un même modèle tagué sur deux points (deux niveaux : un point par programme au
		// plus) : sa carte compte pour les deux
		const partage = await taggedTemplate(await insertPoint('partage_1'));
		await tagAlso(partage, await insertPoint('partage_2', '3'));
		await insertCard(eleveAId, partage, { state: 'review', days: -2 });

		// Point sans aucun modèle
		await insertPoint('sans_modele');
		// Modèle tagué, aucune carte
		await taggedTemplate(await insertPoint('sans_carte'));
		// Seul B a une carte (relearning due) : pour A, rien
		await insertCard(eleveBId, await taggedTemplate(await insertPoint('carte_de_b')), {
			state: 'relearning',
			days: -1
		});
		// Carte « custom » de même identifiant que le modèle : ne compte pas
		await insertCard(
			eleveAId,
			await taggedTemplate(await insertPoint('carte_custom')),
			{ state: 'relearning', days: -1 },
			'custom'
		);
	});

	afterAll(async () => {
		const pg = await getPostgresClient();
		await pg
			.query('delete from public.srs_card_stats where card_reference_id = any($1::uuid[])', [
				templateIds
			])
			.catch(() => undefined);
		await pg
			.query('delete from public.question_template_points where template_id = any($1::uuid[])', [
				templateIds
			])
			.catch(() => undefined);
		await pg
			.query('delete from public.question_templates where id = any($1::uuid[])', [templateIds])
			.catch(() => undefined);
		await pg
			.query('delete from public.curriculum_points where code like $1', [`${TAG}%`])
			.catch(() => undefined);
		for (const kind of ['notion', 'branch']) {
			await pg
				.query('delete from public.classification_nodes where kind = $1 and name like $2', [
					kind,
					`${TAG}%`
				])
				.catch(() => undefined);
		}
		await cleanupAllTestData();
	});

	it('rend, cas par cas, le badge attendu', async () => {
		const got = await rpcBadges(eleveA, Object.values(pointIds));
		for (const [label, spec] of Object.entries(CASES)) {
			expect({ label, badge: got[pointIds[label]] }).toEqual({ label, badge: spec.expected });
		}
		for (const label of ['partage_1', 'partage_2']) {
			expect({ label, badge: got[pointIds[label]] }).toEqual({ label, badge: 'a_renforcer' });
		}
		for (const label of ['sans_modele', 'sans_carte', 'carte_de_b', 'carte_custom']) {
			expect({ label, badge: got[pointIds[label]] }).toEqual({ label, badge: 'non_commencee' });
		}
	});

	it('rend les mêmes badges que la règle TypeScript (templateToBadge + worstBadge)', async () => {
		const ids = Object.values(pointIds);
		expect(await rpcBadges(eleveA, ids)).toEqual(await typescriptBadges(eleveAId, ids));
		expect(await rpcBadges(eleveB, ids)).toEqual(await typescriptBadges(eleveBId, ids));
	});

	it('computePointBadges passe par la fonction et rend la même chose', async () => {
		const ids = Object.values(pointIds);
		const badges = await computePointBadges(eleveA, ids, { onError: 'throw' });
		expect(Object.fromEntries(badges)).toEqual(await typescriptBadges(eleveAId, ids));
	});

	it('ne rend une ligne que pour les points où l’élève a au moins une carte', async () => {
		const { data, error } = await eleveA.rpc('my_point_badges', {
			p_point_ids: Object.values(pointIds)
		});
		expect(error).toBeNull();
		expect(new Set(data?.map((r) => r.point_id))).toEqual(
			new Set([...Object.keys(CASES), 'partage_1', 'partage_2'].map((label) => pointIds[label]))
		);
	});

	it('B ne lit rien des cartes de A : sur les points de A, que du « non commencée »', async () => {
		const ids = Object.keys(CASES).map((label) => pointIds[label]);
		const { data, error } = await eleveB.rpc('my_point_badges', { p_point_ids: ids });
		expect(error).toBeNull();
		expect(data).toEqual([]);
		// Témoin : B voit bien sa propre carte
		const sienne = await rpcBadges(eleveB, [pointIds.carte_de_b]);
		expect(sienne[pointIds.carte_de_b]).toBe('a_remedier');
	});

	it('le prof de A, qui lit les cartes de A, n’en tire aucun badge : la fonction ne lit que les siennes', async () => {
		// Témoin : la RLS lui ouvre bien les cartes de A
		const cartes = await prof.from('srs_card_stats').select('id').eq('user_id', eleveAId);
		expect(cartes.error).toBeNull();
		expect(cartes.data?.length).toBeGreaterThan(0);

		const { data, error } = await prof.rpc('my_point_badges', {
			p_point_ids: Object.values(pointIds)
		});
		expect(error).toBeNull();
		expect(data).toEqual([]);
	});

	it('plus de 5 000 points : refusé (borne de la liste)', async () => {
		const ids = Array.from({ length: 5001 }, () => crypto.randomUUID());
		const { data, error } = await eleveA.rpc('my_point_badges', { p_point_ids: ids });
		expect(data).toBeNull();
		expect(error?.code).toBe('22023');
	});

	it('un visiteur anonyme est refusé', async () => {
		const anon = createClient<Database>(SUPABASE_URL, ANON_KEY, {
			auth: { persistSession: false, autoRefreshToken: false }
		});
		const { data, error } = await anon.rpc('my_point_badges', {
			p_point_ids: Object.values(pointIds)
		});
		expect(data).toBeNull();
		expect(error?.code).toBe('42501');
	});

	it('modèle repassé en brouillon : l’élève et son prof voient le même badge (lot rls-lecture)', async () => {
		// L'élève ne lit plus les liens des brouillons (20261219060937) : la vue du prof
		// ne doit pas compter, elle non plus, la carte due d'un modèle repassé en brouillon.
		const pointId = await insertPoint('repasse_brouillon');
		const publie = await taggedTemplate(pointId);
		const brouillon = await taggedTemplate(pointId);
		await insertCard(eleveAId, publie, { state: 'review', days: 10 });
		await insertCard(eleveAId, brouillon, { state: 'review', days: -5 });
		const repasse = await service
			.from('question_templates')
			.update({ status: 'draft' })
			.eq('id', brouillon)
			.select('id');
		expect(repasse.data).toHaveLength(1);

		const vueEleve = await rpcBadges(eleveA, [pointId]);
		const vueProf = await computeStudentPointBadges(prof, eleveAId, [pointId], {
			onError: 'throw'
		});
		expect(vueEleve[pointId]).toBe('acquise_en_memoire');
		expect(vueProf.get(pointId)).toBe('acquise_en_memoire');
	});

	it('une liste vide rend une liste vide', async () => {
		const { data, error } = await eleveA.rpc('my_point_badges', { p_point_ids: [] });
		expect(error).toBeNull();
		expect(data).toEqual([]);
	});
});
