---
title: Objectifs du chapitre « Équations différentielles » (Tle spé)
date: 2026-12-29
status: étape 3, écriture des modèles
---

# Objectifs du chapitre « Trouver une fonction à partir de sa vitesse de variation : les équations différentielles » (Tle spé)

## Reprendre ici

- **État** : 61 modèles publiés en prod ; fichier des 27 objectifs (98 modèles) et retrait de 9 séries validés par David le
  2026-12-29, simulés sans refus.
- **Prochaine action** : PR mergée → David lance `creer-objectifs-chapitre.ts` puis `retirer-series-remplacees.ts`
  (`--fichier scripts/objectifs/chapitres/T_SPE-equa-diff.json --publier`) depuis le dépôt principal à jour ; vérifier en base ;
  étape 6 (aperçu, `objectifs-lots.md`, archivage de ce journal).
- **En attente de David** : ces deux commandes, une fois la PR mergée.
- **Pièges** : beaucoup de modèles servent aussi à la Terminale complémentaire (lot `tcomp-equa-diff`), ne pas les modifier
  sur place ; 15 modèles du chapitre n'ont que le niveau `T_COMP`, le dire en les prenant.
- **Worktree / branche** : `../ubumaths-wt-objectifs-tspe-equa-diff`, `feat/objectifs-tspe-equa-diff-fichier`.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-29)

- Un seul modèle de chapitre pour ce sujet en Tle spé : `31099b4b-89cc-4bb6-af7d-657a3c614333`, en brouillon, aucune classe
  liée, 26 séries, aucun objectif, aucun document, 20 points du programme (18 attendus, 2 approfondissements). `2032997d` est
  celui de la Terminale complémentaire (lot `tcomp-equa-diff`).
- Six sections, dont « Les exercices » (`3bd010c4`). Seule la série de préparation est rangée dans une section.
- Le logarithme et la trigonométrie sont vus avant ce chapitre ; les intégrales viennent après.

## Étape 1 : la liste (validée par David le 2026-12-29, telle quelle, ajouts 25 et 27 compris)

**Trouver une primitive**

1. Vérifier si une fonction est une primitive d'une autre
2. Trouver une primitive d'une fonction à partir d'une autre primitive
3. Trouver les variations d'une primitive de f à partir de la courbe de f
4. Trouver une primitive d'un polynôme
5. Trouver une primitive d'une fonction qui contient 1/x, 1/xⁿ ou 1/√x
6. Trouver une primitive d'une fonction qui contient eˣ, sin x ou cos x
7. Trouver la primitive qui prend une valeur donnée

**Trouver une primitive d'une fonction composée**

8. Choisir la forme à reconnaître pour trouver une primitive
9. Trouver une primitive de la forme u′uⁿ ou u′/u²
10. Trouver une primitive de la forme u′/u ou u′/√u
11. Trouver une primitive de la forme u′eᵘ
12. Trouver une primitive de la forme u′ cos u ou u′ sin u

**Résoudre une équation différentielle**

13. Vérifier si une fonction est solution d'une équation différentielle
14. Résoudre une équation différentielle y′ = f
15. Résoudre une équation différentielle y′ = ay
16. Trouver la solution constante d'une équation différentielle y′ = ay + b
17. Résoudre une équation différentielle y′ = ay + b
18. Trouver la solution de y′ = ay + b qui vérifie une condition initiale

**Résoudre une équation y′ = ay + f**

19. Choisir la démarche pour résoudre une équation différentielle
20. Trouver une solution particulière de y′ = ay + f dont la forme est donnée
21. Trouver toutes les solutions de y′ = ay + f à partir d'une solution particulière
22. Trouver la solution de y′ = ay + f qui vérifie une condition initiale

**Courbes et problèmes**

23. Reconnaître l'allure de la courbe d'une solution de y′ = ay ou de y′ = ay + b
24. Retrouver une équation différentielle à partir de la courbe d'une solution
25. Traduire une situation par une équation différentielle
26. Exprimer en fonction du temps une grandeur qui vérifie une équation différentielle
27. Trouver une durée ou une valeur limite dans une évolution décrite par une équation différentielle

### Points du programme

