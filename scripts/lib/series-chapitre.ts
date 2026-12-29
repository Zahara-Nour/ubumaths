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
import { serieFichierBaseSchema, serieFichierSchema, versLigneSerie } from './serie-fichier';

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

/** Titre de la section du modèle de chapitre qui range les séries de Préparation */
export const SECTION_PREPARATION = 'Préparation';

/** Forme d'une série de Préparation que le fichier ne précise pas (David, 2026-12-12) */
const FORME_PREPARATION: FormeSerie = 'typing';

/**
 * Une série du fichier : celle de `serie-fichier.ts` sans niveau, plus le chapitre.
 * `section: "Préparation"` (outil n° 121) : série sans type, rangée dans la section Préparation du
 * modèle de chapitre au lieu du bloc « Je vérifie que j'ai compris » ; `form` y est facultative.
 */
const serieChapitreSchema = serieFichierBaseSchema.omit({ grade: true }).extend({
	notion: z.string().max(200).optional(),
	section: z.literal(SECTION_PREPARATION).optional(),
	form: chapterSeriesFormSchema.optional()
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
		/** Niveaux de modèles acceptés en plus dans les séries de Préparation (niveaux antérieurs) */
		niveauxPreparation: z.array(gradeSchema).max(10).default([]),
		/** Hôte de la base où les ids de séries ont été écrits (posé par le script) */
		base: z.string().max(200).optional(),
		series: z.array(serieChapitreSchema).min(1, 'Au moins une série').max(100)
	})
	.strict()
	.superRefine((chapitre, ctx) => {
		const titres = new Set<string>();
		for (const [i, serie] of chapitre.series.entries()) {
			// Mêmes contrôles qu'un fichier de série seule (composition, doublons de modèles)
			const { notion: _notion, form: _form, section: _section, ...seule } = serie;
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
			if (serie.section === SECTION_PREPARATION) {
				// Une série typée irait au bloc « Je vérifie » : la Préparation n'en a pas
				if (serie.series_type || serie.notion_node_id || serie.group_name || serie.part_name) {
					ctx.addIssue({
						code: 'custom',
						message: 'série de Préparation : ni type, ni notion, ni groupe, ni partie',
						path: ['series', i]
					});
				}
				continue;
			}
			if (!serie.form) {
				ctx.addIssue({
					code: 'custom',
					message: 'forme requise (seule une série de Préparation peut s’en passer)',
					path: ['series', i, 'form']
				});
				continue;
			}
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

/** Forme de lancement d'une série : celle du fichier, Saisie pour une Préparation qui n'en dit rien */
export function formeDe(serie: SerieChapitre): FormeSerie {
	return serie.form ?? FORME_PREPARATION;
}

/** Niveaux de modèles acceptés en plus de celui du chapitre, selon que la série est en Préparation */
export function niveauxAcceptesDe(chapitre: ChapitreFichier, serie: SerieChapitre): string[] {
	return serie.section === SECTION_PREPARATION
		? chapitre.niveauxPreparation
		: chapitre.niveauxAcceptes;
}

/** La section Préparation d'un modèle de chapitre, parmi ses sections ; refus si zéro ou plusieurs */
export function sectionPreparation(
	sections: readonly { id: string; title: string }[]
): { id: string } | { refus: string } {
	const trouvees = sections.filter((s) => s.title === SECTION_PREPARATION);
	if (trouvees.length === 1) return { id: trouvees[0].id };
	return {
		refus:
			trouvees.length === 0
				? `le modèle de chapitre n’a pas de section « ${SECTION_PREPARATION} »`
				: `le modèle de chapitre a ${trouvees.length} sections « ${SECTION_PREPARATION} »`
	};
}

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

/** Une ligne de composition réduite à ce qui compte : `jsonb` réordonne les clés d'un objet */
function cleItem(i: unknown): string {
	const l = (typeof i === 'object' && i !== null ? i : {}) as Record<string, unknown>;
	return JSON.stringify([
		l.templateId ?? null,
		l.quantity ?? null,
		l.delay ?? null,
		l.variations ?? null,
		l.choiceVariations ?? null
	]);
}

/** Composition réduite à ce qui compte, dans l'ordre */
function composition(items: unknown): string {
	if (!Array.isArray(items)) return 'illisible';
	return JSON.stringify(items.map(cleItem));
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
	const attendue = fichier.items.map(versLigneSerie);
	if (composition(base.items) !== composition(attendue)) ecarts.push('items');
	return ecarts;
}

/**
 * Ce que le fichier ajoute à une série déjà en base (outil n° 123) : `ajouts` = les modèles du
 * fichier absents de la base, avec leur place (rang dans le fichier, à partir de 0) ; vide si les
 * compositions sont les mêmes. Seuls des ajouts sont acceptés : les modèles de la base doivent
 * se retrouver dans le fichier, dans le même ordre, avec les mêmes réglages (nombre, délai,
 * variations) ; sinon `refus` (retrait ou retouche, à faire dans l'appli).
 */
export function completionSerie(
	baseItems: unknown,
	fichier: SerieChapitre
): { ajouts: { place: number; modele: string }[] } | { refus: string } {
	if (!Array.isArray(baseItems)) return { refus: 'composition illisible en base' };
	const base = baseItems.map(cleItem);
	const ajouts: { place: number; modele: string }[] = [];
	// Sans ambiguïté : le fichier refuse un modèle présent deux fois dans une série
	let restant = base.length;
	for (let place = fichier.items.length - 1; place >= 0; place--) {
		const item = fichier.items[place];
		if (restant > 0 && cleItem(versLigneSerie(item)) === base[restant - 1]) {
			restant--;
			continue;
		}
		ajouts.unshift({ place, modele: item.modele ?? item.templateId });
	}
	if (restant > 0) {
		const manquant = baseItems[restant - 1] as { templateId?: unknown };
		return {
			refus:
				`le modèle n° ${restant} de la base (${String(manquant?.templateId ?? '?')}) ` +
				`n'est plus dans le fichier à sa place ni avec ses réglages : seuls des ajouts sont faits`
		};
	}
	return { ajouts };
}

/** Réglages d'une ligne de composition, en clair */
function reglages(i: unknown): string {
	const l = (typeof i === 'object' && i !== null ? i : {}) as Record<string, unknown>;
	const morceaux = [
		`${String(l.quantity ?? '?')} q.`,
		l.delay ? `${String(l.delay)} s` : 'durée par défaut',
		l.variations ? `variations ${JSON.stringify(l.variations)}` : 'toutes les variations'
	];
	if (l.choiceVariations) morceaux.push(`QCM ${JSON.stringify(l.choiceVariations)}`);
	return morceaux.join(', ');
}

/**
 * Les ids de `--retoucher <id>[,<id>…]`. Refuse toute écriture dont une partie serait ignorée en
 * silence : `--retoucher=…`, option répétée, id mal formé, espace après une virgule.
 */
export function lireRetouches(argv: readonly string[]): { ids: string[] } | { refus: string } {
	const forme = '--retoucher <id>,<id> (sans espace, une seule fois)';
	if (argv.some((a) => a.startsWith('--retoucher='))) return { refus: `écrire ${forme}` };
	const rangs = argv.flatMap((a, i) => (a === '--retoucher' ? [i] : []));
	if (rangs.length === 0) return { ids: [] };
	const suivant = argv[rangs[0] + 2];
	if (rangs.length > 1 || (suivant !== undefined && !suivant.startsWith('--'))) {
		return { refus: `écrire ${forme}` };
	}
	const ids = (argv[rangs[0] + 1] ?? '').split(',');
	const faux = ids.find((id) => !z.string().uuid().safeParse(id).success);
	if (faux !== undefined) return { refus: `id de série invalide « ${faux} » : écrire ${forme}` };
	return { ids };
}

/**
 * Ce qui change entre la composition en base et celle du fichier, en phrases à relire avant une
 * retouche demandée (`--retoucher`) : modèles retirés, ajoutés, réglages ou ordre changés. Vide si
 * les compositions sont les mêmes ; `null` si la base est illisible. `titres` : ceux des modèles en base,
 * pour nommer un modèle retiré (il n'est plus dans le fichier).
 */
export function retoucheSerie(
	baseItems: unknown,
	fichier: SerieChapitre,
	titres: ReadonlyMap<string, string> = new Map()
): string[] | null {
	if (!Array.isArray(baseItems)) return null;
	const idDe = (i: unknown): string => {
		const id = (typeof i === 'object' && i !== null ? i : {}) as { templateId?: unknown };
		return String(id.templateId ?? '?');
	};
	const base = new Map(baseItems.map((i) => [idDe(i), i as unknown]));
	const voulus = new Map(fichier.items.map((i) => [i.templateId, i]));
	const lignes: string[] = [];
	for (const id of base.keys())
		if (!voulus.has(id)) lignes.push(`− « ${titres.get(id) ?? '?'} » (${id})`);
	for (const [id, item] of voulus) {
		const nom = `« ${item.modele ?? id} »`;
		const apres = versLigneSerie(item);
		if (!base.has(id)) lignes.push(`+ ${nom}`);
		else if (cleItem(base.get(id)) !== cleItem(apres)) {
			lignes.push(`~ ${nom} : ${reglages(base.get(id))} → ${reglages(apres)}`);
		}
	}
	const gardes = [...base.keys()].filter((id) => voulus.has(id));
	const ordre = [...voulus.keys()].filter((id) => base.has(id));
	if (gardes.join() !== ordre.join()) lignes.push('ordre des modèles changé');
	// Filet : une différence que les lignes ci-dessus ne nomment pas (doublon en base) se voit quand même
	if (
		lignes.length === 0 &&
		composition(baseItems) !== composition(fichier.items.map(versLigneSerie))
	)
		lignes.push('composition différente');
	return lignes;
}

/** Même composition, sans dépendre de l'ordre des clés (relecture avant et après écriture) */
export function memeComposition(a: unknown, b: unknown): boolean {
	return Array.isArray(a) && Array.isArray(b) && composition(a) === composition(b);
}

/**
 * Un essai local qui écrit ne doit pas toucher le vrai fichier : il y écrirait des ids locaux,
 * ensuite refusés en prod et à effacer à la main.
 */
export function estFichierDuDepot(chemin: string): boolean {
	return /(^|\/)scripts\/series\/chapitres\/[^/]+$/.test(chemin);
}
