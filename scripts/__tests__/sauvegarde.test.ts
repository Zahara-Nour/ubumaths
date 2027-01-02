/**
 * Règles de la sauvegarde de nuit (scripts/sauvegarde/regles.ts).
 */
import { describe, expect, it } from 'vitest';
import {
	CompteurDeLignes,
	controler,
	dernierJour,
	dossiersPerimes,
	ecarts,
	estUnJour,
	estUnManifeste,
	estUnResultat,
	FiltreDeTables,
	jetonLu,
	lignesDeRequete,
	lireLesArguments,
	lireLesRepetitions,
	masquerLaValeur,
	derniereJoueeReussie,
	phraseDeReussite,
	repetitionDue,
	repetitionEnRetard,
	resume,
	sqlAvantLesDonnees,
	sqlDeComptages,
	tablesIncompatibles,
	tablesVides,
	type Manifeste
} from '../sauvegarde/regles';

const DUMP = [
	'SET session_replication_role = replica;',
	'',
	'COPY "auth"."users" ("id", "email") FROM stdin;',
	'1\ta@exemple.test',
	'2\tb@exemple.test',
	'\\.',
	'',
	'COPY "public"."profiles" ("id", "bio") FROM stdin;',
	'1\tCOPY "public"."piege" ("id") FROM stdin;',
	'2\t\\\\.',
	'3\t-- PostgreSQL database dump complete',
	'\\.',
	'',
	'COPY "public"."vide" ("id") FROM stdin;',
	'\\.',
	'',
	'SELECT pg_catalog.setval(\'"public"."x_seq"\', 5, true);',
	'--',
	'-- PostgreSQL database dump complete',
	'--',
	'RESET ALL;',
	''
].join('\n');

function manifeste(
	date: string,
	tables: Record<string, number>,
	fichiers = 10,
	suspect: string[] = []
): Manifeste {
	return {
		version: 1,
		date,
		heure: `${date}T01:00:00.000Z`,
		source: 'prod',
		tables,
		colonnes: { 'auth.users': ['id', 'email'] },
		fichiers: { 'question-images': { nombre: fichiers, octets: fichiers * 1000 } },
		horsPublic: { declencheurs: 2, regles: 30 },
		taches: 8,
		migrations: 900,
		chiffres: { 'donnees.sql.gpg': { octets: 5 * 1024 * 1024, sha256: 'abc' } },
		suspect
	};
}

describe('CompteurDeLignes', () => {
	it('compte les lignes de chaque table, table vide comprise', () => {
		const compteur = new CompteurDeLignes();
		compteur.ajouter(DUMP);
		compteur.terminer();
		expect(compteur.tables).toEqual({ 'auth.users': 2, 'public.profiles': 3, 'public.vide': 0 });
		expect(compteur.complet).toBe(true);
	});

	it('donne les mêmes comptes quel que soit le découpage du flux', () => {
		for (const pas of [1, 7, 64]) {
			const compteur = new CompteurDeLignes();
			for (let i = 0; i < DUMP.length; i += pas) compteur.ajouter(DUMP.slice(i, i + pas));
			compteur.terminer();
			expect(compteur.tables).toEqual({ 'auth.users': 2, 'public.profiles': 3, 'public.vide': 0 });
			expect(compteur.complet).toBe(true);
		}
	});

	it('ne prend pas une donnée pour un début de table ni pour la fin du dump', () => {
		const compteur = new CompteurDeLignes();
		compteur.ajouter(DUMP);
		compteur.terminer();
		expect(compteur.tables['public.piege']).toBeUndefined();
	});

	it('relève les colonnes des tables hors public', () => {
		const compteur = new CompteurDeLignes();
		compteur.ajouter(DUMP);
		compteur.terminer();
		expect(compteur.colonnes).toEqual({ 'auth.users': ['id', 'email'] });
	});

	it('dit incomplet un dump coupé en route', () => {
		const coupe = new CompteurDeLignes();
		coupe.ajouter(DUMP.slice(0, DUMP.indexOf('2\tb@exemple.test')));
		coupe.terminer();
		expect(coupe.complet).toBe(false);

		const sansFin = new CompteurDeLignes();
		sansFin.ajouter(DUMP.slice(0, DUMP.indexOf('SELECT pg_catalog')));
		sansFin.terminer();
		expect(sansFin.complet).toBe(false);
	});
});

