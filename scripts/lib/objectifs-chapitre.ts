/**
 * Les objectifs d'un chapitre décrits dans un fichier (`scripts/objectifs/chapitres/<nom>.json`)
 * — logique pure, testée dans `scripts/__tests__/objectifs-chapitre.test.ts`.
 *
 * Utilisé par `scripts/objectifs/creer-objectifs-chapitre.ts` (chantier `objectifs-chapitre`).
 * `modele` (le titre du modèle de questions) est contrôlé contre la base : un id collé de travers
 * se voit.
 */

import { readFileSync } from 'node:fs';
import { z } from 'zod';

// Types

export type ObjectifsFichier = z.infer<typeof objectifsFichierSchema>;
export type Objectif = ObjectifsFichier['objectifs'][number];

export interface LigneModeleQuestion {
	id: string;
	title: string;
	status: string;
}

export interface LigneObjectif {
	content: string;
	group_name: string | null;
	practice_template_ids: string[];
	test_template_ids: string[];
	display_order: number;
	section_id: string | null;
	retired_at: string | null;
}

// Constantes

const modelesSchema = z
	.array(z.strictObject({ templateId: z.uuid(), modele: z.string().min(1).max(300) }))
	.min(1)
	.max(50)
	.refine((l) => new Set(l.map((m) => m.templateId)).size === l.length, 'modèle en double');

export const objectifsFichierSchema = z.strictObject({
	modeleDeChapitre: z.strictObject({ titre: z.string().min(1).max(300), id: z.uuid() }),
	/** Titre de la section qui range TOUS les objectifs ; `null` = pas encore choisie */
	section: z.string().min(1).max(200).nullable(),
	/** Séries que les objectifs remplacent : retirées du modèle par `retirer-series-remplacees.ts` */
	seriesRemplacees: z
		.array(z.strictObject({ id: z.uuid(), titre: z.string().min(1).max(300) }))
		.max(50)
		.refine((l) => new Set(l.map((x) => x.id)).size === l.length, 'série en double')
		.default([]),
	objectifs: z
		.array(
			z.strictObject({
				content: z.string().trim().min(1).max(500),
				group_name: z.string().trim().min(1).max(100),
				entrainer: modelesSchema,
				tester: modelesSchema
			})
		)
		.min(1)
		.max(100)
		.refine((l) => new Set(l.map((o) => o.content)).size === l.length, 'objectif en double')
});

// Fonctions

/** Lit et valide le fichier ; lève une erreur lisible sur un fichier refusé */
export function lireObjectifs(chemin: string): ObjectifsFichier {
	let brut: unknown;
	try {
		brut = JSON.parse(readFileSync(chemin, 'utf8'));
	} catch (e) {
		throw new Error(`${chemin} illisible : ${e instanceof Error ? e.message : String(e)}`);
	}
	const verdict = objectifsFichierSchema.safeParse(brut);
	if (!verdict.success) {
		const lignes = verdict.error.issues.map(
			(i) => `  - ${i.path.join('.') || '(racine)'} : ${i.message}`
		);
		throw new Error(`${chemin} refusé :\n${lignes.join('\n')}`);
	}
	return verdict.data;
}

/** Refus sur les modèles de questions : absent, non publié, ou titre différent du fichier */
export function controlerModelesObjectifs(
	objectifs: readonly Objectif[],
	modeles: readonly LigneModeleQuestion[]
): string[] {
	const parId = new Map(modeles.map((m) => [m.id, m]));
	const refus = new Set<string>();
	for (const { templateId, modele } of objectifs.flatMap((o) => [...o.entrainer, ...o.tester])) {
		const ligne = parId.get(templateId);
		const nom = `${templateId.slice(0, 8)} « ${modele} »`;
		if (!ligne) refus.add(`${nom} : absent de la base`);
		else {
			if (ligne.status !== 'published') refus.add(`${nom} : pas publié (${ligne.status})`);
			if (ligne.title !== modele) refus.add(`${nom} : la base dit « ${ligne.title} »`);
		}
	}
	return [...refus];
}

