---
title: Objectifs du chapitre « Convexité » (Tle spé)
date: 2026-12-28
status: étape 3, les 54 modèles sont en brouillon en prod, rangés, à relire par David
---

# Objectifs du chapitre « Décrire la courbure d'une courbe : la convexité » (Tle spé)

## Reprendre ici

- **État** : liste (23 objectifs) et paquets validés par David le 2026-12-28. Les 54 modèles neufs sont en prod, en
  brouillon et rangés (#4781, #4785, migration `20261228141420` appliquée et vérifiée). Rien de publié.
- **En attente de David** : la relecture des 54 brouillons, par quatre adresses (32 + 13 + 6 + 3) :
  - [Convexité](https://www.chiph.re/dev/modeles?statut=draft&noeud=T_SPE~64989d55-dbb7-49e7-ba4a-38211c6395f0) ;
  - [Fonctions composées](https://www.chiph.re/dev/modeles?statut=draft&noeud=T_SPE~42dffc12-7fcf-47ff-9ddf-c027ecdcf6cb) ;
  - [Variations](https://www.chiph.re/dev/modeles?statut=draft&noeud=T_SPE~2e77d4d9-646d-495e-b379-b662f7947a4f) ;
  - [Limites](https://www.chiph.re/dev/modeles?statut=draft&noeud=T_SPE~e6e7e3e3-bf3c-482c-8e47-275a639b9bfe).
- **Prochaine action** : lire ses verdicts (`question_template_reviews`), corriger, simuler `publier-lot.ts`, qu'il
  lance ; puis étape 4 (fichier des objectifs) et étape 5 (séries en double).
- **Pièges** : le logarithme, sinus et cosinus arrivent plus tard dans l'année ; beaucoup de modèles servent aussi à la
  Terminale complémentaire, ne pas les modifier sur place.
- **Worktree** : aucun (retiré au merge) ; en rouvrir un depuis `origin/main`.

## Étape 3 : ce qui a été contrôlé (2026-12-28)

- Un modèle se corrige dans le générateur (`docs/wip/questions/objectifs-tspe-convexite/gN.py`), jamais dans le JSON.
- `specs.sh` : 54 modèles verts, 40 tirages par variation. `formules.mjs` : 0 problème, indices et messages d'erreur
  compris (relevés par `instances.ts`).
- Écran (format iPhone, Safari) : chaque variation des 54 modèles vue sur un tirage, énoncé, réponse et correction
  (`ecran.ts`). `largeur.ts` : aucune correction ne dépasse, sur 8 tirages par modèle (12 pour `graphique`).
- Corrigé à cette occasion : fractions non réduites dans les réponses d'O21c et O22b, égalités trop longues pour un
  téléphone dans les corrections d'O4a, O4b, O7b, O8a, O9b, O11c et O11d.
- Saisie jouée sur un seul modèle (O22b, une réponse juste, une fausse) ; les coups de pouce n'ont pas été vus à l'écran.

## Relevé en prod (2026-12-28)

- Un seul modèle de chapitre pour ce sujet en Tle spé : `05e90f1f-0310-4b18-b275-d3c76b8078ed`, en brouillon, aucune
  classe liée, 21 séries, 25 points du programme (22 attendus, 3 approfondissements). `303246f0`, de même titre, est
  celui de la Terminale complémentaire (lot `tcomp-convexite`).
- `74d73d4e` (fonction auxiliaire) : sa v1 demande ln a, alors que le logarithme vient deux chapitres plus loin.
  À régler à l'étape 2.

## Étape 1 : la liste (validée par David le 2026-12-28, telle quelle)

**Composer et dériver**

1. Calculer l'expression d'une fonction composée
2. Écrire une fonction comme la composée de deux fonctions
3. Dériver une fonction composée : puissance, exponentielle ou racine carrée
4. Dériver un produit ou un quotient qui contient une fonction composée
5. Choisir la formule adaptée pour dériver une fonction
6. Trouver l'équation d'une tangente à la courbe d'une fonction composée

**Étudier une fonction**

7. Étudier le signe de la dérivée d'une fonction composée
8. Dresser le tableau de variations d'une fonction composée
9. Dresser le tableau de variations complet d'une fonction composée, limites comprises
10. Trouver le signe d'une dérivée à l'aide d'une fonction auxiliaire

**Étudier la convexité par le calcul**

11. Calculer une dérivée seconde
12. Trouver où une fonction est convexe ou concave à partir des variations de f′ ou du signe de f″
13. Étudier la convexité d'une fonction à partir de son expression
14. Trouver les points d'inflexion d'une courbe par le calcul

**Lire la convexité sur un graphique**

15. Lire sur la courbe de f où f est convexe ou concave, et ses points d'inflexion
16. Lire sur la courbe de f′ où f est convexe ou concave, et ses points d'inflexion
17. Lire sur la courbe de f″ où f est convexe ou concave, et ses points d'inflexion
18. Lire sur la courbe de f le signe de f′(a) et celui de f″(a)
19. Reconnaître l'allure d'une courbe à partir du tableau de f, de f′ ou de f″

**Inégalités et problèmes**

20. Dire où une courbe est au-dessus ou en dessous d'une tangente ou d'une sécante
21. Établir une inégalité à l'aide d'une tangente
22. Établir une inégalité à l'aide d'une sécante
23. Interpréter la convexité ou un point d'inflexion dans une situation concrète

### Points du programme

| Objectifs | Points (TSPE-) |
| --------- | -------------- |
| 1, 2      | 407            |
| 3 à 6     | 408, 413, 414  |
| 7, 8, 10  | 416            |
| 9         | 415, 416       |
| 11        | 409            |
| 12, 13    | 585, 586, 420  |
| 14        | 412, 420       |
| 15, 18    | 419, 587       |
| 16        | 588, 589       |
| 17        | 590, 591       |
| 19        | 418            |
| 20        | 410, 411       |
| 21, 22    | 417            |
| 23        | 420            |

- Attendu sans objectif : 421 (démonstration « si f″ est positive, la courbe est au-dessus de ses tangentes »). La série
  « Démonstrations » reste.
- 418 dit « esquisser l'allure » : l'objectif 19 dit « reconnaître », ce que la réponse peut montrer.
- Approfondissements, donc jamais objectifs : 422 (courbe de Lorenz), 423 (dérivée n-ième), 424 (inégalité
  arithmético-géométrique). La série « Pour aller plus loin » reste.
- Composées avec ln, sin ou cos : laissées aux chapitres « logarithme » et « trigonométrie ».

## Étape 2 : les deux paquets

(vN = variation N.) Un objectif prend un modèle **entier**, jamais une partie de ses variations : un modèle dont une
variation contient ln, sin ou cos ne peut donc servir ici. Écartés pour cela : `bc1807a1` (v3), `50feeefd` (v2, v3, v8,
v9), `f52b93c4` (v3, v4), `9eec2c3e` (v4).

**Composer et dériver : validé par David le 2026-12-28**, reprise des modèles d'un autre niveau comprise. 13 modèles à créer.

1. Calculer l'expression d'une fonction composée
   - M'entraîner, à créer : calculer (v∘u)(k) ou (u∘v)(k) (tiré de v1, v2 de `bc1807a1`) ; et le modèle neuf de « Me tester ».
   - Me tester, à créer : donner (v∘u)(x) **et** (u∘v)(x), avec une fonction affine et un carré, un cube ou une exponentielle.
2. Écrire une fonction comme la composée de deux fonctions
   - M'entraîner : `958cc990` (trois questions fixes).
   - Me tester, à créer : même question, nombres variables, quatre couples u et v proposés dont un seul convient.
3. Dériver une fonction composée
   - M'entraîner : `8b599a53`, `48a87e2f`, `fda3dc0b`.
   - Me tester, à créer : puissance (tiré de v2, v5 de `f52b93c4`) ; exponentielle (tiré de v1, v6 de `50feeefd`) ; racine
     carrée (tiré de v1, v6 de `f52b93c4`).
4. Dériver un produit ou un quotient qui contient une fonction composée
   - M'entraîner : `2f0add65`.
   - Me tester, à créer : produit avec une exponentielle ; produit avec une puissance ; quotient.
5. Choisir la formule adaptée pour dériver
   - M'entraîner : `e2d6f4c3`, `1da5e8f9`.
   - Me tester, **4 à créer**, mêmes quatre choix partout, plusieurs formes d'expression chacun : somme, produit, quotient,
     composée.
6. Tangente à la courbe d'une fonction composée
   - M'entraîner et me tester : `da157de6` tel quel (puissance, exponentielle, racine carrée), sans indice pour « Me tester ».

Niveaux : `48a87e2f`, `fda3dc0b` et `1da5e8f9` n'ont que le niveau Tle complémentaires (`48a87e2f` est déjà dans deux séries
du chapitre) ; `2f0add65` n'a que la 1re spé (déjà dans une « Préparation » de Tle spé). `8b599a53` sert aussi à des séries de
Tle complémentaires. Tous repris tels quels.

**Étudier une fonction : validé par David le 2026-12-28**, reprise des modèles d'un autre niveau comprise. 9 modèles à créer, 22 en tout. `74d73d4e` écarté : sa v1 demande ln a.

7. Signe de la dérivée d'une fonction composée
   - M'entraîner : `04493ccf`, `9a04eb9f`.
   - Me tester, à créer, f donnée, tableau de signes de f′(x) à compléter : le signe ne dépend que de u′(x) (exponentielle,
     racine carrée) ; il dépend aussi de u(x) (puissance paire d'une fonction qui s'annule).
8. Tableau de variations d'une fonction composée
   - M'entraîner : `1a82084b`, `f61ddbbb`.
   - Me tester : `1a82084b` tel quel, sans indice ; à créer : produit (ax + b)e^(kx).
9. Tableau complet, limites comprises
   - M'entraîner : `ba9f0b21`.
   - Me tester, à créer : exponentielle d'un trinôme ; produit avec e^(−kx), dont une limite par croissances comparées ;
     fonction monotone de limites finies, comme a / (1 + b e^(−x)).
10. Signe d'une dérivée à l'aide d'une fonction auxiliaire
    - M'entraîner, à créer : étudier g pas à pas, puis en déduire le signe de f′ ; et les deux modèles neufs de « Me tester ».
    - Me tester, à créer, tableau de variations de g donné : g garde le même signe ; g s'annule une fois, en un nombre donné
      (le théorème des valeurs intermédiaires vient au chapitre suivant).

Niveaux : `ba9f0b21` n'a que le niveau Tle complémentaires ; `9a04eb9f` et `f61ddbbb` n'ont que la 1re spé. Repris tels quels.

**Étudier la convexité par le calcul : validé par David le 2026-12-28.** 12 modèles à créer, 34 en tout. `a3fa892a` écarté : sa v3
contient ln.

11. Calculer une dérivée seconde
    - M'entraîner, à créer : k e^(ax) (tiré de v4 de `a3fa892a`) ; et les trois modèles neufs de « Me tester ».
    - Me tester, à créer : polynôme (tiré de v1) ; produit (ax + b)e^(kx) (tiré de v2) ; exponentielle d'un trinôme.
12. Convexité à partir des variations de f′ ou du signe de f″
    - M'entraîner : `cfd13223`, `bf866011`, `a80a780f`.
    - Me tester, à créer : tableau de variations de f′ (tiré de v4 de `cfd13223`) ; tableau de signes de f″.
13. Convexité à partir de l'expression
    - M'entraîner : `c4775a3a`, `11c4907f`.
    - Me tester, à créer, f″ jamais donnée : degré 3 (tiré de v2 de `c4775a3a`) ; degré 4, f″ a deux racines (tiré de v3) ;
      produit avec une exponentielle (tiré de v4, v5).
14. Points d'inflexion par le calcul
    - M'entraîner : `08f9ad7b`, `ec3e3311`.
    - Me tester, à créer : degré 3, abscisse et ordonnée (tiré de v1, v4 de `08f9ad7b`) ; f″ s'annule deux fois, mais ne change
      de signe qu'une fois (tiré de v2) ; avec une exponentielle (tiré de v3).

**Lire la convexité sur un graphique : validé par David le 2026-12-28.** 10 modèles à créer, 44 en tout.

15. Courbe de f
    - M'entraîner : `37ce7759`, `98f9d4b2`.
    - Me tester, à créer, intervalle et abscisse à écrire : un point d'inflexion ; deux points d'inflexion.
16. Courbe de f′
    - M'entraîner : `e3e19d28`, `9102bbb0`.
    - Me tester, à créer : f′ a un sommet ; f′ a deux sommets.
17. Courbe de f″
    - M'entraîner : `225c8682`, `5ffe398a`.
    - Me tester, à créer : f″ coupe l'axe deux fois ; f″ touche l'axe sans le traverser.
18. Signe de f′(a) et de f″(a)
    - M'entraîner : `91841156`.
    - Me tester, à créer : les deux signes demandés au même point.
19. Allure d'une courbe à partir d'un tableau
    - M'entraîner : `21840f6c`, `02253f0a`.
    - Me tester, à créer, quatre courbes proposées : tableau de f ; tableau de f′ ; tableau de f″.

**Inégalités et problèmes : validé par David le 2026-12-28.** 10 modèles à créer, 54 en tout. `e814175b` écarté : ses v2 et
v7 contiennent ln.

20. Courbe, tangente, sécante
    - M'entraîner : `12ed13ec`, `eeb72d3a`.
    - Me tester, à créer : fonction convexe ou concave, position par rapport à une tangente et à une sécante ; au voisinage
      d'un point, dont un point d'inflexion.
21. Inégalité à l'aide d'une tangente
    - M'entraîner : `0dedd3de`, `84fa055a` ; à créer : tangente donnée, quelle inégalité (tiré de v1, v3, v4 de `e814175b`).
    - Me tester, à créer, sens et second membre à trouver : avec une exponentielle (tiré de v5) ; polynôme ou racine carrée
      (tiré de v6).
22. Inégalité à l'aide d'une sécante
    - M'entraîner, à créer : équation de la sécante donnée ; et les deux modèles neufs de « Me tester ».
    - Me tester, à créer : sécante à calculer, inégalité entre les deux points ; inégalité au milieu, f((a + b)/2).
23. Situation concrète
    - M'entraîner : `7b5a733c`, `08a60264` (dans des séries de Tle complémentaires aussi).
    - Me tester, à créer, autres contextes : traduire une phrase (« la hausse ralentit ») par les signes de f′ et de f″ ;
      calculer le point d'inflexion et dire ce qu'il signifie.
