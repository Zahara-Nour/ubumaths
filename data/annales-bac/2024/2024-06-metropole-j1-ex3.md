L'espace est muni d'un repère orthonormé $(O\,;\vec{i},\vec{j},\vec{k})$.

On considère les points $A(5\,;\,5\,;\,0)$, $B(0\,;\,5\,;\,0)$, $C(0\,;\,0\,;\,10)$ et $D\left(0\,;\,0\,;\,-\dfrac{5}{2}\right)$.

```figure
fenetre: -2.2 ; 9.4 ; -3.4 ; 11.2
taille: moyenne
description: Repère de l'espace en perspective, axe des abscisses vers la droite, axe des ordonnées en oblique, axe des cotes vers le haut. Tétraèdre ABCH grisé : C est en haut sur l'axe des cotes, B est sur l'axe des ordonnées, A est à droite de B, H est en avant, entre les deux. L'arête [AB] est cachée, en tirets. D est sur l'axe des cotes, sous O.
---
O = point(0, 0, etiquette="bas-droite")
A = point(8, 2.25, etiquette="bas-droite")
B = point(2.7, 2.25, etiquette="gauche")
C = point(0, 10.6, etiquette="gauche")
D = point(0, -2.65, etiquette="gauche")
H = point(4, 1.125, etiquette="bas")
f = polygone(C, B, H, A, couleur="noir", remplissage="gris", opacite_fond=0.2)
ax = segment(point(-2, 0, visible=faux), point(9.2, 0, visible=faux), couleur="noir", epaisseur=1)
az = segment(point(0, -3.3, visible=faux), point(0, 11.1, visible=faux), couleur="noir", epaisseur=1)
E = point(5.68, 4.73, visible=faux)
ay = segment(point(-2, -1.667, visible=faux), B, couleur="noir", epaisseur=1)
ay2 = segment(B, E, couleur="noir", epaisseur=1, trait="tirets")
ay3 = segment(E, point(7.2, 6, visible=faux), couleur="noir", epaisseur=1)
s1 = segment(A, B, couleur="noir", trait="tirets")
s2 = segment(C, H, couleur="noir")
i = vecteur(O, point(1.06, 0, visible=faux), couleur="noir")
j = vecteur(O, point(0.54, 0.45, visible=faux), couleur="noir")
k = vecteur(O, point(0, 1.06, visible=faux), couleur="noir")
texte(1.1, -0.55, "i⃗")
texte(0.75, 1.05, "j⃗")
texte(-0.45, 1.1, "k⃗")
```

1.
   1. Montrer que $\vec{n}_1\begin{pmatrix}1\\-1\\0\end{pmatrix}$ est un vecteur normal au plan $(CAD)$.
   2. En déduire que le plan $(CAD)$ a pour équation cartésienne : $x-y=0$.
2. On considère la droite $\mathcal{D}$ de représentation paramétrique :

   $$\begin{cases}x=\tfrac{5}{2}t\\
   y=5-\tfrac{5}{2}t\\
   z=0\end{cases}\quad\text{où }t\in\mathbb{R}$$

   1. On admet que la droite $\mathcal{D}$ et le plan $(CAD)$ sont sécants en un point $H$. Justifier que les coordonnées de $H$ sont $\left(\dfrac{5}{2}\,;\,\dfrac{5}{2}\,;\,0\right)$.
   2. Démontrer que le point $H$ est le projeté orthogonal de $B$ sur le plan $(CAD)$.
3.
   1. Démontrer que le triangle $ABH$ est rectangle en $H$.
   2. En déduire que l'aire du triangle $ABH$ est égale à $\dfrac{25}{4}$.
4.
   1. Démontrer que $(CO)$ est la hauteur du tétraèdre $ABCH$ issue de $C$.
   2. En déduire le volume du tétraèdre $ABCH.$

      *On rappelle que le volume d'un tétraèdre est donné par : $V=\dfrac{1}{3}\mathcal{B}h$ où $\mathcal{B}$ est l'aire d'une base et $h$ la hauteur relative à cette base.*
5. On admet que le triangle $ABC$ est rectangle en $B$. Déduire des questions précédentes la distance du point $H$ au plan $(ABC)$.