describe('FiltreDeTables', () => {
	const vides = tablesVides({ 'auth.users': 2, 'public.profiles': 3, 'public.vide': 0 });
	const attendu = DUMP.replace('COPY "public"."vide" ("id") FROM stdin;\n\\.\n', '');

	it('retire le bloc d’une table vide et rien d’autre', () => {
		const filtre = new FiltreDeTables(vides);
		expect(filtre.ajouter(DUMP) + filtre.terminer()).toBe(attendu);
		expect(attendu).not.toContain('"vide"');
		expect(attendu).toContain('1\tCOPY "public"."piege" ("id") FROM stdin;');
	});

	it('rend le même texte quel que soit le découpage du flux', () => {
		for (const pas of [1, 7, 64]) {
			const filtre = new FiltreDeTables(vides);
			let sortie = '';
			for (let i = 0; i < DUMP.length; i += pas) sortie += filtre.ajouter(DUMP.slice(i, i + pas));
			expect(sortie + filtre.terminer()).toBe(attendu);
		}
	});

	it('ne touche à rien sans table vide', () => {
		const filtre = new FiltreDeTables(new Set());
		expect(filtre.ajouter(DUMP) + filtre.terminer()).toBe(DUMP);
	});

	it('retire aussi une table pleine qu’on lui nomme, données comprises', () => {
		const filtre = new FiltreDeTables(new Set(['auth.users']));
		const sortie = filtre.ajouter(DUMP) + filtre.terminer();
		expect(sortie).not.toContain('exemple.test');
		expect(sortie).not.toContain('"auth"."users"');
		expect(sortie).toContain('COPY "public"."profiles" ("id", "bio") FROM stdin;\n1\tCOPY');
		expect(sortie).toContain('RESET ALL;');
	});

	it('garde une donnée qui ressemble au début d’une table vide', () => {
		const texte = 'COPY "public"."profiles" ("bio") FROM stdin;\nCOPY "public"."vide" (\n\\.\n';
		const filtre = new FiltreDeTables(vides);
		expect(filtre.ajouter(texte) + filtre.terminer()).toBe(texte);
	});
});

describe('controler', () => {
	const sain = { 'auth.users': 99, 'public.profiles': 99, 'public.reponses': 5000 };

	it('ne trouve rien à une sauvegarde proche de la veille', () => {
		const veille = manifeste('2026-12-30', sain);
		const nuit = manifeste('2026-12-31', { ...sain, 'auth.users': 97, 'public.reponses': 5200 });
		expect(controler(nuit, veille)).toEqual([]);
	});

	it('accepte la première sauvegarde, sans veille', () => {
		expect(controler(manifeste('2026-12-31', sain), null)).toEqual([]);
	});

	it('refuse une sauvegarde sans compte ou sans profil, même la première', () => {
		const vide = manifeste('2026-12-31', { 'auth.users': 0, 'public.profiles': 0 });
		expect(controler(vide, null)).toEqual([
			'aucun compte dans la sauvegarde',
			'aucun profil dans la sauvegarde'
		]);
		expect(controler(manifeste('2026-12-31', {}), null)).toHaveLength(2);
	});

	it('dit la chute des comptes, des lignes et des fichiers', () => {
		const veille = manifeste('2026-12-30', sain, 400);
		const nuit = manifeste(
			'2026-12-31',
			{ 'auth.users': 40, 'public.profiles': 40, 'public.reponses': 900 },
			100
		);
		expect(controler(nuit, veille)).toEqual([
			'comptes : 99 le 2026-12-30, 40 cette nuit',
			'lignes : 5198 le 2026-12-30, 980 cette nuit',
			'fichiers déposés : 400 le 2026-12-30, 100 cette nuit'
		]);
	});

	it('dit une grosse table retrouvée vide, pas une petite ni une table disparue', () => {
		const veille = manifeste('2026-12-30', {
			...sain,
			'public.grosse': 150,
			'public.petite': 3,
			'public.retiree': 500
		});
		const nuit = manifeste('2026-12-31', { ...sain, 'public.grosse': 0, 'public.petite': 0 });
		expect(controler(nuit, veille)).toEqual([
			'tables vidées : public.grosse (150 lignes le 2026-12-30)'
		]);
	});
});

