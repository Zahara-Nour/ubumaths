---
title: Étudier une fonction par morceaux (tableau de valeurs, résoudre)
date: 2026-11-29
status: PR 1 codée
---

# Chantier `morceaux-etude` — étudier une fonction par morceaux, morceau par morceau

## Reprendre ici

_Mis à jour le 2026-11-29, PR 1 (Tabuler) codée, commitée, pas encore poussée._

- **État** : phase 0 validée (« je te suis », 2026-11-29) ; PR 1 codée et testée, revue faite, doc `atelier.md` à jour.
- **Prochaine action** : retirer `src/lib/components/atelier/__tests__/__screenshots__/` (capture d'échec d'un test instable, accord de David), puis push, PR, `pnpm pr:merger`. Ensuite PR 2 (`.résoudre`).
- **En attente de David** : (1) accord pour retirer ce dossier ; (2) **Q1 pas tranchée** (étapes par morceau ou réponse seule pour `.résoudre`) — ne pas appliquer la recommandation. Q2 : PR 1 seule d'abord (le choix qui ne change rien).
- **Pièges en cours** : lancer les tests navigateur avec `--browser.headless --browser.screenshotFailures=false` (sinon un échec laisse un dossier `__screenshots__/` qui fait planter `lint:fast`). `.tabuler` avec bornes exige `pas`.
- **Worktree / branche** : `../ubumaths-wt-morceaux-etude`, `feat/morceaux-tabuler`.

## Contexte

Aujourd'hui (Q3 de `fonctions-par-morceaux`, `piecewise-refusals.ts`), une fonction par morceaux, ou
une fonction qui en cite une, est refusée par toutes les commandes et tous les boutons d'étude :
« f est définie par morceaux : .résoudre ne l'étudie pas encore… ». Seules ses images (`f(3)`) et
`.domaine f` marchent.

Mesuré le 2026-11-29 avec `f(x) = x pour x < 0, x^2 sinon` :

- la grille calcule déjà le tableau juste quand on l'appelle sans passer par le refus
  (`atelier.tabulate`) : −2 → −2, −1 → −1… ;
- le moteur résout déjà sur un intervalle : `.résoudre x^2 = 4 dans [0 ; +∞[` → `S = {2}`,
  `.résoudre x = 4 dans ]-∞ ; 0[` → « Pas de solution dans cet intervalle »,
  `.résoudre x^2 < 4 dans [0;+∞[` → `S = [0 ; 2[`.

Questions ouvertes d'avant, **non tranchées** (chantier `fonctions-morceaux`, ne pas les prendre pour
décidées) : (a) `j = f(3)` reste juste quand le curseur sort 3 de l'ensemble de f ; (b) `ℝ \ {k}`
refusé.

## Découpage proposé

1. **PR 1 — Tabuler** : bouton « Tabuler » de la carte et `.tabuler f`.
2. **PR 2 — Résoudre une équation** : `.résoudre f(x) = 4` et le bouton « Résoudre f(x) = 0 ».
3. **PR 3 — Résoudre une inéquation** : `.résoudre f(x) < 4`.
4. Hors chantier pour l'instant (plus dur : que se passe-t-il à la coupure ?) : `.dériver`,
   `.variations`, `.limite`. Un chantier à part, si David le veut.

## Phase 0 — comportements (à valider par David)

Exemple de tout ce qui suit : `f(x) = x pour x < 0, x^2 sinon`.

### PR 1 — Tabuler

- Nominal : « Tabuler » (ou `.tabuler f de -2 à 2`) écrit le tableau dans la grille comme pour une
  autre fonction : −2 → −2, −1 → −1, 0 → 0, 1 → 1, 2 → 4. Chaque image vient du bon morceau.
- Nominal : une fonction qui en cite une (`g(x) = f(x) + 1`) se tabule aussi.
- Limite : un nombre hors de l'ensemble (`f(x) = x pour x < 0, 1 pour x = 0` tabulée de −2 à 2) :
  la case de 1 et de 2 dit ce que dit une autre fonction hors de son ensemble (comme `√x` en −1),
  pas d'erreur.
