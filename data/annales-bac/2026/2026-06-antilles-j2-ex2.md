Dans une salle d'escalade, un nouveau module en forme de tétraèdre, destiné à être posé au sol, est en cours de fabrication. Ce module servira à créer des plans inclinés.

On munit l'espace d'un repère orthonormé $(A\,;\vec{i},\vec{j},\vec{k})$. L'unité est le mètre.

On considère les trois points suivants :

$$B\left(\dfrac{9}{2}\,;\,0\,;\,0\right),\ C\left(\dfrac{9}{4}\,;\,3\,;\,0\right)\text{ et }D\left(\dfrac{3}{2}\,;\,1\,;\,3\right).$$

On modélise le module par le tétraèdre $ABCD$.

On souhaite analyser ce module pour des raisons de construction et de sécurité.

```figure
fenetre: -6.9 ; 7.4 ; -2.2 ; 6.1
taille: grande
description: Tétraèdre ABCD en perspective, posé sur le plan du sol. A est à l'origine du repère, B est sur l'axe dirigé par i, devant, C est au sol à droite et D est le sommet, en haut. L'arête [AC] est cachée, en tirets. H est au sol à la verticale de D ; le segment [DH] est en tirets. La droite Δ passe par D et rejoint le sol au point L, à gauche du tétraèdre ; elle est en tirets au-delà de L. Les vecteurs i, j et k partent de A.
---
x1 = segment(point(-4.9, 1.63, visible=faux), point(0, 0, visible=faux), couleur="gris")
y1 = segment(point(-6.1, -0.91, visible=faux), point(0, 0, visible=faux), couleur="gris")
y2 = segment(point(0, 0, visible=faux), point(5.72, 0.854, visible=faux), couleur="gris", trait="tirets")
y3 = segment(point(5.72, 0.854, visible=faux), point(6.9, 1.03, visible=faux), couleur="gris")
z1 = segment(point(0, -1.5, visible=faux), point(0, 5.4, visible=faux), couleur="gris")
A = point(0, 0, etiquette="bas-gauche")
B = point(4.307, -1.44, etiquette="bas")
C = point(6.512, -0.069, etiquette="bas-droite")
D = point(2.889, 4.768, etiquette="haut")
H = point(2.889, -0.263, etiquette="bas-droite")
L = point(-5.299, 0.366, etiquette="haut")
s1 = segment(A, B)
s2 = segment(B, C)
s3 = segment(A, D)
s4 = segment(B, D)
s5 = segment(C, D)
s6 = segment(A, C, trait="tirets")
s7 = segment(D, H, trait="tirets")
d1 = segment(L, point(4.24, 5.494, visible=faux), couleur="rouge")
d2 = segment(L, point(-6.28, -0.162, visible=faux), couleur="rouge", trait="tirets")
v1 = vecteur(0.957, -0.32, ancre=(0, 0), couleur="bleu")
v2 = vecteur(1.453, 0.217, ancre=(0, 0), couleur="bleu")
v3 = vecteur(0, 1.677, ancre=(0, 0), couleur="bleu")
texte(0.75, -0.75, "i⃗", couleur="bleu")
texte(1.15, 0.65, "j⃗", couleur="bleu")
texte(-0.4, 1.1, "k⃗", couleur="bleu")
texte(-1.7, 3.0, "Δ", couleur="rouge")
```

**Partie A**

1. On représente ci-dessous le triangle $ABC$ et sa hauteur issue de $C$.

   ```figure
   fenetre: -0.6 ; 5.1 ; -0.6 ; 3.6
   taille: petite
   description: Triangle ABC, la base [AB] horizontale et le sommet C en haut. La hauteur issue de C est en tirets, avec un angle droit marqué sur [AB].
   ---
   A = point(0, 0, etiquette="bas-gauche")
   B = point(4.5, 0, etiquette="bas-droite")
   C = point(2.25, 3, etiquette="haut")
   s1 = segment(A, B)
   s2 = segment(B, C)
   s3 = segment(C, A)
   K = point(2.25, 0, visible=faux)
   h = segment(C, K, trait="tirets")
   a1 = segment(point(2.25, 0.25, visible=faux), point(2.5, 0.25, visible=faux), couleur="rouge")
   a2 = segment(point(2.5, 0.25, visible=faux), point(2.5, 0, visible=faux), couleur="rouge")
   ```

   1. Montrer que le triangle $ABC$ est isocèle en $C$.
   2. Montrer que l'aire du triangle $ABC$ est égale à $6{,}75~\text{m}^2$.
2.
   1. Vérifier qu'une équation cartésienne du plan $(ABC)$ est : $z=0$.
   2. Montrer que le point $H\left(\tfrac{3}{2}\,;\,1\,;\,0\right)$ est le projeté orthogonal du point $D$ sur le plan $(ABC)$.
3. On rappelle que le volume $V$ d'un tétraèdre est donné par $V=\dfrac{1}{3}\times\mathcal{B}\times h$ où $\mathcal{B}$ est l'aire d'une base et $h$ la hauteur relative à la base $\mathcal{B}$.

   En déduire le volume du module.

**Partie B**

1. On considère le vecteur $\vec{n}\,(4\,;\,3\,;\,3)$.
   1. Montrer que le vecteur $\vec{n}$ est un vecteur normal au plan $(BCD)$.
   2. En déduire qu'une équation cartésienne du plan $(BCD)$ est :

      $$4x+3y+3z-18=0.$$
   3. Donner une représentation paramétrique de la droite $\Delta$ orthogonale au plan $(BCD)$ et passant par $D$.
2. On admet que la droite $\Delta$ et le plan $(ABC)$ sont sécants et on désigne par $L$ leur point d'intersection.

   Montrer que $L$ a pour coordonnées $\left(-\tfrac{5}{2}\,;\,-2\,;\,0\right)$.
3. Le module est considéré adapté aux débutants si l'angle $\widehat{LDH}$ est strictement inférieur à $60°$.

   Montrer que ce module est adapté aux débutants.
