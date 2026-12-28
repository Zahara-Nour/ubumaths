---
title: Objectifs du chapitre « Dérivation » (1re spé)
date: 2026-12-28
status: 29 objectifs et leurs paquets validés ; 64 modèles neufs en brouillon en prod, en relecture
---

# Objectifs du chapitre « Dérivation » (1re spé)

## Reprendre ici

- **État** : étapes 1 et 2 finies. Étape 3 : les 64 modèles neufs sont en brouillon en prod (#4754), rangés et tagués
  (#4757, migration passée le 2026-12-28). En relecture.
- **Prochaine action** : lire les verdicts de David (`question_template_reviews`), corriger les « À revoir », simuler
  `publier-lot.ts` sur les cinq dossiers, faire publier par David ; puis étape 4 : `objectifs-1spe-derivation/objectifs-prets.json`
  (déjà généré, 29 objectifs, les 64 neufs utilisés) → `scripts/objectifs/chapitres/1_SPE-derivation.json`.
- **En attente de David** : la relecture des 64 brouillons, deux adresses :
  [Dérivation](https://www.chiph.re/dev/modeles?statut=draft&noeud=1_SPE~ccfd8ed9-1edf-411b-a540-f41afd66103a) (62), [Parité](https://www.chiph.re/dev/modeles?statut=draft&noeud=1_SPE~c3bb466a-2100-4e96-bb5c-b92d14848fca) (2).
- **À demander ensuite** : la section (« Les exercices » proposée), puis le retrait des 9 séries Applications et des 2 Problèmes.
  Trois de leurs modèles ne sont repris par aucun objectif : « Établir une inégalité par les variations » (V432), « Allure
  de la parabole selon le signe de a », « Déterminer la nature de l'extremum ».
- **Ordre des groupes** (David, 2026-12-28) : Taux de variation et nombre dérivé, Calculer une dérivée, Tangente, Variations,
  Extremums. Les numéros des objectifs ne changent pas dans ce journal.
- **Pièges** : `0113c53d` et `1acb6d47` servent aussi au chapitre du second degré : ne pas les modifier sur place.
- **Worktree** : retiré au merge ; en rouvrir un du même nom (`../ubumaths-wt-objectifs-1spe-derivation`) pour la suite.

## Relevé en prod (2026-12-28)

- Un seul modèle de chapitre : « Mesurer une vitesse de variation : la dérivation » (`ce84363c`), brouillon, aucune
  classe, 34 séries, 48 points du programme, aucun document, aucun objectif.
- « Étudier la parité d'une fonction » (`655d06ff`) et « Lire la parité sur une courbe » (`707aa89d`) sont publiés mais
  dans aucune série du chapitre.

## Les objectifs (validés par David le 2026-12-28)

**Taux de variation et nombre dérivé**

1. Calculer un taux de variation
2. Trouver la pente d'une sécante, par le calcul ou sur un graphique
3. Calculer un nombre dérivé à partir du taux de variation
4. Lire un nombre dérivé sur un graphique
5. Interpréter un nombre dérivé dans une situation concrète (vitesse, coût marginal)
6. Dire si une fonction est dérivable en un nombre

**Tangente**

7. Tracer une tangente quand je connais le nombre dérivé
8. Lire l'équation d'une tangente sur un graphique
9. Trouver l'équation d'une tangente par le calcul
10. Trouver en quels points la tangente a une pente donnée
11. Calculer une valeur approchée à l'aide de la tangente

**Calculer une dérivée**

12. Dériver une puissance de x, même avec un exposant négatif
13. Dériver une somme : polynôme, termes en 1/x ou en √x
14. Dériver un produit
15. Dériver l'inverse d'une fonction
16. Dériver un quotient
17. Choisir la formule adaptée pour dériver une fonction
18. Calculer un nombre dérivé à l'aide de la fonction dérivée

**Variations**

19. Étudier le signe d'une dérivée
20. Trouver les variations d'une fonction à partir du signe ou de la courbe de sa dérivée
21. Dresser le tableau de variations d'une fonction à l'aide de sa dérivée
22. Associer la courbe d'une fonction à celle de sa dérivée
23. Dire si une fonction est paire, impaire ou ni l'un ni l'autre

**Extremums, inégalités et problèmes**

24. Trouver les extremums locaux d'une fonction
25. Trouver le maximum et le minimum d'une fonction sur un intervalle
26. Exprimer la grandeur à optimiser en fonction de x
27. Résoudre un problème d'optimisation
28. Établir une inégalité à l'aide des variations
29. Étudier la position relative de deux courbes

## Points du programme sans objectif

- Les 5 démonstrations exigibles : un raisonnement rédigé ne se corrige pas par une réponse ; leurs séries restent.
- Liste des pentes en Python, méthode de Newton : approfondissements.
- Allure de la parabole selon le signe de a : déjà les objectifs 16 et 18 du second degré. Variations et extremum du
  second degré : un cas des objectifs 21 et 25.
- Fonction constante quand la dérivée est nulle : à placer dans l'entraînement de l'objectif 20.
- Tracer une droite, pente par deux points (automatismes) : dans l'entraînement des objectifs 2 et 7.

## Les deux paquets de chaque objectif (étape 2)

vN = variation N du modèle publié. « Tiré de » = modèle neuf à côté ; l'original reste, les Bilans s'en servent.

**Taux de variation et nombre dérivé : validé par David le 2026-12-28.** 13 modèles neufs.

1. Taux de variation
   - M'entraîner : `286a68a8`, `de73e71d`.
   - Me tester, sans écrire le quotient dans l'énoncé : second degré, inverse, racine carrée (tirés de v1, v2, v3 de
     `286a68a8`).
2. Pente d'une sécante
   - M'entraîner : `9f072622`, `8a384698`, `7d6cf480` (partagé avec la 2de : pris tel quel).
   - Me tester : par le calcul (tiré de v1 de `9f072622`) ; sur un graphique, sécante non tracée, pente en fraction
     (tiré de v2 de `8a384698`, dont les pentes 1 et 2 cachent un quotient renversé).
3. Nombre dérivé à partir du taux
   - M'entraîner : `4b37bb0c`, `46913a48`, `904fb546`.
   - Me tester : second degré (tiré de v3 de `46913a48`) ; k/x (tiré de v2 de `904fb546`).
4. Lire un nombre dérivé
   - M'entraîner : `3d6820c8`, `d58208eb`.
   - Me tester : donner f(a) **et** f′(a), pente entière ; pente en fraction ; tangente horizontale (tirés de v1, v3 ;
     v2, v5 ; v4 de `d58208eb`).
5. Interpréter
   - M'entraîner : `3adc9a3f`, `4d09d748`, `1ed32749`.
   - Me tester : que signifie f′(a) = k, contextes tirés au sort, dont une grandeur qui baisse (tiré de v3 de `e9fe1a28`
     et de `4d09d748`) ; `1ed32749` tel quel.
   - v1 et v2 de `e9fe1a28` demandent de dériver : à placer dans l'objectif 18.
6. Dérivable en un nombre
   - M'entraîner : `80e1e017`, `b359cd25`.
   - Me tester, **2 à créer** : sur une courbe, donner le nombre où f n'est pas dérivable ; pour f(x) = k|x − a| + b,
     taux à gauche, taux à droite, conclusion.

**Tangente : validé par David le 2026-12-28.** 10 modèles neufs. Groupe placé après « Calculer une dérivée », car les
objectifs 9, 10 et 11 demandent de dériver.

7. Tracer une tangente
   - M'entraîner : `6b218346`, `dc5d7cb6` (aussi 1re générale : pris tel quel), `edb094bd`.
   - Me tester : pente entière, ni 1 ni −1 ni 0 ; pente en fraction (tirés de v1, v2 de `edb094bd`).
8. Lire l'équation d'une tangente
   - M'entraîner : `ed8444bb`, `f5585668` (aussi 2de : pris tel quel).
   - Me tester, « y = ? » en entier au lieu de m puis p : pente entière ; pente en fraction (tirés de v1, v2 de
     `ed8444bb`).
9. Équation par le calcul
   - M'entraîner : `aeac93b8`, `38eb8fa0`, `f52395d1`, `05387201`, `d1cf9d7c`, `be57bd36`, `382171b6` (niveau
     1re techno seulement, mais déjà dans deux séries du chapitre).
   - Me tester, « y = ? » seul, sans demander f(a) et f′(a) : polynôme (tiré de `05387201`) ; k/x (tiré de v1 de
     `d1cf9d7c`). Le quotient reste dans l'entraînement.
10. Points où la tangente a une pente donnée
    - M'entraîner : `4a51449b` et les deux modèles neufs ci-dessous.
    - Me tester : trinôme, tangente parallèle à une droite donnée (**à créer**) ; degré 3, tangente horizontale, deux
      abscisses (tiré de v3 de `47843e39`).
11. Valeur approchée
    - M'entraîner : `5be4ac71`, `2067f7a4`.
    - Me tester : f(a) et f′(a) donnés (tiré de v1 de `2067f7a4`) ; fonction et point à trouver soi-même : racine,
      inverse ou carré (tiré de v2 à v4).

**Calculer une dérivée : validé par David le 2026-12-28.** 16 modèles neufs. `74d77343`, `1666b8e9`, `8997f7c6`,
`f1440b52`, `685c7096` servent aussi à la Préparation de Terminale : pris tels quels, jamais découpés.

12. Dériver une puissance
    - M'entraîner : `a86442c1`, `c9ef23bd`, `ec941bf5`.
    - Me tester : kxⁿ (tiré de v3 de `74d77343`) ; k/xⁿ (tiré de `ec941bf5`).
13. Dériver une somme
    - M'entraîner : `74d77343`, `1666b8e9`, `9755a856`.
    - Me tester : polynôme de degré 3 (tiré de v2 de `1666b8e9`) ; avec 1/x et √x (tiré de `9755a856`).
14. Dériver un produit
    - M'entraîner : `76eb2ff8`, `8997f7c6`.
    - Me tester : deux polynômes ; affine × √x (tirés de v1, v3 de `8997f7c6`).
15. Dériver un inverse
    - M'entraîner : `886eb8e3`, `0140fdfa`.
    - Me tester, un seul modèle : k/(ax + b) ou k/(ax² + c), même erreur possible (v′ oublié) (tiré de v2, v4 de
      `0140fdfa`).
16. Dériver un quotient
    - M'entraîner : `76eb2ff8`, `f1440b52`.
    - Me tester : affine sur affine (tiré de v1, v2 de `f1440b52`) ; avec du second degré (tiré de v3 à v6).
17. Choisir la formule
    - M'entraîner : `3102789a`, `886eb8e3`, `685c7096`.
    - Me tester, **4 à créer**, mêmes quatre choix partout, plusieurs formes d'expression chacun : somme (dont le piège
      (ax + b)/k), produit, quotient, inverse.
