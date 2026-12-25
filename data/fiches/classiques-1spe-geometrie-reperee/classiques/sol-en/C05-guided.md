Three points are enough to determine a circle. We then check that the other six points are on it too, first with numbers, then with letters.

**Part 1: an example**

1.
   a. We calculate the means of the coordinates: **$A'(2\,;0)$, $B'(3\,;3)$ and $C'(-1\,;3)$**.
   b. We replace ~x~ and ~y~ with the coordinates of the three points:

      $$\begin{align*} 4+2m+p &= 0 \\ 18+3m+3n+p &= 0 \\ 10-m+3n+p &= 0 \end{align*}$$

      We subtract the third equation from the second: ~8+4m=0~, so ~m=-2~. The first gives ~4-4+p=0~, so ~p=0~. The second gives ~18-6+3n=0~, so ~n=-4~. Thus **~m=-2~, ~n=-4~, ~p=0~**: the circle $\mathcal{E}$ has equation ~x^2+y^2-2x-4y=0~.

   c. We complete the squares:

      $$\begin{align*} (x-1)^2-1+(y-2)^2-4 &= 0 \\ (x-1)^2+(y-2)^2 &= 5 \end{align*}$$

      The circle $\mathcal{E}$ has **centre $N(1\,;2)$ and radius $\sqrt{5}$**.

2.
   a. The line ~(AC)~ has gradient $\dfrac{0-6}{6-0}=-1$ and ~y~-intercept ~6~: ~y=-x+6~, that is, **~x+y-6=0~**. A normal vector to ~(AC)~ is $\begin{pmatrix}1\\1\end{pmatrix}$: it is a direction vector of the altitude from ~B~, which therefore has gradient ~1~. Since it passes through $B(-2\,;0)$, its equation is **~y=x+2~**.

      At the point ~K~, ~x+(x+2)-6=0~, so ~x=2~ and ~y=4~: **$K(2\,;4)$**.

   b. The line ~(AB)~ has gradient $\dfrac{6-0}{0-(-2)}=3$: its equation is **~y=3x+6~**. The vector $\overrightarrow{AB}\begin{pmatrix}-2\\-6\end{pmatrix}$ is normal to the altitude from ~C~, so $\begin{pmatrix}1\\3\end{pmatrix}$ is too. This altitude has an equation of the form ~x+3y+r=0~ and passes through $C(6\,;0)$, so ~r=-6~: **~x+3y-6=0~**.

      At the point ~L~, ~x+3(3x+6)-6=0~, that is, ~10x+12=0~. So $x=-\dfrac{6}{5}$ and $y=-\dfrac{18}{5}+6=\dfrac{12}{5}$: **$L\left(-\dfrac{6}{5}\,;\dfrac{12}{5}\right)$**.

   c. We calculate ~x^2+y^2-2x-4y~ at each point. For ~O~, we find ~0~. For ~K~, ~4+16-4-16=0~. For ~L~:

      $$\begin{align*} &\dfrac{36}{25}+\dfrac{144}{25}+\dfrac{12}{5}-\dfrac{48}{5} \\ &= \dfrac{180}{25}-\dfrac{36}{5}=0 \end{align*}$$

      **The three feet of the altitudes are on $\mathcal{E}$.**

3.
   a. The altitude from ~A~ is perpendicular to $[BC]$, which is on the ~x~-axis: it is the ~y~-axis. The point $(0\,;2)$ is on this axis. It satisfies ~y=x+2~, because ~2=0+2~, and ~x+3y-6=0~, because ~0+6-6=0~. So it is on the three altitudes: **it is ~H~**.
   b. The midpoints are **$U(0\,;4)$, $V(-1\,;1)$ and $W(3\,;1)$**. We calculate ~x^2+y^2-2x-4y~:

      $$\begin{align*} U &: 0+16-0-16=0 \\ V &: 1+1+2-4=0 \\ W &: 9+1-6-4=0 \end{align*}$$

      **These three points are also on $\mathcal{E}$.** This makes nine points on the same circle.