| Objectifs | Points (TSPE-)     |
| --------- | ------------------ |
| 1, 3      | 462                |
| 2         | 602                |
| 4, 5, 7   | 463, 603, 467      |
| 6, 7      | 604, 605, 606, 467 |
| 8 à 12    | 468                |
| 13        | 461, 464, 466      |
| 14        | 461                |
| 15        | 464                |
| 16        | 469                |
| 17, 18    | 466, 607           |
| 19 à 22   | 470                |
| 23, 24    | 465                |
| 25 à 27   | 464, 466           |

- Attendus sans objectif : 471 (deux primitives diffèrent d'une constante) et 472 (résolution de y′ = ay), deux
  démonstrations ; les séries « Démonstrations » restent.
- Approfondissements, donc jamais objectifs : 473 (équation logistique, autres équations) et 474 (méthode d'Euler). Les séries
  « Algorithmes » et « Pour aller plus loin » restent.
- L'existence des primitives d'une fonction continue est admise : question de cours, sans objectif.
- 25 et 27 sont des ajouts : aucun point ne les demande, mais le programme lie ces équations à la modélisation. Le chapitre n'a
  qu'un modèle de problème (`2595443d`, niveau Tle complémentaires).
- 23 et 24 vont un peu au-delà de 465, qui ne cite que y′ = ay ; un modèle publié (`624bf511`) traite déjà y′ = ay + b.

## Étape 2 : les deux paquets

(vN = variation N, à partir de v0.) Un objectif prend un modèle **entier**.

**Trouver une primitive : validé par David le 2026-12-29.** 16 modèles à créer.

1. Vérifier si une fonction est une primitive d'une autre
   - M'entraîner : `4329e837` (réponse oui ou non).
   - Me tester, à créer, quatre fonctions F proposées dont une seule convient : F est un produit, comme (2x − 1)eˣ ; F est une
     composée, comme ln(x² + 3), où l'erreur est d'oublier u′.
2. Trouver une primitive à partir d'une autre
   - M'entraîner : `3dbc5a7b`.
   - Me tester, à créer : F donnée, que l'élève ne saurait pas trouver seul, comme (x − 1)eˣ, et G(a) = b ; donner G(x).
3. Variations d'une primitive à partir de la courbe de f
   - M'entraîner : `e6f2aed3` (sa v1 demande la convexité de F) ; et le modèle neuf « signe constant ».
   - Me tester, à créer : f change de signe ; f garde un signe constant mais change de sens (l'erreur : lire les variations de f).
4. Primitive d'un polynôme
   - M'entraîner : `fe25be0a` ; et le modèle neuf « produit ».
   - Me tester, à créer : somme de termes (tiré de v5) ; produit à développer d'abord, comme (x + 1)(2x − 3).
5. 1/x, 1/xⁿ ou 1/√x
   - M'entraîner : `d0930e8c`, `9f47bf89`, `10c6d48e` ; et les modèles neufs « 1/xⁿ » et « quotient ».
   - Me tester, à créer, chacun dans une somme : a/x ; a/xⁿ avec n ≥ 2 ; a/√x ; quotient à séparer, comme (x² + 3)/x.
6. eˣ, sin x ou cos x
   - M'entraîner : `b46ed512`, `31789847`, `e002fdd3`, `23402520`.
   - Me tester, à créer : a eˣ + bx + c ; a cos x + b sin x (les signes).
7. La primitive qui prend une valeur donnée
   - M'entraîner : `fe25be0a`, `d0930e8c`, `23402520`.
   - Me tester, à créer : polynôme, condition ailleurs qu'en 0 (tiré de v1 de `fe25be0a`) ; avec ln x, 1/x² ou 1/√x,
     condition en 1 ; avec eˣ ou cos x, condition en 0 (l'erreur : e⁰ ou cos 0 pris égal à 0).

Tous les modèles repris ont le niveau Tle spé. `4329e837`, `3dbc5a7b`, `fe25be0a`, `d0930e8c`, `9f47bf89`, `10c6d48e` et `b46ed512`
servent aussi à des séries de Tle complémentaires : repris tels quels. Pour 4 à 6, toute primitive juste est acceptée, quelle
que soit la constante (`answerKind: primitive`). `d0930e8c` contient aussi eˣ (v1, v5).

**Trouver une primitive d'une fonction composée : validé par David le 2026-12-29.** 10 modèles à créer, 26 en tout.

8. Choisir la forme à reconnaître
   - M'entraîner : `118082b2`.
   - Me tester, à créer, même consigne et mêmes six choix partout (u′uⁿ, u′/u, u′/u², u′/√u, u′eᵘ, u′ cos u) : f est un quotient
     (u′/u, u′/u² ou u′/√u) ; f est un produit (u′uⁿ, u′eᵘ ou u′ cos u).
9. u′uⁿ ou u′/u²
   - M'entraîner : `5439aae4`, `0cbbbe91`, `e332140f`.
   - Me tester, à créer : u′uⁿ, facteur à ajuster, comme x(x² + 1)³ ou (2x − 1)⁴ ; u′/u², comme 3/(2x + 1)² (le signe).
10. u′/u ou u′/√u
    - M'entraîner : `11eac96b`, `194a7c10` ; et le modèle neuf « u′/√u » (aucun modèle publié ne le couvre).
    - Me tester, à créer : u′/u, facteur à ajuster, comme x/(x² + 3) ou eˣ/(eˣ + 2) ; u′/√u, comme x/√(x² + 1).
11. u′eᵘ
    - M'entraîner : `f01270c2`, `2d480f3d`.
    - Me tester, à créer : exponentielle d'une fonction affine, comme e^(3x − 1) ; u non affine, facteur à ajuster, comme
      xe^(−x²).
12. u′ cos u ou u′ sin u
    - M'entraîner : `264b9c11`, `e332140f`.
    - Me tester, à créer : cos(ax + b) ou sin(ax + b) ; u non affine, comme x sin(x²).

Pour 9 à 12, toute primitive juste est acceptée. Écarté : `9a165e2a`, dont la v3 dit que (x + 1)² n'a aucune forme à reconnaître :
juste en Tle complémentaires, faux en Tle spé (c'est u′u²). `e332140f` mêle les formes de 9 et de 12 (sa v2 est x cos(x²)) : il
sert à l'entraînement des deux. Partagés avec la Tle complémentaires, repris tels quels : `5439aae4`, `0cbbbe91`, `11eac96b`,
`194a7c10`, `f01270c2`, `2d480f3d`.

**Résoudre une équation différentielle : validé par David le 2026-12-29**, reprise des modèles de Tle complémentaires comprise. 13 modèles à créer, 39 en tout.

13. Vérifier si une fonction est solution
    - M'entraîner : `efb12f4b`, `233f68c0`.
    - Me tester, à créer, quatre fonctions proposées dont une seule convient : équation y′ = ay + b ; équation dont le second
      membre contient x, comme y′ = y + eˣ, avec des produits à dériver, comme (x + 2)eˣ.
14. Résoudre y′ = f
    - M'entraîner : `b822359e` ; et le modèle neuf « y′ à isoler ».
    - Me tester, à créer, toutes les solutions, avec la constante C : y′ = f (l'erreur : oublier C) ; y′ à isoler d'abord, comme
      2y′ − 6x = 4.
15. Résoudre y′ = ay
    - M'entraîner : `25638771`, `968f4295`.
    - Me tester, à créer : toutes les solutions de y′ = ay ; y′ à isoler, comme 2y′ + 3y = 0 ; la solution telle que f(0) = k.
16. Solution constante de y′ = ay + b
    - M'entraîner : `32bb4b83`.
    - Me tester, à créer : y′ = ay + b (tiré de v0) ; y′ à isoler (tiré de v1, v2).
17. Résoudre y′ = ay + b
    - M'entraîner : `c79a1c43`, `2a1413ff`.
    - Me tester, à créer, toutes les solutions : y′ = ay + b (tiré de v3, v4 de `2a1413ff`) ; y′ à isoler, comme y′ + 3y = 6.
18. Solution de y′ = ay + b avec une condition initiale
    - M'entraîner : `91ec014d`, `2a1413ff`.
    - Me tester, à créer : condition en 0 (l'erreur : C = f(0)) ; condition ailleurs qu'en 0, comme f(1) = 5.

Niveaux : `233f68c0`, `25638771` et `91ec014d` n'ont que le niveau Tle complémentaires (déjà dans des séries du chapitre).
`efb12f4b`, `968f4295`, `32bb4b83`, `c79a1c43` et `2a1413ff` ont les deux niveaux. Tous repris tels quels. La condition initiale
pour y′ = ay est dans l'objectif 15, car le titre de 18 ne parle que de y′ = ay + b.

**Résoudre une équation y′ = ay + f : validé par David le 2026-12-29**, reprise de `325e984a` comprise. 11 modèles à créer, 50 en tout.

19. Choisir la démarche
    - M'entraîner : `325e984a`, `7e2d43f5`.
    - Me tester, **4 à créer**, mêmes quatre choix partout (chercher une primitive ; écrire directement Ceᵃˣ ; chercher la solution
      constante et ajouter Ceᵃˣ ; partir d'une solution particulière non constante et ajouter Ceᵃˣ), y′ parfois à isoler :
      équation y′ = f ; y′ = ay ; y′ = ay + b ; y′ = ay + f.
20. Solution particulière de forme donnée
    - M'entraîner : `87a4e46a`.
    - Me tester, à créer : g(x) = px + q (tiré de v0) ; g(x) = Aeᵏˣ (tiré de v1) ; g(x) = αxeᵃˣ (tiré de v2).
21. Toutes les solutions à partir d'une solution particulière
    - M'entraîner : `b562ee4f`, `7e2d43f5`.
    - Me tester, à créer, g donnée : y′ = ay + f (l'erreur : oublier g, ou la multiplier par C) ; y′ à isoler, comme
      y′ + 2y = 4x.
22. Solution de y′ = ay + f avec une condition initiale
    - M'entraîner : `e02fb162`, `7e2d43f5`.
    - Me tester, à créer, g donnée : condition en 0, avec g(0) non nul (l'erreur : C = h(0)) ; condition ailleurs qu'en 0.

Niveaux : `325e984a` n'a que le niveau Tle complémentaires (déjà dans une série du chapitre) ; il ne parle pas de y′ = ay + f et
compte « isoler y′ » comme une démarche, ce que « Me tester » ne fait pas. Les autres n'ont que la Tle spé. Tous repris tels quels.
`7e2d43f5` va des étapes à la conclusion : il sert à l'entraînement de 19, 21 et 22.

**Courbes et problèmes : validé par David le 2026-12-29**, reprise de `2595443d` comprise. 11 modèles à créer, 61 en tout.

23. Reconnaître l'allure de la courbe d'une solution
    - M'entraîner : `16974687`, `624bf511`.
    - Me tester, à créer, équation et f(0) donnés, quatre courbes proposées : y′ = ay ; y′ = ay + b.
24. Retrouver une équation à partir de la courbe d'une solution
    - M'entraîner : `16974687`, `624bf511`.
    - Me tester, à créer, quatre équations proposées : y′ = ay, courbe et tangente en 0 données (a = f′(0)/f(0)) ; y′ = ay + b,
      asymptote horizontale à lire.
25. Traduire une situation par une équation (aucun modèle publié)
    - M'entraîner : les trois modèles neufs de « Me tester », avec le coup de pouce.
    - Me tester, à créer, compléter y′ = … : vitesse proportionnelle à la quantité (le signe) ; proportionnelle à l'écart avec une
      valeur fixe, comme un café qui refroidit ; apport constant et perte proportionnelle, comme une perfusion.
26. Exprimer une grandeur en fonction du temps
    - M'entraîner : `2595443d`.
    - Me tester, à créer, équation et valeur initiale données : y′ = ay ; y′ = ay + b.
27. Durée ou valeur limite
    - M'entraîner : `2595443d` (valeur limite) ; et le modèle neuf « durée » (aucun modèle du chapitre ne le couvre).
    - Me tester, à créer, équation et valeur initiale données : durée pour atteindre un seuil, arrondie ; valeur limite.

Niveaux : `2595443d` n'a que le niveau Tle complémentaires (déjà dans une série du chapitre) ; `16974687` et `624bf511` ont les
deux. Tous repris tels quels.

## Étape 5 : séries retirées (validé par David le 2026-12-29)

Rattachées à ce seul chapitre ; aucune évaluation, aucun devoir, aucun jeu ne les utilise. Tous leurs modèles sont dans au
moins un objectif et dans un Bilan. Restent 17 séries.

- Notion de primitive · Applications : `8b858e30`
- Primitives des fonctions de référence · Applications : `78169155`
- Forme (v′∘u)×u′ · Applications : `21af0551`
- Notion de solution · Applications : `5c430ec2`
- y′ = ay · Applications : `0e77542e`
- y′ = ay + b · Applications : `682a9b2c`
- y′ = ay + f · Applications : `8a14588b`
- Allure des courbes · Applications : `b0d49b9f`
- Modéliser une évolution · Problèmes : `615a5669`
