$ABCD$ est un trapèze : $(AB)$ est parallèle à $(CD)$, et les longueurs $AB$ et $CD$ sont différentes. Les droites $(AD)$ et $(BC)$ se coupent en $O$. Les diagonales $[AC]$ et $[BD]$ se coupent en $P$. On note $I$ le milieu de $[AB]$ et $J$ le milieu de $[CD]$.

```figure
fenetre: -1 ; 13 ; -1 ; 10
taille: moyenne
description: Un trapèze ABCD, en bleu. Les côtés AD et BC, prolongés en tirets, se coupent en O. Les diagonales, en orange, se coupent en P. I est le milieu de AB et J celui de CD.
---
segment(point(2, 6, visible=faux), point(3, 9, visible=faux), couleur="gris", trait="tirets")
segment(point(6, 6, visible=faux), point(3, 9, visible=faux), couleur="gris", trait="tirets")
segment(point(0, 0, visible=faux), point(6, 6, visible=faux), couleur="orange")
segment(point(12, 0, visible=faux), point(2, 6, visible=faux), couleur="orange")
polygone(point(0, 0, visible=faux), point(12, 0, visible=faux), point(6, 6, visible=faux), point(2, 6, visible=faux), couleur="bleu", epaisseur=2, opacite_fond=0)
A = point(0, 0, couleur="noir", etiquette="bas-gauche")
B = point(12, 0, couleur="noir", etiquette="bas-droite")
C = point(6, 6, couleur="noir", etiquette="droite")
D = point(2, 6, couleur="noir", etiquette="gauche")
O = point(3, 9, couleur="noir", etiquette="haut")
P = point(4.5, 4.5, couleur="noir", etiquette="bas")
I = point(6, 0, couleur="noir", etiquette="bas")
J = point(4, 6, couleur="noir", etiquette="haut")
```

On veut démontrer le théorème du trapèze : les quatre points $O$, $I$, $P$ et $J$ sont alignés.

**Un outil.** Si deux vecteurs $\vec{u}$ et $\vec{v}$ ne sont pas colinéaires et si $p\,\vec{u}=q\,\vec{v}$, alors ~p=0~ et ~q=0~. En effet, si ~p~ n'était pas nul, on aurait $\vec{u}=\dfrac{q}{p}\,\vec{v}$, et les vecteurs seraient colinéaires. Donc ~p=0~, puis $q\,\vec{v}=\vec{0}$ donne ~q=0~.

Par exemple, si $(a-3)\,\vec{u}=(b+1)\,\vec{v}$, alors ~a-3=0~ et ~b+1=0~, donc ~a=3~ et ~b=-1~.

1. On note ~k~ le nombre tel que $\overrightarrow{DC}=k\overrightarrow{AB}$.
   a. Démontrer que $\overrightarrow{OD}=k\overrightarrow{OA}$ et $\overrightarrow{OC}=k\overrightarrow{OB}$. On pourra poser $\overrightarrow{OD}=m\overrightarrow{OA}$ et $\overrightarrow{OC}=n\overrightarrow{OB}$, puis écrire $\overrightarrow{DC}$ de deux façons.
   b. Démontrer que $\overrightarrow{OA}+\overrightarrow{OB}=2\overrightarrow{OI}$. En déduire que $O$, $I$ et $J$ sont alignés.
2. Démontrer de même que $P$, $I$ et $J$ sont alignés. Conclure.
3. Que devient le résultat si $ABCD$ est un parallélogramme ?
4. Un segment $[AB]$ et une droite $d$ parallèle à $(AB)$ sont déjà tracés. Avec une règle non graduée, et sans compas, construire le milieu de $[AB]$. Justifier.
