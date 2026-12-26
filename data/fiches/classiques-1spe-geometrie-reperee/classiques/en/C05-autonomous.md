In a triangle, nine special points are always on one and the same circle: the midpoints of the three sides, the feet of the three altitudes and the midpoints of the segments which join the orthocentre ~H~ to the three vertices.

In an orthonormal coordinate system with origin ~O~, we plot $A(0\,;6)$, $B(-2\,;0)$ and $C(6\,;0)$. The feet of the altitudes of the triangle ~ABC~ are ~O~ on $[BC]$, ~K~ on $[AC]$ and ~L~ on $[AB]$.

```figure
fenetre: -3 ; 7 ; -1 ; 7
axes: oui
graduations: non
taille: grande
description: The triangle ABC and its three altitudes, which meet at H. The feet of the altitudes are O on the side BC, K on the side AC and L on the side AB.
---
A = point(0, 6, etiquette="haut-droite")
B = point(-2, 0, etiquette="bas")
C = point(6, 0, etiquette="bas")
polygone(A, B, C, couleur="bleu", epaisseur=2)
O = point(0, 0, etiquette="bas-gauche")
K = point(2, 4, etiquette="haut-droite")
L = point(-1.2, 2.4, etiquette="gauche")
H = point(0, 2, etiquette="aucune")
texte(0.32, 1.45, "H")
segment(A, O, couleur="orange", epaisseur=2)
segment(B, K, couleur="orange", epaisseur=2)
segment(C, L, couleur="orange", epaisseur=2)
angle(C, O, A, marque="carre", couleur="orange")
angle(C, K, B, marque="carre", couleur="orange")
angle(A, L, C, marque="carre", couleur="orange")
```

Let $A'$, $B'$, $C'$ be the midpoints of $[BC]$, $[AC]$, $[AB]$, and ~U~, ~V~, ~W~ the midpoints of $[HA]$, $[HB]$, $[HC]$.

1. Find an equation of the circle $\mathcal{E}$ which passes through $A'$, $B'$ and $C'$, in the form ~x^2+y^2+mx+ny+p=0~. State its centre ~N~ and its radius.
2. Calculate the coordinates of ~K~, ~L~ and ~H~, then check that the nine points are on $\mathcal{E}$.
3. Show that $J(2\,;2)$ is the centre of the circumscribed circle of the triangle ~ABC~. Compare the radii of the two circles, then show that ~N~ is the midpoint of $[HJ]$.
4. The general case. We choose the coordinate system so that $A(0\,;a)$, $B(b\,;0)$ and $C(c\,;0)$, with $a\neq0$ and $b\neq c$. The triangle ~ABC~ is not right-angled, so $b\neq0$ and $c\neq0$. We keep the names of the points. We consider the set $\mathcal{E}$ of the points $M(x\,;y)$ such that:

   $$x^2+y^2-\dfrac{b+c}{2}x-\dfrac{a^2-bc}{2a}y=0$$

   a. Show that the orthocentre of the triangle is $H\left(0\,;-\dfrac{bc}{a}\right)$.
   b. Show that $\mathcal{E}$ is a circle which contains ~O~, $A'$, $B'$, $C'$, ~U~, ~V~ and ~W~.
   c. Show that $[B'V]$ and $[C'W]$ are diameters of $\mathcal{E}$. Deduce that ~K~ and ~L~ also belong to $\mathcal{E}$.