18. Nombre dérivé par la dérivée
    - M'entraîner : `9b89e676` (1re techno seulement, déjà dans deux séries du chapitre), `cda8e0d2`, `e9fe1a28`.
    - Me tester : polynôme (tiré de `cda8e0d2`) ; avec 1/x ou √x (**à créer**) ; vitesse ou coût marginal (tiré de v1, v2
      de `e9fe1a28`).

« Ensemble de dérivabilité » (`d2bca2d8`) reste dans la série de cours : quatre questions fixes, une connaissance.

**Variations : validé par David le 2026-12-28.** 12 modèles neufs.

19. Signe d'une dérivée
    - M'entraîner : `51354292`, `2b382069`.
    - Me tester, f′(x) donnée, tableau de signes à compléter, **3 à créer** : trinôme à deux racines ; signe constant ;
      quotient dont le dénominateur est un carré.
20. Du signe ou de la courbe de f′ aux variations de f
    - M'entraîner : `17f64f63`, `782bf7f8`, `8556b0dd`, `75b2aa08` (dérivée nulle ; aussi Préparation de Terminale).
    - Me tester, **2 à créer** : tableau de signes de f′ donné, flèches à compléter (dont f′ nulle sans changer de
      signe) ; courbe de f′ donnée, écrire où f est croissante.
