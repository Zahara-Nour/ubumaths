/**
 * Les séries d'un chapitre décrites dans un fichier (`scripts/series/chapitres/<nom>.json`)
 * — logique pure, testée dans `scripts/__tests__/series-chapitre.test.ts`.
 *
 * Utilisé par `scripts/series/creer-series-chapitre.ts` (chantier `bilan-chapitre`) : les séries
 * « Je vérifie que j'ai compris » d'un chapitre, validées avec David, deviennent un fichier que le
 * script enregistre, rattache au modèle de chapitre et publie dans les chapitres liés.
 *
 * Chaque série reprend la forme d'un fichier de série (`serie-fichier.ts`), sans le niveau (celui
 * du fichier, commun) et avec ce qu'il faut pour le chapitre : type, notion, groupe, partie, forme.
 * `notion` (le nom du nœud) et `modele` (le titre du modèle) ne servent qu'à la relecture humaine.
 */

import { readFileSync, renameSync, writeFileSync } from 'node:fs';
import { z } from 'zod';
import { gradeSchema } from '../../src/lib/server/validation/common';
import { chapterSeriesFormSchema } from '../../src/lib/server/validation/chapter-series';
import type { SeriesType } from '../../src/lib/validation/series-type';
import { serieFichierBaseSchema, serieFichierSchema } from './serie-fichier';

// Types

export type FormeSerie = z.infer<typeof chapterSeriesFormSchema>;

// Constantes

/**
 * Forme de lancement de chaque type (décision de David, 2026-12-01) : Cours → Flash-cards ;
 * Bilan → Contrôle blanc ; Méthodes, Applications, Problèmes, Algorithmes → Saisie. Les
 * Démonstrations n'ont pas de forme décidée : le fichier choisit.
 */
export const FORME_PAR_TYPE: Partial<Record<SeriesType, FormeSerie>> = {
	course: 'flash',
	methods: 'typing',
	algorithms: 'typing',
	applications: 'typing',
	problems: 'typing',
	review: 'interactive'
};

/** Types dont les modèles n'entrent jamais dans un Bilan (décision de David, 2026-12-09) */
const HORS_BILAN: Partial<Record<SeriesType, string>> = {
	algorithms: 'Algorithmes',
	proofs: 'Démonstrations'
};

/** Une série du fichier : celle de `serie-fichier.ts` sans niveau, plus le chapitre */
const serieChapitreSchema = serieFichierBaseSchema.omit({ grade: true }).extend({
	notion: z.string().max(200).optional(),
	form: chapterSeriesFormSchema
});

export const chapitreFichierSchema = z
	.object({
		modeleDeChapitre: z
			.object({
				titre: z.string().min(1).max(200),
				id: z.string().uuid('id de modèle de chapitre invalide')
			})
			.strict(),
		grade: gradeSchema,
		/** Niveaux de modèles acceptés en plus de celui des séries */
		niveauxAcceptes: z.array(gradeSchema).max(10).default([]),
		/** Hôte de la base où les ids de séries ont été écrits (posé par le script) */
		base: z.string().max(200).optional(),
		series: z.array(serieChapitreSchema).min(1, 'Au moins une série').max(100)
	})
	.strict()
	.superRefine((chapitre, ctx) => {
		const titres = new Set<string>();
		for (const [i, serie] of chapitre.series.entries()) {
			// Mêmes contrôles qu'un fichier de série seule (composition, doublons de modèles)
			const { notion: _notion, form: _form, ...seule } = serie;
			const verdict = serieFichierSchema.safeParse({ ...seule, grade: chapitre.grade });
			if (!verdict.success) {
				for (const issue of verdict.error.issues) {
					ctx.addIssue({
						code: 'custom',
						message: issue.message,
						path: ['series', i, ...issue.path]
					});
				}
			}
			if (titres.has(serie.title)) {
				ctx.addIssue({
					code: 'custom',
					message: `titre « ${serie.title} » présent deux fois`,
					path: ['series', i, 'title']
				});
			}
			titres.add(serie.title);
			if (!serie.series_type) {
				ctx.addIssue({
					code: 'custom',
					message: 'type de série requis (sinon la série reste hors du bloc du chapitre)',
					path: ['series', i, 'series_type']
				});
				continue;
			}
			const attendue = FORME_PAR_TYPE[serie.series_type];
			if (attendue && serie.form !== attendue) {
				ctx.addIssue({
					code: 'custom',
					message: `forme ${serie.form} pour le type ${serie.series_type}, ${attendue} attendue`,
					path: ['series', i, 'form']
				});
			}
		}
		// Un bilan ne reprend ni algorithme ni démonstration (David, 2026-12-09)
		const horsBilan = new Map<string, string>();
		for (const serie of chapitre.series) {
			const nom = serie.series_type ? HORS_BILAN[serie.series_type] : undefined;
			if (!nom) continue;
			for (const item of serie.items) horsBilan.set(item.templateId, nom);
		}
		for (const [i, serie] of chapitre.series.entries()) {
			if (serie.series_type !== 'review') continue;
			for (const [j, item] of serie.items.entries()) {
				const nom = horsBilan.get(item.templateId);
				if (!nom) continue;
				ctx.addIssue({
					code: 'custom',
					message: `bilan : « ${item.modele ?? item.templateId} » vient de la série ${nom}, à retirer du bilan`,
					path: ['series', i, 'items', j]
				});
			}
		}
	});

export type ChapitreFichier = z.infer<typeof chapitreFichierSchema>;
export type SerieChapitre = ChapitreFichier['series'][number];

