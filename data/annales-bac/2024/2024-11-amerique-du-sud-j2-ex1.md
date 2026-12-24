Voici la répartition des principaux groupes sanguins des habitants de France :

```figure
fenetre: -1.1 ; 8.7 ; -0.7 ; 8.7
taille: grande
description: Diagramme en barres des groupes sanguins, en pourcentage des habitants de France. A+ : 38,2 %. O+ : 36,5 %. B+ : 7,7 %. A− : 6,8 %. O− : 6,5 %. AB+ : 2,5 %. B− : 1,4 %. AB− : 0,4 %.
---
q1 = segment(point(0, 1, visible=faux), point(8.6, 1, visible=faux), couleur="gris", epaisseur=0.5)
q2 = segment(point(0, 2, visible=faux), point(8.6, 2, visible=faux), couleur="gris", epaisseur=0.5)
q3 = segment(point(0, 3, visible=faux), point(8.6, 3, visible=faux), couleur="gris", epaisseur=0.5)
q4 = segment(point(0, 4, visible=faux), point(8.6, 4, visible=faux), couleur="gris", epaisseur=0.5)
q5 = segment(point(0, 5, visible=faux), point(8.6, 5, visible=faux), couleur="gris", epaisseur=0.5)
q6 = segment(point(0, 6, visible=faux), point(8.6, 6, visible=faux), couleur="gris", epaisseur=0.5)
q7 = segment(point(0, 7, visible=faux), point(8.6, 7, visible=faux), couleur="gris", epaisseur=0.5)
q8 = segment(point(0, 8, visible=faux), point(8.6, 8, visible=faux), couleur="gris", epaisseur=0.5)
texte(-0.55, 0, "0 %")
texte(-0.55, 1, "5 %")
texte(-0.55, 2, "10 %")
texte(-0.55, 3, "15 %")
texte(-0.55, 4, "20 %")
texte(-0.55, 5, "25 %")
texte(-0.55, 6, "30 %")
texte(-0.55, 7, "35 %")
texte(-0.55, 8, "40 %")
b1 = polygone(point(0.7, 0, visible=faux), point(1.3, 0, visible=faux), point(1.3, 7.64, visible=faux), point(0.7, 7.64, visible=faux), couleur="noir", remplissage="gris", opacite_fond=0.5, epaisseur=1)
texte(1, 7.91, "38,2")
texte(1, -0.35, "A+")
b2 = polygone(point(1.7, 0, visible=faux), point(2.3, 0, visible=faux), point(2.3, 7.3, visible=faux), point(1.7, 7.3, visible=faux), couleur="noir", remplissage="gris", opacite_fond=0.5, epaisseur=1)
texte(2, 7.57, "36,5")
texte(2, -0.35, "O+")
b3 = polygone(point(2.7, 0, visible=faux), point(3.3, 0, visible=faux), point(3.3, 1.54, visible=faux), point(2.7, 1.54, visible=faux), couleur="noir", remplissage="gris", opacite_fond=0.5, epaisseur=1)
texte(3, 1.81, "7,7")
texte(3, -0.35, "B+")
b4 = polygone(point(3.7, 0, visible=faux), point(4.3, 0, visible=faux), point(4.3, 1.36, visible=faux), point(3.7, 1.36, visible=faux), couleur="noir", remplissage="gris", opacite_fond=0.5, epaisseur=1)
texte(4, 1.63, "6,8")
texte(4, -0.35, "A−")
b5 = polygone(point(4.7, 0, visible=faux), point(5.3, 0, visible=faux), point(5.3, 1.3, visible=faux), point(4.7, 1.3, visible=faux), couleur="noir", remplissage="gris", opacite_fond=0.5, epaisseur=1)
texte(5, 1.57, "6,5")
texte(5, -0.35, "O−")
b6 = polygone(point(5.7, 0, visible=faux), point(6.3, 0, visible=faux), point(6.3, 0.5, visible=faux), point(5.7, 0.5, visible=faux), couleur="noir", remplissage="gris", opacite_fond=0.5, epaisseur=1)
texte(6, 0.77, "2,5")
texte(6, -0.35, "AB+")
b7 = polygone(point(6.7, 0, visible=faux), point(7.3, 0, visible=faux), point(7.3, 0.28, visible=faux), point(6.7, 0.28, visible=faux), couleur="noir", remplissage="gris", opacite_fond=0.5, epaisseur=1)
texte(7, 0.55, "1,4")
texte(7, -0.35, "B−")
b8 = polygone(point(7.7, 0, visible=faux), point(8.3, 0, visible=faux), point(8.3, 0.08, visible=faux), point(7.7, 0.08, visible=faux), couleur="noir", remplissage="gris", opacite_fond=0.5, epaisseur=1)
texte(8, 0.35, "0,4")
texte(8, -0.35, "AB−")
ax = segment(point(0, 0, visible=faux), point(8.6, 0, visible=faux), couleur="noir", epaisseur=1.2)
ay = segment(point(0, 0, visible=faux), point(0, 8.4, visible=faux), couleur="noir", epaisseur=1.2)
```