21. Tableau de variations
    - M'entraîner : `d9b413d1`, `0113c53d` (partagé avec le second degré), `80c43412`, `8f08fca1`.
    - Me tester, f′ jamais donnée : second degré (**à créer**, valeurs différentes du chapitre second degré) ; degré 3
      (tiré de v1 de `8f08fca1`) ; ax + b/x sur ]0 ; +∞[ (**à créer**).
22. Associer les courbes de f et de f′ : aucun modèle existant
    - **2 à créer**, dans les deux paquets : courbe de f donnée, choisir celle de f′ ; l'inverse. Plus `782bf7f8` à
      l'entraînement.
23. Parité
    - M'entraîner : `655d06ff`, `707aa89d` (dans aucune série du chapitre).
    - Me tester : par le calcul, f(−x) puis conclusion (tiré de `655d06ff`) ; sur une courbe (tiré de v1 à v4 de
      `707aa89d`).

**Extremums, inégalités et problèmes : validé par David le 2026-12-28.** 13 modèles neufs (64 en tout).

24. Extremums locaux : entraînement `fafe3bc9`, `10d5dfa8`, `83b1f614`, `47843e39`. Tester : degré 3, maximum **et** minimum
    locaux (v3 de `83b1f614`) ; f′(a) = 0 sans extremum (v4 de `47843e39`, plusieurs formes).
25. Maximum et minimum sur un intervalle : entraînement `c404a5ac`, `f900ea05`, `8f08fca1`, `61c4a8ed`. Tester : deux racines
    de f′ dans l'intervalle (v2 de `8f08fca1`, f′ non donnée) ; une racine hors de l'intervalle (v3).
26. Exprimer la grandeur : seule v1 de `b7b0c27b` le fait. Tester et entraîner : aire (tiré de v1), volume, bénéfice
    (**à créer**).
27. Optimisation : entraînement `b7b0c27b`, `403e409a`, `0b4f2f83`. Tester : fonction donnée, sans sa dérivée ; situation
    complète, fonction à trouver.
28. Inégalité : entraînement `4a1eb1ac`. ⚠️ v2 de `3fa3af6c` utilise eˣ, vu plus tard : ne pas prendre ce modèle, en tirer
    v1 (degré 3) et v3 (a²/x) dans les deux paquets.
29. Position relative : entraînement `807a99ce`, `1e097d3d`. Tester : différence du second degré (v1) ; du degré 3.

## Écarts à la liste validée (étape 3, 2026-12-28)

- **O19b** (signe constant) : le signe se **choisit** parmi quatre phrases au lieu de se compléter. Un tableau à compléter d'une
  seule case dirait déjà que le signe ne change pas.
- **O20a** : les variations se **choisissent** parmi quatre phrases, les mêmes partout (un tableau dans une
  proposition est coupé à droite sur un téléphone). Le tableau à compléter ne sait pas
  placer deux flèches de même sens de part et d'autre d'un zéro sans changement de signe.
- **O24b** : une variation avec un vrai extremum en plus des deux sans extremum, sinon la réponse serait toujours la même.
- Défaut relevé en chemin : V432 (`3fa3af6c`, exponentielle avant son chapitre).
