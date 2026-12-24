Dans l'espace muni d'un repère orthonormé $(O\,;\vec{i},\vec{j},\vec{k})$, on considère les points $A(0\,;\,8\,;\,6)$, $B(6\,;\,4\,;\,4)$ et $C(2\,;\,4\,;\,0)$.

```figure
fenetre: -3.8 ; 9.6 ; -3.7 ; 7.4
taille: grande
description: Repère de l'espace en perspective, l'axe des x vers l'avant et vers la gauche, l'axe des y vers la droite et l'axe des z vers le haut. Le triangle ABC est grisé. Des tirets relient les points A, B et C aux axes : ils donnent les coordonnées A(0 ; 8 ; 6), B(6 ; 4 ; 4) et C(2 ; 4 ; 0).
---
h1 = segment(point(8, 0, visible=faux), point(8, 6, visible=faux), couleur="gris", trait="tirets")
h2 = segment(point(0, 6, visible=faux), point(8, 6, visible=faux), couleur="gris", trait="tirets")
h3 = segment(point(4, 0, visible=faux), point(4, 4, visible=faux), couleur="gris", trait="tirets")
h4 = segment(point(0, 4, visible=faux), point(4, 4, visible=faux), couleur="gris", trait="tirets")
h5 = segment(point(-3, -3, visible=faux), point(1, -3, visible=faux), couleur="gris", trait="tirets")
h6 = segment(point(1, -3, visible=faux), point(1, 1, visible=faux), couleur="gris", trait="tirets")
h7 = segment(point(-3, 1, visible=faux), point(1, 1, visible=faux), couleur="gris", trait="tirets")
h8 = segment(point(-3, -3, visible=faux), point(-3, 1, visible=faux), couleur="gris", trait="tirets")
h9 = segment(point(-3, 1, visible=faux), point(0, 4, visible=faux), couleur="gris", trait="tirets")
h10 = segment(point(1, 1, visible=faux), point(4, 4, visible=faux), couleur="gris", trait="tirets")
h11 = segment(point(1, -3, visible=faux), point(4, 0, visible=faux), couleur="gris", trait="tirets")
h12 = segment(point(-1, -1, visible=faux), point(3, -1, visible=faux), couleur="gris", trait="tirets")
A = point(8, 6, etiquette="haut-droite", couleur="noir")
B = point(1, 1, etiquette="haut-gauche", couleur="noir")
C = point(3, -1, etiquette="bas-droite", couleur="noir")
ax = vecteur(-3.4, -3.4, ancre=(0, 0), couleur="noir")
ay = vecteur(9.3, 0, ancre=(0, 0), couleur="noir")
az = vecteur(0, 7.2, ancre=(0, 0), couleur="noir")
t = polygone(A, B, C, couleur="noir", remplissage="gris", opacite_fond=0.5)
pour k de 1 a 8:
    m = segment(point(k, -0.1, visible=faux), point(k, 0.1, visible=faux), couleur="noir")
pour k de 1 a 6:
    m = segment(point(-0.1, k, visible=faux), point(0.1, k, visible=faux), couleur="noir")
pour k de 1 a 6:
    m = segment(point(-0.5 * k - 0.08, -0.5 * k + 0.08, visible=faux), point(-0.5 * k + 0.08, -0.5 * k - 0.08, visible=faux), couleur="noir")
texte(0.2, -0.45, "O")
texte(-0.65, -0.1, "i⃗")
texte(0.75, -0.45, "j⃗")
texte(-0.35, 0.65, "k⃗")
texte(-3.55, -2.95, "x")
texte(9.2, -0.45, "y")
texte(-0.35, 7, "z")
```

1.
   1. Justifier que les points $A$, $B$ et $C$ ne sont pas alignés.
   2. Montrer que le vecteur $\vec{n}\,(1\,;\,2\,;\,-1)$ est un vecteur normal au plan $(ABC)$.
   3. Déterminer une équation cartésienne du plan $(ABC)$.
2. Soient $D$ et $E$ les points de coordonnées respectives $(0\,;\,0\,;\,6)$ et $(6\,;\,6\,;\,0)$.
   1. Déterminer une représentation paramétrique de la droite $(DE)$.
   2. Montrer que le milieu $I$ du segment $[BC]$ appartient à la droite $(DE)$.
3. On considère le triangle $ABC$.
   1. Déterminer la nature du triangle $ABC$.
   2. Calculer l'aire du triangle $ABC$ en unité d'aire.
   3. Calculer $\overrightarrow{AB}\,\cdot\,\overrightarrow{AC}$.
   4. En déduire une mesure de l'angle $\widehat{BAC}$ arrondie à $0{,}1$ degré.
4. On considère le point $H$ de coordonnées $\left(\dfrac{5}{3}\,;\,\dfrac{10}{3}\,;\,-\dfrac{5}{3}\right)$.

   Montrer que $H$ est le projeté orthogonal du point $O$ sur le plan $(ABC)$.

   En déduire la distance du point $O$ au plan $(ABC)$.
