On considère le cube $ABCDEFGH$ représenté ci-dessous.

Les points $I$ et $J$ sont les milieux respectifs des segments $[AB]$ et $[CG]$.

Le point $N$ est le milieu du segment $[IJ]$.

L'objectif de cet exercice est de calculer le volume du tétraèdre $HFIJ$.

On se place dans le repère orthonormé $(A\,;\overrightarrow{AB},\overrightarrow{AD},\overrightarrow{AE})$.

```figure
fenetre: -0.6 ; 6.9 ; -0.2 ; 7.5
taille: grande
description: Cube ABCDEFGH en perspective, la face ABFE devant. Les arêtes cachées [DA], [DC] et [DH] sont en tirets. I est le milieu de [AB], J celui de [CG] et N celui de [IJ]. Les faces HFI, FIJ et HFJ du tétraèdre HFIJ sont grisées ; ses arêtes [HF], [FJ] et [FI] sont en trait plein, [HI], [IJ] et [HJ] en tirets.
---
A = point(0, 0.6, etiquette="bas-gauche")
B = point(4.4, 0.6, etiquette="bas")
C = point(5.86, 2.42, etiquette="droite")
D = point(1.46, 2.42, etiquette="gauche")
E = point(0, 5, etiquette="gauche")
F = point(4.4, 5, etiquette="bas-droite")
G = point(5.86, 6.82, etiquette="droite")
H = point(1.46, 6.82, etiquette="gauche")
I = point(2.2, 0.6, etiquette="bas")
J = point(5.86, 4.62, etiquette="droite")
N = point(4.03, 2.61, etiquette="haut-gauche")
t1 = polygone(H, F, I, couleur="noir", remplissage="gris", opacite_fond=0.35, epaisseur=0)
t2 = polygone(F, I, J, couleur="noir", remplissage="gris", opacite_fond=0.7, epaisseur=0)
t3 = polygone(H, F, J, couleur="noir", remplissage="gris", opacite_fond=0.2, epaisseur=0)
s1 = segment(A, B)
s2 = segment(B, C)
s3 = segment(C, G)
s4 = segment(G, H)
s5 = segment(H, E)
s6 = segment(E, A)
s7 = segment(E, F)
s8 = segment(F, B)
s9 = segment(F, G)
s10 = segment(D, A, trait="tirets")
s11 = segment(D, C, trait="tirets")
s12 = segment(D, H, trait="tirets")
s13 = segment(H, F)
s14 = segment(F, J)
s15 = segment(F, I)
s16 = segment(H, I, trait="tirets")
s17 = segment(I, J, trait="tirets")
s18 = segment(H, J, trait="tirets")
```

1.
   1. Donner les coordonnées des points $I$ et $J$. En déduire les coordonnées de $N$.
   2. Justifier que les vecteurs $\overrightarrow{IJ}$ et $\overrightarrow{NF}$ ont pour coordonnées respectives :

      $$\overrightarrow{IJ}\,\begin{pmatrix}0{,}5\\1\\0{,}5\end{pmatrix}\ \text{et}\ \overrightarrow{NF}\,\begin{pmatrix}0{,}25\\-0{,}5\\0{,}75\end{pmatrix}.$$
   3. Démontrer que les vecteurs $\overrightarrow{IJ}$ et $\overrightarrow{NF}$ sont orthogonaux.

      On admet que $NF=\dfrac{\sqrt{14}}{4}$.
   4. En déduire que l'aire du triangle $FIJ$ est égale à $\dfrac{\sqrt{21}}{8}$.
2. On considère le vecteur $\vec{u}\,\begin{pmatrix}4\\-1\\-2\end{pmatrix}$.
   1. Démontrer que le vecteur $\vec{u}$ est normal au plan $(FIJ)$.
   2. En déduire qu'une équation cartésienne du plan $(FIJ)$ est : $4x-y-2z-2=0$.
   3. On note $d$ la droite orthogonale au plan $(FIJ)$ passant par le point $H$. Déterminer une représentation paramétrique de la droite $d$.
   4. Montrer que la distance du point $H$ au plan $(FIJ)$ est égale à $\dfrac{5\sqrt{21}}{21}$.
   5. On rappelle que le volume d'une pyramide est donné par la formule $V=\dfrac{1}{3}\times\mathcal{B}\times h$ où $\mathcal{B}$ est l'aire d'une base et $h$ la longueur de la hauteur relative à cette base.

      Calculer le volume du tétraèdre $HFIJ$. On donnera la réponse sous la forme d'une fraction irréductible.