// Fonctions

/** Lit et valide un fichier de chapitre ; lève une erreur lisible sur un fichier refusé */
export function lireChapitre(chemin: string): ChapitreFichier {
	let brut: unknown;
	try {
		brut = JSON.parse(readFileSync(chemin, 'utf8'));
	} catch (e) {
		throw new Error(`${chemin} illisible : ${e instanceof Error ? e.message : String(e)}`);
	}
	const verdict = chapitreFichierSchema.safeParse(brut);
	if (!verdict.success) {
		const lignes = verdict.error.issues.map(
			(i) => `  - ${i.path.join('.') || '(racine)'} : ${i.message}`
		);
		throw new Error(`${chemin} refusé :\n${lignes.join('\n')}`);
	}
	return verdict.data;
}

/**
 * Les ids d'un fichier ne valent que pour la base où ils ont été écrits : un fichier essayé
 * en local puis lancé en prod prendrait des séries locales pour des séries existantes.
 * Rend le refus, `null` si la base visée convient.
 */
export function refusBase(chapitre: ChapitreFichier, hote: string): string | null {
	const avecId = chapitre.series.filter((s) => s.id).length;
	if (avecId === 0) return null;
	if (!chapitre.base) {
		return `${avecId} série(s) portent un id mais le fichier ne dit pas de quelle base (champ « base »)`;
	}
	if (chapitre.base !== hote) {
		return `les ids du fichier viennent de la base ${chapitre.base}, pas de ${hote}`;
	}
	return null;
}

/**
 * Réécrit le fichier avec l'id de la série `index` et la base où il a été créé, le reste
 * inchangé (ordre des clés compris : `id` en tête de la série, `base` avant `series`).
 */
export function ecrireIdSerieChapitre(
	chemin: string,
	index: number,
	id: string,
	hote: string
): void {
	const brut = JSON.parse(readFileSync(chemin, 'utf8')) as Record<string, unknown>;
	const series = brut.series;
	if (!Array.isArray(series) || index < 0 || index >= series.length) {
		throw new Error(`série n° ${index + 1} absente du fichier`);
	}
	const { id: _ancien, ...serie } = series[index] as Record<string, unknown>;
	series[index] = { id, ...serie };
	const { base: _base, series: _series, ...tete } = brut;
	const nouveau = { ...tete, base: hote, series };
	// Fichier temporaire puis renommage : jamais de JSON tronqué
	const temporaire = `${chemin}.tmp`;
	writeFileSync(temporaire, `${JSON.stringify(nouveau, null, '\t')}\n`);
	renameSync(temporaire, chemin);
}

/**
 * Essai en base locale : les modèles créés en local depuis les mêmes fichiers n'ont pas les ids
 * de la prod. Remplace chaque id absent de la base par celui du modèle publié de même titre,
 * s'il est unique. Rend les remplacements faits et les titres introuvables ou ambigus.
 */
export function remplacerParTitre(
	chapitre: ChapitreFichier,
	presents: ReadonlySet<string>,
	parTitre: ReadonlyMap<string, readonly string[]>
): { remplaces: number; refus: string[] } {
	let remplaces = 0;
	const refus: string[] = [];
	for (const serie of chapitre.series) {
		for (const item of serie.items) {
			if (presents.has(item.templateId)) continue;
			const candidats = item.modele ? (parTitre.get(item.modele) ?? []) : [];
			if (candidats.length !== 1) {
				refus.push(
					`« ${item.modele ?? item.templateId} » : ${candidats.length} modèle(s) de ce titre en base`
				);
				continue;
			}
			item.templateId = candidats[0];
			remplaces++;
		}
	}
	return { remplaces, refus };
}

/** Ce qu'il faut d'une ligne `series` pour la comparer au fichier */
export interface LigneSerieBase {
	title: string;
	series_type: string | null;
	notion_node_id: string | null;
	group_name: string | null;
	part_name: string | null;
	items: unknown;
}

/** Composition réduite à ce qui compte, dans l'ordre : `jsonb` réordonne les clés d'un objet */
function composition(items: unknown): string {
	if (!Array.isArray(items)) return 'illisible';
	return JSON.stringify(
		items.map((i: unknown) => {
			const l = (typeof i === 'object' && i !== null ? i : {}) as Record<string, unknown>;
			return [l.templateId ?? null, l.quantity ?? null, l.delay ?? null];
		})
	);
}

/**
 * Champs où la série en base diffère du fichier (vide si identiques). La composition est
 * comparée modèle par modèle, sans dépendre de l'ordre des clés.
 */
export function ecartsSerie(base: LigneSerieBase, fichier: SerieChapitre): string[] {
	const ecarts: string[] = [];
	const champs = ['title', 'series_type', 'notion_node_id', 'group_name', 'part_name'] as const;
	for (const champ of champs) {
		if ((base[champ] ?? null) !== (fichier[champ] ?? null)) ecarts.push(champ);
	}
	const attendue = fichier.items.map((i) => ({
		templateId: i.templateId,
		quantity: i.quantity,
		delay: i.delay
	}));
	if (composition(base.items) !== composition(attendue)) ecarts.push('items');
	return ecarts;
}

/**
 * Un essai local qui écrit ne doit pas toucher le vrai fichier : il y écrirait des ids locaux,
 * ensuite refusés en prod et à effacer à la main.
 */
export function estFichierDuDepot(chemin: string): boolean {
	return /(^|\/)scripts\/series\/chapitres\/[^/]+$/.test(chemin);
}
