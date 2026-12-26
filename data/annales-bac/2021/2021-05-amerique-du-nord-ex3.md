**Les questions 1 à 5 de cet exercice peuvent être traitées de façon indépendante.**

On considère un cube $ABCDEFGH.$ Le point $I$ est le milieu du segment $[EF]$, le point $J$ est le milieu du segment $[BC]$ et le point $K$ est le milieu du segment $[AE].$

```figure
fenetre: -0.7 ; 7.3 ; -0.6 ; 7.1
taille: moyenne
description: Cube ABCDEFGH en perspective, la face ABFE devant et la face BCGF à droite. I est le milieu de [EF], J le milieu de [BC] et K le milieu de [AE]. Le segment [AI] est en trait plein épais. Les segments [IJ] et [KH], ainsi que les arêtes cachées [AD], [DC] et [DH], sont en tirets.
---
s1 = segment(point(0, 0.37, visible=faux), point(4.83, 0, visible=faux))
A = point(0, 0.37, etiquette="gauche")
B = point(4.83, 0, etiquette="bas")
C = point(6.6, 1, etiquette="droite")
D = point(1.77, 1.37, etiquette="haut-droite")
E = point(0, 5.44, etiquette="haut-gauche")
F = point(4.83, 5.07, etiquette="haut-gauche")
G = point(6.6, 6.07, etiquette="haut")
H = point(1.77, 6.44, etiquette="haut")
I = point(2.415, 5.255, etiquette="haut")
J = point(5.715, 0.5, etiquette="bas-droite")
K = point(0, 2.905, etiquette="gauche")
s2 = segment(B, F)
s3 = segment(F, E)
s4 = segment(E, A)
s5 = segment(B, C)
s6 = segment(C, G)
s7 = segment(G, F)
s8 = segment(G, H)
s9 = segment(H, E)
s10 = segment(A, D, trait="tirets")
s11 = segment(D, C, trait="tirets")
s12 = segment(D, H, trait="tirets")
t1 = segment(A, I, epaisseur=3)
t2 = segment(I, J, trait="tirets", epaisseur=3)
t3 = segment(K, H, trait="tirets", epaisseur=3)
```

1. Les droites $(AI)$ et $(KH)$ sont-elles parallèles ? Justifier votre réponse.

Dans la suite, on se place dans le repère orthonormé $\left(A\,;\overrightarrow{AB},\overrightarrow{AD},\overrightarrow{AE}\right).$

2.
   1. Donner les coordonnées des points $I$ et $J.$
   2. Montrer que les vecteurs $\overrightarrow{IJ}$, $\overrightarrow{AE}$ et $\overrightarrow{AC}$ sont coplanaires.

On considère le plan $\mathcal{P}$ d'équation $x+3y-2z+2=0$ ainsi que les droites $d_1$ et $d_2$ définies par les représentations paramétriques ci-dessous :

$$d_1:\begin{cases}x=3+t\\
y=8-2t\\
z=-2+3t\end{cases},\ t\in\mathbb{R}$$

et

$$d_2:\begin{cases}x=4+t\\
y=1+t\\
z=8+2t\end{cases},\ t\in\mathbb{R}.$$

3. Les droites $d_1$ et $d_2$ sont-elles parallèles ? Justifier votre réponse.
4. Montrer que la droite $d_2$ est parallèle au plan $\mathcal{P}.$
5. Montrer que le point $L(4\,;\,0\,;\,3)$ est le projeté orthogonal du point $M(5\,;\,3\,;\,1)$ sur le plan $\mathcal{P}.$
