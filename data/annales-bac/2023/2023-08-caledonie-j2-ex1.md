On considère le cube $ABCDEFGH$ d'arête $1$ représenté ci-dessous.

```figure
fenetre: -3.3 ; 5.6 ; -2.7 ; 5.6
taille: moyenne
description: Cube ABCDEFGH en perspective. La face DCGH est devant, la face ABFE derrière. K est le milieu de l'arête [HG], en haut devant. Trois axes partent de A : l'axe des x passe par D, celui des y passe par B, celui des z passe par E. Les arêtes cachées [AB], [AD] et [AE] sont en tirets.
---
A = point(0, 0, etiquette="haut-droite")
B = point(3, 0, etiquette="bas-droite")
C = point(1.65, -1.05, etiquette="bas")
D = point(-1.35, -1.05, etiquette="bas")
E = point(0, 3, etiquette="haut-gauche")
F = point(3, 3, etiquette="haut-droite")
G = point(1.65, 1.95, etiquette="haut-gauche")
H = point(-1.35, 1.95, etiquette="haut-gauche")
K = point(0.15, 1.95, etiquette="haut-droite")
s1 = segment(D, C)
s2 = segment(C, G)
s3 = segment(G, H)
s4 = segment(H, D)
s5 = segment(C, B)
s6 = segment(B, F)
s7 = segment(F, G)
s8 = segment(F, E)
s9 = segment(E, H)
s10 = segment(A, B, trait="tirets")
s11 = segment(A, D, trait="tirets")
s12 = segment(A, E, trait="tirets")
x1 = segment(D, point(-2.85, -2.217, visible=faux))
y1 = segment(B, point(5.2, 0, visible=faux))
z1 = segment(E, point(0, 5.2, visible=faux))
texte(-3, -2, "x")
texte(5.2, 0.3, "y")
texte(0.3, 5.2, "z")
```

On note $K$ le milieu du segment $[HG]$.

On se place dans le repère orthonormé $(A\,;\overrightarrow{AD},\overrightarrow{AB},\overrightarrow{AE})$.

1. Justifier que les points $C$, $F$ et $K$ définissent un plan.
2.
   1. Donner, sans justifier, les longueurs $KG,$ $GF$ et $GC$.
   2. Calculer l'aire du triangle $FGC$.
   3. Calculer le volume du tétraèdre $FGCK$.

      On rappelle que le volume $V$ d'un tétraèdre est donné par :

      $$V=\dfrac{1}{3}\mathcal{B}\times h,$$

      où $\mathcal{B}$ est l'aire d'une base et $h$ la hauteur correspondante.
3.
   1. On note $\vec{n}$ le vecteur de coordonnées $\begin{pmatrix}1\\2\\1\end{pmatrix}$.

      Démontrer que $\vec{n}$ est normal au plan $(CFK)$.
   2. En déduire qu'une équation cartésienne du plan $(CFK)$ est :

      $$x+2y+z-3=0.$$
4. On note $\Delta$ la droite passant par le point $G$ et orthogonale au plan $(CFK)$.

   Démontrer qu'une représentation paramétrique de la droite $\Delta$ est :

   $$\begin{cases}x=1+t\\
   y=1+2t\\
   z=1+t\end{cases}\quad(t\in\mathbb{R}).$$
5. Soit $L$ le point d'intersection entre la droite $\Delta$ et le plan $(CFK)$.
   1. Déterminer les coordonnées du point $L$.
   2. En déduire que $LG=\dfrac{\sqrt{6}}{6}$.
6. En utilisant la question **2**, déterminer la valeur exacte de l'aire du triangle $CFK$.
