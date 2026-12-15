# Chantier `series-seconde-droites` — séries « Je vérifie que j'ai compris », Équations de droites (2de)

## Reprendre ici

_Mis à jour le 2026-12-15, découpage et composition proposés._

- **État** : découpage et composition publiés sur une seule page (validations 1 et 2) · **Prochaine action** : la
  réponse de David, puis la phase 0 du lot (14 neufs, 13 publiés à compléter) · **En attente de David** : « oui » à la
  composition et à la Préparation « Lire une droite (3e) » · **Pièges en cours** : modèle de chapitre en `draft`, lié à
  aucune classe · **Worktree / branche** : aucun (ouvert au premier fichier hors `docs/`).

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Décrire une droite par un calcul : les équations de droites »**,
  `468e3166-e709-4c7e-b4bb-65d96d25670f`, grades `2`, statut `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée.
- 21 points reliés (ADR 0055), toute la rubrique « Droites du plan » :
  - « vecteur directeur » (sous Géométrie repérée) : 2-311 (connaissance), 2-315, 442, 443, 444 ;
  - « équations de droites » (sous Géométrie repérée) : 2-312, 439 (connaissances), 2-314, 440, 441, 316, 445,
    **démonstration** 2-320, **algorithme** 2-322 ;
  - « coefficient directeur et ordonnée à l'origine » (sous Fonctions affines) : 2-313 ;
  - « colinéarité » (sous Vecteurs) : 2-317, **algorithme** 2-321 ;
  - « intersection de deux droites » (sous Géométrie repérée) : 2-318, 319 ;
  - « Géométrie repérée » : **approfondissements** 2-323 (points équidistants), 2-324 (inégalités sur les coordonnées).
- Nœuds communs lus en base : « vecteur directeur » + « équations de droites » → Géométrie repérée ; « colinéarité » +
  « intersection de deux droites » → Géométrie.

## Inventaire (prod, publiés, 2026-12-15)

~90 modèles lus (sous-arbre de Géométrie repérée, colinéarité, coefficient directeur, titres « droite », « pente »,
« aligné », tous niveaux), 36 exportés et lus variation par variation (scratchpad). **Aucun Cours ni aucune Méthode**
de droites en 2de (ceux du nœud « coefficient directeur » parlent de fonctions affines, ch. 8 ; ceux de 1re spé, de
vecteur normal). **Aucun problème** de droite en contexte. Les Applications couvrent toutes les capacités du BO,
la démonstration (c6a96fbf), les deux algorithmes (9a05a09f, 6564c2bf) et les deux approfondissements (64f54fc1,
8009fb19).

Écartés : 7d6cf480 v4, 6e074f0e v4, 8725107f (fonction affine par deux images, ch. 8) ; ae0ad163, 09f0c9ec, ddb2bf4e et
les Cours de fonctions affines (ch. 8) ; 2a98fb0b (position relative par une inéquation, ch. 7) ; 84227334, 930711ec,
f53ad892 v0 (ch. 6) ; dc5d7cb6 (1re seulement) ; 8df7498a (3e, fonctions affines en contexte).

Publiés retenus **sans erreur prévue** sur une case d'écriture (`question:specs`, variations depuis 0) : `2540ca82`
(v0, v1), `49df6491` (v0, v1), `6564c2bf` (v0), `6e074f0e` (v0 à v2), `7a3b209d` (v1), `7d6cf480` (v1), `7f308eb4`
(v2, v3), `8009fb19` (v0, v1), `9a05a09f` (v0), `c23f5a94` (v2), `c6a96fbf` (v0, v2), `e6552232` (v0, v1), `f381c646`
(v0, v1) : **13 à compléter**.

Alertes de la page à cocher : `c6a96fbf` (ranger) et `f381c646` v2 (associer) ne sont pas dessinés par la page : à voir
dans l'aperçu.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-15)

Données : [`questions/series-seconde-droites-composition.py`](questions/series-seconde-droites-composition.py)
(21 séries + 1 de Préparation, 118 + 6 questions comptées par script). Page à cocher, une fiche par série :
https://claude.ai/artifact/W7TaQa2pMA4ZZjrLYwnswE

| Partie               | Groupe                                 | Notion                       | Types                                             |
| -------------------- | -------------------------------------- | ---------------------------- | ------------------------------------------------- |
| Équations de droites | Vecteur directeur et pente             | vecteur directeur            | Cours · Méthodes · Applications                   |
| Équations de droites | Équation réduite, équation cartésienne | équations de droites         | Cours · Méthodes · Applications · Démonstrations  |
| Équations de droites | Déterminer une équation de droite      | équations de droites         | Méthodes · Applications · Problèmes · Algorithmes |
| Équations de droites | —                                      | Géométrie repérée            | Bilan (22)                                        |
| Positions relatives  | Points alignés                         | colinéarité                  | Méthodes · Applications · Algorithmes             |
| Positions relatives  | Droites parallèles ou sécantes         | intersection de deux droites | Cours · Méthodes · Applications · Problèmes       |
| Positions relatives  | —                                      | Géométrie                    | Bilan (11)                                        |
| Positions relatives  | Pour aller plus loin                   | Géométrie repérée            | Problèmes (hors bilan)                            |

**14 modèles à écrire** : 3 cartes (vecteur directeur et pente ; équations d'une droite ; deux droites), 3 vrai/faux,
6 Méthodes (trouver la pente ou un vecteur directeur ; que faire avec une équation ; quelle démarche pour une
équation ; étapes à ranger ; trois points alignés ; parallèles, sécantes, intersection), P1 (une droite dans une
situation), P2 (intersection en contexte). Pas de Cours de points alignés : le critère est au ch. 6. Préparation :
« Lire une droite (3e) » (6 questions).

### Questions posées à David

1. Préparation « Lire une droite (3e) » (d4886570, 5f352295, bd86ee42, 51a8db37), `niveauxPreparation: ["3"]` ?
   Recommandation : oui.

## Journal

- 2026-12-15 : chapitre retrouvé, 21 points relevés, 36 modèles lus ; découpage et composition publiés sur une seule
  page.
