# Chantier `series-seconde-reference` — séries « Je vérifie que j'ai compris », Fonctions de référence (2de)

## Reprendre ici

_Mis à jour le 2026-12-15._

- **État** : découpage et composition proposés sur une seule page (validations 1 et 2) · **Prochaine action** : la
  réponse de David, puis la phase 0 du lot · **En attente de David** : la composition et les trois questions ci-dessous ·
  **Pièges en cours** : modèle de chapitre en `draft`, lié à aucune classe · **Worktree / branche** : aucun (journal sur
  `main`).

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Se faire un répertoire de courbes : les fonctions de référence »**,
  `aef53772-76b8-44d2-a2a4-0bd695ced66c`, grades `2`, statut `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée.
- 34 points reliés (ADR 0055) : définitions et courbes 2-333 (valeur absolue), 2-334 (carré), 2-335 (inverse) ; signe
  2-329, 2-475, 2-476 ; variations 2-354, 2-355 ; f(x) = k et f(x) < k, graphiquement et algébriquement, pour la valeur
  absolue (2-340, 458, 459, 460), le carré (2-341, 461, 462, 463), l'inverse (2-342, 464, 465, 466), la racine carrée
  (2-343, 467, 468, 469) et le cube (2-344, 470, 471, 472) ; comparer f(a) et f(b) 2-356 (numériquement), 2-477
  (graphiquement) ; **démonstrations** 2-358 (y = x et y = x²), 2-359 (variations du carré), 2-360 (variations de
  l'inverse) ; **approfondissement** 2-363 (relier les courbes de la racine carrée et du carré).
- Rangement : chaque fonction est une notion de « Fonctions » (« Fonction carré », « Fonction inverse », « Fonction
  valeur absolue », « Fonction racine carrée », « Fonction cube »), avec ses sous-notions (définition et courbe,
  variations, « x² = k, x² < k »…) ; 2-329, 2-476 sur « Généralités › signe » ; 2-356, 2-477 sur « Généralités ›
  variations ».
- BO : pas de point « définition et courbe » pour la racine carrée ni pour le cube (seulement leurs équations et
  inéquations) ; « Fonctions valeur absolue, carré : signe et variations » ; « l'étude de chaque fonction de référence
  intervient au moment le plus opportun ».

## Inventaire (prod, publiés, 2026-12-15)

~60 modèles lus (nœuds des cinq fonctions, tous niveaux ; « Généralités › signe » et « variations » ; titres « carré »,
« inverse », « racine », « cube », « valeur absolue »), 62 exportés et lus variation par variation (scratchpad).
En 2de, **un ou plusieurs modèles par point** (f(x) = k et f(x) < k compris, les trois démonstrations et
l'approfondissement) ; **aucun Cours ni aucune Méthode** sur les fonctions de référence, à aucun niveau ; aucun modèle
sur les courbes de la racine carrée et du cube ; aucun problème de modélisation.

Écartés : 419887ff, b0ef6947 (« Division (2) », 1/x = k écrit « b/x = a » en ligne) et 62b99aa7 (« abs(x) = a ») :
anciens, remplacés par deux modèles neufs ; ac9579d6, 0d18da49, 3cf9da89 (x² = a, déjà au ch. 7) ; les modèles de
« Valeur absolue › définition et distance » (ch. 1) ; 4f887f53 v6 (affine, prise au ch. 8) ; 04f3fc54 (Tle comp.,
exponentielle et logarithme) ; b34c8c9b, a6fa11c8 (Tle techno, asymptotes et limites).

Publiés retenus **sans erreur prévue** sur une case d'écriture (compte lu dans les fichiers exportés, à confirmer par
`question:specs` en phase 0) : `602bd8d7` (v1, v2), `a1cd5403` (v0 à v2), `71c7933f` (v2), `a3f25691` (v0),
`d28706b9` (v0), `9c4f6b4f`, `08c059b8` (v0, v1), `37f39db3` (v0, v1), `8bc8159f`, `1048e462` (v1, v2), `b0a94f05`
(v0), `60207cfd`, `2d4c0b35`, `214f91c0`, `b44e582b` (v2), `23908ef7` (v1), `752c6c5e` (v0 à v2), `b807cc6c`,
`cbf00ce7`, `80a87e34`, `1ac09759`, `a371b402`, `05e8453d`, `cd8f96ba`, `98892db9`, `52e58bd6`, `e7b37987`,
`811f6004`, `4014a007` (v0), `2a249385`, `d86c9577` : **31 à compléter**.

Alertes de la page à cocher : `5eec6d7d` (« Relier une courbe à sa fonction de référence ») **sans point** ; blocs
`associer` et `ranger` non dessinés par la page (5 fiches), à voir dans l'aperçu.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-15)

Données : [`questions/series-seconde-reference-composition.py`](questions/series-seconde-reference-composition.py)
(28 séries + 1 de Préparation, 174 + 7 questions comptées par script). Page à cocher, composition en tête puis une
fiche par modèle publié retenu (41) : https://claude.ai/artifact/58hMkE4WYvTr3afSabAyVs

| Partie                          | Groupe                                              | Notion                            | Types                                 |
| ------------------------------- | --------------------------------------------------- | --------------------------------- | ------------------------------------- |
| Fonction carré                  | Fonction carré : courbe, signe, variations          | Fonction carré                    | Cours · Démonstrations · Applications |
| Fonction carré                  | x² = k et x² < k                                    | x² = k, x² < k                    | Méthodes · Applications               |
| Fonction carré                  | —                                                   | Fonction carré                    | Bilan (10)                            |
| Fonction inverse                | Fonction inverse : courbe, signe, variations        | Fonction inverse                  | Cours · Démonstrations · Applications |
| Fonction inverse                | 1/x = k et 1/x < k                                  | 1/x = k, 1/x < k                  | Méthodes · Applications               |
| Fonction inverse                | —                                                   | Fonction inverse                  | Bilan (8)                             |
| Fonction valeur absolue         | Fonction valeur absolue : courbe, signe, variations | Fonction valeur absolue           | Cours · Applications                  |
| Fonction valeur absolue         | \|x\| = k et \|x\| < k                              | équations et inéquations          | Applications                          |
| Fonction valeur absolue         | —                                                   | Fonction valeur absolue           | Bilan (7)                             |
| Fonctions racine carrée et cube | Fonction racine carrée                              | Fonction racine carrée            | Cours · Applications                  |
| Fonctions racine carrée et cube | Fonction cube                                       | Fonction cube                     | Cours · Applications                  |
| Fonctions racine carrée et cube | Pour aller plus loin                                | Fonction racine carrée            | Applications (hors bilan)             |
| Fonctions racine carrée et cube | —                                                   | Fonctions                         | Bilan (10)                            |
| Comparer et modéliser           | Signe et comparaison des images                     | Généralités sur les fonctions     | Cours · Méthodes · Applications       |
| Comparer et modéliser           | Se ramener à une fonction de référence              | équations et inéquations f(x) = k | Applications · Problèmes              |
| Comparer et modéliser           | —                                                   | Généralités sur les fonctions     | Bilan (10)                            |

**17 modèles à écrire** : 6 cartes (carré ; inverse ; valeur absolue ; racine carrée ; cube ; répertoire des courbes et
comparaison des images), 5 vrai/faux (carré ; inverse ; racine carrée ; cube ; comparer), 3 Méthodes (x² = k ; 1/x =
k ; comparer f(a) et f(b)), A2 (1/x = k algébriquement), A3 (|x| = k algébriquement), P1 (modéliser avec une fonction
de référence). Préparation : « Carrés, racines carrées et inverses (4e, 3e) » (7 questions). Aucun emprunt à un autre
niveau dans les séries (pas de `niveauxAcceptes`).

### Questions posées à David

1. Cinq parties, une par fonction (carré ; inverse ; valeur absolue ; racine carrée et cube) puis « Comparer et
   modéliser » ? Recommandation : oui (le BO laisse étudier chaque fonction « au moment le plus opportun »). Autre
   choix : deux parties, « courbes, signe, variations » et « f(x) = k, f(x) < k », toutes fonctions mêlées.
2. Préparation : une série « Carrés, racines carrées et inverses (4e, 3e) », `niveauxPreparation: ["4", "3"]` ?
   Recommandation : oui.
3. « Pour aller plus loin » de la partie 4 (4014a007, relier les courbes de la racine carrée et du carré) en
   Applications, hors bilan ? Recommandation : oui.

## Journal

- 2026-12-15 : chapitre retrouvé, 34 points relevés, ~60 modèles lus ; découpage et composition publiés sur une seule
  page.
