/**
 * Règles du stockage : chat, images d'exercices, cartes VIP (base locale requise)
 * ===============================================================================
 *
 * Écarts L258 à L261 : douze règles d'accès existaient en prod, mais dans aucune
 * migration active. Une base recréée depuis le dépôt refusait donc tout.
 *
 * Ce que le fichier prouve :
 *   - `chat-attachments` (privé) : le prof et l'admin déposent, les participants
 *     lisent ; chacun retire les siens, et le créateur du groupe retire aussi ceux
 *     des autres (L258), quel que soit le nom du groupe ;
 *   - `exercise-images` (public) : seul le prof dépose, remplace et retire les siennes ;
 *   - `vip-card-images` (public) : seul l'admin dépose, remplace et retire.
 *
 * Un retrait refusé par la RLS est silencieux : on vérifie que le fichier est resté.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { createAuthenticatedClient } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

type Client = SupabaseClient<Database>;
type Qui = 'prof' | 'admin' | 'eleve' | 'visiteur';

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const CHAT = 'chat-attachments';
const EXERCICES = 'exercise-images';
const CARTES = 'vip-card-images';

const IMAGE = new Uint8Array([1, 2, 3]);
const AUTRE_IMAGE = new Uint8Array([1, 2, 3, 4, 5]);
const OPTIONS = { contentType: 'image/png' };

const service = createServiceRoleClient();

describe('Règles du stockage', () => {
	const clients = {} as Record<Qui, Client>;
	const ids = {} as Record<Exclude<Qui, 'visiteur'>, string>;
	const deposes: Record<string, string[]> = { [CHAT]: [], [EXERCICES]: [], [CARTES]: [] };
	const conversations: string[] = [];

	/** Chemin neuf, retiré à la fin quoi qu'il arrive. */
	function nouveauChemin(bucket: string, dossier: string): string {
		const chemin = `${dossier}/${crypto.randomUUID()}/zz-test.png`;
		deposes[bucket].push(chemin);
		return chemin;
	}

	/** Dépôt réussi par `qui` : c'est lui que le stockage note propriétaire. */
	async function deposer(qui: Qui, bucket: string, dossier: string): Promise<string> {
		const chemin = nouveauChemin(bucket, dossier);
		const { error } = await clients[qui].storage.from(bucket).upload(chemin, IMAGE, OPTIONS);
		expect(error, `${qui} n’a pas pu déposer dans ${bucket}`).toBeNull();
		return chemin;
	}

	/** Taille du fichier vue par le serveur, `null` s'il n'existe pas. */
	async function taille(bucket: string, chemin: string): Promise<number | null> {
		const { data } = await service.storage.from(bucket).download(chemin);
		return data?.size ?? null;
	}

	async function attendreDepotRefuse(qui: Qui, bucket: string, dossier: string): Promise<void> {
		const chemin = nouveauChemin(bucket, dossier);
		const { error } = await clients[qui].storage.from(bucket).upload(chemin, IMAGE, OPTIONS);
		expect(error).not.toBeNull();
		expect(await taille(bucket, chemin)).toBeNull();
	}

	async function attendreRetrait(qui: Qui, bucket: string, chemin: string): Promise<void> {
		const { data, error } = await clients[qui].storage.from(bucket).remove([chemin]);
		expect(error).toBeNull();
		expect(data).toHaveLength(1);
		expect(await taille(bucket, chemin)).toBeNull();
	}

	async function attendreRetraitRefuse(qui: Qui, bucket: string, chemin: string): Promise<void> {
		const { data, error } = await clients[qui].storage.from(bucket).remove([chemin]);
		// Une règle qui plante n'est pas un refus.
		expect(error).toBeNull();
		expect(data).toEqual([]);
		expect(await taille(bucket, chemin)).toBe(IMAGE.length);
	}

	async function attendreRemplacement(qui: Qui, bucket: string, chemin: string): Promise<void> {
		const { error } = await clients[qui].storage.from(bucket).update(chemin, AUTRE_IMAGE, OPTIONS);
		expect(error).toBeNull();
		expect(await taille(bucket, chemin)).toBe(AUTRE_IMAGE.length);
	}

	async function attendreRemplacementRefuse(
		qui: Qui,
		bucket: string,
		chemin: string
	): Promise<void> {
		const { error } = await clients[qui].storage.from(bucket).update(chemin, AUTRE_IMAGE, OPTIONS);
		expect(error).not.toBeNull();
		expect(await taille(bucket, chemin)).toBe(IMAGE.length);
	}

	/** Groupe du chat créé par `createur`, avec ses participants. */
	async function creerGroupe(
		createur: 'prof' | 'admin',
		participants: Exclude<Qui, 'visiteur'>[],
		nom = 'Révisions / 3e'
	): Promise<string> {
		const { data, error } = await service
			.from('conversations')
			.insert({ is_group: true, name: nom, created_by: ids[createur] })
			.select('id')
			.single();
		if (error) throw new Error(`Groupe non créé : ${error.message}`);
		conversations.push(data.id);
		// Un trigger peut avoir déjà inscrit le créateur.
		const { error: erreurParticipants } = await service.from('conversation_participants').upsert(
			participants.map((qui) => ({ conversation_id: data.id, user_id: ids[qui] })),
			{ onConflict: 'conversation_id,user_id' }
		);
		if (erreurParticipants) throw new Error(`Participants : ${erreurParticipants.message}`);
		return data.id;
	}

	beforeAll(async () => {
		await cleanupAllTestData();
		const prof = await TestData.profile().withRole('teacher').create();
		const admin = await TestData.profile().withRole('admin').create();
		const eleve = await TestData.profile().withRole('student').create();
		ids.prof = prof.id;
		ids.admin = admin.id;
		ids.eleve = eleve.id;
		clients.prof = await createAuthenticatedClient(prof.email);
		clients.admin = await createAuthenticatedClient(admin.email);
		clients.eleve = await createAuthenticatedClient(eleve.email);
		clients.visiteur = createClient<Database>(SUPABASE_URL, ANON_KEY, {
			auth: { persistSession: false, autoRefreshToken: false }
		});
	}, 120_000);

	afterAll(async () => {
		for (const [bucket, chemins] of Object.entries(deposes)) {
			if (chemins.length > 0) await service.storage.from(bucket).remove(chemins);
		}
		if (conversations.length > 0) {
			await service.from('conversation_participants').delete().in('conversation_id', conversations);
			await service.from('conversations').delete().in('id', conversations);
		}
		await cleanupAllTestData();
	});

	describe('pièces jointes du chat (L258, L259)', () => {
		it('le bucket est privé', async () => {
			const { data } = await service.storage.getBucket(CHAT);
			expect(data?.public).toBe(false);
		});

		it.each(['prof', 'admin'] as const)('%s dépose, puis retire le sien', async (qui) => {
			// Groupe de l'autre : seule la règle du propriétaire peut autoriser le retrait.
			const groupe = await creerGroupe(qui === 'prof' ? 'admin' : 'prof', ['prof', 'admin']);
			const chemin = await deposer(qui, CHAT, groupe);
			await attendreRetrait(qui, CHAT, chemin);
		});

		it('un élève participant lit, un visiteur non', async () => {
			const groupe = await creerGroupe('prof', ['prof', 'eleve']);
			const chemin = await deposer('prof', CHAT, groupe);

			const lecture = await clients.eleve.storage.from(CHAT).download(chemin);
			expect(lecture.data?.size).toBe(IMAGE.length);
			const refus = await clients.visiteur.storage.from(CHAT).download(chemin);
			expect(refus.data).toBeNull();
		});

		it('un élève hors du groupe ne lit pas', async () => {
			const groupe = await creerGroupe('prof', ['prof', 'admin']);
			const chemin = await deposer('prof', CHAT, groupe);
			const { data } = await clients.eleve.storage.from(CHAT).download(chemin);
			expect(data).toBeNull();
		});

		it.each(['eleve', 'visiteur'] as const)(
			'%s ne dépose, ne remplace ni ne retire rien',
			async (qui) => {
				const groupe = await creerGroupe('prof', ['prof', 'eleve']);
				await attendreDepotRefuse(qui, CHAT, groupe);
				const chemin = await deposer('prof', CHAT, groupe);
				await attendreRemplacementRefuse(qui, CHAT, chemin);
				await attendreRetraitRefuse(qui, CHAT, chemin);
			}
		);

		it.each([
			['prof', 'admin'],
			['admin', 'prof']
		] as const)('%s retire de son groupe le fichier déposé par %s', async (createur, deposant) => {
			const groupe = await creerGroupe(createur, ['prof', 'admin']);
			const chemin = await deposer(deposant, CHAT, groupe);
			await attendreRetrait(createur, CHAT, chemin);
		});

		it('le prof ne retire pas le fichier de l’admin dans le groupe de l’admin', async () => {
			const groupe = await creerGroupe('admin', ['prof', 'admin']);
			const chemin = await deposer('admin', CHAT, groupe);
			await attendreRetraitRefuse('prof', CHAT, chemin);
		});

		// L'ancienne règle lisait le nom du groupe : ce nom-là ouvrait tous les fichiers lus.
		it('un groupe nommé par son propre identifiant n’ouvre pas les autres groupes', async () => {
			const groupeAdmin = await creerGroupe('admin', ['prof', 'admin']);
			const groupeProf = await creerGroupe('prof', ['prof']);
			const { data } = await service
				.from('conversations')
				.update({ name: `${groupeProf}/x` })
				.eq('id', groupeProf)
				.select('id');
			expect(data).toHaveLength(1);
			const chemin = await deposer('admin', CHAT, groupeAdmin);
			await attendreRetraitRefuse('prof', CHAT, chemin);
		});
	});

	describe('images d’exercices (L260)', () => {
		it('le prof dépose, remplace et retire la sienne', async () => {
			const chemin = await deposer('prof', EXERCICES, ids.prof);
			await attendreRemplacement('prof', EXERCICES, chemin);
			await attendreRetrait('prof', EXERCICES, chemin);
		});

		it.each(['admin', 'eleve', 'visiteur'] as const)(
			'%s ne dépose, ne remplace ni ne retire rien',
			async (qui) => {
				await attendreDepotRefuse(qui, EXERCICES, 'zz-test');
				const chemin = await deposer('prof', EXERCICES, ids.prof);
				await attendreRemplacementRefuse(qui, EXERCICES, chemin);
				await attendreRetraitRefuse(qui, EXERCICES, chemin);
			}
		);

		it('le prof ne remplace ni ne retire une image qu’il n’a pas déposée', async () => {
			const chemin = nouveauChemin(EXERCICES, 'zz-test');
			const depot = await service.storage.from(EXERCICES).upload(chemin, IMAGE, OPTIONS);
			expect(depot.error).toBeNull();
			await attendreRemplacementRefuse('prof', EXERCICES, chemin);
			await attendreRetraitRefuse('prof', EXERCICES, chemin);
		});

		it('un visiteur lit', async () => {
			const chemin = await deposer('prof', EXERCICES, ids.prof);
			const dossier = chemin.slice(0, chemin.lastIndexOf('/'));
			const { data } = await clients.visiteur.storage.from(EXERCICES).list(dossier);
			expect(data?.map((fichier) => fichier.name)).toEqual(['zz-test.png']);
		});
	});

	describe('images des cartes VIP (L261)', () => {
		it('l’admin dépose, remplace et retire, même un fichier du serveur', async () => {
			const chemin = await deposer('admin', CARTES, 'zz-test');
			await attendreRemplacement('admin', CARTES, chemin);
			await attendreRetrait('admin', CARTES, chemin);

			const duServeur = nouveauChemin(CARTES, 'zz-test');
			const depot = await service.storage.from(CARTES).upload(duServeur, IMAGE, OPTIONS);
			expect(depot.error).toBeNull();
			await attendreRetrait('admin', CARTES, duServeur);
		});

		it.each(['prof', 'eleve', 'visiteur'] as const)(
			'%s ne dépose, ne remplace ni ne retire rien',
			async (qui) => {
				await attendreDepotRefuse(qui, CARTES, 'zz-test');
				const chemin = await deposer('admin', CARTES, 'zz-test');
				await attendreRemplacementRefuse(qui, CARTES, chemin);
				await attendreRetraitRefuse(qui, CARTES, chemin);
			}
		);

		it('un visiteur lit', async () => {
			const chemin = await deposer('admin', CARTES, 'zz-test');
			const dossier = chemin.slice(0, chemin.lastIndexOf('/'));
			const { data } = await clients.visiteur.storage.from(CARTES).list(dossier);
			expect(data?.map((fichier) => fichier.name)).toEqual(['zz-test.png']);
		});
	});
});
