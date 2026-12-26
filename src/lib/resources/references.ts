/**
 * Extraction des références `[[type:uuid|libellé]]` d'un contenu markdown.
 *
 * Fonction pure, sans dépendance : elle sert côté serveur pour dériver la
 * couverture du programme depuis ce que le prof a écrit dans une séance, et elle
 * est testable sans base ni éditeur.
 *
 * ⚠️ L'expression régulière DOIT rester alignée sur celle du parser
 * (`src/lib/ubumark/parser/markdown-parser.ts`). Si les deux divergent, une
 * référence s'afficherait comme un lien sans compter dans la couverture, ou
 * l'inverse — deux incohérences également difficiles à diagnostiquer. Un test
 * vérifie que les deux acceptent les mêmes types.
 *
 * @module resources/references
 */

import { isResourceKind, type ResourceKind } from './kinds';

/**
 * Grammaire : type, uuid canonique, libellé sans `]`.
 *
 * Même grammaire que le parser, pour que la couverture du programme reconnaisse
 * exactement les références affichées : un lien affiché qui ne compterait pas — ou
 * un point compté sans lien visible — serait indétectable à la lecture.
 */
export const REFERENCE_REGEX =
	/\[\[(\w+):([a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})(#[\d,-]{1,60})?\|([^\]]+)\]\]/gi;

export interface ResourceReference {
	kind: ResourceKind;
	id: string;
	label: string;
	/**
	 * Sélection d'exercices d'une fiche, sans le `#` : `"3,5-7"`, ou `null`.
	 *
	 * Une fiche citée SANS sélection ne désigne aucun exercice, donc n'apporte
	 * aucun point de programme — rien ne dit lesquels ont été faits.
	 */
	selection: string | null;
}

/**
 * Toutes les références d'un ou plusieurs contenus, dédoublonnées.
 *
 * Un même exercice cité deux fois — dans l'énoncé et dans les devoirs — ne
 * compte qu'une fois : la couverture dit qu'un point a été travaillé, pas
 * combien de fois il a été mentionné.
 *
 * Les types inconnus sont ignorés en silence, comme le fait le parser : du texte
 * ressemblant à une référence n'est pas une référence.
 */
export function extractResourceReferences(
	...contents: (string | null | undefined)[]
): ResourceReference[] {
	const seen = new Map<string, ResourceReference>();

	for (const content of contents) {
		if (!content) continue;

		for (const match of content.matchAll(REFERENCE_REGEX)) {
			const [, rawKind, id, selection, label] = match;
			const kind = rawKind.toLowerCase();
			if (!isResourceKind(kind)) continue;

			// La CLÉ inclut la sélection : citer deux fois la même fiche avec des
			// exercices différents désigne bien deux choses différentes, et les deux
			// doivent compter dans la couverture.
			seen.set(`${kind}:${id.toLowerCase()}${selection ?? ''}`, {
				kind,
				id: id.toLowerCase(),
				label: label.trim(),
				// `#` retiré : on garde la sélection, pas son marqueur.
				selection: selection ? selection.slice(1) : null
			});
		}
	}

	return [...seen.values()];
}

/**
 * Clé d'une référence : type, identifiant, sélection (`worksheet:<uuid>#3,5`).
 * Même clé que le dédoublonnage d'`extractResourceReferences` : deux sélections
 * d'une même fiche sont deux références. Lue par le serveur (points de chaque
 * référence) et par l'éditeur (pastilles automatiques derrière la référence).
 */
export function referenceKey(reference: ResourceReference): string {
	return `${reference.kind}:${reference.id}${reference.selection ? `#${reference.selection}` : ''}`;
}

/**
 * Les identifiants d'un type donné, prêts pour une requête `in(...)`.
 */
export function referenceIdsOfKind(references: ResourceReference[], kind: ResourceKind): string[] {
	return references.filter((reference) => reference.kind === kind).map((reference) => reference.id);
}

/**
 * Remplace chaque référence par son seul libellé.
 *
 * Sert aux APERÇUS (grille de la semaine, cartes de séance) : là, le texte est
 * tronqué à cinquante caractères, et un uuid en mangerait la moitié. Le libellé
 * dit déjà de quoi il s'agit ; le lien, lui, appartient à la page de détail.
 *
 * Les types inconnus sont laissés intacts : rien ne prouve que c'était une
 * référence, et effacer du texte qu'on n'a pas compris serait pire que l'afficher.
 */
export function referencesToLabels(content: string | null | undefined): string {
	if (!content) return '';

	// Pastille de point : invisible hors de l'éditeur du prof, aperçus compris.
	// L'espace qui la précède part avec elle : « Tangente 〔…〕. » → « Tangente. »
	// ⚠️ Les paramètres suivent les GROUPES de `REFERENCE_REGEX`, sélection
	// comprise. L'oublier ne produit pas un mauvais libellé : `label` reçoit alors
	// `undefined` sur toute référence sans sélection — c'est-à-dire toutes celles
	// écrites jusqu'ici — et `.trim()` lève. Trois aperçus en dépendent, dont le
	// cahier de texte de l'élève.
	return stripPointReferences(content).replace(
		REFERENCE_REGEX,
		(whole, rawKind: string, _id: string, _selection: string | undefined, label: string) =>
			isResourceKind(rawKind.toLowerCase()) ? label.trim() : whole
	);
}

/**
 * Pastille de point du programme : `[[point:<uuid>|<intitulé>]]`.
 *
 * Même grammaire qu'une référence, mais ce n'est PAS une ressource : elle ne
 * mène nulle part, ne se lit que dans l'éditeur du prof, et désigne un point
 * du programme travaillé pendant la séance (pastille « manuelle »). Hors de
 * `RESOURCE_KINDS` pour qu'aucun lecteur de ressources (registre, recherche,
 * rendu de lien) n'ait à l'écarter.
 */
export const POINT_REFERENCE_KIND = 'point';

/**
 * Identifiants des points cités en pastille dans un ou plusieurs contenus,
 * dédoublonnés, dans l'ordre d'apparition. L'identifiant fait foi : le
 * libellé écrit n'est qu'un repère pour qui lit le markdown brut.
 */
export function extractPointIds(...contents: (string | null | undefined)[]): string[] {
	const seen = new Set<string>();
	for (const content of contents) {
		if (!content) continue;
		for (const match of content.matchAll(REFERENCE_REGEX)) {
			const [, rawKind, id, selection] = match;
			// Une sélection (`#3`) n'a pas de sens sur un point : ce n'est pas une pastille.
			if (rawKind.toLowerCase() === POINT_REFERENCE_KIND && !selection) {
				seen.add(id.toLowerCase());
			}
		}
	}
	return [...seen];
}

/**
 * Pastille seule, avec l'espace qui la précède (même grammaire que
 * `REFERENCE_REGEX`). Une sélection (`#3`), qui n'a pas de sens sur un point,
 * est retirée aussi : sans cela, le repère brut resterait dans les aperçus.
 */
const POINT_REFERENCE_WITH_SPACE =
	/[ \t]?\[\[point:[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}(?:#[\d,-]{1,60})?\|[^\]]+\]\]/gi;

/**
 * Retire les pastilles de points d'un texte : ce que lisent l'élève, le lien
 * public et les aperçus. Le texte autour reste tel quel.
 */
export function stripPointReferences(content: string): string {
	return content.replace(POINT_REFERENCE_WITH_SPACE, '');
}

/**
 * Contenu du cahier tel qu'il part vers un lecteur autre que le prof (élève,
 * lien public) : sans pastille. Une pastille est invisible, mais pas secrète
 * tant que le markdown brut l'emporte : le serveur la retire AVANT l'envoi.
 *
 * Rend `null` pour un contenu vide une fois les pastilles retirées : une
 * séance faite seulement de pastilles n'a rien à montrer à l'élève.
 *
 * `hide` retire en plus ce que le lecteur ne doit pas encore voir (sujets
 * d'évaluation cachés, `server/journal-assessments.ts`).
 */
export function contentForReader(
	content: string | null | undefined,
	hide: (content: string) => string = (text) => text
): string | null {
	if (!content) return null;
	const stripped = stripPointReferences(hide(content));
	return stripped.trim() ? stripped : null;
}

/**
 * Travaux à faire tels qu'ils partent vers un lecteur autre que le prof : sans
 * pastille, et sans le travail qui n'était fait QUE de pastilles (rien à faire
 * pour l'élève). Rend une copie : l'ordre et les autres champs sont gardés.
 */
export function homeworkForReader<T extends { content: string }>(
	items: readonly T[],
	hide?: (content: string) => string
): T[] {
	return items.flatMap((item) => {
		const content = contentForReader(item.content, hide);
		return content === null ? [] : [{ ...item, content }];
	});
}

/**
 * Repère écrit dans une pastille `[[point:<id>|<repère>]]`, d'après l'intitulé
 * du point. Retirés : `[`, `]`, `|` (couperaient la référence) et les marques
 * que l'analyseur lit AVANT les références — `$` (formule : le marqueur
 * interne `§M:0§` fuyait dans le repère), `*`, `_`, `~`, `` ` ``, `\`. Le
 * repère n'est qu'une aide à qui lit le markdown brut : l'identifiant fait foi.
 */
export function pointMarkupLabel(name: string): string {
	return name
		.replace(/[[\]|$*_~`\\]/g, ' ')
		.replace(/\s+/g, ' ')
		.trim();
}