*Source : fr.statista.com*

A+, O+, B+, A−, O−, AB+, B− et AB− sont les différents groupes sanguins combinés aux rhésus.

Par exemple : A+ est le groupe sanguin A de rhésus +.

Une expérience aléatoire consiste à choisir une personne au hasard dans la population française et à déterminer son groupe sanguin et son rhésus.

Dans l'exercice, on adopte les notations du type :

- $A{+}$ est l'évènement « la personne est de groupe sanguin A et de rhésus + » ;
- $A{-}$ est l'évènement « la personne est de groupe sanguin A et de rhésus − » ;
- $A$ est l'évènement « la personne est de groupe sanguin A ».

Les parties 1 et 2 sont indépendantes.

**Partie 1**

On note $\mathrm{Rh}{+}$ l'évènement « La personne est de rhésus positif ».

1. Justifier que la probabilité que la personne choisie soit de rhésus positif est égale à $0{,}849.$
2. Démontrer à l'aide des données de l'énoncé que $P_{\mathrm{Rh}{+}}(A)=0{,}450$ à $0{,}001$ près.
3. Une personne se souvient que son groupe sanguin est AB mais a oublié son rhésus.

   Quelle est la probabilité que son rhésus soit négatif ? Arrondir le résultat à $0{,}001$ près.

**Partie 2**

Dans cette partie, les résultats seront arrondis à $0{,}001$ près.

Un donneur universel de sang est une personne de groupe sanguin O et de rhésus négatif. On rappelle que $6{,}5\,\%$ de la population française est de groupe O−.

1. On considère 50 personnes choisies au hasard dans la population française et on note $X$ la variable aléatoire qui compte le nombre de donneurs universels.
   1. Déterminer la probabilité que 8 personnes soient des donneurs universels. Justifier votre réponse.
   2. On considère la fonction ci-dessous nommée `proba` d'argument `k` écrite en langage Python.

      ```python
      def proba(k):
          p = 0
          for i in range(k+1):
              p=p+binomiale(i,50,0.065)
          return p
      ```

      Cette fonction utilise la fonction `binomiale` d'arguments $i$, $n$ et $p$, créée pour l'occasion, qui renvoie la valeur de la probabilité $P(X=i)$ dans le cas où $X$ suit une loi binomiale de paramètres $n$ et $p.$

      Déterminer la valeur numérique renvoyée par la fonction `proba` lorsqu'on saisit `proba(8)` dans la console Python. Interpréter ce résultat dans le contexte de l'exercice.
2. Quel est le nombre minimal de personnes à choisir au hasard dans la population française pour que la probabilité qu'au moins une des personnes choisies soit donneur universel soit supérieure à $0{,}999$ ?
