# Chantier `series-seconde-variations` — séries « Je vérifie que j'ai compris », Variations et extrémums (2de)

## Reprendre ici

_Mis à jour le 2026-12-14, découpage et composition proposés._

- **État** : découpage et composition publiés sur une page (validations 1 et 2) · **Prochaine action** : après le « oui »
  de David, phase 0 du lot (16 neufs, 17 publiés à compléter) · **En attente de David** : validation de la composition et
  3 questions · **Pièges en cours** : modèle de chapitre en `draft`, lié à aucune classe · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Repérer un maximum : variations et extrémums »**, `c7424f00-a538-4254-a08b-74c2fdd5f73d`,
  grades `2`, statut `draft`. Chapitres de classe liés : **0**. Aucune série rattachée.
- 20 points reliés (ADR 0055) : variations 2-345, 473, 349, 351 ; extrémums 2-346, 350, 353 ; algorithmes 2-361
  (balayage, dichotomie), 2-362 (longueur d'une courbe), boucle `while` 2-413, 227 ; affines : m et p 2-347, 474 ;
  variations et signe 2-348, 352, **démonstration** 2-357 ; f(x) = k et f(x) < k 2-339, 455, 456, 457.
- BO : démonstrations du chapitre = variations des fonctions affines (les autres, carré, inverse, y = x et y = x², vont
  au ch. 10 avec l'approfondissement racine / carré).
- Rangement : « variations » et « extremums » sous « Généralités sur les fonctions » ; « coefficient directeur et
  ordonnée à l'origine », « variations et signe », « équations » sous « Fonctions affines » ; `while` sous
  « Algorithmique ».

## Inventaire (prod, publiés, 2026-12-14)

~110 modèles lus (nœuds du chapitre, fonctions affines du collège, généralités), 43 exportés et lus variation par
variation (scratchpad). **Aucun Cours ni aucune Méthode** de variations, d'extrémums ou de fonctions affines en 2de ;
au collège, des Cours de fonctions linéaires seulement. **Aucun problème d'optimisation** (2-353). Aucun modèle pour
2-351 (décrire les variations avec un outil numérique).

Écartés : 09f0c9ec et ae0ad163 (m et p sur 30 images fixes, remplacés par les droites tracées de 3e) ; 275cb665 et
4f887f53 sauf v6 (fonctions de référence, ch. 10) ; 936b7e76 (1re techno) ; ca26b9b6, 7defafb9 (Tle comp.) ;
bba95c2d, 0f673c27 (tableaux de signes, ch. 12) ; 1354f768 (droites, ch. 11).

Publiés retenus **sans erreur prévue** sur une case d'écriture (`question:specs`, variations depuis 0) : `9e35f8ba`
(v0, v1), `7f82d15a` (v1), `39154ac5` (v0, v1), `e372112e` (v0, v1), `0d0e88f5` (v0, v1), `b9771108` (v0, v1),
`c64028b0` (v0 à v2), `6670b161` (v0, v1, case 2), `6fc38e87` (v0), `75fe996a` (v0 à v2), `d49de3f3` (v0 à v2),
`a55ad3b4` (v0, v1), `aeaff491` (v0, v1), `d01cf16b` (v0), `f34d0f5f` (v0), `3cacefc5` (v0) : **16 à compléter**
(`15ddcc75` v0 et `7d6cf480` v1 écartés par `variations`).

Alerte de la page à cocher : `b213f446` (3e, Préparation) dessine un point hors de la fenêtre sur un tirage (« B(2 ;
−6) ») ; à voir dans l'aperçu.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-14)

Données : [`questions/series-seconde-variations-composition.py`](questions/series-seconde-variations-composition.py)
(19 séries + 1 de Préparation, 110 + 6 questions comptées par script). Page à cocher, composition en tête puis une
fiche par modèle publié retenu (31) : https://claude.ai/artifact/G6sv8gnkGFMyrwYvrBN8C4

| Partie                  | Groupe                                           | Notion                                        | Types                                            |
| ----------------------- | ------------------------------------------------ | --------------------------------------------- | ------------------------------------------------ |
| Variations et extrémums | Sens de variation et tableau de variations       | variations                                    | Cours · Méthodes · Applications                  |
| Variations et extrémums | Extrémums                                        | extremums                                     | Cours · Méthodes · Applications · Problèmes      |
| Variations et extrémums | Approcher un maximum ou une longueur             | Généralités sur les fonctions                 | Algorithmes                                      |
| Variations et extrémums | —                                                | Généralités sur les fonctions                 | Bilan (14)                                       |
| Fonctions affines       | Coefficient directeur et ordonnée à l'origine    | coefficient directeur et ordonnée à l'origine | Cours · Méthodes · Applications                  |
| Fonctions affines       | Sens de variation et signe d'une fonction affine | variations et signe                           | Cours · Méthodes · Démonstrations · Applications |
| Fonctions affines       | Équations et inéquations f(x) = k                | équations                                     | Applications · Problèmes                         |
| Fonctions affines       | —                                                | Fonctions affines                             | Bilan (15)                                       |

**16 modèles à écrire** : 4 cartes (sens de variation ; maximum, minimum ; f(x) = mx + p ; variations et signe de
mx + p), 4 vrai/faux, 5 Méthodes (décrire les variations ; ranger les étapes du tableau de variations ; où chercher le
maximum ; trouver m ou p ; que regarder pour le sens et le signe), A1 (conjecturer les variations avec la
calculatrice, 2-351), A2 (m comme taux d'accroissement), P1 (problèmes d'optimisation, 2-353). Préparation :
« Fonctions affines (3e) » (6 questions).

### Questions posées à David

1. Emprunter cinq modèles de 3e (droites tracées : c64028b0, 0d0e88f5, b9771108, 51a8db37 ; expression : 9414e0a3)
   plutôt que les deux modèles de 2de à images fixes ; `niveauxAcceptes: ["3"]` ? Recommandation : oui.
2. Préparation : une série « Fonctions affines (3e) », `niveauxPreparation: ["3"]` ? Recommandation : oui.
3. Dichotomie (« balayage, dichotomie » au BO) : écrire un modèle ? Recommandation : non (la dichotomie sert à
   approcher une solution de f(x) = 0 ; pour un maximum elle forcerait un procédé hors du cours).

## Journal

- 2026-12-14 : chapitre retrouvé, 20 points relevés, 43 modèles lus ; découpage et composition publiés sur une seule
  page.
