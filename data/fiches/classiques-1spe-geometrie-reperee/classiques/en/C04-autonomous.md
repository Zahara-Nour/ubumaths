The coordinate system is orthonormal, with origin ~O~. Let ~d~ be a line, ~A~ a point and ~H~ the orthogonal projection of ~A~ on ~d~. The length ~AH~ is called the **distance from the point ~A~ to the line ~d~**.

```figure
fenetre: -2.6 ; 7.4 ; -2.4 ; 5.8
taille: moyenne
description: A line d, a point A not on this line, its orthogonal projection H on d and another point M of d.
---
A = point(5, 5, etiquette="haut-droite")
H = point(2, 1, etiquette="bas-gauche")
M = point(5.2, -1.4, etiquette="bas-gauche")
droite(H, M, couleur="bleu", epaisseur=2)
segment(A, H, couleur="orange", epaisseur=2)
segment(A, M, couleur="noir", trait="tirets")
angle(A, H, M, marque="carre", couleur="orange")
texte(-1.6, 4.4, "d")
```

1. An example: ~d~ has equation ~3x+4y-10=0~ and ~A~ has coordinates $(5\,;5)$. Find the coordinates of ~H~, then the distance ~AH~. Prove that ~H~ is the point of ~d~ closest to ~A~.
2. The general case: ~d~ has equation ~ax+by+c=0~, where ~a~ and ~b~ are not both zero, and ~A~ has coordinates $(x_0\,;y_0)$. By writing $H(x_0-ka\,;y_0-kb)$, prove that:

   $$AH=\dfrac{|ax_0+by_0+c|}{\sqrt{a^2+b^2}}$$

3. Prove that a line is a tangent to a circle if and only if the distance from the centre to the line is equal to the radius. Deduce the equations of the tangents to the circle with centre ~O~ and radius ~3~ which pass through the point $P(0\,;5)$.
4. Find the set of points which are at the same distance from the line with equation ~3x+4y-10=0~ and from the ~x~-axis. Show that this set is made of two perpendicular lines. Recall that $|u|=|v|$ is equivalent to ~u=v~ or ~u=-v~.
