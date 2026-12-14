# Chantier `series-seconde-equations` — séries « Je vérifie que j'ai compris », Équations et inéquations (2de)

## Reprendre ici

_Mis à jour le 2026-12-14, découpage et composition validés._

- **État** : découpage et composition validés par David (« je valide »), avec les trois recommandations · **Prochaine
  action** : phase 0 du lot (14 neufs + 14 publiés à compléter + rattacher 7560468d et 911fab6d à 2-265 et 2-279),
  à proposer à David · **En attente de David** : rien · **Pièges en cours** : modèle de chapitre en `draft`, lié à
  aucune classe · **Worktree / branche** : aucun (on l'ouvrira au premier fichier hors `docs/`).

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Trouver toutes les solutions : équations et inéquations »**,
  `4b91988c-8224-46e6-9072-4cc6b6d30bb3`, grades `2`, statut `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée.
- 17 points reliés (ADR 0055) : logique 2-213, 409, 410 ; inégalités 2-263, 424 ; ax + b = 0 2-265 ; ax + b > 0 2-266 ;
  produit nul 2-267 ; modéliser par une inéquation 2-278 ; équations 2-279, 429, 430 ; inéquations 2-280, 431, 432 ;
  x² = a 2-281 ; **approfondissement** 2-286 (moyennes géométrique et arithmétique).
- BO (Algèbre) : la démonstration (√(ab) = √a √b) et l'exemple d'algorithme (première puissance) sont au ch. 4 ;
  rien pour ce chapitre. L'équation quotient et le signe de A·B, A/B vont au ch. 12.

## Inventaire (prod, publiés, 2026-12-14)

40 modèles lus variation par variation (export dans le scratchpad) : 2de, collège (5e à 3e), 1re spé. **Chaque point a
au moins un modèle publié de 2de.** **Aucun Cours** d'équations ni d'inégalités (2de ni collège), **aucune Méthode**.
Laissés : 17ebe187 (systèmes → ch. 11), 9ed8c72e (équation quotient → ch. 12), e5205176 (1re spé), les Cours
réciproque / contraposée (9aec6ec0, 83bf3884, ch. 3), les modèles de 5e-4e à trou (« Compléter une multiplication… »),
1cd9dc60 et d4668b2d (5e), 5e2db3d1 (4e, sans erreurs prévues), 2ab49a6f (3e, sans erreurs prévues), 24aff7b0 et
06601c87 (3e, déjà en Préparation du ch. 1).

Deux modèles retenus **sans point** : 7560468d (« Ces nombres sont-ils solutions ? ») et 911fab6d (« Raisonner sans
tout résoudre ») ; la page le signale. Proposition : les relier à 2-265 et 2-279 avec la migration de rangement du lot.

Publiés retenus **sans erreur prévue** sur une case d'écriture (`question:specs`, variations depuis 0) : `58984eff`
(v0, v1), `4563f7c5` (v0 à v2), `e8ce1278` (v0, v1), `834c734f` (v0, v1, v2, v3, v5), `bb3b8e76` (v0 à v6),
`ac9579d6` (v0 à v6), `57585d68` (v0, v1, deux cases), `d15b096f` (v1, v2, deux cases), `29d74cf6` (v0, v1),
`cf796fab` (v0, v1), `75439740` (v0, v1), `bb5fa6ef` (v0 à v4), `ab668c94` (v0, v1, case 2), `ea999fe0` (v0, v2) :
**14 à compléter**. Préparation : variations choisies pour leurs erreurs prévues.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-14)

Données : [`questions/series-seconde-equations-composition.py`](questions/series-seconde-equations-composition.py)
(19 séries + 1 de Préparation, 113 questions comptées par script, modèles × quantité, variations, à écrire, notes,
questions). Page à cocher, composition en tête puis une fiche par modèle publié :
https://claude.ai/artifact/LdHFidJh1N5Kbnhb1tBPac (capacité `db`, page de `page-a-cocher.ts` sur 25 modèles, intro
écrite par un script jetable du scratchpad).

| Partie                    | Groupe                              | Notion                          | Types                                       |
| ------------------------- | ----------------------------------- | ------------------------------- | ------------------------------------------- |
| Équations                 | Équations du premier degré          | Équations : premier degré       | Cours · Méthodes · Applications · Problèmes |
| Équations                 | Implication et équivalence          | Implication et équivalence      | Cours · Applications                        |
| Équations                 | Produit nul et équation x² = a      | Équations : produit et quotient | Cours · Méthodes · Applications             |
| Équations                 | —                                   | Algèbre                         | Bilan (18)                                  |
| Inégalités et inéquations | Règles de calcul sur les inégalités | règles de calcul                | Cours · Méthodes · Applications             |
| Inégalités et inéquations | Inéquations du premier degré        | Inéquations : premier degré     | Cours · Méthodes · Applications · Problèmes |
| Inégalités et inéquations | —                                   | Algèbre                         | Bilan (13)                                  |
| Inégalités et inéquations | Pour aller plus loin                | Inégalités                      | Problèmes (hors bilan)                      |

Pas de Démonstrations ni d'Algorithmes : le BO n'en donne aucun pour ce chapitre.

**14 modèles à écrire** : 5 cartes (premier degré ; implication et équivalence ; produit nul et x² = a ; règles sur les
inégalités ; inéquations), 5 vrai/faux (un par groupe de Cours), 4 Méthodes (première étape d'une équation ; comment
résoudre selon la forme ; comment encadrer ; étape et sens d'une inéquation). Préparation : « Équations du premier
degré (4e, 3e) » (6 questions).

### Questions posées à David

Réponse de David (2026-12-14) : « je valide » : **1. oui** (`niveauxAcceptes: ["3"]`) ; **2. oui** (bilan de la
partie 1 sous « Algèbre ») ; **3. oui** (`niveauxPreparation: ["4", "3"]`).

1. Emprunter bf8a9d2d (« Résoudre un problème par une équation », 4e-3e) : v2, v3 en Problèmes du premier degré, v0, v1
   en Préparation ; `niveauxAcceptes: ["3"]` ? Recommandation : oui.
2. Groupe « Implication et équivalence » dans la partie Équations, bilan de la partie sous « Algèbre » bien que ce groupe
   soit sous « Logique » (aucun ancêtre commun) ? Recommandation : oui (même choix qu'au ch. 1).
3. Préparation : une série, `niveauxPreparation: ["4", "3"]` ? Recommandation : oui.

## Journal

- 2026-12-14 : chapitre retrouvé, 17 points relevés, 40 modèles lus ; découpage et composition publiés sur une seule
  page.
- 2026-12-14 : découpage et composition validés par David (« je valide »), avec les trois recommandations.
