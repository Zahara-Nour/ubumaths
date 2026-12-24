Une maison est modélisée par un parallélépipède rectangle $ABCDEFGH$ surmonté d'une pyramide $EFGHS$.

```figure
fenetre: -4.1 ; 3.2 ; -2 ; 4.9
taille: grande
description: Maison en perspective. Un pavé droit ABCDEFGH, avec C à gauche, B devant, A à droite et D derrière ; E, F, G, H sont au-dessus de A, B, C, D. Il est surmonté d'une pyramide de base EFGH et de sommet S. Les arêtes cachées [DC], [DA], [DH], [HG], [HE] et [HS] sont en tirets. Les vecteurs i, j et k partent de D et arrivent en I, J et K, sur [DC], [DA] et [DH]. L'antenne est un petit segment vertical [PQ] placé près du bord [ES] du toit, P en bas et Q en haut.
---
A = point(2.47, -0.51, etiquette="droite")
B = point(-0.90, -1.34, etiquette="bas")
C = point(-3.37, -0.83, etiquette="gauche")
D = point(0, 0, etiquette="bas")
E = point(2.47, 2.73, etiquette="droite")
F = point(-0.90, 1.90, etiquette="bas-gauche")
G = point(-3.37, 2.41, etiquette="gauche")
H = point(0, 3.24, etiquette="haut-droite")
S = point(-0.45, 4.19, etiquette="haut")
P = point(0.73, 3.39, etiquette="bas")
Q = point(0.73, 3.80, etiquette="haut")
I = point(-0.562, -0.138, etiquette="haut-gauche")
J = point(0.618, -0.128, etiquette="haut-droite")
K = point(0, 0.81, etiquette="droite")
s1 = segment(C, B)
s2 = segment(B, A)
s3 = segment(C, G)
s4 = segment(B, F)
s5 = segment(A, E)
s6 = segment(G, F)
s7 = segment(F, E)
s8 = segment(S, G)
s9 = segment(S, F)
s10 = segment(S, E)
s11 = segment(D, C, trait="tirets")
s12 = segment(D, A, trait="tirets")
s13 = segment(D, H, trait="tirets")
s14 = segment(H, G, trait="tirets")
s15 = segment(H, E, trait="tirets")
s16 = segment(H, S, trait="tirets")
s17 = segment(P, Q)
v1 = vecteur(-0.562, -0.138, ancre=(0, 0), couleur="noir")
v2 = vecteur(0.618, -0.128, ancre=(0, 0), couleur="noir")
v3 = vecteur(0, 0.81, ancre=(0, 0), couleur="noir")
texte(-0.32, -0.36, "i⃗")
texte(0.36, 0.2, "j⃗")
texte(-0.25, 0.45, "k⃗")
```

On a $DC=6$, $DA=DH=4$.

Soit les points $I$, $J$ et $K$ tels que

$$\overrightarrow{DI}\,=\dfrac{1}{6}\overrightarrow{DC},\quad\overrightarrow{DJ}\,=\dfrac{1}{4}\overrightarrow{DA},$$

et $\overrightarrow{DK}\,=\dfrac{1}{4}\overrightarrow{DH}$.

On note $\vec{i}\,=\,\overrightarrow{DI},$ $\vec{j}\,=\,\overrightarrow{DJ},$ $\vec{k}\,=\,\overrightarrow{DK}$.

On se place dans le repère orthonormé $(D\,;\vec{i},\vec{j},\vec{k})$.

On admet que le point $S$ a pour coordonnées $(3\,;\,2\,;\,6)$.

1. Donner, sans justifier, les coordonnées des points $B$, $E$, $F$ et $G$.
2. Démontrer que le volume de la pyramide $EFGHS$ représente le septième du volume total de la maison.

   On rappelle que le volume $V$ d'un tétraèdre est donné par la formule :

   $$V=\dfrac{1}{3}\times\;(\text{aire de la base})\;\times\;\text{hauteur}.$$
3.
   1. Démontrer que le vecteur $\vec{n}$ de coordonnées $\begin{pmatrix}0\\1\\1\end{pmatrix}$ est normal au plan $(EFS)$.
   2. En déduire qu'une équation cartésienne du plan $(EFS)$ est $y+z-8=0$.
4. On installe une antenne sur le toit, représentée par le segment $[PQ]$. On dispose des données suivantes :

   - le point $P$ appartient au plan $(EFS)$ ;
   - le point $Q$ a pour coordonnées $(2\,;\,3\,;\,5{,}5)\ ;$
   - la droite $(PQ)$ est dirigée par le vecteur $\vec{k}.$

   1. Justifier qu'une représentation paramétrique de la droite $(PQ)$ est :

      $$\begin{cases}x=2\\
      y=3\\
      z=5{,}5+t\end{cases}\quad(t\in\mathbb{R})$$
   2. En déduire les coordonnées du point $P$.
   3. En déduire la longueur $PQ$ de l'antenne.
5. Un oiseau vole en suivant une trajectoire modélisée par la droite $\Delta$ dont une représentation paramétrique est :

   $$\begin{cases}x=-4+6s\\
   y=7-4s\\
   z=2+4s\end{cases}\quad(s\in\mathbb{R})$$

   Déterminer la position relative des droites $(PQ)$ et $\Delta$.

   L'oiseau va-t-il percuter l'antenne représentée par le segment $[PQ]$ ?
