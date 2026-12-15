# Chantier `series-seconde-signe` — séries « Je vérifie que j'ai compris », Tableaux de signes (2de)

## Reprendre ici

_Mis à jour le 2026-12-15, découpage et composition proposés._

- **État** : découpage et composition publiés sur une seule page (validations 1 et 2), en attente · **Prochaine
  action** : à la réponse de David, phase 0 du lot (13 neufs, 8 publiés à compléter) · **En attente de David** : « oui »
  ou corrections sur la page, et les 3 questions ci-dessous · **Pièges** : bilan 1 sans nœud commun (question 1) ·
  **Worktree / branche** : aucun (ouvert au premier fichier hors `docs/`).

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Résoudre en étudiant le signe : les tableaux de signes »**,
  `c68283e0-744f-4f6a-8db3-6f38ce7b080f`, grades `2`, statut `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée.
- 10 points reliés (ADR 0055) :
  - « tableau de signes » (`38aa84a9`, Algèbre › Inéquations : produit et quotient) : 2-268, 2-426 (signe de A·B,
    A/B), 2-330, 2-446 (tableau d'un produit, d'un quotient), 2-337, 2-449 (f(x) = 0), 2-450, 2-451 (f(x) > 0) ;
  - « équation quotient » (`401e157f`, Algèbre › Équations : produit et quotient) : 2-269 ;
  - « variations et signe » (`8e239f0a`, Fonctions › Fonctions affines) : 2-328 (signe d'une fonction affine).
- Ni démonstration ni algorithme dans ces points. Nœuds communs lus en base : « tableau de signes » + « équation
  quotient » → « Algèbre » (`600d983b`) ; avec « variations et signe » : **aucun** (Algèbre et Fonctions sont deux
  racines).

## Inventaire (prod, publiés, 2026-12-15)

Modèles des nœuds du chapitre et de leurs voisins (produit nul, inéquation produit / quotient : vides), titres
« signe » et « quotient », tous niveaux ; 27 exportés et lus variation par variation (scratchpad). **Aucun Cours ni
aucune Méthode** de tableau de signes ou d'équation quotient en 2de ; **aucun problème** en contexte. Les
Applications couvrent tous les points : 8 modèles « tableau de signes » de 2de (aucun encore dans une série de 2de),
9ed8c72e (équation quotient), 0f673c27 et bba95c2d (signe affine, laissés au ch. 12 par le ch. 8).

Écartés : 4cc21ccd, c7cdca01 « Signe d'une expression » (anciens, sans point) ; 0cecc7f2, 71c7933f, 23908ef7 (ch. 10) ; 9723b1e4 (ch. 2) ; 5397c20f, 33dffa7a, afe51ac4, 82e40d16 (1re). Modèles de 4e de la règle des signes →
Préparation.

Publiés retenus **sans erreur prévue** (`question:specs`, variations depuis 0) : `0f673c27` (v0, v1), `f0163416` (v0,
v1, v3 à v6), `9c7ab1c7` (v0, v1), `d80a7d42` (v0 à v2), `71174c9c` (v0 à v6), `284bc012` (v0, v1), `118c4696` (v0 à
v9), `9ed8c72e` (v0 à v5) : **8 à compléter**.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-15)

Données : [`questions/series-seconde-signe-composition.py`](questions/series-seconde-signe-composition.py)
(19 séries + 1 de Préparation, 88 + 4 items comptés par script, cartes comprises). Page à cocher :
https://claude.ai/artifact/VwAx9JkxeqRkUiVa452L34

| Partie                        | Groupe                           | Notion              | Types                               |
| ----------------------------- | -------------------------------- | ------------------- | ----------------------------------- |
| Étudier un signe              | Signe de mx + p                  | variations et signe | Cours · Applications                |
| Étudier un signe              | Signe d'un produit               | tableau de signes   | Cours · Méthodes · Applications     |
| Étudier un signe              | Signe d'un quotient              | tableau de signes   | Cours · Méthodes · Applications     |
| Étudier un signe              | —                                | (question 1)        | Bilan (13)                          |
| Résoudre en étudiant le signe | Équations et inéquations produit | tableau de signes   | Méthodes · Applications · Problèmes |
| Résoudre en étudiant le signe | Inéquations quotient             | tableau de signes   | Méthodes · Applications · Problèmes |
| Résoudre en étudiant le signe | Équation quotient                | équation quotient   | Cours · Méthodes · Applications     |
| Résoudre en étudiant le signe | —                                | Algèbre             | Bilan (14)                          |

**13 modèles à écrire** : 2 cartes (tableau de signes d'un produit, d'un quotient), 3 vrai/faux (produit, quotient,
équation quotient), 6 Méthodes (comment étudier un signe ; étapes du tableau d'un produit ; quotient : 0 ou double
barre ; lire les solutions ; étapes d'une inéquation quotient ; démarche d'une équation quotient), P1 (produit en
contexte), P2 (quotient en contexte). Préparation : « Règle des signes (4e) » (4 questions).

### Questions posées à David

1. Bilan de la partie 1 rangé sous « tableau de signes » (aucun nœud commun avec « variations et signe ») ?
   Recommandation : oui. Autre voie : une partie « Signe de mx + p » à part, avec un bilan de 4 questions.
2. Préparation « Règle des signes (4e) » (4bee24f9, 74a31e06, 4d13f5d6, ace89247), `niveauxPreparation: ["4"]` ?
   Recommandation : oui.
3. Groupe « Signe de mx + p » qui reprend du ch. 8 la carte a29a6928 et eacf071e v1, v4 ? Recommandation : oui.

## Journal

- 2026-12-15 : chapitre retrouvé, 10 points relevés, 27 modèles lus ; découpage et composition publiés sur une seule
  page.
