Dans le plan, les points à égale distance de $A$ et de $B$ forment une droite, et les points à une distance donnée d'un centre forment un cercle. Que deviennent ces ensembles dans l'espace ? Tout se calcule comme dans le plan, avec une coordonnée de plus.

**Outil 1 : trois coordonnées**

Un **repère orthonormé de l'espace** est formé de trois axes de même origine $O$, perpendiculaires deux à deux, avec la même unité. Un point a trois coordonnées $(x\,;y\,;z)$ : on avance de ~x~ sur le premier axe, de ~y~ parallèlement au deuxième, puis on monte de ~z~. Ici, le point $E$ a pour coordonnées $(2\,;3\,;4)$ ; $O$ et $E$ sont deux sommets opposés d'un pavé droit.

```figure
fenetre: -2.6 ; 4.9 ; -1.9 ; 5.4
description: Les trois axes de l'espace en perspective et un pavé droit d'arêtes 2, 3 et 4 sur ces axes ; le sommet opposé à l'origine O est le point E.
---
A0 = point(0, 0, visible=faux)
X1 = point(-1, -0.8, visible=faux)
Y1 = point(3, 0, visible=faux)
Z1 = point(0, 4, visible=faux)
XY = point(2, -0.8, visible=faux)
XZ = point(-1, 3.2, visible=faux)
YZ = point(3, 4, visible=faux)
X2 = point(-2, -1.6, visible=faux)
Y2 = point(4.4, 0, visible=faux)
Z2 = point(0, 5, visible=faux)
E = point(2, 3.2, couleur="orange", etiquette="bas-gauche")
segment(X1, X2, couleur="noir")
segment(Y1, Y2, couleur="noir")
segment(Z1, Z2, couleur="noir")
segment(A0, X1, couleur="noir", trait="tirets")
segment(A0, Y1, couleur="noir", trait="tirets")
segment(A0, Z1, couleur="noir", trait="tirets")
segment(X1, XY, couleur="bleu")
segment(XY, Y1, couleur="bleu")
segment(X1, XZ, couleur="bleu")
segment(XZ, Z1, couleur="bleu")
segment(Y1, YZ, couleur="bleu")
segment(YZ, Z1, couleur="bleu")
segment(XY, E, couleur="bleu")
segment(XZ, E, couleur="bleu")
segment(YZ, E, couleur="bleu")
texte(0.25, 0.25, "O", couleur="noir")
texte(-1.3, -0.65, "2", couleur="noir")
texte(3.2, -0.3, "3", couleur="noir")
texte(-0.3, 4.2, "4", couleur="noir")
texte(-2.2, -1.35, "x", couleur="noir")
texte(4.4, 0.3, "y", couleur="noir")
texte(0.3, 5, "z", couleur="noir")
```

Les points de cote ~z=0~ forment le plan horizontal qui contient les deux premiers axes (la **cote** est la troisième coordonnée).

Le milieu d'un segment et les coordonnées d'un vecteur se calculent comme dans le plan. Par exemple, avec $E(2\,;3\,;4)$ et $G(4\,;3\,;0)$, le milieu de $[EG]$ est $(3\,;3\,;2)$ et $\overrightarrow{EG}$ a pour coordonnées $(2\,;0\,;-4)$.

**Outil 2 : distance de deux points** (formule démontrée à la question 1)

Pour $A(x_A\,;y_A\,;z_A)$ et $B(x_B\,;y_B\,;z_B)$ :

$$AB=\sqrt{(x_B-x_A)^2+(y_B-y_A)^2+(z_B-z_A)^2}$$

Par exemple, la distance de $O$ au point $E(2\,;3\,;4)$ est $\sqrt{2^2+3^2+4^2}=\sqrt{29}$.

**Outil 3 : équation d'un plan (admis)**

Soit ~a~, ~b~, ~c~ et ~d~ des réels, avec ~a~, ~b~ et ~c~ non tous nuls. L'ensemble des points $M(x\,;y\,;z)$ tels que ~ax+by+cz=d~ est un **plan**. Par exemple, le plan d'équation ~x+y+z=3~ contient le point $(1\,;1\,;1)$, car ~1+1+1=3~, mais pas $O$, car $0\neq3$. L'équation ~z=5~ est celle du plan horizontal situé à la hauteur ~5~.

**Outil 4 : la sphère**

La **sphère** de centre $\Omega$ et de rayon ~R~ (~R>0~) est l'ensemble des points $M$ de l'espace tels que $\Omega M=R$. Les deux nombres sont positifs, donc $\Omega M=R$ équivaut à $\Omega M^2=R^2$ : c'est ainsi qu'on obtient l'équation de la sphère. Par exemple, la sphère de centre $O$ et de rayon ~2~ a pour équation ~x^2+y^2+z^2=4~.

