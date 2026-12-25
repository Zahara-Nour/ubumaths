In a triangle, nine special points are always on one and the same circle. We check it on an example, then we prove it for all triangles which are not right-angled.

In an orthonormal coordinate system with origin ~O~, we plot $A(0\,;6)$, $B(-2\,;0)$ and $C(6\,;0)$. The altitudes of the triangle ~ABC~ meet at ~H~. Their feet are ~O~ on $[BC]$, ~K~ on $[AC]$ and ~L~ on $[AB]$.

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

**Part 1: an example**

1. The circle through the midpoints.
   a. Calculate the coordinates of the midpoints $A'$ of $[BC]$, $B'$ of $[AC]$ and $C'$ of $[AB]$.
   b. An equation of the circle $\mathcal{E}$ which passes through $A'$, $B'$ and $C'$ can be written ~x^2+y^2+mx+ny+p=0~. Write down the three equations satisfied by ~m~, ~n~ and ~p~, then find these three numbers.
   c. Find the centre ~N~ and the radius of $\mathcal{E}$.
2. The feet of the altitudes.
   a. Find an equation of the line ~(AC)~ and an equation of the altitude from ~B~. Deduce the coordinates of ~K~.
   b. In the same way, find an equation of the line ~(AB)~, an equation of the altitude from ~C~, then the coordinates of ~L~.
   c. Check that the points ~O~, ~K~ and ~L~ belong to $\mathcal{E}$.
3. The orthocentre.
   a. Check that the point ~H~ has coordinates $(0\,;2)$.
   b. Calculate the coordinates of the midpoints ~U~ of $[HA]$, ~V~ of $[HB]$ and ~W~ of $[HC]$. Check that these three points belong to $\mathcal{E}$.
4. The circumscribed circle.
   a. Show that the point $J(2\,;2)$ is the centre of the circumscribed circle of the triangle ~ABC~. Calculate the radius of this circle and compare it with that of $\mathcal{E}$.
   b. Show that ~N~ is the midpoint of $[HJ]$.

**Part 2: all triangles which are not right-angled**

We choose the coordinate system so that ~B~ and ~C~ are on the ~x~-axis and ~A~ is on the ~y~-axis: $A(0\,;a)$, $B(b\,;0)$ and $C(c\,;0)$, with $a\neq0$ and $b\neq c$. So the foot of the altitude from ~A~ is ~O~. The triangle is not right-angled, so $b\neq0$ and $c\neq0$. We keep the names of the points from part 1.

5. The orthocentre. Show that the point $H\left(0\,;-\dfrac{bc}{a}\right)$ belongs to the three altitudes of the triangle.
6. The circle. We consider the set $\mathcal{E}$ of the points $M(x\,;y)$ such that:

   $$x^2+y^2-\dfrac{b+c}{2}x-\dfrac{a^2-bc}{2a}y=0$$

   a. Show that $\mathcal{E}$ contains ~O~ and the midpoints $A'$, $B'$ and $C'$ of the sides.
   b. Deduce that $\mathcal{E}$ is a circle, with centre $N\left(\dfrac{b+c}{4}\,;\dfrac{a^2-bc}{4a}\right)$.
   c. Show that $\mathcal{E}$ contains the midpoints ~U~, ~V~ and ~W~ of $[HA]$, $[HB]$ and $[HC]$.
7. The last two points.
   a. Show that ~N~ is the midpoint of $[B'V]$. So what is $[B'V]$ for the circle $\mathcal{E}$?
   b. Justify that $\overrightarrow{KB'}\cdot\overrightarrow{KV}=0$. Deduce that ~K~ belongs to $\mathcal{E}$.
   c. Show in the same way that ~L~ belongs to $\mathcal{E}$, then conclude.
8. Check: with ~a=6~, ~b=-2~ and ~c=6~, find the equation of question 1) b) again.