- Limite : un morceau en un point (`… , 1 pour x = 0`) : la case de 0 vaut 1.
- Erreur : une fonction par morceaux en attente (`k` pas encore défini) → le refus d'aujourd'hui
  (« f attend k… »).
- Les autres commandes (`.dériver`, `.variations`, `.limite`…) refusent toujours, avec le même message.

### PR 2 — Résoudre une équation

- Nominal : `.résoudre f(x) = 4` → `S = {2}`. Pour x < 0, x = 4 n'est pas solution (4 n'est pas
  < 0) ; pour x ≥ 0, x² = 4 donne −2 ou 2, seul 2 est ≥ 0.
- Nominal : le bouton « Résoudre f(x) = 0 » → `S = {0}`.
- Nominal : `.résoudre f(x) = -3` → `S = {−3}` (seul le premier morceau en donne une).
- Limite : aucune solution → `S = ∅`, comme une autre fonction.
- Limite : un morceau en un point (`1 pour x = 0`) : `.résoudre f(x) = 1` le compte (0 est solution
  si 1 = 1).
- Limite : `.résoudre f(x) = g(x)` où g est une fonction ordinaire : chaque morceau de f contre g.
  Deux fonctions par morceaux l'une contre l'autre → refus pour l'instant, qui le dit.
- Erreur : une équation que le moteur ne sait pas résoudre sur un morceau → le refus du moteur, en
  disant quel morceau (« pour x ≥ 0 : … »).

**Q1 (David)** : la réponse de `.résoudre` montre ses étapes (le bouton « étapes »). Pour une fonction
par morceaux, je propose **une étape par morceau**, comme on le fait sur papier :

> Pour x < 0 : x = 4, mais 4 n'est pas < 0, pas de solution.
> Pour x ≥ 0 : x² = 4, x = −2 ou x = 2 ; seul 2 est ≥ 0.
> S = {2}

Ou seulement la réponse `S = {2}`, sans étapes ?

**Q2 (David)** : je fais la PR 1 seule d'abord (petite, utile tout de suite), puis la PR 2 après votre
réponse à Q1 ? Ou les deux d'un coup ?

### PR 3 — Résoudre une inéquation (pour mémoire, détaillée après la PR 2)

- `.résoudre f(x) < 4` → `S = ]−∞ ; 2[` : tout x < 0 (x < 4 toujours vrai), et 0 ≤ x < 2.

## PR 1 — Tabuler (`feat/morceaux-tabuler`)

- Phase 0 : « je te suis » de David (2026-11-29). Q1 et Q2 sans réponse : Q2 → PR 1 seule (ne change rien) ; Q1 reposée avant la PR 2.
- [x] tests : `morceaux-tabuler.test.ts` (rouges sans : refus Q3) ; `morceaux-tabuler-carte.svelte.test.ts` (vert avant aussi : le bouton passait déjà par `atelier.tabulate`, sans le refus — garde).
- [x] `calcul.ts` : `.tabuler` exempté du refus Q3 ; l'ancienne ligne `.tabuler f` du test Q3 retirée.
- Écart à la phase 0 : une fonction en attente refuse avec le message de toute fonction en attente (« Le résultat dépend de k : donne-lui une valeur… »), pas « f attend k… » ; rien n'est écrit.
- [x] serveur atelier 7 071 verts (+ la ligne Q3 retirée) ; navigateur atelier 704 verts + `CurveSettings` instable sous charge (15/15 seul) ; `check:incremental` 0, cliquet tenu.
- [x] revue `code-reviewer` (Sonnet) : aucun bug ; `g(x) = f(2x)`, `f(x)·f(x)`, `f′` se tabulent juste ; commentaire de `piecewise-refusals.ts` et doc `atelier.md` mis à jour.
- Pas de vérification dans Chrome : rendu identique à toute fonction tabulée (grille), couvert par le test navigateur de la carte.
