/**
 * Formules qui bloquaient MathLive : garde de `patches/mathlive-0.111.4.patch`.
 *
 * Corrections reprises de MathLive 0.112.0 et 0.112.1 (options de `\bbox`, lecture d'un nombre en
 * fin de formule, option mal formée, temps de rendu qui doublait à chaque groupe imbriqué portant un
 * exposant, arnog/mathlive#3147, écart V438). Rouge = le patch n'est plus appliqué : le refaire, ou le
 * retirer si la version installée contient ces corrections.
 *
 * Chaque formule est rendue dans un processus à part, arrêté au bout de `LIMITE_MS` : une boucle
 * sans fin figerait vitest, dont le délai ne coupe pas un calcul synchrone.
 */
import { execFile } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { promisify } from 'node:util';
import { describe, it } from 'vitest';

const LIMITE_MS = 10_000;

const executer = promisify(execFile);

/** Rend les formules dans un processus à part ; rejette s'il dépasse la limite. */
async function rendre(...formules: string[]): Promise<string[]> {
	const script = `
		import { convertLatexToMarkup } from 'mathlive/ssr';
		console.log(JSON.stringify(${JSON.stringify(formules)}.map((f) => convertLatexToMarkup(f))));
	`;
	const { stdout } = await executer(process.execPath, ['--input-type=module', '--eval', script], {
		timeout: LIMITE_MS,
		killSignal: 'SIGKILL',
		maxBuffer: 10_000_000
	});
	return JSON.parse(stdout);
}

/** Une formule entourée `niveaux` fois : `imbriquer('{', '}^2', 2)` donne `{{x}^2}^2`. */
const imbriquer = (avant: string, apres: string, niveaux: number) =>
	avant.repeat(niveaux) + 'x' + apres.repeat(niveaux);

describe.concurrent('formules qui bloquaient MathLive', () => {
	it.for([
		['options de \\bbox', `\\bbox[,)${')_)'.repeat(40)}"x]{x}`],
		['nombre hexadécimal en fin de formule', '\\char x4A'],
		['couleur en fin de formule', '\\color x1f'],
		['option entre accolades', '\\rule[{1em}]{1em}{2em}'],
		['option mal formée', '\\rule[1em\\alpha]{1em}{2em}+z']
	])('%s : le rendu se termine', { timeout: 2 * LIMITE_MS }, async ([, formule], { expect }) => {
		await expect(rendre(formule)).resolves.toHaveLength(1);
	});

	// Sans la correction, 18 niveaux prennent de 1 à 4 s et chaque niveau double : 40 ne finissent jamais
	it.for([
		['groupes', imbriquer('{', '}^2', 40)],
		['indices', imbriquer('{', '}_2', 40)],
		['parenthèses', imbriquer('\\left(1+', '\\right)^2', 40)],
		['tailles alternées', imbriquer('{\\Huge {\\small ', '}^2}^2', 20)]
	])(
		'%s imbriqués portant un exposant : le rendu se termine',
		{ timeout: 2 * LIMITE_MS },
		async ([, formule], { expect }) => {
			const [rendu] = await rendre(formule);
			expect(rendu).toContain('ML__latex');
			expect(rendu).not.toContain('ML__error');
		}
	);

	it(
		'les écritures correctes gardent leur sens',
		{ timeout: 2 * LIMITE_MS },
		async ({ expect }) => {
			const [hexa, groupee, simple, cadre] = await rendre(
				'\\char x4A',
				'\\rule[{1em}]{1em}{2em}',
				'\\rule[1em]{1em}{2em}',
				'\\bbox[3px, rgb(1, 2, 3), border: 1px solid red]{x}'
			);
			expect(hexa).toContain('>J<');
			expect(groupee).toBe(simple);
			expect(simple).toContain('vertical-align:1em');
			// Les virgules de `rgb(…)` ne coupent pas la couleur
			expect(cadre).toMatch(/rgb\(1, ?2, ?3\)|#010203/);
			expect(cadre).toContain('1px solid red');
		}
	);

	// Les tests ci-dessus ne lisent que le fichier du serveur ; le navigateur charge les deux autres
	it.for(['mathlive.mjs', 'mathlive.min.mjs', 'mathlive-ssr.min.mjs'])(
		'%s porte les corrections',
		(fichier, { expect }) => {
			const code = readFileSync(`node_modules/mathlive/${fichier}`, 'utf-8');
			expect(code).not.toContain('(?:(?:[^(]*\\)){2})*');
			expect(code).toMatch(/this\.index ?< ?this\.tokens\.length ?&& ?\w+\.test\(/);
			expect(code).toMatch(/this\.index ?<= ?chiphreStart/);
			expect(code).toMatch(/\.type ?===? ?"subsup" ?&& ?\w+\.scalingFactor ?===? ?1/);
			expect(code).toMatch(/\.getScriptMetrics\(\w+\)/);
			expect(code).toContain('!/\\bML__left-right\\b/.test(');
		}
	);
});
