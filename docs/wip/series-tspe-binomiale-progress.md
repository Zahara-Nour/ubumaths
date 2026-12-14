# Chantier `series-tspe-binomiale` — séries « Je vérifie que j'ai compris », Loi binomiale (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-14, découpage et composition proposés._

- **État** : découpage et composition proposés (validations 1 et 2 réunies), page à cocher publiée ·
  **Prochaine action** : après le « oui » de David, phase 0 du lot (N1 à N9 + erreurs prévues de 13 modèles publiés) ·
  **En attente de David** : la page à cocher et les 5 questions ci-dessous · **Pièges en cours** : modèle de chapitre
  en `draft`, 0 chapitre lié ; deux modèles de chapitre portent le même titre (Tle spé `9af1f828`, Tle comp.
  `3d30a181`) · **Worktree / branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Prévoir le nombre de succès sur plusieurs essais : la loi binomiale »**,
  `9af1f828-c0f4-4127-b89d-5efc607403e6`, grades `T_SPE`, statut `draft`. Chapitres de classe liés : **0**. Aucune
  série rattachée. Nom court du niveau : « Term Spé ».
- 26 points reliés (ADR 0055) :
  - épreuves indépendantes successives (`7f3ef718`) : TSPE-501, 505, 506, 612, 613, 615 ;
  - Probabilités conditionnelles (`87b911ae`) : TSPE-507, 616, 617 ;
  - schéma de Bernoulli (`77b8ebc6`) : TSPE-502, 503, 508 ;
  - expression de la loi (`45aaf8a1`) : TSPE-504, 614, 618, 509, 510, 619, 620, 512 (démonstration) ;
  - intervalle de fluctuation (`ebfc9230`) : TSPE-511, 514 (algorithme) ; Loi binomiale (`7f0932c3`) : 513
    (algorithme) ; échantillons (`b1201df6`) : 515 (algorithme) ;
  - approfondissements : loi géométrique (`ee1b508c`) TSPE-516 ; Autres lois (`5c6cb025`) TSPE-517 (Poisson).
- Hors chapitre (répartition validée) : espérance et variance de la binomiale (ch. 14), n-uplets et coefficients
  binomiaux (ch. 2), marche aléatoire (TSPE-535, 538, ch. 14).
- Le même chapitre de Tle comp. (`series-tcomp-binomiale`, 34 séries) a fourni beaucoup de modèles (Méthodes, tables).

## Inventaire (prod, publiés, 2026-12-14)

83 candidats exportés (rangés sous les nœuds du chapitre ou tagués d'un de ses points, tous niveaux, plus 11 de 1re spé
pour la Préparation), lus variation par variation. **70 retenus**, 26 écartés (liste `ECARTES` du fichier de
composition : espérance et variance, cartes de Tle comp. qui les donnent, n-uplets, indépendance de deux événements
de 1re spé, marche aléatoire, doublons).

- Points sans modèle propre : aucune carte (succession d'épreuves, épreuves quelconques, loi de Bernoulli et schéma,
  loi binomiale), aucun Cours sur le modèle des épreuves indépendantes (TSPE-501, 612) ni sur les probabilités cumulées
  (TSPE-619, 620), aucune Méthode « quel calcul ? » ni sur les seuils, aucune comparaison de deux probabilités de
  nombre de succès (TSPE-509).
- **Sans erreur prévue** (`pnpm question:specs`, variations retenues) : 13 modèles (`SANS_ERREUR`) : eb12ac14,
  883c9922, 5925e666, ea48f760, ecf4d46b, a4b9281f (partie 1 et démonstration) ; 13e2d419, 7d3632bb, 76b4061b,
  8d03f8c1 (Pour aller plus loin) ; a362079f, d683e906, 570f91d5 (Préparation, 1re spé). À compléter dans le lot.
- e7ee2fb2 (1re spé) écarté : `\textcolor` hors `$` signalé par `question:specs`.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-14)

Données : [`questions/series-tspe-binomiale-composition.py`](questions/series-tspe-binomiale-composition.py)
(24 séries dont 1 de Préparation, 199 questions comptées par script). Page à cocher, une fiche par série :
https://claude.ai/artifact/1gUz9LPkBjgBgDFtruKjzp (capacité `db`).

| Partie                               | Groupe                         | Notion                             | Types                                              |
| ------------------------------------ | ------------------------------ | ---------------------------------- | -------------------------------------------------- |
| Successions d'épreuves               | Épreuves indépendantes         | épreuves indépendantes successives | Cours · Méthodes · Applications · Problèmes        |
| Successions d'épreuves               | Épreuves quelconques           | Probabilités conditionnelles       | Cours · Méthodes · Applications · Problèmes        |
| Successions d'épreuves               | —                              | Probabilités conditionnelles       | Bilan (29)                                         |
| Schéma de Bernoulli et loi binomiale | Schéma de Bernoulli            | schéma de Bernoulli                | Cours · Applications                               |
| Schéma de Bernoulli et loi binomiale | Loi binomiale                  | expression de la loi               | Cours · Méthodes · Applications · Démo · Problèmes |
| Schéma de Bernoulli et loi binomiale | Seuil, comparaison, intervalle | Loi binomiale                      | Cours · Méthodes · Applications · Problèmes        |
| Schéma de Bernoulli et loi binomiale | Programmer la loi binomiale    | Loi binomiale                      | Algorithmes (6, hors bilan)                        |
| Schéma de Bernoulli et loi binomiale | —                              | Loi binomiale                      | Bilan (28)                                         |
| Schéma de Bernoulli et loi binomiale | Pour aller plus loin           | Autres lois                        | Problèmes (9, hors bilan)                          |
| Préparation                          | Variable aléatoire et loi      | —                                  | 9 questions de 1re spé                             |

Nœuds communs des bilans lus en base : épreuves indépendantes successives a pour parent Probabilités conditionnelles
(bilan 1) ; schéma de Bernoulli et expression de la loi ont pour parent Loi binomiale (bilan 2).

**9 modèles à écrire** (N1 à N9 du fichier de composition), tous `T_SPE` : 4 cartes (N1 succession d'épreuves
indépendantes, N4 épreuves quelconques, N5 loi de Bernoulli et schéma, N6 loi binomiale), N2 vrai ou faux sur le
modèle des épreuves indépendantes, N3 Méthode « quel calcul ? », N7 vrai ou faux sur les probabilités cumulées, N8
Méthode « quelle démarche ? » pour un seuil ou un intervalle, N9 comparer deux probabilités (chevalier de Méré).

Le titre « Term Spé · Seuils · … » existe déjà (ch. 1) : groupe nommé « Seuil, comparaison, intervalle ». 4ee9a359 v5
(seuil en Python) laissé de côté : le modèle est au bilan, et le script refuse un bilan qui reprend un modèle d'une série
Algorithmes.

### Questions posées à David

1. Ni espérance ni variance (Bernoulli, binomiale) : ch. 14, 1043c29e écarté bien qu'il soit relié à TSPE-502.
   Recommandation : oui.
2. `niveauxAcceptes: ["2", "1_SPE", "T_COMP"]`. Recommandation : oui.
3. Préparation : une série de 1re spé « Variable aléatoire et loi » ; arbres pondérés et probabilités totales dans la
   partie 1 (TSPE-615 à 617). Recommandation : oui.
4. Erreurs prévues des 13 modèles publiés à compléter dans le lot (dont 3 de 1re spé). Recommandation : oui.
5. « Optimisation » (TSPE-509) : pas de modèle à part, la surréservation en tient lieu. Recommandation : oui.
