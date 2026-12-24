On considère le pavé droit $ABCDEFGH$ tel que $AB=3$ et $AD=AE=1$ représenté ci-dessous.

```figure
fenetre: -0.6 ; 9 ; -0.6 ; 6
taille: grande
description: Pavé droit ABCDEFGH en perspective, la face ABFE devant. Les arêtes cachées [AD], [DC] et [DH] sont en tirets. Le point I est sur l'arête [AB], au tiers à partir de A. Le point M est le milieu de l'arête [CD].
---
A = point(0, 0, etiquette="bas-gauche")
B = point(7.5, 0, etiquette="bas-droite")
C = point(8.3, 1.6, etiquette="droite")
D = point(0.8, 1.6, etiquette="haut-gauche")
E = point(0, 3.7, etiquette="gauche")
F = point(7.5, 3.7, etiquette="bas-droite")
G = point(8.3, 5.3, etiquette="haut")
H = point(0.8, 5.3, etiquette="haut")
I = point(2.5, 0, etiquette="bas", forme="croix")
M = point(4.55, 1.6, etiquette="haut", forme="croix")
s1 = segment(A, B)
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
```

On considère le point $I$ du segment $[AB]$ tel que $\overrightarrow{AB}\,=3\,\overrightarrow{AI}$ et on appelle $M$ le milieu du segment $[CD]$.

On se place dans le repère orthonormé $\left(A\,;\overrightarrow{AI},\overrightarrow{AD},\overrightarrow{AE}\right)$.

1. Sans justifier, donner les coordonnées des points $F$, $H$ et $M$.
2.
   1. Montrer que le vecteur $\vec{n}\,\begin{pmatrix}2\\6\\3\end{pmatrix}$ est un vecteur normal au plan $(HMF)$.
   2. En déduire qu'une équation cartésienne du plan $(HMF)$ est :

      $$2x+6y+3z-9=0$$
   3. Le plan $\mathcal{P}$ dont une équation cartésienne est $5x+15y-3z+7=0$ est-il parallèle au plan $(HMF)$ ? Justifier la réponse.
3. Déterminer une représentation paramétrique de la droite $(DG)$.
4. On appelle $N$ le point d'intersection de la droite $(DG)$ avec le plan $(HMF)$. Déterminer les coordonnées du point $N$.
5. Le point $R$ de coordonnées $\left(3\,;\,\dfrac{1}{4}\,;\,\dfrac{1}{2}\right)$ est-il le projeté orthogonal du point $G$ sur le plan $(HMF)$ ? Justifier la réponse.
