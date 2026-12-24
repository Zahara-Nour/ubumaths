---
title: Lot d'écarts ubumark-formules (V362, V363, L248)
date: 2026-12-24
status: en cours
---

# Lot `ubumark-formules`

## Reprendre ici

_Mis à jour le 2026-12-24, PR ouverte._

- **État** : L248, V363 et V362 codés, revus, suites de revue faites, vérifiés à l'écran ; PR unique ouverte.
- **Prochaine action** : merger la PR (CI verte), `db:migrate` de `20261224003924` (lister avant les migrations en attente), puis clore V362, V363, L248 et le lot dans le registre, archiver ce journal.
- **En attente de David** : rien.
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

## Suites de la revue de code (faites le 2026-12-24)

- **Dependabot** ignore `mathlive` (`.github/dependabot.yml`), dit dans `environnement-de-dev.md`.
- **Contrôle des blocs** : citations et encadrés sont vus (`children`), figé par un test ; une cellule de
  tableau ne porte que du texte.
- **`SPECIALS`** : typé par `SpecialBlockLanguage`, un langage absent de la liste ne compile pas.
- **Rollback** de la migration : ignore un texte absent.
- Laissés : faux positif rare de la virgule (`Pile: 2,5 €`), chemin relatif du test.
- Écran : `/dev/cadres`, Safari et Chrome, le chapeau couvre « ABC ».

## Commentaire amont

Posté le 2026-12-24 avec l'accord de David : <https://github.com/arnog/mathlive/pull/3184#issuecomment-8015211282>. Texte et mesures y sont.