describe('ménage', () => {
	it('supprime les sauvegardes de 30 jours et plus, rien d’autre', () => {
		const noms = [
			'2026-11-30',
			'2026-12-01',
			'2026-12-02',
			'2026-12-31',
			'essai-abc',
			'repetitions.json',
			'2026-13-45',
			'2026-12-31.en-cours'
		];
		expect(dossiersPerimes(noms, '2026-12-31')).toEqual(['2026-11-30', '2026-12-01']);
	});

	it('garde 30 sauvegardes quand il y en a une par nuit', () => {
		const noms: string[] = [];
		for (let i = 0; i < 45; i += 1) {
			noms.push(new Date(Date.parse('2026-12-31') - i * 86_400_000).toISOString().slice(0, 10));
		}
		const perimes = new Set(dossiersPerimes(noms, '2026-12-31'));
		expect(noms.filter((n) => !perimes.has(n))).toHaveLength(30);
	});

	it('refuse un jour impossible', () => {
		expect(estUnJour('2026-02-28')).toBe(true);
		expect(estUnJour('2026-02-30')).toBe(false);
		expect(estUnJour('2026-12-31.en-cours')).toBe(false);
	});

	it('trouve la sauvegarde d’avant', () => {
		const noms = ['2026-12-29', '2026-12-31', 'essai-x', '2026-12-30'];
		expect(dernierJour(noms, '2026-12-31')).toBe('2026-12-30');
		expect(dernierJour(noms)).toBe('2026-12-31');
		expect(dernierJour(['essai-x'])).toBeNull();
	});
});

describe('répétition', () => {
	const reussie = { date: '2026-12-20', sauvegarde: '2026-12-20', ok: true, detail: '' };
	const ratee = { date: '2026-12-27', sauvegarde: '2026-12-27', ok: false, detail: 'écart' };

	it('est due sans répétition réussie, ou 7 jours après la dernière', () => {
		expect(repetitionDue([], '2026-12-31')).toBe(true);
		expect(repetitionDue([ratee], '2026-12-31')).toBe(true);
		expect(repetitionDue([reussie], '2026-12-26')).toBe(false);
		expect(repetitionDue([reussie, ratee], '2026-12-27')).toBe(true);
	});

	it('est due dès la nuit suivante après un échec', () => {
		const hier = { date: '2026-12-30', sauvegarde: '2026-12-30', ok: false, detail: 'écart' };
		const avantHier = { date: '2026-12-29', sauvegarde: '2026-12-29', ok: true, detail: '' };
		expect(repetitionDue([avantHier, hier], '2026-12-31')).toBe(true);
		expect(derniereJoueeReussie([avantHier, hier])).toBe(false);
		expect(derniereJoueeReussie([hier, avantHier])).toBe(false);
		expect(derniereJoueeReussie([avantHier])).toBe(true);
		expect(derniereJoueeReussie([])).toBe(true);
		const rattrapee = { date: '2026-12-31', sauvegarde: '2026-12-31', ok: true, detail: '' };
		expect(derniereJoueeReussie([avantHier, hier, rattrapee])).toBe(true);
	});

	it('n’est en retard qu’au bout de 14 jours', () => {
		expect(repetitionEnRetard([reussie], '2026-12-01', '2026-12-31')).toBe(false);
		expect(repetitionEnRetard([reussie], '2026-12-01', '2027-01-03')).toBe(true);
		expect(repetitionEnRetard([], '2026-12-25', '2026-12-31')).toBe(false);
		expect(repetitionEnRetard([], '2026-12-10', '2026-12-31')).toBe(true);
		expect(repetitionEnRetard([], null, '2026-12-31')).toBe(false);
	});

	it('relit le fichier des répétitions sans se fier à un fichier abîmé', () => {
		expect(lireLesRepetitions(JSON.stringify([reussie, { date: 3 }]))).toEqual([reussie]);
		expect(lireLesRepetitions('{')).toEqual([]);
		expect(lireLesRepetitions('{}')).toEqual([]);
	});
});

