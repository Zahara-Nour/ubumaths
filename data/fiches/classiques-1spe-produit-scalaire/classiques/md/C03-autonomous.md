Un triangle découpé dans du carton tient en équilibre sur la pointe d'un crayon si on la place en son **centre de gravité**. Dans un triangle ~ABC~, on cherche un point ~G~ tel que :

$$\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}=\vec{0}$$

```figure
fenetre: -1.2 ; 8.8 ; -1 ; 6.4
taille: moyenne
description: Un triangle ABC quelconque.
---
A = point(2, 5.4, etiquette="haut")
B = point(0, 0, etiquette="bas-gauche")
C = point(7.6, 1, etiquette="droite")
polygone(A, B, C, couleur="bleu", epaisseur=2)
```

1. Démontrer qu'il existe un point ~G~ et un seul qui convient, puis que les trois médianes du triangle se coupent en ~G~. À quelle fraction de chaque médiane, à partir du sommet, ce point est-il placé ?
2. Démontrer que, pour tout point ~M~ du plan, $MA^2+MB^2+MC^2=3MG^2+GA^2+GB^2+GC^2$. Pour quel point ~M~ cette somme est-elle la plus petite possible ?
3. Démontrer que :

   $$GA^2+GB^2+GC^2=\dfrac{1}{3}(AB^2+BC^2+CA^2)$$

   On pourra développer $\|\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}\|^2$.
4. Trois villages sont placés en $A(0\,;0)$, $B(6\,;0)$ et $C(0\,;9)$ dans un repère orthonormé d'unité ~1~ km. Où installer un relais ~M~ pour que ~MA^2+MB^2+MC^2~ soit le plus petit possible ? Pour quels points ~M~ cette somme est-elle égale à ~90~ ? à ~78~ ? à ~60~ ?
