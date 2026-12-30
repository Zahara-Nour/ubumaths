---
title: Objectifs de « Résoudre f(x) = k sans formule » (Tle complémentaires)
date: 2026-12-30
status: étape 3, 27 brouillons rangés en prod, à relire par David
---

# Objectifs du chapitre « Résoudre f(x) = k sans formule : continuité et variations » (Tle complémentaires)

## Reprendre ici

- **État** : liste (30 objectifs) et paquets validés ; 27 modèles neufs en prod, en brouillon, rangés et tagués (migration
  `20261230154736` appliquée et vérifiée en base ; #4901 et #4904 mergées).
- **Prochaine action** : après la relecture, corriger si besoin, puis simuler `publier-lot.ts` et donner la commande à David ;
  ensuite étape 4 (`scripts/objectifs/chapitres/T_COMP-continuite.json`).
- **En attente de David** : relire les 27 modèles (aucun autre brouillon mêlé, relevé du 2026-12-30) :
  - `https://www.chiph.re/dev/modeles?statut=draft&noeud=T_COMP~e6e7e3e3-bf3c-482c-8e47-275a639b9bfe` (Limites de fonctions, 3)
  - `https://www.chiph.re/dev/modeles?statut=draft&noeud=T_COMP~ea762fa7-0f08-4ac2-a885-e328dd3d2da1` (Fonction exponentielle, 2)
  - `https://www.chiph.re/dev/modeles?statut=draft&noeud=T_COMP~ccfd8ed9-1edf-411b-a540-f41afd66103a` (Dérivation, 10)
  - `https://www.chiph.re/dev/modeles?statut=draft&noeud=T_COMP~acb6a17e-fce8-4647-86bc-972dfdad0c8f` (Généralités sur les fonctions, 6)
  - `https://www.chiph.re/dev/modeles?statut=draft&noeud=T_COMP~923c4069-8aaf-4b21-addf-74599b601bdc` (Continuité, 6)
- **Pas revu à l'écran** : les textes raccourcis après l'essai (O6b, O11a, O13a/b, O16d, O27a-c) ; largeur remesurée seulement.
- **Pièges** : les fonctions avec ln viennent après ce chapitre (`04f3fc54` et `2491dd75` en ont une variation chacun).
- **Worktree** : `ubumaths-wt-objectifs-tcomp-continuite-fichier`, branche `feat/objectifs-tcomp-continuite-fichier`.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).
Chapitre voisin de Tle spé : [objectifs-tspe-continuite](../archive/wip/objectifs-tspe-continuite-progress.md).

## Relevé en prod (2026-12-30)

- Un seul modèle de chapitre : `d6391a1e-2620-49c9-8f44-c81f635d71cd`, en brouillon, aucune classe liée, aucun document,
  aucun objectif, section « Les exercices » présente.
- 38 séries, en trois parties (limites ; continuité et valeurs intermédiaires ; dérivées et exponentielle).
- 30 points du programme : 26 attendus, 4 approfondissements.
- BO : approche intuitive de la continuité et des limites ; composition et comparaison des limites « en contexte » ;
  réciproque sans développement théorique, illustrée par carré, racine carrée, exponentielle, logarithme.

## Étape 1 : la liste (validée par David le 2026-12-30, telle quelle)

**Trouver une limite et l'interpréter**

1. Lire les limites d'une fonction sur sa courbe
2. Trouver l'équation d'une asymptote à partir d'une limite
3. Trouver la limite d'une fonction de référence
4. Trouver la limite d'une somme, d'un produit ou d'un quotient de fonctions
5. Trouver la limite d'une fonction en un nombre où le dénominateur s'annule
6. Interpréter une limite dans une situation concrète

**Calculer avec l'exponentielle**

7. Écrire une expression sous la forme d'une seule exponentielle
8. Développer ou factoriser une expression qui contient des exponentielles
9. Résoudre une équation qui contient des exponentielles
10. Résoudre une inéquation qui contient des exponentielles

**Dériver une fonction composée**

11. Dériver une fonction de la forme f(ax + b)
12. Dériver l'exponentielle d'une fonction
13. Dériver le carré d'une fonction
14. Dériver un produit ou un quotient qui contient une fonction composée
15. Choisir la formule adaptée pour dériver une fonction

**Étudier une fonction**