1. La distance. Les points $A$ et $B$ sont deux sommets opposés d'un pavé droit dont les arêtes sont parallèles aux axes. On note $K(x_B\,;y_A\,;z_A)$ et $H(x_B\,;y_B\,;z_A)$.

   ```figure
   fenetre: -2.2 ; 5 ; -1.9 ; 3.4
   description: Un pavé droit en perspective dont A et B sont deux sommets opposés. K et H sont deux sommets de la face du bas : on va de A à K, de K à H, puis on monte de H à B.
   ---
   A = point(0, 0, etiquette="haut-gauche")
   K = point(-1.5, -1.2, etiquette="bas-gauche")
   H = point(3, -1.2, etiquette="bas-droite")
   B = point(3, 1.8, etiquette="haut-gauche")
   P1 = point(4.5, 0, visible=faux)
   P2 = point(0, 3, visible=faux)
   P3 = point(-1.5, 1.8, visible=faux)
   P4 = point(4.5, 3, visible=faux)
   segment(A, K, couleur="bleu", trait="tirets")
   segment(A, P1, couleur="bleu", trait="tirets")
   segment(A, P2, couleur="bleu", trait="tirets")
   segment(K, H, couleur="bleu")
   segment(H, B, couleur="bleu")
   segment(K, P3, couleur="bleu")
   segment(P3, B, couleur="bleu")
   segment(H, P1, couleur="bleu")
   segment(P1, P4, couleur="bleu")
   segment(P4, B, couleur="bleu")
   segment(P4, P2, couleur="bleu")
   segment(P2, P3, couleur="bleu")
   segment(A, H, couleur="orange", trait="tirets")
   segment(A, B, couleur="orange")
   ```

   a. Justifier les égalités $AK^2=(x_B-x_A)^2$ et $KH^2=(y_B-y_A)^2$. En déduire $AH^2$ avec le triangle $AKH$.
   b. Dans quel triangle rectangle le segment $[AB]$ est-il l'hypoténuse ? Démontrer la formule de l'outil 2.
   c. Pour s'entraîner : calculer la distance des points $(1\,;0\,;2)$ et $(3\,;3\,;8)$.
2. Le plan médiateur. Dans la suite, $A(1\,;2\,;0)$ et $B(3\,;0\,;4)$. On cherche les points $M(x\,;y\,;z)$ à égale distance de $A$ et de $B$.
   a. Exprimer $MA^2$ et $MB^2$ en fonction de ~x~, ~y~ et ~z~, puis développer.
   b. Démontrer que $MA=MB$ équivaut à ~x-y+2z-5=0~. Quelle est la nature de cet ensemble ? On l'appelle le **plan médiateur** de $[AB]$.
   c. Calculer les coordonnées du milieu $I$ de $[AB]$. Appartient-il à ce plan ? Et l'origine $O$ ?
   d. Calculer les coordonnées de $\overrightarrow{AB}$ et les comparer aux coefficients de ~x~, ~y~ et ~z~ dans l'équation du plan. Quelle propriété des droites du plan cela rappelle-t-il ?
3. Une sphère. Soit $\Omega(1\,;2\,;2)$ et $\mathcal{S}$ la sphère de centre $\Omega$ qui passe par $O$.
   a. Calculer le rayon de $\mathcal{S}$, puis écrire une équation de $\mathcal{S}$.
   b. Développer cette équation et l'écrire sous la forme $x^2+y^2+z^2+mx+ny+pz=0$.
   c. Dans l'autre sens : on ne connaît que l'équation développée. Mettre ~x^2-2x~, ~y^2-4y~ et ~z^2-4z~ sous forme canonique et retrouver le centre et le rayon.
4. Des tranches de sphère. On coupe $\mathcal{S}$ par le plan horizontal d'équation ~z=k~, où ~k~ est un réel. Dans ce plan, un point est repéré par ses deux premières coordonnées ~x~ et ~y~, comme dans un repère orthonormé du plan.
   a. Démontrer qu'un point $M(x\,;y\,;k)$ est sur $\mathcal{S}$ si et seulement si ~(x-1)^2+(y-2)^2=9-(k-2)^2~.
   b. Décrire la coupe pour ~k=0~, pour ~k=5~, puis pour ~k=6~.
   c. Discuter la nature de la coupe selon les valeurs de ~k~.
5. Deux fois plus loin. Soit $C(0\,;0\,;3)$. On cherche les points $M(x\,;y\,;z)$ tels que $MO=2MC$.
   a. Justifier que $MO=2MC$ équivaut à $MO^2=4MC^2$, puis à ~x^2+y^2+z^2-8z+12=0~.
   b. En déduire la nature de cet ensemble et ses éléments caractéristiques.