describe('restauration de répétition', () => {
	const tables = {
		'auth.users': 2,
		'storage.objects': 4,
		'storage.buckets_vectors': 0,
		'public.profiles': 2,
		'prod.seule': 1
	};

	it('vide les tables hors public que la base possède et que la sauvegarde remplit', () => {
		const existantes = new Set([
			'auth.users',
			'storage.objects',
			'storage.buckets_vectors',
			'public.profiles'
		]);
		expect(sqlAvantLesDonnees(tables, existantes)).toBe(
			'truncate "auth"."users", "storage"."objects" cascade;\n'
		);
		expect(sqlAvantLesDonnees({ 'public.profiles': 2 }, existantes)).toBe('');
	});

	it('trouve les tables de Supabase que la base de test ne peut pas recevoir', () => {
		const m = {
			tables: { 'auth.users': 2, 'auth.one_time_tokens': 5, 'auth.vide': 0, 'auth.absente': 1 },
			colonnes: {
				'auth.users': ['id', 'email'],
				'auth.one_time_tokens': ['id', 'link_token_hash'],
				'auth.vide': ['id', 'neuve'],
				'auth.absente': ['id']
			}
		};
		const ici = new Map([
			['auth.users', new Set(['id', 'email', 'en_plus'])],
			['auth.one_time_tokens', new Set(['id'])],
			['auth.vide', new Set(['id'])]
		]);
		expect(tablesIncompatibles(m, ici)).toEqual(['auth.absente', 'auth.one_time_tokens']);
	});

	it('ne vide ni ne compare une table pas rejouée, mais exige les comptes', () => {
		const existantes = new Set(['auth.users', 'storage.objects']);
		expect(sqlAvantLesDonnees(tables, existantes, ['storage.objects'])).toBe(
			'truncate "auth"."users" cascade;\n'
		);
		const restaures = { ...tables, 'storage.objects': 0 };
		expect(ecarts(tables, restaures, ['storage.objects'])).toEqual([]);
		expect(ecarts(tables, restaures, ['auth.users', 'storage.objects'])).toEqual([
			'auth.users : pas rejouée, ses colonnes diffèrent dans la base de test'
		]);
	});

	it('nomme dans la phrase de réussite les tables pas rejouées', () => {
		const m = manifeste('2026-12-31', {
			'auth.users': 2,
			'auth.one_time_tokens': 5,
			'public.a': 1
		});
		expect(phraseDeReussite(m, [])).toBe('sauvegarde du 2026-12-31 restaurée, 3 tables identiques');
		expect(phraseDeReussite(m, ['auth.one_time_tokens'])).toBe(
			'sauvegarde du 2026-12-31 restaurée, 2 tables identiques ; pas rejouées (colonnes de Supabase différentes dans la base de test) : auth.one_time_tokens'
		);
	});

	it('une table vide de la sauvegarde, absente de la base de test, n’est pas un écart', () => {
		expect(
			ecarts({ 'storage.neuve': 0, 'public.a': 1 }, { 'storage.neuve': null, 'public.a': 1 })
		).toEqual([]);
		expect(ecarts({ 'storage.neuve': 0 }, { 'storage.neuve': 3 })).toEqual([
			'storage.neuve : 0 dans la sauvegarde, 3 après restauration'
		]);
	});

	it('retire d’une erreur de Postgres la valeur qu’elle cite, pas les noms', () => {
		expect(
			masquerLaValeur('psql:<stdin>:12: ERROR:  invalid input syntax for type uuid: "abc-def"')
		).toBe('psql:<stdin>:12: ERROR:  invalid input syntax for type uuid : (valeur masquée)');
		expect(
			masquerLaValeur(
				'ERROR:  column "link_token_hash" of relation "one_time_tokens" does not exist'
			)
		).toBe('ERROR:  column "link_token_hash" of relation "one_time_tokens" does not exist');
		expect(masquerLaValeur('ERROR:  permission denied for table buckets_vectors')).toBe(
			'ERROR:  permission denied for table buckets_vectors'
		);
	});

	it('protège les noms de table', () => {
		expect(sqlDeComptages(['public.a"b', "auth.c'd"])).toBe(
			`select 'public.a"b' as nom, (select count(*) from "public"."a""b") as n\nunion all\nselect 'auth.c''d' as nom, (select count(*) from "auth"."c'd") as n`
		);
		expect(sqlDeComptages([])).toContain('where false');
	});

	it('dit chaque table qui ne revient pas à l’identique', () => {
		expect(ecarts(tables, { ...tables })).toEqual([]);
		expect(
			ecarts(tables, {
				'auth.users': 2,
				'storage.objects': 3,
				'storage.buckets_vectors': 0,
				'public.profiles': 2,
				'prod.seule': null
			})
		).toEqual([
			'prod.seule : 1 dans la sauvegarde, table absente après restauration',
			'storage.objects : 4 dans la sauvegarde, 3 après restauration'
		]);
	});
});