16. Étudier le signe d'une dérivée
17. Dresser le tableau de variations d'une fonction
18. Dresser le tableau de variations complet d'une fonction, limites comprises
19. Trouver le maximum ou le minimum d'une grandeur dans une situation concrète

**Compter les solutions d'une équation f(x) = k**

20. Repérer sur une courbe les nombres où une fonction n'est pas continue
21. Résoudre un problème à l'aide de l'allure d'une courbe de référence
22. Dire si une équation a forcément une solution dans un intervalle
23. Trouver le nombre de solutions d'une équation dans un tableau de variations
24. Trouver le nombre de solutions d'une équation en étudiant une fonction

**Approcher une solution et s'en servir**

25. Encadrer la solution d'une équation à l'aide d'un tableau de valeurs
26. Trouver l'arrondi de la solution d'une équation
27. Résoudre une inéquation f(x) ⩽ k à l'aide d'un tableau de variations
28. Trouver à quel moment une grandeur atteint un seuil dans une situation concrète

**Utiliser une fonction réciproque**

29. Calculer l'image d'un nombre par une fonction réciproque
30. Reconnaître ou tracer la courbe d'une fonction réciproque

### Points du programme

| Objectifs  | Points (TCOMP-)                 |
| ---------- | ------------------------------- |
| 1, 2       | 333, 219                        |
| 3          | 221, 334, 335, 336, 337         |
| 4, 5       | 230                             |
| 6          | 378                             |
| 7, 8       | 379                             |
| 9, 10      | 237, 344                        |
| 11, 12, 13 | 341, 228, 343                   |
| 14, 15     | 229                             |
| 16 à 19    | 231                             |
| 20         | 220                             |
| 21         | 232 (sans ln, chapitre d'après) |
| 22 à 24    | 222, 339, 233                   |
| 25, 26, 28 | 235                             |
| 27         | 234                             |
| 29, 30     | 223, 340                        |

Tous les attendus sont couverts. Approfondissements, donc jamais objectifs : 347 (démonstration de la dérivée de exp u),
243 (balayage), 348 (dichotomie), 349 (Newton).

## Étape 2 : les deux paquets

(vN = variation N)

**Trouver une limite et l'interpréter : validé par David le 2026-12-30.** 1 modèle à créer. Les modèles « cas N » viennent des
objectifs de Tle spé, niveau Tle spé seulement : repris tels quels. `072cd561` n'est pas pris (`\substack` affiché en rouge).

1. Lire les limites sur une courbe
   - M'entraîner : `1b97da49`, `5ab2aee2`, `f3bd4b2d`.
   - Me tester : `f3f82227` (en −∞ et en +∞), `f3bd4b2d` (à gauche et à droite d'un nombre).
2. Équation d'une asymptote à partir d'une limite
   - M'entraîner : `a4d8dc52`, `8abfd66e` (vrai ou faux).
   - Me tester : `8fef86f8` (limite finie en l'infini), `202787b4` (limite infinie en un nombre), `76f3beac` (y a-t-il une
     asymptote, et laquelle).
3. Fonction de référence
   - M'entraîner : `6d611634`, `ca158850`, `24b93988`, `07dc200e`, `039c778c`, `76e1ecb5`.
   - Me tester : `2b2a1562` (k xⁿ), `2ba902c5` (k / xⁿ), `051f9763` (k eˣ).
4. Somme, produit, quotient, sans forme indéterminée
   - M'entraîner : `806c10f4`, `07bce646`, `1b56ba63` (choisir la démarche).
   - Me tester : `60c5e35d` (somme), `e4ee0a9e` (produit), `bb086b59` (quotient).
5. Nombre où le dénominateur s'annule
   - M'entraîner : `04ec9518`.
   - Me tester : `a3f90815` (affine), `42f28e5c` (au carré), `8117206f` (numérateur qui dépend de x).
6. Interpréter une limite
   - M'entraîner : `c7aa6bcf`, `2264c9b4`, `d5dc0cd2`.
   - Me tester : `8c483ac4` (grandeur qui se stabilise, exponentielle) ; **à créer** : quotient (coût moyen a + b/x, dilution
     a/(x + b)), sans forme indéterminée. `36f62529` (Tle spé) n'est pas pris : ses v3 et v4 en demandent une.

**Calculer avec l'exponentielle : validé par David le 2026-12-30.** 2 modèles à créer. Les « cas N » viennent des objectifs de 1re spé, niveau
1re spé seulement.

7. Une seule exponentielle
   - M'entraîner : `a2b4c1dc`, `e6b429b4`, `6137a555`, `bd45ed7f`, `05b7d9fe`, `a4272b10`.
   - Me tester : `61802d4f` (produit), `7185ed6f` (quotient), `9c7f5c0c` (puissance, inverse).
8. Développer ou factoriser
   - M'entraîner : `1bad8cdb`, `a540eb67`, `52263566`, `4aa1e48c`, `9dfb7859`, `560effd0`.
   - Me tester : `7173d4eb` (développer un produit), `c2a0465d` (développer un carré), `bb542f66` (factoriser, même
     exponentielle), `3da27026` (factoriser, exposants différents).
9. Équation
   - M'entraîner : `6fe11613`, `7179a3b5`, `e572933c`, `9a4592bf`, `a90f018e`, `37d08368`, `02a19b5b` (étapes).
   - Me tester : `8e1dc5b2` (eᵘ = eᵛ), `8f80ad89` (1, e, 1/e), `83227a2e` (parfois sans solution), `5d63e503` (produit nul) ;
     **à créer** : regrouper avant de résoudre, produit, quotient ou puissance (tiré de `37d08368`).
10. Inéquation
    - M'entraîner : `6a5e58da`, `d73d7929`, `b72f757b`, `038b23bb`, `02a19b5b`.
    - Me tester : `eddda353` (eᵘ et eᵛ), `446314a5` (1, e, 1/e), `6868caaa` (toujours ou jamais vraie) ; **à créer** :
      regrouper avant de résoudre (tiré de `038b23bb`).

**Dériver une fonction composée : validé par David le 2026-12-30.** 8 modèles à créer. Le programme ne demande que f(ax + b), eᵘ et
u² : `d6f12662`, `7dd11c4a` et les quatre « Choisir la formule… » de Tle spé (√u, uⁿ) ne sont pas pris. `9eec2c3e` a une variation avec
ln (v4) : pas pris.

11. f(ax + b)
    - M'entraîner : `8b599a53`.
    - Me tester, à créer : puissance (ax + b)ⁿ ; racine carrée ou inverse de ax + b.
12. Exponentielle d'une fonction
    - M'entraîner : `fda3dc0b`, `48a87e2f` (vrai ou faux).
    - Me tester : `fd7a0b0f`.
13. Carré d'une fonction
    - M'entraîner : `48a87e2f`, et les deux modèles neufs.
    - Me tester, à créer : u polynôme ; u avec une exponentielle.
14. Produit ou quotient
    - M'entraîner : `2f0add65`.
    - Me tester : `6712f5a5` (produit avec exponentielle), `0bd46999` (produit avec (ax + b)ⁿ), `14b9595c` (quotient).
15. Choisir la formule
    - M'entraîner : `1da5e8f9`.
    - Me tester, à créer, mêmes choix partout (f(ax + b), eᵘ, u², produit, quotient) : f(ax + b) ; eᵘ ; u² ; produit ou
      quotient. Éviter (ax + b)² et e^(ax + b) : deux formules y conviennent.

**Étudier une fonction : validé par David le 2026-12-30.** 4 modèles à créer. Les croissances comparées et les formes indéterminées ne sont pas au
programme de complémentaires : les tableaux « limites comprises » de Tle spé qui en demandent une ne sont pas pris (`69167da1`,
`efe56aa3`, `5ed0aeb0`, `c45fa77c`, `498800dc`), ni ceux qui dérivent √u (`aa458e18`, `1a82084b`).

16. Signe d'une dérivée (f′ donnée)
    - M'entraîner : `51354292`, `2b382069`, `6fc3554f`, `9a04eb9f`.
    - Me tester : `ccff1e00` (trinôme à deux racines), `49f7c1d6` (signe constant), `1dd00fef` (quotient) ; **à créer** : f′ avec
      une exponentielle.
17. Tableau de variations
    - M'entraîner : `d9b413d1` et `7697d86b` (étapes), `f61ddbbb`, et le modèle neuf.
    - Me tester : `8a700a3a` (degré 3), `4b6db4c8` ((ax + b)e^(kx)), `ea047286` (somme avec eˣ) ; **à créer** : fonction composée
      (eᵘ ou u²).
18. Tableau complet, limites comprises, sans forme indéterminée
    - M'entraîner : `ba9f0b21`, `25d74d48`, et les deux modèles neufs.
    - Me tester : `b7f9767f` (quotient avec exponentielle) ; **à créer** : fonction avec une valeur interdite, b + k/(x − a) ;
      exponentielle d'une fonction, c + k e^(−(x − a)²).
19. Maximum ou minimum dans une situation concrète
    - M'entraîner : `b7b0c27b`, `403e409a`, `5024fa0e` (pas à pas).
    - Me tester : `56ef4e61` (polynôme), `e3b57437` (grandeur à exprimer soi-même), `5dc2bfdd` (avec une exponentielle).

**Compter les solutions d'une équation f(x) = k : validé par David le 2026-12-30.** 5 modèles à créer. Pas pris : `04f3fc54` (v1 sur ln),
`bb7dc033` (v2 avec un cosinus, hors programme), `b838be78`, `17011b55` et `c696fc1d` (limites avec forme indéterminée), `2491dd75`
(v3 sur ln).

20. Repérer où une fonction n'est pas continue
    - M'entraîner : `10393ff9`, `389a3044`, `33d75cab`.
    - Me tester : `389a3044` (saut et point anguleux), `33d75cab` (point isolé).
21. Allure d'une courbe de référence (carré, cube, inverse, racine carrée, exponentielle ; pas de ln)
    - M'entraîner : les trois modèles neufs.
    - Me tester, à créer : nombre de solutions, comme x² = −3 ou x³ = −5 ; inéquation, comme √x < 4 ou 1/x > 2 ; quelle
      fonction de référence a l'allure décrite dans une situation concrète.
22. Forcément une solution ?
    - M'entraîner : `c10096eb`, `a1795515`, `928de202`, `3207b0f8`, `a476f893`.
    - Me tester : `234bc59e` (k entre les deux valeurs), `6e320486` (k en dehors), `fc26ed91` (f non continue), `2beab36a`
      (strictement monotone).
23. Nombre de solutions dans un tableau
    - M'entraîner : `8f1bf0e5`, `18d38677`, `86a9382a`, et les trois du test.
    - Me tester : `242dfc53` (valeurs seulement), `c656da08` (avec une limite finie), `62bf0980` (k égal à un extremum).
24. Nombre de solutions en étudiant une fonction
    - M'entraîner : `8edbace3`, `f3957863`, `3bc9090d`, et les deux modèles neufs.
    - Me tester : `536f6c2e` (monotone sur un intervalle) ; **à créer** : degré 3 qui change de sens sur [a ; b] ; fonction avec
      exponentielle sur ℝ, limites sans forme indéterminée, comme eˣ + 2x.

**Approcher une solution et s'en servir : validé par David le 2026-12-30.** 3 modèles à créer.

25. Encadrer avec un tableau de valeurs
    - M'entraîner : `d3ae0f61`, `d5252b76`, `2874ad8b`.
    - Me tester : `2e92998f` (croissante), `746d59ff` (décroissante), `ea464708` (monte puis descend).
26. Arrondi
    - M'entraîner : `4e5a9b4b`, `b4432132`, `aeabfe87`.
    - Me tester : `b4432132` (tableau plus fin), `aeabfe87` (signe au milieu).
27. Inéquation f(x) ⩽ k avec un tableau de variations
    - M'entraîner : `ca26b9b6` (étapes), `7defafb9`.
    - Me tester, à créer : fonction monotone ; fonction qui change de sens (intervalle ou réunion) ; inéquation toujours ou
      jamais vraie.
28. Seuil dans une situation concrète
    - M'entraîner : `0c7c7952`, `59e6f468`, `ba930bf5`.
    - Me tester : `59e6f468` (monte ou descend), `ba930bf5` (monte puis descend).

**Utiliser une fonction réciproque : validé par David le 2026-12-30.** 4 modèles à créer, 27 en tout.

29. Image par une fonction réciproque
    - M'entraîner : `b52763c5`, et les deux modèles neufs.
    - Me tester, à créer : f donnée par son expression (affine, carré, exponentielle) ; f donnée par un tableau de valeurs ou
      une courbe.
30. Courbe d'une fonction réciproque
    - M'entraîner : `0e517a6b`, et les deux modèles neufs.
    - Me tester, à créer : reconnaître la courbe parmi trois ; tracer la courbe à partir de celle de f.
