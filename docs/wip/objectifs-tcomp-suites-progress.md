---
title: Objectifs de « Suivre une évolution jusqu'à l'équilibre » (Tle complémentaires)
date: 2026-12-30
status: étape 5, retrait des séries en double
---

# Objectifs du chapitre « Suivre une évolution jusqu'à l'équilibre : les suites » (Tle complémentaires)

## Reprendre ici

- **État** : étape 5. Les 22 objectifs sont en prod (22/22, 5 groupes, section « Les exercices », 0 modèle non publié,
  relus en base le 2026-12-30). Simulation du retrait verte : 7 séries à retirer, 16 restent.
- **Prochaine action** : vérifier en base que les 7 séries sont retirées (16 restent), puis étape 6 : aperçu à l'écran,
  `objectifs-lots.md` à « fait », journal archivé.
- **En attente de David** : lancer
  `pnpm tsx scripts/objectifs/retirer-series-remplacees.ts --fichier scripts/objectifs/chapitres/T_COMP-suites.json --publier`
  (accord donné le 2026-12-30 ; les 7 sont déjà ôtées de `scripts/series/chapitres/T_COMP-suites.json`).
- **Pièges** : la plupart des modèles servent aussi en Tle spé ou en 1re spé : ne pas les découper sur place.
- **Worktree** : retiré ; en ouvrir un neuf depuis `origin/main` pour la suite.

Démarche : skill `/objectifs-chapitre`. Voisins : [Tle spé](../archive/wip/objectifs-tspe-suites-progress.md),
[1re spé](../archive/wip/objectifs-1spe-suites-progress.md).

## Relevé en prod (2026-12-30)

- Un seul modèle de chapitre pour ce sujet en Tle complémentaires : `86b908f8-211e-4975-a4ed-423f13411646`, en brouillon,
  aucune classe liée, aucun document, 23 séries (rattachées à ce seul modèle), aucun objectif, 18 points du programme.
- Section « Les exercices » présente.

## Étape 1 : la liste (validée par David le 2026-12-30, telle quelle)

**Trouver la limite d'une suite**

1. Conjecturer la limite d'une suite
2. Trouver la limite d'une suite par opérations
3. Encadrer la limite d'une suite à partir d'une inégalité sur ses termes
4. Trouver la limite d'une suite encadrée par deux autres

**Suites géométriques et limites**

5. Trouver la limite de qⁿ quand q est positif
6. Trouver la limite d'une suite dont la formule contient une puissance qⁿ
7. Trouver la limite d'une somme de termes d'une suite géométrique
8. Choisir la méthode adaptée pour trouver la limite d'une suite

**Suites uₙ₊₁ = a uₙ + b**

9. Dire si une suite est arithmétique, géométrique ou arithmético-géométrique
10. Trouver la suite constante qui vérifie uₙ₊₁ = a uₙ + b
11. Trouver la suite géométrique cachée dans une suite uₙ₊₁ = a uₙ + b
12. Exprimer uₙ en fonction de n quand uₙ₊₁ = a uₙ + b
13. Trouver la limite d'une suite uₙ₊₁ = a uₙ + b

**Suites uₙ₊₁ = f(uₙ) sur un graphique**

14. Construire les premiers termes d'une suite uₙ₊₁ = f(uₙ) sur un graphique
15. Conjecturer le sens de variation d'une suite uₙ₊₁ = f(uₙ) sur un graphique
16. Conjecturer la limite d'une suite uₙ₊₁ = f(uₙ) sur un graphique
17. Dire comment le comportement d'une suite uₙ₊₁ = f(uₙ) dépend de son premier terme

**Étudier une évolution**

18. Traduire une évolution par une relation de récurrence
19. Traduire une évolution par une formule explicite
20. Trouver la valeur d'équilibre d'une évolution
21. Calculer la limite d'un total dans une situation concrète
22. Interpréter une limite dans une situation concrète

### Points du programme

| Objectifs | Points (TCOMP-)              |
| --------- | ---------------------------- |
| 1 à 4     | 203, 204, 332, 205           |
| 5 à 8     | 206, 207, 209, 210, 204, 205 |
| 9 à 13    | 208, 213, 214                |
| 14 à 17   | 211, 212                     |
| 18 à 22   | 377, 209, 210, 213           |

Tous les points « attendus » sont couverts.

Approfondissements, donc jamais objectifs : 215 (démonstration), 216 (seuils), 217 (termes par algorithme), 218 (valeurs
approchées de constantes). Les séries « Démonstrations » et « Algorithmes » restent.

