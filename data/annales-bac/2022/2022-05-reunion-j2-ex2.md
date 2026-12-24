On considère le cube $ABCDEFGH$ de côté $1$ représenté ci-dessous.

```figure
fenetre: -0.8 ; 7.8 ; -0.7 ; 7.1
taille: moyenne
description: Cube ABCDEFGH en perspective, la face ABFE devant et la face DCGH derrière, décalée vers la droite et vers le haut. Les arêtes cachées [AD], [DC] et [DH] sont en tirets.
---
A = point(0, 0, etiquette="bas-gauche")
B = point(5, 0, etiquette="bas-droite")
C = point(6.7, 1.35, etiquette="droite")
D = point(1.7, 1.35, etiquette="haut-gauche")
E = point(0, 5, etiquette="haut-gauche")
F = point(5, 5, etiquette="bas-droite")
G = point(6.7, 6.35, etiquette="haut")
H = point(1.7, 6.35, etiquette="haut-gauche")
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

On munit l'espace du repère orthonormé $\left(A\,;\overrightarrow{AB},\overrightarrow{AD},\overrightarrow{AE}\right)$.

1.
   1. Justifier que les droites $(AH)$ et $(ED)$ sont perpendiculaires.
   2. Justifier que la droite $(GH)$ est orthogonale au plan $(EDH)$.
   3. En déduire que la droite $(ED)$ est orthogonale au plan $(AGH)$.
2. Donner les coordonnées du vecteur $\overrightarrow{ED}$.

   Déduire de la question 1.c. qu'une équation cartésienne du plan $(AGH)$ est :

   $$y-z=0$$
3. On désigne par $L$ le point de coordonnées $\left(\dfrac{2}{3}\,;\,1\,;\,0\right)$.
   1. Déterminer une représentation paramétrique de la droite $(EL)$.
   2. Déterminer l'intersection de la droite $(EL)$ et du plan $(AGH)$.
   3. Démontrer que le projeté orthogonal du point $L$ sur le plan $(AGH)$ est le point $K$ de coordonnées $\left(\dfrac{2}{3}\,;\,\dfrac{1}{2}\,;\,\dfrac{1}{2}\right)$.
   4. Montrer que la distance du point $L$ au plan $(AGH)$ est égale à $\dfrac{\sqrt{2}}{2}$.
   5. Déterminer le volume du tétraèdre $LAGH$.

      On rappelle que le volume $V$ d'un tétraèdre est donné par la formule :

      $$V=\dfrac{1}{3}\times(\text{aire de la base})\times\;\text{hauteur}$$
