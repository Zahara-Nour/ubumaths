import { mkdtempSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import {
	controlerModelesObjectifs,
	ecartsObjectifs,
	lignesObjectifs,
	lireObjectifs,
	planRetrait
} from '../lib/objectifs-chapitre';

const M1 = '00000001-0000-4000-8000-000000000000';
const M2 = '00000002-0000-4000-8000-000000000000';
const MODELE = '0000000c-0000-4000-8000-000000000000';
const SECTION = '0000000d-0000-4000-8000-000000000000';

const objectif = (content: string) => ({
	content,
	group_name: 'Formes',
	entrainer: [{ templateId: M1, modele: 'Un' }],
	tester: [
		{ templateId: M2, modele: 'Deux' },
		{ templateId: M1, modele: 'Un' }
	]
});
const contenu = () => ({
	modeleDeChapitre: { titre: 'Chapitre', id: MODELE },
	section: 'Le cours' as string | null,
	seriesRemplacees: [] as { id: string; titre: string }[],
	objectifs: [objectif('Développer'), objectif('Factoriser')]
});
function fichier(c: unknown): string {
	const chemin = join(mkdtempSync(join(tmpdir(), 'objectifs-')), 'chapitre.json');
	writeFileSync(chemin, JSON.stringify(c));
	return chemin;
}
const enBase = () =>
	lignesObjectifs(contenu(), SECTION, 0).map((l) => ({ ...l, retired_at: null as string | null }));

describe('lireObjectifs', () => {
	it('accepte le fichier du second degré : 32 objectifs, 6 groupes', () => {
		const lu = lireObjectifs('scripts/objectifs/chapitres/1_SPE-second-degre.json');
		expect(lu.objectifs).toHaveLength(32);
		expect(new Set(lu.objectifs.map((o) => o.group_name)).size).toBe(6);
	});
	it('refuse un objectif en double, un modèle en double, « Me tester » vide', () => {
		const double = { ...contenu(), objectifs: [objectif('A'), objectif('A')] };
		expect(() => lireObjectifs(fichier(double))).toThrow('objectif en double');
		const un = { templateId: M1, modele: 'Un' };
		const modele = { ...contenu(), objectifs: [{ ...objectif('A'), tester: [un, un] }] };
		expect(() => lireObjectifs(fichier(modele))).toThrow('modèle en double');
		const vide = { ...contenu(), objectifs: [{ ...objectif('A'), tester: [] }] };
		expect(() => lireObjectifs(fichier(vide))).toThrow('objectifs.0.tester');
	});
});

describe('controlerModelesObjectifs', () => {
	it('ne refuse rien quand tout est publié sous le bon titre', () => {
		const base = [
			{ id: M1, title: 'Un', status: 'published' },
			{ id: M2, title: 'Deux', status: 'published' }
		];
		expect(controlerModelesObjectifs(contenu().objectifs, base)).toEqual([]);
	});
	it('signale une seule fois un brouillon, un titre différent, un absent', () => {
		const refus = controlerModelesObjectifs(contenu().objectifs, [
			{ id: M1, title: 'Autre', status: 'draft' }
		]);
		expect(refus).toHaveLength(3);
		expect(refus.join('\n')).toMatch(/pas publié[\s\S]*la base dit « Autre »[\s\S]*absent/);
	});
});

describe('lignesObjectifs', () => {
	it("garde l'ordre du fichier et prend la suite des rangs de la section", () => {
		const lignes = lignesObjectifs(contenu(), SECTION, 4);
		expect(lignes.map((l) => [l.content, l.display_order, l.section_order])).toEqual([
			['Développer', 0, 4],
			['Factoriser', 1, 5]
		]);
		expect(lignes[0].test_template_ids).toEqual([M2, M1]);
	});
});

describe('ecartsObjectifs', () => {
	it('vide quand la base suit le fichier', () => {
		expect(ecartsObjectifs(contenu(), SECTION, enBase())).toEqual([]);
	});
	it('voit un ordre changé, un retrait, un absent et un objectif en trop', () => {
		const base = enBase();
		base[0].test_template_ids = [M1, M2];
		base[0].retired_at = '2026-12-27';
		base[1].content = 'Ajouté à la main';
		const ecarts = ecartsObjectifs(contenu(), SECTION, base).join('\n');
		expect(ecarts).toContain('« Me tester » différent');
		expect(ecarts).toContain('retiré');
		expect(ecarts).toContain('« Factoriser » : absent');
		expect(ecarts).toContain('« Ajouté à la main » : en base, pas dans le fichier');
	});
	it('voit un objectif présent deux fois', () => {
		const base = enBase();
		expect(ecartsObjectifs(contenu(), SECTION, [...base, base[0]])).toEqual([
			'« Développer » : plusieurs fois en base'
		]);
	});
	it("voit un ordre d'objectifs différent", () => {
		const base = enBase();
		base[0].display_order = 9;
		expect(ecartsObjectifs(contenu(), SECTION, base)).toEqual(['ordre des objectifs différent']);
	});
});

describe('planRetrait', () => {
	const series = [
		{ id: M1, titre: 'Une' },
		{ id: M2, titre: 'Deux' }
	];
	const enBaseSeries = [
		{ id: M1, title: 'Une' },
		{ id: M2, title: 'Deux' }
	];
	const ligne = (series_id: string, title: string, retired_at: string | null = null) => ({
		id: MODELE,
		series_id,
		title,
		retired_at
	});
	it('retire les séries nommées et jamais les autres', () => {
		const autre = ligne(SECTION, 'Cours');
		const plan = planRetrait(series, enBaseSeries, [ligne(M1, 'Une'), autre, ligne(M2, 'Deux')]);
		expect(plan.aRetirer.map((l) => l.series_id)).toEqual([M1, M2]);
		expect(plan.refus).toEqual([]);
	});
	it('saute une série déjà retirée ou dont le rattachement est supprimé', () => {
		expect(planRetrait(series, enBaseSeries, [ligne(M1, 'Une', '2026-12-27')]).deja).toEqual([
			'Une',
			'Deux'
		]);
	});
	it("refuse un id inconnu ou celui d'une autre série, même non rattachée", () => {
		const plan = planRetrait(series, [{ id: M1, title: 'Cours' }], []);
		expect(plan.refus).toEqual([
			'« Une » : la base dit « Cours »',
			`« Deux » : série ${M2} absente de la base`
		]);
		expect(plan.deja).toEqual([]);
	});
});
