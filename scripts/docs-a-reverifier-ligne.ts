/**
 * La ligne d'une doc à revérifier, sans dépendance : partagée par
 * `pnpm docs:a-reverifier` (scripts/docs-a-reverifier.ts) et le bilan de la tâche
 * de nuit (scripts/nuit/logique.ts), qui ne charge pas la garde de doc pour ça.
 */

export interface ReverifyLine {
	doc: string;
	/** AAAA-MM-JJ */
	verifie: string;
	/** Nombre de fichiers de son `couvre:` modifiés depuis. */
	count: number;
}

const plural = (n: number, one: string, many: string): string => `${n} ${n === 1 ? one : many}`;

/** Une ligne par doc, puis le reste compté quand `total` en annonce plus. */
export function formatReport(docs: ReverifyLine[], total = docs.length): string[] {
	const lines = docs.map(
		({ doc, verifie, count }) =>
			`${doc.replace(/^docs\//, '')} — revérifiée le ${verifie}, ` +
			plural(count, 'fichier modifié', 'fichiers modifiés') +
			' depuis'
	);
	const rest = total - docs.length;
	if (rest > 0) lines.push(`… et ${plural(rest, 'autre', 'autres')}`);
	return lines;
}
