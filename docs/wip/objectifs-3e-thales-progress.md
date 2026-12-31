---
title: Objectifs de « Calculer une longueur inaccessible : le théorème de Thalès » (3e)
date: 2026-12-31
status: étape 3, écriture des 35 modèles
---

# Objectifs du chapitre « Calculer une longueur inaccessible : le théorème de Thalès » (3e)

## Reprendre ici

- **État** : étapes 1 et 2 validées (16 objectifs, 4 groupes de paquets). Étape 3 : les 35 modèles sont écrits
  (`scripts/questions/3-objectifs-thales-*`), specs vertes, chacun joué juste et faux dans le navigateur, toutes les variations
  photographiées. Les 35 brouillons sont en prod (2026-12-31), leurs `id` sont dans les JSON : ne plus relancer `g1.py` à `g4.py`.
- **Fait** : PR #4958 mergée, migration `20261231145347` appliquée (35 modèles rangés, en brouillon).
- **Prochaine action** : corrections de David, mise à jour des brouillons, publication lot par lot ; puis étape 4 avec
  `scripts/objectifs/chapitres/3-thales.json` (prêt, seuls refus : modèles non publiés) ; étape 5, retrait des séries.
- **Outils** (`docs/wip/questions/objectifs-3e-thales/`) : `essai.sh g2 <dossier> <sortie>`, `photos.sh`, `clavier.ts` (saisie en
  majuscules au doigt), `../essai-du-lot.ts`.
- **En attente de David** : relecture sur `/dev/modeles?statut=draft&noeud=3~cef797b1-4c6f-4796-8a20-8273fc381e9a` ; mise à jour en prod de
  O5a, O5b, O6a et O6b (`create-questions --mettre-a-jour --publier` sur le dossier `-longueur`), retouchés après la création.
- **Pièges** : traits du bloc `associer` faux au verso des flash-cards (V448) → `geste: étiquettes` ; `19889310` (graphique et Thalès, point 3-037) sert au chapitre des fonctions linéaires.
- **Worktree / branche** : `../ubumaths-wt-objectifs-3e-thales`, `feat/objectifs-3e-thales-ecriture`.

Démarche : skill `/objectifs-chapitre`.

## Relevé en prod (2026-12-31)

- Un seul modèle de chapitre sur ce sujet : `983853af-9be7-4f33-9a36-ed038654229c`, en brouillon, aucune classe liée,
  aucun document. Seules les 2 séries de préparation sont dans une section.
- 4 points du programme, tous attendus : 3-022, 3-055, 3-059, 3-060.
- 19 modèles de questions publiés reliés à ces points, tous de 3e.

## Étape 1 : la liste (validée par David le 2026-12-31, telle quelle)

**Reconnaître une situation de Thalès**

1. Dire si on peut utiliser le théorème de Thalès dans une figure
2. Trouver les côtés qui se correspondent dans les deux triangles
3. Écrire l'égalité de Thalès avec des triangles emboîtés
4. Écrire l'égalité de Thalès avec un papillon

**Calculer une longueur**

5. Calculer une longueur avec des triangles emboîtés
6. Calculer une longueur avec un papillon
7. Calculer une longueur quand un côté entier n'est pas donné
8. Calculer la longueur d'un morceau de côté

**Dire si deux droites sont parallèles**

9. Dire si deux quotients de longueurs sont égaux
10. Dire si deux droites sont parallèles avec des triangles emboîtés
11. Dire si deux droites sont parallèles avec un papillon
12. Choisir entre le théorème de Thalès, sa réciproque et sa contraposée

**Résoudre un problème avec Thalès**

13. Calculer une hauteur ou une distance qu'on ne peut pas mesurer
14. Calculer une longueur dans un objet qui a deux barres parallèles
15. Vérifier que deux droites sont parallèles dans une situation concrète
16. Résoudre un problème de Thalès en plusieurs étapes

### Points du programme

| Objectifs     | Points (3-) |
| ------------- | ----------- |
| 1, 2          | 022         |
| 3, 4          | 059         |
| 5 à 8, 13, 14 | 060         |
| 9 à 12, 15    | 055         |
| 16            | 060, 055    |

- Les 4 points sont couverts. 3-037 (graphique de proportionnalité et Thalès) n'est pas relié à ce chapitre.
- Homothéties, triangles semblables, agrandissements : des modèles de 3e existent, sans point du programme de 3e ; pas d'objectif.

## Étape 2 : les deux paquets

Un modèle à créer est dans les deux paquets, sauf mention contraire : « Me tester » cache le coup de pouce.

**Reconnaître une situation de Thalès : validé par David le 2026-12-31.** 8 modèles à créer.

1. Dire si on peut utiliser le théorème de Thalès dans une figure
   - M'entraîner : `f338e6ed`, `16478dab`, O1a, O1b.
   - Me tester, à créer, même énoncé et mêmes choix (oui ; non, rien ne dit que les droites sont parallèles ; non, les
     droites ne sont pas parallèles) : O1a, le parallélisme est donné ou manque ; O1b, il se déduit ou non de deux angles droits.
2. Trouver les côtés qui se correspondent dans les deux triangles
   - M'entraîner : O2a, O2b.
   - Me tester, à créer, étiquettes à associer (intrus : MB, NC) : O2a, triangles emboîtés ; O2b, papillon.
