On considère un cube $ABCDEFGH$ et on appelle $K$ le milieu du segment $[BC]$.

On se place dans le repère $(A\,;\overrightarrow{AB},\overrightarrow{AD},\overrightarrow{AE})$ et on considère le tétraèdre $EFGK$.

```figure
fenetre: -0.7 ; 6.4 ; -0.7 ; 6.7
taille: grande
description: Cube ABCDEFGH en perspective, la face ABFE devant. Les arêtes cachées [AD], [DC] et [DH] sont en tirets. K est le milieu de l'arête [BC]. Le tétraèdre EFGK est grisé ; [EG], [GK] et [FK] sont en trait plein, [EK] en tirets.
---
A = point(0, 0, etiquette="bas")
B = point(4.2, 0, etiquette="bas")
C = point(5.6, 2, etiquette="droite")
D = point(1.4, 2, etiquette="bas-droite")
E = point(0, 4, etiquette="gauche")
F = point(4.2, 4, etiquette="bas-droite")
G = point(5.6, 6, etiquette="droite")
H = point(1.4, 6, etiquette="haut")
K = point(4.9, 1, etiquette="bas-droite")
t = polygone(E, G, K, couleur="noir", trait="tirets", remplissage="gris", opacite_fond=0.25)
s1 = segment(A, B)
s2 = segment(B, C)
s3 = segment(C, G)
s4 = segment(G, H)
s5 = segment(H, E)
s6 = segment(E, A)
s7 = segment(E, F)
s8 = segment(F, G)
s9 = segment(F, B)
s10 = segment(A, D, trait="tirets")
s11 = segment(D, C, trait="tirets")
s12 = segment(D, H, trait="tirets")
s13 = segment(E, G)
s14 = segment(G, K)
s15 = segment(F, K)
```

On rappelle que le volume d'un tétraèdre est donné par :

$$V=\dfrac{1}{3}\times\mathcal{B}\times h$$

où $\mathcal{B}$ désigne l'aire d'une base et $h$ la hauteur relative à cette base.

1. Préciser les coordonnées des points $E,$ $F,$ $G$ et $K$.
2. Montrer que le vecteur $\vec{n}\,(2\,;\,-2\,;\,1)$ est orthogonal au plan $(EGK)$.
3. Démontrer que le plan $(EGK)$ admet pour équation cartésienne : $2x-2y+z-1=0$.
4. Déterminer une représentation paramétrique de la droite $(d)$ orthogonale au plan $(EGK)$ passant par $F$.
5. Montrer que le projeté orthogonal $L$ de $F$ sur le plan $(EGK)$ a pour coordonnées $\left(\dfrac{5}{9}\,;\,\dfrac{4}{9}\,;\,\dfrac{7}{9}\right)$.
6. Justifier que la longueur $LF$ est égale à $\dfrac{2}{3}$.
7. Calculer l'aire du triangle $EFG$. En déduire que le volume du tétraèdre $EFGK$ est égal à $\dfrac{1}{6}$.
8. Déduire des questions précédentes l'aire du triangle $EGK$.
9. On considère les points $P$ milieu du segment $[EG]$, $M$ milieu du segment $[EK]$ et $N$ milieu du segment $[GK]$. Déterminer le volume du tétraèdre $FPMN$.
