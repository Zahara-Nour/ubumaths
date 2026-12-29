---
title: Objectifs de « Prévoir à partir de données » (1re générale, ajustement affine)
date: 2026-12-29
status: 40 brouillons rangés en prod, objectifs écrits, retrait de 10 séries validé
---

# Chantier `objectifs-1gen-ajustement`

## Reprendre ici

- **État** : 29 objectifs et paquets validés par David le 2026-12-29. 40 modèles neufs écrits (specs vertes, tous
  photographiés sur téléphone, aucun énoncé coupé) ; 37 coups de pouce ajoutés aux 15 modèles publiés.
- **Livré** : PR #4836 mergée ; `db:migrate` fait le 2026-12-29 (`20261229155931`), 15 modèles vérifiés en prod, plus
  aucune variation sans coup de pouce.
- **Fait** : les 40 brouillons créés en prod par David le 2026-12-29, ids commités ; migration de rangement
  `20261229171153` générée.
- **Rangement en prod** : `20261229171153` appliquée le 2026-12-29 (oui de David), 40 brouillons vérifiés (nœud et point).
- **Relecture (validation 3)**, brouillons seuls : [tableaux et diagrammes, 15](https://www.chiph.re/dev/modeles?statut=draft&noeud=1_GEN~6924738e-9806-4033-98a9-44a4b9ff2a78) ·
  [formules de tableur et type de diagramme, 3](https://www.chiph.re/dev/modeles?statut=draft&noeud=1_GEN~d5f49f81-c74a-4e91-a2ec-405f6962c296) ·
  [nuage, droite, prévoir, 22](https://www.chiph.re/dev/modeles?statut=draft&noeud=1_GEN~492d0ee4-d488-4a34-877d-6c569bbd881d). Verdicts : table `question_template_reviews`.
- **Validé** : David a validé les 40 brouillons le 2026-12-29 (message, aucun verdict en base) ; `publier-lot` simulé sur
  les six dossiers, 40 passent.
- **Publiés** : les 40 modèles, par David, le 2026-12-29 (40/40 relus en base).
- **PR #4845 mergée** le 2026-12-29 (fichier des 29 objectifs, 8 séries ôtées du fichier des séries) ; simulation rejouée
  depuis `main` : 0 refus.
- **Objectifs écrits** par David le 2026-12-29 : 29, 6 groupes, section « Les exercices », relance « conformes ».
- **Validation 4 (David, 2026-12-29)** : retirer les 10 séries, 8 « Applications » et 2 « Problèmes ». PR #4852 ouverte
  (fichiers à jour ; simulation : 10 à retirer, 13 restent).
- **Prochaine action** : PR #4852 mergée (`pnpm pr:merger 4852` sinon), `git pull --rebase`, puis David lance `pnpm tsx
scripts/objectifs/retirer-series-remplacees.ts --fichier scripts/objectifs/chapitres/1_GEN-ajustement.json --publier` ;
  vérifier en base (13 séries), finir (skill, étape 6).
- **Pas encore déployé** : la correction du disque rogné sur téléphone (`StatChart.svelte`, #4836) attend un `deploy:prod`.
- **Déjà prêt** : `scripts/objectifs/chapitres/1_GEN-ajustement.json` (29 objectifs, simulé le 2026-12-29 : 0 refus).
- **À demander à la validation 4** : le fichier retire les 8 séries « Applications ». Les 2 séries « Problèmes » (Comparer
  deux groupes ; Interpoler, extrapoler) ne contiennent que des modèles repris par les objectifs : les retirer aussi ?
- **En attente de David** : lancer le retrait des 10 séries, une fois la PR #4852 mergée.
- **Pièges** : les ids des modèles neufs sont ceux de la PROD ; les copies de la base locale n'ont servi qu'aux photos.
  Presque tous les modèles publiés du nuage et de l'ajustement servent aussi en `T_COMP` ou `1_TECHNO` : ne pas les
  découper. Refaire les fichiers : `docs/wip/questions/objectifs-1gen-ajustement-*.py` (garde l'`id`).
- **Worktree** : retiré ; la suite se fait depuis le dépôt principal (doc sur `main`).

## Relevé en prod (lecture seule, 2026-12-29)

- Un seul modèle de chapitre du sujet en 1re générale : `d2bf309e-47fa-4bb4-a7b5-f1a09ba978f5`, brouillon, 0 classe liée,
  0 objectif, 0 document, 0 exercice, 23 séries (aucune rattachée ailleurs). Le voisin de Tle comp. (`032b7a56`) est un
  autre lot.
- Sections : Préparation, Le cours, Les exercices, Méthodes, Résumé, Bilan.
- 9 points reliés, tous exigibles, aucun approfondissement : 1GEN-001 à 008 et 1GEN-045.
- BO : ajustements « au jugé, droite de Mayer, moindres carrés », « aucune connaissance théorique n'est attendue ».

## Liste des objectifs (validation 1, validée par David le 2026-12-29)

**A. Le tableau croisé**

1. Lire un effectif ou un total dans un tableau croisé
2. Compléter un tableau croisé à l'aide des totaux
3. Compléter un tableau croisé à l'aide d'un pourcentage
4. Construire un tableau croisé à partir d'une liste de données
5. Choisir la formule de tableur qui calcule un total ou une fréquence

**B. Fréquences et comparaison de deux groupes**

6. Calculer une fréquence marginale (une part de toute la population)
7. Calculer une fréquence conditionnelle (une part d'un seul groupe)
8. Choisir les fréquences qui permettent de comparer deux groupes
9. Comparer deux groupes à partir d'un tableau croisé

**C. Les diagrammes**

10. Calculer un effectif ou un pourcentage à partir d'un diagramme
11. Calculer l'angle d'un secteur d'un diagramme circulaire
12. Choisir le diagramme qui représente des données
13. Comparer deux groupes à l'aide de diagrammes

**D. Le nuage de points**

14. Représenter des données par un nuage de points
15. Lire une information sur un nuage de points
16. Dire si une quantité a tendance à augmenter ou à diminuer quand l'autre augmente
17. Décider si on peut ajuster un nuage par une droite
18. Déterminer les coordonnées du point moyen d'un nuage

**E. La droite d'ajustement**

19. Choisir au jugé la droite qui ajuste le mieux un nuage
20. Déterminer l'équation d'une droite d'ajustement tracée au jugé
21. Déterminer l'équation de la droite de Mayer
22. Écrire l'équation de la droite d'ajustement donnée par la calculatrice
23. Déterminer l'équation d'une droite d'ajustement qui passe par le point moyen
24. Interpréter les coefficients d'une droite d'ajustement

**F. Prévoir**

25. Estimer une valeur à l'aide d'une droite d'ajustement
26. Déterminer quand une valeur sera atteinte ou dépassée
27. Reconnaître une interpolation ou une extrapolation
28. Dire si une estimation est fiable
29. Déterminer un ajustement affine, puis l'utiliser pour prévoir

### Points du programme

| Point                                       | Objectifs     |
| ------------------------------------------- | ------------- |
| 001 deux caractères qualitatifs, diagrammes | 1 à 4, 6 à 13 |
| 002 nuage de points                         | 14 à 17       |
| 003 ajustement affine                       | 17, 19, 24    |
| 004, 008 point moyen                        | 18, 23        |
| 005 interpolation, extrapolation            | 27, 28        |
| 006 tableur : tableau, diagramme            | 5, 12         |
| 007 déterminer un ajustement affine         | 19 à 23, 29   |
| 045 interpoler ou extrapoler des valeurs    | 25, 26, 29    |

## Les deux paquets de chaque objectif (étape 2)

(vN = variation N ; ids courts)

**A. Le tableau croisé : validé par David le 2026-12-29**, ajout des quatre coups de pouce compris. Les modèles existants servent aussi en 2de (séries),
sauf `2e898e54` : aucun ne se découpe, les 8 nouveaux se créent à côté. `grades` sans `1_GEN` : `eb0dcd85`, `89e928a4`,
`6543f7c7`, `b6ab5599` (2de), `2405ca31` (1re techno).

1. Lire un effectif ou un total
   - M'entraîner : `eb0dcd85`.
   - Me tester, **2 à créer** : une case ; le total d'une catégorie, tableau donné sans ses totaux.
2. Compléter à l'aide des totaux
   - M'entraîner : `6543f7c7`, `89e928a4`.
   - Me tester, **2 à créer**, même énoncé : une seule case manque par ligne ; il faut commencer par une colonne.
3. Compléter à l'aide d'un pourcentage
   - M'entraîner : `b6ab5599` et le second modèle neuf ci-dessous, avec indice.
   - Me tester, **2 à créer**, même énoncé : pourcentage d'un groupe (« 30 % des filles sont internes ») ; pourcentage de
     l'ensemble (« 30 % des élèves sont des filles internes »).
4. Construire à partir d'une liste de données
   - M'entraîner et me tester : `2405ca31` (un seul type de question).
5. Choisir la formule de tableur
   - M'entraîner et me tester, **2 à créer** : un total ; une fréquence à recopier (le symbole $).

Dans aucun paquet : `2e898e54` (sa v4, choisir un diagramme, relève du n° 12), `23ceafb0` (finit par une probabilité),
`d4e19afb` (finit par une fréquence), `6fc7ef68` (ET, OU, NON : programme de 2de).

À ajouter : un coup de pouce à `eb0dcd85`, `89e928a4`, `b6ab5599`, `2405ca31`, qui n'en ont pas.

**B. Fréquences et comparaison de deux groupes : validé par David le 2026-12-29**, coups de pouce compris. Les six modèles
existants servent aussi en 2de : aucun ne se découpe, les 3 nouveaux se créent à côté.

6. Calculer une fréquence marginale
   - M'entraîner : `d64946e4`, `62105594`.
   - Me tester : `62105594` (un seul type de question).
7. Calculer une fréquence conditionnelle
   - M'entraîner : `ba16b4f4`, `ed96107e`.
   - Me tester, **2 à créer**, même énoncé (« Parmi les… ») : le groupe est une ligne ; le groupe est une colonne.
8. Choisir les fréquences qui permettent de comparer deux groupes
   - M'entraîner et me tester : `f60a9ce4` (un seul type de question).
9. Comparer deux groupes à partir d'un tableau croisé
   - M'entraîner : `b08b60c8`, `89c00d7b`.
   - Me tester : groupes en lignes, `b08b60c8` ; **1 à créer** : groupes en colonnes.

Un coup de pouce à ajouter : `d64946e4`, `62105594`, `ba16b4f4`, `ed96107e`. `grades` sans `1_GEN` : ces quatre et
`89c00d7b` (2de). Dans aucun paquet : `bb9b2cc5` (Cours).

**C. Les diagrammes : validé par David le 2026-12-29**, coups de pouce compris. 7 à créer. `9bedbaf4` et `9852d62c` mélangent
plusieurs types de questions et servent aussi en 2de ou en 1re spé : ils ne se découpent pas.

10. Calculer un effectif ou un pourcentage à partir d'un diagramme
    - M'entraîner : `86e43598` et les deux modèles neufs ci-dessous, avec indice.
    - Me tester, **2 à créer** : effectifs donnés, trouver un pourcentage ; pourcentages donnés, trouver un effectif.
11. Calculer l'angle d'un secteur d'un diagramme circulaire
    - M'entraîner : `9852d62c`.
    - Me tester, **1 à créer** : tableau d'effectifs sans le total, trouver un angle.
12. Choisir le diagramme qui représente des données
    - M'entraîner et me tester, **2 à créer** : quel diagramme circulaire correspond au tableau ; quel type de diagramme
      demander au tableur selon ce qu'on veut montrer.
13. Comparer deux groupes à l'aide de diagrammes
    - M'entraîner : `9bedbaf4`.
    - Me tester, **2 à créer** : effectifs donnés, comparer des proportions ; pourcentages et effectif de chaque groupe
      donnés, comparer des nombres. L'élève écrit les deux valeurs, puis conclut (sinon une chance sur deux).

Un coup de pouce à ajouter : `9bedbaf4`, `86e43598` (v1, v2), `9852d62c` (v1, v2). `grades` sans `1_GEN` : `86e43598`
(5e), `9852d62c` (1re spé, 1re techno). Dans aucun paquet : `593cb70b` (5e, lire une fraction sur un disque).

**D. Le nuage de points : validé par David le 2026-12-29**, coups de pouce compris. 5 à créer. Les modèles existants servent aussi en
`T_COMP` et `1_TECHNO` : aucun ne se découpe.

14. Représenter des données par un nuage de points
    - M'entraîner et me tester : `f3cb0c7a` (un seul type de question).
15. Lire une information sur un nuage de points
    - M'entraîner et me tester, **2 à créer** : lire une valeur, dans un sens ou dans l'autre ; compter les points qui
      vérifient une condition (« combien d'élèves ont eu au moins 12 ? »).
16. Dire si une quantité a tendance à augmenter ou à diminuer
    - M'entraîner et me tester, **1 à créer**, en contexte, trois cas : augmente, diminue, aucune tendance.
17. Décider si on peut ajuster un nuage par une droite
    - M'entraîner et me tester, **1 à créer**, trois cas et trois choix : points proches d'une droite ; points qui
      dessinent une courbe ; points dispersés.
18. Déterminer les coordonnées du point moyen
    - M'entraîner : `1c65d58e` et le modèle neuf ci-dessous, avec indice.
    - Me tester : données en tableau, `1c65d58e` ; **1 à créer** : données à lire sur le nuage.

Un coup de pouce à ajouter : `f3cb0c7a`, `1c65d58e`. Dans aucun paquet : `7461bb44` (mélange les n° 15, 16 et 17, sans
le cas « points dispersés »), `4f328c8c` (sa v2, trouver b, relève du n° 23).

**E. La droite d'ajustement : validé par David le 2026-12-29**, coup de pouce compris. 10 à créer. `3fec6b41` mélange les n° 19, 21 et
22 : il ne sert dans aucun paquet et reste publié.

19. Choisir au jugé la droite qui ajuste le mieux un nuage
    - M'entraîner et me tester, **1 à créer** : quatre droites (la bonne, mauvais sens, trop haute ou trop basse, droite
      qui joint le premier et le dernier point), la bonne à une place variable.
20. Déterminer l'équation d'une droite d'ajustement tracée au jugé
    - M'entraîner et me tester, **2 à créer**, même énoncé : b se lit sur l'axe ; l'axe des abscisses ne commence pas à 0,
      il faut calculer b à partir de deux points de la droite.
21. Déterminer l'équation de la droite de Mayer
    - M'entraîner et me tester, **2 à créer**, même énoncé : tableau rangé selon x ; tableau non rangé, à trier avant de
      faire les deux groupes.
22. Écrire l'équation de la droite d'ajustement donnée par la calculatrice
    - M'entraîner et me tester, **1 à créer** : écrire l'équation avec les coefficients arrondis (a ou b parfois négatif).
23. Déterminer l'équation d'une droite d'ajustement qui passe par le point moyen
    - M'entraîner et me tester, **2 à créer** (coefficient directeur donné) : point moyen donné ; point moyen à calculer
      à partir du tableau.
24. Interpréter les coefficients d'une droite d'ajustement
    - M'entraîner : `49fac266`.
    - Me tester, **2 à créer** : que signifie a (qui peut être négatif) ; que signifie b.

Un coup de pouce à ajouter : `49fac266` (sert aussi en `T_COMP` et `1_TECHNO`). Dans aucun paquet : `b4eae937` (étapes à
ranger, série Méthodes, qui reste), `4f328c8c`. `814ef673` : voir le n° 29.

**F. Prévoir : validé par David le 2026-12-29**, coup de pouce compris. 7 à créer (40 en tout, groupes A à F).

25. Estimer une valeur à l'aide d'une droite d'ajustement
    - M'entraîner et me tester, **2 à créer** : la valeur de x est donnée ; une année est donnée, il faut trouver son rang.
26. Déterminer quand une valeur sera atteinte ou dépassée
    - M'entraîner : `ffabe2ce` et les deux modèles neufs ci-dessous, avec indice.
    - Me tester, **2 à créer**, même énoncé : quantité qui augmente ; quantité qui diminue (le sens de l'inégalité change).
27. Reconnaître une interpolation ou une extrapolation
    - M'entraîner : `ef8ade24` et le modèle neuf ci-dessous, avec indice.
    - Me tester, **1 à créer** : parmi quatre estimations, cocher toutes les extrapolations (avant, après, dans la plage
      observée) ; avec deux choix seulement, une chance sur deux.
28. Dire si une estimation est fiable
    - M'entraîner et me tester, **1 à créer**, trois cas et mêmes choix : interpolation et nuage bien ajusté ;
      extrapolation lointaine ; nuage mal ajusté par une droite.
29. Déterminer un ajustement affine, puis l'utiliser pour prévoir
    - M'entraîner et me tester : `814ef673` (droite de Mayer) et **1 à créer** (droite de coefficient donné qui passe par
      le point moyen).

Un coup de pouce à ajouter : `ef8ade24` (sert aussi en `T_COMP`). `grades` sans `1_GEN` : `ffabe2ce` (`T_COMP`). Dans aucun
paquet : `a573d517` (mélange les n° 25 et 26), `387e71e4` (logarithme et exponentielle, hors programme de 1re générale).
