$ABCD$ est un trapèze : $(AB)$ est parallèle à $(CD)$, et les longueurs $AB$ et $CD$ sont différentes. Les droites $(AD)$ et $(BC)$ se coupent en $O$. Les diagonales $[AC]$ et $[BD]$ se coupent en $P$. On note $I$ le milieu de $[AB]$ et $J$ le milieu de $[CD]$.

Le théorème du trapèze affirme que les quatre points $O$, $I$, $P$ et $J$ sont alignés.

```figure
fenetre: -1 ; 13 ; -1 ; 10
taille: moyenne
grille: 1
description: Un trapèze ABCD, en bleu, avec A(0 ; 0), B(12 ; 0), C(6 ; 6) et D(2 ; 6). Les côtés AD et BC, prolongés en tirets, se coupent en O. Les diagonales, en orange, se coupent en P. I est le milieu de AB et J celui de CD.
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

1. Un exemple. Sur la figure, le repère est orthonormé, avec $A(0\,;0)$, $B(12\,;0)$, $C(6\,;6)$ et $D(2\,;6)$.
   a. Avec des vecteurs, vérifier que le point $O(3\,;9)$ est sur $(AD)$ et sur $(BC)$.
   b. Vérifier de même que le point $P(4.5\,;4.5)$ est sur $(AC)$ et sur $(BD)$.
   c. Calculer les coordonnées de $I$ et de $J$, puis celles de $\overrightarrow{OI}$, $\overrightarrow{OJ}$ et $\overrightarrow{OP}$. Conclure pour cet exemple.
2. Le cas général : le point $O$. Il n'y a plus de coordonnées. On note ~k~ le nombre tel que $\overrightarrow{DC}=k\overrightarrow{AB}$. Il est positif et différent de ~1~.

   **Un outil.** Si deux vecteurs $\vec{u}$ et $\vec{v}$ ne sont pas colinéaires et si $p\,\vec{u}=q\,\vec{v}$, alors ~p=0~ et ~q=0~. En effet, si ~p~ n'était pas nul, on aurait $\vec{u}=\dfrac{q}{p}\,\vec{v}$, et les vecteurs seraient colinéaires. Donc ~p=0~, puis $q\,\vec{v}=\vec{0}$ donne ~q=0~. Par exemple, si $(a-3)\,\vec{u}=(b+1)\,\vec{v}$, alors ~a=3~ et ~b=-1~.

   a. Le point $D$ est sur $(OA)$ et le point $C$ est sur $(OB)$. On note ~m~ et ~n~ les nombres tels que $\overrightarrow{OD}=m\overrightarrow{OA}$ et $\overrightarrow{OC}=n\overrightarrow{OB}$. Montrer que $\overrightarrow{DC}=n\overrightarrow{OB}-m\overrightarrow{OA}$, puis que $\overrightarrow{DC}=k\overrightarrow{OB}-k\overrightarrow{OA}$.
   b. En déduire que $(n-k)\overrightarrow{OB}=(m-k)\overrightarrow{OA}$, puis que ~m=n=k~.
   c. Montrer que $\overrightarrow{OA}+\overrightarrow{OB}=2\overrightarrow{OI}$. On pourra écrire $\overrightarrow{OA}=\overrightarrow{OI}+\overrightarrow{IA}$. On admet que, de même, $\overrightarrow{OC}+\overrightarrow{OD}=2\overrightarrow{OJ}$. En déduire que $\overrightarrow{OJ}=k\overrightarrow{OI}$.
3. Le point $P$. On note ~r~ et ~s~ les nombres tels que $\overrightarrow{PC}=r\overrightarrow{PA}$ et $\overrightarrow{PD}=s\overrightarrow{PB}$.
   a. Écrire $\overrightarrow{DC}$ de deux façons, comme à la question 2). En déduire que ~r=s=-k~.
   b. En déduire que $\overrightarrow{PJ}=-k\overrightarrow{PI}$.
4. Conclusion.
   a. Démontrer que $O$, $I$, $P$ et $J$ sont alignés.
   b. Si ~k=1~, $ABCD$ est un parallélogramme. Le point $O$ existe-t-il ? Que peut-on dire du point $P$ et du segment $[IJ]$ ?
5. Une application : le milieu avec la règle seule. Un segment $[AB]$ et une droite $d$ parallèle à $(AB)$ sont déjà tracés. On dispose d'une règle non graduée, sans compas.
   a. Choisir un point $O$ tel que $d$ passe entre $O$ et la droite $(AB)$. Tracer $(OA)$ et $(OB)$, qui coupent $d$ en $D$ et $C$. Terminer la construction du milieu de $[AB]$.
   b. Justifier la construction.
