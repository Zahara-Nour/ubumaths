---
title: Lot d'outils corrige-pdf (outil 24 : corrigé PDF des gestes de tracé)
date: 2026-11-30
status: PR 1 mergée (#3501) ; PR 2 (```ranger) relue, ouverte le 2026-12-01
---

# Lot `corrige-pdf` — outil 24

## Reprendre ici

_Mis à jour le 2026-12-01, PR 2 relue et poussée._

- **État** : PR 1 mergée (#3501) ; PR 2 (```ranger dans les séries) relue, poussée, PR ouverte, `pnpm pr:merger` lancé · **Prochaine action** : après le merge, fin de chantier : journal archivé (`docs/archive/`), lot `corrige-pdf` clos (`outils-lots.md`) · **En attente de David** : rien · **Pièges en cours** : un script de mesure hors du paquet doit être en `.mts` (`logger.ts` fait un `await` de premier niveau) ; PDF à regarder avec `scripts/fiches/compile-prod.mjs` (paquets cetz) · **Worktree / branche** : `../ubumaths-wt-outil-corrige-pdf`, `feat/outil-corrige-pdf`

## Ce qui reste de la ligne 24 (vérifié le 2026-11-30)

La ligne d'`outils-manquants.md` est en partie périmée : vecteur, somme de vecteurs, droite
verticale et `solution: oui` du repère (```courbe) sont livrés (V108, `dessineParLeBloc` de
`serie-automatismes.ts`).

Mesure : chaque modèle publié de la base locale (2 676) figé en série avec 6 graines ;
2 468 passent, 208 sont refusés :

| Refus                                         | Modèles | Niveaux               |
| --------------------------------------------- | ------- | --------------------- |
| ```ranger (démonstration à remettre en ordre) | 88      | surtout 2de, 1re, Tle |
| ```figure-a-completer                         | 42      | école, collège        |
| question à programme (refus voulu)            | 22      | —                     |
| ```operation posée                            | 21      | école, 6e             |
| partage, monnaie, collection                  | 21      | école, 4e             |
| patron, cubes                                 | 6       | CM, 6e, 4e            |
| ```line `representer:` (intervalle)           | 2       | 2de                   |
| ```trig `placer:`                             | 1       | 1re                   |
| ```solide (vecteur à tracer)                  | 1       | Tle                   |
| correction générée (mode B)                   | 1       | 2de                   |

Les dessins existent déjà côté Typst : crochets d'intervalle (`number-line-typst.ts`), points
du cercle (`trig-circle-typst.ts`), flèche juste d'un solide (`solideSolutionVector`, option
`solved` de `generateEspaceTypst`, appelée par personne en prod).

## Phase 0 (envoyée le 2026-11-30)

Cœur de l'outil 24 (lycée), une PR :

1. **Intervalle à représenter** (2de) — énoncé : la droite graduée seule ; corrigé :
   l'intervalle en vert avec ses crochets. Ex. « Représenter [−1 ; 3[ » → trait vert de −1 à
   3, crochet fermé en −1, ouvert en 3.
2. **Point à placer sur le cercle trigonométrique** (1re) — énoncé : le cercle et ses crans,
   sans point ; corrigé : M posé en vert à 2π/3, avec son nom.
3. **Vecteur à tracer dans un solide** (Tle) — énoncé : le solide seul ; corrigé : la flèche
   juste, en vert.

Limite / erreur : bloc en retrait ou cité, réponse attendue illisible → la série est refusée
avec un message qui le dit au prof (comme les autres gestes).

Questions à David :

- **A.** Les 88 démonstrations à remettre en ordre (```ranger) : les faire entrer dans les
  séries (énoncé : étapes mélangées, numérotées ; corrigé : la démonstration dans l'ordre) ?
- **B.** Les gestes d'école et de collège (figure à compléter, opération posée, partage,
  monnaie, collection, patron, cubes : ~90 modèles) : dans ce lot, ou une ligne neuve
  d'`outils-manquants.md` ?
- **C.** Correction générée (mode B, 1 modèle) : la figer aussi, ou laisser le refus ?

## Décisions de David (2026-11-30)

David a validé mes recommandations :

- **PR 1** : gestes 1 à 3 (intervalle, cercle trigonométrique, vecteur dans un solide).
- **PR 2** : A, les démonstrations à remettre en ordre (```ranger) entrent dans les séries.
- **B** : hors du lot ; une ligne neuve dans `outils-manquants.md` (gestes d'école et de
  collège), à ranger dans `outils-lots.md` (la figure à compléter touche le lot
  `figure-controles`, en cours).
- **C** : la correction générée (mode B) reste refusée.

Plan technique de la PR 1 : intervalle → au corrigé, `representer:` devient
`segments: <intervalle> vert` (aucun rendu neuf) ; cercle et solide → `solution: oui` ajouté
au corrigé, comme ```courbe (V109), appris par les deux blocs (parseur, écran, PDF).

## PR 1 — gestes du lycée (2026-11-30)

- `serie-automatismes.ts` : `droitesAPlacer` lit `representer:` (corrigé `segments: … vert`) ;
  `cerclesAPlacer` et `solidesATracer` (via `reponsesDessinees`, `solution: oui`).
- ``trig : clé `solution: oui` (nœud `solved`), écran `TrigCircle.svelte`, PDF en vert ;
``solide : `solution: oui` (`SolideSpec.solution`), `Espace.svelte` → `SolideGeste solution`,
  PDF : flèche juste en vert. Les deux blocs résolus ne sont plus « à construire » (aucune case).
- Mesure après : 2 472 modèles publiés figés (+4 : les 2 intervalles, le cercle, le solide).
- PDF compilé par `scripts/fiches/compile-prod.mjs` (compilateur de la prod) sur les 4 vrais
  modèles : énoncé vide, corrigé juste (intervalle vert à crochets, M vert à π/6, flèche verte A→I).
- Remarque pour David : le modèle de Tle « tracer une combinaison linéaire » écrit « Touche
  l'extrémité de la flèche » (phrase d'écran), imprimée telle quelle dans la série.
- Revue (`code-reviewer`, Sonnet) : rien de bloquant ; double JSDoc retiré ; test de la flèche
  juste du PDF passé du noir au vert (`solide-gestes.test.ts`). Laissé : un `solution: oui` écrit
  à la main dans un modèle évalué montre la réponse, comme ```courbe (choix de l'auteur).

## PR 2 — démonstrations à remettre en ordre (2026-12-01)

Phase 0 validée par David (« je te suis ») : lettres et ligne « Ordre ».

- `serie-automatismes.ts` : `rangersAFiger` (après les solides). Démonstration (`signe: aucun`) :
  énoncé = étapes mélangées `- **B.** …` puis `Ordre : …… → ……` ; corrigé = `Ordre : D → F → A …`
  puis la démonstration rangée, numérotée, chaque étape avec sa lettre. Croissant / décroissant
  (aucun modèle publié) : bloc sans `case:` à l'énoncé, suite rangée au corrigé (`$2$ < $5$`).
  Une case par étiquette ; retrait, citation, bloc sans fin, illisible, réponse hors des
  étiquettes → refus.
- Tests : `serie-automatismes-ranger.test.ts` (7), rouges avant ; une clôture `laissée par le
premier jet (vue au PDF, guillemets parasites) → assertion « aucun` » ajoutée, rouge puis verte.
- Mesure : 2 676 modèles publiés, 2 561 figés (2 472 avant) ; les 90 modèles à ```ranger passent.
  Restent refusés : gestes d'école et de collège (n° 112), questions à programme, mode B.
- PDF compilé (`compile-prod.mjs`) sur cos(π/3) et dérivée d'un produit : énoncé et corrigé
  justes ; au corrigé, la démonstration rangée sort en a) b) c) (liste dans un item de la série).
- Doc : `fiches-et-pdf.md` ; outil 24 passé en « Livré » d'`outils-manquants.md`.
- Revue (`code-reviewer`, Sonnet) : rien de bloquant. Repris : lignes vides autour du remplacement
  (un bloc collé au texte se serait soudé au paragraphe ; test rouge puis vert), correspondance
  lettre ↔ étape testée sur 8 graines, place de l'autre case assertée. Laissé : message « illisibles () »
  d'un bloc sans `case:` (impossible après le générateur, même défaut qu'`associersAFiger`).
