/**
 * Les jobs d'un run de CI qui tournent anormalement longtemps, en direct
 * =====================================================================
 *
 * Appelé par `pnpm deploy:prod` pendant qu'il attend la CI de la version :
 * `tsx scripts/durees/jobs-lents.ts <n° du run>`. Écrit une ligne par job en cours
 * depuis plus de 3 fois sa référence (scripts/durees/reference.json) :
 * `<nom du job>\t<message>`. La règle est dans logique.ts (`jobsLents`).
 *
 * N'arrête jamais rien : GitHub ou la référence illisibles → rien sur la sortie
 * standard, code 1, et le script appelant continue d'attendre comme avant.
 */

import { spawnSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { z } from 'zod';
import { jobsLents, lireReference } from './logique.ts';

const RACINE = resolve(dirname(fileURLToPath(import.meta.url)), '../..');

/** Ce que l'API `actions/runs/<id>/jobs` rend, réduit aux champs lus. */
const ReponseSchema = z.object({
	jobs: z
		.array(
			z.object({
				name: z.string().min(1).max(300),
				status: z.string().max(50),
				started_at: z.string().max(50).nullable(),
				completed_at: z.string().max(50).nullable(),
				html_url: z.string().url().max(500).optional()
			})
		)
		.max(500)
});

function principal(): number {
	const run = process.argv[2] ?? '';
	if (!/^\d{1,20}$/.test(run)) {
		console.error('Usage : tsx scripts/durees/jobs-lents.ts <n° du run>');
		return 1;
	}
	const reference = lireReference(
		readFileSync(join(RACINE, 'scripts/durees/reference.json'), 'utf8')
	);
	if (reference === null) return 1;
	const r = spawnSync('gh', ['api', `repos/{owner}/{repo}/actions/runs/${run}/jobs?per_page=100`], {
		cwd: RACINE,
		encoding: 'utf8',
		maxBuffer: 16 * 1024 * 1024
	});
	if (r.status !== 0) return 1;
	let brut: unknown;
	try {
		brut = JSON.parse(r.stdout);
	} catch {
		return 1;
	}
	const lu = ReponseSchema.safeParse(brut);
	if (!lu.success) return 1;
	for (const lent of jobsLents(lu.data.jobs, reference, new Date())) {
		console.log(`${lent.nom}\t${lent.message}`);
	}
	return 0;
}

process.exitCode = principal();
