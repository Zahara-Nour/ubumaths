/**
 * search_users_unaccent — classes ACTIVES seulement (base locale requise)
 * =======================================================================
 *
 * Retirer un élève d'une classe archive son inscription. La recherche de
 * l'admin agrégeait toutes les inscriptions : la classe quittée restait en
 * étiquette dans la fiche de l'élève, même après rechargement.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

/** Nom de famille assez rare pour que la recherche ne trouve que nos élèves. */
const NOM = 'Zorglubequitte';

/** Client de service : ensemencement et constats, jamais un appel testé. */
const service = createServiceRoleClient();

async function clientFor(email: string): Promise<SupabaseClient<Database>> {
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

async function insert(table: string, row: Record<string, unknown>): Promise<string> {
	const { data, error } = await service
		.from(table as never)
		.insert(row as never)
		.select('id')
		.single();
	if (error) throw new Error(`${table}: ${error.message}`);
	return (data as { id: string }).id;
}

describe('search_users_unaccent : classes de l’élève', () => {
	let ecole: string;
	let classeQuittee: string;
	let classeActuelle: string;
	let eleveDeuxClasses: string;
	let eleveSansClasseActive: string;
	let admin: SupabaseClient<Database>;
	let prof: SupabaseClient<Database>;

	async function nouvelEleve(prenom: string): Promise<string> {
		const profil = await TestData.profile().withRole('student').create();
		const { error } = await service
			.from('profiles')
			.update({ firstname: prenom, lastname: NOM, school_id: ecole })
			.eq('id', profil.id);
		expect(error).toBeNull();
		return profil.id;
	}

	async function inscrire(classeId: string, eleveId: string, status: 'active' | 'archived') {
		const { error } = await service
			.from('class_members')
			.insert({ class_id: classeId, student_id: eleveId, status });
		expect(error).toBeNull();
	}

	beforeAll(async () => {
		await cleanupAllTestData();

		admin = await clientFor((await TestData.profile().withRole('admin').create()).email);
		prof = await clientFor((await TestData.profile().withRole('teacher').create()).email);

		ecole = await insert('schools', {
			name: 'Lycée recherche ZZ',
			city: 'Ville ZZ',
			country: 'France'
		});
		const annee = await insert('school_years', {
			school_id: ecole,
			name: '2026-2027 recherche ZZ',
			start_date: '2026-08-31',
			end_date: '2099-07-15',
			is_active: true
		});
		const classe = (nom: string, code: string) =>
			insert('classes', {
				name: nom,
				school_id: ecole,
				school_year_id: annee,
				join_code: code,
				is_active: true
			});
		classeQuittee = await classe('Classe quittée ZZ', 'ZZR001');
		classeActuelle = await classe('Classe actuelle ZZ', 'ZZR002');

		eleveDeuxClasses = await nouvelEleve('Alpha');
		await inscrire(classeQuittee, eleveDeuxClasses, 'archived');
		await inscrire(classeActuelle, eleveDeuxClasses, 'active');

		eleveSansClasseActive = await nouvelEleve('Beta');
		await inscrire(classeQuittee, eleveSansClasseActive, 'archived');
	});

	afterAll(async () => {
		await service.from('schools').delete().eq('id', ecole);
		await cleanupAllTestData();
	});

	async function chercher() {
		const { data, error } = await admin.rpc('search_users_unaccent', { search_term: NOM });
		expect(error).toBeNull();
		return new Map((data ?? []).map((u) => [u.id, u.class_ids]));
	}

	it('la classe quittée (inscription archivée) n’est pas dans ses classes', async () => {
		const classes = await chercher();
		expect(classes.get(eleveDeuxClasses)).toEqual([classeActuelle]);
	});

	it('un élève qui n’a plus de classe active reste trouvé, sans classe', async () => {
		const classes = await chercher();
		expect(classes.has(eleveSansClasseActive)).toBe(true);
		expect(classes.get(eleveSansClasseActive)).toEqual([]);
	});

	it('garde inchangée : un prof est refusé (42501)', async () => {
		const { error } = await prof.rpc('search_users_unaccent', { search_term: NOM });
		expect(error?.code).toBe('42501');
	});
});