describe('lectures', () => {
	it('lit le jeton Supabase derrière sa marque, malgré ce que `.zshrc` affiche', () => {
		expect(jetonLu('JETON=jeton-fictif\n')).toBe('jeton-fictif');
		expect(jetonLu('Bonjour\n\u001b[0mJETON=jeton-fictif\nau revoir\n')).toBe('jeton-fictif');
	});

	it('dit qu’il n’y a pas de jeton : vide, absent, ou sortie sans marque', () => {
		expect(jetonLu('JETON=\n')).toBeNull();
		expect(jetonLu('JETON=\nautre ligne\n')).toBeNull();
		expect(jetonLu('jeton-fictif\n')).toBeNull();
		expect(jetonLu('')).toBeNull();
	});

	it('lit les lignes d’une requête, sous ses deux formes', () => {
		expect(lignesDeRequete('{"boundary":"x","rows":[{"sql":"a"}]}')).toEqual([{ sql: 'a' }]);
		expect(lignesDeRequete('[{"sql":"a"}]')).toEqual([{ sql: 'a' }]);
		expect(lignesDeRequete('{"rows":"non"}')).toBeNull();
		expect(lignesDeRequete('erreur')).toBeNull();
	});

	it('reconnaît un manifeste et refuse un fichier abîmé', () => {
		const bon = manifeste('2026-12-31', { 'auth.users': 1 });
		expect(estUnManifeste(JSON.parse(JSON.stringify(bon)))).toBe(true);
		expect(estUnManifeste({ ...bon, version: 2 })).toBe(false);
		expect(estUnManifeste({ ...bon, tables: { a: 'x' } })).toBe(false);
		expect(estUnManifeste({ ...bon, date: 'hier' })).toBe(false);
		expect(estUnManifeste(null)).toBe(false);
	});

	it('reconnaît un résultat pour la tâche de nuit', () => {
		expect(estUnResultat({ ok: true, lignes: ['a'] })).toBe(true);
		expect(estUnResultat({ ok: false, lignes: [], echec: 'x' })).toBe(true);
		expect(estUnResultat({ ok: 'oui', lignes: [] })).toBe(false);
	});

	it('résume une sauvegarde sans donnée d’élève', () => {
		expect(resume(manifeste('2026-12-31', { 'auth.users': 99, 'public.profiles': 99 }))).toBe(
			'2026-12-31 : 99 comptes, 2 tables, 198 lignes, 10 fichiers déposés, 5,0 Mo chiffrés'
		);
	});

	it('lit les arguments', () => {
		expect(lireLesArguments([])).toEqual({ commande: 'etat' });
		expect(lireLesArguments(['--lancer'])).toEqual({
			commande: 'lancer',
			essai: false,
			prod: false,
			json: null
		});
		expect(lireLesArguments(['--lancer', '--essai', '--json=/x/r.json'])).toEqual({
			commande: 'lancer',
			essai: true,
			prod: false,
			json: '/x/r.json'
		});
		expect(lireLesArguments(['--lancer', '--essai', '--prod'])).toEqual({
			commande: 'lancer',
			essai: true,
			prod: true,
			json: null
		});
		// Hors essai, `--prod` n'a pas de sens : la vraie sauvegarde lit toujours la prod.
		expect(lireLesArguments(['--lancer', '--prod'])).toBeNull();
		expect(lireLesArguments(['repeter'])).toEqual({ commande: 'repeter' });
		expect(lireLesArguments(['--menage'])).toEqual({ commande: 'menage' });
		expect(lireLesArguments(['--menage', '--essai'])).toBeNull();
		expect(lireLesArguments(['dans-la-pile', '/x'])).toEqual({
			commande: 'dans-la-pile',
			dossier: '/x'
		});
		expect(lireLesArguments(['--essai'])).toBeNull();
		expect(lireLesArguments(['--lancer', '--json='])).toBeNull();
		expect(lireLesArguments(['autre'])).toBeNull();
	});
});
