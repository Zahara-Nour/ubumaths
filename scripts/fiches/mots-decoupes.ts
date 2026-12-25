/**
 * Mots découpés lettre par lettre dans le Typst d'une fiche (`a i r e`)
 * =====================================================================
 *
 * Un nom de plusieurs lettres écrit dans une formule sans `\text` sort en lettres
 * séparées : au moins quatre lettres minuscules d'affilée le signalent.
 *
 * Les chiffres d'un nombre surligné (`\overline{abcd}`) sortent séparés eux aussi,
 * mais exprès : `overline(a b c d)` n'est pas signalé (écart L271).
 */

const NOMBRE_SURLIGNE = /\boverline\(([a-z] )+[a-z]\)/g;

/** Mots découpés trouvés dans un document Typst, chacun une seule fois. */
export function motsDecoupes(typst: string): string[] {
	const sansNombres = typst.replace(NOMBRE_SURLIGNE, 'overline()');
	return [...new Set(sansNombres.match(/\b([a-z] ){3,}[a-z]\b/g) ?? [])];
}
