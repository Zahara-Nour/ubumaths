---
title: Lot d'outils lois-ecriture (117, 118)
date: 2026-12-07
status: phase 0 de l'outil 117 posée, en attente de David
---

# Lot `lois-ecriture` : écrire une loi comme dans le cours

## Reprendre ici

_Mis à jour le 2026-12-07, phase 0 de 117 posée._

- **État** : lot pris ; outils 117 (déclarer `X ~ B(10 ; 0,5)`) puis 118 (`binomiale(10 ; 0,5 ; 3)`) ; aucun code.
- **Prochaine action** : réponse de David à Q117-2bis (loi normale), puis tests rouges de 117.
- **En attente de David** : Q117-2bis. Q117-1, 3, 4, 5 tranchées (a).
- **Pièges en cours** : `calculs.ts` touché aussi par le lot `calc-saisie` (clos, #3744) : `merge origin/main` avant la PR.
- **Worktree / branche** : `../ubumaths-wt-outil-lois-ecriture` · `feat/outil-lois-ecriture`.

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

## Historique

- 2026-12-07 : lot réservé par `pnpm outils lancer` ; code relu ; phase 0 de 117 posée.
