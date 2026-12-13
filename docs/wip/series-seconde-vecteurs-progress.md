# Chantier `series-seconde-vecteurs` — séries « Je vérifie que j'ai compris », Vecteurs (2de)

## Reprendre ici

_Mis à jour le 2026-12-13, découpage et composition proposés._

- **État** : découpage et composition publiés sur une page (validations 1 et 2 réunies) · **Prochaine action** : réponse
  de David, puis phase 0 du lot (16 neufs, 20 publiés à compléter) · **En attente de David** : « oui » ou corrections
  sur la page et les 4 questions · **Pièges en cours** : modèle de chapitre en `draft`, lié à aucune classe ·
  **Worktree / branche** : aucun (ouvert au premier fichier hors `docs/`).

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Décrire un déplacement : les vecteurs »**, `9eb23326-de05-4de3-9adf-12c17027565a`, grades
  `2`, statut `draft`. Chapitres de classe liés : **0**. Aucune série rattachée.
- 33 points reliés (ADR 0055) : égalité, nul, représentants 2-287, 433, 288 ; produit, colinéarité 2-289, 290 ;
  combinaison 2-291 ; base, coordonnées, norme, AB→ 2-292, 434, 293, 294 ; déterminant 2-295, 435 ; milieu vectoriel
  2-296 ; capacités 2-297 à 303, 436, 437, 493, 494 ; **démonstrations** 2-304, 438 ; **approfondissements** 2-305 à
  310 ; automatisme périmètre 2-401.
- BO : aucun exemple d'algorithme pour cette partie ; « la relation de Chasles est abordée en classe de troisième » ;
  « la relation u→ = x i→ + y j→ est mise en évidence ».

## Inventaire (prod, publiés, 2026-12-13)

43 modèles lus variation par variation (export dans le scratchpad) : 2de, 3e (ff3bd841, d157dfb2, 787cc937), 1re et
Tle spé (barycentre dans l'espace, laissés). **Chaque point a un modèle publié de 2de, sauf 2-493.** **Aucun Cours**,
**aucune Méthode**. Laissés : 7a3b209d (alignement par équation de droite, 2-317) et 6564c2bf (alignement en Python,
2-321) → ch. 11 ; 9f4c4a19 (1re spé).

Publiés retenus **sans erreur prévue** sur une case d'écriture (`question:specs`, variations depuis 0) : `1422eeb1`
(v0), `22e8272e` (v0, v1), `37a1b7ab` (v1, v2), `583398f7` (v0 à v3), `5a97d95a` (v0 à v2), `6514d084` (v1),
`84227334` (v1), `8d099a87` (v1), `930711ec` (v0 à v2), `b9f06686` (v0 à v3), `cf08f061` (v0 à v3), `f26e24b9` (v0 à
v2), `f53ad892` (v1), `835b0d8b` (v0, v1), `bd2b748e` (v0, v2), `6bd8366f` (v0 à v2), `d4db2207` (v0, v2), `574142b3`
(v1, v2), `b1b7bfc1` (v1), `31177044` (v2) : **20 à compléter**. `11bce2bf` : seule v5 retenue (la seule avec erreurs
prévues).

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-seconde-vecteurs-composition.py`](questions/series-seconde-vecteurs-composition.py)
(23 séries + 1 de Préparation, modèles × quantité, variations, à écrire, notes, questions). Page à cocher, une section
par série : https://claude.ai/artifact/AQXAmAkTRUJoWNZKAFvz6H (capacité `db`, page brute de `page-a-cocher.ts` sur 37
modèles, regroupée par un script jetable du scratchpad).

| Partie                  | Groupe                             | Notion                       | Types                                 |
| ----------------------- | ---------------------------------- | ---------------------------- | ------------------------------------- |
| Vecteurs et opérations  | Égalité de vecteurs et milieu      | égalité de vecteurs          | Cours · Applications                  |
| Vecteurs et opérations  | Somme de vecteurs                  | somme et relation de Chasles | Cours · Applications                  |
| Vecteurs et opérations  | Produit par un réel et colinéarité | Vecteurs                     | Cours · Applications                  |
| Vecteurs et opérations  | —                                  | Vecteurs                     | Bilan (14)                            |
| Vecteurs et opérations  | Pour aller plus loin               | Vecteurs                     | Problèmes (hors bilan)                |
| Vecteurs dans un repère | Base et coordonnées d'un vecteur   | coordonnées                  | Cours · Applications                  |
| Vecteurs dans un repère | Calculer avec des coordonnées      | Vecteurs                     | Cours · Méthodes · Applications       |
| Vecteurs dans un repère | Distance et milieu                 | milieu et distance           | Cours · Applications · Problèmes      |
| Vecteurs dans un repère | Déterminant et colinéarité         | colinéarité                  | Cours · Applications · Démonstrations |
| Vecteurs dans un repère | Problèmes de géométrie             | Vecteurs                     | Méthodes · Problèmes                  |
| Vecteurs dans un repère | —                                  | Géométrie                    | Bilan (24)                            |
| Vecteurs dans un repère | Pour aller plus loin               | Géométrie                    | Problèmes (hors bilan)                |

**16 modèles à écrire** : 7 cartes (égalité ; somme ; produit et colinéarité ; base et coordonnées ; calculer avec des
coordonnées ; distance et milieu ; déterminant), 7 vrai/faux (un par groupe de Cours), 2 Méthodes (« Quel calcul ? »
avec des coordonnées ; « Quelle méthode ? » pour un problème de géométrie, 2-493). Préparation : « Vecteurs et
translations (3e) » (6 questions).

### Questions posées à David

1. Emprunter `d157dfb2` (3e, « Relation de Chasles ») en Applications du groupe Somme et au bilan de la partie 1,
   `niveauxAcceptes: ["3"]` ? Recommandation : oui.
2. Bilan de la partie 2 sous « Géométrie » (branche, nœud commun lu en base) ? Recommandation : oui ; sinon « Vecteurs ».
3. « Pour aller plus loin » de la partie 2 sous « Géométrie » (modèles sous Géométrie repérée, Figures planes, Aires) ?
   Recommandation : oui.
4. Préparation : une série de 3e, `niveauxPreparation: ["3"]` ? Recommandation : oui.

## Journal

- 2026-12-13 : chapitre retrouvé, 33 points relevés, 43 modèles lus ; découpage et composition publiés sur une seule
  page.
