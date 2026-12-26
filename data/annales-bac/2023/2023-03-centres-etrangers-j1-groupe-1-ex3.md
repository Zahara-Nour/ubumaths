On considère le prisme droit $ABFEDCGH$, de base $ABFE$, trapèze rectangle en $A$.

On associe à ce prisme le repère orthonormé $(A\,;\vec{i},\vec{j},\vec{k})$ tel que :

$$\vec{i}\,=\dfrac{1}{4}\overrightarrow{AB},\quad\vec{j}\,=\dfrac{1}{4}\overrightarrow{AD},\quad\vec{k}\,=\dfrac{1}{8}\overrightarrow{AE}.$$

De plus on a $\overrightarrow{BF}\,=\dfrac{1}{2}\overrightarrow{AE}$.

On note $I$ le milieu du segment $[EF]$.

On note $J$ le milieu du segment $[AE]$.

```figure
fenetre: -0.7 ; 5.1 ; -1.5 ; 7
taille: grande
description: Prisme droit ABFEDCGH en perspective, la face ABFE devant : A en bas à gauche, B en bas, E au-dessus de A et F au-dessus de B, deux fois moins haut que E. Les arêtes cachées [AD], [DC] et [DH] sont en tirets. I est le milieu de [EF] et J celui de [AE]. Le tétraèdre HIJG est coloré ; ses arêtes [IJ], [IG] et [IH] sont en trait plein, [HJ] et [JG] en tirets. Les vecteurs i, j et k partent de A, le long de [AB], [AD] et [AE].
---
A = point(0, 0, etiquette="bas-gauche")
B = point(2.4, -0.65, etiquette="bas")
C = point(4.05, 0.1, etiquette="droite")
D = point(1.65, 0.75, etiquette="haut-gauche")
E = point(0, 5.6, etiquette="gauche")
F = point(2.4, 2.15, etiquette="bas-gauche")
G = point(4.05, 2.9, etiquette="droite")
H = point(1.65, 6.35, etiquette="haut")
I = point(1.2, 3.875, etiquette="bas")
J = point(0, 2.8, etiquette="gauche")
t1 = polygone(H, J, I, couleur="noir", remplissage="rouge", opacite_fond=0.25, epaisseur=0)
t2 = polygone(J, I, G, couleur="noir", remplissage="rouge", opacite_fond=0.25, epaisseur=0)
t3 = polygone(H, I, G, couleur="noir", remplissage="rouge", opacite_fond=0.5, epaisseur=0)
s1 = segment(A, B)
s2 = segment(B, C)
s3 = segment(C, G)
s4 = segment(G, F)
s5 = segment(F, B)
s6 = segment(A, E)
s7 = segment(E, F)
s8 = segment(E, H)
s9 = segment(H, G)
s10 = segment(D, C, trait="tirets")
s11 = segment(D, H, trait="tirets")
s12 = segment(I, J, couleur="rouge")
s13 = segment(I, H, couleur="rouge")
s14 = segment(I, G, couleur="rouge")
s15 = segment(J, H, couleur="rouge", trait="tirets")
s16 = segment(J, G, couleur="rouge", trait="tirets")
s17 = segment(A, point(4.05, 1.841, visible=faux), trait="tirets")
a1 = vecteur(0.8, 0.364, ancre=(4.05, 1.841), couleur="noir")
a2 = vecteur(1.8, -0.4875, ancre=(2.4, -0.65), couleur="noir")
a3 = vecteur(0, 1.1, ancre=(0, 5.6), couleur="noir")
v1 = vecteur(0.6, -0.1625, ancre=(0, 0), couleur="noir")
v2 = vecteur(0.4125, 0.1875, ancre=(0, 0), couleur="noir")
v3 = vecteur(0, 0.7, ancre=(0, 0), couleur="noir")
texte(0.45, -0.42, "i⃗")
texte(0.4, 0.5, "j⃗")
texte(-0.25, 0.45, "k⃗")
```

1. Donner les coordonnées des points $I$ et $J$.
2. Soit $\vec{n}$ le vecteur de coordonnées $\begin{pmatrix}-1\\1\\1\end{pmatrix}$.
   1. Montrer que le vecteur $\vec{n}$ est normal au plan $(IGJ)$.
   2. Déterminer une équation cartésienne du plan $(IGJ)$.
3. Déterminer une représentation paramétrique de la droite $d$, perpendiculaire au plan $(IGJ)$ et passant par $H$.
4. On note $L$ le projeté orthogonal du point $H$ sur le plan $(IGJ)$.

   Montrer que les coordonnées de $L$ sont $\left(\dfrac{8}{3}\,;\,\dfrac{4}{3}\,;\,\dfrac{16}{3}\right)$.
5. Calculer la distance du point $H$ au plan $(IGJ)$.
6. Montrer que le triangle $IGJ$ est rectangle en $I$.
7. En déduire le volume du tétraèdre $IGJH$.

*On rappelle que le volume $V$ d'un tétraèdre est donné par la formule :*

$$V=\dfrac{1}{3}\times(\text{aire de la base})\times\;\text{hauteur}.$$