3. Écrire l'égalité de Thalès avec des triangles emboîtés
   - M'entraîner : `034e6b74` (mélange les deux configurations), O3a, O3b.
   - Me tester, à créer, même énoncé (« Complète l'égalité ») : O3a, trois longueurs à écrire dans les quotients ; O3b,
     « coche toutes les égalités justes » (pièges : MB pour AB, un quotient retourné, AB et AC échangés).
4. Écrire l'égalité de Thalès avec un papillon
   - M'entraîner : `034e6b74`, O4a, O4b.
   - Me tester, à créer, mêmes énoncés : O4a, trois longueurs à écrire ; O4b, « coche toutes les égalités justes » (pièges :
     BM pour AB, AM en face de AC, un quotient retourné).

`AB` se lit comme une longueur dans une case (`capitalPairs`, questions.md § 3) : BA et le tactile sont à éprouver sur O3a d'abord.

Pas pris : `7fc56218` (carte de cours), `c646fc38` (vrai ou faux de cours) : ils restent dans leur série.

**Calculer une longueur : validé par David le 2026-12-31.** 8 modèles à créer. Même énoncé partout (« Calcule … »),
figure toujours donnée, résultats décimaux exacts, l'unité est déjà écrite après la case, comme dans `f55d07b0`.

5. Calculer une longueur avec des triangles emboîtés
   - M'entraîner : `064cabef` (étapes à ranger), `d5f60197` (choisir l'égalité), `f55d07b0`, O5a, O5b.
   - Me tester, à créer : O5a, un côté du petit triangle ; O5b, un côté du grand (piège : quotient retourné).
6. Calculer une longueur avec un papillon
   - M'entraîner : `f55d07b0`, O6a, O6b.
   - Me tester, à créer : O6a, un côté du petit triangle ; O6b, un côté du grand.
7. Calculer une longueur quand un côté entier n'est pas donné
   - M'entraîner : `335456c8` (par quoi commencer), `f55d07b0`, O7a, O7b.
   - Me tester, à créer : O7a, triangles emboîtés, AB = AM + MB (piège : prendre MB) ; O7b, papillon, AB = BM − AM
     (piège : prendre BM, ou additionner).
8. Calculer la longueur d'un morceau de côté
   - M'entraîner : `210bffdd` (ajout validé par David le 2026-12-31 : deux de ses trois variations cherchent ND ou MB), O8a, O8b.
   - Me tester, à créer : O8a, triangles emboîtés, MB ou NC par soustraction ;
     O8b, papillon, BM ou CN par addition (piège : s'arrêter à la longueur donnée par Thalès).

`f55d07b0` mélange les deux configurations et les longueurs à calculer d'abord ; il sert à la série : pas découpé. Sa
variation 7 (équation) n'a pas d'équivalent dans « Me tester ». Valeurs à arrondir : groupe 4.

**Dire si deux droites sont parallèles : validé par David le 2026-12-31.** 9 modèles à créer. Chaque modèle tire des cas où la
réponse est oui et d'autres où elle est non.

9. Dire si deux quotients de longueurs sont égaux
   - M'entraîner : `9b3a18a0` (comment comparer), O9a, O9b.
   - Me tester, à créer, même énoncé, choix oui / non : O9a, quotients simples à calculer ; O9b, quotients proches (piège :
     comparer des valeurs arrondies).
10. Dire si deux droites sont parallèles avec des triangles emboîtés
    - M'entraîner : `4bcfff83` (étapes à ranger), `37c13d51`, O10a, O10b.
    - Me tester, à créer, choix communs aux n° 10 et 11 (oui, réciproque ; non, contraposée ; non, les points ne sont pas dans
      le même ordre) : O10a, les quatre longueurs utiles sont données ; O10b, un côté entier est à calculer d'abord.
11. Dire si deux droites sont parallèles avec un papillon
    - M'entraîner : `37c13d51`, `de54d03a` (ordre des points), O11a, O11b, O11c.
    - Me tester, à créer : O11a, longueurs utiles données ; O11b, un côté entier à calculer ; O11c, figure proche d'un papillon
      où un seul des deux points est de l'autre côté de A (quotients égaux, droites non parallèles).
12. Choisir entre le théorème de Thalès, sa réciproque et sa contraposée
    - M'entraîner : `7a05fbcd`, O12a, O12b.
    - Me tester, à créer, mêmes quatre choix (avec Pythagore) : O12a, on cherche une longueur, avec Thalès ou Pythagore ; O12b, on
      veut savoir si des droites sont parallèles, l'élève compare les quotients pour choisir.

Pas pris : `f1c78465` et `884c6865` (cours) ; `21c79ea0` et `f0171440` (4e, sans le niveau 3e).

**Résoudre un problème avec Thalès : validé par David le 2026-12-31.** 10 modèles à créer, dans des situations différentes de
celles des modèles publiés. Figure toujours donnée.

13. Calculer une hauteur ou une distance qu'on ne peut pas mesurer
    - M'entraîner : `871db90b` (ombre), `11cadd9d` (rivière), O13a, O13b, O13c.
    - Me tester, à créer : O13a, une hauteur, triangles emboîtés, une longueur entière à calculer d'abord ; O13b, une distance,
      papillon ; O13c, résultat à arrondir au dixième.
14. Calculer une longueur dans un objet qui a deux barres parallèles
    - M'entraîner : `3482fda5` (charpente, toboggan), O14a, O14b.
    - Me tester, à créer : O14a, triangles emboîtés (échelle double, étagère) ; O14b, pieds qui se croisent (table, tabouret).
15. Vérifier que deux droites sont parallèles dans une situation concrète
    - M'entraîner et me tester, à créer (aucun modèle existant), réponse oui / non, les deux possibles : O15a, triangles emboîtés ;
      O15b, pieds qui se croisent.
16. Résoudre un problème de Thalès en plusieurs étapes
    - M'entraîner et me tester, à créer (aucun modèle existant), une seule réponse, la dernière : O16a, Pythagore puis Thalès ; O16b, Thalès
      puis un périmètre ; O16c, prouver que les droites sont parallèles, puis calculer une longueur.

Total des quatre groupes : 35 modèles à créer.
