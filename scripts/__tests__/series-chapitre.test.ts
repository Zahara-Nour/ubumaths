import { mkdtempSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { controlerModeles } from '../lib/serie-fichier';
import {
	completionSerie,
	ecartsSerie,
	ecrireIdSerieChapitre,
	estFichierDuDepot,
	formeDe,
	lireChapitre,
	lireRetouches,
	memeComposition,
	niveauxAcceptesDe,
	sectionPreparation,
	refusBase,
	remplacerParTitre,
	retoucheSerie
} from '../lib/series-chapitre';

const M1 = '00000001-0000-4000-8000-000000000000';
const M2 = '00000002-0000-4000-8000-000000000000';
const M3 = '00000003-0000-4000-8000-000000000000';
const NOTION = '0000000e-0000-4000-8000-000000000000';
const MODELE = '0000000c-0000-4000-8000-000000000000';
const SERIE_ID = '0000000a-0000-4000-8000-000000000000';

function fichier(contenu: unknown): string {
	const chemin = join(mkdtempSync(join(tmpdir(), 'chapitre-')), 'chapitre.json');
	writeFileSync(chemin, typeof contenu === 'string' ? contenu : JSON.stringify(contenu));
	return chemin;
}

function serie(plus: Record<string, unknown> = {}) {
	return {
		title: '1ère Spé · Espérance · Cours',
		series_type: 'course',
		notion: 'espérance',
		notion_node_id: NOTION,
		group_name: 'Espérance',
		part_name: 'Variables aléatoires',
		form: 'flash',
		items: [
			{ modele: 'Formule', templateId: M1, quantity: 1, delay: 0 },
			{ modele: 'Linéarité', templateId: M2, quantity: 1, delay: 0 }
		],
		...plus
	};
}

function chapitre(series: unknown[] = [serie()], plus: Record<string, unknown> = {}) {
	return {
		modeleDeChapitre: { titre: 'Quantifier le hasard', id: MODELE },
		grade: '1_SPE',
		niveauxAcceptes: ['2'],
		series,
		...plus
	};
}

describe('lireChapitre', () => {
	it('lit un fichier valide', () => {
		const c = lireChapitre(fichier(chapitre()));
		expect(c.series).toHaveLength(1);
		expect(c.series[0].form).toBe('flash');
		expect(c.niveauxAcceptes).toEqual(['2']);
	});

	it('refuse une forme qui ne va pas avec le type', () => {
		expect(() => lireChapitre(fichier(chapitre([serie({ form: 'typing' })])))).toThrow(
			/forme typing pour le type course, flash attendue/
		);
		expect(() =>
			lireChapitre(fichier(chapitre([serie({ series_type: 'review', form: 'typing' })])))
		).toThrow(/interactive attendue/);
	});

	it('refuse dans un bilan un modèle d’une série Algorithmes ou Démonstrations', () => {
		const bilan = (items: unknown[]) =>
			serie({
				title: '1ère Spé · Probas · Bilan',
				series_type: 'review',
				form: 'interactive',
				items
			});
		const algo = serie({
			title: '1ère Spé · Espérance · Algorithmes',
			series_type: 'algorithms',
			form: 'typing',
			items: [{ modele: 'Python', templateId: M3, quantity: 1, delay: 0 }]
		});
		const demo = serie({
			title: '1ère Spé · Espérance · Démonstrations',
			series_type: 'proofs',
			form: 'typing',
			items: [{ modele: 'Linéarité', templateId: M2, quantity: 1, delay: 0 }]
		});
		const formule = { modele: 'Formule', templateId: M1, quantity: 1, delay: 0 };
		// Un bilan sans eux passe
		expect(() => lireChapitre(fichier(chapitre([algo, demo, bilan([formule])])))).not.toThrow();
		expect(() =>
			lireChapitre(
				fichier(
					chapitre([algo, bilan([formule, { ...formule, modele: 'Python', templateId: M3 }])])
				)
			)
		).toThrow(/bilan : « Python » vient de la série Algorithmes/);
		expect(() =>
			lireChapitre(
				fichier(chapitre([demo, bilan([{ ...formule, modele: 'Linéarité', templateId: M2 }])]))
			)
		).toThrow(/bilan : « Linéarité » vient de la série Démonstrations/);
	});

	it('refuse une série sans type, un titre en double, un modèle en double', () => {
		expect(() => lireChapitre(fichier(chapitre([serie({ series_type: null })])))).toThrow(
			/type de série requis/
		);
		expect(() => lireChapitre(fichier(chapitre([serie(), serie()])))).toThrow(/présent deux fois/);
		const double = serie({
			items: [
				{ templateId: M1, quantity: 1, delay: 0 },
				{ templateId: M1, quantity: 1, delay: 0 }
			]
		});
		expect(() => lireChapitre(fichier(chapitre([double])))).toThrow(/modèle .* présent deux fois/);
	});

	it('refuse un champ inconnu, une notion qui n’est pas un uuid, un nom de partie trop long', () => {
		expect(() => lireChapitre(fichier(chapitre([serie({ couleur: 'rouge' })])))).toThrow();
		expect(() => lireChapitre(fichier(chapitre([serie({ notion_node_id: 'x' })])))).toThrow();
		expect(() => lireChapitre(fichier(chapitre([serie({ part_name: 'a'.repeat(81) })])))).toThrow();
	});
});

describe('controlerModeles avec niveaux acceptés', () => {
	const c = lireChapitre(fichier(chapitre()));
	const s = { grade: c.grade, items: c.series[0].items };

	it('accepte un modèle de 2de dans une série de 1re spé quand 2de est accepté', () => {
		const lignes = [
			{ id: M1, title: 'Formule', status: 'published', grades: ['2'] },
			{ id: M2, title: 'Linéarité', status: 'published', grades: ['1_SPE'] }
		];
		expect(controlerModeles(s, lignes, c.niveauxAcceptes)).toEqual([]);
	});

	it('refuse un niveau ni de la série ni accepté', () => {
		const lignes = [
			{ id: M1, title: 'Formule', status: 'published', grades: ['T_SPE'] },
			{ id: M2, title: 'Linéarité', status: 'published', grades: ['1_SPE'] }
		];
		expect(controlerModeles(s, lignes, c.niveauxAcceptes)).toEqual([
			'« Formule » : niveau T_SPE, pas 1_SPE ni 2'
		]);
	});
});

describe('refusBase', () => {
	it('accepte un fichier sans id, quelle que soit la base', () => {
		expect(refusBase(lireChapitre(fichier(chapitre())), 'prod.supabase.co')).toBeNull();
	});

	it('refuse des ids écrits dans une autre base, ou sans base', () => {
		const local = lireChapitre(fichier(chapitre([serie({ id: SERIE_ID })], { base: '127.0.0.1' })));
		expect(refusBase(local, '127.0.0.1')).toBeNull();
		expect(refusBase(local, 'prod.supabase.co')).toMatch(/viennent de la base 127\.0\.0\.1/);
		const sansBase = lireChapitre(fichier(chapitre([serie({ id: SERIE_ID })])));
		expect(refusBase(sansBase, '127.0.0.1')).toMatch(/ne dit pas de quelle base/);
	});
});

describe('ecrireIdSerieChapitre', () => {
	it('écrit l’id en tête de la série visée et la base avant les séries, le reste inchangé', () => {
		const autre = serie({
			title: '1ère Spé · Espérance · Méthodes',
			series_type: 'methods',
			form: 'typing'
		});
		const chemin = fichier(chapitre([serie(), autre]));
		ecrireIdSerieChapitre(chemin, 1, SERIE_ID, '127.0.0.1');
		const brut = JSON.parse(readFileSync(chemin, 'utf8')) as {
			base: string;
			series: Record<string, unknown>[];
		};
		expect(Object.keys(brut)).toEqual([
			'modeleDeChapitre',
			'grade',
			'niveauxAcceptes',
			'base',
			'series'
		]);
		expect(Object.keys(brut.series[1])[0]).toBe('id');
		expect(brut.series[1].id).toBe(SERIE_ID);
		expect(brut.series[0].id).toBeUndefined();
		expect(lireChapitre(chemin).series[1].title).toBe('1ère Spé · Espérance · Méthodes');
	});

	it('refuse un numéro de série absent', () => {
		const chemin = fichier(chapitre());
		expect(() => ecrireIdSerieChapitre(chemin, 3, SERIE_ID, 'h')).toThrow(/absente/);
	});
});

describe('remplacerParTitre', () => {
	it('remplace les ids absents par le seul modèle du même titre, garde les présents', () => {
		const c = lireChapitre(fichier(chapitre()));
		const { remplaces, refus } = remplacerParTitre(
			c,
			new Set([M1]),
			new Map([['Linéarité', [M3]]])
		);
		expect(remplaces).toBe(1);
		expect(refus).toEqual([]);
		expect(c.series[0].items.map((i) => i.templateId)).toEqual([M1, M3]);
	});

	it('refuse un titre absent ou ambigu', () => {
		const c = lireChapitre(fichier(chapitre()));
		const { refus } = remplacerParTitre(c, new Set(), new Map([['Formule', [M2, M3]]]));
		expect(refus).toEqual([
			'« Formule » : 2 modèle(s) de ce titre en base',
			'« Linéarité » : 0 modèle(s) de ce titre en base'
		]);
	});
});

describe('ecartsSerie', () => {
	const s = lireChapitre(fichier(chapitre())).series[0];
	const base = {
		title: s.title,
		series_type: 'course',
		notion_node_id: NOTION,
		group_name: 'Espérance',
		part_name: 'Variables aléatoires',
		// clés réordonnées, comme les rend jsonb
		items: [
			{ delay: 0, quantity: 1, templateId: M1 },
			{ delay: 0, templateId: M2, quantity: 1 }
		]
	};

	it('ne voit aucun écart quand seules les clés sont réordonnées', () => {
		expect(ecartsSerie(base, s)).toEqual([]);
	});

	it('nomme les champs qui diffèrent, composition comprise', () => {
		const autre = {
			...base,
			part_name: null,
			items: [
				{ templateId: M2, quantity: 1, delay: 0 },
				{ templateId: M1, quantity: 1, delay: 0 }
			]
		};
		expect(ecartsSerie(autre, s)).toEqual(['part_name', 'items']);
		expect(ecartsSerie({ ...base, items: 'x' }, s)).toEqual(['items']);
	});

	it('voit un écart de variations retenues', () => {
		const avecVariations = [
			{ templateId: M1, quantity: 1, delay: 0, variations: [0, 2] },
			{ templateId: M2, quantity: 1, delay: 0 }
		];
		const r = lireChapitre(fichier(chapitre([serie({ items: avecVariations })]))).series[0];
		expect(ecartsSerie(base, r)).toEqual(['items']);
		expect(ecartsSerie({ ...base, items: avecVariations }, r)).toEqual([]);
	});
});

describe('fichiers de séries du dépôt', () => {
	// Seule vérification de ces fichiers en CI : une PR qui ne touche qu'eux passe par la CI
	// allégée (scripts/ci-nature-changement.sh), qui trouve ce test par le chemin écrit ici.
	const DOSSIER = join(process.cwd(), 'scripts/series/chapitres');
	// Récursif : la porte de la CI classe aussi « contenu » un fichier d'un sous-dossier.
	const noms = readdirSync(DOSSIER, { recursive: true, encoding: 'utf8' }).filter((nom) =>
		nom.endsWith('.json')
	);

	it('le dossier contient des fichiers', () => {
		expect(noms.length).toBeGreaterThan(0);
	});

	it.each(noms)('%s se lit sans erreur', (nom) => {
		expect(() => lireChapitre(join(DOSSIER, nom))).not.toThrow();
	});
});

describe('estFichierDuDepot', () => {
	it('reconnaît un fichier du dépôt, pas une copie', () => {
		expect(estFichierDuDepot('scripts/series/chapitres/1_SPE-x.json')).toBe(true);
		expect(estFichierDuDepot('/Users/a/wt/scripts/series/chapitres/1_SPE-x.json')).toBe(true);
		expect(estFichierDuDepot('/tmp/essai.json')).toBe(false);
		expect(estFichierDuDepot('scripts/series/1_SPE-x.json')).toBe(false);
	});
});

describe('séries de Préparation (outil n° 121)', () => {
	function prepa(plus: Record<string, unknown> = {}) {
		return {
			title: 'Term Spé · Préparation · Ce qu’il faut savoir de 1re',
			section: 'Préparation',
			items: [{ modele: 'Seuil', templateId: M3, quantity: 2, delay: 0 }],
			...plus
		};
	}

	it('lit une série de Préparation sans type, en Saisie par défaut', () => {
		const c = lireChapitre(fichier(chapitre([serie(), prepa()], { niveauxPreparation: ['2'] })));
		expect(c.series[1].section).toBe('Préparation');
		expect(formeDe(c.series[1])).toBe('typing');
		expect(formeDe(c.series[0])).toBe('flash');
		expect(formeDe(lireChapitre(fichier(chapitre([prepa({ form: 'flash' })]))).series[0])).toBe(
			'flash'
		);
	});

	it('refuse une série de Préparation avec un type, une notion, un groupe ou une partie', () => {
		for (const plus of [
			{ series_type: 'course' },
			{ notion_node_id: NOTION },
			{ group_name: 'Seuil' },
			{ part_name: 'Suites' }
		]) {
			expect(() => lireChapitre(fichier(chapitre([prepa(plus)])))).toThrow(
				/Préparation : ni type, ni notion, ni groupe, ni partie/
			);
		}
	});

	it('refuse une autre section, et une série du bloc sans forme', () => {
		expect(() => lireChapitre(fichier(chapitre([prepa({ section: 'Le cours' })])))).toThrow();
		const { form: _form, ...sansForme } = serie();
		expect(() => lireChapitre(fichier(chapitre([sansForme])))).toThrow(/forme requise/);
		expect(() => lireChapitre(fichier(chapitre([sansForme])))).not.toThrow(/forme undefined/);
	});

	it('niveaux acceptés : niveauxPreparation pour la Préparation, niveauxAcceptes pour le bloc', () => {
		const c = lireChapitre(
			fichier(chapitre([serie(), prepa()], { niveauxAcceptes: ['2'], niveauxPreparation: ['3'] }))
		);
		expect(niveauxAcceptesDe(c, c.series[0])).toEqual(['2']);
		expect(niveauxAcceptesDe(c, c.series[1])).toEqual(['3']);
	});

	it('trouve la section Préparation du modèle, refuse zéro ou deux', () => {
		const sections = [
			{ id: 'a', title: 'Préparation' },
			{ id: 'b', title: 'Le cours' }
		];
		expect(sectionPreparation(sections)).toEqual({ id: 'a' });
		expect(sectionPreparation(sections.slice(1))).toEqual({
			refus: 'le modèle de chapitre n’a pas de section « Préparation »'
		});
		expect(sectionPreparation([...sections, { id: 'c', title: 'Préparation' }])).toEqual({
			refus: 'le modèle de chapitre a 2 sections « Préparation »'
		});
	});
});

describe('completionSerie (outil n° 123)', () => {
	const item = (templateId: string, plus: Record<string, unknown> = {}) => ({
		templateId,
		quantity: 1,
		delay: 0,
		...plus
	});
	const s = (items: unknown[]) => lireChapitre(fichier(chapitre([serie({ items })]))).series[0];

	it('nomme les modèles ajoutés en tête, avec leur place dans le fichier', () => {
		const r = completionSerie(
			[{ delay: 0, quantity: 1, templateId: M2 }, item(M3)],
			s([{ modele: 'Cours', ...item(M1) }, item(M2), item(M3)])
		);
		expect(r).toEqual({ ajouts: [{ place: 0, modele: 'Cours' }] });
	});

	it('accepte un ajout au milieu ou à la fin', () => {
		expect(completionSerie([item(M1), item(M3)], s([item(M1), item(M2), item(M3)]))).toEqual({
			ajouts: [{ place: 1, modele: M2 }]
		});
		expect(completionSerie([item(M1)], s([item(M1), item(M2), item(M3)]))).toEqual({
			ajouts: [
				{ place: 1, modele: M2 },
				{ place: 2, modele: M3 }
			]
		});
	});

	it('ne voit aucun ajout quand la base et le fichier ont la même composition', () => {
		expect(completionSerie([item(M1), item(M2)], s([item(M1), item(M2)]))).toEqual({
			ajouts: []
		});
	});

	it('refuse un modèle retiré du fichier', () => {
		const r = completionSerie([item(M1), item(M2), item(M3)], s([item(M1), item(M3)]));
		expect(r).toHaveProperty('refus');
	});

	it('refuse un changement d’ordre des modèles déjà en base', () => {
		const r = completionSerie([item(M1), item(M2)], s([item(M3), item(M2), item(M1)]));
		expect(r).toHaveProperty('refus');
	});

	it('refuse un réglage changé d’un modèle déjà en base', () => {
		expect(completionSerie([item(M1)], s([item(M3), item(M1, { quantity: 2 })]))).toHaveProperty(
			'refus'
		);
		expect(
			completionSerie([item(M1)], s([item(M3), item(M1, { variations: [0, 1] })]))
		).toHaveProperty('refus');
	});

	it('refuse une composition illisible en base', () => {
		expect(completionSerie('x', s([item(M1)]))).toHaveProperty('refus');
	});
});

describe('retoucheSerie (--retoucher)', () => {
	const item = (templateId: string, plus: Record<string, unknown> = {}) => ({
		templateId,
		quantity: 1,
		delay: 0,
		...plus
	});
	const s = (items: unknown[]) => lireChapitre(fichier(chapitre([serie({ items })]))).series[0];

	it('nomme retraits, ajouts et réglages changés, avant et après', () => {
		const voulue = s([
			{ modele: 'Neuf', ...item(M3) },
			{ modele: 'Gardé', ...item(M2, { variations: [1] }) }
		]);
		const base = [item(M1), item(M2, { variations: [0, 1] })];
		expect(retoucheSerie(base, voulue, new Map([[M1, 'Ancien']]))).toEqual([
			`− « Ancien » (${M1})`,
			'+ « Neuf »',
			'~ « Gardé » : 1 q., durée par défaut, variations [0,1] → 1 q., durée par défaut, variations [1]'
		]);
	});

	it('ne dit rien d’une composition identique, clés dans un autre ordre', () => {
		expect(retoucheSerie([{ delay: 0, quantity: 1, templateId: M1 }], s([item(M1)]))).toEqual([]);
	});

	it('signale un changement d’ordre et un doublon en base', () => {
		expect(retoucheSerie([item(M1), item(M2)], s([item(M2), item(M1)]))).toEqual([
			'ordre des modèles changé'
		]);
		expect(retoucheSerie([item(M1), item(M1)], s([item(M1)]))).toEqual(['composition différente']);
	});

	it('rend null sur une composition illisible', () => {
		expect(retoucheSerie('x', s([item(M1)]))).toBeNull();
	});

	it('memeComposition : vrai à réglages égaux, faux sinon ou illisible', () => {
		expect(memeComposition([item(M1)], [{ delay: 0, templateId: M1, quantity: 1 }])).toBe(true);
		expect(memeComposition([item(M1)], [item(M1, { quantity: 2 })])).toBe(false);
		expect(memeComposition('x', 'x')).toBe(false);
	});
});

describe('lireRetouches', () => {
	it('lit un ou plusieurs ids, et rien sans l’option', () => {
		expect(lireRetouches(['--fichier', 'f.json'])).toEqual({ ids: [] });
		expect(lireRetouches(['--retoucher', `${M1},${M2}`, '--publier'])).toEqual({ ids: [M1, M2] });
		expect(lireRetouches(['--publier', '--retoucher', M1])).toEqual({ ids: [M1] });
	});

	it.each([
		['signe égal', [`--retoucher=${M1}`]],
		['option répétée', ['--retoucher', M1, '--retoucher', M2]],
		['espace après la virgule', ['--retoucher', `${M1},`, M2]],
		['espace sans virgule', ['--retoucher', M1, M2]],
		['valeur absente', ['--retoucher']],
		['option à la place de la valeur', ['--retoucher', '--publier']],
		['id mal formé', ['--retoucher', 'abc']]
	])('refuse : %s', (_nom, argv) => {
		expect(lireRetouches(argv)).toHaveProperty('refus');
	});
});