/** Les lignes à écrire, dans l'ordre du fichier, à la suite des rangs déjà pris dans la section */
export function lignesObjectifs(fichier: ObjectifsFichier, sectionId: string, premierRang: number) {
	return fichier.objectifs.map((o, i) => ({
		template_id: fichier.modeleDeChapitre.id,
		content: o.content,
		group_name: o.group_name,
		practice_template_ids: o.entrainer.map((m) => m.templateId),
		test_template_ids: o.tester.map((m) => m.templateId),
		display_order: i,
		section_id: sectionId,
		section_order: premierRang + i
	}));
}

/** Ce qui diffère entre les objectifs en base et le fichier ; vide = tout y est */
export function ecartsObjectifs(
	fichier: ObjectifsFichier,
	sectionId: string,
	base: readonly LigneObjectif[]
): string[] {
	const attendus = lignesObjectifs(fichier, sectionId, 0);
	const parTexte = new Map(base.map((l) => [l.content, l]));
	const ecarts: string[] = [];
	for (const a of attendus) {
		const l = parTexte.get(a.content);
		if (!l) {
			ecarts.push(`« ${a.content} » : absent de la base`);
			continue;
		}
		if (l.retired_at) ecarts.push(`« ${a.content} » : retiré du modèle de chapitre`);
		if (l.group_name !== a.group_name) ecarts.push(`« ${a.content} » : groupe différent`);
		if (l.section_id !== a.section_id) ecarts.push(`« ${a.content} » : autre section`);
		if (l.practice_template_ids.join() !== a.practice_template_ids.join())
			ecarts.push(`« ${a.content} » : « M'entraîner » différent`);
		if (l.test_template_ids.join() !== a.test_template_ids.join())
			ecarts.push(`« ${a.content} » : « Me tester » différent`);
	}
	const doublons = new Set(
		base.map((l) => l.content).filter((c, i, tous) => tous.indexOf(c) !== i)
	);
	for (const c of doublons) ecarts.push(`« ${c} » : plusieurs fois en base`);
	const textes = new Set(attendus.map((a) => a.content));
	const ordre = [...base]
		.sort((a, b) => a.display_order - b.display_order)
		.map((l) => l.content)
		.filter((c) => textes.has(c));
	const presents = new Set(ordre);
	const ordreAttendu = attendus.map((a) => a.content).filter((c) => presents.has(c));
	if (doublons.size === 0 && ordre.join('\n') !== ordreAttendu.join('\n')) {
		ecarts.push('ordre des objectifs différent');
	}
	for (const l of base) {
		if (!textes.has(l.content)) ecarts.push(`« ${l.content} » : en base, pas dans le fichier`);
	}
	return ecarts;
}

export interface LigneSerieRattachee {
	id: string;
	series_id: string;
	title: string;
	retired_at: string | null;
}

/**
 * Le plan de retrait des séries remplacées : rattachements à retirer, séries déjà parties, refus
 * (id inconnu, ou titre de la base différent : l'id est sans doute mal recopié).
 * `enBase` : les séries elles-mêmes, qui existent encore une fois leur rattachement supprimé.
 */
export function planRetrait(
	series: ObjectifsFichier['seriesRemplacees'],
	enBase: readonly { id: string; title: string }[],
	rattachees: readonly LigneSerieRattachee[]
): { aRetirer: LigneSerieRattachee[]; deja: string[]; refus: string[] } {
	const titres = new Map(enBase.map((s) => [s.id, s.title]));
	const parSerie = new Map(rattachees.map((r) => [r.series_id, r]));
	const aRetirer: LigneSerieRattachee[] = [];
	const deja: string[] = [];
	const refus: string[] = [];
	for (const s of series) {
		const ligne = parSerie.get(s.id);
		const titre = titres.get(s.id);
		if (titre === undefined) refus.push(`« ${s.titre} » : série ${s.id} absente de la base`);
		else if (titre !== s.titre) refus.push(`« ${s.titre} » : la base dit « ${titre} »`);
		else if (!ligne || ligne.retired_at) deja.push(s.titre);
		else aRetirer.push(ligne);
	}
	return { aRetirer, deja, refus };
}