Laissés de côté, absents du programme : lever une forme indéterminée ; raison négative ; équation `ℓ = f(ℓ)`.

## Étape 2 : les deux paquets

Les « Me tester » écrits pour les chapitres de suites de Tle spé et de 1re spé couvrent une bonne part de la liste. Ils se
reprennent tels quels, leur niveau restant celui d'origine, avec l'accord de David à chaque groupe.

**Trouver la limite d'une suite : validé par David le 2026-12-30**, reprise des modèles de 1re spé et de Tle spé comprise.
3 modèles à créer.

1. Conjecturer la limite
   - M'entraîner : `43f277b2`, `849aabbc`, `494426b8`.
   - Me tester : `f2163619` (formule, limite infinie), `e019165a` (formule, limite finie), `b417a5ea` (pas de limite),
     `44b599aa` (tableau de valeurs), `e32668ce` (nuage de points). Niveau 1re spé.
2. Limite par opérations
   - M'entraîner : `07bce646`, `94e4d691`.
   - Me tester : `2675d0f4` (somme), `ce3cf124` (produit), `82523bf2` (quotient). Niveau Tle spé.
3. Encadrer la limite à partir d'une inégalité
   - M'entraîner : `f8b8ca36`.
   - Me tester, à créer : deux inégalités larges, encadrement à compléter ; inégalité stricte sur les termes, large sur la
     limite ; borne qui dépend de n (uₙ ⩽ 3 + 1/n).
   - Écartés : `03a2a5dc`, `95f5e10e`, `f4c8026b` (Tle spé) : ils reposent sur la convergence monotone, hors programme ici.
4. Suite encadrée par deux autres
   - M'entraîner : `98ba277c`, `2b29942c`.
   - Me tester : `6edc20c6` (encadrement donné), `5f8c796f` (encadrement à trouver, avec cos n, sin n, (−1)ⁿ), `5a62e11b`
     (deux limites différentes, on ne peut pas conclure). Niveau Tle spé.

**Suites géométriques et limites : validé par David le 2026-12-30.** 7 modèles à créer.

5. Limite de qⁿ, q positif
   - M'entraîner : `22d00398`.
   - Me tester : `ec260b37` (q > 1), `210f14d7` (0 < q < 1). Niveau Tle spé.
6. Formule qui contient qⁿ
   - M'entraîner : `1ebd1c86`.
   - Me tester : `448b9e27` (raison plus grande que 1, coefficient négatif ; niveau Tle spé) ; à créer : a × qⁿ + b, raison
     entre 0 et 1 ; quotient avec qⁿ au dénominateur, 600 / (1 + 4 × 0,5ⁿ).
   - Écartés : `f6b54e36` (une variation sur deux à raison négative), `4e73ba54` et `3c51311e` (formes indéterminées).
7. Somme de termes
   - M'entraîner : `708f8a08`, `9105f61f`.
   - Me tester : `73dd7d54` (premier terme différent de 1 ; niveau Tle spé) ; à créer : somme qui commence à u₁.
   - Écartés : `593d7fad` (raison négative), `ff8cd441` (raison plus grande que 1), hors programme.
8. Choisir la méthode
   - M'entraîner : `2895379c`.
   - Me tester, à créer, mêmes quatre choix partout : opérations ; gendarmes ; limite de qⁿ ; formule de la somme.
   - Écartés : ceux de Tle spé, dont les six choix citent la factorisation, la comparaison et la convergence monotone.

**Suites uₙ₊₁ = a uₙ + b : validé par David le 2026-12-30.** 5 modèles à créer.

9. Nature de la suite
   - M'entraîner : `b221ea08`, `ba3ddc52`.
   - Me tester, à créer, associer chaque relation à « arithmétique », « géométrique », « arithmético-géométrique » ou « aucune
     des trois » : relations écrites sous leur forme habituelle ; relations à transformer (uₙ₊₁ − uₙ = 0,2uₙ,
     uₙ₊₁ = 3(uₙ + 2)).
10. Suite constante
    - M'entraîner : `81ff485d`.
    - Me tester, à créer : a entre 0 et 1 ; a > 1 (le signe de la solution).
11. Suite géométrique cachée
    - M'entraîner : `f830c040`, `81ff485d`.
    - Me tester : `93e6db06` (nombre à soustraire), `c1bff7d8` (raison et premier terme), `431dea58` (constante négative).
      Niveau Tle spé.
