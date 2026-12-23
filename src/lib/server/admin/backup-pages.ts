/**
 * Lecture complète d'une table, page par page : PostgREST plafonne une lecture non bornée, sans
 * erreur.
 *
 * @module server/admin/backup-pages
 */

/** Lignes par lecture */
const PAGE_SIZE = 1000;

/** Toutes les lignes d'une requête, page par page (ordre total exigé dans `readPage`). */
export async function fetchAllPages<Row>(
	failure: string,
	readPage: (
		from: number,
		to: number
	) => PromiseLike<{ data: Row[] | null; error: { message: string } | null }>
): Promise<Row[]> {
	const rows: Row[] = [];
	for (let from = 0; ; from += PAGE_SIZE) {
		const { data, error } = await readPage(from, from + PAGE_SIZE - 1);
		if (error) throw new Error(`${failure} : ${error.message}`);
		const page = data ?? [];
		for (const row of page) rows.push(row);
		if (page.length < PAGE_SIZE) return rows;
	}
}
