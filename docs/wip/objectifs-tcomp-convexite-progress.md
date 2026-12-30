---
title: Objectifs de « Décrire la courbure d'une courbe : la convexité » (Tle complémentaires)
date: 2026-12-30
status: étape 5, retrait des séries validé
---

# Objectifs du chapitre « Décrire la courbure d'une courbe : la convexité » (Tle complémentaires)

## Reprendre ici

- **État** : 11 objectifs écrits en prod par David le 2026-12-30, relus en base (4 + 7, section « Les exercices », 0 modèle non
  publié). Fichier : #4917.
- **Prochaine action** : une fois les séries retirées en prod, vérifier en base, puis clore (étape 6).
- **En attente de David** : lancer `retirer-series-remplacees.ts --publier` (retrait de quatre séries validé le 2026-12-30).
- **Pièges** : presque tous les modèles servent aussi à la Tle spé, dont le chapitre a une classe liée : ne pas les modifier
  sur place. Le logarithme est déjà vu (chapitre 4) : il est permis ici, contrairement à la Tle spé.
- **Worktree** : aucun (retiré au merge de #4917) ; en rouvrir un pour le retrait des séries.

Démarche : skill `/objectifs-chapitre`. Chapitre voisin de Tle spé, à reprendre en grande partie :
[objectifs-tspe-convexite](../archive/wip/objectifs-tspe-convexite-progress.md).

## Relevé en prod (2026-12-30)

- Un seul modèle de chapitre pour la Tle complémentaire : `303246f0-9959-499e-8d56-c49d3db6dab4`, en brouillon, aucune classe
  liée, aucun document, aucune fiche, aucun objectif, section « Les exercices » présente. (`05e90f1f`, même titre, est celui de
  la Tle spé.)
- 10 séries, dont une de Préparation. 9 points du programme, tous attendus, aucun approfondissement.
- BO : reconnaître sur un graphique une fonction convexe, concave, un point d'inflexion ; étudier la convexité d'une fonction
  deux fois dérivable. Pas d'inégalité de convexité, pas de démonstration.

## Étape 1 : la liste (validée par David le 2026-12-30, telle quelle)

**Étudier la convexité par le calcul**

1. Calculer une dérivée seconde
2. Trouver où une fonction est convexe ou concave à partir des variations de f′ ou du signe de f″
3. Étudier la convexité d'une fonction à partir de son expression
4. Trouver les points d'inflexion d'une courbe par le calcul

**Lire et interpréter la convexité**

5. Lire sur la courbe de f où f est convexe ou concave, et ses points d'inflexion
6. Lire sur la courbe de f′ où f est convexe ou concave, et ses points d'inflexion
7. Lire sur la courbe de f″ où f est convexe ou concave, et ses points d'inflexion
8. Lire sur la courbe de f le signe de f′(a) et celui de f″(a)
9. Reconnaître l'allure d'une courbe à partir du tableau de f, de f′ ou de f″
10. Dire où une courbe est au-dessus ou en dessous d'une tangente ou d'une sécante
11. Interpréter la convexité ou un point d'inflexion dans une situation concrète

### Points du programme

| Objectifs | Points (TCOMP-) |
| --------- | --------------- |
| 1         | 259             |
| 2         | 262, 352        |
| 3         | 265             |
| 4         | 263, 265        |
| 5         | 264, 353        |
| 6, 7      | 262, 352, 263   |
| 8, 9      | 264, 352        |
| 10        | 260, 261        |
| 11        | 263, 265        |

- Les neuf points sont couverts.
- Pas pris de la Tle spé : établir une inégalité à l'aide d'une tangente ou d'une sécante (absent du BO de complémentaires) ;
  composer, dériver et étudier une fonction composée (déjà dans le chapitre « continuité et variations »).
- Courbe de Lorenz : seulement un exemple de problème dans le BO, aucun point. Pas d'objectif.

## Étape 2 : les deux paquets

**Étudier la convexité par le calcul : validé par David le 2026-12-30**, ln compris dans « Me tester ». Aucun modèle à créer. Les modèles « cas N » et ceux avec ln
viennent des objectifs de Tle spé (chapitres « convexité » et « logarithme »), niveau Tle spé seulement : repris tels quels.

1. Calculer une dérivée seconde
   - M'entraîner : `a3fa892a`, `9c1f9dfb`, et les quatre du test.
   - Me tester : `60a450e8` (polynôme), `c2660625` (produit avec une exponentielle), `9aed0954` (exponentielle d'une fonction),
     `79653773` (avec ln).
2. Convexité à partir des variations de f′ ou du signe de f″
   - M'entraîner : `cfd13223`, `bf866011`, `a80a780f`.
   - Me tester : `d523f6da` (tableau de variations de f′), `0ad69c95` (tableau de signes de f″).
3. Convexité à partir de l'expression
   - M'entraîner : `c4775a3a`, `11c4907f`.
   - Me tester : `d9f597dc` (degré 3), `cad038fd` (degré 4), `eb6084f6` (produit avec une exponentielle), `6598ba73` (avec ln).
4. Points d'inflexion par le calcul
   - M'entraîner : `08f9ad7b`, `ec3e3311`.
   - Me tester : `1eeac545` (degré 3), `411dfa4c` (f″ s'annule deux fois, un seul changement de signe), `78a5543a` (avec une
     exponentielle), `b1708009` (avec ln).

**Lire et interpréter la convexité : validé par David le 2026-12-30.** Aucun modèle à créer. Paquets identiques à ceux de la Tle spé
(objectifs 15 à 20 et 23), variations relues : tout est au programme de complémentaires, ni sinus ni cosinus dans un énoncé.

5. Courbe de f
   - M'entraîner : `37ce7759`, `98f9d4b2`.
   - Me tester : `d6455135` (un point d'inflexion), `4b10bd45` (deux points d'inflexion).
6. Courbe de f′
   - M'entraîner : `e3e19d28`, `9102bbb0`.
   - Me tester : `199b8cd7` (f′ a un sommet), `b4b84999` (f′ a deux sommets).
7. Courbe de f″
   - M'entraîner : `225c8682`, `5ffe398a`.
   - Me tester : `bd914893` (f″ coupe l'axe deux fois), `536f3960` (f″ touche l'axe sans le traverser).
8. Signes de f′(a) et de f″(a)
   - M'entraîner : `91841156`.
   - Me tester : `0f5241e8`.
9. Allure d'une courbe à partir d'un tableau
   - M'entraîner : `21840f6c`, `02253f0a`.
   - Me tester : `e97611e1` (tableau de f), `e4f1c843` (tableau de f′), `3e012314` (tableau de f″).
10. Courbe, tangente, sécante
    - M'entraîner : `12ed13ec`, `eeb72d3a`.
    - Me tester : `221ebc11` (fonction convexe ou concave partout), `c79ce0b9` (près d'un point, dont un point d'inflexion).
11. Situation concrète
    - M'entraîner : `7b5a733c`, `08a60264`.
    - Me tester : `de3f41f9` (traduire un rythme par les signes de f′ et de f″), `dd6d2b44` (calculer le point d'inflexion et
      dire ce qu'il signifie).

## Étape 5 : séries retirées (validé par David le 2026-12-30)

« Dérivée seconde · Applications », « Point d'inflexion · Applications », « Lectures graphiques · Applications », « Convexité en
situation · Problèmes ». Aucune ne sert dans une classe, un autre chapitre, une évaluation ou un devoir. Restent : trois Cours,
Méthodes, Bilan, Préparation. La courbe de Lorenz (`fdbc6cb0`) ne reste que dans le Bilan, par sa première variation.