4.
   a. We calculate the squares of the distances from ~J~ to the vertices:

      $$\begin{align*} JA^2 &= (0-2)^2+(6-2)^2=20 \\ JB^2 &= (-2-2)^2+(0-2)^2=20 \\ JC^2 &= (6-2)^2+(0-2)^2=20 \end{align*}$$

      So ~JA=JB=JC~: ~J~ is the centre of the circumscribed circle. Its radius is $\sqrt{20}=2\sqrt{5}$: **it is twice the radius of $\mathcal{E}$**.

   b. The midpoint of $[HJ]$ has coordinates $\left(\dfrac{0+2}{2}\,;\dfrac{2+2}{2}\right)$, that is, $(1\,;2)$: **it is ~N~**.

The figure shows the nine points: the midpoints of the sides in blue, the feet of the altitudes in orange, the midpoints of $[HA]$, $[HB]$ and $[HC]$ in red.

```figure
fenetre: -3 ; 7 ; -1 ; 7
axes: oui
graduations: non
taille: grande
description: The triangle ABC, its altitudes and the circle with centre N which passes through the three midpoints of the sides, the three feet of the altitudes O, K, L and the midpoints U, V, W.
---
A = point(0, 6, etiquette="haut-droite")
B = point(-2, 0, etiquette="bas")
C = point(6, 0, etiquette="bas")
polygone(A, B, C, couleur="gris", epaisseur=2)
O = point(0, 0, etiquette="bas-gauche", couleur="orange")
K = point(2, 4, etiquette="haut-droite", couleur="orange")
L = point(-1.2, 2.4, etiquette="gauche", couleur="orange")
segment(A, O, couleur="gris", trait="tirets")
segment(B, K, couleur="gris", trait="tirets")
segment(C, L, couleur="gris", trait="tirets")
N = point(1, 2, etiquette="droite")
cercle(N, passant=O, couleur="noir", epaisseur=2)
H = point(0, 2, etiquette="aucune")
texte(0.32, 1.45, "H")
A' = point(2, 0, etiquette="bas", couleur="bleu")
B' = point(3, 3, etiquette="haut-droite", couleur="bleu")
C' = point(-1, 3, etiquette="haut-gauche", couleur="bleu")
U = point(0, 4, etiquette="haut-gauche", couleur="rouge")
V = point(-1, 1, etiquette="gauche", couleur="rouge")
W = point(3, 1, etiquette="aucune", couleur="rouge")
texte(3.3, 0.5, "W")
```

**Part 2: all triangles which are not right-angled**

5. The point ~H~ has ~x~-coordinate ~0~: it is on the ~y~-axis, which is the altitude from ~A~.

   We have $\overrightarrow{BH}\begin{pmatrix}-b\\-\frac{bc}{a}\end{pmatrix}$ and $\overrightarrow{AC}\begin{pmatrix}c\\-a\end{pmatrix}$, so:

   $$\overrightarrow{BH}\cdot\overrightarrow{AC}=-bc+\dfrac{bc}{a}\times a=0$$

   Since $b\neq0$, ~H~ is different from ~B~: the line ~(BH)~ is perpendicular to ~(AC)~, it is the altitude from ~B~.

   We swap the roles of ~b~ and ~c~: $\overrightarrow{CH}\cdot\overrightarrow{AB}=-bc+bc=0$ and $c\neq0$, so ~(CH)~ is the altitude from ~C~. **The point ~H~ is on the three altitudes.**

