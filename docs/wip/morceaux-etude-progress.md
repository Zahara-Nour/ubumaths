---
title: Étudier une fonction par morceaux (tableau de valeurs, résoudre)
date: 2026-11-29
status: PR 1 (#3377), PR 2 (#3387) et PR 3 (#3400) mergées, clôture à décider par David
---

# Chantier `morceaux-etude` — étudier une fonction par morceaux, morceau par morceau

## Reprendre ici

_Mis à jour le 2026-11-29, après #3400 (PR 3, Résoudre une inéquation)._

- **État** : les 3 PR du découpage mergées : #3377 (Tabuler), #3387 (`.résoudre f(x) = …`), #3400 (`.résoudre f(x) < …`). Non déployées (`deploy:prod` sur demande de David seulement).
- **Prochaine action** : aucune dans le découpage. À David : clore le chantier (versement : le durable est déjà dans `docs/systeme/atelier.md`, archiver ce journal) ou ouvrir le point 4 hors chantier (`.dériver`, `.variations`, `.limite` d'une fonction par morceaux).
- **En attente de David** : clôture ou suite (point 4). (b) `ℝ \ {k}` (ancien chantier `fonctions-morceaux`) seule ouverte, hors chantier ; (a) faite par #3303.
- **Pièges en cours** : édition par heredoc Python long bloquée → script dans le scratchpad, `python3 -I`. `toCustom` écrit `x<-2`, illisible par `astOf` (d'où `relationText`). Refus connus : morceaux sans étapes sur ℝ (`\sqrt{x-1}`, `\ln`, `|x|`), `; x`. `pieceDomainsOf` ignore un ensemble « sur » d'une fonction par morceaux (inatteignable).
- **Worktree / branche** : aucun (celui de la PR 3 retiré).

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

**Q1 — TRANCHÉE par David le 2026-11-29 : une étape par morceau.** La réponse de `.résoudre` montre ses étapes (le bouton « étapes »). Pour une fonction
par morceaux, je propose **une étape par morceau**, comme on le fait sur papier :

> Pour x < 0 : x = 4, mais 4 n'est pas < 0, pas de solution.
> Pour x ≥ 0 : x² = 4, x = −2 ou x = 2 ; seul 2 est ≥ 0.
> S = {2}

Ou seulement la réponse `S = {2}`, sans étapes ?

**Q2 (David)** : je fais la PR 1 seule d'abord (petite, utile tout de suite), puis la PR 2 après votre
réponse à Q1 ? Ou les deux d'un coup ?

### PR 3 — Résoudre une inéquation (à valider par David)

Mesuré le 2026-11-29 : le moteur donne déjà le bon ensemble sur un morceau (`x < 4 dans ]−∞ ; 0[` →
`]−∞ ; 0[`, `x^2 < 4 dans [0 ; +∞[` → `[0 ; 2[`, `x > 4 dans ]−∞ ; 0[` → `∅`), mais **sans étapes**
quand on lui donne l'ensemble ; sans ensemble, `x^2 < 4` a ses étapes (→ `]−2 ; 2[`).

- Nominal : `.résoudre f(x) < 4` → `S = ]−∞ ; 2[`. Pour x < 0 : x < 4, vrai pour tous ces nombres ;
  pour x ≥ 0 : x² < 4 donne ]−2 ; 2[, on garde [0 ; 2[ ; on réunit.
- Nominal : les quatre signes `<`, `>`, `≤`, `≥` (et `\le`, `\geq`…). `.résoudre f(x) > 0` →
  `S = ]0 ; +∞[` (x < 0 n'en donne aucun ; x ≥ 0 : x² > 0 donne tout sauf 0, on garde ]0 ; +∞[).
- Limite, à la coupure : `.résoudre f(x) ≤ 0` → `S = ]−∞ ; 0]` (]−∞ ; 0[ et {0} réunis en un seul
  intervalle, pas `]−∞ ; 0[ ∪ {0}`).
- Limite : aucune solution → `S = ∅` ; tous les nombres → `S = ℝ`.
- Limite : morceau constant (`2 pour x < 0`) : `2 < 4` vraie → tout le morceau ; fausse → rien
  (comme l'équation de la PR 2). Morceau en un point (`1 pour x = 0`) : 0 gardé si `1 < 4`.
- Limite : `.résoudre f(x) < g(x)` (g ordinaire) : chaque morceau de f contre g, comme la PR 2.
- Refus gardés, comme la PR 2 : `dans`, deux fonctions par morceaux, une fonction qui cite f
  (`g(x) = f(x) + 1`), `f(2x)`, `f′`, `≠`. Un morceau que le moteur ne sait pas faire : « Pour x < 0 :
  je ne sais pas encore résoudre … ».
- Pas de bouton neuf : la carte n'a que « Résoudre f(x) = 0 ».

**Q1 (David)** : les étapes, une par morceau comme la PR 2, avec une ligne de plus « on garde » :

> Pour x ≥ 0, f(x) = x² : x² < 4 (étapes habituelles) → x entre −2 et 2 ;
> on garde les nombres ≥ 0 : [0 ; 2[.
> On réunit : S = ]−∞ ; 2[

Je résous d'abord le morceau comme une inéquation ordinaire (les étapes que l'élève connaît), puis je
garde les nombres du morceau. Ça te va ?

## PR 1 — Tabuler (`feat/morceaux-tabuler`)

- Phase 0 : « je te suis » de David (2026-11-29). Q1 et Q2 sans réponse : Q2 → PR 1 seule (ne change rien) ; Q1 reposée avant la PR 2.
- [x] tests : `morceaux-tabuler.test.ts` (rouges sans : refus Q3) ; `morceaux-tabuler-carte.svelte.test.ts` (vert avant aussi : le bouton passait déjà par `atelier.tabulate`, sans le refus — garde).
- [x] `calcul.ts` : `.tabuler` exempté du refus Q3 ; l'ancienne ligne `.tabuler f` du test Q3 retirée.
- Écart à la phase 0 : une fonction en attente refuse avec le message de toute fonction en attente (« Le résultat dépend de k : donne-lui une valeur… »), pas « f attend k… » ; rien n'est écrit.
- [x] serveur atelier 7 071 verts (+ la ligne Q3 retirée) ; navigateur atelier 704 verts + `CurveSettings` instable sous charge (15/15 seul) ; `check:incremental` 0, cliquet tenu.
- [x] revue `code-reviewer` (Sonnet) : aucun bug ; `g(x) = f(2x)`, `f(x)·f(x)`, `f′` se tabulent juste ; commentaire de `piecewise-refusals.ts` et doc `atelier.md` mis à jour.
- Pas de vérification dans Chrome : rendu identique à toute fonction tabulée (grille), couvert par le test navigateur de la carte.

## PR 2 — Résoudre une équation (`feat/morceaux-resoudre`)

- Phase 0 validée, Q1 tranchée par David (2026-11-29) : une étape par morceau.
- [x] tests rouges d'abord : `morceaux-resoudre.test.ts` (15 rouges sur 18 avant, tous sur le refus Q3 ; les 3 autres sont des refus gardés).
- [x] `piecewise-solve.ts` (neuf) : `piecewiseEquationOf` (sans morceaux / refus / à résoudre) et `solvePiecewiseEquation`. f(x) remplacée dans l'ARBRE de l'équation par la formule de chaque morceau (le texte gardait `(x) = 4` jusque dans les étapes), `solveSteps(…, ensemble du morceau)` ; ensembles par `pieceDomainsOf` (`interval.ts`, « sinon » = le reste) ; solutions gardées rendues par `solveSteps` (`kept`, `solve-steps.ts`).
- [x] `calcul.ts` : `.résoudre` exempté du refus Q3 quand l'équation se résout ; le bouton « Résoudre » de la carte passe par le même module.
- Au-delà de la phase 0 (mesuré en cours de route) : morceau constant égal au second membre → tout son ensemble (`2 pour x < 0`, `f(x) = 2` → `S = ]−∞ ; 0[`) ; `f(x) = x` sur un morceau `x` → vraie pour tout nombre (polynômes seulement : `x/x = 1` n'est pas vraie en 0) → `S = ]−∞ ; 0] ∪ {1}` ; réponse en décimaux si l'équation en porte (`0,25` → `{0,5}`) ; condition `x ≠ 0` écrite ainsi (pas « x ∈ ℝ et x ≠ 0 ») ; fonction en t (`f(t) = 4`).
- Refus gardés (le message Q3) : inéquation (PR 3), `dans`, `;`, `f(2x)`, `f′`, une fonction qui CITE une fonction par morceaux (`g(x) = f(x) + 1`, `.résoudre g(x) = 3`). Deux fonctions par morceaux : « f et g sont définies par morceaux : .résoudre ne résout pas encore une équation entre deux fonctions par morceaux. » Un morceau que `solveSteps` ne sait pas faire : « Pour x < 0 : je ne sais pas encore résoudre x^3 + x = -2. » (texte, pas de `$…$` : le refus du bouton ne compose pas les formules).
- [x] serveur atelier : 7 090 verts, 2 rouges attendus (les lignes `.résoudre f(x) = 4` des tests Q3 et tabuler, remplacées par `.résoudre f(x) < 4`) ; `check:incremental` 0 ; cliquet tenu.
- [x] à l'écran : `e2e/verifs/atelier-morceaux-resoudre.spec.ts` (ordi Chrome, vert) ; capture des étapes dépliées regardée : une étape par morceau, sous-étapes imbriquées, `S = ∅` puis `S = {2}`.
- [x] revue `code-reviewer` (Opus, ~110 entrées essayées) : aucune réponse fausse sur une entrée réaliste. Corrigé : morceau constant comparé EXACTEMENT au second membre (`1/3` ≠ `0,333333333333`, l'ancienne tolérance gardait tout le morceau) ; contradiction sur un morceau (`f(x) = x + 1` sur le morceau `x`) → aucune solution sur ce morceau au lieu d'un refus ; réponse mêlée gardée en décimaux (`]−∞ ; 0[ ∪ {1,5}`) ; `\left(` n'est plus pris pour `\le`. Laissé : `x^2 = \left( 3 \right)` (une valeur `a` substituée garde ses parenthèses, cosmétique). À garder en tête : `pieceDomainsOf` ignore un ensemble « sur » posé sur une fonction par morceaux — inatteignable aujourd'hui (la carte et Calcul ne le permettent pas), à revoir si un lien le permettait.
- [x] après corrections : 26 tests de la PR, atelier serveur 7 097 verts, `check:incremental` 0.

## PR 3 — Résoudre une inéquation (`feat/morceaux-inequations`)

- Phase 0 et Q1 validées par David le 2026-11-29 (« je te suis ») : une étape par morceau, l'inéquation résolue sur ℝ puis « On ne garde que les nombres de I ».
- [x] tests rouges d'abord : `morceaux-inequations.test.ts` (16 rouges sur 23 avant, tous sur le refus Q3 ; les 7 autres sont des refus gardés).
- [x] `solve-steps.ts` : `inequalityStepsWithin` (étapes de `solveSteps` sur ℝ + étape « On ne garde que les nombres de I » ; ensemble = `solveInequality` ∩ morceau, comme `.résoudre … dans I`). `.résoudre … dans I` lui-même inchangé (toujours sans étapes, hors chantier).
- [x] `piecewise-solve.ts` : un seul signe de relation (`<`, `>`, `≤`, `≥`, `\le`, `>=`…) ; `≠`, double inéquation, `dans`, `;` → refus Q3. Morceau constant : `relationHolds`. Texte de chaque morceau écrit `x < -2` (`relationText`) : `toCustom` donnait `x<-2`, que `astOf` ne relit pas (dans Calcul, `.résoudre x<-2` marche).
- Écart à la phase 0 : un point isolé s'écrit `\{0\}` (écriture de `inequalitySolutionLatex`, la même qu'à la PR 2 pour `S = ]−∞ ; 0] ∪ {1}`) ; le refus « je ne sais pas encore résoudre » écrit `x^5+x<-2` (comme la PR 2 : `x^5+x=-2`).
- Anciennes lignes `.résoudre f(x) < 4` des tests Q3 / tabuler / résoudre remplacées par `.résoudre f(x) \neq 4` (toujours refusée).
- [x] atelier serveur 7 411 verts après revue ; `check:incremental` 0 ; cliquet tenu.
- [x] à l'écran : `e2e/verifs/atelier-morceaux-inequations.spec.ts` (ordi Chrome, vert) ; capture regardée : une étape par morceau, `S = ]−∞ ; 4[` puis « On ne garde que les nombres de ]−∞ ; 0[ » → `S = ]−∞ ; 0[`.
- [x] revue `code-reviewer` (Opus, 95 entrées) : aucun ensemble faux. Corrigé : `1/x > 1` sur x ≠ 0 écrivait `]0 ; 1[ \setminus \{0\}` (`withoutStrayExclusions`) ; `x ≥ x + 2` sur un morceau refusé → vraie / fausse pour tout le morceau (`identityHolds` étendu) ; `\leqslant` / `\geqslant` comptés. Laissé, dans la doc : morceaux sans étapes sur ℝ (`\sqrt{x-1}`, `\ln`, `|x|`, `e^x`) refusés ; `; x` refusé ; parenthèses parasites `\left( x + 6 \right)` (comme la PR 2) ; `summary` non affiché par morceau.
