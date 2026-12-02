/**
 * Captures NumWorks du banc des courbes difficiles (chantier calculatrice, K5).
 *
 * Pour chaque cas de `src/lib/grapheur/banc-trace.ts` : ouvre le Grapheur du
 * simulateur, écrit l'expression, impose la fenêtre (menu Axes), trace, et garde
 * la zone du graphe dans `static/dev/banc-trace/<id>.png`. La page
 * `/dev/banc-trace` les montre à côté de notre tracé.
 *
 * Prérequis : le simulateur compilé dans le dépôt principal (`extern/`, ignoré
 * par git) — voir `docs/pratiques/` ou la mémoire « numworks-simulateur ».
 *
 * Usage : pnpm exec tsx scripts/banc-trace-numworks.ts [<id>…]
 */

import { execFileSync } from 'node:child_process';
import { existsSync, mkdirSync, mkdtempSync, readdirSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import path from 'node:path';
import { BENCH_CASES } from '../src/lib/grapheur/banc-trace.ts';

const MAIN_REPO = execFileSync('git', ['worktree', 'list', '--porcelain'], { encoding: 'utf8' })
	.split('\n')[0]
	.replace(/^worktree /, '');
const SIMULATOR = path.join(
	MAIN_REPO,
	'extern/numworks-epsilon/epsilon/output/release/macos/arm64/epsilon.bin'
);
const OUT_DIR = path.resolve('static/dev/banc-trace');

/** La zone du graphe dans l'écran de 320 × 240 : sous la barre « Auto  Axes  Naviguer  Calcul ». */
const GRAPH_CROP = '320x182+0+58';

/** Un nombre tapé touche à touche. */
function numberKeys(value: number): string[] {
	const names: Record<string, string> = {
		'0': 'Zero',
		'1': 'One',
		'2': 'Two',
		'3': 'Three',
		'4': 'Four',
		'5': 'Five',
		'6': 'Six',
		'7': 'Seven',
		'8': 'Eight',
		'9': 'Nine',
		'.': 'Dot',
		'-': 'Minus'
	};
	return [...String(value)].map((c) => {
		const key = names[c];
		if (!key) throw new Error(`caractère non prévu dans ${value} : ${c}`);
		return key;
	});
}

/** Bornes d'un axe dans son sous-menu : Auto coupé, minimum, maximum, Valider. */
function axisKeys(min: number, max: number): string[] {
	return [
		'EXE',
		'EXE',
		'Down',
		...numberKeys(min),
		'EXE',
		...numberKeys(max),
		'EXE',
		'Down',
		'EXE'
	];
}

function scenario(keys: readonly string[]): string {
	const lines = ['NWST', '**.**.**', 'epsilon', 'fr', 'light'];
	for (const key of keys) lines.push(key, 'Idle');
	return lines.join('\n') + '\n';
}

function main(): void {
	if (!existsSync(SIMULATOR)) {
		console.error(
			`Simulateur absent : ${SIMULATOR}\nLe compiler d'abord (make PLATFORM=simulator epsilon.app).`
		);
		process.exit(1);
	}
	const wanted = process.argv.slice(2);
	const cases = wanted.length ? BENCH_CASES.filter((c) => wanted.includes(c.id)) : BENCH_CASES;
	mkdirSync(OUT_DIR, { recursive: true });
	const work = mkdtempSync(path.join(tmpdir(), 'banc-trace-'));

	for (const bench of cases) {
		const { xMin, xMax, yMin, yMax } = bench.viewport;
		const keys = [
			...['Right', 'EXE'], // le Grapheur, deuxième application de l'accueil
			...bench.numworksKeys,
			...['Down', 'Down', 'EXE'], // « Tracer le graphique »
			...['Up', 'Right', 'EXE'], // bouton « Axes »
			// « Rendre orthonormé » n'est pas toujours en tête du menu : on part
			// du bas (Valider, Type de repère, Valeurs de Y, Valeurs de X).
			...Array.from({ length: 8 }, () => 'Down'),
			...['Up', 'Up', 'Up', ...axisKeys(xMin, xMax)],
			...['Down', ...axisKeys(yMin, yMax)],
			...Array.from({ length: 8 }, () => 'Down'),
			'EXE' // « Valider » du menu Axes
		];
		const file = path.join(work, `${bench.id}.nwt`);
		const shots = path.join(work, bench.id);
		mkdirSync(shots);
		writeFileSync(file, scenario(keys));
		execFileSync(SIMULATOR, [
			'--headless',
			'--load-state-file',
			file,
			'--take-all-screenshots',
			shots + '/'
		]);
		const last = readdirSync(shots).sort().at(-1);
		if (!last) throw new Error(`aucune capture pour ${bench.id}`);
		const target = path.join(OUT_DIR, `${bench.id}.png`);
		execFileSync('magick', [
			path.join(shots, last),
			'-crop',
			GRAPH_CROP,
			'+repage',
			'-strip',
			target
		]);
		console.log(`✓ ${bench.id} → ${path.relative(process.cwd(), target)}`);
	}
}

main();