6.
   a. For ~O~, all the terms are zero. The midpoints are $A'\left(\dfrac{b+c}{2}\,;0\right)$, $B'\left(\dfrac{c}{2}\,;\dfrac{a}{2}\right)$ and $C'\left(\dfrac{b}{2}\,;\dfrac{a}{2}\right)$.

      For $A'$, the left-hand side of the equation is:

      $$\left(\dfrac{b+c}{2}\right)^2-\dfrac{b+c}{2}\times\dfrac{b+c}{2}=0$$

      For $B'$, it is:

      $$\begin{align*} &\dfrac{c^2}{4}+\dfrac{a^2}{4}-\dfrac{(b+c)c}{4}-\dfrac{a^2-bc}{4} \\ &= \dfrac{c^2+a^2-bc-c^2-a^2+bc}{4} \\ &= 0 \end{align*}$$

      For $C'$, we swap ~b~ and ~c~ in this calculation: the equation of $\mathcal{E}$ does not change, and we find ~0~ again. **The four points are in $\mathcal{E}$.**

   b. Let $x_N=\dfrac{b+c}{4}$ and $y_N=\dfrac{a^2-bc}{4a}$. The equation can be written $x^2-2x_Nx+y^2-2y_Ny=0$, that is:

      $$(x-x_N)^2+(y-y_N)^2=x_N^2+y_N^2$$

      It means that ~NM^2=NO^2~. Now ~NO~ is not zero: otherwise $\mathcal{E}$ would contain only one point, whereas $B'$ and $C'$ are different, because $b\neq c$. **So $\mathcal{E}$ is the circle with centre ~N~ which passes through ~O~.**

   c. The midpoint of $[HA]$ is $U\left(0\,;\dfrac{a^2-bc}{2a}\right)$, because $\dfrac{1}{2}\left(a-\dfrac{bc}{a}\right)=\dfrac{a^2-bc}{2a}$. The left-hand side is:

      $$\left(\dfrac{a^2-bc}{2a}\right)^2-\dfrac{a^2-bc}{2a}\times\dfrac{a^2-bc}{2a}=0$$

      The midpoint of $[HB]$ is $V\left(\dfrac{b}{2}\,;-\dfrac{bc}{2a}\right)$. The left-hand side is:

      $$\begin{align*} &\dfrac{b^2}{4}+\dfrac{b^2c^2}{4a^2}-\dfrac{(b+c)b}{4}+\dfrac{(a^2-bc)bc}{4a^2} \\ &= \dfrac{b^2-b^2-bc}{4}+\dfrac{b^2c^2+a^2bc-b^2c^2}{4a^2} \\ &= -\dfrac{bc}{4}+\dfrac{bc}{4}=0 \end{align*}$$

      For $W\left(\dfrac{c}{2}\,;-\dfrac{bc}{2a}\right)$, we swap ~b~ and ~c~: we find ~0~ again. **The three points are on $\mathcal{E}$.**

7.
   a. We have $B'\left(\dfrac{c}{2}\,;\dfrac{a}{2}\right)$ and $V\left(\dfrac{b}{2}\,;-\dfrac{bc}{2a}\right)$. The midpoint of $[B'V]$ has coordinates:

      $$\begin{align*} \dfrac{1}{2}\left(\dfrac{c}{2}+\dfrac{b}{2}\right) &= \dfrac{b+c}{4} \\ \dfrac{1}{2}\left(\dfrac{a}{2}-\dfrac{bc}{2a}\right) &= \dfrac{a^2-bc}{4a} \end{align*}$$

      It is the centre ~N~. Since $B'$ and ~V~ are on $\mathcal{E}$, **$[B'V]$ is a diameter of $\mathcal{E}$**.

   b. The point $B'$, midpoint of $[AC]$, is on ~(AC)~, and so is ~K~: $\overrightarrow{KB'}$ is zero or is a direction vector of ~(AC)~. The point ~V~, midpoint of $[HB]$, is on the altitude ~(BH)~, and so is ~K~: $\overrightarrow{KV}$ is zero or is a direction vector of this altitude. Now these two lines are perpendicular, so **$\overrightarrow{KB'}\cdot\overrightarrow{KV}=0$**.

      The set of points ~M~ such that $\overrightarrow{MB'}\cdot\overrightarrow{MV}=0$ is the circle with diameter $[B'V]$, that is, $\mathcal{E}$. So **~K~ belongs to $\mathcal{E}$**.

   c. We swap the roles of ~B~ and ~C~. The midpoint of $[C'W]$ is ~N~ again (we swap ~b~ and ~c~ in the calculation of question a)), so $[C'W]$ is a diameter of $\mathcal{E}$. The point $C'$ is on ~(AB)~ and ~W~ is on the altitude ~(CH)~. These lines are perpendicular and meet at ~L~, so $\overrightarrow{LC'}\cdot\overrightarrow{LW}=0$: **~L~ belongs to $\mathcal{E}$**.

      Conclusion: **in every triangle which is not right-angled, the midpoints of the sides, the feet of the altitudes and the midpoints of the segments joining the orthocentre to the vertices are on one and the same circle.** In some triangles, such as isosceles triangles, several of these points coincide.

8. We have $\dfrac{b+c}{2}=\dfrac{-2+6}{2}=2$ and $\dfrac{a^2-bc}{2a}=\dfrac{36+12}{12}=4$. The equation becomes ~x^2+y^2-2x-4y=0~: **it is the one from question 1) b)**.
