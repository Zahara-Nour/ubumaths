---
title: Lot d'écarts ubumark-formules (V362, V363, L248)
date: 2026-12-24
status: en cours
---

# Lot `ubumark-formules`

## Reprendre ici

_Mis à jour le 2026-12-24, avant toute PR._

- **État** : L248, V363 et V362 codés, testés et poussés, sans PR. `security-auditor` (2026-12-24) : rien de bloquant, `db:migrate` permis. `code-reviewer` : rien de bloquant, suites à donner ci-dessous.
- **Prochaine action** : (1) rollback de la migration `20261224003924` : ajouter `and v.variations #>> r.champ::text[] is not null`, rejouer son test ; (2) suites de la revue de code (section du même nom) ; (3) `check:incremental` et `pnpm voir /dev/cadres --compte admin` si pas encore vus verts ; (4) PR unique, merge, `db:migrate`, clore le lot.
- **En attente de David** : accord sur le texte du commentaire à poster sur arnog/mathlive#3184 (il finit en disant qu'il a été fait à l'aide d'une IA).
- **Pièges** : le chapeau est faux dans tous les navigateurs, pas seulement WebKit.
- **Worktree / branche** : `../ubumaths-wt-ecarts-ubumark-formules`, `fix/ecarts-ubumark-formules`.

## Constats (2026-12-24)

- **L248**, registre inexact : `A:0,25` ne s'affiche pas en code brut. Le parseur lit la virgule comme
  le séparateur de l'issue : probabilité 0, issue « 25 », aucune erreur. Le code brut vient d'une
  ligne sans deux-points (`A 0.25`). `check:ubumark` signale maintenant les deux, les autres blocs
  refusés, et toute commande inconnue de MathLive. Joué sur `data/` (evaluations, annales-bac,
  corrections, fiches ; environ 24 000 formules) : aucune alerte des nouveaux contrôles.
- **V363** : MathLive 0.111.4 ne définit pas `\dots` (ni `\dotsc`, `\dotsb`). Au PDF, `\dots` donne
  déjà des points bas (`typst-generator.ts`). Un modèle qui porte `\dots` est refusé à la
  publication (`dots-command.ts`) ; rien de tel pour les exercices.
- **V362** : mesuré sous WebKit et Chromium, même décalage (`\widehat{ABC}` : lettres de 325 à
  363 px, chapeau de 343 à 363). Cause : `AccentAtom.render` de MathLive calcule la marge par
  `(base.width - accentBox.width) / 2` alors que la boîte SVG a une largeur nulle et s'étire déjà
  sur toute la base. `\widetilde` a le même défaut. 0.111.4 est la dernière version publiée.

## Décisions

- **V363 (David, 2026-12-24)** : la règle du 2026-11-29 (modèles) vaut pour les exercices : jamais `\dots`,
  le rendu du site ne change pas. Les 15 `\dots` de prod sont tous dans une somme → `\cdots`.
  Rendre `\dots` à l'écran a été proposé puis écarté.

## Essai pour V362

Dans `AccentAtom.render`, marge à 0 quand `this.svgAccent` : le chapeau couvre exactement les lettres
(`\widehat{ABC}` : 325 à 363 px pour les deux), `\widetilde` aussi ; `\hat`, `\vec`, `\overline`
inchangés. Fichiers à patcher : `mathlive.mjs`, `mathlive.min.mjs`, `mathlive-ssr.min.mjs` (et les `.js`).

## V362, suite (2026-12-24)

- **David** : corriger notre copie (`pnpm patch`) et aider en amont. Déjà signalé (arnog/mathlive#3181),
  PR ouverte (#3184) : pas de doublon, un commentaire avec les mesures en navigateur qui lui manquent.
- Patch = formule de #3184 (garde la correction d'italique). Mesuré dans de vrais `<math-field>` à
  32 px : `\widehat{ABC}` sous Chromium 158, 39,8 px sur 75,6 avant, 75,6 après ; sous WebKit 27.2,
  34,6 sur 69,8 avant, 69,8 après. `\hat` et `\vec` inchangés.

## Suites de la revue de code

- **Dependabot** : une montée de `mathlive` dans le groupe `appli-minor-and-patch` ferait échouer l'installation (patch d'une version exacte) et bloquerait tout le groupe → ignorer `mathlive` dans `.github/dependabot.yml`, avec un commentaire, et le dire dans la doc.
- **Contrôle des blocs** : vérifier si un bloc refusé peut être dans une citation ou un tableau (`problemesDeBlocs` ne descend que dans `children`, `items`, `choices`).
- **Listes `SPECIALS` / `SPECIAL_BLOCK_LANGUAGES`** : complètes aujourd'hui ; un test qui les compare éviterait un oubli.
- Laissés : faux positif rare de la virgule (`Pile: 2,5 €`), chemin relatif du test.

## Brouillon du commentaire pour arnog/mathlive#3184 (à faire valider par David avant de poster)

> I measured this fix in real browsers, since the description says browser rendering was not run.
>
> Setup: published 0.111.4 `mathlive.min.mjs` against the same file with only this PR's formula applied, read-only `<math-field>` at 32px. Accent width / base width, in px:
>
> | LaTeX             | Chromium 158, before | Chromium 158, after | WebKit 27.2, before | WebKit 27.2, after |
> | ----------------- | -------------------- | ------------------- | ------------------- | ------------------ |
> | `\widehat{ABC}`   | 39.8 / 75.6          | 75.6 / 75.6         | 34.6 / 69.8         | 69.8 / 69.8        |
> | `\widetilde{ABC}` | 39.8 / 75.6          | 75.6 / 75.6         | 34.6 / 69.8         | 69.8 / 69.8        |
> | `\overarc{ABC}`   | 39.8 / 75.6          | 75.6 / 75.6         | 34.6 / 69.8         | 69.8 / 69.8        |
> | `\widehat{A}`     | 11.8 / 24            | 24 / 24             | 11.8 / 24           | 24 / 24            |
>
> After the fix, every accent starts at the left edge of its base. In the screenshots, `\hat{A}` and `\vec{u}` look the same before and after. I did not run the MathLive test suite.
>
> This comment and these measurements were made with the help of an AI.