12. Exprimer uₙ en fonction de n
    - M'entraîner : `9f14d672`.
    - Me tester : `dacca438` (a entre 0 et 1), `c54c8c3c` (a > 1), suite vₙ donnée ; niveau Tle spé ; à créer : sans la suite
      vₙ, l'élève trouve seul la solution constante.
13. Limite
    - M'entraîner : `81ff485d`, `ba3ddc52`.
    - Me tester : `6b97f149` (a entre 0 et 1), `d2f187ee` (a > 1, le signe dépend de u₀). Niveau Tle spé.

Écartés, a négatif : `54fea1c3`, `1e96b6db`.

**Suites uₙ₊₁ = f(uₙ) sur un graphique : validé par David le 2026-12-30.** 7 modèles à créer. `b8be356c`, `2d84ff69` et
`44924543` viennent du chapitre « continuité » de Tle spé ; chacun demande à la fois le sens de variation et la limite.

14. Construire les premiers termes
    - M'entraîner : `37192c60`, `baefb288` (lire un terme ; niveau 1re spé).
    - Me tester, à créer, l'élève place u₁, u₂ et u₃ : fonction croissante, termes qui descendent ; fonction décroissante
      (l'escalier tourne).
15. Conjecturer le sens de variation
    - M'entraîner : `146a7c79` (niveau 1re spé, déjà dans une série du chapitre).
    - Me tester : `b8be356c` (suite monotone), `2d84ff69` (ni croissante ni décroissante). Niveau Tle spé.
16. Conjecturer la limite
    - M'entraîner : `667a3618`, `146a7c79`.
    - Me tester : `44924543` (deux points d'intersection ; niveau Tle spé) ; à créer, même question et mêmes choix : limite
      infinie ; pas de limite (la suite oscille).
17. Effet du premier terme
    - M'entraîner : les cas 1 et 2 ci-dessous.
    - Me tester, à créer, courbe qui coupe la droite y = x en deux points : cas 1, u₀ donné, que fait la suite ; cas 2, pour
      quels u₀ la suite tend vers +∞ ; cas 3, u₀ à l'un des points d'intersection, suite constante.

**Étudier une évolution : validé par David le 2026-12-30.** 5 modèles à créer.

18. Relation de récurrence
    - M'entraîner : `651907b3`, `735fa166` (café, loi de Newton).
    - Me tester : `12fb3b70` (baisse puis ajout), `366f701c` (hausse puis retrait), `1378d2ce` (échanges, total constant) ;
      niveau Tle spé ; à créer : écart à une valeur fixe multiplié par un nombre (loi de Newton).
19. Formule explicite
    - M'entraîner : `45da9678`, `54a012bf` (niveau 1re spé).
    - Me tester : `d571ea93` (ajout constant), `7873a333` (premier terme u₁) ; niveau 1re spé ; à créer : évolution en
      pourcentage (a × qⁿ).
20. Valeur d'équilibre
    - M'entraîner : `735fa166`, `12a5da18` (Verhulst), `23d42ba1` (emprunt).
    - Me tester, à créer : baisse en pourcentage puis ajout, relation non donnée ; hausse en pourcentage puis retrait, la
      valeur de départ qui ne change jamais ; modèle de Verhulst, relation donnée.
21. Limite d'un total
    - M'entraîner : `71cf9063`.
    - Me tester : `3c928c35` (somme non écrite), `849457d7` (deux sommes, rebonds d'une balle). Niveau Tle spé.
22. Interpréter une limite
    - M'entraîner : `2be2fa38`, `651907b3`.
    - Me tester : `99e77d2d` (limite finie), `6ed2dd5b` (limite nulle ou infinie), `87d83948` (comparer la limite à une
      valeur). Niveau Tle spé.

**Total : 27 modèles à créer** (3, 7, 5, 7, 5).

## Étape 5 : séries à retirer (validé par David le 2026-12-30)

Rattachées à ce seul modèle de chapitre ; aucune classe, évaluation, aucun devoir ni jeu ne les utilise.

- Notion de limite · Applications : `42b9ff57`
- Opérations sur les limites · Applications : `c996e40c`
- Inégalités et gendarmes · Applications : `dd17ff3e`
- Suites géométriques · Applications : `9598ee16`
- Suites arithmético-géométriques · Applications : `3d54421f`
- Représenter et conjecturer · Applications : `5753c06b`
- Modéliser une évolution · Problèmes : `6735f4a6` (« Tour de Hanoï », dans aucun objectif, reste dans un Bilan)

Restent 16 séries : Préparation, Cours, Méthodes, Démonstrations, Algorithmes, Bilans.
