---
title: Lot d'outils lois-ecriture (117, 118)
date: 2026-12-07
status: outil 117 livré (#3751), outil 118 à faire
---

# Lot `lois-ecriture` : écrire une loi comme dans le cours

## Reprendre ici

_Mis à jour le 2026-12-07, outil 118 prêt, PR ouverte._

- **État** : outil 117 livré (#3751) ; outil 118 codé, testé, revu, vu à l'écran ; PR ouverte (CI à suivre).
- **Prochaine action** : CI verte → `pnpm pr:merger <n>` ; puis sur `main` : 118 « livré (#n) » dans `outils-manquants.md` et `outils-lots.md`, lot `lois-ecriture` clos, journal archivé.
- **En attente de David** : rien.
- **Pièges en cours** : aucun.
- **Worktree / branche** : `../ubumaths-wt-outil-lois-ecriture`, `feat/outil-lois-ecriture-118`.

## Ce qui est déjà tranché (journal archivé `ecarts-calc-saisie`, Q-S-4a à Q-S-4c, 2026-12-07)

- Déclarer une loi par `X ~ binomiale(10 ; 0,5)` ou `X ~ B(10 ; 0,5)` ; pas `X = …` (« = » donne une valeur).
- Ensuite `P(X = 3)`, `E(X)`… comme aujourd'hui.
- Une probabilité sans déclarer X : `binomiale(10 ; 0,5 ; 3)` → P(X = 3), `binomialecumul(10 ; 0,5 ; 3)` → P(X ⩽ 3) (outil 118).

## État du code (vérifié le 2026-12-07)

- Atelier : `.binomiale X 10 0,5` pose la loi ; `X suit B(10 ; 0,5)` est refusé en citant la commande (`typedLawRefusal`, `law-lines.ts`). Lois de la conduite : binomiale, géométrique, uniforme, exponentielle, normale, Poisson, Student, khi-deux, tableau.
- Calculatrice : seules `binomiale`, `géométrique` et `loi` (application Probabilités) ; `binomiale(10;0,5;3)` est refusé par « Écris d'abord binomiale X 10 0,5, puis P(X = 3). » (V233). Aucune touche « ~ » au clavier.

## Phase 0 de l'outil 117 (posée le 2026-12-07)

Nominal (rien à trancher) : l'élève tape `X ~ B(10 ; 0,5)` → même réponse que `binomiale X 10 0,5`
aujourd'hui (X suit B(10 ; 0,5), E, V, σ) ; puis `P(X = 3)` → 0,1171875. Même chose avec
`X ~ binomiale(10 ; 0,5)`, `X ~ G(0,2)`, `X ~ géométrique(0,2)`.

- **Q117-1 — quelles lois dans l'Atelier ?** (a) toutes celles de la conduite, avec la lettre du
  cours et le mot : B / binomiale, G / géométrique, E / exponentielle, N / normale, P / Poisson,
  T / Student, χ² / khi-deux, U / uniforme ; (b) binomiale et géométrique seulement, comme la
  calculatrice. Recommandation : (a). La calculatrice reste à binomiale et géométrique (ce
  qu'elle a déjà).
- **Q117-2 — la loi normale** : le cours écrit `N(μ ; σ²)` (variance), la commande `.normale Y 0 2`
  prend l'écart type. L'élève tape `Y ~ N(0 ; 4)`. (a) lire 4 comme la variance, comme le cours
  (σ = 2) ; (b) refuser et demander l'écart type. Recommandation : (a).
- **Q117-3 — la loi uniforme** : `X ~ U(1 ; 6)` (dé, discrète) ou `X ~ U([0 ; 10])` (à densité).
  (a) deux nombres = discrète, un intervalle entre crochets = à densité, comme `.uniforme` ;
  (b) pas d'uniforme par « ~ » pour l'instant. Recommandation : (a).
- **Q117-4 — `X suit B(10 ; 0,5)`** (refusé aujourd'hui, et le refus de la calculatrice cite
  `.binomiale` avec son point) : (a) l'accepter comme `X ~ B(10 ; 0,5)`, c'est la phrase du cours ;
  (b) refuser : « Écris X ~ B(10 ; 0,5). » Recommandation : (a).
- **Q117-5 — le « ~ » au clavier** (pas de touche aujourd'hui ; dur à trouver sur un téléphone) :
  (a) ajouter une touche « ~ » au clavier de l'application Probabilités ; (b) rien, les mots
  restent possibles : `binomiale X 10 0,5`. Recommandation : (a).

Erreurs (rien à trancher, mêmes refus que les commandes) : `X ~ B(10 ; 1,5)` → « p est entre 0 et
1 » ; `X ~ B(10)` → il manque p, avec l'écriture complète ; `X = B(10 ; 0,5)` → « Écris
X ~ B(10 ; 0,5) : « = » donne une valeur à X. » ; `x ~ B(…)` (minuscule) → une variable aléatoire
s'écrit en majuscule.

- **Réponses de David (2026-12-07)** : Q117-1 (a), Q117-3 (a), Q117-4 (a), Q117-5 (a). Q117-2 pas
  tranchée : « es-tu sûr que la notation N demande en général la variance ? »
- **Recherche (2026-12-07)** : pas de convention unique. N(μ ; σ²), variance : ancienne
  Terminale S (2012), licence, prépa, usage international, et la conduite elle-même (`N(30 ; 21)`
  de `.approcher`, `N(μ₁ + μ₂ ; σ₁² + σ₂²)` des sommes, chantier lois-post-bac). N(μ ; σ), écart
  type : BTS (programme écrit « espérance μ et écart type σ »), cours de STS, calculatrices et
  GeoGebra (`Normale(μ, σ)`). La loi normale n'est plus au programme du lycée depuis 2019.
- **Q117-2bis** : `Y ~ N(30 ; 21)`. (a) variance, et la réponse le dit en toutes lettres
  (« espérance 30, variance 21, écart type ≈ 4,58 ») ; (b) écart type ; (c) refuser l'écriture
  ambiguë et demander la commande `.normale Y 30 σ`. Recommandation : (a), la conduite écrit déjà
  N avec la variance ; la phrase de la réponse lève le doute.

- **Q117-2bis tranchée (2026-12-07)** : (a), la variance ; propositions de David validées.

## Phase 0 de l'outil 118 (posée le 2026-12-07)

Sans question (suit l'existant) : `binomiale(10 ; 0,5 ; 3)` = 0,1171875 et `binomialecumul(10 ; 0,5 ; 3)`
= 0,171875, les valeurs de P(X = 3) et P(X ⩽ 3) ; n ou p faux → le refus de `binomiale X`
(« B(n ; p) : p est un nombre entre 0 et 1 ») ; seulement là où les lois existent (application
Probabilités), et dans l'Atelier ; une loi X déjà posée n'est pas touchée.

Réponses de David (2026-12-07) :

- **Q118-1 (ce que la réponse affiche)** : le nombre seul, comme tout calcul (David, 2026-12-07,
  « oui . go »). Comme tout calcul aussi, p = 1/3 donne l'exacte et l'approchée (5120/19683 ≈
  0,2601229) ; p décimal donne le décimal exact.
- **Q118-2 (k impossible : 11, −1, 2,5)** : (a) comme `P(X = 11)` : P(X = k) = 0, cumul 0 ou 1.
- **Q118-3 (k manquant, `binomiale(10 ; 0,5)`)** : (b) « Il manque k : binomiale(10 ; 0,5 ; 3) donne
  P(X = 3). Pour poser la loi : X ~ B(10 ; 0,5). »
- **Q118-4 (dans un calcul)** : (b) un nombre dans le calcul : `1 − binomialecumul(10 ; 0,5 ; 3)` → 0,828125.
- **Q118-5 (géométrique)** : (b) `géométrique(0,2 ; 3)` → P(X = 3) et `géométriquecumul(0,2 ; 3)` → P(X ⩽ 3)
  aussi.

## Fait pour l'outil 118 (2026-12-07)

- `src/lib/mathAST/cli/core/law-calls.ts` (`lawCallsIn`) : chaque appel `binomiale(…)`,
  `binomialecumul(…)`, `géométrique(…)`, `géométriquecumul(…)` devient sa valeur (prise à
  `lawEvent`) entre parenthèses ; branché dans `calculs.ts` (à la place de `lawCallRefusal`) et
  dans `computeInput` de la conduite (la ligne se relit).
- Revue (`code-reviewer` Sonnet) : rien de bloquant. Corrigés : une valeur exacte de plus de 15
  chiffres (B(1000 ; 0,5) donnait un décimal de 1000 chiffres) s'écrit en flottant ; un k
  fractionnaire (`1/3`) donnait le refus des événements, il donne 0 (cumul : partie entière) ;
  une fonction de l'élève nommée `binomiale` reste la sienne (dans l'Atelier, un nom de fonction
  n'a qu'une lettre : sans objet). Laissé : un paramètre qui n'est pas un nombre
  (`binomiale(n ; 0,5 ; 3)`) est refusé par l'écriture attendue.
- Vu à l'écran (Chrome, lien du tailnet) : calculatrice du lycée, `binomiale(10;0,5;3)` →
  0,1171875, `1-binomialecumul(10;0,5;3)` → 0,828125, `binomiale(10;0,5)` → le refus « Il manque
  k… » ; Atelier, `géométrique(0,2;3)` → 0,128.

## Fait pour l'outil 117 (2026-12-07)

- `lawDeclarationOf` / `declaredLawLine` (`law-lines.ts`) : la ligne `X ~ L(…)` devient la
  commande ; branchés dans la conduite (`computeInput`), le moteur (`executeLawLine`) et la
  calculatrice (`runLine`). `typedLawRefusal` retiré. `.normale Y μ √σ²` reçoit la variance.
- Calculatrice : binomiale et géométrique seulement (autre loi → « Cette calculatrice a les lois
  binomiale et géométrique… ») ; touche « ~ » dans Outils › Probabilités quand `binomiale` est
  acceptée ; `NaturalField` écrit « ~ » tapé en `\sim` (sinon MathLive écrivait l'accent `\~`,
  vu à l'écran).
- Tests : `loi-declaree.test.ts`, `calculs-loi-declaree.test.ts`, `keyboard.test.ts` ; 33 rouges
  sur les sources de `main`, verts avec le code.
- Vu à l'écran (Chrome, serveur du worktree, 5176) : calculatrice lycée, touche « ~ », puis
  `X ~ B(10;0,5)` → loi, E, V, σ ; `P(X=3)` → 0,1171875 ; `Y~N(0;4)` tapé au clavier → le
  refus des lois absentes. Atelier : `Y ~ N(30 ; 21)` → V = 21, σ ≈ 4,58, courbe ;
  `X suit B(10;0,5)` → la loi ; `Z = B(10 ; 0,5)` → « Écris Z ~ B(10 ; 0,5) : « = » donne une
  valeur à Z. »

## Revue (2026-12-07, `code-reviewer` Sonnet)

Rien de bloquant. Corrigés : `X ~ B(10 ; 1/3)` en fraction refusé dans la calculatrice (le champ
écrit `(1)/(3)`, parenthèses acceptées) ; « = » refusé à tort (`V = U(3)` avec une suite U,
`C = T(2 ; 3)` : objet de tout genre et nombre de paramètres vérifiés) ; « ~ » collé dans la
calculatrice ; `X ~ P(X ⩽ 3)` refusé avec l'écriture de la loi. Laissés : une ligne qui ne finit
pas par « ) » (`X ~ B(10 ; 0,5) ; 3`) garde « Il manque « ) » », comme avant ; `.normale Y μ √v`
tapé à la main lit tout ce qui suit `√` comme la variance ; « ~~ » ne donne plus ≈ dans les champs
`NaturalField` (≈ n'y est lu nulle part).

## Historique

- 2026-12-07 : lot réservé par `pnpm outils lancer` ; code relu ; phase 0 de 117 posée, tranchée
  (Q117-2 reposée après recherche) ; 117 codé, vu à l'écran ; #3751 mergée.
