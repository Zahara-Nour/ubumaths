How far is a point from a line? We establish a formula which gives the answer, then we use it to find tangents and points equidistant from two lines. The coordinate system is orthonormal, with origin ~O~.

We start with the line ~d~ with equation ~3x+4y-10=0~ and the point $A(5\,;5)$. Let ~H~ be the orthogonal projection of ~A~ on ~d~.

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

1. An example.
   a. Give a normal vector $\vec{n}$ to the line ~d~. Explain why there is a real number ~k~ such that $H(5-3k\,;5-4k)$.
   b. The point ~H~ belongs to ~d~. Deduce the value of ~k~, then the coordinates of ~H~.
   c. Calculate ~AH~.
2. The shortest path. Let ~M~ be a point of ~d~.
   a. Show that ~AM^2=AH^2+HM^2~.
   b. Deduce that ~H~ is the point of ~d~ closest to ~A~.

   The length ~AH~ is called the **distance from the point ~A~ to the line ~d~**.

3. The general case. Let ~d~ be the line with equation ~ax+by+c=0~, where ~a~ and ~b~ are not both zero, and let ~A~ be the point with coordinates $(x_0\,;y_0)$.
   a. We write $H(x_0-ka\,;y_0-kb)$. Show that $k=\dfrac{ax_0+by_0+c}{a^2+b^2}$.
   b. Show that ~AH^2=k^2 (a^2+b^2)~. Deduce that:

      $$AH=\dfrac{|ax_0+by_0+c|}{\sqrt{a^2+b^2}}$$

   c. Use this formula to find the result of question 1) c) again.
4. Line and circle. Let $\mathcal{C}$ be a circle with centre $\Omega$ and radius ~R~. Let ~h~ be the distance from $\Omega$ to a line ~d~, and ~H~ the orthogonal projection of $\Omega$ on ~d~.
   a. Let ~M~ be a point of ~d~. Show that ~M~ is on $\mathcal{C}$ if and only if ~HM^2=R^2-h^2~.
   b. Deduce the number of points common to ~d~ and $\mathcal{C}$ when ~h>R~, when ~h=R~ and when ~h<R~. In which case is the line ~d~ a tangent to the circle?
5. The tangents from a point. We consider the circle with centre ~O~ and radius ~3~, and the point $P(0\,;5)$.
   a. The line with equation ~x=0~ passes through ~P~. Is it a tangent to the circle?
   b. Let ~m~ be a real number. Calculate the distance from ~O~ to the line with equation ~y=mx+5~.
   c. Find the equations of the tangents to the circle which pass through ~P~.
6. Equidistant from two lines. We return to the line ~d~ with equation ~3x+4y-10=0~. We are looking for the points $M(x\,;y)$ which are at the same distance from ~d~ and from the ~x~-axis.
   a. Show that ~M~ is suitable if and only if $|3x+4y-10|=5|y|$.
   b. Recall that $|u|=|v|$ is equivalent to ~u=v~ or ~u=-v~. Deduce that the required set is made of two lines and give an equation of each one.
   c. Show that these two lines are perpendicular and find their point of intersection ~I~. Check that ~I~ is also the point of intersection of ~d~ and the ~x~-axis.
