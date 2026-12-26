import prettier from 'eslint-config-prettier';
import { fileURLToPath } from 'node:url';
import { includeIgnoreFile } from '@eslint/compat';
import js from '@eslint/js';
import svelte from 'eslint-plugin-svelte';
import { defineConfig } from 'eslint/config';
import globals from 'globals';
import ts from 'typescript-eslint';
import { loadConfig } from '@sveltejs/load-config';
import requireZodValidation from './eslint-rules/require-zod-validation.js';
import requireSupabaseErrorCheck from './eslint-rules/require-supabase-error-check.js';

// SvelteKit 3 : la config Svelte vit dans les options du plugin `sveltekit()` de vite.config.ts
const loadedSvelteConfig = (await loadConfig('./', { traverse: false }))?.config;
// `version.name` vaut `Date.now()` à chaque chargement : ESLint met la config dans
// l'empreinte de son cache, qui changeait donc à chaque lancement, et les ~1 300
// fichiers Svelte étaient tous relus (Lint de la CI de version : 25 min, cache restauré).
// Ni eslint-plugin-svelte ni svelte-eslint-parser ne lisent `version` : on le retire.
const svelteConfig = loadedSvelteConfig && { ...loadedSvelteConfig, version: undefined };

const gitignorePath = fileURLToPath(new URL('./.gitignore', import.meta.url));

// `canonicalForm` au lieu de `denormalize(normalize(…))` : partagée par les deux
// blocs `no-restricted-syntax` ci-dessous.
const CANONICAL_FORM_RULE = {
	selector:
		"CallExpression[callee.name='denormalize'] > CallExpression.arguments[callee.name='normalize']",
	message:
		'Écrire `canonicalForm(…)` (`#lib/mathAST/normal/canonical-form.ts`) au lieu de `denormalize(normalize(…))`.'
};

export default defineConfig(
	includeIgnoreFile(gitignorePath),
	{
		ignores: ['extern/**', 'externe/**', 'static/upsilon-simulator/**']
	},
	js.configs.recommended,
	...ts.configs.recommended,
	...svelte.configs.recommended,
	prettier,
	...svelte.configs.prettier,
	{
		languageOptions: {
			globals: { ...globals.browser, ...globals.node }
		},
		rules: {
			// typescript-eslint strongly recommend that you do not use the no-undef lint rule on TypeScript projects.
			// see: https://typescript-eslint.io/troubleshooting/faqs/eslint/#i-get-errors-from-the-no-undef-rule-about-global-variables-not-being-defined-even-though-there-are-no-typescript-errors
			'no-undef': 'off',
			// Allow variables starting with _ to be unused (common convention for intentionally unused variables)
			'@typescript-eslint/no-unused-vars': [
				'error',
				{
					argsIgnorePattern: '^_',
					varsIgnorePattern: '^_',
					caughtErrorsIgnorePattern: '^_'
				}
			],
			// Disable navigation resolve requirement - we use static string literals which are safe
			'svelte/no-navigation-without-resolve': 'off',
			// Disable overly strict Svelte rules that produce false positives for legitimate patterns
			'svelte/no-dom-manipulating': 'off', // Required for canvas/WebGL (MathGraph32, MathLive)
			'svelte/no-at-html-tags': 'off', // Required for sanitized markdown rendering
			'svelte/prefer-svelte-reactivity': 'warn', // Sometimes $state is more appropriate than Svelte wrappers
			'svelte/prefer-writable-derived': 'warn' // Sometimes $state + $effect is clearer than $derived
		}
	},
	{
		files: ['**/*.svelte', '**/*.svelte.ts', '**/*.svelte.js'],
		languageOptions: {
			parserOptions: {
				projectService: true,
				extraFileExtensions: ['.svelte'],
				parser: ts.parser,
				svelteConfig
			}
		}
	},
	// Custom rules for API routes
	{
		files: ['src/routes/api/**/*.ts'],
		plugins: {
			custom: {
				rules: {
					'require-zod-validation': requireZodValidation
				}
			}
		},
		rules: {
			'custom/require-zod-validation': 'error'
		}
	},
	// Une requête PostgREST qui échoue rend `data === null` sans lever : ignorer
	// `error`, c'est afficher un écran vide sans trace. La règle exige seulement
	// que l'erreur soit nommée ; ce qu'on en fait reste une décision de contexte.
	{
		files: ['src/**/*.ts', 'src/**/*.svelte'],
		ignores: ['src/**/__tests__/**', 'src/**/*.test.ts', 'src/**/*.spec.ts'],
		plugins: {
			supabase: {
				rules: {
					'require-error-check': requireSupabaseErrorCheck
				}
			}
		},
		rules: {
			'supabase/require-error-check': 'error'
		}
	},
	// `use:enhance` passe par celui du projet (`#lib/utils/enhance.ts`) : sur une
	// coupure réseau, il garde la page et la saisie au lieu d'afficher « 500 ».
	// Un import direct de SvelteKit ferait retomber le formulaire dans le piège.
	{
		files: ['src/**/*.ts', 'src/**/*.svelte'],
		ignores: ['src/lib/utils/enhance.ts'],
		rules: {
			'no-restricted-imports': [
				'error',
				{
					paths: [
						{
							name: '$app/forms',
							importNames: ['enhance', 'applyAction'],
							message:
								"Importer `enhance` et `applyAction` depuis '#lib/utils/enhance.ts' : ils gardent la page et la saisie quand la connexion est perdue."
						}
					]
				}
			]
		}
	},
	// La forme canonique d'une expression a un nom : `canonicalForm`
	// (`#lib/mathAST/normal/canonical-form.ts`). Écrit en ligne, l'appel se
	// recopie sans qu'on sache qu'il sert à comparer ou à calculer, pas à
	// montrer (ADR 0032). Règle AST : les appels écrits sur plusieurs lignes
	// sont vus aussi.
	{
		files: ['src/**/*.ts', 'src/**/*.svelte'],
		ignores: ['src/**/__tests__/**', 'src/**/*.test.ts', 'src/**/*.spec.ts'],
		rules: {
			'no-restricted-syntax': ['error', CANONICAL_FORM_RULE]
		}
	},
	// Règle 2 de CLAUDE.md : `MySelect` / `MyCheckbox`, jamais `<select>` ni
	// `<input type="checkbox">` natifs (style du site, 44 px au doigt). Le bloc
	// redonne la règle `canonicalForm` : un second `no-restricted-syntax`
	// remplace le premier au lieu de s'y ajouter. Hors garde : les briques de
	// Shadcn (`ui/`, le calendrier y garde ses listes natives) et les pages `/dev/`.
	{
		files: ['src/**/*.svelte'],
		ignores: ['src/**/__tests__/**', 'src/lib/components/ui/**', 'src/routes/**/dev/**'],
		rules: {
			'no-restricted-syntax': [
				'error',
				CANONICAL_FORM_RULE,
				{
					selector: "SvelteElement[kind='html'][name.name='select']",
					message:
						'Liste déroulante : `MySelect` (`#lib/components/MySelect.svelte`), jamais `<select>` natif (règle 2 de CLAUDE.md).'
				},
				{
					selector:
						"SvelteElement[kind='html'][name.name='input'] > SvelteStartTag > SvelteAttribute[key.name='type'] > SvelteLiteral[value='checkbox']",
					message:
						'Case à cocher : `MyCheckbox` (`#lib/components/MyCheckbox.svelte`), jamais `<input type="checkbox">` natif (règle 2 de CLAUDE.md).'
				}
			]
		}
	}
);
