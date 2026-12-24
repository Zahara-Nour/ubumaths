Dans le repère orthonormé $(O\,;\vec{i},\vec{j},\vec{k})$, on considère les points $A(2\,;\,1\,;\,1),$ $B(3\,;\,-2\,;\,0),$ $C(0\,;\,-1\,;\,1)$ et $D(0\,;\,0\,;\,2)$.

```figure
fenetre: -1.2 ; 4.5 ; -1.3 ; 2.65
taille: grande
description: Tétraèdre ABCD en perspective dans le repère d'origine O. L'axe de vecteur k est vertical et passe par D. L'axe de vecteur i part vers la droite en montant un peu, l'axe de vecteur j part vers la gauche en montant. D est en haut à gauche, A en haut au milieu, C en bas à gauche, B en bas à droite. Les arêtes [DA], [DB], [DC], [AB] et [BC] sont en trait plein, l'arête [AC] est en tirets.
---
g = polygone(point(0, 2.07, visible=faux), point(1.484, 1.914, visible=faux), point(4.08, -0.17, visible=faux), point(0.53, 0.61, visible=faux), couleur="gris", remplissage="gris", opacite_fond=0.2, epaisseur=0)
x1 = segment(point(-0.35, -0.079, visible=faux), point(1.632, 0.368, visible=faux), epaisseur=1)
x2 = segment(point(1.632, 0.368, visible=faux), point(3.02, 0.681, visible=faux), epaisseur=1, trait="tirets")
x3 = segment(point(3.02, 0.681, visible=faux), point(4.24, 0.956, visible=faux), epaisseur=1)
y1 = segment(point(-0.9, 0.722, visible=faux), point(1.52, -1.219, visible=faux), epaisseur=1)
z1 = segment(point(0, -1.22, visible=faux), point(0, 2.56, visible=faux), epaisseur=1)
A = point(1.484, 1.914, etiquette="haut")
B = point(4.08, -0.17, etiquette="haut-droite")
C = point(0.53, 0.61, etiquette="gauche")
D = point(0, 2.07, etiquette="haut-gauche")
s1 = segment(D, A)
s2 = segment(D, B)
s3 = segment(D, C)
s4 = segment(A, B)
s5 = segment(B, C)
s6 = segment(A, C, trait="tirets")
v1 = vecteur(1.007, 0.227, ancre=(0, 0), couleur="noir")
v2 = vecteur(-0.53, 0.425, ancre=(0, 0), couleur="noir")
v3 = vecteur(0, 1.035, ancre=(0, 0), couleur="noir")
texte(-0.12, -0.24, "O")
texte(0.62, -0.06, "i⃗")
texte(-0.55, 0.14, "j⃗")
texte(-0.2, 0.75, "k⃗")
```

1. Montrer que les points $A$, $B$ et $C$ définissent un plan.
2.
   1. Montrer que le vecteur $\vec{n}\,\begin{pmatrix}1\\-1\\4\end{pmatrix}$ est normal au plan $(ABC)$.
   2. En déduire qu'une équation cartésienne du plan $(ABC)$ est :

      $$x-y+4z-5=0.$$
3. Vérifier qu'une représentation paramétrique de la droite $\Delta$ passant par $D$ et orthogonale au plan $(ABC)$ est donnée par :

   $$\begin{cases}x=t\\
   y=-t\\
   z=2+4t\end{cases}\quad\text{avec }t\in\mathbb{R}.$$
4. Montrer que le projeté orthogonal de $D$ sur le plan $(ABC)$ est le point $H\left(-\dfrac{1}{6}\,;\,\dfrac{1}{6}\,;\,\dfrac{4}{3}\right)$.
5.
   1. Montrer que le triangle $ABC$ est isocèle en $B$.
   2. Montrer que l'aire du triangle $ABC$ est $3\sqrt{2}$.
6.
   1. En déduire que le volume du tétraèdre $ABCD$ est égal à $1$.

      *On rappelle que le volume d'un tétraèdre est donné par :* $V=\dfrac{1}{3}\mathcal{B}h$ *où* $\mathcal{B}$ *est l'aire d'une base et* $h$ *la hauteur relative à cette base.*
   2. On admet que la distance du point $A$ au plan $(BCD)$ est égale à $\sqrt{2}$.

      En déduire l'aire du triangle $BCD$.
7. Dans cette question, on note $D_k$ le point ayant pour coordonnées $(0\,;\,0\,;\,k)$ où $k$ est un réel.
   1. Déterminer la valeur de $k$ pour laquelle les points $A$, $B$, $C$ et $D_k$ sont coplanaires.

      Quel est alors le projeté orthogonal du point $D_k$ sur le plan $(ABC)$ ?
   2. Peut-on trouver une valeur de $k$ telle que $A$ soit le projeté orthogonal de $D_k$ sur le plan $(ABC)$ ?
