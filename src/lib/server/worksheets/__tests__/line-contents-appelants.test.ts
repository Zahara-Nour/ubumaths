/**
 * `line-contents.ts` lit la correction SANS règle d'accès (client service) : ses appelants sont
 * comptés. Un nouvel appelant se vérifie (lignes déjà obtenues avec les droits de la personne,
 * jamais un identifiant venu de la requête), puis s'ajoute ici.
 */
import { readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { expect, it } from 'vitest';

const CALLERS = [
	'src/lib/server/worksheets/shared-worksheet.ts',
	'src/routes/(protected)/dashboard/student/cahier-texte/fiche/[id]/+page.server.ts',
	'src/routes/api/student/worksheets/[assignmentId]/+server.ts',
	'src/routes/api/student/worksheets/[assignmentId]/exercises/[exerciseId]/report/+server.ts'
];

it('seuls les appelants vérifiés lisent le contenu des lignes avec le client service', () => {
	const found = readdirSync('src', { recursive: true, encoding: 'utf8' })
		.map((path) => join('src', path))
		.filter((path) => /\.(ts|svelte)$/.test(path) && !path.includes('__tests__'))
		.filter((path) => /from '[^']*\/line-contents(\.ts)?'/.test(readFileSync(path, 'utf8')))
		.sort();
	expect(found).toEqual(CALLERS);
});
