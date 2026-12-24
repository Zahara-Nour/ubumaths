/**
 * Contrôles de `pnpm check:ubumark` que le rendu ne signale pas de lui-même :
 * commande LaTeX inconnue de MathLive, bloc refusé par son parseur (sa source
 * s'affiche en code brut), arbre ```probtree lu autrement que voulu (écart L248).
 */
import { validateLatex } from 'mathlive';
import { parseMarkdown } from '#lib/ubumark/index.ts';
import { SPECIAL_BLOCK_LANGUAGES } from '#lib/ubumark/parser/markdown-parser.ts';
import { parseProbTreeContent } from '#lib/ubumark/parser/probability-tree-parser.ts';

/**
 * Probabilité à virgule (`A:0,25`) : la virgule sépare la probabilité de l'issue,
 * l'arbre affiche donc 0 et prend « 25 » pour l'issue, sans une erreur.
 */
const VIRGULE_DECIMALE = /:\s*-?\d+,\d/;
/** Lignes de réglage du bloc, dont le texte est libre */
const REGLAGE = /^\s*(?:root|outcomes|intersection)\s*:/;

/** Commandes que MathLive affiche en code brut sur fond rose, sans doublon */
export function commandesInconnues(latex: string): string[] {
	const inconnues = validateLatex(latex)
		.filter((erreur) => erreur.code === 'unknown-command')
		.map((erreur) => erreur.arg ?? '?');
	return [...new Set(inconnues)];
}

/** Messages d'un bloc ```probtree, lu ou refusé */
function problemesProbtree(source: string): string[] {
	const lignes = source.split('\n');
	const { errors, warnings } = parseProbTreeContent(lignes);
	const virgules = lignes.filter((l) => !REGLAGE.test(l) && VIRGULE_DECIMALE.test(l));
	return [
		...errors.map((e) => (e.content ? `${e.message} « ${e.content.trim()} »` : e.message)),
		...virgules.map(
			(l) => `virgule décimale lue comme un séparateur, écrire un point « ${l.trim()} »`
		),
		// Avec une virgule, la somme est fausse pour cette seule raison
		...(virgules.length ? [] : warnings.map((w) => w.message))
	];
}

/** Blocs refusés et arbres douteux d'un arbre ubumark, listes et choix compris */
export function problemesDeBlocs(node: unknown): string[] {
	if (Array.isArray(node)) return node.flatMap(problemesDeBlocs);
	if (typeof node !== 'object' || node === null) return [];
	const bloc = node as Record<string, unknown>;
	if (bloc.type === 'code-block') {
		const langage = String(bloc.language ?? '');
		if (!SPECIAL_BLOCK_LANGUAGES.includes(langage)) return [];
		const details = langage === 'probtree' ? problemesProbtree(String(bloc.code)) : [];
		return [[`${langage.toUpperCase()} REFUSÉ, affiché en code brut`, ...details].join(' | ')];
	}
	if (bloc.type === 'probability-tree') {
		const details = problemesProbtree(String(bloc.source ?? ''));
		return details.length ? [`PROBTREE : ${details.join(' | ')}`] : [];
	}
	if (bloc.type === 'choice' && Array.isArray(bloc.choices)) {
		// Chaque choix est du markdown : ses blocs sont lus à part
		return bloc.choices.flatMap((choix) =>
			typeof choix === 'string' ? problemesDeBlocs(parseMarkdown(choix).children) : []
		);
	}
	return [...problemesDeBlocs(bloc.children), ...problemesDeBlocs(bloc.items)];
}
